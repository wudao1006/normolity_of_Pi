#!/usr/bin/env python3
"""Verify sharp clock blind spots on finite cyclic words, using integer counts."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import lcm


def weights(base, k, group):
    width = group*k - 1
    scale = lcm(*range(1, group+1))
    for word in product(range(base), repeat=width):
        cyclic = word + word[:k-1]
        bad = {cyclic[i] for i in range(width)
               if cyclic[i] < group and cyclic[i:i+k] == (cyclic[i],)*k}
        if 0 not in bad:
            yield word, scale // (group - len(bad))


def tour(counts):
    edges = defaultdict(list)
    for word, count in counts.items():
        edges[word[:-1]].extend([word[-1]]*count)
    start = next(iter(edges))
    path = [start]
    route = []
    while path:
        v = path[-1]
        if edges[v]:
            path.append(v[1:] + (edges[v].pop(),))
        else:
            route.append(path.pop()[-1])
    assert len(route) == sum(counts.values()) + 1
    return tuple(reversed(route[:-1]))


def audit(base, k, group):
    width = group*k - 1
    counts = dict(weights(base, k, group))
    route = tour(counts)
    digits = route + route[:width-1]
    assert Counter(digits[i:i+width] for i in range(len(route))) == counts
    covered = {digits[i:i+k] for i in range(len(route))}
    assert set(product(range(base), repeat=k)) - covered == {(0,)*k}
    clocks = 0
    for tail in permutations(range(1, base)):
        clock = (0,) + tail
        stride = base // group
        if set(clock[::stride]) != set(range(group)):
            continue
        clocks += 1
        pos = {digit: i for i, digit in enumerate(clock)}
        frequencies = Counter()
        for word, count in counts.items():
            turns = tuple((pos[b]-pos[a]) % base for a, b in zip(word, word[1:]))
            frequencies[pos[word[0]] % stride, turns] += count
        assert len(frequencies) == stride * base**(width-1)
        assert set(frequencies.values()) == {lcm(*range(1, group+1))}
    print(f"base={base} k={k} group={group} clocks={clocks} cycle={len(route)}")


if __name__ == "__main__":
    for case in [(2, 3, 2), (3, 2, 3), (4, 2, 4), (4, 3, 2), (6, 2, 3), (10, 2, 2)]:
        audit(*case)
