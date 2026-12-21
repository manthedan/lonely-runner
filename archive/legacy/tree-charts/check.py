"""Finite isometry, orbit, displacement and averaging checks for tree charts."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import factorial, gcd, prod


def anchored(n, p):
    """Permute the first digit then use a fresh permutation under each branch."""
    if n == p:
        return {(0,) + sig for sig in permutations(range(1, n))}
    m = n // p
    children = anchored(m, p)
    free = [tuple((u + b) % m for u in row) for row in children for b in range(m)]
    return {
        tuple(sigma[x % p] + p * sub[x % p][x // p] for x in range(n))
        for sigma in anchored(p, p)
        for head in children
        for tail in product(free, repeat=p - 1)
        for sub in ((head,) + tail,)
    }


def recenter(j, a):
    n = len(j)
    return tuple((j[(x + a) % n] - j[a]) % n for x in range(n))


def compose(k, j):
    return tuple(k[x] for x in j)


def inverse(j):
    return tuple(j.index(x) for x in range(len(j)))


def units(n):
    return [k for k in range(1, n) if gcd(k, n) == 1]


def charts():
    trees = levels = pairs = compositions = 0
    for p, n in [(2, 8), (3, 9), (5, 5)]:
        group = anchored(n, p)
        trees += len(group)
        for a in range(n):
            assert {recenter(j, a) for j in group} == group
            assert {recenter(j, inverse(j)[a]) for j in group} == group

        for j in group:
            assert sorted(j) == list(range(n))
            h = inverse(j)
            assert h in group
            for a in range(n):
                for b in range(n):
                    assert gcd(a - b, n) == gcd(j[a] - j[b], n)
                    assert recenter(recenter(j, a), b) == recenter(j, (a + b) % n)
                    pairs += 1
                assert inverse(recenter(j, a)) == recenter(h, j[a])
                for k in group:
                    assert recenter(compose(k, j), a) == compose(
                        recenter(k, j[a]), recenter(j, a)
                    )
                    compositions += 1
            for d in units(n):
                dil = tuple((d * i) % n for i in range(n))
                assert compose(dil, compose(j, inverse(dil))) in group
            stride = n
            while stride >= 1:
                band = tuple(range(0, n, stride))
                # Both averages of every function of the anchor agree.
                assert sorted(h[b] for b in band) == list(band)
                for a in range(n):
                    assert sorted((a + h[b]) % n for b in band) == sorted(
                        (a + b) % n for b in band
                    )
                levels += 1
                stride //= p
    print(
        "Charts, subgroups, input pairs, compositions",
        trees,
        levels,
        pairs,
        compositions,
    )


@lru_cache(None)
def phi(count, volume):
    return F(count * count, volume * (count + volume))


def score(j, w, stride, modulus):
    n = len(j)
    volume = n // stride
    rows = [Counter() for _ in range(stride)]
    for x, v in enumerate(w):
        if v == 2:
            for y, u in enumerate(w):
                if u and x != y:
                    rows[x % stride][(j[y] - j[x]) % modulus] += 1
    return sum(phi(count, volume) for row in rows for count in row.values()) / F(stride)


def collisions():
    n = 8
    identity = tuple(range(n))
    group = anchored(n, 2)
    layers = (1, 2, 4, 8)
    coarse = fine = 0
    words = list(product(range(3), repeat=n))
    values = {}
    for w in words:
        scores = {(d, m): score(identity, w, d, m) for d in layers for m in layers}
        for (d, m), value in scores.items():
            if d > 1:
                assert value >= scores[d // 2, m]
                coarse += 1
            if m > 1:
                assert value <= scores[d, m // 2]
                fine += 1
        values[w] = scores[1, n]
    best = {}
    comparisons = improved = 0
    for w in words:
        orbit = {compose(w, inverse(j)) for j in group}
        best[w] = max(values[y] for y in orbit)
        improved += best[w] > values[w]
    assert improved > 0
    for w in words:
        for a in range(n):
            shift = w[a:] + w[:a]
            assert best[w] == best[shift]
            comparisons += 1
        for j in group:
            assert best[w] == best[compose(w, j)]
            comparisons += 1
    print(
        "Words, Jensen, refinement, comparisons, strict improvements",
        len(words),
        coarse,
        fine,
        comparisons,
        improved,
    )


def affine():
    comparisons = restorations = 0
    for n, primes in enumerate(((2,), (2, 3), (2, 3, 5), (2, 3, 5, 7)), 1):
        m = prod(primes) ** n
        den = factorial(n)
        choices = list(product(range(-n, n + 1), repeat=n))
        for row in choices:
            d = prod(F(p) ** e for p, e in zip(primes, row))
            assert 1 <= d * m <= m * m
            assert (m * m / (den * d)).denominator == 1
            assert (d * m * m / den).denominator == 1
            comparisons += 1
        # Translation of a uniform exponent box.
        for shift in product((-1, 0, 1), repeat=n):
            size = sum(
                all(abs(e + s) <= n for e, s in zip(row, shift)) for row in choices
            )
            assert size == prod(2 * n + 1 - abs(t) for t in shift)
            restorations += 1
    print("Scale inclusions and exponent translations", comparisons, restorations)


if __name__ == "__main__":
    charts()
    collisions()
    affine()
