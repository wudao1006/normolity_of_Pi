#!/usr/bin/env python3
"""Weighted LLL/CVP search for prescribed Salikhov pi coefficients."""

from __future__ import annotations

import argparse
import json
import math
import random
import re
import subprocess
import sys
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction
from pathlib import Path

from fpylll import CVP, FPLLL, GSO, IntegerMatrix, LLL

sys.set_int_max_str_digits(0)


def xgcd(a: int, b: int) -> tuple[int, int, int]:
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def load_forms(count: int) -> list[dict[str, int | float]]:
    generator = Path(__file__).with_name("pi-linear-form-synth.js")
    completed = subprocess.run(
        ["node", str(generator), "json", str(count)],
        check=True,
        capture_output=True,
        text=True,
    )
    raw = json.loads(completed.stdout)
    return [
        {
            "index": int(item["index"]),
            "A": int(item["A"]),
            "B": int(item["B"]),
            "log_weight": float(item["logWeight"]),
        }
        for item in raw
    ]


def apply_actual_error_weights(
    forms: list[dict[str, int | float]],
    decimal_digits: int,
) -> None:
    import mpmath as mp

    mp.mp.dps = decimal_digits
    for form in forms:
        error = abs(mp.mpf(int(form["A"])) + mp.mpf(int(form["B"])) * mp.pi)
        if error == 0:
            raise ArithmeticError("actual linear-form error vanished at the requested precision")
        form["log_weight"] = float(mp.log(error))


def load_convergent_forms(
    requested_count: int,
    decimal_digits: int,
    stride: int,
) -> list[dict[str, int | float]]:
    generator = Path(__file__).with_name("pi-convergent-return.js")
    completed = subprocess.run(
        [
            "node",
            str(generator),
            "--json",
            str(requested_count),
            str(decimal_digits),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    raw = json.loads(completed.stdout)
    selected = raw[::stride]
    if raw and selected[-1] != raw[-1]:
        selected.append(raw[-1])
    return [
        {
            "index": 100000 + int(item["index"]),
            "A": -int(item["p"]),
            "B": int(item["q"]),
            "log_weight": 0.0,
        }
        for item in selected
    ]


def load_generalized_forms(
    families: str,
    count: int,
    stride: int,
    skip_weights: bool,
) -> list[dict[str, int | float]]:
    generator = Path(__file__).with_name("pi-generalized-salikhov.py")
    completed = subprocess.run(
        [
            sys.executable,
            str(generator),
            "--families",
            families,
            "--count",
            str(count),
            "--stride",
            str(stride),
            "--json",
        ] + (["--skip-weights"] if skip_weights else []),
        check=True,
        capture_output=True,
        text=True,
    )
    raw = json.loads(completed.stdout)
    return [
        {
            "index": int(item["index"]),
            "A": int(item["A"]),
            "B": int(item["B"]),
            "log_weight": float(item["logWeight"]),
        }
        for item in raw
    ]


def nearest_quotient(numerator: int, denominator: int) -> int:
    base = numerator // denominator
    return min(
        range(base - 2, base + 3),
        key=lambda value: abs(numerator - value * denominator),
    )


def balanced_particular(coefficients: list[int], target: int) -> list[int]:
    prefix_gcds: list[int] = []
    prefix = 0
    for coefficient in coefficients:
        prefix = math.gcd(prefix, coefficient)
        prefix_gcds.append(abs(prefix))
    if target % prefix_gcds[-1]:
        raise ValueError("target is outside the coefficient gcd")

    result = [0] * len(coefficients)
    residual = target
    for index in range(len(coefficients) - 1, 0, -1):
        current_gcd = prefix_gcds[index]
        previous_gcd = prefix_gcds[index - 1]
        modulus = previous_gcd // current_gcd
        reduced_coefficient = coefficients[index] // current_gcd
        reduced_residual = residual // current_gcd
        congruence_class = 0
        if modulus != 1:
            divisor, inverse, _ = xgcd(reduced_coefficient, modulus)
            if divisor != 1:
                raise ArithmeticError("noninvertible reduced coefficient")
            congruence_class = (reduced_residual * inverse) % modulus
        step_value = modulus * coefficients[index]
        step = nearest_quotient(
            residual - congruence_class * coefficients[index],
            step_value,
        )
        result[index] = congruence_class + step * modulus
        residual -= result[index] * coefficients[index]
        if residual % previous_gcd:
            raise ArithmeticError("balanced particular congruence failed")
    if residual % coefficients[0]:
        raise ArithmeticError("balanced particular final division failed")
    result[0] = residual // coefficients[0]
    return result


def kernel_basis(coefficients: list[int]) -> tuple[list[list[int]], int]:
    if not coefficients:
        raise ValueError("empty coefficient list")
    first_sign = 1 if coefficients[0] >= 0 else -1
    gcd_value = abs(coefficients[0])
    gcd_representation = [first_sign]
    basis: list[list[int]] = []

    for index in range(1, len(coefficients)):
        coefficient = coefficients[index]
        new_gcd, left, right = xgcd(gcd_value, coefficient)
        for row in basis:
            row.append(0)
        direction = [
            (coefficient // new_gcd) * value
            for value in gcd_representation
        ] + [-(gcd_value // new_gcd)]
        basis.append(direction)
        gcd_representation = [left * value for value in gcd_representation] + [right]
        gcd_value = new_gcd

    for row in basis:
        if sum(value * coefficient for value, coefficient in zip(row, coefficients)) != 0:
            raise ArithmeticError("invalid kernel basis")
    if sum(value * coefficient for value, coefficient in zip(gcd_representation, coefficients)) != gcd_value:
        raise ArithmeticError("invalid gcd representation")
    return basis, gcd_value


def integer_weight_scales(log_weights: list[float], alpha: float) -> list[int]:
    getcontext().prec = 120
    minimum = min(log_weights)
    scales: list[int] = []
    for log_weight in log_weights:
        exponent = Decimal(str(alpha * (log_weight - minimum)))
        value = exponent.exp().to_integral_value(rounding=ROUND_HALF_UP)
        scales.append(max(1, int(value)))
    return scales


def log_sum_exp(values: list[float]) -> float:
    finite = [value for value in values if math.isfinite(value)]
    if not finite:
        return -math.inf
    maximum = max(finite)
    return maximum + math.log(sum(math.exp(value - maximum) for value in finite))


def kernel_image_step(a_values: list[int], b_values: list[int]) -> tuple[int, int, int]:
    """Return gcd(B), gcd of 2x2 minors, and A(ker B)'s positive generator."""
    coefficient_gcd = math.gcd(*b_values)
    minor_gcd = 0
    for right in range(len(a_values)):
        for left in range(right):
            minor_gcd = math.gcd(
                minor_gcd,
                a_values[left] * b_values[right] - a_values[right] * b_values[left],
            )
    if not minor_gcd:
        return abs(coefficient_gcd), 0, 0
    image_step = abs(minor_gcd) // abs(coefficient_gcd)
    return abs(coefficient_gcd), abs(minor_gcd), image_step


def score(coefficients: list[int], log_weights: list[float]) -> float:
    return log_sum_exp([
        -math.inf if coefficient == 0 else math.log(abs(coefficient)) + log_weight
        for coefficient, log_weight in zip(coefficients, log_weights)
    ])


def refine_l1(
    coefficients: list[int],
    directions: list[list[int]],
    log_weights: list[float],
    passes: int,
) -> list[int]:
    current = coefficients[:]
    current_score = score(current, log_weights)
    for _ in range(passes):
        improved = False
        for direction in directions:
            points: list[tuple[Fraction, float]] = []
            for value, step, log_weight in zip(current, direction, log_weights):
                if step == 0:
                    continue
                points.append((
                    Fraction(-value, step),
                    log_weight + math.log(abs(step)),
                ))
            if not points:
                continue
            points.sort(key=lambda item: item[0])
            maximum_mass_log = max(item[1] for item in points)
            masses = [math.exp(item[1] - maximum_mass_log) for item in points]
            half = sum(masses) / 2
            cumulative = 0.0
            median = points[-1][0]
            for item, mass in zip(points, masses):
                cumulative += mass
                if cumulative >= half:
                    median = item[0]
                    break
            center = median.numerator // median.denominator
            for multiplier in range(center - 2, center + 4):
                if multiplier == 0:
                    continue
                candidate = [
                    value + multiplier * step
                    for value, step in zip(current, direction)
                ]
                candidate_score = score(candidate, log_weights)
                if candidate_score + 1e-12 < current_score:
                    current = candidate
                    current_score = candidate_score
                    improved = True
        if not improved:
            break
    return current


def refine_block_cvp(
    coefficients: list[int],
    matrix: IntegerMatrix,
    scales: list[int],
    log_weights: list[float],
    b_values: list[int],
    block_size: int,
    passes: int,
) -> list[int]:
    if block_size <= 1:
        return coefficients
    current = coefficients[:]
    current_score = score(current, log_weights)
    row_count = matrix.nrows
    block_size = min(block_size, row_count)
    stride = max(1, block_size // 2)
    for _ in range(passes):
        improved = False
        starts = list(range(0, max(1, row_count - block_size + 1), stride))
        last_start = row_count - block_size
        if starts[-1] != last_start:
            starts.append(last_start)
        for start in starts:
            rows = [
                [int(matrix[row, column]) for column in range(matrix.ncols)]
                for row in range(start, start + block_size)
            ]
            block = IntegerMatrix.from_matrix(rows)
            LLL.reduction(block, delta=0.99, eta=0.501)
            target = tuple(-value * scale for value, scale in zip(current, scales))
            block_gso = GSO.Mat(block, float_type="mpfr", update=True)
            block_coefficients = block_gso.babai(target)
            closest = block.multiply_left(block_coefficients)
            correction = []
            for coordinate, scale in zip(closest, scales):
                if coordinate % scale:
                    raise ArithmeticError("block CVP lost weight divisibility")
                correction.append(coordinate // scale)
            if sum(value * coefficient for value, coefficient in zip(correction, b_values)):
                raise ArithmeticError("block CVP output is outside the kernel")
            candidate = [
                value + delta
                for value, delta in zip(current, correction)
            ]
            candidate_score = score(candidate, log_weights)
            if candidate_score + 1e-12 < current_score:
                current = candidate
                current_score = candidate_score
                improved = True
        if not improved:
            break
    return current


def describe(
    label: str,
    coefficients: list[int],
    forms: list[dict[str, int | float]],
    target: int,
) -> None:
    b_values = [int(form["B"]) for form in forms]
    a_values = [int(form["A"]) for form in forms]
    log_weights = [float(form["log_weight"]) for form in forms]
    check = sum(value * coefficient for value, coefficient in zip(coefficients, b_values))
    if check != target:
        raise ArithmeticError(f"{label} misses target")
    nonzero = [index for index, value in enumerate(coefficients) if value]
    contributions = sorted(
        (
            math.log(abs(coefficients[index])) + log_weights[index],
            int(forms[index]["index"]),
            coefficients[index],
        )
        for index in nonzero
    )
    p_value = sum(value * coefficient for value, coefficient in zip(coefficients, a_values))
    print(f"{label} score: {score(coefficients, log_weights):.12f}")
    print(f"{label} nonzero coefficients: {len(nonzero)}")
    print(
        f"{label} nonzero index range: "
        f"{forms[nonzero[0]]['index']}..{forms[nonzero[-1]]['index']}"
    )
    print(f"{label} integer constant digits: {len(str(abs(p_value)))}")
    print(f"{label} largest contributions:")
    for log_contribution, form_index, coefficient in reversed(contributions[-6:]):
        text = str(coefficient)
        if len(text) > 70:
            text = f"[{len(str(abs(coefficient)))} digits]"
        print(
            f"  j={form_index} | coefficient={text} | "
            f"log contribution={log_contribution:.12f}"
        )


def run_lll_trial(
    forms: list[dict[str, int | float]],
    target: int,
    alpha: float,
    method: str,
    seed: int,
    jitter: float,
    refine_passes: int,
) -> tuple[list[int], int]:
    b_values = [int(form["B"]) for form in forms]
    log_weights = [float(form["log_weight"]) for form in forms]
    particular = balanced_particular(b_values, target)
    original_basis, gcd_value = kernel_basis(b_values)
    if target % gcd_value:
        raise ValueError("target is outside the selected coefficient gcd")
    random_generator = random.Random(seed)
    adjusted_log_weights = [
        value + random_generator.uniform(-jitter, jitter)
        for value in log_weights
    ]
    scales = integer_weight_scales(adjusted_log_weights, alpha)
    basis = [row[:] for row in original_basis]
    random_generator.shuffle(basis)
    weighted_basis = [
        [coordinate * scale for coordinate, scale in zip(row, scales)]
        for row in basis
    ]
    weighted_target = tuple(
        -coordinate * scale
        for coordinate, scale in zip(particular, scales)
    )
    matrix = IntegerMatrix.from_matrix(weighted_basis)
    LLL.reduction(matrix, delta=0.99, eta=0.501)
    if method == "babai":
        maximum_bits = max(
            abs(int(matrix[row, column])).bit_length()
            for row in range(matrix.nrows)
            for column in range(matrix.ncols)
        )
        FPLLL.set_precision(max(256, 2 * maximum_bits))
        gso = GSO.Mat(matrix, float_type="mpfr", update=True)
        lattice_coefficients = gso.babai(weighted_target)
        closest = matrix.multiply_left(lattice_coefficients)
    else:
        closest = CVP.closest_vector(matrix, weighted_target, method=method)
    correction = []
    for coordinate, scale in zip(closest, scales):
        if coordinate % scale:
            raise ArithmeticError("weighted lattice coordinate lost divisibility")
        correction.append(coordinate // scale)
    correction_check = sum(
        value * coefficient
        for value, coefficient in zip(correction, b_values)
    )
    if correction_check:
        raise ArithmeticError(
            f"CVP output is not in the coefficient kernel: {correction_check}"
        )
    candidate = [
        value + delta
        for value, delta in zip(particular, correction)
    ]
    directions: list[list[int]] = []
    for row in range(matrix.nrows):
        direction = []
        for column, scale in enumerate(scales):
            coordinate = int(matrix[row, column])
            if coordinate % scale:
                raise ArithmeticError("reduced basis lost weight divisibility")
            direction.append(coordinate // scale)
        directions.append(direction)
    return (
        refine_l1(candidate, directions, log_weights, refine_passes),
        max(len(str(value)) for value in scales),
    )


def prepare_lattice(
    forms: list[dict[str, int | float]],
    alpha: float,
    seed: int,
    jitter: float,
    boosts: dict[int, float],
    delta: float,
    lll_method: str,
    native_reduction: str,
    native_block: int,
    native_loops: int,
    native_precision: int,
    metric_log_weights: list[float] | None = None,
) -> dict[str, object]:
    b_values = [int(form["B"]) for form in forms]
    log_weights = [float(form["log_weight"]) for form in forms]
    original_basis, _ = kernel_basis(b_values)
    random_generator = random.Random(seed)
    metric_base = log_weights if metric_log_weights is None else metric_log_weights
    adjusted_log_weights = [
        value
        + boosts.get(int(form["index"]), 0.0)
        + random_generator.uniform(-jitter, jitter)
        for form, value in zip(forms, metric_base)
    ]
    scales = integer_weight_scales(adjusted_log_weights, alpha)
    basis = [row[:] for row in original_basis]
    random_generator.shuffle(basis)
    weighted_basis = [
        [coordinate * scale for coordinate, scale in zip(row, scales)]
        for row in basis
    ]
    matrix = IntegerMatrix.from_matrix(weighted_basis)
    input_bits = max(abs(value).bit_length() for row in weighted_basis for value in row)
    if lll_method == "default":
        LLL.reduction(matrix, delta=delta, eta=0.501)
    else:
        LLL.reduction(
            matrix,
            delta=delta,
            eta=0.501,
            method=lll_method,
            float_type="mpfr",
            precision=max(256, 2 * input_bits),
        )
    if native_reduction != "none":
        binary = Path("/tmp/fplll-local/root/usr/bin/fplll")
        if not binary.exists():
            raise FileNotFoundError("native fplll binary is not installed in /tmp/fplll-local")
        matrix_text = "[\n" + "\n".join(
            "[" + " ".join(str(int(matrix[row, column])) for column in range(matrix.ncols)) + "]"
            for row in range(matrix.nrows)
        ) + "\n]\n"
        command = [
            str(binary),
            "-a", native_reduction,
            "-m", "proved",
            "-f", "mpfr",
            "-p", str(native_precision),
        ]
        if native_reduction in {"bkz", "sdb", "sld"}:
            command.extend(["-b", str(native_block), "-bkzmaxloops", str(native_loops)])
        environment = dict(**__import__("os").environ)
        environment["LD_LIBRARY_PATH"] = "/tmp/fplll-local/root/usr/lib/x86_64-linux-gnu"
        completed = subprocess.run(
            command,
            input=matrix_text,
            text=True,
            capture_output=True,
            check=True,
            env=environment,
        )
        rows = [
            [int(value) for value in match.split()]
            for match in re.findall(r"\[([^\[\]]+)\]", completed.stdout)
        ]
        if len(rows) != matrix.nrows or any(len(row) != matrix.ncols for row in rows):
            raise ArithmeticError("could not parse native fplll output")
        matrix = IntegerMatrix.from_matrix(rows)
    maximum_bits = max(
        abs(int(matrix[row, column])).bit_length()
        for row in range(matrix.nrows)
        for column in range(matrix.ncols)
    )
    FPLLL.set_precision(max(256, 2 * maximum_bits))
    gso = GSO.Mat(matrix, float_type="mpfr", flags=GSO.ROW_EXPO, update=True)
    gso_logs = []
    for index in range(matrix.nrows):
        mantissa, exponent = gso.get_r_exp(index, index)
        gso_logs.append(0.5 * (math.log(abs(mantissa)) + exponent * math.log(2)))
    directions: list[list[int]] = []
    for row in range(matrix.nrows):
        direction = []
        for column, scale in enumerate(scales):
            coordinate = int(matrix[row, column])
            if coordinate % scale:
                raise ArithmeticError("reduced basis lost weight divisibility")
            direction.append(coordinate // scale)
        directions.append(direction)
    return {
        "b_values": b_values,
        "log_weights": log_weights,
        "scales": scales,
        "matrix": matrix,
        "gso": gso,
        "gso_logs": gso_logs,
        "directions": directions,
        "native_precision": native_precision,
    }


def solve_prepared_lattice(
    prepared: dict[str, object],
    target: int,
    method: str,
    refine_passes: int,
    block_cvp: int,
    block_passes: int,
) -> list[int]:
    b_values = prepared["b_values"]
    log_weights = prepared["log_weights"]
    scales = prepared["scales"]
    matrix = prepared["matrix"]
    gso = prepared["gso"]
    directions = prepared["directions"]
    native_precision = prepared["native_precision"]
    assert isinstance(b_values, list)
    assert isinstance(log_weights, list)
    assert isinstance(scales, list)
    assert isinstance(matrix, IntegerMatrix)
    particular = balanced_particular(b_values, target)
    weighted_target = tuple(
        -coordinate * scale
        for coordinate, scale in zip(particular, scales)
    )
    if method == "babai":
        lattice_coefficients = gso.babai(weighted_target)
        closest = matrix.multiply_left(lattice_coefficients)
    elif method == "native":
        binary = Path("/tmp/fplll-local/root/usr/bin/fplll")
        if not binary.exists():
            raise FileNotFoundError("native fplll binary is not installed")
        matrix_text = "[" + "".join(
            "[" + " ".join(str(int(matrix[row, column])) for column in range(matrix.ncols)) + "]"
            for row in range(matrix.nrows)
        ) + "]"
        target_text = "[" + " ".join(str(value) for value in weighted_target) + "]"
        environment = dict(**__import__("os").environ)
        environment["LD_LIBRARY_PATH"] = "/tmp/fplll-local/root/usr/lib/x86_64-linux-gnu"
        completed = subprocess.run(
            [
                str(binary),
                "-a", "cvp",
                "-m", "proved",
                "-f", "mpfr",
                "-p", str(native_precision),
            ],
            input=matrix_text + target_text + "\n",
            text=True,
            capture_output=True,
            check=True,
            env=environment,
        )
        matches = re.findall(r"\[([^\[\]]+)\]", completed.stdout)
        if len(matches) != 1:
            raise ArithmeticError("could not parse native CVP output")
        closest = tuple(int(value) for value in matches[0].split())
    else:
        closest = CVP.closest_vector(matrix, weighted_target, method=method)
    correction = []
    for coordinate, scale in zip(closest, scales):
        if coordinate % scale:
            raise ArithmeticError("weighted lattice coordinate lost divisibility")
        correction.append(coordinate // scale)
    if sum(value * coefficient for value, coefficient in zip(correction, b_values)):
        raise ArithmeticError("cached CVP output is outside the coefficient kernel")
    candidate = [
        value + delta
        for value, delta in zip(particular, correction)
    ]
    candidate = refine_l1(candidate, directions, log_weights, refine_passes)
    candidate = refine_block_cvp(
        candidate,
        matrix,
        scales,
        log_weights,
        b_values,
        block_cvp,
        block_passes,
    )
    return refine_l1(candidate, directions, log_weights, refine_passes)


def kannan_embedding_candidates(
    prepared: dict[str, object],
    affine_candidate: list[int],
    target: int,
    delta: float,
    embedding_range: int,
    embedding_step: int,
) -> list[list[int]]:
    b_values = prepared["b_values"]
    scales = prepared["scales"]
    matrix = prepared["matrix"]
    assert isinstance(b_values, list)
    assert isinstance(scales, list)
    assert isinstance(matrix, IntegerMatrix)
    scaled_candidate = [
        value * scale
        for value, scale in zip(affine_candidate, scales)
    ]
    squared_norm = sum(value * value for value in scaled_candidate)
    base = max(1, math.isqrt(squared_norm))
    candidates: list[list[int]] = []
    for offset in range(-embedding_range, embedding_range + 1, embedding_step):
        embedding_scale = base << offset if offset >= 0 else max(1, base >> -offset)
        rows = [
            [int(matrix[row, column]) for column in range(matrix.ncols)] + [0]
            for row in range(matrix.nrows)
        ]
        rows.append([*scaled_candidate, embedding_scale])
        embedded = IntegerMatrix.from_matrix(rows)
        LLL.reduction(embedded, delta=delta, eta=0.501)
        for row in range(embedded.nrows):
            last = int(embedded[row, embedded.ncols - 1])
            if abs(last) != embedding_scale:
                continue
            sign = 1 if last > 0 else -1
            candidate = []
            valid = True
            for column, scale in enumerate(scales):
                coordinate = sign * int(embedded[row, column])
                if coordinate % scale:
                    valid = False
                    break
                candidate.append(coordinate // scale)
            if not valid:
                continue
            if sum(value * coefficient for value, coefficient in zip(candidate, b_values)) != target:
                continue
            candidates.append(candidate)
    return candidates


def last_dual_lower_bound(
    prepared: dict[str, object],
    target: int,
) -> tuple[float, float, float, float]:
    b_values = prepared["b_values"]
    log_weights = prepared["log_weights"]
    scales = prepared["scales"]
    gso = prepared["gso"]
    gso_logs = prepared["gso_logs"]
    assert isinstance(b_values, list)
    assert isinstance(log_weights, list)
    assert isinstance(scales, list)
    assert isinstance(gso_logs, list)
    particular = balanced_particular(b_values, target)
    weighted_target = tuple(
        -value * scale
        for value, scale in zip(particular, scales)
    )
    coordinates = gso.from_canonical(weighted_target)
    last_coordinate = float(coordinates[-1])
    phase_distance = abs(last_coordinate - round(last_coordinate))
    if phase_distance == 0:
        return 0.0, gso_logs[-1], -math.inf, -math.inf
    log_metric_factor = min(
        log_weight - math.log(scale)
        for log_weight, scale in zip(log_weights, scales)
    )
    log_lower_bound = (
        math.log(phase_distance)
        + gso_logs[-1]
        + log_metric_factor
    )
    return phase_distance, gso_logs[-1], log_metric_factor, log_lower_bound


def log_positive_integer(value: int) -> float:
    text = str(abs(value))
    take = min(16, len(text))
    return math.log(int(text[:take])) + (len(text) - take) * math.log(10)


def exact_last_dual_lower_bound(
    prepared: dict[str, object],
    target: int,
) -> tuple[int, int, int, int, float, float]:
    from sympy import Matrix

    b_values = prepared["b_values"]
    log_weights = prepared["log_weights"]
    scales = prepared["scales"]
    matrix = prepared["matrix"]
    assert isinstance(b_values, list)
    assert isinstance(log_weights, list)
    assert isinstance(scales, list)
    assert isinstance(matrix, IntegerMatrix)
    exact_matrix = Matrix([
        [int(matrix[row, column]) for column in range(matrix.ncols)]
        for row in range(matrix.nrows)
    ])
    particular = balanced_particular(b_values, target)
    weighted_target = Matrix([
        -value * scale
        for value, scale in zip(particular, scales)
    ])
    gram = exact_matrix * exact_matrix.T
    target_products = exact_matrix * weighted_target
    unit_last = Matrix([0] * (gram.rows - 1) + [1])
    dual_coordinates = gram.inv(method="DM") * unit_last
    phase = (target_products.T * dual_coordinates)[0]
    phase_distance = abs(phase - phase.round())
    dual_norm_squared = dual_coordinates[-1]
    lower_squared = phase_distance * phase_distance / dual_norm_squared
    scaled_log_lower = 0.5 * (
        log_positive_integer(int(lower_squared.p))
        - log_positive_integer(int(lower_squared.q))
    )
    log_metric_factor = min(
        log_weight - math.log(scale)
        for log_weight, scale in zip(log_weights, scales)
    )
    original_log_lower = scaled_log_lower + log_metric_factor
    return (
        len(str(abs(int(phase.p)))),
        len(str(abs(int(phase.q)))),
        len(str(abs(int(lower_squared.p)))),
        len(str(abs(int(lower_squared.q)))),
        scaled_log_lower,
        original_log_lower,
    )


def scan_exact_last_dual_character(
    prepared: dict[str, object],
    maximum_exponent: int,
    target_shift: int,
) -> None:
    from sympy import Matrix

    b_values = prepared["b_values"]
    log_weights = prepared["log_weights"]
    scales = prepared["scales"]
    matrix = prepared["matrix"]
    assert isinstance(b_values, list)
    assert isinstance(log_weights, list)
    assert isinstance(scales, list)
    assert isinstance(matrix, IntegerMatrix)
    coefficient_gcd = 0
    for value in b_values:
        coefficient_gcd = math.gcd(coefficient_gcd, value)
    if any((10 ** exponent - target_shift) % coefficient_gcd for exponent in range(1, 3)):
        raise ValueError("target family is not always divisible by the coefficient gcd")

    exact_matrix = Matrix([
        [int(matrix[row, column]) for column in range(matrix.ncols)]
        for row in range(matrix.nrows)
    ])
    gram = exact_matrix * exact_matrix.T
    unit_last = Matrix([0] * (gram.rows - 1) + [1])
    dual_coordinates = gram.inv(method="DM") * unit_last
    gcd_particular = balanced_particular(b_values, coefficient_gcd)
    gcd_target = Matrix([
        -value * scale
        for value, scale in zip(gcd_particular, scales)
    ])
    beta = (exact_matrix * gcd_target).dot(dual_coordinates)
    beta_numerator = int(beta.p)
    beta_denominator = int(beta.q)
    dual_norm_squared = dual_coordinates[-1]
    norm_log = 0.5 * (
        log_positive_integer(int(dual_norm_squared.p))
        - log_positive_integer(int(dual_norm_squared.q))
    )
    log_metric_factor = min(
        log_weight - math.log(scale)
        for log_weight, scale in zip(log_weights, scales)
    )

    modulus = coefficient_gcd * beta_denominator
    power = 10 % modulus
    records: list[tuple[int, float, int]] = []
    best_log = math.inf
    for exponent in range(1, maximum_exponent + 1):
        quotient_modulus = ((power - target_shift) // coefficient_gcd) % beta_denominator
        residue = (quotient_modulus * beta_numerator) % beta_denominator
        residue = min(residue, beta_denominator - residue)
        if residue == 0:
            log_lower = -math.inf
        else:
            log_phase = (
                log_positive_integer(residue)
                - log_positive_integer(beta_denominator)
            )
            log_lower = log_phase - norm_log + log_metric_factor
        if log_lower < best_log:
            best_log = log_lower
            records.append((exponent, log_lower, residue))
        power = (power * 10) % modulus

    print(f"dual character numerator/denominator digits: {len(str(abs(beta_numerator)))}/{len(str(beta_denominator))}")
    print(f"dual-character scan exponents: 1..{maximum_exponent}")
    print(f"dual-character record improvements: {len(records)}")
    for exponent, log_lower, residue in records[-15:]:
        print(
            f"  n={exponent} | log L2 lower bound={log_lower:.12f} | "
            f"residue digits={len(str(residue)) if residue else 1}"
        )
    print(f"minimum scanned dual log lower bound: {best_log:.12f}")
    print(f"dual obstruction remains above zero: {best_log >= 0}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("decimal_exponent", type=int)
    parser.add_argument("form_count", type=int)
    parser.add_argument("target_shift", type=int, nargs="?", default=-5)
    parser.add_argument("--alpha", type=float, default=1.0)
    parser.add_argument("--actual-weights", type=int, default=0)
    parser.add_argument("--add-convergents", type=int, default=0)
    parser.add_argument("--convergent-digits", type=int, default=2000)
    parser.add_argument("--convergent-stride", type=int, default=20)
    parser.add_argument("--generalized-families", default="")
    parser.add_argument("--generalized-count", type=int, default=0)
    parser.add_argument("--generalized-stride", type=int, default=1)
    parser.add_argument("--irls", type=int, default=0)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--trials", type=int, default=1)
    parser.add_argument("--jitter", type=float, default=0.0)
    parser.add_argument("--refine-passes", type=int, default=3)
    parser.add_argument("--block-cvp", type=int, default=0)
    parser.add_argument("--block-passes", type=int, default=1)
    parser.add_argument("--pool-size", type=int, default=80)
    parser.add_argument("--pool-passes", type=int, default=10)
    parser.add_argument("--delta", type=float, default=0.99)
    parser.add_argument(
        "--lll-method",
        choices=("default", "proved", "heuristic", "fast", "wrapper"),
        default="default",
    )
    parser.add_argument("--gso-spectrum", action="store_true")
    parser.add_argument(
        "--native-reduction",
        choices=("none", "bkz", "sdb", "sld"),
        default="none",
    )
    parser.add_argument("--native-block", type=int, default=10)
    parser.add_argument("--native-loops", type=int, default=2)
    parser.add_argument("--native-precision", type=int, default=10000)
    parser.add_argument("--embedding-range", type=int, default=0)
    parser.add_argument("--embedding-step", type=int, default=2)
    parser.add_argument("--dual-bound", action="store_true")
    parser.add_argument("--exact-dual", action="store_true")
    parser.add_argument("--dual-scan", type=int, default=0)
    parser.add_argument("--covering-bound", action="store_true")
    parser.add_argument("--target-scan", type=int, default=0)
    parser.add_argument("--target-scan-start", type=int, default=1)
    parser.add_argument(
        "--scan-refine-top",
        type=int,
        default=0,
        help="during a target scan, fully refine only this many best Babai candidates",
    )
    parser.add_argument("--scan-report-top", type=int, default=0)
    parser.add_argument("--first-cap", type=int, default=-1)
    parser.add_argument("--second-cap", type=int, default=-1)
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--print-coefficients", action="store_true")
    parser.add_argument(
        "--boost",
        action="append",
        default=[],
        help="extra log weight as INDEX:VALUE; may be repeated",
    )
    parser.add_argument(
        "--method",
        choices=("babai", "fast", "proved", "native"),
        default="babai",
    )
    args = parser.parse_args()
    boosts: dict[int, float] = {}
    for specification in args.boost:
        index_text, value_text = specification.split(":", 1)
        boosts[int(index_text)] = float(value_text)

    forms = load_forms(args.form_count)
    if args.generalized_families:
        if args.generalized_count <= 0:
            raise ValueError("--generalized-count must be positive")
        generalized_forms = load_generalized_forms(
            args.generalized_families,
            args.generalized_count,
            args.generalized_stride,
            bool(args.actual_weights),
        )
        forms.extend(generalized_forms)
        forms.sort(key=lambda form: abs(int(form["B"])))
        print(f"additional generalized Salikhov forms: {len(generalized_forms)}")
    if args.add_convergents:
        convergent_forms = load_convergent_forms(
            args.add_convergents,
            args.convergent_digits,
            args.convergent_stride,
        )
        forms.extend(convergent_forms)
        forms.sort(key=lambda form: abs(int(form["B"])))
        print(f"additional convergent forms: {len(convergent_forms)}")
    if args.actual_weights:
        apply_actual_error_weights(forms, args.actual_weights)
    if args.target_scan:
        if not 1 <= args.target_scan_start <= args.target_scan:
            raise ValueError("target scan start must be between 1 and target scan end")
        scan_log_weights = [float(form["log_weight"]) for form in forms]
        scan_prepared = prepare_lattice(
            forms,
            args.alpha,
            args.seed,
            args.jitter,
            boosts,
            args.delta,
            args.lll_method,
            args.native_reduction,
            args.native_block,
            args.native_loops,
            args.native_precision,
        )
        scan_candidates: list[tuple[float, int]] = []
        scan_scores: dict[int, float] = {}
        rough_refine_passes = 0 if args.scan_refine_top else args.refine_passes
        scan_range = range(args.target_scan_start, args.target_scan + 1)
        for exponent in scan_range:
            scan_target = 10 ** exponent - args.target_shift
            candidate = solve_prepared_lattice(
                scan_prepared,
                scan_target,
                "babai",
                rough_refine_passes,
                args.block_cvp,
                args.block_passes,
            )
            candidate_score = score(candidate, scan_log_weights)
            scan_candidates.append((candidate_score, exponent))
            scan_scores[exponent] = candidate_score

        if args.scan_refine_top:
            refinement_count = min(args.scan_refine_top, len(scan_candidates))
            selected_exponents = {
                exponent
                for _, exponent in sorted(scan_candidates)[:refinement_count]
            }
            for exponent in selected_exponents:
                scan_target = 10 ** exponent - args.target_shift
                candidate = solve_prepared_lattice(
                    scan_prepared,
                    scan_target,
                    "babai",
                    args.refine_passes,
                    args.block_cvp,
                    args.block_passes,
                )
                scan_scores[exponent] = score(candidate, scan_log_weights)
            print(
                f"target scan refinement: {refinement_count} best Babai candidates "
                f"with {args.refine_passes} passes"
            )

        best_scan_score = math.inf
        records: list[tuple[int, float]] = []
        negative: list[tuple[int, float]] = []
        for exponent in scan_range:
            candidate_score = scan_scores[exponent]
            if candidate_score < best_scan_score:
                best_scan_score = candidate_score
                records.append((exponent, candidate_score))
            if candidate_score < 0:
                negative.append((exponent, candidate_score))
        print(f"target scan exponents: {args.target_scan_start}..{args.target_scan}")
        print(f"target scan record improvements: {records}")
        if args.scan_report_top:
            print(
                "target scan best scores: "
                + str(sorted(
                    ((score_value, exponent) for exponent, score_value in scan_scores.items())
                )[:args.scan_report_top])
            )
        if not args.quiet:
            print(f"negative-score exponents: {negative}")
        print(f"minimum target-scan score: {best_scan_score:.12f}")
        return
    b_values = [int(form["B"]) for form in forms]
    log_weights = [float(form["log_weight"]) for form in forms]
    target = 10 ** args.decimal_exponent - args.target_shift
    if args.covering_bound:
        covering_prepared = prepare_lattice(
            forms,
            args.alpha,
            args.seed,
            args.jitter,
            boosts,
            args.delta,
            args.lll_method,
            args.native_reduction,
            args.native_block,
            args.native_loops,
            args.native_precision,
        )
        directions = covering_prepared["directions"]
        assert isinstance(directions, list)
        direction_scores = [
            score(direction, log_weights)
            for direction in directions
        ]
        covering_log = log_sum_exp(direction_scores) - math.log(2)
        real_solution_log = min(
            math.log(abs(target)) + log_weight - math.log(abs(b_value))
            for b_value, log_weight in zip(b_values, log_weights)
            if b_value
        )
        total_bound_log = log_sum_exp([covering_log, real_solution_log])
        a_values = [int(form["A"]) for form in forms]
        gcd_value, minor_gcd, image_step = kernel_image_step(a_values, b_values)
        print(f"covering kernel rank: {len(directions)}")
        print(f"coefficient gcd: {gcd_value}")
        print(f"2x2-minor gcd: {minor_gcd}")
        print(f"kernel integer-image step: {image_step}")
        print(f"log weighted L1 covering-radius bound: {covering_log:.12f}")
        if image_step:
            invariant_lower_log = math.log(image_step / 2)
            print(f"log invariant covering lower bound: {invariant_lower_log:.12f}")
            print(f"log basis-bound gap above invariant: {covering_log - invariant_lower_log:.12f}")
        print(f"log best real-solution contribution: {real_solution_log:.12f}")
        print(f"log universal target bound: {total_bound_log:.12f}")
        if covering_log < 0:
            best_ratio_log = min(
                log_weight - math.log(abs(b_value))
                for b_value, log_weight in zip(b_values, log_weights)
                if b_value
            )
            log_capacity = math.log1p(-math.exp(covering_log)) - best_ratio_log
            print(f"certified log10 target capacity below error 1: {log_capacity / math.log(10):.6f}")
        else:
            print("certified target capacity below error 1: none")
        return
    particular = balanced_particular(b_values, target)
    original_basis, gcd_value = kernel_basis(b_values)
    if target % gcd_value:
        raise ValueError("target is outside the full coefficient gcd")
    print(f"forms: {args.form_count}")
    print(f"target: 10^{args.decimal_exponent} - ({args.target_shift})")
    print(f"coefficient gcd: {gcd_value}")
    print(f"weight alpha: {args.alpha}")
    print(
        "weight source: "
        + (f"actual errors at {args.actual_weights} digits" if args.actual_weights else "asymptotic proxy")
    )
    print(f"LLL seed, trials, and log-weight jitter: {args.seed}, {args.trials}, {args.jitter}")
    describe("balanced", particular, forms, target)
    best_candidate: list[int] | None = None
    best_score = math.inf
    best_trial = -1
    candidate_pool: list[tuple[float, list[int]]] = []
    prefixes: list[tuple[int, ...] | None] = [None]
    if args.first_cap >= 0:
        first_suffix_gcd = 0
        for coefficient in b_values[1:]:
            first_suffix_gcd = math.gcd(first_suffix_gcd, coefficient)
        first_values = [
            (value,)
            for value in range(-args.first_cap, args.first_cap + 1)
            if (target - value * b_values[0]) % first_suffix_gcd == 0
        ]
        print(
            f"feasible fixed first coefficients in [-{args.first_cap},{args.first_cap}]: "
            f"{[value[0] for value in first_values]}"
        )
        prefixes = first_values
    if args.second_cap >= 0:
        if args.first_cap < 0:
            raise ValueError("--second-cap requires --first-cap")
        second_suffix_gcd = 0
        for coefficient in b_values[2:]:
            second_suffix_gcd = math.gcd(second_suffix_gcd, coefficient)
        second_divisor = math.gcd(b_values[1], second_suffix_gcd)
        second_modulus = second_suffix_gcd // second_divisor
        if second_modulus == 1:
            second_inverse = 0
        else:
            divisor, second_inverse, _ = xgcd(
                b_values[1] // second_divisor,
                second_modulus,
            )
            if divisor != 1:
                raise ArithmeticError("invalid second-prefix inverse")
        pairs: list[tuple[int, int]] = []
        for (first_value,) in prefixes:
            residual = target - first_value * b_values[0]
            if residual % second_divisor:
                continue
            second_base = 0 if second_modulus == 1 else (
                (residual // second_divisor) * second_inverse
            ) % second_modulus
            minimum_step = (-args.second_cap - second_base + second_modulus - 1) // second_modulus
            maximum_step = (args.second_cap - second_base) // second_modulus
            for step in range(minimum_step, maximum_step + 1):
                pairs.append((first_value, second_base + step * second_modulus))
        prefixes = pairs
        print(
            f"feasible fixed first-two pairs inside caps: {len(prefixes)}"
        )
        if len(prefixes) <= 30:
            print(f"pairs: {prefixes}")
    if prefixes != [None]:
        free_prepared = prepare_lattice(
            forms,
            args.alpha,
            args.seed,
            args.jitter,
            boosts,
            args.delta,
            args.lll_method,
            args.native_reduction,
            args.native_block,
            args.native_loops,
            args.native_precision,
        )
        free_candidate = solve_prepared_lattice(
            free_prepared,
            target,
            args.method,
            args.refine_passes,
            args.block_cvp,
            args.block_passes,
        )
        free_score = score(free_candidate, log_weights)
        candidate_pool.append((free_score, free_candidate))
        best_candidate = free_candidate
        best_score = free_score
        best_trial = args.seed
        print(f"unconstrained comparison score: {free_score:.12f}")
    prefix_length = 0 if prefixes[0] is None else len(prefixes[0])
    selected_forms = forms[prefix_length:]
    for trial in range(args.trials):
        trial_seed = args.seed + trial
        prepared = prepare_lattice(
            selected_forms,
            args.alpha,
            trial_seed,
            args.jitter,
            boosts,
            args.delta,
            args.lll_method,
            args.native_reduction,
            args.native_block,
            args.native_loops,
            args.native_precision,
        )
        prepared_scales = prepared["scales"]
        assert isinstance(prepared_scales, list)
        scale_digits = max(len(str(value)) for value in prepared_scales)
        if args.gso_spectrum and trial == 0:
            gso_logs = prepared["gso_logs"]
            assert isinstance(gso_logs, list)
            print(
                "GSO log-length spectrum: "
                + ", ".join(f"{value:.3f}" for value in gso_logs)
            )
        for prefix in prefixes:
            selected_target = target - sum(
                value * b_values[index]
                for index, value in enumerate(prefix or ())
            )
            suffix_candidate = solve_prepared_lattice(
                prepared,
                selected_target,
                args.method,
                args.refine_passes,
                args.block_cvp,
                args.block_passes,
            )
            candidate = (
                suffix_candidate
                if prefix is None
                else [*prefix, *suffix_candidate]
            )
            candidate_score = score(candidate, log_weights)
            candidate_pool.append((candidate_score, candidate))
            prefix_label = "free" if prefix is None else str(prefix)
            if not args.quiet:
                print(
                    f"prefix={prefix_label}, trial {trial_seed}: "
                    f"score={candidate_score:.12f}, scale_digits={scale_digits}"
                )
            if candidate_score < best_score:
                best_candidate = candidate
                best_score = candidate_score
                best_trial = trial_seed
    if best_candidate is None:
        raise ArithmeticError("LLL search produced no candidate")
    if args.embedding_range > 0:
        embedding_prepared = prepare_lattice(
            forms,
            args.alpha,
            args.seed,
            args.jitter,
            boosts,
            args.delta,
            args.lll_method,
            args.native_reduction,
            args.native_block,
            args.native_loops,
            args.native_precision,
        )
        embedding_candidates = kannan_embedding_candidates(
            embedding_prepared,
            best_candidate,
            target,
            args.delta,
            args.embedding_range,
            args.embedding_step,
        )
        print(f"Kannan embedding candidates: {len(embedding_candidates)}")
        for candidate in embedding_candidates:
            candidate_score = score(candidate, log_weights)
            candidate_pool.append((candidate_score, candidate))
            if candidate_score < best_score:
                best_candidate = candidate
                best_score = candidate_score
    if args.dual_bound or args.exact_dual or args.dual_scan:
        dual_prepared = prepare_lattice(
            forms,
            args.alpha,
            args.seed,
            0.0,
            boosts,
            args.delta,
            args.lll_method,
            args.native_reduction,
            args.native_block,
            args.native_loops,
            args.native_precision,
        )
        phase, last_gso_log, metric_factor, dual_lower = last_dual_lower_bound(
            dual_prepared,
            target,
        )
        print(f"last-dual phase distance: {phase:.15f}")
        print(f"last GSO log length in integer metric: {last_gso_log:.12f}")
        print(f"log conversion factor to original weights: {metric_factor:.12f}")
        print(f"last-dual log L2 lower bound: {dual_lower:.12f}")
        print(f"triangle score below zero excluded by dual bound: {dual_lower >= 0}")
        if args.exact_dual:
            (
                phase_numerator_digits,
                phase_denominator_digits,
                lower_numerator_digits,
                lower_denominator_digits,
                exact_scaled_lower,
                exact_original_lower,
            ) = exact_last_dual_lower_bound(dual_prepared, target)
            print(
                "exact phase numerator/denominator digits: "
                f"{phase_numerator_digits}/{phase_denominator_digits}"
            )
            print(
                "exact scaled lower-square numerator/denominator digits: "
                f"{lower_numerator_digits}/{lower_denominator_digits}"
            )
            print(f"exact-rational scaled log L2 lower bound: {exact_scaled_lower:.12f}")
            print(f"exact-rational converted log L2 lower bound: {exact_original_lower:.12f}")
        if args.dual_scan:
            scan_exact_last_dual_character(
                dual_prepared,
                args.dual_scan,
                args.target_shift,
            )
    if args.irls:
        irls_candidate = best_candidate
        for iteration in range(1, args.irls + 1):
            metric_log_weights = [
                0.5 * (
                    log_weight
                    - log_positive_integer(abs(coefficient) + 1)
                )
                for coefficient, log_weight in zip(irls_candidate, log_weights)
            ]
            irls_prepared = prepare_lattice(
                forms,
                1.0,
                args.seed + iteration,
                0.0,
                {},
                args.delta,
                args.lll_method,
                args.native_reduction,
                args.native_block,
                args.native_loops,
                args.native_precision,
                metric_log_weights,
            )
            irls_candidate = solve_prepared_lattice(
                irls_prepared,
                target,
                "babai",
                args.refine_passes,
                args.block_cvp,
                args.block_passes,
            )
            irls_score = score(irls_candidate, log_weights)
            candidate_pool.append((irls_score, irls_candidate))
            print(f"IRLS iteration {iteration}: score={irls_score:.12f}")
            if irls_score < best_score:
                best_candidate = irls_candidate
                best_score = irls_score
    candidate_pool.sort(key=lambda item: item[0])
    pooled_directions = [
        [value - base for value, base in zip(candidate, best_candidate)]
        for _, candidate in candidate_pool[1:args.pool_size]
        if candidate != best_candidate
    ]
    if pooled_directions:
        pooled = refine_l1(
            best_candidate,
            pooled_directions,
            log_weights,
            args.pool_passes,
        )
        pooled_score = score(pooled, log_weights)
        print(f"pooled-direction score: {pooled_score:.12f}")
        if pooled_score < best_score:
            best_candidate = pooled
            best_score = pooled_score
    print(f"best trial: {best_trial}")
    describe("lll-best", best_candidate, forms, target)
    if args.print_coefficients:
        print("candidate coefficients JSON: " + json.dumps(best_candidate))


if __name__ == "__main__":
    main()
