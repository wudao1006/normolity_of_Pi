#!/usr/bin/env python3
"""Small exact checks of greedy bases and parameter margins, not a proof of interpolation."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial


def greedy(columns, order):
    # Binary columns encoded by their coordinate bits.
    basis = {}
    for index in order:
        v = columns[index]
        while v:
            pivot = v.bit_length()
            if pivot not in basis:
                basis[pivot] = (v, index)
                break
            v ^= basis[pivot][0]
    return sorted(index for _, index in basis.values())


def check_bases():
    checked = 0
    for size in range(2, 7):
        indices = range(size)
        for columns in product(range(8), repeat=size):
            low = greedy(columns, indices)
            rank = len(low)
            if rank == 0:
                continue
            high = greedy(columns, reversed(indices))
            required = [j for j in low
                        if len(greedy(columns, (i for i in indices if i != j))) < rank]
            if not required:
                checked += 1
                if any(a <= b for a, b in zip(high, low, strict=True)):
                    raise ArithmeticError(("basis order", columns, high, low))
            if size <= 4:
                bases = [set(idx) for idx in combinations(indices, rank)
                         if len(greedy(columns, idx)) == rank]
                if set.intersection(*bases) != set(required):
                    raise ArithmeticError(("mandatory indices", columns))
    print(f"Checked {checked} nonzero, deletion-stable ordered binary vector lists.")


def check_parameters(j):
    t = Fraction(1, j)
    theta = 1 - 2 * t
    a0 = 1 - t - t**2
    b = 1 - t - 3 * t**2 / 4
    c = 1 + t + 3 * t**2 / 2
    a = a0 * (1 - t**2)
    gap = (1 - t**2) * a - 1 + (1 + 8 * t) * (a - theta)
    expanded = 3*t**2 - 13*t**3 + 12*t**4 + 7*t**5 - t**6
    if gap != expanded or gap <= 2 * t**2:
        raise ArithmeticError(("determinant gap", j))
    matched_gap = 4*t**2 - 14*t**3 + 10*t**4 + 8*t**5
    for delta in (0, t**2, Fraction(1, 2), 1 - t**2 / 2, 1):
        for u in (0, theta / 2, theta):
            lower = -1 + (1 - delta) * a + delta * u
            upper = -(1 + delta + 8 * t) * (a - u)
            expected = matched_gap + (1 + 8 * t) * (theta - u)
            if lower - upper != expected or lower < -1 or matched_gap <= 3 * t**2:
                raise ArithmeticError(("uniform marking", j, delta, u))
    # log(x) >= (x-1)/x. This avoids raising rationals to enormous powers.
    for ratio in (b / a0, c * theta / b, 1 / (c * b), 1 / (c * a0)):
        if 1000 * j**2 * (ratio - 1) <= 100 * ratio:
            raise ArithmeticError(("volume growth", j, ratio))


def check_matching():
    # Two coordinates and two rows, including matchings that swap the columns.
    vectors = list(product(range(3), repeat=2))
    chains = [(x, y, z) for x, y, z in product(vectors, repeat=3)
              if all(a <= b <= c for a, b, c in zip(x, y, z, strict=True))]
    checked = 0
    for pair in product(chains, repeat=2):
        beta, labels, matched = zip(*pair, strict=True)
        for columns in permutations(matched):
            for i in range(2):
                base = sum(row[i] for row in beta)
                d = sum(col[i] for col in columns) - base
                e = sum(row[i] for row in labels) - base
                if not d >= e >= 0:
                    raise ArithmeticError(("label matching", pair, columns))
            checked += 1
    print(f"Checked {checked} matched two-coordinate supports.")


def check_separation():
    for m in range(1, 51):
        sigma = Fraction(1, 100 * m)
        l0 = m + 2
        theta_r = 4 * m * l0 / sigma
        for k in range(1, m + 1):
            if theta_r**k <= 2 * factorial(k) * (l0 / sigma)**k:
                raise ArithmeticError(("separation", m, k))
    for j in range(32, 2049):
        check_parameters(j)
    print("Checked separation through m=50; gap, profile cancellation and volumes for 32<=J<=2048.")


if __name__ == "__main__":
    check_matching()
    check_separation()
    check_bases()
