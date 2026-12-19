"""Finite checks for the spatial Pinsker argument."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def lattice():
    """Tile transversal, scaled bins, residues and carries."""
    transversals = bins = carries = 0
    for n, d in product(range(2, 14), (1, 2, 3, 4, 5, 6, 10, 21)):
        if gcd(n, d) != 1:
            continue
        representatives = [k * d % n for k in range(n)]
        assert sorted(representatives) == list(range(n))
        for a in range(-n * d, n * d + 1):
            i = representatives.index(a % n)
            assert F(a, d) - i == n * F((a - i * d) // n, d)
            transversals += 1
        for m in (1, 3, 8):
            seen = set()
            # e=d.  The tile is translated by i before the (1) rescaling.
            for i, cell, r in product(range(n), range(m), range(d)):
                s = F(i) + F(2 * cell + 1, 2 * m)
                t = s / n
                new_cell = int(t * n * m)
                assert new_cell == i * m + cell
                new_r = (r + i) * pow(n, -1, d) % d
                assert (n * new_r - i) % d == r
                seen.add((new_cell, new_r))
                bins += 1
            assert len(seen) == n * m * d
        for j, a in product(range(n), range(-2 * n, 2 * n + 1)):
            r = (d * j) % n
            z = d * j + a * n
            assert z % n == r
            assert (z - r) // n == a + (d * j) // n
            carries += 1
    return transversals, bins, carries


def entropy_score(counts):
    """Return exp(N H) as a rational for integer multiplicities summing to N."""
    n = sum(counts.values())
    return F(n**n, prod(c**c for c in counts.values() if c))


def replicas():
    comparisons = strict = 0
    for u in ((1, 1, 1), (1, 2, 1)):
        for d, k in product((2, 3), (2, 3)):
            for w in product(range(d + 1), repeat=3):
                latent, joint, one, reps, first = (Counter() for _ in range(5))
                for i, weight in enumerate(u):
                    for bits in product((0, 1), repeat=k):
                        mass = weight * prod(w[i] if b else d - w[i] for b in bits)
                        latent[i] += mass
                        joint[i, bits] += mass
                        one[i, bits[0]] += mass
                        reps[bits] += mass
                        first[bits[0]] += mass
                h = entropy_score(latent)
                left = h * entropy_score(reps) / entropy_score(joint)
                right = h * entropy_score(first) / entropy_score(one)
                assert 1 <= left <= right**k
                comparisons += 1
                strict += left < right**k
    return comparisons, strict


def weights():
    tests = points = 0
    for primes in ((2, 3), (2, 3, 5, 7), (5, 7, 11, 13)):
        n = prod(primes)
        for w in ((1,) * len(primes), tuple(n // p for p in primes)):
            z = [
                sum(p * c for p, c in zip(primes, w, strict=True) if a % p == 0)
                for a in range(n)
            ]
            assert sum(z) == n * sum(w)
            variance = sum((p - 1) * c**2 for p, c in zip(primes, w, strict=True))

            assert sum((v - sum(w)) ** 2 for v in z) == n * variance
            points += n
            tests += 1
    return tests, points


def replacement():
    comparisons = exact = 0
    for n in range(6):
        # Each letter designates C or R and its exponential weight in thirds.
        for letters in product(range(8), repeat=n):
            total = F(prod(r % 4 for r in letters), 3**n)
            c = [r for r in letters if r < 4]
            approx = F(prod(c), 3 ** len(c)) - F(
                sum(7 - r for r in letters if r >= 4), 3
            )
            assert abs(total - approx) <= n * (n - 1)
            comparisons += 1
            exact += total == approx
    return comparisons, exact


if __name__ == "__main__":
    assert __debug__
    for test in (lattice, replicas, weights, replacement):
        print(test.__name__, *test())
