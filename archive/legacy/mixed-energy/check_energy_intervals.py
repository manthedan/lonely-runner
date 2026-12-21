"""Exact checks of shortest-vector estimates and interval variances."""

from fractions import Fraction as F
from math import gcd, isqrt
from random import Random


def check_slicing():
    cases = 0
    worst = F(0)
    short = 0
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        for u in range(1, p):
            vecs = [
                (a, b)
                for a in range(1, isqrt(p) + 1)
                for b in range(-isqrt(p), isqrt(p) + 1)
                if (a * u - b) % p == 0
            ]
            lam = min(max(abs(a), abs(b)) for a, b in vecs)
            assert all(gcd(a, b) == 1 for a, b in vecs if max(abs(a), abs(b)) == lam)
            for shift in range(p):
                for H in range(1, p):
                    N = sum(
                        (u * a - shift - 1) % p < H
                        for a in range(shift + 1, shift + 1 + H)
                    )
                    if H < lam:
                        assert N <= 1
                        assert shift != 0 or N == 0
                        short += 1
                        continue
                    discrepancy = abs(F(N * p - H * H, p)) * lam / H
                    assert discrepancy <= 5
                    worst = max(worst, discrepancy)
                    cases += 1
    print(
        "Shifted lattice cases at or above lambda, below lambda, worst ratio:",
        cases,
        short,
        worst,
    )


def square(z):
    return int(z.real) ** 2 + int(z.imag) ** 2


def variances(p, I, weights):
    f = [0j for _ in range(p)]
    for a in I:
        for u, w in weights.items():
            f[a * u % p] += w
    S = sum(weights.values(), 0j)
    V = sum(map(square, f)) - F(square(S) * len(I) ** 2, p)
    Vunits = sum(map(square, f[1:])) - F(square(S) * (len(I) - (0 in I)) ** 2, p - 1)
    assert 0 <= Vunits <= V
    return V, Vunits


def check_complements():
    rng = Random(1096)
    total = 0
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        for H in range(1, p):
            for _ in range(20):
                weights = {
                    u: complex(rng.randrange(-4, 5), rng.randrange(-4, 5))
                    for u in range(1, p)
                    if rng.randrange(2)
                }
                s = rng.randrange(p)
                I = {(s + i) % p for i in range(1, H + 1)}
                full, units = variances(p, I, weights)
                assert (full, units) == variances(p, set(range(p)) - I, weights)
                v = variances(p, set(range(1, H + 1)), weights)[1]
                assert v == variances(p, set(range(1, p - H)), weights)[1]
                total += 1
    print("Complementary interval cases:", total)


if __name__ == "__main__":
    check_slicing()
    check_complements()
