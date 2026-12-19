#!/usr/bin/env python3
"""Finite arithmetic and transcript checks for pi-coverage-proof.md."""

from fractions import Fraction as Q
from functools import lru_cache
from math import comb, gcd, isqrt, lcm, prod


def check(ok, *details):
    if not ok:
        raise ArithmeticError(details)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def parameters(j):
    m = 4 * (j + 4)
    return m, 4000 * m * m


def valuation(i, p):
    power, exponent = p, 0
    while power <= 2 * i + 1:
        exponent += (2 * i + 1) // power - 2 * (i // power)
        power *= p
    return exponent


@lru_cache(None)
def group(p, q):
    """Least generator of the units modulo q=p^a, and discrete logs."""
    order = q - q // p
    factors = [r for r in range(2, order + 1) if order % r == 0 and prime(r)]
    g = next(u for u in range(1, q) if gcd(u, q) == 1 and
             all(pow(u, order // r, q) != 1 for r in factors))
    logs = {pow(g, d, q): d for d in range(order)}
    check(len(logs) == order, p, q, g)
    return g, logs


@lru_cache(None)
def log_sum(s, p, q):
    _, logs = group(p, q)
    total = 0
    for u in range(1, s + 1):
        while u % p == 0:
            u //= p
        total += logs[u % q]
    return total


def cells(j):
    """Compute the table via p-free logarithms. Audit it by exact fractions."""
    m, scale = parameters(j)
    primes = [p for p in range(3, 2 * m, 2) if prime(p)]
    table = {}
    total = 0
    partial = Q(0)
    for i in range(m):
        denominator = (2 * i + 1) * comb(2 * i, i)
        term = Q(10**j * 2**(i + 1), denominator)
        partial += term
        pieces = Q(0)
        for p in primes:
            a = valuation(i, p)
            if not a:
                continue
            q = p**a
            g, logs = group(p, q)
            d = 2 * log_sum(i, p, q) - log_sum(2 * i + 1, p, q)
            r = pow(10, j, q) * pow(2, i + 1, q) * pow(g, d % len(logs), q) % q
            check(q <= 2 * i + 1 and denominator % q == 0, i, p, q)
            check(r == 10**j * 2**(i + 1) * pow(denominator // q, -1, q) % q,
                  "local residue", j, i, p)
            table[i, p] = (q, r)
            pieces += Q(r, q)
            total += scale * r // q
        check((term - pieces).denominator == 1, "CRT", j, i)
    error = (partial - Q(total, scale)) % 1
    tail = Q(4 * 10**j, 2**m)
    check(error + tail < Q(1, 1000), "roundoff", j)
    check(int(partial) == int(partial + tail), "reference digit", j)
    return table, total, Q(total % scale, scale), int(partial) % 10


def near(x):
    return min(x, 1 - x) < Q(1, 32)


def decode(estimates, end):
    """All digits up to end, recovering a possible carry from the right."""
    t = end
    while near(estimates[t]):
        t += 1
    right_is_zero = estimates[t] < Q(1, 2)
    reversed_digits = []
    for j in reversed(range(end)):
        y = 10 * estimates[j]
        b = int(y)
        if y - b >= Q(99, 100):
            if reversed_digits:
                check(reversed_digits[-1] in (0, 9), "successor", j)
            b = (b + right_is_zero) % 10
        reversed_digits.append(b)
        right_is_zero = b == 0
    return reversed_digits[::-1], t


def audit_carries():
    count = 0
    for word in range(100):
        for sign in (-1, 1):
            for length in (2, 12, 60):
                tail = (sign * Q(1, 4 * 10**length)) % 1
                x = (word + tail) / 100
                # A permissible one-sided error, including wraparound at zero.
                a = [(x * 10**j - Q(1, 2000)) % 1 for j in range(length + 3)]
                digits, t = decode(a, 2)
                check(digits == list(divmod(word, 10)) and t == 2 + length,
                      "long carry", word, sign, length)
                count += 1
    print(f"Signed carry chains: {count} cases, both signs, up to 60 steps.")


def audit_constants():
    check(30**30 * 10**25 < 31**25 * 15**15 * 10**10 * 6**6, "lcm ratio")
    check(lcm(1, 2, 3, 4, 5) < Q(31, 10)**5, "lcm base")
    u = Q(619, 1000)
    check(u * (1 + u) > 1 and u**5 < Q(91, 1000), "integral maximum")
    check(Q(31, 10)**2 * Q(91, 1000) < Q(7, 8), "contraction")
    check(Q(8, 7)**40 > 200, "separation")


def rank_mod(rows, field):
    basis = {}
    for row in rows:
        for col in range(len(row)):
            val = row[col]
            if not val:
                continue
            if col not in basis:
                inverse = pow(val, -1, field)
                basis[col] = [(x * inverse) % field for x in row]
                break
            row = [(x - val * y) % field for x, y in zip(row, basis[col])]
    return len(basis)


def blocks(p):
    block = 1 << (p - 1).bit_length()
    first = ((p**2 - 1) // 2 + block - 1) // block
    return block, range(first, p**2 // block)


def audit_shifts(p):
    # At j=p^2-4 reconstruct actual residues using p-free factorials modulo p^2.
    block, high = blocks(p)
    units = [1]
    for t in range(1, 2 * p**2):
        while t % p == 0:
            t //= p
        units.append(units[-1] * t % (p**2))
    limit = 1
    while (limit + 1)**3 <= p:
        limit += 1
    rows = []
    for v in high:
        row, marked = [], []
        for u in range(p):
            i = block * v + u
            a = valuation(i, p)
            check(a == 1 + (i % p >= (p - 1) // 2), "valuation pattern", i, p)
            q = p**a
            row.append(p**(2 - a))
            r = (pow(10, p**2 - 4, q) * pow(2, i + 1, q) * units[i]**2 *
                 pow(units[2*i + 1], -1, q)) % q
            check(r % p != 0, "unit", p, i)
            if u and q == previous_q:
                check(((2*i + 1) * r - i * previous_r) % p == 0, "ratio", p, i)
            if r % p in (1, p - 1):
                marked.append(u)
            previous_q, previous_r = q, r
        bound = 3 + Q(p, limit + 1) + limit * (limit + 1)
        check(len(marked) <= bound and bound**3 <= 64 * p**2, "marks", p, v)
        rows.append(row)
    check(4 * len(rows) > p - 8 and len(rows) < p, "blocks", p)
    # Test p^2 W. For the rank only P>p is needed.
    check(rank_mod(rows, 2**31 - 1) == len(rows), "rank", p)


def audit_position():
    j = 241_641_121_038
    m, scale = parameters(j)
    p = next(p for p in range(isqrt(m), 5, -1) if prime(p))
    block, high = blocks(p)
    dim = (m - 1).bit_length() + (2 * m - 1).bit_length()
    check(m <= 4 * p**2 and p**2 <= m, "prime range")
    check(m > 2**39 and 4 * m * m * scale < 2**174, "field bound")
    print(f"Scale only: j={j}, d={dim}, p={p}, block={block}, h={len(high)}, "
          f"integer restriction bound={(39 * len(high) + 173) // 174}.")


def fold(rows, r, field):
    """Fix the next (least significant) coordinate of four multilinear tables."""
    return [tuple((a + r * (b - a)) % field for a, b in zip(left, right))
            for left, right in zip(rows[::2], rows[1::2])]


def total_of(rows, field):
    return sum(a * b + c * d for a, b, c, d in rows) % field


def weights_for(indices, field):
    """Lagrange weights annihilate the first len(indices)-1 power sums."""
    nodes = {i: pow(3, i, field) for i in indices}
    check(len(set(nodes.values())) == len(nodes), "distinct nodes")
    return {i: pow(prod(x - y for y in nodes.values() if y != x), -1, field)
            for i, x in nodes.items()}


def challenge(t, dim, field):
    for bit in range(dim):
        power = pow(3, t * 2**bit, field)
        yield power * pow(1 + power, -1, field) % field


def replay(rows, path, claim, field):
    """Compute all three values of each quadratic, then check the real leaf."""
    half = (field + 1) // 2
    for r in path:
        v0, v1, v2 = (total_of(fold(rows, x, field), field) for x in range(3))
        check((v0 + v1) % field == claim, "sum-check consistency")
        claim = (v0 + r * (v1 - v0) +
                 r * (r - 1) * half * (v2 - 2 * v1 + v0)) % field
        rows = fold(rows, r, field)
    (a, b, c, d), = rows
    check((a * b + c * d) % field == claim, "interpolation")
    return claim == a * b % field, (a, b, c, d)


def factor_tables(j, table, true_sum, field):
    m, scale = parameters(j)
    check(prime(field) and field > 2 * m * m * scale, "field")
    bits = (m - 1).bit_length()
    dim = bits + (2 * m - 1).bit_length()
    data = {}
    for (i, p), (q, r) in table.items():
        index = i + (p << bits)
        data[index] = (pow(q, -1, field), scale * r - scale * r % q)
    check(sum(a * b for a, b in data.values()) % field == true_sum, "true sum")
    return bits, dim, data


def audit_replay(table, true_sum, next_phase):
    _, scale = parameters(0)
    field = 2**31 - 1
    _, dim, data = factor_tables(0, table, true_sum, field)

    # Change the first digit from 1 to 0 without changing the next phase.
    delta = -(scale // 10)
    fake = true_sum + delta
    check(fake // scale == true_sum // scale, "integer part")
    check(decode([Q(fake % scale, scale), next_phase], 1) == ([0], 1), "fake digit")

    # Vandermonde nodes and a null vector for the first |S|-1 evaluations.
    size = len(data)
    weights = weights_for(data, field)
    target = min(data)
    multiplier = delta * pow(weights[target], -1, field) % field
    rows = [(*data.get(i, (0, 0)), weights.get(i, 0), multiplier if i == target else 0)
            for i in range(1 << dim)]
    check(total_of(rows, field) == fake, "false sum")
    for t in range(size):
        accepted, _ = replay(rows, challenge(t, dim, field), fake, field)
        check(accepted == (t < size - 1), "leaf", t)
    print(f"j=0, {size} active cells, {1 << dim} Boolean cells. "
          f"A={true_sum} -> {fake}, digit 1 -> 0. "
          f"Paths 1..{size - 1} accept the same false sum, path {size} rejects.")


def audit_product():
    """Keep the exact first factor throughout, even off the Boolean cube."""
    j, p = 39, 13
    m, scale = parameters(j)
    lower = 2 * m * m * scale
    field = next(n for n in range(lower + 1, 2 * lower, 2) if prime(n))
    table, true_sum, phase, _ = cells(j)
    _, _, next_phase, digit = cells(j + 1)
    bits, dim, data = factor_tables(j, table, true_sum, field)
    block, high = blocks(p)
    weights = weights_for([block * v for v in high], field)
    delta = scale // 10
    fake = true_sum + delta
    check(decode([phase, next_phase], 1)[0] == [digit], "true digit")
    check(decode([Q(fake % scale, scale), next_phase], 1)[0] == [(digit + 1) % 10],
          "altered digit")
    for u in range(p):
        col = {base + u + (p << bits): x for base, x in weights.items()}
        eta = sum(data[idx][0] * x for idx, x in col.items()) % field
        if eta:
            break
    else:
        raise ArithmeticError("dependent rows")
    multiplier = delta * pow(eta, -1, field) % field
    rows = [(0, 0, 0, 0)] * (1 << dim)
    for idx, (a, b) in data.items():
        rows[idx] = (a, b, a, multiplier * col.get(idx, 0) % field)
    check(total_of(rows, field) == fake, "product sum")
    for t in range(len(high)):
        ok, (a, _, c, diff) = replay(rows, challenge(t, dim, field), fake, field)
        check(a == c and ok == (diff == 0) == (t < len(high) - 1), "two factors", t)
    print(f"j={j}, P={field}, column={u}, A={true_sum} -> {fake}, "
          f"digit {digit} -> {(digit+1)%10}. Both factors agree on {len(high)-1} paths.")


def main():
    audit_constants()
    primes = [p for p in range(7, 128) if prime(p)]
    for p in primes:
        audit_shifts(p)
    print(f"Valuations, ranks, consecutive residues and marked cells: {len(primes)} primes.")
    audit_position()
    audit_carries()
    table, true_sum, first, _ = cells(0)
    estimates = [first]
    digits = []
    for j in range(1, 34):
        _, _, phase, digit = cells(j)
        estimates.append(phase)
        digits.append(digit)
    for end in range(1, 33):
        check(decode(estimates, end)[0] == digits[:end], "end", end)
    print("CRT and one-sided errors checked for j=0..33. "
          "All 32 prefix decodings agree with the exact intervals.")
    audit_replay(table, true_sum, estimates[1])
    audit_product()


if __name__ == "__main__":
    main()
