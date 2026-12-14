#!/usr/bin/env python3
"""Shortest relative-turn certificate forcing a given decimal word."""

import argparse
from itertools import product
from math import gcd


def rotate(word, offset, base):
    return tuple((d + offset) % base for d in word)


def certificate(word, base=10):
    k = len(word)
    order, index = [0], base
    for step in range(1, k + 1):
        shift = (word[step] - word[0]) % base if step < k else 1
        new_index = gcd(index, shift)
        if new_index == index or word[step:] != rotate(word[:k-step], shift, base):
            continue
        # Repeat the old path in successive cosets, joining endpoints by shift.
        stride = order[-1] + shift
        order = [(a + j * stride) % base
                 for j in range(index // new_index) for a in order]
        index = new_index
        if index == 1:
            break
    path = word
    for offset in order[1:]:
        target = rotate(word, offset, base)
        overlap = next(i for i in range(k-1, -1, -1)
                       if path[len(path)-i:] == target[:i])
        path += target[overlap:]
    turns = tuple((b-a) % base for a, b in zip(path, path[1:]))
    return path, turns


def exact_length(word, base):
    """Subset DP over all possible orders, independent of the subgroup rule."""
    words = [rotate(word, i, base) for i in range(base)]
    k = len(word)
    cost = [[next(s for s in range(1, k+1) if u[s:] == v[:k-s])
             for v in words] for u in words]
    dp = {(1, 0): k}
    for mask in range(1, 1 << base, 2):
        for i in range(base):
            if (mask, i) not in dp:
                continue
            for j in range(base):
                if not mask & (1 << j):
                    key = mask | (1 << j), j
                    dp[key] = min(dp.get(key, base*k), dp[mask, i] + cost[i][j])
    return min(v for (mask, _), v in dp.items() if mask == (1 << base)-1)


def audit():
    count = 0
    for base, limit in [(3, 6), (4, 5), (6, 4), (10, 3)]:
        for k in range(1, limit+1):
            for tail in product(range(base), repeat=k-1):
                word = (0,) + tail
                path, turns = certificate(word, base)
                windows = {path[i:i+k] for i in range(len(path)-k+1)}
                assert all(rotate(word, a, base) in windows for a in range(base))
                assert len(turns) + 1 == exact_length(word, base)
                count += 1
    print(f"Verified {count} rotation classes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("word", nargs="?")
    parser.add_argument("--audit", action="store_true")
    args = parser.parse_args()
    if args.audit:
        audit()
    if args.word is not None:
        if not (args.word.isascii() and args.word.isdigit()):
            parser.error("expected a nonempty decimal word")
        target = tuple(map(int, args.word))
        path, turns = certificate(target)
        assert len(path) == exact_length(target, 10)
        print("steps:", len(turns))
        print("path:", "".join(map(str, path)))
        print("turns:", "".join(map(str, turns)))
    elif not args.audit:
        parser.error("provide a word or --audit")
