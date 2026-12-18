"""Finite checks for the short-grid upper bound."""

from collections import Counter
from fractions import Fraction as F
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def valuation(v, p, exponent):
    if not v:
        return exponent
    e = 0
    while v % p == 0 and e < exponent:
        v //= p
        e += 1
    return e


def densities():
    cases = 0
    for p, exponent in ((2, 4), (3, 3), (5, 2), (7, 2)):
        modulus = p**exponent
        # Uniform primitive pair times p^min(e,valuation(ell)).
        vectors = [
            u for u in range(modulus) for v in range(modulus) if gcd(p, u, v) == 1
        ]
        for e in range(exponent):
            counts = Counter(
                u * p ** min(e, valuation(ell, p, exponent)) % modulus
                for u in vectors
                for ell in range(modulus)
            )
            for a in range(modulus):
                j = valuation(a, p, exponent)
                m = min(e, j)
                density = m * F(p - 1, p + 1) + (
                    F(p, p + 1) if j != e else F(p * p, p * p - 1)
                )
                assert F(counts[a], len(vectors)) == density
                assert density <= (
                    (1 - F(1, p * p)) ** -2 * (1 - F(1, p)) ** (j > 0) * (m + 1)
                )
                cases += 1
    print("Local residue densities", cases)


def shells():
    cases = 0
    for a in range(1, 61):
        units = {u for u in range(a) if gcd(u, a) == 1}
        for k in range(1, 11):
            for j in range(65):
                # Center j/3+1/12 avoids integral endpoints.
                center = 4 * j + 1
                lo = (center - 6 * a * k) // 12
                hi = (center + 6 * a * k) // 12
                targets = Counter(d % a for d in range(lo + 1, hi + 1) if d)
                for u in units:
                    assert targets[u] == k - int(a == 1 and center < 6 * k)
                cases += 1
    print("Determinant intervals", cases)


def matrix():
    cases = 0
    for a in range(2, 13):
        units = [v for v in range(a) if gcd(a, v) == 1]
        for d in range(a):
            counts = Counter()
            for x in units:
                for n in units:
                    for y in range(a):
                        b = ((n * y - 1) * pow(x, -1, a)) % a
                        for ell in range(a):
                            j = (d * y - ell * x) % a
                            r = (d * b - ell * n) % a
                            assert (j * n - x * r - d) % a == 0
                            if not r:
                                counts[j] += 1
            for j in units:
                assert counts[j] == (a * len(units) if d in units else 0)
                cases += 1
    print("Tilted congruence classes", cases)


if __name__ == "__main__":
    densities()
    matrix()
    shells()
