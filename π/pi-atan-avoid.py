#!/usr/bin/env python3
"""Exact spacing and adversarial moving-target checks for pi-atan-avoid.md."""

from fractions import Fraction as F
from itertools import combinations, product
from math import floor
from pathlib import Path
from runpy import run_path


lock = run_path(str(Path(__file__).with_name("pi-atan-lock.py")))
critical, sigma, width, require = (lock[k] for k in ("critical", "sigma", "width", "require"))
Q = 10**8


def verify_constants():
    require(9**8 > 7**9, "lower step")
    require((F(117, 11) * (1 + F(3, 7)**11 / 2))**50 < 7**61, "upper step")
    require(F(147, 25)**10 > 7**9, "admissible phase")
    require(4 * 122 < 490 and 3 * 22 < 90, "four consecutive phases")
    require(7**5 < 10**5, "disjoint groups")
    require(F(7, 12) / (2 * 7**5) > F(1, 10**5), "one candidate")
    require(F(67, 12) / (2 * 7**5) > F(1, 10**4), "one pair")


def schedule(choices, count):
    index = 0
    for n in range(0, 5 * count, 5):
        grid = F(1, 10**(n + 4))
        while choices[index][1] > grid / 2:
            index += 1
        selected = choices[index:index + 3]
        require(len(selected) == 3, "insufficient cutoffs")
        require(selected[-1][1] > grid / (2 * 7**5), ("spacing", n))
        yield n, grid, selected
        index += 3


def hit(interval, word):
    lo, hi = interval
    return lo + (word - lo) % Q <= hi


def choose(lower, upper, n, grid, selected, target):
    h = selected[-1][1]
    require(upper - lower < h / 24, "Machin interval")
    boxes = {}
    for bits in product((0, 1), repeat=3):
        shift = sum(-bit * sigma(m) * step for bit, (m, step) in zip(bits, selected))
        boxes[bits] = (lower + shift - h / 6, upper + shift + h / 6)
    for a, b in combinations(boxes, 2):
        x, y = sorted((boxes[a], boxes[b]))
        gap = min(y[0] - x[1], grid - (y[1] - x[0]))
        require(gap > grid / (10**5 if a[:2] == b[:2] else 10**4), ("gap", n))

    survivors = set(boxes)
    words = []
    for j in range(5):
        scale = 10**(n + j + 8)
        intervals = {a: (floor(scale * x), floor(scale * y)) for a, (x, y) in boxes.items()}
        if target is None:
            # Maximum overlap on a circle is attained at some interval's first word.
            starts = {intervals[a][0] % Q for a in survivors}
            word = max(starts, key=lambda w: (sum(hit(intervals[a], w) for a in survivors), w))
        else:
            word = target
        forbidden = {a for a in boxes if hit(intervals[a], word)}
        require(len(forbidden) <= (2 if j == 0 else 1), ("exclusions", n, j))
        survivors -= forbidden
        words.append(word)
    require(len(survivors) >= 2, ("no binary choice", n))
    return sorted(survivors), words


def check_path(data, bounds, sums, target, side):
    lower, upper = bounds
    moves, words = {}, []
    minimum = 8
    for n, grid, selected in data:
        safe, banned = choose(lower, upper, n, grid, selected, target)
        minimum = min(minimum, len(safe))
        words.extend(banned)
        for bit, (m, step) in zip(safe[side], selected):
            change = -bit * sigma(m) * step
            moves[m] = change
            lower += change
            upper += change

    correction = F(0)
    for m in range(9, max(moves) + 3, 2):
        require(7**(critical(m) + 1) % correction.denominator == 0, ("local", m))
        for x in (lower, upper):
            require(0 < sigma(m) * (x - sums[m] - correction) < width(m), ("real", m))
        correction += moves.get(m, 0)
    for j, word in enumerate(words):
        scale = 10**(j + 8)
        require(not hit((floor(scale * lower), floor(scale * upper)), word), ("word", j))
    return minimum


if __name__ == "__main__":
    verify_constants()
    sums, choices = lock["prepare"](501)
    bounds = lock["pi_bounds"](230)
    data = list(schedule(choices, 40))
    for target in (0, 14159265, 31415926, Q - 1, None):
        minima = [check_path(data, bounds, sums, target, side) for side in (0, 1)]
        name = f"{target:08d}" if target is not None else "adaptive"
        print(f"{name}: two paths, {5*len(data)} starts each, min choices {min(minima)}/8")
