#!/usr/bin/env python3
"""Exact finite checks for pi-log-bands.md. No digit files or floating point."""

from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path
from runpy import run_path


def mul(z, w):
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c


def powers(z, limit):
    value = (1, 0)
    for _ in range(limit + 1):
        yield value
        value = mul(value, z)


def dot(h, values):
    return sum(a * b for a, b in zip(h, values, strict=True))


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def coefficients():
    points = []
    for u, v in zip(powers((1, 3), 3), powers((3, -1), 3), strict=True):
        x, y = mul((3, -6), v)
        points.append((10 * u[0] + x, 10 * u[1] + y))
    check(points == [(13, -6), (13, 9), (-92, -6), (-362, -366)], points)
    for (a, b), (c, d) in combinations(points, 2):
        check(a * d != b * c, "collinear pair")
    for x, y in points:
        check((x % 15, y % 15) == (13, 9), "residue")
    return points


def partial_sums(limit):
    sums = [Fraction(0)]
    for k, (u, v) in enumerate(zip(powers((1, -3), limit), powers((3, -1), limit),
                                   strict=True)):
        if k:
            sums.append(sums[-1] + Fraction(-4 * (2 * u[1] + v[1]), k * 10**k))
    return sums


def main():
    points = coefficients()
    a = (50, -42, 9, -2)
    b = (-150, 168, -25, 7)
    for h, total in [(a, 15), (b, 0), ((50, 42, 13, 0), 105)]:
        check(sum(h) == total and all(dot(h, col) == 0 for col in zip(*points)), h)
    check(gcd(*b) == 1, "nonprimitive zero-sum relation")

    limit = 512
    sums = partial_sums(limit)
    pi_bounds = run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"]
    lower, upper = pi_bounds(limit // 2)
    check(0 < upper - lower < Fraction(1, 10 ** (limit // 2 + 20)), "Machin precision")
    cases = 0
    for m, phase in enumerate(powers((3, 1), limit)):
        if m < 8 or m % 4:
            continue
        # Divide (1) by 10^(d+delta); this checks every rescaling at once.
        scale = 10 ** (m // 2)
        radius = Fraction(1728, m * m)
        heads = [scale * sums[m - j] for j in range(4)]
        for head, c in zip(heads, points, strict=True):
            center = Fraction(4 * mul(c, phase)[0], 15 * m * scale)
            check(center - radius <= scale * lower - head
                  <= scale * upper - head <= center + radius, ("tail", m, c))
            cases += 1
        for h in (a, b):
            error = radius * sum(map(abs, h))
            value = dot(h, heads)
            check(value - error <= scale * sum(h) * lower
                  <= scale * sum(h) * upper <= value + error, ("relation", m, h))
    print(f"Verified {cases} tail intervals, {cases // 2} weighted intervals.")
    print("All 6 pairs independent over Q; attainable coefficient sums: 15 Z.")


if __name__ == "__main__":
    main()
