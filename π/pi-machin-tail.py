#!/usr/bin/env python3
"""Audit the renormalized tail of the integer Machin expansion for pi/4."""

from __future__ import annotations

import argparse
import math

import mpmath as mp


def gaussian_multiply(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    a, b = left
    c, d = right
    return a * c - b * d, a * d + b * c


def gaussian_power(base: tuple[int, int], exponent: int) -> tuple[int, int]:
    result = (1, 0)
    while exponent:
        if exponent & 1:
            result = gaussian_multiply(result, base)
        base = gaussian_multiply(base, base)
        exponent >>= 1
    return result


def log10_integer(value: int) -> float:
    value = abs(value)
    if value == 0:
        return float("-inf")
    bits = value.bit_length()
    shift = max(0, bits - 53)
    leading = value >> shift
    return math.log10(leading) + shift * math.log10(2)


def decimal_digits(value: int) -> int:
    value = abs(value)
    if value == 0:
        return 1
    estimate = math.floor((value.bit_length() - 1) * math.log10(2)) + 1
    if value >= 10**estimate:
        return estimate + 1
    if value < 10 ** (estimate - 1):
        return estimate - 1
    return estimate


def branch_height_audit(a: list[int], limit: int) -> None:
    """Build the exact rational tail tangent through the requested small index."""

    gaussian_state = (1, 0)
    print(
        "branch audits "
        "(N, a_N, -log10|tan R_N|, decimal digits of exact rational height)"
    )
    for n in range(1, limit + 1):
        if a[n]:
            sign = 1 if a[n] > 0 else -1
            factor = gaussian_power((10**n, sign), abs(a[n]))
            gaussian_state = gaussian_multiply(gaussian_state, factor)

        common = math.gcd(abs(gaussian_state[0]), abs(gaussian_state[1]))
        denominator = gaussian_state[0] // common
        numerator = gaussian_state[1] // common
        if denominator < 0:
            denominator = -denominator
            numerator = -numerator

        tail_numerator = denominator - numerator
        tail_denominator = denominator + numerator
        tail_common = math.gcd(abs(tail_numerator), abs(tail_denominator))
        tail_numerator //= tail_common
        tail_denominator //= tail_common

        negative_log_tail = log10_integer(tail_denominator) - log10_integer(
            tail_numerator
        )
        height_digits = decimal_digits(
            max(abs(tail_numerator), abs(tail_denominator))
        )
        print(n, a[n], f"{negative_log_tail:.12f}", height_digits)


def odd_prime_factors(value: int) -> list[int]:
    n = value
    while n % 2 == 0:
        n //= 2
    factors: list[int] = []
    p = 3
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 2
    if n > 1:
        factors.append(n)
    return factors


def mobius_character_divisors(value: int) -> list[tuple[int, int]]:
    weighted = [(1, 1)]
    for p in odd_prime_factors(value):
        character = 1 if p % 4 == 1 else -1
        previous = list(weighted)
        for divisor, weight in previous:
            weighted.append((divisor * p, -weight * character))
    return weighted


def coefficients(limit: int) -> tuple[list[int], list[int]]:
    c = [0] * (limit + 1)
    c[1], c[2], c[3] = 28, 72, -40
    for n in range(4, limit + 1):
        c[n] = (
            8 * c[n - 1]
            - 32 * c[n - 2]
            + 80 * c[n - 3]
            - 100 * c[n - 4]
        )

    a = [0] * (limit + 1)
    for n in range(1, limit + 1):
        numerator = sum(
            weight * c[n // divisor]
            for divisor, weight in mobius_character_divisors(n)
        )
        if numerator % (4 * n):
            raise ArithmeticError(f"nonintegral Machin coefficient at n={n}")
        a[n] = numerator // (4 * n)
    return c, a


def model_value(n: int, phi: mp.mpf) -> mp.mpf:
    x = n * phi
    residue = n % 4
    if residue == 0:
        return (13 * mp.cos(x) + 6 * mp.sin(x)) / 15
    if residue == 1:
        return (3 * mp.cos(x) + 16 * mp.sin(x)) / 15
    if residue == 2:
        return (-7 * mp.cos(x) + 6 * mp.sin(x)) / 15
    return (3 * mp.cos(x) - 4 * mp.sin(x)) / 15


def continued_fraction_candidates(theta: mp.mpf, phi: mp.mpf, count: int):
    value = theta
    p_minus_two, p_minus_one = 0, 1
    q_minus_two, q_minus_one = 1, 0
    candidates = []
    for index in range(count):
        digit = int(mp.floor(value))
        p = digit * p_minus_one + p_minus_two
        q = digit * q_minus_one + q_minus_two
        if q % 2 == 1:
            adjusted = q if q % 4 == 1 else 3 * q
            candidates.append(
                (index, q, adjusted, abs(mp.sin(adjusted * phi)))
            )
        p_minus_two, p_minus_one = p_minus_one, p
        q_minus_two, q_minus_one = q_minus_one, q
        remainder = value - digit
        if not remainder:
            break
        value = 1 / remainder
    return candidates


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("indices", nargs="*", type=int, default=[3, 11, 119, 871])
    parser.add_argument("--guard", type=int, default=400)
    parser.add_argument("--convergents", type=int, default=10)
    parser.add_argument(
        "--branch-limit",
        type=int,
        default=0,
        help="exactly audit the rational tail tangent through this small index",
    )
    args = parser.parse_args()

    if not args.indices or min(args.indices) < 1:
        raise SystemExit("all indices must be positive")

    if args.branch_limit < 0:
        raise SystemExit("branch limit must be nonnegative")

    limit = max(max(args.indices), args.branch_limit) + args.guard
    digits = max(100, math.ceil(limit / 2) + 80)
    mp.mp.dps = digits
    _, a = coefficients(limit)
    phi = mp.atan(mp.mpf(1) / 3)

    if args.branch_limit:
        branch_height_audit(a, args.branch_limit)

    print("continued-fraction candidates (index, denominator, adjusted q, |sin(q phi)|)")
    for row in continued_fraction_candidates(phi / mp.pi, phi, args.convergents):
        print(row[0], row[1], row[2], mp.nstr(row[3], 16))

    print("tail audits (N, scaled tail, rotation model, second-order model, N*|scaled tail|)")
    for n in args.indices:
        tail = mp.fsum(
            mp.mpf(a[index]) * mp.atan(mp.power(10, -index))
            for index in range(n + 1, limit + 1)
        )
        scaled = n * mp.power(10, mp.mpf(n) / 2) * tail
        model = model_value(n, phi)
        second_order = mp.nan
        if n % 4 == 3:
            winding = int(mp.nint((n - 2) * phi / mp.pi))
            delta = (n - 2) * phi - winding * mp.pi
            second_order = ((-1) ** (winding + 1)) * (
                delta / 3 + mp.mpf(17) / (45 * n)
            )
        print(
            n,
            mp.nstr(scaled, 20),
            mp.nstr(model, 20),
            mp.nstr(second_order, 20),
            mp.nstr(n * abs(scaled), 20),
        )


if __name__ == "__main__":
    main()
