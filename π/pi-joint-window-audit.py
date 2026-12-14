#!/usr/bin/env python3
"""Finite, exact checks of the signed collision argument in section 115."""

from itertools import product


def residue(n: int, modulus: int) -> int:
    return (n + modulus // 2) % modulus - modulus // 2


def audit(x: int, modulus: int, base: int, height: int, k: int, width: int):
    scale = base**k
    multipliers = [u for u in range(1, height + 1) if u % base]
    last = 2 * k + width - 1
    orbit = [x * pow(base, i, modulus) % modulus for i in range(last + 1)]
    collisions = []
    for j, y in enumerate(orbit):
        for i in range(max(0, j - width + 1), j + 1):
            for u, v in product(multipliers, repeat=2):
                if i == j and u >= v:
                    continue
                err = residue(v * y - u * orbit[i], modulus)
                if abs(err) * scale <= modulus:
                    collisions.append((j, i, u, v, err))

    previous = None
    changes = rescalings = 0
    for start in range(2 * k + 1):
        pair = next((p for p in collisions if start <= p[1] and p[0] < start + width), None)
        if pair is None:
            return changes, rescalings
        j, i, u, v, err = pair
        if previous is not None and previous != pair:
            j0, i0, u0, v0, err0 = previous
            g, h = i - i0, j - j0
            assert g > 0 and h >= 0
            cross = u0 * v * base**h - u * v0 * base**g
            assert (u0 * err - u * base**g * err0 - cross * orbit[j0]) % modulus == 0
            changes += 1
            if not cross and 2 * height * base**g < scale:
                assert u0 * err == u * base**g * err0
                rescalings += int(u0 != u)
        previous = pair
    return changes, rescalings


def main() -> None:
    # (u,v,t) = (2,1,3) and (1,5,2) encode the same ratio 500.
    modulus = 998 * 10**9
    x = 10**9 + 1
    old = residue((10**3 - 2) * x, modulus)
    new = residue((5 * 10**3 - 10) * x, modulus)
    assert 2 * new == 10 * old != 0
    totals = [0, 0]
    for base, height, k, width in [(3, 4, 5, 6), (10, 4, 4, 5)]:
        for modulus in (101, 257, 1009, 10007):
            for x in range(1, 101):
                counts = audit(x, modulus, base, height, k, width)
                totals = [a + b for a, b in zip(totals, counts)]
    # Close to 1/(9u), a decimal shift can remove a factor of 2 from u.
    for u in (2, 4):
        counts = audit(10**6 + 1, 9 * u * 10**6, 10, 4, 4, 5)
        assert counts[1] > 0
        totals = [a + b for a, b in zip(totals, counts)]
    print(f"changed pairs: {totals[0]}, exact rescalings: {totals[1]}")
    assert all(totals)


if __name__ == "__main__":
    main()
