#!/usr/bin/env python3
"""Exclude bounded-denominator matches, conditional on 24 Pi Delivery windows."""

import argparse
import hashlib
import json
from fractions import Fraction
from urllib.request import urlopen


N = 241_641_121_048
L = 10**10 + 9
M = 1000
D = 10**M
B = 10**499
STEP = L - M + 1
WINDOWS = 24
SHA256 = "ae2e9c375c0904669da41592d8dc1af55ef15ccc9a2aed64002c039e2528752f"


def checkpoints():
    left = 0
    for j in range(1, WINDOWS + 1):
        t = j * STEP
        right = min(t, N - L)
        if not (0 <= left <= right <= t and t + M <= N):
            raise ArithmeticError(f"invalid endpoints at j={j}")
        # The first block also covers s=0, one digit beyond the usual reach.
        exponent = M + t - left - L
        if exponent != (1 if j == 1 else 0):
            raise ArithmeticError(f"invalid error scale at j={j}")
        yield j, t, left, right, 10**exponent
        left = right + 1
    if left != N - L + 1:
        raise ArithmeticError("incomplete shift range")


def fetch(t):
    # API index 0 is the integer part; discard t fractional digits.
    url = f"https://api.pi.delivery/v1/pi?start={t + 1}&numberOfDigits={M}"
    with urlopen(url, timeout=30) as response:
        digits = json.load(response)["content"]
    if not (isinstance(digits, str) and len(digits) == M
            and digits.isascii() and digits.isdigit()):
        raise ValueError(f"invalid decimal window at start={t + 1}")
    return digits.encode("ascii")


def minimum_denominator(lo, hi, scale):
    """Least denominator in the closed interval [lo/scale, hi/scale]."""
    if not 0 < lo <= hi < scale:
        raise ValueError("interval must lie strictly inside (0,1)")
    p, q, u, w = 0, 1, 1, 1
    while True:
        # Jump only over mediants strictly outside the interval.
        if scale * (p + u) < lo * (q + w):
            n = (lo * q - scale * p - 1) // (scale * u - lo * w)
            p, q = p + n * u, q + n * w
        elif scale * (p + u) > hi * (q + w):
            n = (scale * u - hi * w - 1) // (hi * q - scale * p)
            u, w = u + n * p, w + n * q
        else:
            break
    if not (q > 0 and w > 0 and q * u - p * w == 1
            and scale * p < lo * q and hi * w < scale * u
            and lo * (q + w) <= scale * (p + u) <= hi * (q + w)):
        raise ArithmeticError("invalid Farey bracket")
    return q + w


def floor_decimal(value, places=12):
    scale = 10**places
    whole, tail = divmod(value.numerator * scale // value.denominator, scale)
    return f"{whole}.{tail:0{places}d}"


def verify():
    digest = hashlib.sha256()
    errors, denominators = [], []
    for j, t, left, right, k in checkpoints():
        digits = fetch(t)
        digest.update(digits)
        a = int(digits)
        midpoint = Fraction(2 * a + 1, 2 * D)
        nearest = midpoint.limit_denominator(B)
        error = 2 * D * abs(midpoint - nearest)
        denom = minimum_denominator(a - k, a + 1 + k, D)
        if error <= 1 + 2 * k or denom <= B:
            raise ArithmeticError(f"exclusion failed at j={j}")
        errors.append((error, j))
        denominators.append((denom, j))
        print(f"j={j:2} digits=[{t + 1},{t + M}] s=[{left},{right}] "
              f"threshold={1 + 2 * k} E>={floor_decimal(error)} "
              f"q_min/B>={floor_decimal(Fraction(denom, B))}")
    if digest.hexdigest() != SHA256:
        raise ValueError(f"window SHA-256 mismatch: {digest.hexdigest()}")
    error, je = min(errors)
    denom, jq = min(denominators)
    print(f"SHA-256={digest.hexdigest()}")
    print(f"min E>={floor_decimal(error)} (j={je}), "
          f"min q_min/B>={floor_decimal(Fraction(denom, B))} (j={jq})")
    print(f"Conditional on the sampled digits: |10^s*pi-a/b| > 10^(-{L}) "
          f"for 0 <= s <= {N - L}, 1 <= b <= 10^499.")


def audit():
    blocks = list(checkpoints())
    count = 0
    for scale in range(2, 34):
        for lo in range(1, scale):
            for hi in range(lo, scale):
                expected = next(q for q in range(1, scale + 1)
                                if (lo * q + scale - 1) // scale <= hi * q // scale)
                if minimum_denominator(lo, hi, scale) != expected:
                    raise ArithmeticError((lo, hi, scale))
                count += 1
    print(f"Offline: checked {len(blocks)} shift blocks and {count} closed intervals.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", action="store_true", help="check small cases offline only")
    if parser.parse_args().audit:
        audit()
    else:
        verify()
