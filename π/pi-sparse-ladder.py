#!/usr/bin/env python3
"""Finite checks for pi-sparse-ladder.md. Only template digits are generated."""

from math import isqrt


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def log_index(m):
    # bit_length(m+1) equals Nat.log 2 (m+1) + 1.
    return m * (m+1).bit_length()


def audit_log(last=17):
    marked = bytearray(log_index(2**last-1)+1)
    for m in range(1, 2**last):
        marked[log_index(m)] = 1
    checked = 0
    for k in range(2, last+1):
        a = 2**(k-1)
        start, stop = k*(a-1), k*(2*a-1)
        actual = marked[start:stop]
        require(actual == (b"\1" + bytes(k-1))*a, ("plateau", k))
        require(log_index(2*a-1) - log_index(2*a-2) - 1 == 2*a+k-2,
                ("gap", k))
        for prefix in (0, 1, 100, 10**6, 10**50):
            n = prefix+start-1
            length = stop-start
            require(n+k == prefix+length-1, ("offset", k))
            require(2*length-n-5*k == length-prefix-4*k+1, ("bound", k))
        checked += len(actual)
    print(f"log gaps: k=2..{last}, {checked:,} positions verified")


def cubes(m):
    return m**3


def three_halves(m):
    return isqrt(m**3)


def audit_progressions(last=4096):
    checked = 0
    for a in range(1, last+1):
        center, step = (2*a)**2, 3*a
        radius = isqrt(16*a//3)-1
        for h in range(-radius, radius+1):
            index = center+h
            predicted = (2*a)**3+step*h
            require(predicted**2 <= index**3 < (predicted+1)**2,
                    ("tangent", a, h))
            checked += 1
    print(f"three halves: a=1..{last}, {checked:,} tangent values verified")


def audit_repeats(index, limit=1024):
    # A comparison with second offset <= limit can end past limit.
    # Check the end of every diagonal explicitly to exclude truncation.
    n = 3*limit
    markers = bytearray(n)
    m = 1
    while index(m) <= n:
        markers[index(m)-1] = 1
        m += 1
    count = [0]
    for bit in markers:
        count.append(count[-1]+bit)
    best = (0, 0, 0)
    pairs = 0
    for lag in range(1, limit+1):
        end = limit+1
        while end < n and markers[end-lag] == markers[end]:
            end += 1
        require(end < n, ("increase template length", lag))
        length = end-limit-1
        for v in range(limit, lag-1, -1):
            u = v-lag
            length = length+1 if markers[u] == markers[v] else 0
            pairs += 1
            if length > best[0]:
                best = (length, u, v)
            last = count[v+length]
            r = last-count[v]
            if index is cubes:
                require(r <= 1, ("two cubes", u, v))
            elif r >= 2:
                shift = count[v]-count[u]
                require(shift >= 1, ("marker shift", u, v))
                t = ((r-2)//(2*shift)+1)*shift
                s = r-1+shift-t
                require(4*s*t >= (r-1)**2 + 2*shift*(r-1), ("round", u, v))
                require((3*s*t)**2 < 64*last, ("curvature", u, v))
                require(9*(r-1)**4 < 1024*last, ("marker count", u, v))
    length, u, v = best
    require(markers[u:u+length] == markers[v:v+length] and
            markers[u+length] != markers[v+length], ("witness", best))
    require(pairs == limit*(limit+1)//2, pairs)
    print(f"{index.__name__}: {pairs:,} pairs, R({limit})={length}, offsets {u},{v}")


if __name__ == "__main__":
    audit_log()
    audit_progressions()
    audit_repeats(cubes)
    audit_repeats(three_halves)
