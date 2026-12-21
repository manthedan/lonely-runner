"""Finite diagnostics for phase digits. Run with python3 -IB check.py."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod


def edge():
    """Many labels use local independent linear coordinates in groups."""
    comparisons = forced = 0
    for field in (2, 3, 5, 7):
        for dim in (2, 3):
            n = 2 * dim + 1
            # Locations are observed by rows of a unit upper triangular matrix.
            points = list(product(range(field), repeat=dim))
            digits = [
                tuple(
                    sum((k - j + 1) * x[k] for k in range(j, dim)) % field
                    for j in range(dim)
                )
                for x in points
            ]
            assert len(set(digits)) == len(points)
            for j in range(dim):
                for mask in range(1 << n):
                    keep = [k for k in range(dim) if k != j and mask >> k & 1]
                    count = Counter(
                        y[j] for y in digits if all(y[k] == k % field for k in keep)
                    )
                    assert len(count) == field
                    assert sum(count.values()) == field * count[j % field]
                    comparisons += 1
                    if len(keep) == dim - 1:
                        assert set(count.values()) == {1}
                        forced += 1
    assert forced > 0
    print("subset edges, edges retaining other users", comparisons, forced)


def pullback():
    """An index-ell restriction, then two independent enlargements."""
    rows = collisions = congruences = 0
    for p, q, v, ell, k, h in (
        (7, 11, 13, 5, 17, 19),
        (5, 7, 11, 5, 7, 11),
        (11, 7, 13, 13, 5, 11),
        (13, 17, 19, 11, 13, 23),
    ):
        for r in (0, 1, 2):
            # H = {(x,y) : x+ry = 0 mod ell}. Its basis is (ell,0),(-r,1).
            # Target lattices are (q/p)H_q and (v/p)H_v. Enlarge by
            # dividing first basis vector by k for H_q, second by h for H_v.
            for m in (1, 2, 3):
                for a, b in product(range(-3, 4), (-h, -2, -1, 0, 1, 2, h)):
                    if (a, b) == (0, 0):
                        continue
                    # m d = (ka/ell, rka/ell+b), integral on H_q.
                    dx, dy = Fraction(k * a, ell), Fraction(r * k * a, ell) + b
                    tq = Fraction(p, q)
                    assert (dx * tq * Fraction(q * ell, p * k)) == a
                    assert (dy * tq - r * dx * tq) * Fraction(q, p) == b
                    rows += 1
                    # Split d itself into low coordinates and one local digit.
                    digit = k * a * pow(m, -1, ell) % ell
                    low_x = (k * a - digit * m) // ell
                    low_y = low_x * r + b
                    assert dx / m == Fraction(digit, ell) + Fraction(low_x, m)
                    assert dy / m == Fraction(digit * r, ell) + Fraction(low_y, m)
                    for x, y in product(range(-2, 3), repeat=2):
                        lhs = k * a * (x + r * y) + ell * b * y
                        rhs = m * digit * ((x + r * y) % ell)
                        rhs += ell * ((low_x * x + low_y * y) % m)
                        assert (lhs - rhs) % (ell * m) == 0
                        congruences += 1
                    # The same pullback occurs at v iff the second
                    # enlarged basis vector pairs integrally with m d.
                    if b % h:
                        continue
                    tv = Fraction(p, v)
                    assert (dx * tv * Fraction(v * ell, p)).denominator == 1
                    assert ((dy - r * dx) * tv * Fraction(v, p * h)).denominator == 1
                    wx, wy = dx * tq / v, dy * tq / v
                    assert (wx, wy) == (dx * tv / q, dy * tv / q)
                    # Compare with the common superlattice.
                    assert (wx * Fraction(q * v * ell, p * k)).denominator == 1
                    assert ((wy - r * wx) * Fraction(q * v, p * h)).denominator == 1
                    collisions += 1
    assert 0 < collisions < rows
    print("dual rows, digit tests, collisions", rows, congruences, collisions)


def moments():
    # Sum |Fourier|^2 symbolically over all powers of an ell-th root.
    tests = 0
    for ell in (2, 3, 5, 7):
        for weights in product(range(3), repeat=ell):
            if not any(weights):
                continue
            for twist in (1, -1):
                values = [weight * twist**j for j, weight in enumerate(weights)]
                powers = [0] * ell
                for i, a in enumerate(values):
                    for j, b in enumerate(values):
                        if i == j:
                            powers[0] += ell * a * b
                        else:
                            assert len({k * (i - j) % ell for k in range(ell)}) == ell
                            for k in range(ell):
                                powers[k] += a * b
                assert len(set(powers[1:])) == 1
                assert powers[0] - powers[1] == ell * sum(v**2 for v in values)
                assert powers[0] - powers[1] <= ell * max(weights) * sum(weights)
                tests += 1
    print("conditional Parseval", tests)


def agreements():
    tests = 0
    for primes in ((2, 3, 5), (5, 7, 11), (3, 5, 7, 11), (5, 7, 11, 13)):
        modulus = prod(primes)
        law = Counter(sum(value % p == 0 for p in primes) for value in range(modulus))
        mean = sum(Fraction(1, p) for p in primes)
        var = sum(Fraction(p - 1, p * p) for p in primes)
        assert sum(a * b for a, b in law.items()) == modulus * mean
        assert sum(a * a * b for a, b in law.items()) == modulus * (mean * mean + var)
        assert sum((a / mean - 1) ** 2 * b for a, b in law.items()) <= modulus / mean
        for cutoff in range(len(primes) + 1):
            tail = sum(n for a, n in law.items() if a >= cutoff)
            mass = sum(a * n for a, n in law.items() if a >= cutoff)
            assert mass**2 <= tail * modulus * (mean * mean + var)
        tests += modulus
    print("agreement samples", tests)


if __name__ == "__main__":
    edge()
    pullback()
    moments()
    agreements()
