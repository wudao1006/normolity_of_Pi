#!/usr/bin/env python3
"""Integer checks for pi-joint-valuations.md. No large decimal scan."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, prod
from pathlib import Path
from runpy import run_path


orbit = run_path(str(Path(__file__).with_name("pi-atan-orbit.py")))
tour = run_path(str(Path(__file__).with_name("pi-clock-blindspot.py")))["tour"]
digits = range(10)


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def weight(a, b, x, y):
    """360 times the backward probability when the middle matches."""
    row = 1 if (x - a) % 2 == 0 else -1
    col = 4 if (x - a) % 5 == 0 else -1
    return 36 - row * col * (9 if y == b else -1)


def check_tables():
    for a, b in product(digits, repeat=2):
        table = {(x, y): weight(a, b, x, y) for x, y in product(digits, repeat=2)}
        require(min(table.values()) == 0 and [t for t in table if not table[t]] == [(a, b)],
                "wrong forbidden edge")
        for x in digits:
            require(sum(table[x, y] for y in digits) == 360, "prefix marginal")
        for y in digits:
            for p in (2, 5):
                for c in range(p):
                    require(sum(table[x, y] for x in digits if x % p == c) == 360 // p,
                            "conditional residue")
        require(sum((n - 36)**2 for n in table.values()) == 3600, "collision excess")
    print("100 endpoint tables: unique zero, uniform margins, 1800 extra unordered pairs")


def counts(target, depth):
    k = len(target)
    result = {}
    for word in product(digits, repeat=depth):
        count = prod(weight(target[0], target[-1], word[i], word[i+k-1])
                     if word[i+1:i+k-1] == target[1:-1] else 36
                     for i in range(depth - k + 1))
        require(bool(count) == all(word[i:i+k] != target for i in range(depth - k + 1)),
                "support")
        if count:
            result[word] = count
    require(sum(result.values()) == 10**(k-1) * 360**(depth-k+1), "mass")
    return result


def integer(word):
    value = 0
    for digit in word:
        value = 10 * value + digit
    return value


def check_lifts(target, depth):
    blocks = counts(target, depth)
    left, right = Counter(), Counter()
    for w, count in blocks.items():
        left[w[:-1]] += count
        right[w[1:]] += count
    require(left == right, "unbalanced graph")
    checks = 0
    for r in range(depth):
        length = depth - r
        for a, b in product(range(length + 1), repeat=2):
            if min(a, b) and min(a, b) + r >= len(target):
                continue
            modulus = 2**a * 5**b
            hist = defaultdict(Counter)
            for w, count in blocks.items():
                hist[w[length:]][integer(w[:length]) % modulus] += count
            for row in hist.values():
                require(len(row) == modulus and len(set(row.values())) == 1, "lift")
                checks += 1
    print(f"target={target}, D={depth}: {checks} conditional histograms checked")


def approximation(u):
    m = 21**u
    approx = sum((-1)**(j // 2) * (Fraction(8, j * 3**j) + Fraction(4, j * 7**j))
                 for j in range(1, m + 1, 2))
    return ((approx * 10**orbit["ilog"](m, 5)) % 1).as_integer_ratio()


def check_vandermonde():
    num, den = approximation(2)
    remainders = [num * pow(10, i, den) % den for i in range(103)]
    for length in (1, 2, 3):
        scale = 10**length
        groups = defaultdict(list)
        for i in range(100):
            groups[scale * remainders[i] // den].append(i)
        for i, j in combinations(range(100), 2):
            x, y = remainders[i], remainders[j]
            diff = remainders[i+length] - remainders[j+length]
            require((scale*x // den == scale*y // den) == (diff % scale == 0),
                    "paired divisibility")
        for indices in groups.values():
            def det(offset):
                return prod(remainders[j+offset] - remainders[i+offset]
                            for i, j in combinations(indices, 2))
            require(det(0) != 0 and det(length) == scale**comb(len(indices), 2) * det(0),
                    "determinant scaling")
    print("M=441: 100 original shifts, paired divisibility and determinant scaling checked")


def embed(num, den, grid, blocks):
    route = tour(blocks)
    word = route + route[:2]
    n = len(route)
    scale = 10**len(word)
    step = den // grid
    lower = (integer(word) * den + scale - 1) // scale
    start = lower + (num - lower) % step
    require(start < den and (start - num) % step == 0 and gcd(start, den) == 1,
            "not on grid")
    # Read actual digits of this grid point, including the closing edge.
    remainders = [start]
    for expected in word:
        digit, residue = divmod(10 * remainders[-1], den)
        require(digit == expected, "wrong grid prefix")
        remainders.append(residue)
    require(len(set(remainders)) == len(remainders), "short period")
    edges = Counter(zip(route, word[1:]))
    require(edges == blocks, "Euler counts")
    hist, joint = Counter(), Counter()
    for t in range(2, n + 2):
        joint[remainders[t] % 100] += 1
        for p, j in ((2, 1), (2, 2), (5, 1), (5, 2)):
            mod = p**j
            c = remainders[t] % mod
            hist[p, j, None, c] += 1
            if j == 1:
                hist[p, j, word[t], c] += 1
    for (p, j, future, _), count in hist.items():
        require(count * p**j * (10 if future is not None else 1) == n, "prime histogram")
    require(joint == Counter({-den * integer(w) % 100: c for w, c in blocks.items()}),
            "joint residue")
    return hist, sum(comb(c, 2) for c in joint.values())


def check_grid():
    u, s = 3, 1000
    num, den = approximation(u)
    grid = 7**(21**u + u - s)
    require(den % grid == 0 and grid > 10**3602 and gcd(den, 10) == 1, "grid size")
    full = {w: 36 for w in product(digits, repeat=2)}
    h0, c0 = embed(num, den, grid, full)
    h1, c1 = embed(num, den, grid, counts((1, 2), 2))
    require(h0 == h1 and c1 - c0 == 1800, "grid comparison")
    print(f"M=9261: same orbit, 3600 windows, identical prime tables, pairs {c0} vs {c1}")
    n = 36 * 10**10
    logs = orbit["logs"]
    require((21**9 + 9 - 300_000_000_000) * logs(7)[0] > (n + 18) * logs(10)[1],
            "ten-digit grid too coarse")
    print(f"k=10: grid spacing certified for {n+18} digits (no tour materialized)")


def certified(table, trace=None):
    """Use only margins and sums of squares for the two coverage certificates."""
    # P times 10: row average + column average - grand average.
    fitted = {}
    for y in digits:
        values = [table[x, y] for x in digits]
        for x in digits:
            fitted[x, y] = (2 * sum(values[x % 2::2]) + 5 * sum(values[x % 5::5])
                            - sum(values))
    correction = [10 * sum(table[x, y] for y in digits) - sum(fitted[x, y] for y in digits)
                  for x in digits]
    joint = {key: 10 * val + correction[key[0]] for key, val in fitted.items()}
    energy = {y: sum(table[x, y]**2 for x in digits) for y in digits}
    residual = {y: 100 * energy[y] - sum(fitted[x, y]**2 for x in digits) for y in digits}
    total = 10000 * sum(energy.values()) - sum(v*v for v in joint.values())
    require(total == sum((100 * table[key] - v)**2 for key, v in joint.items()), "projection")
    pooled = {key for key, v in joint.items() if v > 0 and 9 * total < 25 * v*v}
    separate = {key for key, v in fitted.items() if v > 0 and 2 * residual[key[1]] < 5 * v*v}
    require(all(table[key] > 0 for key in pooled | separate), "false positive")
    if trace is not None:
        x, y = trace
        print(f"  {trace} at middle 71: 10P={fitted[x, y]}, 100E={residual[y]}, "
              f"certified={trace in separate}")
    return len(pooled), len(separate), len(pooled | separate)


def check_pi():
    prefix = run_path(str(Path(__file__).with_name("pi-radius-four.py")))["certified_digits"]
    sizes = (99848, 99849, 200000, 400000, 600000)
    data = prefix(max(sizes))
    tables = [Counter() for _ in range(100)]
    for i in range(3, len(data)):
        x, u, v, y = data[i-3:i+1]
        tables[10*u + v][x, y] += 1
        if i + 1 in sizes:
            actual = sum(map(len, tables))
            require(actual == 10000 - int(i + 1 < 99849), "coverage")
            rows = [certified(table, (6, 6) if mid == 71 and i+1 <= 99849 else None)
                    for mid, table in enumerate(tables)]
            stats = tuple(map(sum, zip(*rows)))
            print(f"pi digits={i+1}: covered={actual}, pooled/separate/union={stats}")


if __name__ == "__main__":
    check_tables()
    for case in ((0, 0), (1, 2), (0, 1, 0), (1, 2, 3)):
        check_lifts(case, 4)
    check_vandermonde()
    check_grid()
    check_pi()
