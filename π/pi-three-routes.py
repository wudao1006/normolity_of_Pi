#!/usr/bin/env python3
"""Finite Rauzy walk certificate and local checks for pi-three-routes.md."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def reduced_graphs(n):
    """One sorted arc list per isomorphism class; indices distinguish parallel arcs."""
    vertices = range(n)
    pairs = tuple(product(vertices, repeat=2))
    for m in range(n, n + 3):
        for arcs in combinations_with_replacement(pairs, m):
            incoming = Counter(y for x, y in arcs)
            outgoing = Counter(x for x, y in arcs)
            if any(not incoming[v] or not outgoing[v] for v in vertices):
                continue
            if n > 1 and any(incoming[v] == outgoing[v] == 1 for v in vertices):
                continue
            # Strong connectivity: every nonempty proper vertex set has an exit.
            if any(not any(x in part and y not in part for x, y in arcs)
                   for size in range(1, n) for part in combinations(vertices, size)):
                continue
            if any(tuple(sorted((p[x], p[y]) for x, y in arcs)) < arcs
                   for p in permutations(vertices)):
                continue
            yield arcs


def extend_gaps(vertices, walk, previous):
    """Add gaps ending at the new vertex; None means a witness was found."""
    b = len(walk)
    gaps = previous.copy()
    for a in range(b):
        if vertices[a] != vertices[b]:
            continue
        h = 0
        while h < min(a, b - a) and walk[a - h - 1] == walk[b - h - 1]:
            h += 1
        if h == b - a:
            return None
        gap = walk[a:b - h]
        distinct = frozenset(gap)
        if len(distinct) == len(gap):
            gaps.add(distinct)
    for x, y, z in combinations(gaps, 3):
        if x.isdisjoint(y) and x.isdisjoint(z) and y.isdisjoint(z):
            return None
    return gaps


def surviving_walks(n, arcs):
    stack = [((v,), (), set()) for v in range(n)]
    while stack:
        vertices, walk, gaps = stack.pop()
        # A surviving length-32 walk is an error, not a search cutoff.
        require(len(walk) < 32, ("unpruned walk", arcs, vertices, walk))
        # A partial arc can enter the first retained vertex or leave the last.
        peak = max(walk.count(e) + (y == vertices[0]) + (x == vertices[-1])
                   for e, (x, y) in enumerate(arcs))
        require(peak <= 8, ("arc load", arcs, vertices, walk, peak))
        yield len(walk), peak
        for e, (x, y) in enumerate(arcs):
            if x != vertices[-1]:
                continue
            new_vertices = vertices + (y,)
            new_walk = walk + (e,)
            new_gaps = extend_gaps(new_vertices, new_walk, gaps)
            if new_gaps is not None:
                stack.append((new_vertices, new_walk, new_gaps))


def graph_certificate():
    print("vertices  graphs  surviving_prefixes  max_arcs  max_load")
    rows = []
    for n in range(1, 5):
        graphs = list(reduced_graphs(n))
        walks = [item for arcs in graphs for item in surviving_walks(n, arcs)]
        length, load = map(max, zip(*walks))
        rows.append((len(graphs), len(walks), length, load))
        print(f"{n:8}  {len(graphs):6}  {len(walks):18}  {length:8}  {load:8}")
    # Regression checks on the computed census, not inputs to the search.
    require(rows == [(3, 25, 3, 4), (6, 1129, 15, 6),
                     (6, 2817, 23, 8), (4, 4399, 31, 8)], rows)


def excess(word):
    best = 0
    for d in range(1, len(word)):
        run = 0
        for x, y in zip(word, word[d:]):
            run = run + 1 if x == y else 0
            best = max(best, run - d)
    return best


def check_words(alphabet, size):
    new_end = old_end = repeated = 0
    for word in product(range(alphabet), repeat=size):
        error = excess(word)
        for k in range(1, size + 1):
            starts = size - k + 1
            edges = Counter(word[i:i + k] for i in range(starts))
            p = len(edges)
            require(p >= min((starts + 7) // 8, 3 * (k - error) - 3),
                    ("factor count", word, k, error, p))
            j = k - 1
            sources = {edge[:-1] for edge in edges}
            if p - len(sources) > 2 or p >= 3 * (j - error):
                continue
            if word[starts:] in sources:
                old_end += 1
            else:
                new_end += 1
            peak = max(edges.values())
            repeated += peak > 1
            require(peak <= 8, ("word load", word, j, error, peak))
    require(min(new_end, old_end, repeated) > 0, "missing endpoint cases")
    print(f"words {alphabet}^{size}: new_end={new_end}, old_end={old_end}, "
          f"repeated={repeated} (small-increment cases)")


def check_routes():
    digits = range(10)
    a = tuple("0123498765".index(str(x)) for x in digits)
    f = tuple("0192648735".index(str(x)) for x in digits)
    for x in digits:
        require((a[9 - x] - a[x]) % 10 == 5, ("opposite", x))
        for h in range(1, 10):
            second = f[(x + 2 * h) % 10] - 2 * f[(x + h) % 10] + f[x]
            require(second % 10 != 0, ("twin clocks", x, h))
    print("routes: 10 opposite positions, 90 nonzero second differences")


if __name__ == "__main__":
    graph_certificate()
    check_words(2, 12)
    check_words(3, 8)
    check_routes()
