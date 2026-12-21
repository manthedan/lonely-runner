"""Exact checks for short paths and the two-prime rectangle."""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, lcm

if not __debug__:
    raise RuntimeError("Assertions are required")

R6 = F(66, 23)
R7 = F(82418, 29689)


def determinant():
    """Check the limiting ratios and the finite monomial order sum."""
    for k, rho in ((6, R6), (7, R7)):
        lead = sum(
            (-1) ** j * comb(k, j) * F(k - 2 * j, 2) ** (k - 1)
            for j in range(k // 2 + 1)
        ) / factorial(k - 1)
        assert rho == 2 * k * lead / (k * lead - 1)
        for degree in (2, 12, 64, 256, 1024):
            mid = k * degree // 2
            coeffs = [1]
            for _ in range(k):
                values = [0] * (len(coeffs) + degree)
                acc = 0
                for i in range(len(values)):
                    if i < len(coeffs):
                        acc += coeffs[i]
                    if i > degree:
                        acc -= coeffs[i - degree - 1]
                    values[i] = acc
                coeffs = values
            n = coeffs[mid]
            assert n == sum(
                (-1) ** j * comb(k, j) * comb(mid - j * (degree + 1) + k - 1, k - 1)
                for j in range(mid // (degree + 1) + 1)
            )
            w = sum(n - value for value in coeffs[:mid])
            assert 2 * w == (2 * mid + 1) * n - (degree + 1) ** k
            assert w > 0
        print("rows", k, "limiting ratio", rho)
    assert 5 * R7 - 11 - R6 > F(1, 100)


def path_parameters():
    # The critical exponent itself suffices for the limiting weak inequalities.
    # In the theorem d is strictly larger, making the determinant bound strict.
    n = 64
    d = R7 * n
    delta = 3 * n - d
    limit = int(delta)
    counts = [0, 0]
    for dy, dz in product(range(limit + 1), repeat=2):
        E = n - max(dy, dz)
        r = n - dy
        for k in (1, 2):
            if k == 2 and dy < dz:
                continue
            s = n - (dz if k == 1 else dy)
            for g in range(n + 1):
                if k == 1:
                    if 2 * g + max(dy, dz) > delta:
                        continue
                    terms = product(range(n - 2 * limit, n - g + 1), repeat=2)
                else:
                    if not E <= 2 * g <= n + delta:
                        continue
                    terms = ((z, z) for z in range(n - limit, E + 1))
                for p, q in terms:
                    R = p + q if k == 1 else p
                    B = max(R, 2 * (E - g))
                    if not (k - 1) * B <= E <= k * B:
                        continue
                    m = d - 2 * n + 2 * g + R
                    if m > E + k * (2 * R - B):
                        continue
                    t = min(g, r - p, s - q) if k == 1 else min(2 * g - n + dz, r - R)
                    if t < 0:
                        continue
                    u = delta - (n - s) - 2 * t
                    assert u >= 0 and r > 2 * t
                    assert u >= 2 * (p + q) - m - r + 2 * t
                    assert 3 * (q - r + 4 * t + max(0, 2 * p + q - m)) < m
                    assert 2 * m >= R7 * (p + q)
                    assert s > 8 * t + 4 * u + max(0, R6 * (p + q) / 2 - m)
                    counts[k - 1] += 1
    assert all(counts)
    print("path parameter tuples", *counts)


def units():
    tests = 0
    for modulus in range(1, 17):
        for x, y, a, b, c in product(range(1, 9), repeat=5):
            if c * (a * x - b * y) % modulus:
                continue
            dx, dy = gcd(x, modulus), gcd(y, modulus)
            e = gcd(a * dx, b * dy)
            m = modulus // lcm(dx, dy, gcd(modulus, c * e))
            i, j = x // dx, y // dy
            u, v = a * dx // e, b * dy // e
            assert (u * i - v * j) % m == 0 and gcd(i * j * u * v, m) == 1
            tests += 1
    print("normalized congruences", tests)


if __name__ == "__main__":
    determinant()
    path_parameters()
    units()
