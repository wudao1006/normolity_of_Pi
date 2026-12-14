#!/usr/bin/env python3
"""Small exact word checks for the local-route proof, without a pi oracle."""

from itertools import combinations, product


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def clock():
    labels = (0, 1, 2, 3, 4, 9, 8, 7, 6, 5)
    place = {digit: i for i, digit in enumerate(labels)}
    seen = {}
    for word in product(range(10), repeat=5):
        code = tuple((place[x] % 5, (place[y]-place[x]) % 10) for x, y in zip(word, word[1:]))
        canonical = min(word, tuple(9-x for x in word))
        require(seen.setdefault(code, canonical) == canonical, word)
    require(len(seen) == 50_000, "class count")
    print("clock: 100000 words, 50000 classes")


def excess(word):
    best = 0
    for d in range(1, len(word)):
        run = 0
        for a, b in zip(word, word[d:]):
            run = run+1 if a == b else 0
            best = max(best, run-d)
    return best


def sliding(word, k):
    K = k-excess(word)
    if K <= 0:
        return 0, 0
    W = [word[i:i+k] for i in range(len(word)-k+1)]
    p = len(set(W))
    previous = None
    cuts = merged = 0
    for a in range(len(W)):
        seen = {}
        for j in range(a, len(W)):
            if W[j] in seen:
                i = seen[W[j]]
                break
            seen[W[j]] = j
        else:
            break
        if previous is not None:
            x, y = previous
            require(i >= x and j >= y, ("monotone", word, a))
            if (x, y) != (i, j):
                require(x == a-1, ("source", word, a))
                if max(i-x, j-y) >= K:
                    require(2*K <= j-x <= p+1, ("cut", word, a))
                    cuts += 1
                else:
                    require(y-x == j-i and word[x:i+k] == word[y:j+k], ("merge", word, a))
                    merged += 1
        previous = (i, j)
    return cuts, merged


def seams(core, gaps, k):
    length = len(core)
    E = excess(core)
    s = max(map(len, gaps))
    spread = s-min(map(len, gaps))
    lo, hi = s+E+1, k-s-spread-E-1
    if lo > hi or k-lo > length:
        return 0, 0
    count = 0
    events = {}
    for i in range(lo, hi+1):
        for gap in gaps:
            w = core[-i:] + gap + core[:k-i-len(gap)]
            require(len(w) == k, "length")
            for j, previous in events.get(w, ()):
                delta = i-j
                theta = delta-len(previous)
                require(j < i and j <= delta+E, ("first overlap", w, i, j))
                require(k-i-len(gap) <= delta+len(gap)-len(previous)+E, ("last overlap", w))
                require(theta > 0 and core[:theta] == core[-theta:] and 2*theta <= length+E,
                        ("border", core, theta))
                count += 1
            events.setdefault(w, []).append((i, gap))
    return 1, count


if __name__ == "__main__":
    clock()
    audits = [sliding(bytes(w), 3) for w in product(range(2), repeat=14)]
    cuts, merged = map(sum, zip(*audits))
    require(cuts > 0 and merged > 0, "no cuts or merges")
    print(f"sliding: {cuts} cuts, {merged} merges")
    cases = matches = 0
    for bits in product(b"01", repeat=12):
        for gaps in combinations((b"", b"0", b"1", b"01"), 3):
            sample, hits = seams(bytes(bits), gaps, 13)
            cases += sample
            matches += hits
    require(matches > 0, "no cross-gap matches")
    print(f"cross-gap: {cases} nonempty cases, {matches} phase pairs")
