#!/usr/bin/env python3
"""Exact and numerical audit of the algebraic Padé--eta phase lift.

The defining base q is a Gaussian rational.  Pi is used only after the
q-product has been evaluated, to audit the modular-inversion prediction.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import factorial, gcd, lcm

import mpmath as mp


GaussianQ = tuple[Fraction, Fraction]
GaussianZ = tuple[int, int]


def g_add(left: GaussianQ, right: GaussianQ) -> GaussianQ:
    return left[0] + right[0], left[1] + right[1]


def g_mul(left: GaussianQ, right: GaussianQ) -> GaussianQ:
    return (
        left[0] * right[0] - left[1] * right[1],
        left[0] * right[1] + left[1] * right[0],
    )


def g_scale(value: GaussianQ, scalar: Fraction) -> GaussianQ:
    return value[0] * scalar, value[1] * scalar


def g_div(numerator: GaussianQ, denominator: GaussianQ) -> GaussianQ:
    norm = denominator[0] ** 2 + denominator[1] ** 2
    return (
        (numerator[0] * denominator[0] + numerator[1] * denominator[1])
        / norm,
        (numerator[1] * denominator[0] - numerator[0] * denominator[1])
        / norm,
    )


def polynomial_value(coefficients: list[Fraction], value: GaussianQ) -> GaussianQ:
    result: GaussianQ = (Fraction(0), Fraction(0))
    for coefficient in reversed(coefficients):
        result = g_add(g_mul(result, value), (coefficient, Fraction(0)))
    return result


def pade_coefficients(order: int) -> list[Fraction]:
    return [
        Fraction(
            factorial(2 * order - index) * factorial(order),
            factorial(2 * order)
            * factorial(index)
            * factorial(order - index),
        )
        for index in range(order + 1)
    ]


def pade_base_exact(order: int, k_value: int) -> tuple[GaussianQ, GaussianQ, GaussianQ]:
    u_value: GaussianQ = (
        Fraction(1, 24 * k_value),
        Fraction(-1, 24 * k_value),
    )
    coefficients = pade_coefficients(order)
    numerator = polynomial_value(coefficients, (-u_value[0], -u_value[1]))
    denominator = polynomial_value(coefficients, u_value)
    return g_div(numerator, denominator), numerator, denominator


def nearest_integer(value: Fraction) -> int:
    numerator = value.numerator
    denominator = value.denominator
    if numerator >= 0:
        return (2 * numerator + denominator) // (2 * denominator)
    return -((2 * (-numerator) + denominator) // (2 * denominator))


def zi_mul(left: GaussianZ, right: GaussianZ) -> GaussianZ:
    return (
        left[0] * right[0] - left[1] * right[1],
        left[0] * right[1] + left[1] * right[0],
    )


def zi_divmod(numerator: GaussianZ, denominator: GaussianZ) -> tuple[GaussianZ, GaussianZ]:
    norm = denominator[0] ** 2 + denominator[1] ** 2
    real = Fraction(
        numerator[0] * denominator[0] + numerator[1] * denominator[1],
        norm,
    )
    imag = Fraction(
        numerator[1] * denominator[0] - numerator[0] * denominator[1],
        norm,
    )
    quotient = nearest_integer(real), nearest_integer(imag)
    product = zi_mul(quotient, denominator)
    remainder = numerator[0] - product[0], numerator[1] - product[1]
    return quotient, remainder


def zi_gcd(left: GaussianZ, right: GaussianZ) -> GaussianZ:
    while right != (0, 0):
        _, remainder = zi_divmod(left, right)
        left, right = right, remainder
    return left


def zi_exact_div(numerator: GaussianZ, denominator: GaussianZ) -> GaussianZ:
    quotient, remainder = zi_divmod(numerator, denominator)
    if remainder != (0, 0):
        raise ArithmeticError("non-exact Gaussian integer division")
    return quotient


def primitive_gaussian_ratio(
    numerator: GaussianQ, denominator: GaussianQ
) -> tuple[GaussianZ, GaussianZ]:
    common = 1
    for component in (*numerator, *denominator):
        common = lcm(common, component.denominator)
    top = tuple(int(component * common) for component in numerator)
    bottom = tuple(int(component * common) for component in denominator)
    divisor = zi_gcd(top, bottom)
    top = zi_exact_div(top, divisor)
    bottom = zi_exact_div(bottom, divisor)

    rotations = ((1, 0), (0, 1), (-1, 0), (0, -1))
    candidates = [(zi_mul(top, unit), zi_mul(bottom, unit)) for unit in rotations]
    preferred = [pair for pair in candidates if pair[1][0] > 0 and pair[1][1] >= 0]
    if not preferred:
        preferred = [pair for pair in candidates if pair[1][0] >= 0 and pair[1][1] > 0]
    return min(preferred or candidates, key=lambda pair: pair[1])


def gaussian_height(numerator: GaussianZ, denominator: GaussianZ) -> int:
    return max(abs(value) for value in (*numerator, *denominator))


def mp_from_exact(value: GaussianQ) -> mp.mpc:
    real = mp.mpf(value[0].numerator) / value[0].denominator
    imag = mp.mpf(value[1].numerator) / value[1].denominator
    return mp.mpc(real, imag)


def centered_angle(value: mp.mpf | mp.mpc) -> mp.mpf:
    return mp.arg(mp.exp(mp.j * value))


def product_log_tail_bound(radius: mp.mpf, terms: int) -> mp.mpf:
    first = radius ** (terms + 1)
    return first / ((1 - radius) * (1 - first))


def required_terms(radius: mp.mpf, tolerance: mp.mpf) -> int:
    estimate = int(
        mp.ceil(mp.log(tolerance * (1 - radius) / 2) / mp.log(radius))
    )
    terms = max(1, estimate)
    while product_log_tail_bound(radius, terms) > tolerance:
        terms += 1
    while terms > 1 and product_log_tail_bound(radius, terms - 1) <= tolerance:
        terms -= 1
    return terms


def eta_log_from_algebraic_base(
    q_value: mp.mpc, tolerance: mp.mpf, max_terms: int
) -> tuple[mp.mpc, int, mp.mpf]:
    radius = abs(q_value)
    terms = required_terms(radius, tolerance)
    if terms > max_terms:
        raise RuntimeError(
            f"requested audit needs {terms} product terms; "
            f"increase --max-terms above {max_terms}"
        )
    logarithm = mp.log(q_value) / 24
    power = q_value
    for _ in range(1, terms + 1):
        logarithm += mp.log(1 + power)
        power *= q_value
    return logarithm, terms, product_log_tail_bound(radius, terms)


def modular_correction_bound(t_value: mp.mpc) -> mp.mpf:
    first_radius = mp.exp(-2 * mp.pi**2 * mp.re(1 / t_value))

    def euler_bound(radius: mp.mpf) -> mp.mpf:
        return radius / (1 - radius) ** 2

    return euler_bound(first_radius) + euler_bound(first_radius**2)


def exact_modulus_margin(q_value: GaussianQ) -> Fraction:
    return 1 - q_value[0] ** 2 - q_value[1] ** 2


def exact_recurrence_check(order: int, k_value: int) -> bool:
    u_value: GaussianQ = (
        Fraction(1, 24 * k_value),
        Fraction(-1, 24 * k_value),
    )
    recurrence_denominator: GaussianQ = g_add(
        (Fraction(10), Fraction(0)),
        g_scale(g_mul((Fraction(1), Fraction(1)), u_value), Fraction(216)),
    )
    transformed_u = g_div(u_value, recurrence_denominator)
    expected_u: GaussianQ = (
        Fraction(1, 24 * (10 * k_value + 18)),
        Fraction(-1, 24 * (10 * k_value + 18)),
    )
    if transformed_u != expected_u:
        return False

    def linearizing_coordinate(value: GaussianQ) -> GaussianQ:
        denominator = g_add(
            (Fraction(1), Fraction(0)),
            g_scale(g_mul((Fraction(1), Fraction(1)), value), Fraction(24)),
        )
        return g_div(value, denominator)

    xi_value = linearizing_coordinate(u_value)
    xi_next = linearizing_coordinate(transformed_u)
    if xi_next != g_scale(xi_value, Fraction(1, 10)):
        return False

    coefficients = pade_coefficients(order)
    transformed_q = g_div(
        polynomial_value(coefficients, (-transformed_u[0], -transformed_u[1])),
        polynomial_value(coefficients, transformed_u),
    )
    next_q, _, _ = pade_base_exact(order, 10 * k_value + 18)
    return transformed_q == next_q


def signed_gaussian(value: GaussianZ) -> str:
    sign = "+" if value[1] >= 0 else "-"
    return f"{value[0]}{sign}{abs(value[1])}i"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("k_values", nargs="*", type=int, default=[8])
    parser.add_argument("--orders", nargs="+", type=int, default=[1, 2, 3])
    parser.add_argument("--digits", type=int, default=40)
    parser.add_argument("--max-terms", type=int, default=2_000_000)
    args = parser.parse_args()

    if not args.k_values or min(args.k_values) < 1:
        raise SystemExit("K values must be positive")
    if not args.orders or min(args.orders) < 1:
        raise SystemExit("Padé orders must be positive")
    if args.digits < 10:
        raise SystemExit("digits must be at least 10")

    mp.mp.dps = args.digits + 35
    tolerance = mp.power(10, -(args.digits + 10))

    print(
        "algebraic eta audits "
        "(K, order, terms, Gaussian height, 1-|q|^2, "
        "return, target, phase error/pi, certified return bound)"
    )
    for k_value in args.k_values:
        for order in args.orders:
            q_exact, numerator, denominator = pade_base_exact(order, k_value)
            top, bottom = primitive_gaussian_ratio(numerator, denominator)
            height = gaussian_height(top, bottom)
            margin = exact_modulus_margin(q_exact)
            if margin <= 0:
                raise ArithmeticError("Padé base is not inside the unit disk")
            if not exact_recurrence_check(order, k_value):
                raise ArithmeticError("exact K -> 10K+18 recurrence failed")

            q_value = mp_from_exact(q_exact)
            t_value = -mp.log(q_value)
            eta_log, terms, tail = eta_log_from_algebraic_base(
                q_value, tolerance, args.max_terms
            )
            correction = modular_correction_bound(t_value)

            eta_phase = centered_angle(mp.im(eta_log))
            eta_distance = min(
                abs(eta_phase), abs(centered_angle(eta_phase - mp.pi))
            ) / mp.pi
            target_angle = k_value * mp.pi
            target_distance = abs(target_angle - mp.nint(target_angle))
            phase_error = centered_angle(mp.im(eta_log) - k_value * mp.pi**2)
            pade_drift = mp.im(
                mp.pi**2 / (12 * t_value)
                - k_value * mp.pi**2 * (1 + mp.j)
            )
            comparison_bound = (tail + correction) / mp.pi

            print(
                k_value,
                order,
                terms,
                height,
                mp.nstr(mp.mpf(margin.numerator) / margin.denominator, 8),
                mp.nstr(eta_distance, args.digits),
                mp.nstr(target_distance, args.digits),
                mp.nstr(phase_error / mp.pi, 10),
                mp.nstr(comparison_bound, 8),
            )
            print(
                "  q =",
                f"({signed_gaussian(top)})/({signed_gaussian(bottom)})",
                "Padé drift/pi =",
                mp.nstr(pade_drift / mp.pi, 12),
                "recurrence=exact",
            )


if __name__ == "__main__":
    main()
