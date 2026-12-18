"""Exact finite checks for the shifted interval argument."""

from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def exclusion():
    n = 0
    for x, lam, eps in product(
        (F(1, 1000), F(1, 5), F(2, 3), F(1)),
        (F(1, 10), F(5, 2), F(100)),
        (F(1, 100), F(1, 4)),
    ):
        a = 1 / x + eps
        R = 1 + a + 2 * lam
        eta = min(eps, a * x - 1, 1) / 2
        for h, j, z0, u, s in product(
            (R + eps, R + 2 * eps),
            range(-3, 4),
            (-eta, 0, eta),
            (0, x / 2, x, (x + 1) / 2, 1),
            (a, a + lam, a + 2 * lam),
        ):
            z = h * j + z0
            if j:
                assert abs(z) > R
            if abs(z + s * u) <= 1:
                assert not j and abs(z) < 1 and u < x
            n += 1
    print("Shift and spacing choices", n)


def overlap():
    n = 0
    for p, q, lam in product(range(1, 65), repeat=3):
        lower = max(0, p - lam) + max(0, q - lam)
        outer = p + q - lower
        inner = max(0, abs(p - q) - lower)
        assert outer**2 - inner**2 == 4 * min(p, lam) * min(q, lam)
        n += 1
    print("Overlap areas", n)


def threshold():
    n = 0
    for j in range(1, 101):
        x = F(j, 100)
        bound = 13 * x / (558 + 234 * x)
        for k in range(41):
            m = 1 + F(k, 90)
            h = 1 + (1 + 2 / m) / x
            assert 2 / m**2 <= h
            assert F(3, 2) - m >= bound * h
            assert (F(3, 2) - m == bound * h) == (k == 40)
            assert 3 - 4 * m - (x + 1) * m * m < 0
            n += 1
    print("Mass and speed bounds", n)


if __name__ == "__main__":
    exclusion()
    overlap()
    threshold()
