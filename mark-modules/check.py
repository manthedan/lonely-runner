"""Exact finite checks for compact translation modules."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod
from random import Random


def check_measure():
    """Frequencies and displacements with possibly dependent marginals."""
    primes = [2, 3, 5, 7]
    modulus = prod(primes)
    units = [x for x in range(modulus) if gcd(x, modulus) == 1]
    pairs = changes = 0
    for x, d in product(range(modulus), repeat=2):
        z = x * d % modulus
        assert {p for p in primes if z % p == 0} == (
            {p for p in primes if x % p == 0} | {p for p in primes if d % p == 0}
        )
        pairs += 1
        for q in units:
            assert (
                (x * q % modulus) * (d * pow(q, -1, modulus) % modulus)
            ) % modulus == z
            changes += 1
    # Every unit slope gives a coupling with both marginals uniform.
    for q in units:
        support = Counter((x * q * x) % modulus for x in range(modulus))
        for p in primes:
            assert sum(n for z, n in support.items() if z % p == 0) * p == modulus
    print("Finite frequency products", pairs, changes, len(units))


def scalar(u, v):
    return sum(a * b for a, b in zip(u, v))


def check_trial(p, points, parts, rng):
    n = len(points)
    bessel = traces = changes = 0
    seed, target = rng.randrange(p), rng.randrange(p)
    u = [rng.randint(-7, 7) for _ in points]
    v = [rng.randint(-4, 4) for _ in points]

    def mark(a, t):
        return [p * ((x + a * y) % p == t) - 1 for x, y in points]

    def vector(a, d):
        return [x * y for x, y in zip(mark(a, seed), mark((a + d) % p, target))]

    def projected_square(w):
        return sum(Fraction(sum(w[i] for i in orb) ** 2, len(orb) * n) for orb in parts)

    def projected_vector(w):
        out = [None] * n
        for orb in parts:
            avg = Fraction(sum(w[i] for i in orb), len(orb))
            for i in orb:
                out[i] = avg
        return out

    for a in range(p):
        lhs = sum(scalar(u, vector(a, d)) ** 2 for d in range(1, p))
        rhs = n * (p - 1) * sum((z * h) ** 2 for z, h in zip(u, mark(a, seed)))
        assert lhs <= rhs
        bessel += 1
    for d in range(1, p):
        mass = projected_square(vector(0, d))
        for a in range(p):
            w = vector(a, d)
            proj = projected_vector(w)
            assert scalar(proj, proj) / n == mass == projected_square(w)
            traces += 1
        for q in range(1, p):
            uq = [u[x * p + q * y % p] for x, y in points]
            vq = [v[x * p + q * y % p] for x, y in points]

            def form(d, r, s):
                return sum(
                    scalar(r, vector(a, d)) * scalar(s, vector(a, d)) for a in range(p)
                )

            assert form(q * d % p, uq, vq) == form(d, u, v)
            changes += 1
    return bessel, traces, changes


def check_pairs():
    """Independent in pairs. A translation acts by changing the offset."""
    rng = Random(8719)
    trials = bessel = traces = changes = 0
    for p in [2, 3, 5, 7]:
        points = list(product(range(p), repeat=2))
        n = len(points)
        for a, b in product(range(p), repeat=2):
            if a == b:
                continue
            pairs = {((x + a * y) % p, (x + b * y) % p) for x, y in points}
            assert len(pairs) == n
            trials += 1
        # Translation orbits consist of each column y != 0, or a singleton.
        parts = [[i * p] for i in range(p)] + [
            [x * p + y for x in range(p)] for y in range(1, p)
        ]
        for _ in range(18):
            counts = check_trial(p, points, parts, rng)
            bessel += counts[0]
            traces += counts[1]
            changes += counts[2]
    print("Pair maps, Bessel, traces, dilation", trials, bessel, traces, changes)


if __name__ == "__main__":
    assert __debug__
    check_measure()
    check_pairs()
