#!/usr/bin/env python3
"""Check circle crossings exactly and audit small target-family graphs."""

from itertools import product
from math import prod


def positive(a, b):
    """Sign test for a + b * (1 + sqrt(5)) / 2, including zero."""
    r = 2*a + b
    if b > 0:
        return r >= 0 or 5*b*b > r*r
    return r > 0 and r*r > 5*b*b


def circle_counts():
    total = hits = zeros = 0
    for d in product(range(-9, 10), repeat=5):
        weight = prod(10-abs(t) for t in d)
        total += weight
        a, b, c, e, f = d
        y = (-a-e, -b-c)
        next_y = (-b-f, -c-e)
        if not positive(*y) and positive(*next_y):
            hits += weight
        if y == (0, 0) and next_y == (0, 0):
            zeros += weight
    if total != 10**10 or zeros != 341650 or hits != 999965835:
        raise ArithmeticError((total, zeros, hits))
    print(f"{19**5:,} difference vectors; {total:,} words; {zeros:,} zero; {hits:,} crossings")


def first_fork(k, removed):
    """Use transitive closure on tiny binary graphs, including parallel loops."""
    size = 2**(k-1)
    reach = [{v} for v in range(size)]
    edges = [(w//2, w % size, w % 2) for w in range(2*size) if not removed >> w & 1]
    for v, u, _ in edges:
        reach[v].add(u)
    for u in range(size):
        for row in reach:
            if u in row:
                row.update(reach[u])
    for v in range(size):
        internal = [(u, bit) for start, u, bit in edges if start == v and v in reach[u]]
        if len(internal) == 2:
            return v, internal, edges
    return None


def return_word(v, u, bit, edges):
    queue = [(u, str(bit))]
    seen = {u}
    for current, word in queue:
        if current == v:
            return word
        for start, end, letter in edges:
            if start == current and end not in seen:
                queue.append((end, word + str(letter)))
                seen.add(end)
    raise ArithmeticError("missing return path")


def audit(k):
    size = 2**(k-1)
    best = 2*size
    passed = 0
    for removed in range(1 << (2*size)):
        fork = first_fork(k, removed)
        if fork is None:
            passed += 1
            best = min(best, removed.bit_count())
            continue
        v, internal, edges = fork
        a, b = (return_word(v, u, bit, edges) for u, bit in internal)
        blocks = (a+b, b+a)
        if blocks[0] == blocks[1] or len(a+b) > 2*size:
            raise ArithmeticError("bad blocks")
        # Include all possible boundaries, even when a block is shorter than k.
        for parts in product(blocks, repeat=1+(k-2+len(a+b))//len(a+b)):
            stream = "".join(parts)
            for j in range(len(stream)-k+1):
                if removed >> int(stream[j:j+k], 2) & 1:
                    raise ArithmeticError((k, removed, stream))
    if k*best < size:
        raise ArithmeticError("rotation lower bound violated")
    print(f"binary k={k}: {passed}/{1 << (2*size)} tables pass, minimum size {best}")


if __name__ == "__main__":
    for width in range(1, 5):
        audit(width)
    circle_counts()
