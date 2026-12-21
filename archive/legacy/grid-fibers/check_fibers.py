"""Finite checks for the identities used in common phase fibers."""

from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mu(n):
    value = 1
    for p in range(2, n + 1):
        if n % p == 0:
            value *= -1
            n //= p
            if n % p == 0:
                return 0
    return value


def lifts():
    count = 0
    for a, b in product(range(1, 26), repeat=2):
        g, d = gcd(a, b), lcm(a, b)
        for x in (Fraction(0), Fraction(1, 5), Fraction(8, 9)):
            actual = {(a * (x + j) / d % 1, b * (x + j) / d % 1) for j in range(d)}
            left = {(x + j) * g / b for j in range(b // g)}
            right = {(x + j) * g / a for j in range(a // g)}
            assert actual == set(product(left, right))
            count += 1
    for d, r in product(range(1, 26), repeat=2):
        for b in range(r):
            if gcd(b, r) != 1:
                continue
            fs = [(Fraction(b, r) + j) / d for j in range(d)]
            for e in divisors(d):
                assert sum(f.denominator == r * e for f in fs) <= e
                assert sum((b + j * r) % e == 0 for j in range(d)) <= d // e
                count += 1
    return count


def congruences():
    count = 0
    for d, v in product(range(1, 32), repeat=2):
        if gcd(d, v) != 1:
            continue
        for m in range(-10, 11):
            ramanujan = sum(
                e * mu(q // e) for q in divisors(d) for e in divisors(gcd(q, v * m))
            )
            assert ramanujan == d * (m % d == 0)
            count += 1
    for q, k, m in product(range(1, 20), repeat=3):
        if q % k:
            continue
        e = gcd(m, q // k)
        s, n = q // k // e, m // e
        assert gcd(n, s) == 1
        for c in range(q):
            if gcd(c, q) != 1:
                continue
            assert Fraction(c * k * m, q) % 1 == Fraction(c * n, s) % 1
            count += 1
    return count


def masks():
    count = 0
    even = [b for b in product(range(2), repeat=3) if sum(b) % 2 == 0]
    for use in product(range(2), repeat=3):
        value = sum(prod(2 * b[i] for i in range(3) if use[i]) for b in even)
        assert value == 4 * (not all(use))
        count += 1

    for v in range(1, 90):
        ds = divisors(v)
        for j in range(len(ds) + 1):
            f = {d: int(d in ds[:j]) for d in ds}
            b = {d: sum(mu(d // e) * f[e] for e in divisors(d)) for d in ds}

            for cutoff in ds:
                weights = [(d, b[d]) for d in ds if d <= cutoff]
                mean = sum(
                    Fraction(x * y, lcm(d, e))
                    for (d, x), (e, y) in product(weights, repeat=2)
                )
                total = 0
                for n in range(v):
                    value = sum(x for d, x in weights if n % d == 0) ** 2
                    raw = f[gcd(v, n)]
                    assert value >= raw
                    if gcd(v, n) <= cutoff:
                        assert value == raw
                    total += value
                    count += 1
                assert total == mean * v
    return count


def cross(a, b):
    return tuple(
        a[(i + 1) % 3] * b[(i + 2) % 3] - a[(i + 2) % 3] * b[(i + 1) % 3]
        for i in range(3)
    )


def determinants():
    count = 0
    for w in product(range(1, 9), repeat=3):
        if gcd(*w) != 1:
            continue
        b = next(
            b
            for b in product(range(-6, 7), repeat=3)
            if sum(x * y for x, y in zip(w, b)) == 1
        )
        for r in product(range(-3, 4), repeat=3):
            m = cross(w, r)
            assert sum(x * y for x, y in zip(w, m)) == 0
            inverse = cross(m, b)
            assert cross(w, inverse) == m
            a = Fraction(inverse[0] - r[0], w[0])
            assert a.denominator == 1
            assert all(t == z + a * x for t, z, x in zip(inverse, r, w))
            count += 1
    return count


if __name__ == "__main__":
    for test in lifts, congruences, masks, determinants:
        print(test.__name__, test())
