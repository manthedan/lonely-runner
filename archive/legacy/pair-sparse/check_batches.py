"""Independent exact checks for the comparison of simultaneous dilates.

Run with Python 3 and its standard library.
"""

from fractions import Fraction
from itertools import combinations
from math import gcd

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def election(copies):
    """Map reduced center denominator to (speed, tie-breaking order, original)."""
    table = {}
    for i, (p, C) in enumerate(copies):
        for v in C:
            a = p * v
            for d in range(1, a + 1):
                if a % d == 0:
                    table[d] = min(table.get(d, (a + 1,)), (a, i, v))
    return table


def phi(d):
    return sum(gcd(n, d) == 1 for n in range(d))


def mean(table, d):
    return Fraction(phi(d), table[d][0])


def loss(C, T, p):
    # T refers to original winners. Compare n and pn. Independently compute
    # Fourier coefficients by direct divisibility on all numerator residues.
    ans = 0
    bessel = 0
    for v in C:
        tests = [T[v // gcd(v, n)][0] == v for n in range(v)]
        good = sum(tests)
        delta = good - sum(tests[p * n % v] for n in range(v))
        assert delta >= 0
        ans += Fraction(delta, v)
        if v % p == 0:
            cov = sum(a * (1 - p * (n % p == 0)) for n, a in enumerate(tests))
            assert delta == cov
            bessel += Fraction(cov * cov, (p - 1) * v * v)
    return ans, bessel


def batch(C, primes):
    T = election(((1, C),))
    Tps = {p: election(((p, C),)) for p in primes}
    union = election((p, C) for p in primes)
    delta = {p: loss(C, T, p) for p in primes}
    assert 4 * sum(b for _, b in delta.values()) <= len(C)
    assert 4 * sum(d * d / (p - 1) for p, (d, _) in delta.items()) <= len(C) ** 2
    single = sum(mean(T, d) for d in T)
    for p in primes:
        for d, (a, _, v) in Tps[p].items():
            assert a == p * v
            assert T[d // gcd(p, d)][0] == v
        assert sum(mean(Tps[p], d) for d in Tps[p]) == single
    removed = len(primes) * single - sum(mean(union, d) for d in union)
    pairs = ties = centers = 0
    for p, q in combinations(primes, 2):
        P, Q = Tps[p], Tps[q]
        common = set(P) & set(Q)
        centers += len(common)
        for d in common:
            v, w = P[d][-1], Q[d][-1]
            ties += p * v == q * w
            if v == w:
                assert (p * v // d) % p == 0
            else:
                assert T[d // gcd(p * q, d)][0] <= min(v, w)
        amount = sum(min(mean(P, d), mean(Q, d)) for d in common)
        assert amount <= delta[p][0] + delta[q][0] + Fraction(len(C), p)
        pairs += amount
    assert 0 <= removed <= pairs
    return centers, ties


if __name__ == "__main__":
    counts = [0, 0]
    baskets = 0
    for a in range(1, 10):
        for C in combinations(range(1, 10), a):
            c, t = batch(C, (2, 3, 5, 7, 11))
            baskets += 1
            counts[0] += c
            counts[1] += t
    print(
        baskets, "batches,", counts[0], "shared denominators,", counts[1], "speed ties"
    )
