"""Rational sieve bounds for a finite part and closed integral tail."""

from bisect import bisect_left
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, gcd, isqrt

assert __debug__
P0 = 2048
HIGH = 1050000
U = 10**10


def nextup(x):
    return -(-x.numerator // x.denominator)


@lru_cache(None)
def increase(n, k):
    """Upper bound on n**(k/20), k=0,..,11 in units 1/U."""
    goal = (U**20) * (n**k)
    lo, hi = 0, U * n
    while hi - lo > 1:
        m = (hi + lo) // 2
        if m**20 < goal:
            lo = m
        else:
            hi = m
    assert hi**20 >= goal
    return hi


def primes():
    flags = bytearray([1]) * (HIGH + 1)
    for q in range(2, isqrt(HIGH) + 1):
        if flags[q]:
            for r in range(q * q, HIGH + 1, q):
                flags[r] = 0
    return [p for p in range(P0 + 1, HIGH) if flags[p]]


def compute():
    vals = primes()
    i = P0
    totals = [F(0)] * 12
    W = F(0)
    while i < HIGH:
        j = min(HIGH, i + i // 128)
        n = bisect_left(vals, j) - bisect_left(vals, i)
        for k in range(12):
            totals[k] += F(n * increase(i, k), U * i * i)
        W += F(n * 694 * ((j - 1).bit_length() - 11), 1000 * i * i)
        i = j
    # Primes beyond HIGH belong to 48 reduced residue classes modulo 210.
    x = HIGH - 210
    for k in range(12):
        totals[k] += F(48 * 20 * increase(x, k), U * 210 * (20 - k) * x)
    W += F(48, 210 * x) * (1 + F(694 * (x.bit_length() - 11), 1000))
    bound = [nextup(t * 10**7) for t in totals]
    print("primes", len(vals), "scaled sums", *bound)
    print("scaled log ratio", nextup(W * 10**7))
    return bound, nextup(W * 10**7)


if __name__ == "__main__":
    values, logsum = compute()
    assert values == [
        575,
        882,
        1357,
        2094,
        3243,
        5043,
        7883,
        12393,
        19626,
        31360,
        50673,
        83053,
    ]
    assert logsum == 758
    assert sum(gcd(a, 210) == 1 for a in range(210)) == 48
    assert sum(F(694, 1000) ** k / factorial(k) for k in range(7)) > 2


def constant():
    a = F(575, 10**7)
    b = F(758, 10**7)
    c = F(3 * 19626 + 2 * 31360, 5 * 10**7)
    z = (F(1016, 1000) * F(115, 100)) ** 2 * 9 * (F(11 * 694, 1000) * a + b) + F(
        1016, 1000
    ) * c
    assert z < F(89, 10000)
    print("uniform sum", z)


if __name__ == "__main__":
    constant()
