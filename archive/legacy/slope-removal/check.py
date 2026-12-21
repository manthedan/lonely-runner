"""Finite identities for affine shifts, links and exchanges."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import gcd


def row(v, g):
    x, y = v
    a, b, c, d = g
    return x * a + y * c, x * b + y * d


def shear(g, k):
    a, b, c, d = g
    return a + b * k, b, c + d * k, d


def frames(p):
    for g in product(range(p), repeat=4):
        a, b, c, d = g
        if (a * d - b * c - 1) % p == 0:
            yield g


def direction(x, y, p):
    assert x % p or y % p
    return y * pow(x, -1, p) % p if x % p else p


def phases(stats):
    for p in (2, 3, 5, 7, 11):
        directions = Counter()
        annihilators = Counter()
        for g in frames(p):
            a, b, c, d = g
            directions[direction(-c, a, p), direction(d, -b, p)] += 1
            for k in ((1, 0), (0, 1), (1, 1), (1, -2)):
                annihilators[k] += (d * k[0] - b * k[1]) % p == 0
            for j in range(p):
                unit = p - 1
                # eta=p*3, translation j/p and b_0=unit.
                gp = shear(g, 3 * j)
                v = (j * unit * d, -j * unit * b)
                s, h = row(v, gp)
                assert (s - j * unit) % p == 0 and h % p == 0
                stats["phase"] += 1
        assert len(directions) == p * (p + 1)
        assert all(i != j and n == p - 1 for (i, j), n in directions.items())
        assert set(annihilators.values()) == {p * (p - 1)}
        stats["directions"] += len(directions)


def horizontal(stats):
    for p in (2, 3, 5):
        for j in (1, 2, 3):
            m = p**j
            for x, y in product(range(m), repeat=2):
                if x % p == y % p == 0:
                    continue
                # A preimage is k/m times the distinguished row (x,y).
                k = next(k for k in range(1, m + 1) if k * y % m == 0)
                assert k == m // gcd(m, y)
                assert (k == 1) == (y == 0)
                stats["horizontal"] += 1


def exchanges(stats):
    gp = (1, 2, 1, 3)
    gq = (3, 1, 2, 1)
    gl = (1, 1, -3, -2)
    for p, q, l in permutations((2, 3, 5, 7), 3):
        t = Fraction(q, p)
        # Check the entire membership table on coefficients w modulo pq.
        members = 0
        for w in product(range(p * q), repeat=2):
            x, y = row(w, gp)
            u, v = row(w, gq)
            # Direct transform of w/q with the initial shear at p
            # and the final shear at q.
            tests = (
                (Fraction(x - p * (p - 1) * y, q) * t, p),
                (Fraction(y, q), p),
                (Fraction(u, q) * t + (q - 1) * v, q),
                (Fraction(v, q), q),
            )
            good = all(z.denominator % prime for z, prime in tests)
            assert good == (x % p == 0 and v % q == 0)
            members += good
            stats["exchange"] += 1
        assert members == p * q

        for w in product(range(-8, 9), repeat=2):
            if gcd(*w) != 1:
                continue
            x, _ = row(w, gp)
            u, v = row(w, gq)
            m = next(
                j for j in range(1, p * q + 1) if j * x % p == 0 and j * v % q == 0
            )
            assert m == (1 if x % p == 0 else p) * (1 if v % q == 0 else q)
            # The new primitive has coefficient (m/q) w before dilation.
            z = Fraction(m, q) * t * row(w, gl)[0]
            assert (z.numerator % l == 0) == (row(w, gl)[0] % l == 0)
            stats["transport"] += 1
            if x % p == 0:
                # The original row itself survives into the new H_q.
                s = t * u + q * (q - 1) * v
                assert s.denominator % q and s.numerator % q == 0
                stats["survival"] += 1


if __name__ == "__main__":
    totals = Counter()
    phases(totals)
    horizontal(totals)
    exchanges(totals)
    print(dict(totals))
