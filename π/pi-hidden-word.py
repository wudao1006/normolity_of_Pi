#!/usr/bin/env python3
"""Search and exactly certify ten-digit holes invisible on every clock."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
import json
from pathlib import Path


CERTIFICATE = Path(__file__).with_suffix(".json")


def partitions(n, cap=10):
    if n == 0:
        yield ()
    for size in range(min(n, cap), 0, -1):
        for tail in partitions(n - size, size):
            yield (size,) + tail


def patterns(n, special):
    """Unlabelled equality patterns, modulo permutations of ordinary slots."""
    for sizes in partitions(n - special):
        suffix = tuple(b for b, size in enumerate(sizes) for _ in range(size))
        for prefix in product(range(len(sizes) + special), repeat=special):
            yield prefix + suffix


class Seed:
    def __init__(self, r):
        self.special = 2 if r in (2, 4, 5) else 0
        self.target = (0,) * self.special + tuple(range(int(bool(self.special)), r))
        self.n = len(self.target)
        self.groups = {}
        for v in patterns(self.n, self.special):
            self.groups[self.shape(v)] = v

    @lru_cache(None)
    def shape(self, v):
        head = Counter(v[:self.special])
        return tuple(sorted((head[b], count-head[b]) for b, count in Counter(v).items()))

    @lru_cache(None)
    def key(self, v, b, a):
        slots = [i for i, x in enumerate(v) if x == b]
        size = (sum(i < self.special for i in slots), len(slots))
        if self.special and a == 0:
            role = "special"
        elif a not in self.target:
            role = "unused"
        else:
            role = "own" if v[self.target.index(a)] == b else "other"
        return self.shape(v), size, role

    def labels(self, v, b):
        return tuple(self.key(v, b, a) for a in range(10))

    def equations(self):
        """Eliminate the new label using the zero sum of its ten scores."""
        for i in sorted({0, self.special}):
            for u in patterns(self.n - 1, self.special - (i < self.special)):
                old = sorted(set(u))
                new = max(old) + 1
                insert = lambda c: u[:i] + (c,) + u[i:]
                v = insert(new)
                for b in old:
                    for a in range(10):
                        yield [(self.key(v, b, a), 10-len(old)), (self.key(v, new, a), -1)] + [
                            (self.key(insert(c), b, a), 1) for c in old]

    def keys(self):
        return sorted({k for v in self.groups.values() for b in set(v) for k in self.labels(v, b)})

    def check(self, numbers):
        if len(numbers) != len(self.keys()) or not all(type(x) is int for x in numbers):
            raise ValueError("wrong certificate format")
        raw = dict(zip(self.keys(), numbers))
        score = {}
        for v in self.groups.values():
            for b in set(v):
                keys = self.labels(v, b)
                total = sum(raw[k] for k in keys)
                for k in keys:
                    value = 10*raw[k] - total
                    if score.setdefault(k, value) != value:
                        raise ValueError("inconsistent row centering")
                if sum(score[k] for k in keys):
                    raise ValueError("nonzero rotation sum")

        residual = max(abs(sum(score[k]*m for k, m in terms)) for terms in self.equations())
        error = (2**self.n - 1) * residual
        peak = sum(score[self.key(self.target, b, b)] for b in set(self.target))
        lower = peak
        rivals = []
        for shape, v in self.groups.items():
            rows = {b: [score[k] for k in self.labels(v, b)] for b in set(v)}
            lower = min(lower, sum(map(min, rows.values())))
            if shape != self.shape(self.target):
                rivals.append(sum(map(max, rows.values())))
                continue
            for b, row in rows.items():
                desired = self.target[v.index(b)]
                rivals.append(peak - row[desired] + max(row[:desired]+row[desired+1:]))
        other = max(rivals)
        if peak <= error or other + error >= peak - error or lower - error <= -4*(peak-error):
            raise ArithmeticError((self.target, lower, other, peak, error))
        return Fraction(max(0, other+error), peak-error), Fraction(min(0, lower-error), peak-error)

    def search(self):
        """Floating point only proposes integers. No solver output is trusted."""
        import numpy as np
        from scipy.optimize import linprog
        from scipy.sparse import coo_matrix

        variables = {}
        equal, upper = set(), set()
        peak = "peak"

        def add(system, terms, rhs=0):
            row = Counter()
            for key, factor in terms:
                row[variables.setdefault(key, len(variables))] += factor
            system.add((tuple(sorted((j, c) for j, c in row.items() if c)), rhs))

        for terms in self.equations():
            add(equal, terms)
        for shape, v in self.groups.items():
            target = shape == self.shape(self.target)
            maxima, minima = [], []
            for b in sorted(set(v)):
                keys = self.labels(v, b)
                add(equal, [(k, 1) for k in keys])
                lo, hi = (keys[0][:2], "min"), (keys[0][:2], "max")
                minima.append((lo, -1))
                for k in keys:
                    add(upper, [(lo, 1), (k, -1)])
                if target:
                    desired = self.target[v.index(b)]
                    maxima.append((keys[desired], 1))
                    for a, k in enumerate(keys):
                        if a != desired:
                            add(upper, [(k, 1), (keys[desired], -1)], -1)
                else:
                    maxima.append((hi, 1))
                    for k in keys:
                        add(upper, [(k, 1), (hi, -1)])
            add(upper, minima + [(peak, -3.8)])
            add(equal if target else upper, maxima + [(peak, -1)], 0 if target else -1)

        def matrix(system):
            triples, rhs = [], []
            for i, (row, bound) in enumerate(sorted(system)):
                triples.extend((i, j, v) for j, v in row)
                rhs.append(bound)
            ii, jj, data = zip(*triples)
            return coo_matrix((data, (ii, jj)), shape=(len(rhs), len(variables))), rhs

        cost = np.zeros(len(variables))
        cost[variables[peak]] = 1
        sol = linprog(cost, *matrix(upper), *matrix(equal), bounds=(None, None))
        if not sol.success:
            raise ArithmeticError(sol.message)
        return [round(float(sol.x[variables[k]]) * 10**10) for k in self.keys()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--search", action="store_true", help="regenerate integer certificates with SciPy")
    args = parser.parse_args()
    data = {} if args.search else json.loads(CERTIFICATE.read_text(encoding="ascii"))
    bounds = {1: (Fraction(-1, 9), Fraction(-1, 9))}
    for r in range(2, 11):
        seed = Seed(r)
        if args.search:
            data[str(r)] = seed.search()
        upper, lower = seed.check(data[str(r)])
        bounds[r] = upper, lower
        print(f"r={r} n={seed.n} entries={len(data[str(r)])} bounds (rounded): {float(upper):.7f}, {float(lower):.7f}")
    gaps = []
    for shape in partitions(10):
        r = len(shape)
        seed = (1,) if r == 1 else tuple(sorted(Counter(Seed(r).target).values(), reverse=True))
        if any(x > y for x, y in zip(seed, shape)):
            raise ArithmeticError((seed, shape))
        upper, lower = bounds[r]
        for _ in range(10-sum(seed)):
            upper, lower = max(upper, -lower/4), min(lower, Fraction(-1, 4))
        gaps.append(1-upper)
    print(f"{len(gaps)} multiplicity profiles; minimum certified gap >= {min(gaps)}")
    if len(gaps) != 42 or min(gaps) <= Fraction(1, 550):
        raise ArithmeticError("incomplete certificate")
    if args.search:
        CERTIFICATE.write_text(json.dumps(data, indent=2) + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
