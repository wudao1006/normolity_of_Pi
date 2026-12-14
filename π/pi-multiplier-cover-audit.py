#!/usr/bin/env python3
"""Independent last-gap certificate and small exact cases for section 116."""

import runpy
from fractions import Fraction
from pathlib import Path

tool = runpy.run_path(str(Path(__file__).with_name("pi-multiplier-cover.py")))


def last_gap() -> None:
    lo, hi = tool["pi_bounds"](32)
    cells = 10**10
    p, q = 21053343141, 6701487259
    r, s = 14885392687 + 28 * p, 4738167652 + 28 * q
    assert q * r - p * s == 1 and min(q, s) > 138
    for x in (lo, hi):
        e, f = q * x - p, r - s * x
        assert 1753 < 100000 * cells * e < 1754
        assert 98886 < 100000 * cells * f < 98887
    for offset in range(138):
        i = q + s - offset
        floors = []
        for j in (i - q, i, i - s):
            floor = int(cells * j * lo)
            assert floor == int(cells * j * hi)
            floors.append(floor % cells)
        for x in (lo, hi):
            span = (cells * (i - q) * x) % 1 + cells * ((q - s) * x + r - p)
            if offset < 137:
                assert 100000 * span < 199949
            else:
                assert 100000 * span > 200079
                assert floors == [6018064580, 6018064581, 6018064582]
    assert tool["certify"](10) == (q + s - 137, cells, cells - 1, 6018064581)


def small_cases() -> int:
    tests = 0
    for b in range(2, 28):
        for a in range(1, b):
            x = Fraction(a, b) + 3
            for cells in (2, 3, 7, 10, 20, 100):
                words, total = set(), 0
                for n in range(1, b + 2):
                    value = int(n * x * cells)
                    words.add(value % cells)
                    total += value
                    assert tool["floor_sum"](n, x * cells) == total
                    assert tool["covered"](n, cells, x) == len(words)
                    tests += 1
    return tests


if __name__ == "__main__":
    last_gap()
    print(f"Last 138 gaps and {small_cases()} small counts verified")
