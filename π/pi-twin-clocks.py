#!/usr/bin/env python3
"""Exhaustive two-clock decoder audit. No pi oracle and no long word scan."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import factorial


DIGITS = tuple(range(10))


def require(ok, details):
    if not ok:
        raise ArithmeticError(details)


def search():
    hist = Counter()
    winner = None
    rejected = 0
    for tail in permutations(DIGITS[1:]):
        f = (0,) + tail
        ring = f+f
        doubles = 0
        for step in range(1, 6):
            counts = [0]*10
            for x in DIGITS:
                c = (ring[x+step]-f[x]) % 10
                counts[c] += 1
                if counts[c] > 2:
                    break
            else:
                doubles += counts.count(2)*(1 if step == 5 else 2)
                continue
            rejected += 1
            break
        else:
            if not hist or doubles < min(hist):
                winner = f
            hist[doubles] += 1
    require(sum(hist.values())+rejected == factorial(9), hist)
    require(min(hist) == 16 and hist[16] == 160, hist)
    print("triple or larger:", rejected, "double counts:", dict(sorted(hist.items())))
    return winner


def edge_table(f):
    labels = defaultdict(list)
    for x, y in permutations(DIGITS, 2):
        labels[(y-x) % 10, (f[y]-f[x]) % 10].append((x, y))
    require(Counter(map(len, labels.values())) == {1: 58, 2: 16}, labels)
    ambiguous = set()
    for edges in labels.values():
        if len(edges) == 2:
            require(sum(6 in e for e in edges) == 1 and all(7 not in e for e in edges), edges)
            ambiguous.update(edges)
            if edges < sorted((b, a) for a, b in edges):
                print("paired edges:", edges)
    return ambiguous


def records(w, f):
    return tuple(((y-x) % 10, (f[y]-f[x]) % 10) for x, y in zip(w, w[1:]))


def direct(f):
    for k in range(2, 6):
        sizes = Counter()
        tagged = set()
        for w in product(DIGITS, repeat=k):
            key = records(w, f)
            sizes[key] += 1
            if len(set(w)) > 1:
                tagged.add((key, 6 in w))
        require(len(tagged) == 10**k-10, k)
        require(Counter(sizes.values()) == {1: 10**k-10-16*(2**k-2),
                                            2: 16*(2**(k-1)-1), 10: 1}, k)
    print("direct word checks: lengths 2 through 5")


def extensions(f, ambiguous):
    words = {(x,)*10 for x in DIGITS}
    for x, y in ambiguous:
        for tail in product((x, y), repeat=9):
            words.add((x,)+tail)
    require(len(words) == 16_362, len(words))
    after = [next(y for y in DIGITS if y != x and (x, y) not in ambiguous) for x in DIGITS]
    print("extensions of constant words:", after)
    for w in words:
        support = set(w)
        y = after[w[0]] if len(support) == 1 else next(x for x in DIGITS if x not in support)
        extended = w+(y,)
        # A forces a global translation. B allows it only for a constant displacement.
        for h in DIGITS[1:]:
            delta = (f[(w[0]+h) % 10]-f[w[0]]) % 10
            matches = [((f[(x+h) % 10]-f[x]) % 10 == delta) for x in extended]
            require(not all(matches), (extended, h))
            if len(support) == 2 and all(matches[:-1]):
                require((6 in w) != ((6-h) % 10 in w), (w, h))
    print("ambiguous length-10 words with unique extension:", len(words))


if __name__ == "__main__":
    positions = search()
    clock = "".join(str(positions.index(i)) for i in DIGITS)
    print("first optimal clock:", clock)
    require(clock == "0192648735", positions)
    pairs = edge_table(positions)
    direct(positions)
    extensions(positions, pairs)
