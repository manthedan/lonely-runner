"""Finite consistency checks for paths.md and the exponent combination."""

from collections import Counter
from fractions import Fraction
from itertools import pairwise
from math import gcd, lcm
from random import Random


def divisors(n):
    return [d for d in range(1, n + 1) if not n % d]


def check_decompositions():
    # Arbitrary possible frequent divisors on the two endpoints.
    count = overlap = 0
    for x in range(1, 40):
        for y in range(1, 40):
            if gcd(x, y) > 1:
                continue
            for b in divisors(x):
                for c in divisors(y):
                    for b2 in divisors(y):
                        for c2 in divisors(x):
                            B, C = b, c
                            B2, C2 = b2 // gcd(c, b2), c2 // gcd(b, c2)
                            X, Y = x // (B * C2), y // (C * B2)
                            assert B * C2 == lcm(b, c2)
                            assert C * B2 == lcm(c, b2)
                            assert gcd(X, Y) == 1
                            assert not (x // b) % X and not (x // c2) % X
                            assert not (y // c) % Y and not (y // b2) % Y
                            count += 1
                            overlap += B2 != b2 or C2 != c2
    print(f"{count} edge decompositions including {overlap} overlaps")


def check_paths():
    rng = Random(4331)
    transitions = nonunits = 0
    for _ in range(5000):
        s = rng.randint(1, 200)
        d = rng.randint(1, 100)
        h = gcd(s, d)
        s0 = s // h
        units = [z for z in range(1, 20) if gcd(z, s0) == 1]
        u, t = 1, Fraction(1)
        B, C = B0, C0 = rng.choice(units), 1
        P = Z = 1
        cap = 1
        for _ in range(rng.randint(1, 9)):
            B2, C2, X, Y = [rng.choice(units) for _ in range(4)]
            x, y = B * C2 * X, C * B2 * Y
            if gcd(x, y) != 1:
                continue
            z = (x * u * pow(y, -1, s0)) % s0
            u2 = rng.choice([v for v in range(z, s, s0) if gcd(v, s) == 1])
            assert gcd(u, s) == gcd(u2, s) == 1
            t2 = t * Fraction(x, y)
            assert not (d * x * u - d * y * u2) % s
            assert gcd(d * x, d * y) == d
            cap *= gcd(X, P * Z) * gcd(Y, P * Z)
            P, Z = P * X, Z * Y
            assert gcd(P, Z) <= cap
            assert not (P * B0 * C2 - Z * C0 * B2 * u2) % s0
            assert P * B0 * C2 == Z * C0 * B2 * t2
            B, C, u, t = B2, C2, u2, t2
            transitions += 1
            nonunits += h > 1
    print(f"{transitions} path steps including {nonunits} modulus reductions")


def check_slope_spacing():
    count = 0
    for s in range(1, 38):
        for a in range(1, s + 1):
            if gcd(a, s) != 1:
                continue
            slopes = Counter(
                Fraction(x, y)
                for x in range(9, 33)
                for y in range(11, 28)
                if (x - a * y) % s == 0 and gcd(x, y) <= 5
            )
            values = sorted(slopes)
            assert all(b - a >= Fraction(s, 27**2) for a, b in pairwise(values))
            assert all(mult <= 5 for mult in slopes.values())
            count += sum(slopes.values())
    print(f"{count} lattice points in slope checks")


def check_exponents():
    count = 0
    for C in range(3, 90):
        for l0 in range(1, C // 3 + 1):
            for r in range(1, l0 + 8):
                p = 1
                a = p + max(0, r - l0)
                z = min(r, l0)
                n = (C + z) // (2 * z)
                assert n >= 2
                assert 2 * (n * a + min(n * r, C - n * r)) >= C - l0 + 4 * p
                count += 1
    print(f"{count} nearest-integer comparisons")


def check_shortcuts():
    small = doubled = 0
    for C in range(1, 70):
        for rho in range(1, C + 6):
            n = max(1, (C + rho) // (2 * rho))
            for a in range(1, rho + 1):
                # m >= n*a + min(n*rho,C-n*rho) at every fixed n.
                m = max(
                    i * a + min(i * rho, C - i * rho)
                    for i in (1, 2, n, (C + 2 * rho - 1) // (2 * rho))
                )
                assert 4 * a <= max(3 * m - C, 4 * (rho + m - C))
                if rho == a:
                    assert m >= C
                small += 1
            for l0 in range(C // 3 + 1, C + 1):
                z = min(l0, rho)
                nu = max(2, (C + z) // (2 * z))
                p = 1
                a = p + max(0, rho - l0)
                assert nu * a + min(nu * rho, C - nu * rho) >= C - 2 * l0 + 2 * p
                doubled += 1
    print(f"{small} path exponent and {doubled} short branch comparisons")


if __name__ == "__main__":
    check_decompositions()
    check_paths()
    check_slope_spacing()
    check_exponents()

    check_shortcuts()
