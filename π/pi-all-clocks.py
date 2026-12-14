#!/usr/bin/env python3
"""Cross-check partial rotations by two counts, without reading digits of pi."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial, perm


def require(ok, details):
    if not ok:
        raise ArithmeticError(details)


def by_pattern(s):
    hits = Counter()
    for places in permutations(range(1, 10), s-1):
        source = (0,) + places
        index = {p: i for i, p in enumerate(source)}
        for step in range(1, 10):
            hits[tuple(index.get((p+step) % 10, -1) for p in source)] += 1
    require(sum(hits.values()) == 9*perm(9, s-1), s)
    return {pattern: Fraction(n, perm(9, s-1)*perm(10-s, pattern.count(-1)))
            for pattern, n in hits.items()}


def by_clock():
    # Read the rotated labels of digits 0..4 directly. Shorter maps are prefixes.
    counts = Counter()
    for order in permutations(range(1, 10)):
        clock = (0,) + order
        a, b, c, d = (clock.index(i) for i in range(1, 5))
        ring = clock*2
        counts.update(zip(clock[1:], ring[a+1:a+10], ring[b+1:b+10],
                          ring[c+1:c+10], ring[d+1:d+10]))
    require(sum(counts.values()) == 9*factorial(9), "rotation count")
    return counts


def audit():
    long_maps = by_clock()
    maxima = {}
    for s in range(2, 6):
        table = by_pattern(s)
        direct = Counter()
        for target, n in long_maps.items():
            direct[target[:s]] += n
        for target in permutations(range(10), s):
            pattern = tuple(i if i < s else -1 for i in target)
            ratio = Fraction(direct[target], factorial(9))
            require(table.get(pattern, 0) == ratio, (s, target, ratio))
            swaps = s == 4 and all(x < 4 and x != i and target[x] == i
                                   for i, x in enumerate(target))
            key = "double swap" if swaps else s
            maxima[key] = max(maxima.get(key, 0), ratio)
        print(f"s={s}: {perm(10, s)} maps, {len(table)} nonempty patterns")
    expected = {2: Fraction(8, 63), 3: Fraction(2, 105), "double swap": Fraction(1, 63),
                4: Fraction(1, 270), 5: Fraction(1, 315)}
    require(maxima == expected, maxima)
    partners = (maxima[2], 5*maxima[3], 3*maxima["double swap"]+6*maxima[4],
                33*maxima[5])
    lower = 2-max(partners)
    require(lower == Fraction(118, 63), partners)
    print("maxima:", {key: str(p) for key, p in maxima.items()})
    print("mean coefficient:", lower, "fraction retained at 5/6:", 1-3*max(partners))


if __name__ == "__main__":
    audit()
