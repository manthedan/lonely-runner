"""Small composite-modulus checks with repeated residues and common factors."""

from collections import defaultdict
from itertools import product
from math import factorial, gcd


def orders():
    pairs = nonunits = repeated = 0
    coefficients = (-4, -3, -2, -1, 1, 2, 3, 4)
    for g in range(3, 48):
        labels = [i for i in range(1, 2 * g + 1) if i % g]
        by_product = defaultdict(list)
        for v, a in product(labels, coefficients):
            by_product[a * v % g].append((v, a))
        for r, group in by_product.items():
            if r == 0:
                continue
            m = g // gcd(g, r)
            for (v, a), (w, b) in product(group, repeat=2):
                d, h = g // gcd(g, v), g // gcd(g, w)
                e, f = gcd(d, a), gcd(h, b)
                x, z = v // (g // d), w // (g // h)
                assert g % m == 0 and d == e * m and h == f * m
                assert gcd(x * z * (a // e) * (b // f), m) == 1
                assert (x * (a // e) - z * (b // f)) % m == 0
                assert max(e * e, f * f) <= (e * f) ** 2
                nonunits += e > 1 or f > 1
                pairs += 1
        for d in {g // gcd(g, v) for v in labels}:
            chosen = [v for v in labels if g // gcd(g, v) == d]
            for e in range(1, d):
                if d % e:
                    continue
                m = d // e
                counts = defaultdict(set)
                for v in chosen:
                    x = v // (g // d)
                    counts[x % m].add(v)
                for cluster in counts.values():
                    assert len({v % (g // e) for v in cluster}) == 1
                    assert len(cluster) <= 2 * e
                    repeated += len(cluster) > 2
    return pairs, nonunits, repeated


def normalizations():
    tested = noncoprime = 0
    for g, q in product(range(2, 47), range(1, 24)):
        common = gcd(g, q)
        small = g // common
        for u in range(1, 24):
            v = q * u
            d = g // gcd(g, v)
            assert d == small // gcd(small, u)
            assert gcd(q // common, small) == 1
            assert v // (g // d) == q // common * (u // (small // d))
            for w in range(1, 24):
                assert ((v - q * w) % g == 0) == ((u - w) % small == 0)
            noncoprime += common > 1
            tested += 1
    return tested, noncoprime


def sharpness():
    # Use a composite modulus with no prime divisor at most N.
    tests = pairs = 0
    for n in range(3, 16):
        for largest in range(1, n + 1):
            m, rest = divmod(n, largest)
            sizes = [largest] * m + [rest]
            labels = [
                (j, n ** (4 * j) * i)
                for j, size in enumerate(sizes)
                for i in range(1, size + 1)
            ]
            modulus = (factorial(n) + 1) ** (4 * m + 5)
            assert len(labels) == n
            assert 2 * n * max(x for _, x in labels) < modulus
            within = 0
            for (j, x), (k, y) in product(labels, repeat=2):
                assert gcd(modulus, x * y) == 1
                h = max(x, y) // gcd(x, y)
                if j == k:
                    assert h <= n
                    within += 1
                else:
                    assert h >= n**3
                pairs += 1
            assert within == m * largest**2 + (n - m * largest) ** 2
            tests += 1
    return tests, pairs


if __name__ == "__main__":
    print("Witnessed pairs, nonunit cancellations, merged classes", *orders())
    print("Normalizations and noncoprime scales", *normalizations())
    print("Extremal partitions and label pairs", *sharpness())
