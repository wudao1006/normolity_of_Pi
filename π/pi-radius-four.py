#!/usr/bin/env python3
"""Certify when every ten-digit target has a window within four substitutions."""

from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
import subprocess


def require(ok, details):
    if not ok:
        raise ArithmeticError(details)


def certified_digits(length):
    program = "process.stdout.write(require('./pi-circle-stream').checkedPrefix(Number(process.argv[1])))"
    digits = subprocess.check_output(["node", "-e", program, str(length)],
                                     cwd=Path(__file__).parent)
    require(len(digits) == length and digits.isdigit(), "invalid decimal prefix")
    return bytes(d-48 for d in digits)


def suffix_masks(base):
    size = base**5
    masks = []
    for i in range(5):
        stride = base**i
        zero = ((1 << size)-1)//((1 << (base*stride))-1)*((1 << stride)-1)
        # OR together every offset from 0 through base-1, without a loop per digit.
        offsets = []
        span = 1
        while span < base:
            inc = min(span, base-span)
            offsets.append(stride*inc)
            span += inc
        masks.append((zero, offsets))
    return masks


def expand(bits, masks):
    """Union of all words obtainable by changing at most one suffix digit."""
    out = 0
    for zero, offsets in masks:
        lane = bits
        for shift in offsets:
            lane |= lane >> shift
        lane &= zero
        for shift in offsets:
            lane |= lane << shift
        out |= lane
    return out


def value(digits, base):
    n = 0
    for d in digits:
        n = n*base+d
    return n


def unpack(n, base):
    word = bytearray(5)
    for i in reversed(range(5)):
        n, word[i] = divmod(n, base)
    return bytes(word)


def project(word, positions):
    return tuple(word[j] for j in positions)


def suffix_filter(text, base):
    # Each table fixes some prefix digits. Its rows are suffix bitsets, not windows.
    masks = suffix_masks(base)
    size = base**5
    tables = []
    for radius in (2, 1):
        for pos in combinations(range(5), radius+1):
            rows = defaultdict(lambda: bytearray((size+7)//8))
            for i in range(len(text)-9):
                key = project(text[i:i+5], pos)
                y = value(text[i+5:i+10], base)
                rows[key][y//8] |= 1 << (y % 8)
            table = {}
            for key, row in rows.items():
                bits = int.from_bytes(row, "little")
                for _ in range(radius):
                    bits = expand(bits, masks)
                table[key] = bits
            tables.append((pos, table))
    full = (1 << size)-1
    for n in range(size):
        x = unpack(n, base)
        possible = full
        for pos, table in tables:
            possible &= ~table.get(project(x, pos), 0)
            if not possible:
                break
        while possible:
            low = possible & -possible
            yield x + unpack(low.bit_length()-1, base)
            possible ^= low


def distance(a, b):
    return sum(x != y for x, y in zip(a, b, strict=True))


def missing(text, base):
    # Remaining splits of four substitutions: (0,4), (1,3), (4,0).
    left = defaultdict(list)
    right = defaultdict(list)
    for i in range(len(text)-9):
        x, y = text[i:i+5], text[i+5:i+10]
        left[x].append(y)
        right[y].append(x)
    survivors = set()
    candidates = 0
    for target in suffix_filter(text, base):
        candidates += 1
        x, y = target[:5], target[5:]
        if any(distance(y, b) <= 4 for b in left.get(x, ())):
            continue
        if any(distance(x, a) <= 4 for a in right.get(y, ())):
            continue
        if any(distance(y, b) <= 3
               for j in range(5) for c in range(base) if c != x[j]
               for b in left.get(x[:j]+bytes([c])+x[j+1:], ())):
            continue
        survivors.add(target)
    return candidates, survivors


def packed_hits(text, start, targets):
    # One hex digit per decimal digit. Collapse every nonzero XOR nibble to one bit.
    packed = {value(t, 16): t for t in targets}
    hits = {}
    window = value(text[start-9:start], 16)
    for end in range(start, len(text)):
        window = ((window << 4)+text[end]) & ((1 << 40)-1)
        for code in tuple(packed):
            mismatch = window ^ code
            mismatch |= mismatch >> 1
            mismatch |= mismatch >> 2
            if (mismatch & 0x1111111111).bit_count() <= 4:
                hits[packed.pop(code)] = end+1
        if not packed:
            return hits
    raise ArithmeticError(f"prefix too short: {len(packed)} targets still missing")


def audit():
    for base in (2, 3):
        text = bytes(value_ % base for value_ in b"31415926535897932384626433832795028841971")
        targets = {bytes(t) for t in product(range(base), repeat=10)}
        for end in (10, 19, 35):
            _, result = missing(text[:end], base)
            brute = {t for t in targets if all(distance(t, text[j:j+10]) > 4
                                                 for j in range(end-9))}
            require(result == brute, (base, end, len(result), len(brute)))
            first = {}
            for i in range(end, len(text)):
                for t in brute:
                    if distance(t, text[i-9:i+1]) <= 4:
                        first.setdefault(t, i+1)
            require(packed_hits(text, end, first) == first, (base, end))
        print("brute force matched:", base, "symbols,", len(targets), "targets", flush=True)


def decimal(word):
    return "".join(map(str, word))


def main():
    audit()
    start = 120_000
    text = certified_digits(220_000)
    candidates, remaining = missing(text[:start], 10)
    print("prefix:", start, "candidates:", candidates, "missing:", len(remaining), flush=True)
    require(remaining, "shorten first stage to certify the last target")
    hits = packed_hits(text, start, remaining)
    last = max(hits.values())
    for target, end in sorted(hits.items(), key=lambda item: (item[1], item[0]))[-5:]:
        window = text[end-10:end]
        print(decimal(target), "first end:", end, "window:", decimal(window),
              "distance:", distance(target, window))
    for target, end in hits.items():
        if end == last:
            exact = min(distance(target, text[i:i+10]) for i in range(end-10))
            require(exact > 4 and distance(target, text[end-10:end]) <= 4, (end, target))
            print("last target:", decimal(target), "minimum distance before:", exact)


if __name__ == "__main__":
    main()
