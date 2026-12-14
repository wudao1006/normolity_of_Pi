#!/usr/bin/env python3
"""Rational interval audit of the adjacent arctangent constraints."""

from fractions import Fraction
from itertools import product
from pathlib import Path
from runpy import run_path

tools = run_path(str(Path(__file__).with_name("pi-atan-orbit.py")))
require, ilog = tools["require"], tools["ilog"]
pi_bounds = run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"]


def sigma(m):
    return (-1)**((m + 1) // 2)


def width(m):
    j = m + 2
    return (Fraction(8, 3**j) + Fraction(4, 7**j)) / j


def critical(m):
    value = width(m - 2)
    return ilog(value.denominator // value.numerator, 7)


def distance(x, grid):
    return min(x % grid, (-x) % grid)


def prepare(limit):
    partial = Fraction(0)
    sums, choices = {}, []
    for m in range(1, limit + 1, 2):
        partial += sigma(m - 2) * width(m - 2)
        sums[m] = partial
        if m < 9:
            continue
        h = Fraction(1, 7**(critical(m + 2) + 1))
        require(h < width(m) <= 7 * h, ("critical step", m))
        require(9 * width(m + 2) < width(m) < 11 * width(m + 2), ("ratio", m))
        if 25 * h <= 21 * width(m):
            if choices:
                prior, old = choices[-1]
                require(m - prior <= 4 and 7 * h <= old <= 343 * h, ("step gap", m))
            choices.append((m, h))
    return sums, choices


def construct(bits, pi, sums, choices):
    lower, upper = pi
    moves = {}
    index = 0
    for r, bit in enumerate(bits):
        grid = Fraction(1, 10**(7 * r + 6))
        while choices[index][1] > grid / 2:
            index += 1
        m, h = choices[index]
        require(grid / 686 < h <= grid / 2, ("grid", r))
        # One candidate must work for the entire interval and all future moves.
        for change in (Fraction(0), -sigma(m) * h):
            gap = distance(lower + change, grid) - (upper - lower)
            if gap > 5 * h / 12:
                break
        else:
            raise ArithmeticError(("precision", r))
        require(gap - h / 6 > grid / 10000, ("zero protection", r))
        moves[m] = change
        lower += change
        upper += change
        free_m, free_h = choices[index + 1]
        require(free_h > grid / (2 * 10**7), ("free step", r))
        free = -bit * sigma(free_m) * free_h
        moves[free_m] = free
        lower += free
        upper += free
        index += 2

    # For this check truncate the moves, not pi. Check every consecutive pair.
    correction = Fraction(0)
    count = 0
    for m in range(9, free_m + 3, 2):
        require(7**(critical(m) + 1) % correction.denominator == 0, ("local depth", m))
        step = moves.get(m, 0)
        for x in (lower, upper):
            error = sigma(m) * (x - sums[m] - correction)
            next_error = sigma(m + 2) * (x - sums[m + 2] - correction - step)
            require(0 < error < width(m), ("signed interval", m))
            require(0 < next_error < width(m + 2), ("next interval", m))
            require(error + next_error - width(m) == sigma(m) * step, ("jump", m))
        correction += step
        count += 1
    # An independent digit check at every overlapping start, not just group starts.
    for j in range(7 * len(bits)):
        low = int(lower * 10**(j + 10))
        high = int(upper * 10**(j + 10))
        require(low == high and low % 10**10 != 0, ("zero run", j))
    return lower, upper, count


def main():
    sums, choices = prepare(401)
    pi = pi_bounds(240)
    intervals = []
    pairs = 0
    for bits in product((0, 1), repeat=6):
        lo, hi, count = construct(bits, pi, sums, choices)
        pairs += count
        intervals.append((lo, hi))
    intervals.sort()
    require(all(left[1] < right[0] for left, right in zip(intervals, intervals[1:])),
            "distinct limits")
    for bit in (0, 1):
        _, _, count = construct([bit] * 20, pi, sums, choices)
        pairs += count
    print(f"Verified 64 distinct branches, two 140-start checks and {pairs} adjacent pairs.")


if __name__ == "__main__":
    main()
