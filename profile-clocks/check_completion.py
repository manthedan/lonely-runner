"""Disjoint translates, finite Poisson coefficients and countable-cell bounds."""

from fractions import Fraction as F
from itertools import product
from math import factorial


def translates():
    tests = 0
    for p in (2, 3, 5, 7):
        for scale in (1, 2, 3):
            n = p**scale
            for width in (1, 2, 5):
                for step in (1, p, p + 1, n, n + 1):
                    # The subgroup of size width is n times the cyclic group.
                    base = {n * i: (i + 1) * step - p for i in range(width)}
                    out = [0] * (n * width)
                    for k in range(1, n + 1):
                        for j, val in base.items():
                            assert out[j + k - 1] == 0
                            out[j + k - 1] += val
                        assert sum(v * v for v in out) == k * sum(
                            v * v for v in base.values()
                        )
                        assert sum(out) == k * sum(base.values())
                        tests += 1
    return tests


def coef(mean, k):
    # Poisson probability with the exponential factor removed.
    return mean**k / factorial(k)


def poisson():
    conv = cells = 0
    for den in (1, 2, 5):
        for total in range(9):
            m = F(total, den)
            for part in range(total + 1):
                rate = F(part, den)
                extra = m - rate
                for k in range(13):
                    mass = sum(coef(rate, j) * coef(extra, k - j) for j in range(k + 1))
                    assert mass == coef(m, k)
                    conv += 1
    grid = tuple(F(j, 2) for j in range(4))
    for a, b, c, d in product(grid, repeat=4):
        m, n = a + b, c + d
        for i, j in product(range(4), repeat=2):
            first = sum(coef(a, h) * coef(b, i - h) for h in range(i + 1))
            second = sum(coef(c, h) * coef(d, j - h) for h in range(j + 1))
            assert first * second == coef(m, i) * coef(n, j)
            cells += 1
    return conv, cells


if __name__ == "__main__":
    print("disjoint averages", translates())
    print("one-cell and two-cell convolutions", *poisson())
