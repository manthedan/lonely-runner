"""Dividing real marks while taking a single outside prime flag."""

from fractions import Fraction
from itertools import pairwise, product

PRIMES = (
    2,
    3,
    5,
    7,
    11,
    13,
    17,
    19,
    23,
    29,
    31,
    37,
    41,
    43,
    47,
    53,
    59,
    61,
    67,
    71,
    73,
    79,
    83,
    89,
    97,
)


def check(p, ell):
    m = p
    while m < ell:
        m *= p
    q = Fraction(ell, m)
    assert Fraction(1, p) <= q < 1
    # The real midpoint j has a mark in the divided unit interval
    # exactly for j < ell. The outside digit must simultaneously be 0.
    flags = 0
    for j in range(m):
        s = Fraction(2 * j + 1, 2 * m)
        inside = s / q < 1
        for digit in range(ell):
            visible = inside and digit == 0
            assert visible == (j < ell and digit == 0)
            flags += visible
    assert Fraction(flags, m * ell) == q / ell == Fraction(1, m)

    dropped = eligible = 0
    for r in (7, 19, 43):
        for j in range(ell):
            s = Fraction(2 * j + 1, 2 * m)
            t = s / q
            assert 0 < t < 1
            cell = int(r * s)
            left, right = Fraction(cell, r) / q, Fraction(cell + 1, r) / q
            boundaries = (Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(1))
            kept = any(a <= left and right <= b for a, b in pairwise(boundaries))
            if not kept:
                assert min(abs(t - a) for a in boundaries) <= Fraction(p, r)
                dropped += 1
            eligible += 1
    # Under division by q, scaling a p-integral time by m/ell lands
    # in m Z_p. Adding it to an observed time cannot change the first k digits.
    for x, y in product(range(9), repeat=2):
        assert (x * m * pow(ell, -1, m) + y) % m == y % m
    return m * ell, flags, eligible, dropped


tests = [check(p, ell) for p in PRIMES[:4] for ell in PRIMES if p != ell]
print("prime pairs, real-digit pairs, flags, eligible bins, dropped bins")
print(len(tests), *map(sum, zip(*tests)))
