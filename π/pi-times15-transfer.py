#!/usr/bin/env python3
"""Generate forcing words for 15x and check the sharp length bound."""

import argparse


def certificate(w, q):
    a = (3 * w - q) % (3 * q)
    if a > 3 * q - 3:
        a = (3 * w - 2 * q) % (3 * q)
    p = 3 * w * q**2 + (q + 1) * a
    return (p % q**3 + 1) // 2


def check_interval(w, q):
    # For each lift s=(2y+i)/3, both ends must fit one and the same word cell.
    b = certificate(w, q)
    den = 3 * q**3
    for i in range(3):
        left = 2 * b + i * q**3
        for scale in (q, q**2, q**3):
            cell = left * scale // den
            if cell % q == w and (left + 2) * scale <= (cell + 1) * den:
                break
        else:
            raise ArithmeticError(("lift", w, q, i))


def avoiding_segment(k, b):
    m = 3 * k - 1
    unit = 10**m
    carry, rem = divmod(2 * (9 * b + 2), 9 * unit)
    den = 27 * unit
    for i in range(3):
        s = rem + i * 9 * unit
        if all((s * 10**j % den) * 10**k >= den for j in range(2 * k)):
            first = 2 - ((carry - i) % 2)
            prefix = (first * den + s) * (10 * unit) // den
            return f"{prefix:0{m + 2}d}5"
    raise ArithmeticError(("no avoiding lift", k, b))


def times15_period(period):
    # A cyclic carry must return to its initial value after one whole period.
    for initial in range(15):
        carry = initial
        reverse = []
        for digit in reversed(period):
            carry, out = divmod(15 * int(digit) + carry, 10)
            reverse.append(str(out))
        if carry == initial:
            return "".join(reversed(reverse))
    raise ArithmeticError("no cyclic carry")


def audit():
    count = 0
    for k in range(1, 5):
        q = 10**k
        for w in range(q):
            check_interval(w, q)
            count += 1
    print(f"Verified all three lifts for {count} target words.")
    for k in (1, 2):
        m = 3 * k - 1
        period = "".join(avoiding_segment(k, b) for b in range(10**m))
        if "0" * k in period + period[:k]:
            raise ArithmeticError(("zero run", k))
        product = times15_period(period)
        for b in range(10**m):
            start = (m + 3) * b
            if int(product[start:start + m]) != b:
                raise ArithmeticError(("missing product word", k, b))
        print(f"k={k}: period length {len(period)}, no {'0' * k}, "
              f"all {10**m} words of length {m} in the product.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("words", nargs="*")
    parser.add_argument("--audit", action="store_true")
    args = parser.parse_args()
    if not args.words and not args.audit:
        parser.error("supply a decimal word or --audit")
    for word in args.words:
        if not word.isascii() or not word.isdecimal():
            parser.error("words must use digits 0 through 9")
        k = len(word)
        w, q = int(word), 10**k
        check_interval(w, q)
        print(f"x: {word}  <=  15x: {certificate(w, q):0{3 * k}d}")
    if args.audit:
        audit()


if __name__ == "__main__":
    main()
