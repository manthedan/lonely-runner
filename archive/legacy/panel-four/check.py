"""Exact finite tests for the four-point obstruction. Use assertions."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def geometry(q, counts):
    """Intersect opposite edges and check the resulting support."""

    def point(x):
        return tuple(t * pow(next(i for i in x if i), -1, q) % q for t in x)

    def line(x, y):
        return {x} | {
            point(tuple((u * c + v) % q for u, v in zip(x, y))) for c in range(q)
        }

    def inside(x, y):
        return line(x, y) - {x, y}

    def meet(x, y, u, v):
        found = line(x, y) & line(u, v)
        assert len(found) == 1
        return found.pop()

    a, b, c, d = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    for v, w, r in product(inside(a, b), inside(c, d), inside(b, c)):
        y = meet(v, r, a, c)
        s = meet(w, y, a, d)
        assert y in inside(a, c)
        assert s in inside(a, d)
        x = meet(v, w, r, s)
        assert all(x) and x in inside(v, w) and x in inside(r, s)
        counts["tetrahedra"] += 1

    for i, j, k in combinations(range(7), 3):
        data = [tuple(int(m == h) for m in range(7)) for h in (i, j, k)]
        for y in inside(*data[1:]):
            for x in inside(data[0], y):
                assert [m for m, c in enumerate(x) if c] == [i, j, k]
                counts["supports"] += 1


def levels(counts):
    # Each entry denotes a level, equal levels necessarily frequent.
    for arr in product(range(3), repeat=6):
        a, b, r, s, c, d = arr
        if not (a <= b and a <= r <= s and c <= d):
            continue
        if arr[2:].count(min(arr[2:])) < 2:
            continue
        if d < a:
            assert c == d
        counts["level comparisons"] += 1


def valuation(x, p):
    if not x:
        return 10**6

    def power(n):
        a = 0
        while n % p == 0:
            a += 1
            n //= p
        return a

    return power(x.numerator) - power(x.denominator)


def prime_weights(p, counts):
    for a, b in product(range(1, p * p + 1), repeat=2):
        e = min(valuation(a, p), valuation(b, p))
        u, v = a // p**e, b // p**e
        total = square = 0
        for m, n in product(range(p), repeat=2):
            success = sum((m + j * u) % p == (n + j * v) % p == 0 for j in range(p))
            weight = p * success
            assert weight == p * int((u * n - v * m) % p == 0)
            total += weight
            square += (weight - 1) ** 2
            counts["prime weights"] += 1
        assert total == p**2
        assert square == p**2 * (p - 1)
        counts["variances"] += 1


def transport(p, k, counts):
    q = Fraction(k, p)
    for e, f in ((0, 0), (1, 0), (0, 2), (2, 3), (4, 4)):
        bp, bk = Fraction(1, p**e), Fraction(1, k**f)
        for j, l in product(range(1, p), range(1, k)):
            for a, b in product(
                range(max(0, e - 1), e + 2), range(max(0, f - 1), f + 2)
            ):
                v = p**a * k**b
                for n in range(1, p + k + 1):
                    z = Fraction(n, v)
                    out = q * (z + j * bp) + l * bk
                    assert (out - l * bk) / q - j * bp == z
                    mid = k * z + p * l * bk
                    assert mid == p * out - k * j * bp
                    counts["changes of time"] += 1
                    # Every possible output denominator is a multiple of this one.
                    w = out.denominator
                    if valuation(n + j * v * bp, p) >= 1:
                        continue
                    assert valuation(w, p) > valuation(v, p)
                    assert valuation(w, p) >= e
                    if valuation(out * w - l * w * bk, k) >= 1:
                        continue
                    assert valuation(v, k) > valuation(w, k)
                    assert valuation(v, k) >= f
                    assert (v * mid).denominator == (w * mid).denominator == 1
                    counts["middle comparisons"] += 1


def masks(counts):
    primes = [3, 5, 7, 11]
    for v in range(1, 86):
        for prime in primes:
            for u in range(1, v):
                # Normalized eligibility with a fixed set of possible competitors.
                if (u + v) % 9:
                    continue

                def mask(n, v=v, u=u):
                    return int(u % (v // gcd(n, v)) != 0)

                loss = sum(mask(n) - mask(prime * n) for n in range(v))
                assert loss >= 0
                if v % prime == 0:
                    base = sum(map(mask, range(v)))
                    divisible = sum(map(mask, range(0, v, prime)))
                    assert loss == base - prime * divisible
                else:
                    assert loss == 0
                counts["gcd masks"] += 1


if __name__ == "__main__":
    tests = Counter()
    levels(tests)
    for prime in (2, 3, 5, 7):
        geometry(prime, tests)
        prime_weights(prime, tests)
    for primes in ((2, 3), (3, 5), (5, 7)):
        transport(*primes, tests)
    masks(tests)
    for key, value in sorted(tests.items()):
        print(key, value)
