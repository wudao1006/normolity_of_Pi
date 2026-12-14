#!/usr/bin/env python3
"""Generate exact integer pi forms from generalized Salikhov integrals.

For positive A, B, and n, the even-index integral is

    (1/i) integral [t(t^4+6t^2+25)]^(2An)
                   / (t^2-25)^(2Bn+1) dt,

along the segment from -1-2i to -1+2i.  It is exactly C + D*pi with
rational C and D.  This implementation avoids symbolic integration by using

    I(k,m) = I(k-1,m-1) + 25 I(k-1,m),

where I(k,m) is the integral of t^(2k)/(t^2-25)^m.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.set_int_max_str_digits(0)

PiForm = tuple[Fraction, Fraction]
Gaussian = tuple[Fraction, Fraction]


def pair_add(left: PiForm, right: PiForm) -> PiForm:
    return left[0] + right[0], left[1] + right[1]


def pair_scale(value: PiForm, scalar: int | Fraction) -> PiForm:
    return value[0] * scalar, value[1] * scalar


def gaussian_multiply(left: Gaussian, right: Gaussian) -> Gaussian:
    return (
        left[0] * right[0] - left[1] * right[1],
        left[0] * right[1] + left[1] * right[0],
    )


def gaussian_inverse(value: Gaussian) -> Gaussian:
    norm = value[0] * value[0] + value[1] * value[1]
    return value[0] / norm, -value[1] / norm


def base_integrals(maximum_m: int) -> list[PiForm]:
    """Return I(0,m) for 0 <= m <= maximum_m."""
    values: list[PiForm] = [(Fraction(0), Fraction(0))] * (maximum_m + 1)
    values[0] = Fraction(4), Fraction(0)
    if maximum_m == 0:
        return values
    values[1] = Fraction(0), Fraction(-1, 20)

    endpoint: Gaussian = Fraction(-1), Fraction(2)
    inverse_denominator = gaussian_inverse((Fraction(-28), Fraction(-4)))
    denominator_power: Gaussian = Fraction(1), Fraction(0)
    for m in range(2, maximum_m + 1):
        denominator_power = gaussian_multiply(denominator_power, inverse_denominator)
        endpoint_term = gaussian_multiply(endpoint, denominator_power)
        boundary = -endpoint_term[1] / Fraction(25 * (m - 1))
        recurrence = Fraction(-(2 * m - 3), 50 * (m - 1))
        values[m] = (
            boundary + recurrence * values[m - 1][0],
            recurrence * values[m - 1][1],
        )
    return values


def numerator_coefficients(exponent: int) -> list[int]:
    """Coefficients of (u^2 + 6u + 25)^exponent, low degree first."""
    coefficients = [1]
    for _ in range(exponent):
        updated = [0] * (len(coefficients) + 2)
        for index, coefficient in enumerate(coefficients):
            updated[index] += 25 * coefficient
            updated[index + 1] += 6 * coefficient
            updated[index + 2] += coefficient
        coefficients = updated
    return coefficients


def rational_form(family_a: int, family_b: int, index: int) -> PiForm:
    exponent = 2 * family_a * index
    maximum_m = 2 * family_b * index + 1
    maximum_k = 5 * family_a * index
    shift = exponent // 2
    coefficients = numerator_coefficients(exponent)

    previous = base_integrals(maximum_m)
    endpoint: Gaussian = Fraction(-1), Fraction(2)
    endpoint_square = gaussian_multiply(endpoint, endpoint)
    endpoint_power = endpoint
    total: PiForm = Fraction(0), Fraction(0)

    for k in range(maximum_k + 1):
        coefficient_index = k - shift
        if 0 <= coefficient_index < len(coefficients):
            total = pair_add(
                total,
                pair_scale(previous[maximum_m], coefficients[coefficient_index]),
            )
        if k == maximum_k:
            break

        endpoint_power = gaussian_multiply(endpoint_power, endpoint_square)
        next_k = k + 1
        current: list[PiForm] = [
            (Fraction(2) * endpoint_power[1] / Fraction(2 * next_k + 1), Fraction(0))
        ] + [(Fraction(0), Fraction(0))] * maximum_m
        for m in range(1, maximum_m + 1):
            current[m] = pair_add(previous[m - 1], pair_scale(previous[m], 25))
        previous = current
    return total


def primitive_form(constant: Fraction, pi_coefficient: Fraction) -> tuple[int, int]:
    denominator = math.lcm(constant.denominator, pi_coefficient.denominator)
    integer_a = constant.numerator * (denominator // constant.denominator)
    integer_b = pi_coefficient.numerator * (denominator // pi_coefficient.denominator)
    common = math.gcd(abs(integer_a), abs(integer_b))
    integer_a //= common
    integer_b //= common
    if integer_b > 0:
        integer_a = -integer_a
        integer_b = -integer_b
    return integer_a, integer_b


def evaluate_integer_polynomial(coefficients: list[int], value: int) -> int:
    result = 0
    for coefficient in coefficients:
        result = result * value + coefficient
    return result


def load_recurrence_coefficients(
    data_path: Path,
    families: list[tuple[int, int]],
) -> dict[tuple[int, int], list[tuple[list[int], list[int]]]]:
    """Load the three backward recurrence coefficients from the Maple database."""
    if not data_path.exists():
        return {}

    import sympy as sp

    source = data_path.read_text(encoding="ascii").replace("\\\n", "")
    matches = list(re.finditer(r"\((\d+),\s*(\d+)\)=", source))
    entries: dict[tuple[int, int], str] = {}
    for position, match in enumerate(matches):
        end = matches[position + 1].start() if position + 1 < len(matches) else source.find("]):", match.end())
        family = int(match.group(1)), int(match.group(2))
        entries[family] = source[match.end():end].rstrip(",")

    n, shift = sp.symbols("n N")
    result: dict[tuple[int, int], list[tuple[list[int], list[int]]]] = {}
    for family in families:
        expression_text = entries.get(family)
        if expression_text is None:
            continue
        operator = sp.sympify(
            expression_text.replace("^", "**"),
            locals={"n": n, "N": shift},
        )
        coefficient_data: list[tuple[list[int], list[int]]] = []
        for lag in range(1, 4):
            numerator, denominator = sp.fraction(sp.cancel(operator.coeff(shift, -lag)))
            numerator_coefficients = [int(value) for value in sp.Poly(numerator, n).all_coeffs()]
            denominator_coefficients = [int(value) for value in sp.Poly(denominator, n).all_coeffs()]
            coefficient_data.append((numerator_coefficients, denominator_coefficients))
        result[family] = coefficient_data
    return result


def recurrence_forms(
    family_a: int,
    family_b: int,
    count: int,
    coefficient_data: list[tuple[list[int], list[int]]],
) -> list[PiForm]:
    sequence = [rational_form(family_a, family_b, index) for index in range(min(count, 2) + 1)]
    for index in range(3, count + 1):
        multipliers = [
            Fraction(
                evaluate_integer_polynomial(numerator, index),
                evaluate_integer_polynomial(denominator, index),
            )
            for numerator, denominator in coefficient_data
        ]
        sequence.append((
            sum(multipliers[lag - 1] * sequence[index - lag][0] for lag in range(1, 4)),
            sum(multipliers[lag - 1] * sequence[index - lag][1] for lag in range(1, 4)),
        ))
    return sequence[1:]


def actual_log_weight(integer_a: int, integer_b: int) -> float:
    import mpmath as mp

    coefficient_digits = max(len(str(abs(integer_a))), len(str(abs(integer_b))))
    mp.mp.dps = max(100, 2 * coefficient_digits + 80)
    error = abs(mp.mpf(integer_a) + mp.mpf(integer_b) * mp.pi)
    if not error:
        raise ArithmeticError("linear-form error vanished at working precision")
    return float(mp.log(error))


def parse_families(specification: str) -> list[tuple[int, int]]:
    families: list[tuple[int, int]] = []
    for item in specification.split(","):
        left, right = item.split(":", 1)
        family = int(left), int(right)
        if family[0] <= 0 or family[1] <= 0:
            raise ValueError("family parameters must be positive")
        if math.gcd(*family) != 1:
            raise ValueError(f"family {item!r} is not primitive")
        families.append(family)
    return families


def generate(
    families: list[tuple[int, int]],
    count: int,
    recurrence_data: Path | None = None,
    skip_weights: bool = False,
) -> list[dict[str, int | float]]:
    forms: list[dict[str, int | float]] = []
    recurrences = (
        load_recurrence_coefficients(recurrence_data, families)
        if recurrence_data is not None
        else {}
    )
    for family_a, family_b in families:
        family = family_a, family_b
        if family in recurrences:
            rational_forms = recurrence_forms(
                family_a,
                family_b,
                count,
                recurrences[family],
            )
        else:
            rational_forms = [
                rational_form(family_a, family_b, index)
                for index in range(1, count + 1)
            ]
        for index, (constant, pi_coefficient) in enumerate(rational_forms, start=1):
            integer_a, integer_b = primitive_form(constant, pi_coefficient)
            forms.append({
                "index": 200_000_000 + family_a * 1_000_000 + family_b * 10_000 + index,
                "familyA": family_a,
                "familyB": family_b,
                "familyIndex": index,
                "A": integer_a,
                "B": integer_b,
                "logWeight": 0.0 if skip_weights else actual_log_weight(integer_a, integer_b),
            })
    return forms


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--families", default="2:3")
    parser.add_argument("--count", type=int, default=10)
    parser.add_argument("--stride", type=int, default=1)
    parser.add_argument(
        "--recurrence-data",
        type=Path,
        default=Path(__file__).with_name("SalikhovDataFile.txt"),
    )
    parser.add_argument("--direct", action="store_true")
    parser.add_argument("--skip-weights", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.count <= 0 or args.stride <= 0:
        raise ValueError("count and stride must be positive")
    forms = generate(
        parse_families(args.families),
        args.count,
        None if args.direct else args.recurrence_data,
        args.skip_weights,
    )
    if args.stride > 1:
        forms = [
            form
            for form in forms
            if (int(form["familyIndex"]) - 1) % args.stride == 0
            or int(form["familyIndex"]) == args.count
        ]
    if args.json:
        print(json.dumps(forms, separators=(",", ":")))
        return
    for form in forms:
        print(
            f"({form['familyA']},{form['familyB']})[{form['familyIndex']}] "
            f"A={form['A']} B={form['B']} log|A+B*pi|={form['logWeight']:.12f}"
        )


if __name__ == "__main__":
    main()
