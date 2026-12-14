#!/usr/bin/env python3
"""Check the finite separation hypothesis of section 95 on certified digits."""

import argparse
import json
import math
import runpy
from pathlib import Path


def pi_digits(length: int) -> str:
    bounds = runpy.run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"]
    scale = 10**length
    terms = 3 * length // 4 + 8
    while True:
        lo, hi = bounds(terms)
        a, b = int(lo * scale), int(hi * scale)
        if a == b:
            return str(a)[1:]
        terms *= 2


def first_close_pair(digits: str, length: int) -> tuple[int, int] | None:
    last = {}
    for j in range(len(digits) - length + 1):
        word = digits[j:j + length]
        i = last.get(word)
        if i is not None and 3 * (j - i) <= 2 * length:
            return i, j
        last[word] = j
    return None


def bad_scale(digits: str, k: int, blocks: int, offset: int) -> bool:
    # For a fixed displacement h*k all source positions form a union of intervals.
    for h in range(1, blocks):
        shift = h * k
        for i in range(blocks - h):
            for u in range(i * k, (i + offset) * k + 1):
                if digits[u:u + k] == digits[u + shift:u + shift + k]:
                    return True
    return False


def audit(n: int, offset: int) -> dict:
    cap = math.isqrt(math.isqrt(n))
    length = n // 2
    digits = pi_digits((2 * (offset + cap) + 1) * n)
    pair = first_close_pair(digits, length)
    blocks = cap if pair is None else min(cap, (pair[1] + length - n - 1) // (2 * n) - offset)
    if blocks < 2:
        return {"N": n, "blocks": None, "first_close_pair": pair}
    bad = [k for k in range(n, 2 * n) if bad_scale(digits, k, blocks, offset)]
    limit = (8 * (offset + blocks) + 1) * 2 * blocks * (blocks - 1)
    if len(bad) > limit:
        raise ArithmeticError("collision count exceeds the separation bound")
    return {"N": n, "certified_digits": len(digits), "offset_factor": offset,
            "blocks": blocks, "first_close_pair": pair, "bad_scales": bad,
            "bound": min(limit, n)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("N", type=int)
    parser.add_argument("--offset", type=int, default=1)
    args = parser.parse_args()
    if args.N < 16 or args.offset < 0:
        parser.error("require N >= 16 and offset >= 0")
    print(json.dumps(audit(args.N, args.offset)))
