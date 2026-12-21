"""Exact actions at a class, on higher classes and under global dilation."""

from fractions import Fraction as F
from itertools import product
from math import gcd


def valuation(x, p):
    assert x
    a, b = x.numerator, x.denominator
    e = 0
    while a % p == 0:
        e += 1
        a //= p
    while b % p == 0:
        e -= 1
        b //= p
    return e


def offset(gamma, centers, p):
    return sum(c / F(p) ** m for c, m in zip(gamma, centers, strict=True))


def add(gamma, xi):
    return tuple(x + y for x, y in zip(gamma, xi, strict=True))


def shifts():
    tests = same = higher = lower = 0
    high_invisible = 0
    for p in (2, 3, 5):
        for gap in (3, 7, 13):
            centers = (2, 2 + gap, 2 + 2 * gap)
            for source, dest in product(range(3), repeat=2):
                for unit in range(1, 8):
                    if gcd(unit, p) > 1:
                        continue
                    for e in (-2, -1, 0, 2):
                        speed = unit * p ** (centers[dest] + e)
                        tag = F(speed, p ** centers[dest])
                        for c in (F(1, p), F(-2, 3), F(1), F(p)):
                            gamma = (F(2, 3), F(3, 7), F(-2))
                            xi = tuple(c if i == source else F(0) for i in range(3))
                            changed = speed * (
                                offset(add(gamma, xi), centers, p)
                                - offset(gamma, centers, p)
                            )
                            assert changed == tag * c * F(p) ** (
                                centers[dest] - centers[source]
                            )
                            val = valuation(changed, p)
                            assert val == e + valuation(c, p) + (dest - source) * gap
                            if source == dest:
                                assert changed / tag == c
                                same += 1
                            if dest > source:
                                higher += 1
                                if gap >= 7:
                                    assert val >= 4
                                    high_invisible += 1
                            if dest < source:
                                lower += 1
                                if gap >= 7:
                                    assert val <= -4
                            tests += 1
    return tests, same, higher, lower, high_invisible


def actions():
    cases = 0
    for p in (2, 3, 5, 7):
        centers = (2, 13, 25)
        for gamma in product((F(0), F(-2, 3), F(5, 7)), repeat=3):
            for xi in product((F(0), F(1, 2)), repeat=3):
                for q in (F(2), F(1, 3), F(7, 5)):
                    z = F(5, 8)
                    beta = F(9, 4)
                    root = beta + offset(gamma, centers, p) - z
                    shifted = beta + offset(add(gamma, xi), centers, p) - z
                    assert shifted == root + offset(xi, centers, p)
                    divided = tuple(x / q for x in gamma)
                    lhs = q * beta + offset(gamma, centers, p) - q * z
                    assert lhs == q * (beta + offset(divided, centers, p) - z)
                    cases += 1
    return cases


if __name__ == "__main__":
    print("shifts, same, higher, lower, high invisible", *shifts())
    print("clock action comparisons", actions())
