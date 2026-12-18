"""Finite residue checks for shifted-diagonal/tail and windows."""

from collections import Counter
from fractions import Fraction
from math import gcd


def local_laws():
    high = low = sums = 0
    for p, e in ((2, 4), (3, 3), (5, 2), (7, 2), (11, 1)):
        q = p**e
        primitive = [(a, b) for a in range(q) for b in range(q) if gcd(a, b, p) == 1]
        for i in range(e):
            m = p**i
            for n in range(q):
                g = gcd(m, n)
                hist = Counter((m * a + n * b) % q for a, b in primitive)
                for j in range(q):
                    h = g * (p - (j % (p * g) == 0)) if j % g == 0 else 0
                    assert p * hist[j] == q * h
                    high += 1
                for b in range(q):
                    r = gcd(b, m)
                    hist = Counter(
                        (m * a + n * b) % q for a in range(q) if gcd(a, b, p) == 1
                    )
                    for j in range(q):
                        support = (j - n * b) % m == 0 and gcd(j, b, q) == r
                        assert hist[j] <= (m if support else 0)
                        unit = b % p != 0 or (j - n * b) % (m * p) != 0
                        assert hist[j] == (m if support and unit else 0)
                        low += 1
        for v in range(10):
            assert (1 - Fraction(1, p)) * sum(
                Fraction(1, p**i) for i in range(v)
            ) + Fraction(1, p**v) == 1
            sums += 1
    print("High-prime cells", high)
    print("Low-prime cells", low)
    print("Local sums", sums)


def windows():
    ncell = ncenter = weights = 0
    for q in range(1, 26):
        for r in range(q):
            if gcd(q, r) != 1:
                continue
            a = (-pow(r, -1, q)) % q
            j = 3 * q + r
            for m in range(1, 21):
                hist = Counter()
                for n in range(-m, 1):
                    k = m * j + n * q
                    g = gcd(m, n)
                    assert g == gcd(m, (k - m * r) // q) and k % g == 0
                    hist[k % (m * q)] += 1 if n in (-m, 0) else 2
                    h = m * ((a * j + 1) // q) + n * a
                    assert gcd(h, k) == g
                    ncenter += 1
                    for t in (Fraction(0), Fraction(1, 3), Fraction(1)):
                        z = j - q * t
                        theta = Fraction(a, q) + 1 / (q * z)
                        assert k * theta == h + (m * t + n) / z
                        ncell += 1
                assert len(hist) == m
                for k in range((m * r) % q, m * q, q):
                    assert hist[k] == 2
                    weights += 1
    print("Time identities", ncell)
    print("Common divisors", ncenter)
    print("Residue weights", weights)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    local_laws()
    windows()
