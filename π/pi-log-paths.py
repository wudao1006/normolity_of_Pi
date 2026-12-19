#!/usr/bin/env python3
"""Exact finite checks for the path law of a rational summand, not digits of pi."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
from runpy import run_path


audit = run_path(str(Path(__file__).with_name("pi-log-bands-audit.py")))
mul, check = audit["mul"], audit["check"]


def rotations(limit):
    a, b = 1, 0
    for g in range(1, limit+1):
        a, b = mul((a, b), (7, 24))
        q = 25**g
        check(a*a+b*b == q*q and b and gcd(2*a, q) == 1, ("rotation", g))
        yield g, a, b, q


def law_example():
    # Given any fixed first pair, q equiprobable lifts at each step.
    _, a, _, q = next(rotations(1))
    for x, y in [(Fraction(0), Fraction(0)), (Fraction(2, 13), Fraction(5, 17))]:
        for grid in (10, q):
            pairs = Counter()
            for j in range(q):
                z = ((2*a*y+j)/q-x) % 1
                for k in range(q):
                    w = ((2*a*z+k)/q-y) % 1
                    check((q*x-2*a*y+q*z) % 1 == (q*y-2*a*z+q*w) % 1 == 0,
                          "recurrence")
                    pairs[int(grid*z), int(grid*w)] += 1
            check(len(pairs) == grid**2, "missing grid word")
            check(all((q//grid)**2 <= n <= ((q+grid-1)//grid)**2
                      for n in pairs.values()), "branch counts")


def overlap_example():
    # Test the closed-cell bound including ties, with small q.
    q = 25
    for grid in (10, 25, 32, 100):
        for s in (3, 9, 18):
            d = gcd(q, grid)
            bound = q+d+2*q//s
            for phase in range(q):
                total = q
                for j in range(q):
                    p = (phase + j*grid*s) % (s*q)
                    total += min(p, s*q-p) <= q
                check(total <= bound, ("overlap", grid, s, phase))


def thresholds():
    grid = 10**10
    for g, _, b, q in rotations(8):
        if q >= grid:
            check(g == 8 and q//grid == 15, "first full grid")
            print(f"step={2*g}: q={q}, at least {q//grid} lifts per cell")
            break
        k = (18*q+abs(b)-1)//abs(b)
        w = q+gcd(grid, q)+q//9
        check(w < grid, ("branch bound", g))
        r = 3
        while k*k*w**(r-2) >= grid**(r-2):
            r += 1
        check(r == (3, 3, 3, 3, 4, 4, 22)[g-1], ("length", g, r))
        print(f"step={2*g}: q={q}, K={k}, W={w}, missing by length {r}")
        if g == 7:
            check(10000*k*k*w**20 < 8825*grid**20, "22-word proportion")
    for _, _, _, q in rotations(50):
        for digits in range(1, 71):
            grid = 10**digits
            if grid > q:
                check(q+gcd(q, grid) < grid, ("strict gap", q, grid))


def triple(a, q, grid, x, y, z):
    """Integrate the three-coordinate law by inclusion-exclusion on a box."""
    if a > 0:
        y = grid-1-y
    weights = q, 2*abs(a), q
    start = q*(x+z) + weights[1]*y
    num = 0
    for corner in product((0, 1), repeat=3):
        offset = start + sum(c*w for c, w in zip(corner, weights, strict=True))
        for level in range(start//grid, (start+sum(weights))//grid+1):
            num += (-1)**sum(corner) * max(0, level*grid-offset)**2
    return Fraction(num, 4*abs(a)*q*q*grid**2)


def check_triples():
    for grid in (5, 10):
        uniform = Fraction(1, grid**3)
        values = [triple(7, 25, grid, *xyz) for xyz in product(range(grid), repeat=3)]
        check(min(values) > 0 and sum(values) == 1, ("mass", grid))
        check((set(values) == {uniform}) == (grid == 5), ("uniform", grid))
        for first in range(0, len(values), grid):
            check(sum(values[first:first+grid]) == grid*uniform, "pair marginal")
    for g, a, _, q in rotations(8):
        check(a % 2 == 1 and 4*abs(a)*q*q % 1000 != 0, ("valuation", g))
    grid = 10**10
    ratio = triple(a, q, grid, 0, 0, 0)*grid**3
    check(Fraction(6454, 10**9) < 1-ratio < Fraction(6455, 10**9), "zero triple")
    print(f"step=16: all-zero triple probability / uniform = {ratio}")


if __name__ == "__main__":
    law_example()
    overlap_example()
    thresholds()
    check_triples()
