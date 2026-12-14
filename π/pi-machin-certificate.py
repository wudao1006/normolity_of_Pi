#!/usr/bin/env python3
"""Produce exact rational interval certificates for (10^n + shift) * pi."""

from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal, localcontext
from fractions import Fraction

sys.set_int_max_str_digits(0)


def arctangent_reciprocal_bounds(denominator: int, terms: int) -> tuple[Fraction, Fraction]:
    partial = Fraction(0)
    denominator_squared = denominator * denominator
    power_denominator = denominator
    for index in range(terms):
        term = Fraction(1, (2 * index + 1) * power_denominator)
        partial = partial + term if index % 2 == 0 else partial - term
        power_denominator *= denominator_squared

    next_term = Fraction(1, (2 * terms + 1) * power_denominator)
    if terms % 2 == 0:
        return partial, partial + next_term
    return partial - next_term, partial


def pi_bounds(terms: int) -> tuple[Fraction, Fraction]:
    atan5_lower, atan5_upper = arctangent_reciprocal_bounds(5, terms)
    atan239_lower, atan239_upper = arctangent_reciprocal_bounds(239, terms)
    return (
        16 * atan5_lower - 4 * atan239_upper,
        16 * atan5_upper - 4 * atan239_lower,
    )


def nearest_integer(value: Fraction) -> int:
    quotient, remainder = divmod(value.numerator, value.denominator)
    return quotient + int(2 * remainder >= value.denominator)


def decimal_text(value: Fraction, digits: int) -> str:
    with localcontext() as context:
        context.prec = digits
        return str(Decimal(value.numerator) / Decimal(value.denominator))


def certificate(exponent: int, shift: int, terms: int) -> dict[str, int | str | bool]:
    lower_pi, upper_pi = pi_bounds(terms)
    multiplier = 10 ** exponent + shift
    lower_value = multiplier * lower_pi
    upper_value = multiplier * upper_pi
    candidate = nearest_integer((lower_value + upper_value) / 2)
    lower_residual = lower_value - candidate
    upper_residual = upper_value - candidate
    same_nearest_integer = (
        Fraction(-1, 2) < lower_residual
        and upper_residual < Fraction(1, 2)
    )
    if not same_nearest_integer:
        raise ArithmeticError("interval is too wide to certify a nearest integer")

    if lower_residual >= 0:
        distance_lower, distance_upper = lower_residual, upper_residual
    elif upper_residual <= 0:
        distance_lower, distance_upper = -upper_residual, -lower_residual
    else:
        distance_lower = Fraction(0)
        distance_upper = max(-lower_residual, upper_residual)

    return {
        "exponent": exponent,
        "shift": shift,
        "termsPerArctangent": terms,
        "multiplier": multiplier,
        "nearestInteger": candidate,
        "sameNearestInteger": same_nearest_integer,
        "piLowerNumerator": lower_pi.numerator,
        "piLowerDenominator": lower_pi.denominator,
        "piUpperNumerator": upper_pi.numerator,
        "piUpperDenominator": upper_pi.denominator,
        "distanceLowerNumerator": distance_lower.numerator,
        "distanceLowerDenominator": distance_lower.denominator,
        "distanceUpperNumerator": distance_upper.numerator,
        "distanceUpperDenominator": distance_upper.denominator,
        "piIntervalWidth": decimal_text(upper_pi - lower_pi, 20),
        "distanceLower": decimal_text(distance_lower, 60),
        "distanceUpper": decimal_text(distance_upper, 60),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("exponent", type=int)
    parser.add_argument("--shift", type=int, default=5)
    parser.add_argument("--terms", type=int, default=40)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.exponent < 0 or args.terms <= 0:
        raise ValueError("exponent must be nonnegative and terms must be positive")

    result = certificate(args.exponent, args.shift, args.terms)
    if args.json:
        print(json.dumps(result, separators=(",", ":")))
        return
    print(f"Q = 10^{args.exponent} + ({args.shift}) = {result['multiplier']}")
    print(f"certified nearest integer: {result['nearestInteger']}")
    print(f"Machin terms per arctangent: {args.terms}")
    print(f"pi interval width: {result['piIntervalWidth']}")
    print(f"distance lower: {result['distanceLower']}")
    print(f"distance upper: {result['distanceUpper']}")
    print(f"same nearest integer throughout interval: {result['sameNearestInteger']}")


if __name__ == "__main__":
    main()
