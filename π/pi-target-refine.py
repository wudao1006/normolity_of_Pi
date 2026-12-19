#!/usr/bin/env python3
"""Construct and check a decagon target family. Requires NumPy, no input files."""

from collections import Counter, defaultdict
from functools import cmp_to_key, lru_cache
from itertools import product
from math import prod

import numpy as np


# Scalar arithmetic in Z[phi]. All signs, including ties, are exact.
ZERO, PHI = (0, 0), (0, 1)


def positive(a, b):
    r = 2*a + b
    if b > 0:
        return r >= 0 or 5*b*b > r*r
    return r > 0 and r*r > 5*b*b


def cmp(x, y):
    if x == y:
        return 0
    return 1 if positive(x[0]-y[0], x[1]-y[1]) else -1


scalar_key = cmp_to_key(cmp)


def turn(d):
    return d[1:] + (-d[0],)


def turns(d):
    for _ in range(10):
        yield d
        d = turn(d)


def alternating(d):
    return abs(sum(d[::2]) - sum(d[1::2]))


def p(d):
    s = d[3] + d[4]
    return s, s+d[2]-d[0]


def candidates():
    radius = {}
    for d in product(range(-9, 10), repeat=5):
        a, b = p(d)
        if not (positive(a, b+1) and positive(-a, 1-b)):
            continue
        if min(turns(d)) != d:
            continue
        m = max(map(p, turns(d)), key=scalar_key)
        if cmp(m, PHI) < 0:
            radius[d] = m
    return sorted(radius, key=lambda k: (scalar_key(radius[k]), k))


def tables(order):
    # Grid coordinate i is min(x_i, x_{i+5}). Rotations permute the five axes.
    grids, owner = {}, {}
    n = zeros = 0
    for k in order:
        shape = tuple(10-abs(x) for x in k)
        if all(p(d) == ZERO for d in turns(k)):
            # Merge the zero cycles of the same difference orbit conservatively.
            if n != zeros:
                raise ArithmeticError("zero orbit outside initial block")
            grid = np.full(shape, n, dtype=np.int32)
            n += 1
            zeros += 1
        else:
            if len(set(turns(k))) != 10:
                raise ArithmeticError(("short nonzero orbit", k))
            size = prod(shape)
            grid = np.arange(n, n+size, dtype=np.int32).reshape(shape)
            n += size
        for d in turns(k):
            grids[d], owner[d] = grid, k
            grid = grid.transpose(1, 2, 3, 4, 0)
    return grids, owner, n, zeros


def pairs(grids, d, delta):
    """All actual digit words x and x+delta with the given initial differences."""
    e = tuple(x+a-b for x, a, b in zip(d, delta, delta[5:]))
    if e not in grids:
        return
    left, right = [], []
    for x, y, h in zip(d, e, delta):
        shift = h + max(0, x) - max(0, y)
        lo = max(0, -shift)
        hi = min(10-abs(x), 10-abs(y)-shift)
        if hi <= lo:
            return
        left.append(slice(lo, hi))
        right.append(slice(lo+shift, hi+shift))
    yield e, grids[d][tuple(left)], grids[e][tuple(right)]


def local_rules(grids, owner):
    # Rule 0 forbids joint selection. Rule 1 allows only (-,+).
    for d in grids:
        for rule, delta in enumerate(((0,)*9+(1,), (-1,)+(0,)*8+(1,))):
            for e, a, b in pairs(grids, d, delta):
                yield owner[d], owner[e], a, b, rule


def step(d, h):
    return d[1], d[2], d[3], d[4]-h, h-d[0]


@lru_cache(maxsize=65536)
def potential(d):
    return p(d), p(turn(d))


def paths(grids):
    """Positive gaps, including isolated equality steps for the reflected case."""
    for d in grids:
        todo = [(d, (), False)]
        for v, path, flat in todo:
            for h in (range(-5, 6) if path else range(1, 6)):
                w = step(v, h)
                if path and h < 0 and w in grids:
                    yield d, path+(h,)
                if abs(w[3]) > 9:
                    continue
                a, b = potential(w)
                if cmp(a, b) > 0 or (flat and a == b):
                    continue
                if cmp(b, PHI) >= 0:
                    continue
                todo.append((w, path+(h,), a == b))


def gap_rules(grids, hist):
    for d, path in paths(grids):
        hist[len(path)-1] += 1
        delta = [0]*10
        for i, h in enumerate(path):
            delta[(i-1) % 10] += h
            delta[i % 10] -= h
        for sign, color in ((1, 2), (-1, 1)):
            u = tuple(sign*x for x in d)
            diff = tuple(sign*x for x in delta)
            for _, a, b in pairs(grids, u, diff):
                yield a, b, color


# Colors 1 and 2 stand for negative and positive. A zero means unselected.
# For each local rule and a known left color, give the bit mask allowed on the right.
ALLOW = np.array([[3, 0, 0], [3, 2, 0], [3, 0, 1]], dtype=np.uint8)
SWAP = (0, 2, 1)


def choose(order, grids, rules, old, banned):
    earlier, internal = defaultdict(list), defaultdict(list)
    index = {k: i for i, k in enumerate(order)}
    for u, v, a, b, t in rules:
        if u == v:
            internal[u].append((a, b, t))
        elif index[u] < index[v]:
            earlier[v].append((a, b, t))
        else:
            earlier[u].append((b, a, SWAP[t]))
    colors = old.copy()
    free = 3 ^ banned
    for _, _, a, b, t in rules:
        free[b] &= ALLOW[t, old[a]]
        free[a] &= ALLOW[SWAP[t], old[b]]
    free[old != 0] = 0
    for k in order:
        for a, b, t in earlier[k]:
            free[b] &= ALLOW[t, colors[a]]
        ids = grids[k].ravel()
        if all(p(d) == ZERO for d in turns(k)):
            colors[ids] = 1
            continue
        pick = np.array([0, 1, 2, 1+((alternating(k)+2)//4) % 2], dtype=np.uint8)
        for a, b, t in internal[k]:
            free[a[a == b]] = 0
        # Resolve simultaneous proposals within one orbit, smaller ID first.
        while True:
            active = ids[free[ids] != 0]
            colors[active] = pick[free[active]]
            retry = []
            for a, b, t in internal[k]:
                bad = (colors[b] & ALLOW[t, colors[a]]) != colors[b]
                if bad.any():
                    retry.append(np.maximum(a[bad], b[bad]))
            if not retry:
                break
            colors[np.concatenate(retry)] = 0
            free[active[colors[active] != 0]] = 0
            for a, b, t in internal[k]:
                free[b] &= ALLOW[t, colors[a]]
                free[a] &= ALLOW[SWAP[t], colors[b]]
    return colors


def edges(gaps, colors):
    pieces = []
    for a, b, t in gaps:
        keep = (colors[a] == t) & (colors[b] == t)
        if keep.any():
            pieces.append(np.column_stack((a[keep], b[keep])))
    return np.concatenate(pieces) if pieces else np.empty((0, 2), dtype=np.int32)


def prune(graph, colors, zeros, old):
    # Peel sources and sinks, then drop local maxima of (indegree*outdegree, ID).
    ix = np.empty(len(colors), dtype=np.int32)
    while graph.size:
        ix.fill(0)
        ix[graph] = 1
        ids = np.flatnonzero(ix)
        ix[ids] = np.arange(len(ids), dtype=np.int32)
        g = ix[graph]
        while g.size:
            outdeg = np.bincount(g[:, 0], minlength=len(ids))
            indeg = np.bincount(g[:, 1], minlength=len(ids))
            keep = (outdeg[g[:, 1]] > 0) & (indeg[g[:, 0]] > 0)
            if keep.all():
                break
            g = g[keep]
        if not g.size:
            break
        score = outdeg*indeg
        score[(ids < zeros) | (old[ids] != 0)] = 0
        drop = score > 0
        score = score*len(colors) + ids
        a, b = g.T
        drop[a[score[a] < score[b]]] = False
        drop[b[score[b] < score[a]]] = False
        if not drop.any():
            raise ArithmeticError("cycle among protected groups")
        colors[ids[drop]] = 0
        graph = ids[g[~drop[a] & ~drop[b]]]


def verify(grids, colors, zeros, rules, gaps):
    if not np.all(colors[:zeros] == 1) or np.any(colors > 2):
        raise ArithmeticError("invalid coloring or missing zero group")
    for u, v, a, b, t in rules:
        both = (colors[a] != 0) & (colors[b] != 0)
        if t == 0:
            if both.any():
                raise ArithmeticError(("ambiguous completion", u, v))
        elif np.any(both & ((colors[a] != 1) | (colors[b] != 2))):
            raise ArithmeticError(("adjacent colors", u, v))
    graph = edges(gaps, colors)
    edge_count = len(graph)
    # Check acyclicity from scratch by peeling sources only.
    has_parent = np.zeros(len(colors), dtype=bool)
    rounds = 0
    while graph.size:
        has_parent.fill(False)
        has_parent[graph[:, 1]] = True
        keep = has_parent[graph[:, 0]]
        if keep.all():
            raise ArithmeticError("directed cycle")
        graph = graph[keep]
        rounds += 1
    saved = sum(np.count_nonzero(colors[g]) for g in grids.values())
    multiplicity = np.zeros(len(colors), dtype=np.int64)
    for g in grids.values():
        np.add.at(multiplicity, g, 1)
    zero_words = int(multiplicity[:zeros].sum())
    if not np.all(multiplicity[zeros:] == 10):
        raise ArithmeticError("nonzero group with wrong multiplicity")
    if saved != zero_words + 10*np.count_nonzero(colors[zeros:]):
        raise ArithmeticError("inconsistent rotation count")
    print(f"candidate words {multiplicity.sum():,}, zero words {zero_words:,}")
    targets, remainder = divmod(10**10-saved, 10)
    if remainder:
        raise ArithmeticError("incomplete rotation class")
    print(f"gap edges {edge_count:,}, peeling rounds {rounds}")
    print(f"saved {saved:,}, targets {targets:,}")
    return saved, targets


def priority(k):
    m = max(map(p, turns(k)), key=scalar_key)
    return m != ZERO and (cmp(m, (-2, 2)) > 0 or alternating(k) % 4 not in (0, 3))


def main():
    order = candidates()
    grids, owner, n, zeros = tables(order)
    rules = list(local_rules(grids, owner))
    hist = Counter()
    gaps = list(gap_rules(grids, hist))
    print(f"{len(order)} orbits, {len(grids):,} vectors, {n:,} IDs, {zeros} zero groups")
    print(f"gap lengths {sorted(hist.items())}")
    order.sort(key=priority)
    colors = np.zeros(n, dtype=np.uint8)
    banned = np.zeros_like(colors)
    i = 0
    while True:
        trial = choose(order, grids, rules, colors, banned)
        if np.array_equal(trial, colors):
            break
        i += 1
        proposed = trial.copy()
        graph = edges(gaps, trial)
        prune(graph, trial, zeros, colors)
        banned |= proposed ^ trial
        colors = trial
        print(f"round {i}: {np.count_nonzero(proposed):,} proposed, "
              f"{len(graph):,} edges, {np.count_nonzero(colors):,} kept", flush=True)
    result = verify(grids, colors, zeros, rules, gaps)
    if result != (14_116_570, 998_588_343):
        raise ArithmeticError(("unexpected result", result))


if __name__ == "__main__":
    main()
