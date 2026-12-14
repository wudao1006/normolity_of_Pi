#!/usr/bin/env python3
"""Finite integer checks for the placement and repeated-window arguments."""

from itertools import product
from math import comb


def check_grid(largest, parity, ratio):
    # All positions are measured in units s_j, not in decimal places.
    unit = 32 * largest * 2**16
    centers = []
    count = 0
    p = 256
    while p <= largest:
        step = unit // (32 * p)
        # Fixing i+l leaves one arithmetic progression of reserved sites.
        for total in range(32 * p, 64 * p + 1408):
            lo = max(0, total - 64 * p + 1)
            hi = min(1408, total - 32 * p)
            center = (2 * total + 9) * step // 2
            left = center + 4 * lo + 1 + 2 * parity
            right = center + 4 * hi + 1 + 2 * parity
            if not (unit <= (total + 4)*step < left <= right < (total + 5)*step <= 4*unit):
                raise ArithmeticError(("site bounds", p, total))
            # A site coming from the previous level is odd in units s_(j-1).
            if ratio * left % 4 == 1 + 2 * (1 - parity) or left % 2 == 0:
                raise ArithmeticError(("level collision", p, total))
            centers.append(center)
            count += hi - lo + 1
        p *= 2
    centers.sort()
    if min(b - a for a, b in zip(centers, centers[1:])) < 2**15:
        raise ArithmeticError("center separation")
    if count != 1409 * 32 * (2 * largest - 256):
        raise ArithmeticError("incomplete grid")
    return count


def check_bins():
    checked = 0
    for length in range(4, 65):
        # Translate the first source and displacement to zero. In a common
        # bin both differences have absolute value strictly below L/4.
        bound = (length - 1) // 4
        for du, dz in product(range(-bound, bound + 1), repeat=2):
            if not dz:
                continue
            v = max(0, du)
            if not (v + length <= min(2 * length, du + 2 * length)):
                raise ArithmeticError("common source")
            if not (0 < 4 * abs((v + dz) - v) < length):
                raise ArithmeticError("target distance")
            checked += 1
    return checked


def check_distances():
    checked = 0
    for m in range(2, 13):
        # One column at a time: summing gives the full Hamming inequality.
        for bits in product((0, 1), repeat=m):
            distances = sum(x != y for i, x in enumerate(bits) for y in bits[i+1:])
            if m * distances > 2 * sum(bits) * comb(m, 2):
                raise ArithmeticError(("mean distance", bits))
            checked += 1
    return checked


if __name__ == "__main__":
    for largest in (256, 512, 1024):
        for parity, ratio in product((0, 1), (1, 2)):
            count = check_grid(largest, parity, ratio)
        print(f"P_max={largest}: {count} sites in progressions; both parities and ratios.")
    print(f"Checked {check_bins()} window pairs and {check_distances()} binary columns.")
