"""Exact small cases for the center reduction with a zero low cutoff."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def pairs():
    trials = exact = unequal = 0
    for q, v in product(range(1, 21), repeat=2):
        m = lcm(q, v)
        # Distances measured in units 1/(8m).
        dist = Counter(
            8 * ((a * (m // q) - b * (m // v)) % m)
            for a, b in product(range(q), range(v))
        )
        assert len(dist) == m and set(dist.values()) == {gcd(q, v)}
        for a in range(q):
            if gcd(a, q) == 1:
                assert ((a * v) % q == 0) == (v % q == 0)
                exact += int(v % q == 0)
        for D, E in product({1, 2, m, m + 1}, {1, 3, m, m + 2}):
            width = 8 * m
            if max(D, E) * 2 >= width:
                continue
            actual = 0
            for z, c in dist.items():
                if z == 0:
                    continue
                for shift in (z, z - width):
                    actual += c * max(0, min(D, shift + E) - max(-D, shift - E))
            assert actual * width <= 8 * q * v * D * E
            trials += 1
            unequal += actual > 0
    return trials, unequal, exact


def deletion():
    trials = grids = terms = 0
    for N, Y in ((8, 23), (12, 39), (16, 88), (19, 147)):
        for slope, M in product(range(1, 18), (5, 11, 15, 26)):
            low = Y // 2 + 1
            U = {low + (slope * j + j * j) % (Y - low + 1) for j in range(N)}
            H = F(Y, N)
            mu = {q: F(sum(v % q == 0 for v in U), N) for q in range(1, Y + 1)}
            mass = sum(mu.values())
            assert all(q * p <= H for q, p in mu.items())
            for C, A in product((2, 4, 9), (1, 2, 4)):
                bad = {q for q, p in mu.items() if q * p * C > H and p * M > A}
                assert len(bad) * A <= M * mass
                assert sum(F(1, q) for q in bad) * H <= C * mass
                kept = {v for v in U if all(v % q != 0 for q in bad)}
                for q, old in mu.items():
                    new = F(sum(v % q == 0 for v in kept), N)
                    assert new <= old
                    assert q * new * C <= H or new * M <= A
                    terms += 1
                trials += 1
                grids += len(bad)
    return trials, grids, terms


def holder():
    count = 0
    vectors = list(product(range(4), repeat=3))
    for x, y in product(vectors, repeat=2):
        s = sum(a * b for a, b in zip(x, y))
        s2x = sum(a * a for a in x)
        s2y = sum(a * a for a in y)
        assert s * s <= s2x * s2y
        rhs = sum(x) * sum(y) * sum(a**3 for a in x) * sum(a**3 for a in y)
        assert s**4 <= rhs
        count += 1
    tests = 0
    for N, M, h, Q, A in product(
        (11, 19, 37), (2, 5, 11), (1, 4, 7), range(1, 35), range(1, 9)
    ):
        P = F(A, N)
        if Q * P > h:
            continue
        y = N * h
        bound1 = F(Q) / (P * y * M)
        bound3 = F(M, N)
        assert (M * P) ** 2 * bound1 * bound3 == F(M, N) ** 2 * Q * P / h
        tests += 1
    return count, tests


def exponents(D=120):
    count = old = upper = paths = length = 0
    for a in range(1, D // 3):
        J = (D + a - 1) // a
        for b in range(1, 2 * D):
            if b * J >= (2 * J - 6) * D:
                continue
            count += 1
            old += int(4 * a >= D)
            upper += int(b >= D)
            assert b + 4 * a < 2 * D and 2 * a < D
            if b > a:
                assert 2 * a + (b - a) < 2 * b
                assert 44 * a < 20 * D
            for s in range(1, a + 1):
                k = b // (2 * s) + 2
                Js = (D + s - 1) // s
                assert 2 * (k - 2) * s <= b < 2 * (k - 1) * s
                assert Js >= J and k <= Js - 2
                for f in {0, a - s}:
                    assert b - 2 * (k - 1) * s + (2 - k) * f < 0
                    assert (k + 1) * s - D - (k - 1) * f < 0
                    assert (2 * k - 1) * s - D - b - f < 0
                    paths += 1
                    length = max(length, k)
    assert old > 0 and upper > 0
    return count, old, upper, paths, length


if __name__ == "__main__":
    print("center pairs, overlaps, exact hits", *pairs())
    print("deletions, grids, tested moduli", *deletion())
    print("Cauchy products, scale identities", *holder())
    print("exponents, old alpha, high nu, path tests, max length", *exponents())
