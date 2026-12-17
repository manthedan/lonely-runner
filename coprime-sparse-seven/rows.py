"""Rational moment and elementary row tests for rank.md."""

from fractions import Fraction as Q
from itertools import product
from math import isqrt


def moments():
    primes = [
        p for p in range(13, 10001, 2) if all(p % d for d in range(2, isqrt(p) + 1))
    ]
    scale = 10**12
    upper = scale
    for p in primes[10:]:
        a, b = p**100, (p - 1) ** 100
        upper = (upper * (a + (p - 1) * b) + p * b - 1) // (p * b)
    moment = Q(upper, scale) * Q(9900, 9800)
    terms = [(1, Q(1))]
    for p in primes[:10]:
        terms = [(x * Q(p - 1, p), z) for x, z in terms] + [
            (x / Q(p), z * Q(p, p - 1)) for x, z in terms
        ]
    weights = [(w, moment * z**100) for w, z in terms]
    assert sum(w for w, t in weights) == 1

    def bound(c):
        s = Q(c) ** 100
        return sum(w * min(1, t * s) for w, t in weights)

    return bound


def row_tests():
    rows = [
        frozenset(i for i in range(7) if m >> i & 1) for m in range(128)
    ]

    def forbidden(a, b):
        return {(i + j) % 7 for i in a for j in b if i or j}

    for a, b in product(rows, repeat=2):
        if min(len(a), len(b)) < 3:
            continue
        p = 7 - len(forbidden(a, b))
        if p >= 3:
            c = set(range(7)) - {-i % 7 for i in forbidden(a, b)}
            assert a == b == c
            assert any(c == {0, i, 2 * i % 7} for i in range(1, 7))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    row_tests()
    print("All row checks passed.")
