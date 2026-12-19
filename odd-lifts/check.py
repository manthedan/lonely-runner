"""Exact diagnostics for a three-edge path and the Fourier norm obstruction."""

from fractions import Fraction as F
from itertools import product
from math import gcd


def anchors():
    total = reduced = kernel = 0
    for q in range(1, 24):
        for a in range(q):
            if gcd(a, q) > 1:
                continue
            for m in range(1, 15):
                for j in range(m):
                    u = F(a, q)
                    s = (u + j) / m
                    assert q * m % s.denominator == 0
                    total += 1
                    reduced += s.denominator < q * m
                    for e in (-1, 1):
                        err = F(e, 120 * q * m)
                        assert m * (s + err) - j - u == m * err
    for n in range(1, 75):
        for k in range(-n, n + 1):
            multiplier = 2 * F(2 * n - abs(k), 2 * n) - F(n - abs(k), n)
            assert multiplier == 1
            kernel += 1
    return total, reduced, kernel


def paths():
    total = primitive = shifted = reverse = 0
    for a, b, c in product(range(1, 5), repeat=3):
        for r, r1, f1, f in product((1, 2), repeat=4):
            for i in range(1, 8):
                s = F(i, 11)
                u1 = a * r * f1 * s
                j = int(u1)
                y1 = u1 - j
                h1 = j % f1
                J = (j - h1) // f1
                for J1 in range(b * r1):
                    k = J1 * f1 + h1
                    t = (y1 + k) / (b * r1 * f1)
                    assert 0 <= t < 1
                    u = c * r1 * f * t
                    j2 = int(u)
                    y = u - j2
                    h = j2 % f
                    J2 = (j2 - h) // f
                    sigma = (y + h) / f
                    A, B, C = a * c, b, c * (J - J1) + b * J2
                    assert A * r * s - B * sigma == C
                    assert gcd(A, B, C) <= gcd(b, c) * gcd(a, b, J - J1)
                    assert (b * r1 * t - a * r * s).denominator == 1
                    assert (c * r1 * t - sigma).denominator == 1
                    # Distinct possible phases modulo one for the middle row.
                    lifts = 0
                    for z in range(b):
                        v = (a * r * s + z) / b
                        lifts += (c * v - sigma).denominator == 1
                    assert lifts == gcd(b, c)
                    total += 1
                    primitive += gcd(A, B, C) == 1
                    shifted += h != 0 or h1 != 0
                    reverse += lifts > 1
    return total, primitive, shifted, reverse


def minors():
    tests = 0
    for a, b, d, e in product(range(-3, 4), repeat=4):
        determinant = a * e - b * d
        if determinant == 0:
            continue
        for r, j, f in product((1, 3), (0, 1), (2, 4)):
            s = F(2, 7)
            y = F(3, 11)
            t = r * s
            sigma = (y + j) / f
            c = round(a * t - b * sigma)
            k = round(d * t - e * sigma)
            u = a * t - b * sigma - c
            v = d * t - e * sigma - k
            assert e * u - b * v == determinant * t - e * c + b * k
            assert d * u - a * v == determinant * sigma - d * c + a * k
            assert (f * (d * u - a * v) - determinant * y).denominator == 1
            tests += 1
    return tests


def exponents():
    # Units of 1/24. nu, h, L, a, d, r, b are exponents of
    # N, h, L, ell, E, R, B in the manuscript.
    total = 0
    for nu in range(60, 73):
        for L in range((nu + 2) // 3, 25):
            for r, b in product(range(5), repeat=2):
                if nu + 3 * r + 4 * b > 3 * L:
                    continue
                S = L - r - b
                for h in range(25):
                    twice_limit = min(4 * nu - 8 * L, 2 * nu - h - 2 * L)
                    assert twice_limit > 0
                    for a in range(1, L - r + 1):
                        for d in range(a - 2 * b + 1):
                            if 4 * (a - d) >= twice_limit:
                                continue
                            # Rank one and rank three.
                            assert h + a + 2 * r + b - 2 * L - 2 * d < 0
                            assert a + 2 * L - nu - 2 * r - 4 * b - 2 * d < 0
                            # Largest P allowed by (13).
                            p = h + a + S - b - 2 * d
                            assert r + p <= h + 2 * L
                            assert (h + 2 * a - d) + 2 * p < 2 * (nu + h)
                            # Ratio of allowed rank-two pairs to expected lower.
                            left = h + 2 * L
                            right = h + 2 * a - d
                            assert left + right + 2 * r + 2 * p <= 2 * (
                                left + b + d + a + p - S
                            )
                            total += 1
    return total


if __name__ == "__main__":
    print("anchor grids, reduced, kernels", *anchors())
    print("paths, primitive, shifted, nonunique", *paths())
    print("minors", minors())
    print("exponents", exponents())
