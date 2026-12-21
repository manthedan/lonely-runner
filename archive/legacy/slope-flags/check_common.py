"""Integer tests for horizontal valuations and divided relations."""

from itertools import product
from math import gcd
from random import Random


def valuation(n, p):
    assert n
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def valuations():
    rng = Random(123)
    tested = 0
    for prime in (2, 3, 5, 7, 13):
        for _ in range(35):
            lengths = [rng.randint(2, 8) for _ in range(3)]
            cutoff = rng.randint(2, 6)
            if max(lengths) <= cutoff:
                continue
            row = [prime ** rng.randint(0, 20) * rng.randint(1, 11) for _ in lengths]
            large = [i for i, side in enumerate(lengths) if side > cutoff]
            b = min(valuation(row[i], prime) for i in large)
            lower = set()
            for j in product(*(range(-s, s + 1) for s in lengths)):
                n = sum(x * y for x, y in zip(row, j))
                if not n:
                    continue
                a = valuation(n, prime)
                if a < b:
                    z = sum(row[i] * j[i] for i in range(3) if i not in large)
                    assert z and valuation(z, prime) == a
                    lower.add(a)
                tested += 1
            separated = []
            for a in sorted(lower):
                if not separated or prime ** (a - separated[-1]) > 6 * cutoff**3:
                    separated.append(a)
            assert len(separated) <= 3 - len(large)
    return tested


def coefficients():
    rng = Random(456)
    count = 0
    for _ in range(70000):
        a, c = rng.randint(2, 1000), rng.randint(1, 1000)
        if gcd(a, c) > 1:
            continue
        r = rng.randint(1, 100)
        g = gcd(r, rng.randint(1, 100))
        P = e = 1
        if r % 2 == 0:
            P = 2 ** rng.randint(0, 4)
        while True:
            E = rng.randint(1, 200)
            if gcd(E, r) == 1:
                break
        e = gcd(E, rng.randint(1, 200))
        s = (P * pow(c, -1, a)) % a + a * rng.randrange(r)
        t = (c * s - P) // a
        z = g * rng.randint(-3000, 3000)
        n = rng.randint(-500, 500)
        u = r * c * n - e * t * z
        v = e * s * z - r * a * n
        assert u % g == v % g == 0
        u //= g
        v //= g
        H = r * P * e // g
        assert H * z == u * r * a + v * r * c
        assert H * (E // e) * n == u * E * s + v * E * t
        count += 1
    return count


if __name__ == "__main__":
    print(
        f"horizontal {valuations():,} valuation tests {coefficients():,} divided coefficient identities"
    )
