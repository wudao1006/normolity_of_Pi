#!/usr/bin/env python3
"""Exact finite certificate for pi-atan-short.md. No sampled phases or pi digits."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import prod


# End exponent and number of choices at each successive base-seven position.
INITIAL = ((7, "333334"), (12, "22115"), (18, "432216"),
           (26, "43222115"), (33, "4322216"))
REGULAR = ("23322116", "333222116")
BINARY_INITIAL = ((18, "222112222212"), (26, "22222112"), (33, "2222212"))
BINARY_REGULAR = ("22222112", "222222112")
MIN_KEEP = 4


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def width(m):
    j = m + 2
    return (F(8, 3**j) + F(4, 7**j)) / j


def exponent(m):
    u = width(m)
    e = 0
    while u <= 1:
        e += 1
        u *= 7
    return e


def partial(m):
    return sum((-1)**(j // 2) * width(j - 2) for j in range(1, m + 1, 2))


def check_arithmetic():
    s9 = partial(9)
    require(314159 < 10**5 * (s9 - width(9)) < 10**5 * s9 < 314160,
            "fixed initial correction")
    require(F(9 * 13, 11) * (1 + F(3, 7)**11 / 2) < 11, "ratio")
    require(exponent(7) == 6, "initial lattice")
    starts = [m for m in range(9, 82, 2) if exponent(m) == exponent(m - 2) + 2]
    require(starts == [17, 27, 41, 53, 67, 81], starts)
    require([exponent(m) for m in starts] == [12, 18, 26, 33, 41, 49], starts)

    # Positions 2..6 encode r_9. Starting at 7, every nontrivial digit
    # must be available at an actual cutoff, including position 33.
    digits = {}
    for end, seq in INITIAL:
        require(end == 1 + len(digits) + len(seq), (end, seq))
        for count in seq:
            digits[len(digits) + 2] = int(count) - 1
    require("".join(s for _, s in INITIAL[:2])[5:] == "422115", "fixed start")
    require(INITIAL[-1][1][-1] == "6", "first regular digit")
    indices = {exponent(m): m for m in range(9, 54, 2)}
    for e in range(7, 34):
        if digits[e]:
            require(e in indices and 9 * digits[e] <= 8 * 7**e * width(indices[e]), e)
    for end, _ in INITIAL[:-1]:
        require(digits[end + 1] <= 3 and digits[end + 2] <= 2, ("tail", end))
    require(F(3, 7) + F(2, 49) + F(5, 6 * 49) < F(1, 2), "tail diameter")

    # Lower bounds for the hypothetical uninterrupted run, j = 0..6.
    lower = [F(49 * 7**j * 81, 9**(j + 1) * (81 + 2*j + 2))
             / (1 + F(3, 7)**81 / 2) for j in range(7)]
    for a in (53, 67):
        require(all(7**(exponent(a) + j) * width(a + 2*j) >= v
                    for j, v in enumerate(lower)), ("early run", a))
    require(lower[-1] > 1 and 7 * F(7, 9)**8 < 1, "run length")
    require(F(8, 9) * lower[0] > 5 - F(2, 7), "first pair")
    require(all(8 * lower[j] > 9 * d for j, d in enumerate((3, 2, 2, 1, 1), 1)),
            "interior digits")
    require(F(8, 9) * F(9, 7)**7 > 5 and F(8, 9) * F(9, 7) > 1, "long run")
    require(min(lower[5], F(9, 7)) > F(25, 21), "binary interior")
    require(7**9 < 2**26 and 7**18 < 2**51, "scale bounds")


@lru_cache(maxsize=None)
def suffixes(seq):
    """All nontrivial suffix digit sets, shortest first, translated to start at 0."""
    points = [0]
    sets = []
    for j, count in enumerate(reversed(seq)):
        if count != "1":
            points = [k * 7**j + x for k in range(int(count)) for x in points]
            sets.append(points)
    return sets


def excluded(seq, unit, period, drift, length):
    """Upper bound on losses for all periods in [period, period + drift]."""
    size = prod(map(int, seq))
    best = size
    for points in suffixes(seq):
        wraps = (points[-1] * unit + length) // period
        arc = length + wraps * drift
        if arc >= period:
            break
        residues = [unit * x for x in points]
        if wraps:
            residues = sorted(x % period for x in residues)
            residues += [x + period for x in residues]
        right = most = 0
        for left in range(len(points)):
            while right < len(residues) and residues[right] - residues[left] <= arc:
                right += 1
            most = max(most, right - left)
        best = min(best, most * (size // len(points)))
    return best


def arc_length(upper, z, denominator=100):
    # Only differences of integer centers need to fit. Round down once.
    return (2 * upper + denominator * z) // (2 * denominator)


def initial_check(end, seq, first, denominator, threshold=5):
    size = prod(map(int, seq))
    period = 7**end
    losses = []
    n = first
    while period >= threshold * 10**n:
        z = 10**n
        losses.append(excluded(seq, z, period, 0, arc_length(period, z, denominator)))
        n += 1
    keep = size - sum(losses)
    require(keep >= MIN_KEEP, (seq, first, losses))
    print(f"{seq}  n={first}..{n-1}  1/{denominator}  {losses}  keep >= {keep}/{size}")
    return n


def split(seq, a, b, z):
    """Certify an entire interval [a/z,b/z] for the smallest scaled period."""
    periods = []
    while a < 5 * 7**len(seq) * z:
        periods.append((a, b - a, arc_length(b, z)))
        a *= 10
        b *= 10
    for cut in (1, 4):
        head, tail = seq[:-cut], seq[-cut:]
        span = suffixes(tail)[-1][-1] * z
        remaining = [prod(map(int, tail))]
        for p, drift, length in periods:
            count = remaining[-1] - excluded(tail, z, p, drift, length)
            if count <= 0:
                break
            remaining.append(count)
        # Small periods go to the tail. Reserve its full span for the head.
        heads = prod(map(int, head))
        for k in range(len(periods) - 1, 0, -1):
            p, drift, length = periods[k]
            heads -= excluded(head, 7**cut * z, p, drift, length + span)
            if heads <= 0:
                break
            if k < len(remaining) and heads * remaining[k] >= MIN_KEEP:
                return cut
    return None


def certify(seq, a=5, b=50, z=1):
    cut = split(seq, a, b, z)
    if cut is not None:
        return Counter([cut]), z.bit_length() - 1
    require(z < 2**16, ("uncovered interval", seq, a, b, z))
    left, dl = certify(seq, 2*a, a+b, 2*z)
    right, dr = certify(seq, a+b, 2*b, 2*z)
    return left + right, max(dl, dr)


def check_binary():
    eligible = {exponent(m) for m in range(9, 54, 2)
                if 21 * width(m) * 7**exponent(m) >= 25}
    require(eligible == {e for e, c in enumerate("".join(s for _, s in BINARY_INITIAL), 7)
                         if c == "2"}, "binary schedule")
    require(exponent(15) == 10 and 10 not in eligible, "inactive fourth switch")
    s17 = partial(17)
    words = {}
    for bits in range(8):
        prefix = f"{bits:03b}"
        n = len(prefix) - len(prefix.lstrip("1"))
        r17 = sum(F((-1)**j * int(bit), 7**(7+j)) for j, bit in enumerate(prefix))
        scale = 10**(6 + n)
        lo = (s17 + r17 - width(17)) * scale
        hi = (s17 + r17) * scale
        require(int(lo) == int(hi), ("six digits", prefix))
        word = int(lo) % 10**6
        require(words.setdefault(n, word) == word, ("word conflict", prefix))
    print("Binary obstruction", words)

    first = 0
    for end, seq in BINARY_INITIAL:
        first = initial_check(end, seq, first, 10**7, threshold=1000)
    for seq in BINARY_REGULAR:
        losses = []
        a = 1000
        while a < 1000 * 7**len(seq):
            losses.append(excluded(seq, 1, a, 9*a, arc_length(10*a, 1, 10**7)))
            a *= 10
        keep = prod(map(int, seq)) - sum(losses)
        require(keep >= MIN_KEEP, (seq, losses))
        print(f"{seq}  all phases  {losses}  keep >= {keep}")


if __name__ == "__main__":
    check_arithmetic()
    first = 0
    for end, seq in INITIAL:
        first = initial_check(end, seq, first, 100)
    for start in range(5):
        require(initial_check(12, "422115", start, 10**(6 - start)) == 10, start)
    for seq in REGULAR:
        counts, depth = certify(seq)
        print(f"{seq}  cut 1: {counts[1]}  cut 4: {counts[4]}  max depth: {depth}")
    check_binary()
