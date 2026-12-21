"""Finite tests for common displacements, rank preservation, and projected rows."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, prod


def valuation(n, p):
    assert n > 0
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


def numer(v, t):
    return (2 * v * t.numerator + t.denominator) // (2 * t.denominator)


def delta(v, w):
    x, a = v
    y, b = w
    return (x * b - y * a) // gcd(x, y)


def rank(v, a):
    # Labels 1,...,M
    return gcd(v, a)


def narrow():
    cases = branches = negative = higher = 0
    modulus = 997
    times = {}
    for r, s, Q in ((7, 3, 2), (11, 3, 3), (13, 2, 4), (19, 3, 5)):
        assert r < 2 * Q * s and Q * s < r
        for t_num in range(1, modulus, 23):
            t = Fraction(t_num, modulus)
            buckets = [{} for _ in range(r)]
            for v in range(1, 651):
                if gcd(v, r * s) > 1:
                    continue
                a = numer(v, t)
                if abs(v * t_num - a * modulus) * 6 >= modulus:
                    continue
                k = -a * pow(v, -1, r) % r
                buckets[k][Fraction(a, v)] = v, a
            for k, bucket in enumerate(buckets):
                lifted = s * (t + k) / r
                shift = int(lifted)
                t_out = lifted - shift
                for triple in combinations(list(bucket.values())[:6], 3):
                    old = [delta(*edge) for edge in combinations(triple, 2)]
                    assert all(old) and gcd(*old) % r == 0
                    new = []
                    for v, a in triple:
                        assert (a + k * v) % r == 0
                        b = s * ((a + k * v) // r) - v * shift
                        assert b == numer(v, t_out)
                        assert abs(v * t_out - b) < Fraction(1, 6 * Q)
                        assert rank(v, a) == rank(v, b)
                        new.append((v, b))
                    out = [delta(*edge) for edge in combinations(new, 2)]
                    for D, E in zip(old, out):
                        assert r * E == s * D and E % s == 0
                    (x, a), (y, _), (z, _) = new
                    b = -a * pow(x, -1, s) % s
                    assert r * (t_out + b) / s % 1 == t
                    key = (x, y, r, s, t_out)
                    assert times.setdefault(key, t) == t
                    cases += 1
                    branches += shift > 0
                    negative += min(out) < 0
                    higher += gcd(x, y) // gcd(x, y, z) > 1
    assert cases and branches and negative and higher
    print(
        "triples, nonzero lifts, negative displacements, nontrivial gcd",
        cases,
        branches,
        negative,
        higher,
    )


def projected():
    centers = repeated = strong = wide = checks = 0
    # Each label z has a row at every b|z with rank z/b.
    for p, e in ((2, 1), (2, 2), (2, 4), (2, 6), (3, 2), (3, 4), (5, 3)):
        power = p**e
        for f in range(e):
            for cap in (1, 3, 9):
                labels = [z for z in range(1, 91) if valuation(z, p) == f]
                weights = Counter()
                rows = []
                for z in labels:
                    for b in range(1, z + 1):
                        if z % b or z // b > cap:
                            continue
                        reduced = [a for a in range(b) if gcd(a, b) == 1]
                        q = b // gcd(b, power)
                        projected = Counter(Fraction(power * a, b) % 1 for a in reduced)
                        assert set(projected) == {
                            Fraction(a, q) for a in range(q) if gcd(a, q) == 1
                        }
                        assert len(set(projected.values())) == 1
                        weights.update(projected)
                        multiplicity = next(iter(projected.values()))
                        rows.append((z, q, multiplicity))
                        repeated += multiplicity > 1
                        wide += power * 5 > 17 * z
                centers += len(weights)
                assert max(weights.values(), default=0) <= cap * p**f
                strong += max(weights.values(), default=0) == cap * p**f
                for a in (-1, 0, 1, 2, 15, 31):
                    # Compare the direct sum over preimages with all periodized rows.
                    direct = 0
                    for u in range(power):
                        den = 31 * power
                        j = a + 31 * u
                        for z in labels:
                            n = (2 * z * j + den) // (2 * den)
                            if (
                                17 * abs(z * j - den * n) <= 5 * den
                                and rank(z, n) <= cap
                            ):
                                direct += 1
                    counted = 0
                    for z, q, m in rows:
                        left = (17 * z * a - 5 * power * 31) * q
                        right = (17 * z * a + 5 * power * 31) * q
                        den = 31 * 17 * z
                        counted += m * sum(
                            gcd(j, q) == 1
                            for j in range(-(-left // den), right // den + 1)
                        )
                    assert counted == direct
                    checks += 1
    assert repeated and strong and wide
    print(
        "projected centers, repeated preimages, cap attained, wide rows, comparisons",
        centers,
        repeated,
        strong,
        wide,
        checks,
    )


def levels():
    primes = (2, 3, 5, 7, 11, 13, 17)
    labels = [
        1,
        2,
        8,
        16,
        24,
        36,
        40,
        90,
        140,
        255,
        352,
        450,
        840,
        3080,
        7392,
        19440,
        27720,
    ]
    tables = {p: {x: valuation(x, p) for x in labels} for p in primes}
    assert all(prod(p ** tables[p][v] for p in primes) == v for v in labels)
    triples = weighted = gap = 0
    for x, y in combinations(labels, 2):
        for z in labels:
            if z in (x, y):
                continue
            u = gcd(x, y) // gcd(x, y, z)
            powers = []
            for p, tab in tables.items():
                e = min(tab[x], tab[y])
                f = tab[z]
                if e > f:
                    powers.append(p ** (e - f))
                    gap += e > f + 1 and f > 0
            assert prod(powers) == u
            for U in (1, 2, 3, 4, 8, 9, 11, 16, 25, 81):
                assert sum(h >= U for h in powers) == sum(
                    u % p == 0 and p ** valuation(u, p) >= U for p in primes
                )
                weighted += 1
            triples += 1
    assert gap
    print(
        "label triples, thresholds, positive lower level with gap",
        triples,
        weighted,
        gap,
    )


def exponents():
    grid = 0
    for i in range(1, 100):
        eps = Fraction(i, 1000)
        eta = eps / 100
        assert (1 + eps / 4) / 2 + 1 - (3 + eps) * (Fraction(1, 2) - eta) < 0
        assert eta < eps / 2
        for j in range(301):
            theta = Fraction(j, 100)
            b = max(Fraction(1), theta)
            s = b / 3
            err = s / 2 + min(1 - theta * (Fraction(1, 2) - eta), Fraction(1, 2) + eta)
            assert err <= 1 - s + 3 * eta < 1 - s + eps / 2
            grid += 1
    print("exponent checks", grid)


if __name__ == "__main__":
    narrow()
    projected()
    levels()
    exponents()
