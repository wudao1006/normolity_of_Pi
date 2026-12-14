#!/usr/bin/env python3
"""Audit denominator-locked beta kernels for decimal returns of pi.

For a >= 2 put C_a(y)=(-1)^a y^a(1-y)/2.  Since C_a(-1)=1,

  4(10^n-2) integral_0^1 C_a(x^2)^n/(1+x^2) dx

has pi coefficient exactly 10^n-2 and is exponentially small.  The script
computes its exact rational part and exhibits a moving prime that prevents
that rational part from being an integer.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb

import mpmath as mp


def is_prime(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def valuation(value: int, prime: int) -> int:
    value = abs(value)
    result = 0
    while value and value % prime == 0:
        result += 1
        value //= prime
    return result


def beta_power(order: int, exponent: int) -> list[Fraction]:
    """Return C_order(y)^exponent in ascending coefficient order."""
    degree = (order + 1) * exponent
    coefficients = [Fraction(0)] * (degree + 1)
    sign = (-1) ** (order * exponent)
    denominator = 2**exponent
    for index in range(exponent + 1):
        coefficients[order * exponent + index] = Fraction(
            sign * (-1) ** index * comb(exponent, index), denominator
        )
    return coefficients


def divide_by_y_plus_one(coefficients: list[Fraction]) -> list[Fraction]:
    """Return (F(y)-F(-1))/(y+1), with exact rational arithmetic."""
    value_at_minus_one = sum(
        coefficient * (-1) ** index
        for index, coefficient in enumerate(coefficients)
    )
    adjusted = coefficients[:]
    adjusted[0] -= value_at_minus_one
    degree = len(adjusted) - 1
    quotient = [Fraction(0)] * degree
    quotient[-1] = adjusted[-1]
    for index in range(degree - 1, 0, -1):
        quotient[index - 1] = adjusted[index] - quotient[index]
    if adjusted[0] != quotient[0]:
        raise ArithmeticError("synthetic division failed")
    return quotient


def rational_part(order: int, exponent: int) -> Fraction:
    power = beta_power(order, exponent)
    value_at_minus_one = sum(
        coefficient * (-1) ** index
        for index, coefficient in enumerate(power)
    )
    if value_at_minus_one != 1:
        raise ArithmeticError("the beta base was not normalized at y=-1")
    quotient = divide_by_y_plus_one(power)
    return sum(
        coefficient / (2 * index + 1)
        for index, coefficient in enumerate(quotient)
    )


def obstruction_prime(order: int, exponent: int) -> int | None:
    lower_numerator = 2 * (order + 1) * exponent
    lower_denominator = 3
    upper = 2 * order * exponent
    first = lower_numerator // lower_denominator + 1
    for candidate in range(max(3, first), upper):
        if not is_prime(candidate):
            continue
        if exponent % 2 == 0:
            if candidate % 8 != 3:
                continue
        else:
            if candidate % 5 != 2:
                continue
        return candidate
    return None


def mp_fraction(value: Fraction) -> mp.mpf:
    return mp.mpf(value.numerator) / value.denominator


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("exponents", nargs="*", type=int, default=[20, 21])
    parser.add_argument("--order", type=int, default=2)
    parser.add_argument("--digits", type=int, default=40)
    args = parser.parse_args()

    if args.order < 2:
        raise SystemExit("--order must be at least 2")
    if not args.exponents or min(args.exponents) < 1:
        raise SystemExit("exponents must be positive")
    if args.digits < 10:
        raise SystemExit("--digits must be at least 10")

    mp.mp.dps = args.digits + 40
    order = args.order
    base_norm = mp.mpf(order) ** order / (
        2 * mp.mpf(order + 1) ** (order + 1)
    )
    decay = 10 * base_norm

    print(
        "locked beta audits "
        "(n, rational denominator digits, obstruction prime, v_p(r), "
        "linear form, rigorous size bound)"
    )
    print(
        "order=",
        order,
        "||C_a||=",
        mp.nstr(base_norm, 12),
        "10||C_a||=",
        mp.nstr(decay, 12),
    )

    for exponent in args.exponents:
        q_value = 10**exponent - 2
        rational = rational_part(order, exponent)
        locked_rational = 4 * q_value * rational
        prime = obstruction_prime(order, exponent)
        if prime is None:
            prime_text = "none in certified AP window"
            prime_valuation = 0
        else:
            prime_valuation = valuation(rational.numerator, prime) - valuation(
                rational.denominator, prime
            )
            if prime_valuation != -1:
                raise ArithmeticError("prime-window valuation was not -1")
            if q_value % prime == 0:
                raise ArithmeticError("the character obstruction prime divides Q_n")
            prime_text = str(prime)

        sign = (-1) ** order

        def base_at_x(x_value: mp.mpf) -> mp.mpf:
            y_value = x_value**2
            return sign * y_value**order * (1 - y_value) / 2

        integral = mp.quad(
            lambda x_value: base_at_x(x_value) ** exponent
            / (1 + x_value**2),
            [0, 1],
        )
        linear_form = 4 * q_value * integral
        exact_reconstruction = q_value * mp.pi + mp_fraction(locked_rational)
        if abs(linear_form - exact_reconstruction) > mp.power(
            10, -(args.digits + 10)
        ):
            raise ArithmeticError("integral identity audit failed")

        size_bound = 4 * q_value * base_norm**exponent
        print(
            exponent,
            len(str(locked_rational.denominator)),
            prime_text,
            prime_valuation,
            mp.nstr(linear_form, args.digits),
            mp.nstr(size_bound, 10),
            "integer-rational-part=",
            locked_rational.denominator == 1,
        )


if __name__ == "__main__":
    main()
