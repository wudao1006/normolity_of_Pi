#!/usr/bin/env python3
"""Check the finite route gap lemma and a short, certified decimal prefix."""

from itertools import combinations, product
from pathlib import Path
import runpy


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def positions(clock):
    return tuple(clock.index(str(x)) for x in range(10))


A = positions("0123456789")
B = positions("0192648735")


def turns(word, clocks):
    return tuple(tuple((c[y]-c[x]) % 10 for c in clocks)
                 for x, y in zip(word, word[1:]))


def pattern(word):
    labels = {}
    return tuple(labels.setdefault(x, len(labels)) for x in word)


def spacing(text, length, twin):
    last = {}
    gap = len(text)+1
    for i in range(len(text)-length+1):
        word = text[i:i+length]
        key = turns(word, (A, B)) if twin else pattern(word)
        if key in last:
            gap = min(gap, i-last[key])
        last[key] = i
    return gap


def edit(a, b):
    row = list(range(len(b)+1))
    for i, u in enumerate(a, 1):
        previous = row
        row = [i]
        for j, v in enumerate(b, 1):
            row.append(min(previous[j]+1, row[-1]+1, previous[j-1]+(u != v)))
    return row[-1]


def distances(left, right):
    return (min(sum(u != v for u, v in zip(a, b)) for a in left for b in right),
            min(edit(a, b) for a in left for b in right))


def finite(text, twin, k):
    # Compare two lengths in a single set of bins.
    choices = [(A, B)] if twin else [(A,), (B,)]
    witnesses = []
    for length in (k, k+1):
        shapes = [[turns(text[i:i+length], cs) for cs in choices]
                  for i in range(len(text)-length+1)]
        for i, j in combinations(range(len(shapes)), 2):
            witnesses.append((i, j-i, distances(shapes[i], shapes[j])))
    comparisons = near = far = 0
    for h in range(3):
        for w in (1, (k+1)//2):
            length = (k-w+1+2*h)//(2*h+1)
            r = spacing(text, length, twin)
            for kind, b in enumerate((0, h//2)):
                bins = {}
                for i, d, costs in witnesses:
                    if costs[kind] <= h:
                        bins.setdefault(i//w, {0}).add(d)
                for shifts in bins.values():
                    for d, e in combinations(sorted(shifts), 2):
                        require(e-d <= 2*b or e-d >= r-2*b,
                                (text, twin, k, w, h, kind, r, d, e))
                        comparisons += 1
                        if r > 4*b+1:
                            near += e-d <= 2*b
                            far += e-d > 2*b
                    if r > 2*b:
                        require(len(shifts-{0}) <= (2*b+1)*(1+(len(text)-k)//(r-2*b)),
                                (text, shifts))
    return comparisons, near, far


def certified_prefix():
    pi_digits = runpy.run_path(str(Path(__file__).with_name("pi-block-scales.py")))["pi_digits"]
    return tuple(map(int, pi_digits(1024)))


def certify(text):
    k = 221
    for twin in (False, True):
        first = next(l for l in range(1, k+1) if spacing(text, l, twin) > len(text))
        require(first == (6 if twin else 12), (twin, first))
        # If the drift cannot cancel d, every clean run has at most first-1 vertices.
        bound = (k-1)//(first-1)
        print("twin" if twin else "any clocks", "first unique length:", first,
              "windows:", len(text)-k+1, "replacement bound:", bound,
              f"edit bound: min(2d, {bound})")
    steps = turns(text, (A, B))
    best = (k, 0, 0)
    count = 0
    for d in range(1, len(text)-k+1):
        errors = [a != b for a, b in zip(steps, steps[d:])]
        cost = sum(errors[:k-1])
        best = min(best, (cost, 0, d))
        count += 1
        for i, (a, b) in enumerate(zip(errors, errors[k-1:]), 1):
            cost += b-a
            best = min(best, (cost, i, i+d))
            count += 1
    require(count == 804*803//2 and best[0] == 205, (count, best))
    print("twin direct pairs:", count, "minimum and zero-based starts:", best)


if __name__ == "__main__":
    prefix = certified_prefix()
    for twin in (False, True):
        checks = [finite(text, twin, 5) for text in product((0, 6), repeat=10)]
        checks.extend(finite(text, twin, 7) for text in (
            (0, 3, 0, 3, 0, 3, 0, 6, 9, 6, 9, 6, 9, 6),
            (0, 2, 1, 3, 1, 1, 3, 0, 2, 1, 3, 1, 1, 3),
            (1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7, 9, 3),
        ))
        # Neighboring windows admit a delete-insert alignment at zero net offset.
        checks.append(finite(prefix[:64], twin, 60))
        totals = tuple(map(sum, zip(*checks)))
        require(min(totals) > 0, totals)
        print("twin" if twin else "independent clocks", "comparisons, near, far:", totals)
    certify(prefix)
