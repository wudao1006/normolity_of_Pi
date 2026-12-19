"""Check the repeat-to-plane and three-dimensional sample identities exactly."""

from fractions import Fraction
from math import floor
from pathlib import Path
from runpy import run_path


pi_bounds = run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"]


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def common_floor(bounds, multiplier):
    low, high = (floor(x * multiplier) for x in bounds)
    check(low == high, "ambiguous floor")
    return low


def crossing(x, length):
    a, c, b, q = 0, 1, 1, 0
    num, den = x.numerator, x.denominator
    threshold = 10 ** (3 * length)
    while q**8 < threshold:
        digit, remainder = divmod(num, den)
        a, b = b, a + digit * b
        c, q = q, c + digit * q
        num, den = den, remainder
    return (a, c), (b, q)


def dot(row, col):
    return sum(x * y for x, y in zip(row, col, strict=True))


def det(cols):
    (a, b, c), (d, e, f), (g, h, i) = cols
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def verify_pair(bounds, u, v, p, length):
    U, V = 10**u, 10**v
    pair = crossing(U * bounds[0], length)
    check(pair == crossing(U * bounds[1], length), "ambiguous convergents")
    (a, c), (b, q) = pair
    check(abs(a * q - b * c) == 1, "adjacent determinant")
    for x in bounds:
        xi = (U - V) * x - p
        check(abs(xi) * 10**length < 1, "repeat residual")
        for num, den in pair:
            check(abs(num - den * U * x) * q < 1, "convergent residual")
    if q * q > 10**length:
        check(c**8 < 10 ** (3 * length), "jump denominator")
        return "jump", pair

    D = U // V
    z = [(-a, D * (a - p * c), U * c) for a, c in pair]
    check(abs(det([*z, (1, 0, 0)])) == D * U, "independent columns")
    for col in z:
        check(dot((U, V, p), col) == 0, "plane equation")
    if length % 32 == 0:
        for t in (0, 10 ** (length // 32) - 1):
            X, Y, Z = (i + t * j for i, j in zip(*z))
            check(Y % D == 0 and Z % U == 0, "finite factors")
            left = max(abs(X + x * Z) for x in bounds)
            right = max(abs(Y - x * Z) for x in bounds)
            check(left * right * Z * 10 ** (length // 8) < D * U, "plane product")
    return "plane", pair


def verify_sample(bounds, u, v, p, d, pair):
    U, V = 10**u, 10**v
    a, b = u // d, v // d
    s = ((a + b) // 3 + 3) * d
    real = ((a + 23) * d - s, (b + 23) * d - s, -33 * d - s)
    finite = (s - (a + 1) * d, s - (b + 1) * d, s)
    check(sum(real) >= 4 * d and sum(finite) >= 5 * d, "mean weights")
    cols = [(-Fraction(n, U), Fraction(n - p * c, V), c) for n, c in pair]
    cols.append((1, 0, 0))
    cols = [tuple(10**s * y for y in col) for col in cols]
    check(abs(det(cols)) == Fraction(10 ** (3 * s), V), "sample determinant")
    check(16 * d < u - v <= u, "tilt gap")
    for j, col in enumerate(cols):
        for x in bounds:
            xi = (U - V) * x - p
            X, Y, Z = col
            test = (X + x * Z, Y - x * Z, x * Z)
            target = 10**s * U if j == 2 else 0
            check(dot((U, V, -xi / x), test) == target, "inverse row")
            if j == 2:
                continue
            for i, value in enumerate(test):
                check(abs(value) * Fraction(10) ** real[i] <= 1, "infinite weight")
                # An integer quotient tests the two prime divisibilities at once.
                check((col[i] / Fraction(10) ** finite[i]).denominator == 1, "finite weight")


def repeat(bounds, u, v, length):
    word = common_floor(bounds, 10 ** (u + length)) % 10**length
    check(word == common_floor(bounds, 10 ** (v + length)) % 10**length, "digits")
    p = common_floor(bounds, 10**u) - common_floor(bounds, 10**v)
    return word, p


def main():
    bounds = pi_bounds(3200)
    digits = str(common_floor(bounds, 10**1500))[1:]
    for length in (4, 5, 6):
        seen = {}
        for u in range(len(digits) - length + 1):
            word = digits[u:u + length]
            v = seen.setdefault(word, u)
            if v < u:
                _, p = repeat(bounds, u, v, length)
                kind, _ = verify_pair(bounds, u, v, p, length)
                print(f"pi: length={length}, starts=({v},{u}), word={word}, {kind}")
                break
        else:
            raise ArithmeticError("no repeat in prefix")

    # These deliberately repetitive numbers are not pi.
    J, P = 2, 2048
    C = 2 * J
    u, v = 3 * P // 2, P // 4
    d = (u + P) // (64 * (C + 1))
    t, r = 64 * C * d, 64 * d
    shift = t - u
    check(0 <= shift <= P - r, "synchronized shift")
    q = 10**u - 10**v
    for expected, center in (("jump", Fraction(10, 3)), ("plane", Fraction(floor(q * bounds[0]), q))):
        sample = tuple(center + (x - 3) / 10 ** (4 * P) for x in bounds)
        _, p = repeat(sample, u, v, P)
        kind, pair = verify_pair(sample, t, v + shift, p * 10**shift, r)
        check(kind == expected, "synthetic branch")
        if kind == "plane":
            verify_sample(sample, t, v + shift, p * 10**shift, d, pair)
        print(f"synthetic: length={P}, shifted length={r}, {kind} OK")


if __name__ == "__main__":
    main()
