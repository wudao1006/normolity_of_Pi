#!/usr/bin/env python3
"""Exact checks for weighted and recolored decagon target families."""

from collections import Counter, deque
from itertools import product
from math import prod


def positive(a, b):
    """Test a+b*phi > 0 by comparing the rational and radical parts."""
    r = 2*a + b
    if b > 0:
        return r >= 0 or 5*b*b > r*r
    return r > 0 and r*r > 5*b*b


def weighted():
    alphabet = [p for p in product(range(4), range(3)) if p not in ((0, 0), (3, 2))]

    def coord(x, y, u, v):
        # x + y + phi*(u + v), in the basis (1, phi).
        t = u[1] + v[1]
        return x[0]+y[0]+t, x[1]+y[1]+u[0]+v[0]+t

    hist = Counter((coord(b, e, c, d), coord(a, d, b, c))
                   for a, b, c, d, e in product(alphabet, repeat=5))
    zeros = sum(n*n for n in hist.values())
    if (len(hist), zeros) != (4011, 8856620):
        raise ArithmeticError((len(hist), zeros))
    print(f"weighted: {len(hist):,} buckets, {zeros:,} zeros, {(10**10-zeros)//10:,} targets")


def turns(d):
    for _ in range(10):
        yield d
        d = (-d[-1],) + d[:-1]


def small_orbits():
    owner = {}
    weights = Counter()
    for d in product(range(-9, 10), repeat=5):
        a, b, c, e, f = d
        h = a*c + b*e + c*f - a*e - b*f
        real = a*a + b*b + c*c + e*e + f*f - h
        golden = a*b + b*c + c*e + e*f - a*f + h
        # 4*|Z|^2 < 7-4*phi, with no boundary accepted.
        if positive(7-4*real, -4-4*golden):
            key = min(turns(d))
            owner[d] = key
            weights[key] += prod(10-abs(t) for t in d)
    return owner, weights


def steps():
    # A mismatch at one of two adjacent vertices or across a one-vertex gap.
    direct, shared = [], []
    for a, b, c in product(range(-9, 10), repeat=3):
        if (a, b, c) <= (0, 0, 0):
            continue
        if not positive(7-a*a-b*b-c*c+a*c, -4-a*b-b*c-a*c):
            continue
        if c == 0:
            direct.append((a, b, c))
        elif min(abs(a), abs(c)) == 1:
            shared.append((a, b, c))
    if direct != [(1, -1, 0)] or shared != [(1, -2, 1), (1, -1, 1)]:
        raise ArithmeticError((direct, shared))
    return direct, shared


def conflicts(owner, steps):
    graph = {key: set() for key in owner.values()}
    for (a, b, c, e, f), key in owner.items():
        for x, y, z in steps:
            other = owner.get((a+x, b+y, c+z, e, f))
            if other is not None:
                graph[key].add(other)
                graph[other].add(key)
    return graph


def color(graph, removed):
    colors = {}
    count = 0
    for root in sorted(graph):
        if root in removed or root in colors:
            continue
        count += 1
        colors[root] = 0
        todo = deque([root])
        while todo:
            u = todo.popleft()
            for v in sorted(graph[u] - removed):
                if v not in colors:
                    colors[v] = 1-colors[u]
                    todo.append(v)
                elif colors[v] == colors[u]:
                    return None
    edges = sum(len(graph[u]-removed) for u in colors)//2
    return colors, edges, count


def recolored():
    owner, weights = small_orbits()
    direct, shared = steps()
    adjacent = conflicts(owner, direct)
    graph = conflicts(owner, shared)
    excluded = set(weights)
    for key in sorted(weights, key=lambda d: (weights[d], d), reverse=True):
        trial = excluded - {key}
        if not adjacent[key] - trial and color(graph, trial) is not None:
            excluded = trial
    colors, edges, count = color(graph, excluded)
    for u in colors:
        if adjacent[u] - excluded or any(colors[u] == colors[v] for v in graph[u] - excluded):
            raise ArithmeticError(("color certificate", u))
    for t in range(-9, 10):
        if owner[t, -t, t, -t, t] not in colors:
            raise ArithmeticError(("unmarked zero", t))
    saved = sum(weights[d] for d in colors)
    if (len(weights), len(colors), edges, count, saved) != (181, 151, 166, 17, 10846720):
        raise ArithmeticError((len(weights), len(colors), edges, count, saved))
    print(f"recolored: {len(colors)} orbits, {edges} edges, {count} components,"
          f" {saved:,} marked words, {(10**10-saved)//10:,} targets")


if __name__ == "__main__":
    weighted()
    recolored()
