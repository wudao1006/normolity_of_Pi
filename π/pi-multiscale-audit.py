#!/usr/bin/env python3
"""Integer tests of the multiscale packing and sparse-tail estimates."""

from itertools import combinations, product
from math import prod


def circle(x, y, modulus):
    return min(abs(x-y), modulus-abs(x-y))


def packing(points, modulus):
    # Exhaustive optimum at each cardinality, independently of the greedy order.
    gaps = [max(min(circle(x, y, modulus) for x, y in combinations(subset, 2))
                for subset in combinations(points, s))
            for s in range(2, len(points)+1)]
    chosen = [points[0]]
    while len(chosen) < len(points):
        def score(x):
            return min(circle(x, y, modulus) for y in chosen)
        new = max(points, key=score)
        assert 2*score(new) >= gaps[len(chosen)-1]
        chosen.append(new)
        for x in points:
            distances = sorted((circle(x, y, modulus) for y in chosen), reverse=True)
            # With j+1 nodes selected only the j farthest distances are bounded.
            assert all(4*d >= gap for d, gap in zip(distances[:-1], gaps))


def sparse(m, j, gap):
    # The next two nonzero digits after a shift, followed by all ones (worst tail).
    denominator = 9 * 10**(j+gap)
    numerator = 9 * 10**gap + 10
    roots = [0] + [denominator // 10**r for r in range(1, m)]
    numerator_product = prod(abs(numerator-r) for r in roots)
    exponent = m*(m+1)//2 + max(0, j-m)
    assert numerator_product * 10**exponent <= (2*denominator)**m


if __name__ == "__main__":
    sets = cases = 0
    for size in range(2, 9):
        for points in combinations(range(11), size):
            packing(points, 11)
            sets += 1
    for m in range(1, 21):
        for j, extra in product(range(1, 3*m+1), (0, 1, 3)):
            sparse(m, j, m*m+extra)
            cases += 1
    print(f"Verified {sets} circle sets and {cases} sparse tail bounds")
