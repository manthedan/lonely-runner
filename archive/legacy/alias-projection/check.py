"""Exact finite checks for integral projections and prime dilations."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")

counts = Counter()


def check_translations():
    """Expanding CRT representatives agrees with every recentering in (5)."""
    for i, j, k in product(range(4), range(3), range(2)):
        powers = (2**i, 3**j, 5**k)
        b = prod(powers)
        representatives = [
            sum(r * (b // n) for r, n in zip(values, powers))
            for values in product(*(range(n) for n in powers))
        ]
        for a in range(1, 14):
            if gcd(a, b) != 1:
                continue
            expected = Counter((5 * a - 7 * a * h) % (7 * b) for h in range(b))
            for shift in range(-3, 4):
                actual = Counter(
                    (5 * a - 7 * a * (h + shift)) % (7 * b) for h in representatives
                )
                assert actual == expected
                counts["recenterings"] += 1


def check_leakage():
    """Project coordinates in a model of the prime translations."""
    states = list(product(range(-2, 3), repeat=3))
    for seed in range(1, 7):
        f = {e: (seed + e[0] * e[2] - seed * e[1] ** 2) % 13 - 6 for e in states}
        boundary = [
            sum(v * v for e, v in f.items() if max(e) <= 0 and e[i] == 0)
            for i in range(3)
        ]
        for coefficients in product(range(-2, 3), repeat=3):
            commutator = defaultdict(int)
            for e, v in f.items():
                for i, a in enumerate(coefficients):
                    u = tuple(k + int(i == j) for j, k in enumerate(e))
                    assert max(e) <= 0 or max(u) > 0
                    commutator[u] += (int(max(e) <= 0) - int(max(u) <= 0)) * v * a
            actual = sum(v * v for v in commutator.values())
            assert actual == sum(a * a * n for a, n in zip(coefficients, boundary))
            counts["leakages"] += 1


def check_cutoff():
    """Test the integral-frequency rule and binomial truncation in (8)."""
    p0 = 7
    primes = (7, 11, 13, 17, 19)
    for m in (2, 3, 4):
        for exponents in product(range(-4, 4), repeat=len(primes)):
            if sum(exponents) != -m:
                continue
            q = prod(Fraction(p) ** j for p, j in zip(primes, exponents))
            frequency = prod(Fraction(p, p0) ** (-j) for p, j in zip(primes, exponents))
            assert q * frequency * p0**m == 1
            if Fraction(1, p0) <= frequency <= p0:
                assert q**2 * p0**m <= 1 <= q**2 * p0 ** (3 * m)
                counts["retained frequencies"] += 1
            counts["frequencies"] += 1

    for m in range(2, 11):
        coefficients = [Fraction(1)]
        for n in range(1, 25):
            c = coefficients[-1] * Fraction(m + 2 * n - 2, 2 * n)
            assert 0 < c <= (1 + n) ** m
            coefficients.append(c)
            counts["binomial coefficients"] += 1
        for x in (Fraction(j, 50) for j in range(50)):
            s = sum(c * x**k for k, c in enumerate(coefficients))
            assert s**2 * (1 - x) ** m <= 1
            counts["lower truncations"] += 1


if __name__ == "__main__":
    check_translations()
    check_leakage()
    check_cutoff()
    for label, n in sorted(counts.items()):
        print(label, n)
