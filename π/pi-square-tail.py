#!/usr/bin/env python3
"""Check the square-tail reduction, with no reliance on decimal statistics."""

from fractions import Fraction
from math import isqrt

ORDER = 192


def require(condition, point):
    if not condition:
        raise ArithmeticError(point)


def multiply(left, right):
    answer = [0]*(ORDER+1)
    for k, a in enumerate(left):
        if a:
            for j, b in enumerate(right[:ORDER+1-k]):
                answer[k+j] += a*b
    return answer


def combine(a, left, b, right):
    return [a*x+b*y for x, y in zip(left, right)]


def eisenstein(power, factor):
    # Coefficients of E_{power+1} in t, with q=t^2.
    coefficients = [1]+[0]*ORDER
    for d in range(1, ORDER//2+1):
        for degree in range(2*d, ORDER+1, 2*d):
            coefficients[degree] += factor*d**power
    return coefficients


def formal_series():
    theta = [1]+[0]*ORDER
    for n in range(1, isqrt(ORDER)+1):
        theta[n*n] = 2
    eighth = theta
    for _ in range(3):
        eighth = multiply(eighth, eighth)
    u, v = eisenstein(3, 240), eisenstein(5, -504)
    f = combine(4, u, -3, eighth)
    g = combine(3, eighth, -1, u)
    right = multiply(f, multiply(g, g))
    for j, (x, y) in enumerate(zip(multiply(v, v), right)):
        require(4*x == y, ("identity", j, x, y))
    print(f"Verified {ORDER+1} formal coefficients of the eliminated identity in t.")


def finite_digits():
    count = 0
    for base in (2, 3, 7, 8, 10, 16, 31):
        for length in (1, 2, 3, 4, 8, 9, 10, 15, 16, 17, 49, 80, 81, 82):
            theta = 1+2*sum(Fraction(1, base**(m*m)) for m in range(1, isqrt(length)+1))
            for u, v in ((0, base-1), (base-1, 0), (base-1, base-1), (7 % base, 6 % base)):
                value, correction = 0, Fraction()
                for n in range(1, length+1):
                    predicted = v if isqrt(n)**2 == n else u
                    digit = (predicted+1) % base if n in (2, 9, 23) else predicted
                    value = value*base+digit
                    correction += Fraction(digit-predicted, base**n)
                background = Fraction(u, base-1)*(1-Fraction(1, base**length))
                target = background + (v-u)*(theta-1)/2 + correction
                require(target == Fraction(value, base**length), ("digits", base, length, u, v))
                count += 1
    print(f"Verified {count} finite base-expansion identities including finite corrections.")


if __name__ == "__main__":
    formal_series()
    finite_digits()
