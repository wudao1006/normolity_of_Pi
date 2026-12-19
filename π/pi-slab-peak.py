"""Finite exact checks of the Chebyshev peak in pi-slab-peak.md."""

from fractions import Fraction as F
from math import ceil, floor, comb


def ceil_log2(x):
    k = x.numerator.bit_length() - x.denominator.bit_length()
    return k + (F(2) ** k < x)


def chebyshev_scaled(n, x, denom):
    """denom**n T_n(x/denom), using integers only."""
    previous, current = 1, x
    square = denom * denom
    for _ in range(1, n):
        previous, current = current, 2 * x * current - square * previous
    return current if n else previous


def coefficients(alpha, size, n, scale):
    a, b = alpha.as_integer_ratio()
    d, e = size.as_integer_ratio()
    denom = (4 * b * b - a * a) * d * d
    center = (4 * b * b + a * a) * d * d
    step = 8 * b * b * e * e
    row = [chebyshev_scaled(n, center - step * x * x, denom) for x in range(2 * n + 1)]
    normalizer = row[0]
    # Newton's forward differences are the binomial-basis coefficients.
    while row:
        yield (2 * scale * row[0] + normalizer) // (2 * normalizer)
        row = [y - x for x, y in zip(row, row[1:])]


def choose(x, j):
    return comb(x, j) if x >= 0 else (-1)**j * comb(j - x - 1, j)


def value(coeffs, j, x):
    term, total = 1, 0
    for k, a in enumerate(coeffs):
        total += term * a
        term = term * (x - k) // (k + 1)
    return total * choose(j + x, j) * choose(j - x, j)


def verify(alpha, delta, size):
    p = alpha * delta
    if not (0 < alpha <= 1 and 0 < delta <= 1 and p * size >= 64):
        raise ValueError("peak parameters out of range")
    n = floor(delta * size / 4)
    j = floor(p * size / (256 * (1 + ceil_log2(1 / p))))
    scale = 2 ** ceil(12 * size)
    coeffs = list(coefficients(alpha, size, n, scale))
    degree = len(coeffs) - 1 + 2 * j
    if degree > delta * size or value(coeffs, j, 0) != scale:
        raise ArithmeticError("degree or normalization")
    # 2^(-pD/8) <= exp(-pD/12) and 2^(28D) <= exp(28D).
    tail_shift = ceil(p * size / 8)
    height = 2 ** floor(28 * size)
    for x in range(-floor(size), floor(size) + 1):
        y = abs(value(coeffs, j, x))
        if y > height or (0 < abs(x) <= j and y):
            raise ArithmeticError(("height or zero", x))
        if abs(x) >= alpha * size and (y << tail_shift) > scale:
            raise ArithmeticError(("tail", x))
    print(f"alpha={alpha}, delta={delta}, D={size}: degree<={degree}, zero radius={j}, OK")


if __name__ == "__main__":
    verify(F(1), F(1), F(64))
    verify(F(1, 2), F(1, 2), F(513, 2))
    verify(F(1, 3), F(3, 4), F(288))
    verify(F(1), F(1), F(256))
    verify(F(1, 2), F(1), F(1024))
