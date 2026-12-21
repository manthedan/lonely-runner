"""Arithmetic checks for the small prime tags argument."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random


def covers():
    tests = ties = images = 0
    for e in range(1, 81):
        for q in range(1, 31):
            ms = [m for m in range(30, 90) if (q * m) % e == 0]
            if not ms:
                continue
            d = e // gcd(q, e)
            assert d <= 90 // len(ms)
            assert all(m % d == 0 for m in ms) and q * d % e == 0
            tests += len(ms)
        for p in (3, 5, 7, 11):
            if e % p == 0:
                continue
            for a in range(e):
                if gcd(e, a) > 1:
                    continue
                b = a * p % e
                assert b * pow(p, -1, e) % e == a and gcd(e, b) == 1
                assert Fraction(p * a, e) - Fraction(b, e) == (p * a) // e
                images += 1
    for q, r in product(range(2, 20), repeat=2):
        if q == r:
            continue
        den = 16 * q * r
        mass = 0
        for a, b in product(range(q), range(r)):
            center = a * r - b * q
            if not center:
                continue
            rad = 16 * (q + r)
            assert center % gcd(q, r) == 0
            for delta in (center, center - q * r, center + q * r):
                if delta % (q * r) == 0 or 16 * abs(delta) >= rad:
                    continue
                mass += min(32 * q, 32 * r, rad - 16 * abs(delta))
                ties += 1
        assert mass <= 4 * den
    print("Denominators", tests, images, ties)


def compress():
    # The coordinate representatives are rational, so use integers in denominator X.
    stats = Counter()
    for X, P, D in [(280, 7, 5), (441, 9, 7), (390, 6, 5), (300, 10, 3)]:
        Y = X // P
        T = Y // D
        W = defaultdict(list)
        for z, m in product(range(X // D), range(P, 2 * P)):
            I, u = divmod(m * z * D, X)
            w = T * u // X
            W[w].append((z, m, I, u))
        assert sum(len(L) for L in W.values()) == P * (X // D)
        for p in [p for p in (3, 5, 7, 11, 13) if D <= p <= 2 * D]:
            for w, L in W.items():
                crossings = Counter()
                for z, m, I, u in L:
                    if not m % p:
                        continue
                    stats["edges"] += 1
                    for j in range(p):
                        k = (m * j + I) % p
                        assert pow(m, -1, p) * (k - I) % p == j
                        diff = T * u - X * w
                        assert 0 <= diff < X
                        v = m * (z * D + X * j)
                        assert (T * v - (w + k * T) * X - diff) % (p * T * X) == 0
                        y = (v * Y // (p * X)) % Y
                        crossings[y, k] += 1
                        stats["images"] += 1
                by_y = Counter()
                for (y, k), count in crossings.items():
                    assert count <= len(L)
                    by_y[y] += 1
                assert all(v <= 2 for v in by_y.values())
                stats["loads"] += len(crossings)
    print("Branches", *stats.values())


def levels():
    rng = Random(17)
    clipping = means = 0
    for p in (3, 5, 7, 11):
        for _ in range(80):
            F = [rng.randrange(-100, 101) for _ in range(p - 1)]
            F.append(-sum(F))
            bound = rng.randrange(1, 90)
            kept = [v if abs(v) <= bound else 0 for v in F]
            G = [p * v - sum(kept) for v in kept]

            assert sum(G) == 0 and max(map(abs, G)) <= 2 * p * bound
            err = sum(abs(p * v - w) for v, w in zip(F, G))
            assert err <= 2 * p * sum(abs(v) for v in F if abs(v) > bound)
            for m, I in product(range(1, p), range(p)):
                H = [G[(m * j + I) % p] for j in range(p)]
                assert sum(H) == 0
                a = [rng.randrange(-10, 11) for _ in range(p)]
                assert sum((p * x - sum(a)) * w for x, w in zip(a, H)) == p * sum(
                    x * w for x, w in zip(a, H)
                )
                clipping += 1
        # Check the exact square form in frequencies by the character-table orthogonality identity.
        for N in range(1, 60):
            v = [k for k in range(1, N + 1) if k % p]
            c = {k: rng.randrange(-10, 11) for k in v}
            square = p * sum(sum(c[k] for k in v if k % p == j) ** 2 for j in range(p))
            integral = p * sum(
                c[i] * c[j] for i, j in product(v, repeat=2) if (i - j) % p == 0
            )
            assert square == integral
            means += 1
    print("Clipping", clipping, means)


if __name__ == "__main__":
    covers()
    compress()
    levels()
