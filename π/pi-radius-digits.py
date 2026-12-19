#!/usr/bin/env python3
"""Emit certified fractional digits of pi, no newline. Requires gmpy2."""

import argparse
from hashlib import sha256
import sys

import gmpy2 as g


def prefix(n):
    scale = g.mpz(10) ** n
    precision = scale.bit_length() + 64

    def bound(direction):
        with g.context(precision=precision, round=direction):
            return g.mpz(g.floor(g.const_pi() * scale))

    lower = bound(g.RoundDown)
    if lower != bound(g.RoundUp) or lower // scale != 3:
        raise ArithmeticError("directed bounds do not certify this decimal prefix")
    return lower.digits(10)[1:].encode("ascii")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("length", type=int)
    n = parser.parse_args().length
    if n < 10:
        parser.error("need at least one ten-digit window")
    data = prefix(n)
    if len(data) != n:
        raise ArithmeticError("unexpected prefix length")
    print(f"digits={n} sha256={sha256(data).hexdigest()}", file=sys.stderr)
    sys.stdout.buffer.write(data)
