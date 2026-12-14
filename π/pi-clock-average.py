#!/usr/bin/env python3
"""Finite checks for the clock-average argument. No pi digits required."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def pair(x):
    return min(x, 9-x)


def signed_images(labels):
    for reverse in product((False, True), repeat=len(labels)):
        yield tuple(9-x if flip else x for x, flip in zip(labels, reverse))


def clock_groups():
    groups = Counter()
    for order in permutations(range(1, 5)):
        for tail in signed_images(order):
            half = (0,) + tail
            circle = half + tuple(9-x for x in half)
            rotations = frozenset(tuple(circle[(circle.index(a)+d) % 10]
                                        for a in range(10)) for d in range(10))
            groups[rotations] += 1
    require(len(groups) == 96 and set(groups.values()) == {4}, groups)
    owners = {}
    for group in groups:
        for rot in group:
            if pair(rot[0]) != 0:
                require(rot not in owners, rot)
                owners[rot] = group
    require(len(owners) == 96*8, len(owners))
    print("clock groups:", len(groups), "nontrivial non-half rotations:", len(owners))

    for r, expected in enumerate((16, 4, 2, 1), start=2):
        maximum = 0
        # One digit from each source pair determines both ends of that pair.
        for source in combinations(range(5), r):
            targets = defaultdict(set)
            for rot, group in owners.items():
                target = tuple(rot[a] for a in source)
                targets[target].add(group)
                require(r == 5 or set(map(pair, target)) != set(source), (source, target))
            maximum = max(maximum, max(map(len, targets.values())))
        require(maximum == expected, (r, maximum))
        print(f"r={r}: at most {maximum} groups per partial map")


def polynomial_checks():
    count = 0
    for r in range(1, 6):
        for order in permutations(range(r)):
            for images in signed_images(order):
                def move(x):
                    y = images[pair(x)]
                    return y if x < 5 else 9-y

                seen = set()
                coeff = [1]
                for a in range(r):
                    if a in seen:
                        continue
                    x = a
                    m = 0
                    while pair(x) not in seen:
                        seen.add(pair(x))
                        m += 1
                        x = move(x)
                    sign = 1 if x == a else -1
                    coeff = [b-sign*c for b, c in zip([0]*m+coeff, coeff+[0]*m)]
                require(len(coeff) == r+1 and coeff[-1] == 1, coeff)
                for a in range(r):
                    x = a
                    total = 0
                    for c in coeff:
                        total += c*(2*x-9)
                        x = move(x)
                    require(total == 0, (images, coeff, a))
                count += 1
    print("signed cycle polynomials:", count)


def sliding_checks():
    h = 4
    checked = shifted = 0
    for digits in product((0, 9), repeat=4*h):
        excess = 0
        for d in range(1, len(digits)):
            same = opposite = 0
            for a, b in zip(digits, digits[d:]):
                same = same+1 if a == b else 0
                opposite = opposite+1 if a+b == 9 else 0
                excess = max(excess, same-d, opposite-d)
            if excess >= h-1:
                break
        if excess >= h-1:
            continue
        m = 2*(h-excess)-1
        edges = tuple(a != b for a, b in zip(digits, digits[1:]))
        words = [edges[i:i+h-1] for i in range(3*h+1)]
        first = next((a for a in range(h+1) if len(set(words[a:a+m])) == m), None)
        require(first is not None, (digits, excess))
        shifted += first > 0
        checked += 1
    require(shifted > 0, "no shifted witness")
    print("single-pair sliding cases:", checked, "requiring a shift:", shifted)


def two_pair_checks():
    overlaps = short = 0
    for k in range(3, 10):
        for tail in product((0, 1), repeat=k-1):
            source = (0,) + tail
            if 1 not in source:
                continue
            # Relabel the second occurrence on the union of the two supports.
            for labels in permutations(range(4), 2):
                target = tuple(labels[x] for x in source)
                for d in range(1, k):
                    if source[d:] != target[:-d]:
                        continue
                    overlaps += 1
                    if 2*d < k:
                        require(set(labels) == {0, 1}, (source, labels, d))
                        require(all(len(set(source[i:i+d+1])) == 2 for i in range(k-d)),
                                (source, labels, d))
                        short += 1
    require(short > 0, "no short overlaps")
    print("two-pair overlaps:", overlaps, "short:", short)

    cases = 0
    for n in range(2, 7):
        # Enumerate change locations. A changed gap costs K-d, others cost d,
        # with K/3 <= d < K/2 for n >= 5. The span bound is affine in d.
        for changes in product((0, 1), repeat=n-1):
            z = sum(changes)
            if n >= 5 and z >= 2:
                require(all(z*(6-d)+(n-1-z)*d >= 12 for d in (2, 3)), changes)
                continue
            segment = [0]
            for c in changes:
                segment.append(segment[-1]+c)
            possible = sum(a != b for a, b in combinations(segment, 2))
            require(4*16*possible <= 96*n, changes)
            cases += 1
    print("support-change patterns retained:", cases)


if __name__ == "__main__":
    clock_groups()
    polynomial_checks()
    sliding_checks()
    two_pair_checks()
