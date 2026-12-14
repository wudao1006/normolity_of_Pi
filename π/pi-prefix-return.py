#!/usr/bin/env python3
"""Find the first nontrivial multiplier with prescribed real and modular digits."""

import argparse
import runpy
from fractions import Fraction
from pathlib import Path

tool = runpy.run_path(str(Path(__file__).with_name("pi-multiplier-cover.py")))
floor_sum = tool["affine_floor_sum"]
pi_bounds = tool["pi_bounds"]


def first_return(k: int, suffix: str, t: int, s: int) -> tuple[int, int]:
    """Return the least u=1+10^t*v, v>=1, and the certified fractional word."""
    if min(k, t, s) < 0 or (suffix and not (suffix.isascii() and suffix.isdigit())):
        raise ValueError("nonnegative precisions and a decimal suffix required")
    terms = k + len(suffix) + t + s + 10
    step, modulus = 10**t, 10**s
    cells = 10**(k + len(suffix))
    while True:
        lo, hi = pi_bounds(terms)
        if int(lo * 10**k) != int(hi * 10**k):
            terms *= 2
            continue
        word = int(lo * 10**k) % 10**k * 10**len(suffix) + int(suffix or "0")
        start = Fraction((int(lo) % modulus) * cells + word, modulus * cells)
        end = start + Fraction(1, modulus * cells)

        def count(n: int) -> int | None:
            sums = []
            for edge in (start, end):
                def evaluate(x):
                    return floor_sum(n, step * x / modulus, (1 + step) * x / modulus - edge)
                lower = evaluate(lo)
                if lower != evaluate(hi):
                    return None
                sums.append(lower)
            return sums[0] - sums[1]

        low, high = 0, 1
        while (hits := count(high)) == 0:
            low, high = high, high * 2
        if hits is not None:
            # The two certified sums at high certify every shorter prefix too.
            while low + 1 < high:
                mid = (low + high) // 2
                if count(mid):
                    high = mid
                else:
                    low = mid
            return 1 + step * high, word
        terms *= 2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prefix", type=int)
    parser.add_argument("suffix", nargs="?", default="")
    parser.add_argument("--t", type=int, default=0)
    parser.add_argument("--s", type=int, default=0)
    args = parser.parse_args()
    u, word = first_return(args.prefix, args.suffix, args.t, args.s)
    print(f"u={u} fractional_word={word:0{args.prefix+len(args.suffix)}d}")
