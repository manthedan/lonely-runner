"""Exact checks supporting Scalar observations of a conditional phase."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def overlap():
    """Shifted dual sums at n*n0. Use the supremum norm."""
    periods = (10007, 10009)
    primes = (3, 5, 7, 11, 13)
    low = 2
    divisors = [
        n for k in range(6) for s in combinations(primes, k) if (n := prod(s)) <= 35
    ]
    normalizer = prod(1 + F(1, p) for p in primes)
    assert min(periods) > 2 * max(divisors) ** 2 * low
    points = set()
    for denominator in divisors:
        for offsets in product((-1, 0, 2, 9), repeat=2):
            points.add(
                tuple(
                    F((a * 3 + t) * length, denominator * low)
                    for a, t, length in zip(offsets, (1, 2), periods)
                )
            )
    records = principal = other = shared = empty = 0
    for point in sorted(points):
        for delta in product((F(-1, 4), F(1, 3), F(5, 3)), repeat=2):
            shift = tuple(a + b for a, b in zip(point, delta))
            found = {}
            for n in divisors:
                trial = tuple(
                    round(x * (n * low) / period) * F(period, n * low)
                    for x, period in zip(shift, periods)
                )
                if all(abs(a - b) <= 1 for a, b in zip(trial, shift)):
                    found[n] = trial
            records += 1
            if not found:
                empty += 1
                continue
            assert set(found.values()) == {point}
            if 1 in found:
                principal += 1
                continue
            other += 1
            shared += len(found) > 1
            factor = next(p for p in primes if all(n % p == 0 for n in found))
            assert sum(F(1, n) for n in found) <= normalizer / (factor + 1)
    assert min(principal, other, shared, empty) > 0
    print(
        "Shifts, principal, nonprincipal, shared, empty",
        records,
        principal,
        other,
        shared,
        empty,
    )


def filters():
    """Check the congruences and their additive character sums exactly."""
    cases = sums = unshifted = 0
    for n in (3, 5, 7, 15, 21):
        k = 2 * n
        for a, b, x, y in product(range(2), range(2), range(n), range(n)):
            rows = [
                (s, t)
                for s, t in product(range(a, k, 2), range(b, k, 2))
                if (s + 2 * t) % n == 0
            ]
            assert len(rows) == n
            values = Counter((s * x + t * y) % k for s, t in rows)
            assert len(set(values.values())) == 1
            assert (len(values) == 1) == ((y - 2 * x) % n == 0)
            cases += 1
            sums += n
            unshifted += len(values) == 1
    print("Character tests, rows, constant", cases, sums, unshifted)


def collisions():
    """Compare mass of projected collisions to fibers carrying two atoms."""
    checked = exact = 0
    for p in (2, 3, 5, 7):
        atoms = list(product(range(p), repeat=2))
        for size in range(1, min(10, len(atoms)) + 1):
            support = [((a + b * b) % p, b) for a, b in atoms[:size]]
            for w in atoms[1:]:
                vals = [(w[0] * a + w[1] * b) % p for a, b in support]
                masses = list(range(1, len(support) + 1))
                measure = Counter()
                for image, mass in zip(vals, masses):
                    measure[image] += mass
                extra = sum(
                    masses[i] * masses[j]
                    for i, j in product(range(len(support)), repeat=2)
                    if i != j and vals[i] == vals[j]
                )
                assert sum(m * m for m in measure.values()) == extra + sum(
                    m * m for m in masses
                )
                assert (extra == 0) == (len(measure) == len(support))
                checked += 1
                exact += extra == 0
    print("Projection tests, preserved atoms", checked, exact)


def origins():
    """Project to the common extra residue even at repeated factors."""
    tests = equal = shared = 0
    for d, q, v in product((1, 2, 3, 4, 6), repeat=3):
        for j0, b in product(range(d), range(q)):
            for h, k in product(range(-4, 4), repeat=2):
                j, y = j0 + d * h, j0 + d * k
                new_j, new_y = b + q * h, b + q * k
                good = (y - j) % (d * v) == 0
                assert good == ((new_y - new_j) % (q * v) == 0)
                assert good == ((h - k) % v == 0)
                tests += 1
                equal += good
                shared += good and any(d % p == q % p == v % p == 0 for p in (2, 3))
    print("Residue comparisons, matches, common factors", tests, equal, shared)


if __name__ == "__main__":
    overlap()
    filters()
    collisions()
    origins()
