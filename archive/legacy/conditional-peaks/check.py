"""Finite checks for rational assignments without a minimum width."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def narrow():
    tests = tuples = crossing = nonprimitive = 0
    for Y, M, q, R in product((7, 13, 24), (1, 3, 5), range(1, 10), (2, 7, 17)):
        X = Y * M
        for s, m in product(range(Y), range(M, 2 * M)):
            # Image-bin center s/Y, inverse branch j, narrow arc radius 1/(R X).
            direct = Counter()
            reduced = Counter()
            bound = q * (M * R + 2 * m)
            for j in range(m):
                for a in range(-2, q + 3):
                    z = q * (s + Y * j) - a * Y * m
                    if abs(z) * 2 * M * R > bound:
                        continue
                    n = m * a - q * j
                    assert abs(q * s - Y * n) * 2 * M * R <= bound
                    direct[j, n, a % q] += 1
                    # Endpoints in units 1/(2 R X q m).
                    b = 2 * R * M * q * (s + Y * j)
                    w = R * M * q
                    c = a * 2 * R * X * m
                    r = 2 * m * q
                    overlap = min(b + w, c + r) - max(b - w, c - r)
                    assert 0 <= overlap <= 2 * r
                    tuples += 1
                    crossing += a < 0 or a >= q
                    nonprimitive += gcd(a, q) > 1
            for n in range(-3, q + 4):
                if abs(q * s - Y * n) * 2 * M * R > bound:
                    continue
                solutions = [j for j in range(m) if (q * j + n) % m == 0]
                assert len(solutions) == (gcd(m, q) if n % gcd(m, q) == 0 else 0)
                for j in solutions:
                    reduced[j, n, ((q * j + n) // m) % q] += 1
            assert direct == reduced
            tests += 1
    print("Branches", tests, tuples, crossing, nonprimitive)


def wide():
    high = coarse = 0
    for X in range(5, 25):
        for q in range(X, 61):
            for j in range(X):
                count = 0
                for a in range(q):
                    res = (a * X - q * j) % (q * X)
                    count += min(res, q * X - res) <= 2 * q
                assert X * count <= 5 * q
                high += 1
        for q in range(1, X):
            for M in range(1, 10):
                assert sum(gcd(m, q) for m in range(M, 2 * M + 1)) <= 2 * M * sum(
                    q % j == 0 for j in range(1, q + 1)
                )
                coarse += 1
    print("Denominators", high, coarse)


def rescaling():
    tests = 0
    for N, h, M, q, U in product(
        (13, 43), (1, 2, 4, 7), range(1, 12), range(1, 20), (1, 3, 7)
    ):
        X = N * h * M
        K = h * M**2
        w = Fraction(U, X)
        assert Fraction(X, K + q * U) == 1 / (Fraction(M, N) + q * w)
        tests += 1
    print("Ratios", tests)


def height(x, y):
    return max(abs(x), abs(y)) // gcd(x, y)


def multipliers():
    signed = [j for j in range(-19, 20) if j]
    tests = 0
    for x, y, z in product(signed, repeat=3):
        assert height(x, y) <= height(x, z) * height(z, y)
        tests += 1
    print("Heights", tests)


if __name__ == "__main__":
    assert __debug__
    narrow()
    wide()
    rescaling()
    multipliers()
