"""Finite tests of the displacement and divisor arguments."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt


def divisors(n):
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            yield d
            if d * d != n:
                yield n // d


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def residuals():
    split = unsplit = 0
    for f in range(8, 4001):
        ds = sorted(divisors(f))
        for r in range(2, 11):
            if r**3 > f:
                continue
            if any(r <= d and r <= f // d for d in ds):
                split += 1
                continue
            ps = [p for p in ds if prime(p) and f // p < r]
            assert len(ps) == 1
            unsplit += 1
    return split, unsplit


def survival():
    windows = projected = 0
    for size in (50, 101, 503, 2000):
        for cut, top in product((1, 2, 5, 7), (11, 17, 37)):
            block = [p for p in range(cut + 1, top + 1) if prime(p)]
            counts = []
            for n in range(1, size + 1):
                ps = [p for p in block if n % p == 0]
                counts.append(len(ps))
                if len(ps) >= 2:
                    for d in divisors(n):
                        if d <= cut:
                            assert (n // d) % (ps[0] * ps[1]) == 0
                            projected += 1
            mean = Fraction(sum(counts), size)
            harmonic = sum(Fraction(1, p) for p in block)
            fact = Fraction(sum(a * (a - 1) for a in counts), size)
            assert 0 <= harmonic - mean <= Fraction(len(block), size)
            assert fact <= harmonic**2
            windows += 1
    return windows, projected


def normals():
    tests = 0
    for z, y, x in combinations(range(1, 19), 3):
        g, common = gcd(x, y), gcd(x, y, z)
        u, X, Y, Z = g // common, x // g, y // g, z // common
        for l, m, n in product(range(-2, 3), repeat=3):
            w = y * n - z * m, z * l - x * n, x * m - y * l
            if 0 in w:
                continue
            content = gcd(*w)
            a, b, c = (v // content for v in w)
            d = gcd(w[0] // gcd(y, z), w[1] // gcd(z, x), w[2] // g)
            assert content == d * common
            assert c % u == 0
            f = c // u
            assert d * f == X * m - Y * l
            assert a * X + b * Y + f * Z == 0
            assert gcd(X, f) * gcd(X, Z) % gcd(X, b) == 0
            tests += 1
    return tests


if __name__ == "__main__":
    print("Factor splits and exceptional primes", residuals())
    print("Prime blocks and surviving pairs", survival())
    print("Normalizations", normals())
