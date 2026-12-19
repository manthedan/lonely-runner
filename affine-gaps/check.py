"""Finite consistency checks for the grid and rectangle arguments."""

from itertools import product
from math import gcd, lcm
from random import Random


def grid_checks():
    comparisons = 0
    for d, e in product(range(1, 21), repeat=2):
        ell = lcm(d, e)
        for b in range(1, 23):
            new = lcm(d // gcd(d, b), e // gcd(e, b))
            assert new == ell // gcd(ell, b)
            assert b * new >= ell
            comparisons += 1
        for x, y in product((1, 2, 5, 7, 10, 13), repeat=2):
            B, C = d * x, e * y
            G = gcd(d, e)
            assert max(B, C) * min(B, C) == ell * G * x * y
            for N, K in ((2, 3), (3, 2), (5, 8)):
                if N * ell <= K * min(B, C):
                    assert N * max(B, C) <= G * K * x * y
                comparisons += 1
            for a in range(1, 12):
                r = lcm(d // gcd(a, d), e // gcd(a, e))
                assert (a * r) % ell == 0
                if a * 3 <= 2 * min(B, C):
                    assert 3 * ell <= 2 * r * min(B, C)
                comparisons += 1
    return comparisons


def layer_checks():
    """Restrict a polynomial after the unimodular free-slot change."""
    rng = Random(25)
    powers = [idx for idx in product(range(5), repeat=3) if sum(idx) <= 4]

    def ev(p, x, y, z):
        return sum(
            a * x**i * y**j * z**k for a, (i, j, k) in zip(p, powers, strict=True)
        )

    tests = 0
    for _ in range(12):
        p = [rng.randint(-9, 9) for _ in powers]
        q = [
            a if k == 0 else rng.randint(-9, 9)
            for a, (_, _, k) in zip(p, powers, strict=True)
        ]
        for x, y, r, s in product(range(-2, 3), repeat=4):
            # r, s are the old and the added free variables.
            u, v = r - s, s
            assert (u + v, v) == (r, s)
            h, delta = 13, -5
            assert h * r + delta * s == h * u + (h + delta) * v
            if not u or not v:
                val = ev(p, x, y, u) + ev(q, x, y, v) - ev(p, x, y, 0)
                if not v:
                    assert val == ev(p, x, y, u)
                if not u:
                    assert val == ev(q, x, y, v)
            tests += 1
    return tests


def rectangle_checks():
    rng = Random(133)
    tests = 0
    for n, d, e in ((6, 2, 3), (12, 6, 3), (10, 5, 5), (24, 8, 6), (9, 1, 3)):
        S = range(0, n, n // d)
        T = range(0, n, n // e)
        for _ in range(36):
            f = [rng.choice((-1, 1)) for _ in range(n // d)] * d
            g = [rng.choice((-1, 1)) for _ in range(n // e)] * e
            H = [rng.randrange(-3, 4) for _ in range(n)]
            initial = sum(a * b * c for a, b, c in zip(f, g, H, strict=True))
            shifted, rect = 0, 0
            for t in range(n):
                A = [[H[(t + s + u) % n] for u in T] for s in S]
                shifted += sum(
                    f[(t + u) % n] * g[(t + s) % n] * A[i][j]
                    for i, s in enumerate(S)
                    for j, u in enumerate(T)
                )
                rect += sum(
                    sum(a * b for a, b in zip(row, other, strict=True)) ** 2
                    for row in A
                    for other in A
                )
            assert shifted == initial * d * e
            assert shifted**4 <= n**3 * d**2 * e**2 * rect
            tests += 1
    return tests


if __name__ == "__main__":
    print("grid comparisons", grid_checks())
    print("layer substitutions", layer_checks())
    print("rectangle tests", rectangle_checks())
