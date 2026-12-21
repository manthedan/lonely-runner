"""Exact examples for the perturbation and the cost of multiple returns."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Use assertions")


def frames():
    delta = F(1, 4)
    checked = contacts = 0
    for n in (4, 5):
        eta = F(1, 100 * n)
        bound = F(3)
        for q, r in product(range(1, n + 1), repeat=2):
            x, y = F(q, n), F(r, n)
            if q + r <= n or min(x, y) < delta or gcd(q, r) > 1:
                continue
            for s in (F(0), F(1, 3), F(1, 2), F(1)):
                for i, j in product(range(-4, 5), repeat=2):
                    if not (i or j):
                        continue
                    h = i * x - j * y
                    z = i * s / y + j * (1 - s) / x
                    if abs(z) < 1:
                        assert abs(h) >= delta
                    if abs(z) > 2:
                        continue
                    for a, b, u in product(
                        (1 - eta, 1 - 2 * eta),
                        (-eta * delta / 8, eta * delta / 8),
                        (-eta / (4 * bound), eta / (4 * bound)),
                    ):
                        hh = a * h + b * z
                        zz = z / a + u * hh
                        assert a * (1 / a + u * b) - u * a * b == 1
                        if 0 < hh <= bound and abs(zz) <= 1:
                            assert h > 0 and abs(z) < 1
                        if h > 0 and abs(z) < 1:
                            assert (1 - 3 * eta) * h <= hh <= h
                        if abs(z) == 1 and 0 < hh <= bound:
                            assert abs(zz) > 1
                            contacts += 1
                        checked += 1
    assert contacts > 0
    print("Frame changes", checked, "boundary exclusions", contacts)


def residues():
    tests = 0
    for mod in range(2, 25):
        for i, j in product(range(-3, 4), repeat=2):
            if not (i or j):
                continue
            d = gcd(i, j, mod)
            count = Counter(
                (i * a + j * b) % mod for a, b in product(range(mod), repeat=2)
            )
            assert set(count) == set(range(0, mod, d))
            assert max(count.values()) == min(count.values()) == mod * d
            tests += 1
    print("Residue projections", tests)


def polynomial():
    tests = 0
    for m in range(1, 21):
        assert (1 + F(1, m)) ** m < 3
        for d in range(1, 9):
            delta = F(1, 10)
            bound = sum(delta ** (-i) for i in range(1, d + 1))
            e = 1 / (m * bound)
            for x, y in product(
                (delta, F(1, 2), F(1), F(33)), (F(-1), F(-3, 7), F(0), F(1))
            ):
                possible = e * sum(x ** (d - i) * abs(y) ** i for i in range(1, d + 1))
                assert possible <= x**d / m
                tests += 1
    print("Coefficient support bounds", tests)


def divisor():
    tests = 0
    for r in range(1, 160):
        for j in range(1, 160):
            radicals = 1
            for p in range(2, min(j, r) + 1):
                if j % p == 0 and all(p % i for i in range(2, p)):
                    radicals *= F(p, p - 1)
            assert sum(F(1, i) for i in range(1, r + 1) if j % i == 0) <= radicals
            tests += 1
    print("Reciprocal divisor bounds", tests)


if __name__ == "__main__":
    frames()
    residues()
    polynomial()
    divisor()
