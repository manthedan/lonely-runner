"""Finite tests for mean dual and original lattice counts."""

from fractions import Fraction
from itertools import combinations, product
from math import prod


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def conjugate_checks():
    lines = 0
    checks = 0
    for primes, r in (((2, 3), 2), ((2, 5), 2), ((2, 3), 3)):
        m = prod(primes)

        def directions(p, r=r):
            return [
                v
                for v in product(range(p), repeat=r)
                if any(v) and next(x for x in v if x) == 1
            ]

        rows = list(product(range(m), repeat=r))
        for x, y in product(*(directions(p) for p in primes)):
            for i, j in product(range(2), repeat=2):
                target = primes[0] ** i * primes[1] ** j
                # Integrality of w/p on p Z^r + Z x amounts to w x =0 mod p.
                count = sum(
                    (not i or dot(w, x) % primes[0] == 0)
                    and (not j or dot(w, y) % primes[1] == 0)
                    for w in rows
                )
                assert count * target == len(rows)
                checks += 1
            lines += 1
    print("Line pairs, simultaneous return counts", lines, checks)


def cyclic_checks():
    """Finite Poisson by recording the coefficients of p-th roots."""
    tests = 0
    shifts = 0
    for p in (2, 3, 5, 7, 11):
        space = list(product(range(p), repeat=2))
        for a, b in [(0, 1)] + [(1, i) for i in range(p)]:
            lattice = [(j * a % p, j * b % p) for j in range(p)]
            dual = [w for w in space if (w[0] * a + w[1] * b) % p == 0]
            assert len(dual) * len(lattice) == len(space)
            fs = [u * u + u * v - 3 * v + 1 for u, v in space]
            for x in space:
                left = sum(
                    f
                    for f, y in zip(fs, space)
                    if ((y[0] - x[0]) % p, (y[1] - x[1]) % p) in lattice
                )
                coeff = [0] * p
                for w in dual:
                    for y, f in zip(space, fs):
                        coeff[(w[0] * (y[0] - x[0]) + w[1] * (y[1] - x[1])) % p] += f
                coeff[0] -= left * len(dual)
                assert min(coeff) == max(coeff)
                shifts += 1
            tests += 1
    print("Finite Poisson lattices, shifted tests", tests, shifts)


def projections():
    # Real normalization for covariance changes and successive projections.
    tests = 0
    chains = 0
    primes = (2, 3, 5, 7, 11)
    for choices in product(range(3), repeat=len(primes)):
        for k in range(1, len(primes) + 1):
            for subset in combinations(range(len(primes)), k):
                d = prod(primes[i] for i in subset)
                a = (
                    sum(
                        choices[i]
                        * (d // primes[i])
                        * pow(d // primes[i], -1, primes[i])
                        for i in subset
                    )
                    % d
                )
                for x, y in product(range(-3, 4), repeat=2):
                    if (x + a * y) % d:
                        continue
                    assert all(
                        x % primes[i] == (-choices[i] * y) % primes[i] for i in subset
                    )
                    hidden = 2 * x - 3 * y
                    q = Fraction(hidden, d)
                    covariance = Fraction(7, d * d)
                    assert q * q / covariance == Fraction(hidden * hidden, 7)
                    tests += 1
                chains += 1
    print("Projection arrays, covariance identities", chains, tests)


if __name__ == "__main__":
    conjugate_checks()
    cyclic_checks()
    projections()
