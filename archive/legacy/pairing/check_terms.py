"""Finite checks for the scaling, matched divisors, and prime counts."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm


def scales():
    total = 0
    for X, Y in [(5, 3), (3, 2), (7, 1)]:
        Q = pow(X, -1, Y)
        P = (X * Q - 1) // Y
        for v in [Fraction(-1, 7), Fraction(1, 5), Fraction(3)]:
            for a, b, c in product(range(-5, 6), range(-4, 5), range(1, 6)):
                z, mod = divmod(-a * X - b * Y, c)
                if a * b == 0 or mod or z <= 0:
                    continue
                ratios = set()
                for J in [6 * c, -c]:
                    nx, ny = P * J + X, Q * J + Y
                    nz = Fraction(-a * nx - b * ny, c)
                    t = (nx + v * J / X) / X
                    ex, ey, ez = X * t - nx, Y * t - ny, z * t - nz
                    assert ex * X == J * v
                    assert ey * X == J * (Fraction(Y, X) * v - 1)
                    assert ez * c == -a * ex - b * ey
                    ratios.add((ex / J, ey / J, ez / J))
                    total += 1
                assert len(ratios) == 1
    return total


def divisors():
    total = strict = 0
    for r, d, e in product(range(1, 20), range(1, 41), range(1, 41)):
        W = max(r * d**2, r * e**2)
        R = lcm(r * d, r * e)
        assert R * gcd(d, e) == r * d * e
        assert R <= r * d * e <= W
        total += 1
        strict += R < r * d * e < W
    return total, strict


def collisions():
    primes = [2, 3, 5, 7, 11, 13, 17]
    total = exact = 0
    for q in primes:
        for s in range(1, 20):
            weights = [
                (a, b, (a + 3 * b) % s + 1) for a in range(-9, 11) for b in range(1, 7)
            ]
            count = Counter()
            available = 0
            for a, b, w in weights:
                if a * b % q:
                    count[a * pow(b, -1, q) % q] += w
                    available += w
            mass = sum(w for a, b, w in weights)
            direct = sum(
                u * v
                for (a, b, u), (c, d, v) in product(weights, repeat=2)
                if a * b * c * d % q and (a * d - b * c) % q == 0
            )
            assert sum(n * n for n in count.values()) == direct
            assert q * direct >= available**2 >= mass**2 - 2 * mass * (mass - available)
            total += 1
    for d in range(1, 300):
        count = sum(d % q == 0 for q in primes)
        for j in range(1, 5):
            assert count**j == sum(
                d % lcm(*choices) == 0 for choices in product(primes, repeat=j)
            )
            exact += 1
    return total, exact


if __name__ == "__main__":
    print("scaled errors", scales())
    print("shared divisors, strict inequalities", *divisors())
    print("weighted collisions and prime moments", *collisions())
