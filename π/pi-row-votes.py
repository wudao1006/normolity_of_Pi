#!/usr/bin/env python3
"""Exact checks for the three-digit votes in pi-row-votes.md."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import floor
from pathlib import Path
from runpy import run_path


base = run_path(str(Path(__file__).with_name("pi-row-decode.py")))
check, heads, pi_bounds, tau = (base[k] for k in ("check", "heads", "pi_bounds", "tau"))


def certificate(votes):
    return [w for w in range(10) if votes[(w-1) % 10] and votes[(w+1) % 10]]


def audit_triangles():
    # A square bisected along its descending diagonal has two equal-area halves.
    n = 16
    for w, t in product(range(10), range(n+1)):
        counts = Counter()
        for a, b in product(range(n), repeat=2):
            for shift in (1, 2):
                counts[(w - (3*(a+b-t)+2*shift)//(3*n)) % 10] += 1
        check(counts[(w+1) % 10] == t*t, ("upper triangle", w, t))
        check(counts[(w-1) % 10] == (n-t)**2, ("lower triangle", w, t))
        check(counts[w] == n*n+2*t*(n-t), ("middle", w, t))
        check(certificate(counts) == ([w] if 0 < t < n else []), ("endpoint", w, t))
    print("Triangle areas and endpoints: 170 exact distributions.")


def audit_score(k=4):
    scale = 10**k
    for x in range(10*scale):
        margins = []
        for j in range(k):
            unit = 10**(k-j)
            t = x % unit
            margins.append(min(t, unit-t))
        check(min(margins) == min(x % 10, 10-x % 10), ("word margin", x))
    print(f"Scaled margins: {10*scale} cases.")


def observations(m, full, mask, count):
    # H(c) = full + (c-1)*mask. Use a common denominator for all c at this column.
    denom = full.denominator * mask.denominator
    cur = 10 * full.numerator * mask.denominator % (10*denom)
    step = 10 * mask.numerator * full.denominator % (10*denom)
    guard = 10*tau(m-1, 0)
    for c in range(1, count+1):
        a, rem = divmod(cur, denom)
        b = 10*rem // denom
        stable = min(rem, denom-rem)*guard.denominator > c*guard.numerator*denom
        yield a if stable else None, b
        cur = (cur+step) % (10*denom)


def translated_votes(triple, guard, sides):
    left, middle, right = triple
    bases = [floor(100*sides*x) for x in (left, right)]
    outer = [[(base+i)//sides for i in range(sides)] for base in bases]
    central = []
    for j in range(2*sides-1):
        x = 10*middle + Fraction(j, sides)
        central.append(floor(x) if min(x % 1, 1-x % 1) > 10*guard else None)
    return Counter((l-central[i+j]+r) % 10 for i, l in enumerate(outer[0])
                   for j, r in enumerate(outer[1]) if central[i+j] is not None)


def report(label, result, first, k):
    windows = [(first+4+i, "".join(map(str, result[i:i+k])))
               for i in range(len(result)-k+1) if None not in result[i:i+k]]
    print(f"{label}: {len(result)-result.count(None)}/{len(result)} digits; "
          f"complete {k}-digit windows: {len(windows)}/{len(result)-k+1}.")
    if windows:
        print("First certified (position, word):", windows[0])


def audit_pi(first=800, positions=128, sides=16, k=10):
    limit = first + positions + 1
    lo, hi = pi_bounds(limit)
    columns, triple = [], []
    result, shifted = [], []
    for m, ((h, _, _), (mask, _, _)) in enumerate(zip(heads(limit, True), heads(limit, False)), 1):
        if m < first:
            continue
        columns.append(list(observations(m, h, mask, sides**2)))
        triple.append(h % 1)
        if len(columns) < 3:
            continue
        counts = Counter((b-a+end) % 10 for (_, b), (a, _), (_, end) in zip(*columns)
                         if a is not None)
        guard = tau(m-2, 0)
        grid = translated_votes(triple, guard, sides)
        scale = 10**(m+2)
        check(floor(scale*lo) == floor(scale*hi), ("reference", m))
        for output, votes in ((result, counts), (shifted, grid)):
            choices = certificate(votes)
            check(not choices or choices == [floor(scale*lo) % 10], ("false vote", m, choices))
            output.append(choices[0] if choices else None)
        if min(scale*lo % 1, 1-scale*hi % 1) > 20*guard + Fraction(2, sides):
            check(shifted[-1] is not None, ("grid guarantee", m))
        columns.pop(0)
        triple.pop(0)
    report("Coefficient", result, first, k)
    report("Shifted grid", shifted, first, k)


if __name__ == "__main__":
    audit_triangles()
    audit_score()
    audit_pi()
