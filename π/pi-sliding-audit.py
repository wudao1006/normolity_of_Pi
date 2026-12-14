#!/usr/bin/env python3
"""Exhaust the finite sliding lemma on small words, without a pi oracle."""

from itertools import product


def audit(word: bytes, k: int) -> tuple[int, int]:
    # Only matches visible inside the 5k digits may be used.
    excess = 0
    for step in range(1, 4 * k + 1):
        run = 0
        for i in range(len(word) - step - 1, -1, -1):
            run = run + 1 if word[i] == word[i + step] else 0
            if i + step <= 4 * k:
                excess = max(excess, run - step)
    required = 2 * k - 2 * excess - 1
    if required < 1:
        return excess, 0
    factors = [word[i:i + k] for i in range(4 * k + 1)]
    for start in range(2 * k + 1):
        if len(set(factors[start:start + required])) == required:
            return excess, start
    raise AssertionError((word, k, excess, required))


def audit_returns(word: bytes, k: int) -> tuple[int, int, int, int]:
    factors = [word[i:i + k] for i in range(len(word) - k + 1)]
    last = {}
    minimum = 2 * k
    for i, factor in enumerate(factors):
        if factor in last:
            minimum = min(minimum, i - last[factor])
        last[factor] = i
    excess = 0
    for step in range(1, len(word)):
        run = 0
        for x, y in zip(word, word[step:]):
            run = run + 1 if x == y else 0
            excess = max(excess, run - step)
    m = k + minimum - excess - 1
    if m > 0:
        assert any(len(set(factors[i:i + m])) == m for i in range(4 * k + 1))

    # Consecutive runs of first-collision pairs with the same displacement.
    groups = []
    for start in range(4 * k + 1):
        seen = {}
        for j in range(start, len(factors)):
            if factors[j] in seen:
                i = seen[factors[j]]
                if groups and groups[-1][2] == j - i:
                    groups[-1][1] = i
                else:
                    groups.append([i, i, j - i])
                break
            seen[factors[j]] = j
        else:
            break
    checks = split = merged = 0
    for (_, a, t), (b, c, u), (d, _, v) in zip(groups, groups[1:], groups[2:]):
        if any(factors[i] != factors[i + u] for i in range(b, c + 1)):
            continue
        if u > max(t, v):
            left = (max(a, b) + t, min(a + k, c + k) + t)
            right = (max(b, d + v - u), min(c + k, d + v + k - u))
            for (start, end), step in ((left, u - t), (right, u - v)):
                if start < end:
                    assert word[start:end] == word[start + step:end + step]
            overlap = min(left[1], right[1]) - max(left[0], right[0])
            if overlap > 0:
                if t != v:
                    assert overlap <= abs(t - v) + excess
                    split += 1
                else:
                    span = max(left[1], right[1]) - min(left[0], right[0])
                    assert span <= u - t + excess
                    merged += 1
        if u == t + v:
            continue
        lo = max(a, b, d - t)
        hi = min(a + k, c + k, d - t + k)
        if hi > lo:
            assert word[lo + u:hi + u] == word[lo + t + v:hi + t + v]
            assert hi - lo <= abs(t + v - u) + excess
            checks += 1
    return int(m > 0), checks, split, merged


def audit_seams(core: bytes, gaps: list[bytes], *, tight: bool = False) -> tuple[int, int]:
    length = len(core)
    size = max(map(len, gaps))
    excess = 0
    for step in range(1, length):
        run = 0
        for x, y in zip(core, core[step:]):
            run = run + 1 if x == y else 0
            excess = max(excess, run - step)
    # The phase comparison uses separation inside the core only.
    # The proof only needs margin > 4 * (size + excess).
    margin = 4 * (size + excess) + 1 if tight else 10 * (size + excess + 1)
    seen = {}
    losses = set()
    for i in range(margin, length - margin + 1):
        for gap in gaps:
            word = core[-i:] + gap + core[:length - i - len(gap)]
            if word in seen:
                j = seen[word]
                assert j < i and 2 * j <= length + excess and j not in losses
                losses.add(j)
            seen[word] = i
    bound = len(gaps) * max(0, length - 2 * margin + 1) - (length + excess) // 2
    assert len(seen) >= bound
    return bound, len(losses)


def audit_saturation(word: bytes, k: int) -> int:
    factors = [word[i:i + k] for i in range(len(word) - k + 1)]
    p = len(set(factors))
    first = []
    for a in range(len(factors)):
        seen = {}
        for j in range(a, len(factors)):
            if factors[j] in seen:
                first.append((seen[factors[j]], j))
                break
            seen[factors[j]] = j
        else:
            break
    count = 0
    for c, ((source, j), (_, nxt)) in enumerate(zip(first, first[1:])):
        if source != c or nxt == j:
            continue
        for a in range(c + 1):
            deficit = p - (first[a][1] - a)
            if nxt - j <= deficit + 1:
                continue
            old = {factors[i]: i for i in range(a, first[a][1])}
            h = next(i for i in range(1, deficit + 2) if factors[j + i] in old)
            x = old[factors[j + h]]
            assert x < c
            if h < k:
                assert word[x:x + k - h] == word[c + h:c + k]
                excess = max(0, k - h - (c + h - x))
                assert c - a >= k - excess - 2 * (deficit + 1)
                count += 1
    return count


def audit_matching(word: bytes, k: int) -> tuple[int, int, int]:
    """Compare two intervals of k distinct factors in both directions."""
    factors = [word[i:i + k] for i in range(len(word) - k + 1)]
    windows = [{factors[i]: i for i in range(start, start + k)}
               for start in (0, 2 * k)]
    if any(len(window) != k for window in windows):
        return 0, 0, 0
    excess = 0
    for step in range(1, len(word)):
        run = 0
        for x, y in zip(word, word[step:]):
            run = run + 1 if x == y else 0
            excess = max(excess, run - step)
    counts = [0, 0]
    merged = 0
    for direction in (0, 1):
        src, dst = windows[direction], windows[1 - direction]
        pairs = sorted((dst[w], src[w]) for w in src.keys() & dst.keys())
        for i, (y, x) in enumerate(pairs):
            for yy, xx in pairs[i + 1:]:
                delta = yy - y
                if xx == x + delta:
                    assert word[x:xx + k] == word[y:yy + k]
                    assert all((y + j, x + j) in pairs for j in range(delta))
                    merged += 1
                else:
                    assert abs(xx - x - delta) >= k - delta - excess
                    counts[direction] += k - delta > excess
    return *counts, merged


def audit_affine_witness() -> None:
    labels = [i.bit_count() % 2 for i in range(15)]
    for span in range(1, 8):
        for coeff in product((-1, 0, 1), repeat=span + 1):
            if not coeff[0] or not coeff[-1] or sum(coeff):
                continue
            for a in range(len(labels) - 2 * span):
                if any(sum(c * labels[a + i + j] for j, c in enumerate(coeff))
                       for i in range(span + 1)):
                    continue
                for power in range(13):
                    t = 2**power
                    for i in range((span + 1) * t):
                        assert sum(c * (((a + j) * t + i).bit_count() % 2)
                                   for j, c in enumerate(coeff)) == 0
                print("affine witness:", a, span, coeff)
                return
    raise AssertionError("no affine witness")


def rank_mod_three(rows: list[list[int]]) -> int:
    pivots = {}
    for row in rows:
        row = [x % 3 for x in row]
        for col, value in enumerate(row):
            if not value:
                continue
            if col not in pivots:
                # Both nonzero residues are self-inverse.
                pivots[col] = [(value * x) % 3 for x in row]
                break
            for j in range(col, len(row)):
                row[j] = (row[j] - value * pivots[col][j]) % 3
    return len(pivots)


def audit_paperfolding() -> None:
    lam = [1]
    for i in range(1, 256):
        lam.append(lam[i // 2] if i % 2 else (-1) ** (i // 2))
    x = [(1 + sign) // 2 for sign in lam[1:]]
    assert x == [int((i // (i & -i)) % 4 == 1) for i in range(2, 257)]
    y = [a + b for a, b in zip(x, x[1:])]
    assert x[20:23] == [0, 0, 0]
    checked = boundary = 0
    for start, width in product(range(64), range(1, 25)):
        matrix = [x[i:i + width] for i in range(start, start + width + 3)]
        assert rank_mod_three(matrix) == width
        if width > 1 and rank_mod_three(matrix[:-1]) < width:
            boundary += 1
        affine = [y[i:i + width] for i in range(start, start + width)]
        assert rank_mod_three(affine + [[1] * width]) == width
        checked += 2
    print("paperfolding full-rank checks, positive-span mod-3 boundary drops:", checked, boundary)


if __name__ == "__main__":
    audit_paperfolding()
    audit_affine_witness()
    for base, k in [(2, 2), (2, 3), (3, 2)]:
        total = active = shifted = 0
        for digits in product(range(base), repeat=5 * k):
            excess, start = audit(bytes(digits), k)
            total += 1
            active += excess < k
            shifted += start > 0
        print(f"{base=} {k=} {total=} {active=} {shifted=}")
    results = [audit_returns(bytes(w), 2) for w in product(range(2), repeat=16)]
    print("return, forward, split, merged:", tuple(map(sum, zip(*results))))
    # The k=2 binary family never exercises unequal outer displacements.
    witness = audit_returns(b"00000001001101" + b"0" * 10, 3)
    assert witness[2] > 0 and any(row[3] for row in results)
    print("k=3 unequal-displacement witness:", witness[2])
    checks = sum(audit_saturation(bytes(w), 4) for w in product(range(2), repeat=14))
    print("saturated window overlaps:", checks)
    assert checks > 0
    samples = [audit_matching(bytes(w), 4) for w in product(range(2), repeat=15)]
    totals = tuple(map(sum, zip(*samples)))
    print("forward jumps, reverse jumps, merged pairs:", totals)
    assert all(totals)
    gaps = [b"", b"\x00", b"\x01"]
    short = [audit_seams(bytes(bits), gaps, tight=True) for bits in product(range(2), repeat=14)]
    print("short cores with positive bound:", sum(b > 0 for b, _ in short))
    for n in (128, 256, 512):
        core = bytes(i.bit_count() % 2 for i in range(n))
        assert audit_seams(core, gaps)[1] == 0
        bound, losses = audit_seams(core[:n // 2] * 2, gaps)
        assert bound > 0 and losses > 0
        print(f"{n=} {bound=} {losses=}")
