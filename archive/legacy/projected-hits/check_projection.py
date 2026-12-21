"""Finite tests for the coefficient and lift identities in the projection proof."""

from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd


def verify_label(speed, modulus):
    shared = gcd(speed, modulus)
    a = speed // shared
    d = modulus // shared
    counts = {}
    for m in range(a):
        rows = [(j, (m + a * j) // d) for j in range(modulus) if (m + a * j) % d == 0]
        assert len(rows) == shared
        residue = (m * pow(d, -1, a)) % a
        assert sorted(n % speed for _, n in rows) == list(range(residue, speed, a))
        reduced = Fraction(m, a)
        for j, n in rows:
            assert (reduced.numerator + reduced.denominator * j) % d == 0
            assert Fraction(n, speed) == (reduced + j) / modulus
        histogram = Counter(gcd(n, speed) for _, n in rows)
        assert counts.setdefault(gcd(m, a), histogram) == histogram
    return a


def verify_election(speeds, modulus):
    # Elect at the original centers, project, and group by the new denominator.
    winners = {}
    for v in sorted(speeds):
        for n in range(v):
            winners.setdefault(Fraction(n, v), (v, n))
    centers = defaultdict(Counter)
    for point, (v, n) in winners.items():
        z = (modulus * point) % 1
        centers[z][v, gcd(v, n)] += 1
    keys = {}
    for z, weights in centers.items():
        assert keys.setdefault(z.denominator, weights) == weights
        by_d = Counter()
        for (v, _), weight in weights.items():
            d = modulus // gcd(v, modulus)
            by_d[d] += weight
        assert all(d * count <= modulus for d, count in by_d.items())
    for q in keys:
        assert all(Fraction(m, q) in centers for m in range(q) if gcd(m, q) == 1)
    return len(centers)


def main():
    tests = sum(verify_label(v, g) for g in range(1, 61) for v in range(1, 81))
    print("Projected numerator classes", tests)
    sets = [[v for v in range(1, 11) if mask >> (v - 1) & 1] for mask in range(1, 1024)]
    sets.extend([list(range(1, 61)), [12, 20, 24, 30, 40, 45, 60, 72, 105, 120]])
    checks = sum(
        verify_election(s, g)
        for s in sets
        for g in [1, 2, 3, 4, 5, 6, 8, 12, 15, 30, 60, 84]
    )
    print("Projected centers after election", checks)


if __name__ == "__main__":
    main()
