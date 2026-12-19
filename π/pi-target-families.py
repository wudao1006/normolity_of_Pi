#!/usr/bin/env python3
"""Check circle crossings exactly and audit small target-family graphs."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import ceil, prod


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


def graph(k, removed):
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
    return edges, reach


def first_fork(edges, reach):
    size = len(reach)
    for v in range(size):
        internal = [(u, bit) for start, u, bit in edges if start == v and v in reach[u]]
        if len(internal) == 2:
            return v, internal, edges
    return None


def circular_windows(width, k):
    for x in range(2**width):
        bits = f"{x:0{width}b}" * 2
        yield tuple(int(bits[i:i+k], 2) for i in range(width))


def check_adjacent(removed, edges, reach, rings):
    """Binary k=4: enumerate the four- and five-step closed walks independently."""
    size = len(reach)
    matches = [[] for _ in range(size//2)]
    short = long = 0
    for v, u, _ in edges:
        if v not in reach[u]:
            continue
        period = sum(v in reach[z] for z in reach[v])
        if 4 % period == 0:
            short += 1
        elif period == 5:
            long += 1
        else:
            continue
        matches[v % (size//2)].append((v, u))
    forced = set()
    for rows in matches:
        # Along a strict forward edge, the set of reachable vertices shrinks.
        rows.sort(key=lambda pair: -len(reach[pair[0]]))
        for i, (v, _) in enumerate(rows):
            for _, u in rows[:i]:
                forced.add(2*v + u % 2)
    if any(not (removed >> edge & 1) for edge in forced):
        raise ArithmeticError(("cross edge", removed, forced))
    pairs = sum(a % size == b//2 for a in forced for b in forced)
    if pairs < max(0, short + long - size):
        raise ArithmeticError(("degree count", removed, pairs))
    for width, walks in rings.items():
        untouched = adjacent = deleted = 0
        for walk in walks:
            d = sum(removed >> edge & 1 for edge in walk)
            untouched += d == 0
            deleted += d
            if width == 5:
                p = sum(a in forced and b in forced for a, b in zip(walk, walk[1:]+walk[:1]))
                adjacent += p
                if d and d <= p and len(set(walk)) > 1:
                    raise ArithmeticError(("nonconstant exception", removed, walk))
        if deleted != width * 2**(width-4) * removed.bit_count():
            raise ArithmeticError(("incidences", removed, width))
        if width == 4 and untouched != short:
            raise ArithmeticError(("short cycles", removed))
        if width == 5 and (adjacent != 5*pairs or deleted < 32+adjacent-long-2):
            raise ArithmeticError(("adjacent bound", removed))


def decimal_bound():
    n = 10**9
    # P >= slope * M - penalty, keeping all positive threshold pairs r+s <= 4.
    levels = [(r, s) for r in range(1, 4) for s in range(1, 5-r)]
    slope = len(levels)
    penalty = sum(r+s for r, s in levels) * (n//10)
    lower = Fraction(100*n + 11*(slope*10*n - penalty) - 10, 110 + 110*slope)
    if ceil(lower) != 958441559:
        raise ArithmeticError(lower)
    print(f"adjacent-pair lower bound: {ceil(lower):,}")


def rectangle_bound():
    penalty = [max(4+d, 3*d) for d in range(11)]
    for x in range(6):
        for y in range(x, 11-x):
            extra = x*max(0, y-6)
            if 2*x*y - 4*extra < 3*(x+y) - penalty[y-x]:
                raise ArithmeticError(("row estimate", x, y))
            for i, j in product(range(x+1), range(y+1)):
                if i*y+j*x-i*j > 6*(i+j) + extra:
                    raise ArithmeticError(("edge charge", x, y, i, j))

    maximum = 0
    for count, rows in enumerate(combinations_with_replacement(range(11), 10), 1):
        cost = sum(penalty[b-a] for a, b in combinations(rows, 2))
        maximum = max(maximum, cost - 3*sum((a-4)**2 for a in rows))
    if (count, maximum) != (184756, 272):
        raise ArithmeticError(("row profiles", count, maximum))
    offset = 2*maximum*10**7 + 6*16*10**8
    lower = Fraction(96*10**10 - offset, 24+96*10)
    if ceil(lower) != 960325204:
        raise ArithmeticError(lower)
    print(f"{count:,} row profiles; max {maximum}; rectangle lower bound: {ceil(lower):,}")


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
    rings = {w: list(circular_windows(w, k)) for w in (4, 5)} if k == 4 else {}
    for removed in range(1 << (2*size)):
        edges, reach = graph(k, removed)
        fork = first_fork(edges, reach)
        if fork is None:
            passed += 1
            best = min(best, removed.bit_count())
            if rings:
                check_adjacent(removed, edges, reach, rings)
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
    decimal_bound()
    rectangle_bound()
    circle_counts()
