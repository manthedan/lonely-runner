"""Exact selected-root and variance identities on finite models."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import lcm, prod


def selected_root():
    primes = (2, 3, 5, 7)
    harmonic = sum(Fraction(1, p) for p in primes)
    models = tested = mixed = 0
    for divisors in permutations((1, 2, 3, 5, 6, 10), 3):
        # Root i has finite coordinate x / divisors[i].
        period = lcm(*divisors) * prod(primes)
        u = 0
        full, selected, intersections = Counter(), Counter(), Counter()
        for x in range(period):
            roots = [x // d for d in divisors if x % d == 0]
            if not roots:
                continue
            u += 1
            for p in primes:
                full[p] += any(y % p == 0 for y in roots)
                selected[p] += roots[0] % p == 0
                mixed += roots[0] % p != 0 and any(y % p == 0 for y in roots)
            for p, q in combinations(primes, 2):
                both = roots[0] % p == 0 and roots[0] % q == 0
                assert not both or any(y % (p * q) == 0 for y in roots)
                intersections[p, q] += both
                tested += 1
        for p in primes:
            assert selected[p] <= full[p]
            assert full[p] * p == u
        for p, q in combinations(primes, 2):
            assert intersections[p, q] * p * q <= u
        mass_bound = sum(Fraction(1, d) for d in divisors)
        loss = sum(full.values()) - sum(selected.values())
        assert (
            Fraction(loss, period) ** 2 <= Fraction(u, period) * mass_bound * harmonic
        )
        models += 1
    print("models", models, "intersection tests", tested, "trimmed cases", mixed)


def variance():
    tests = 0
    for n in range(2, 10):
        for row in range(1 << n):
            points = [int(row >> i & 1) for i in range(n)]
            total = sum(points)
            pairs = [
                sum(points[i] * points[(i + k) % n] for i in range(n))
                for k in range(1, n)
            ]
            for width in range(1, n + 1):
                squares = sum(
                    sum(points[(i + k) % n] for k in range(width)) ** 2
                    for i in range(n)
                )
                observed = n * squares - (width * total) ** 2
                diagonal = width * total * total
                rest = 2 * sum(
                    (width - k) * (total**2 - n * pairs[k - 1]) for k in range(1, width)
                )
                assert observed == width * total * n - diagonal - rest >= 0
                tests += 1
    print("variance identities", tests)


if __name__ == "__main__":
    selected_root()
    variance()
