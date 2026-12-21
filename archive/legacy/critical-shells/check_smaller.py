"""Finite identities in the dimension-one and subset arguments."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def variance():
    scalar = sections = 0
    for i, j in product(range(65), repeat=2):
        # s=i^2 and t=j^2 in the comparison before the variance identity.
        assert abs(i * i - j * j) ** 3 <= (i**3 - j**3) ** 2
        scalar += 1
    for x in product(range(10), repeat=3):
        for w in ((1, 1, 1), (1, 3, 5), (4, 2, 3), (1, 0, 1)):
            n = sum(w)
            # x is one entry of the array of (3/2)-powers of the sections.
            avg = sum(a * b for a, b in zip(w, x))
            lhs = sum(a * (n * b - avg) ** 2 for a, b in zip(w, x))
            rhs = n * n * sum(a * b * b for a, b in zip(w, x)) - n * avg**2
            assert lhs == rhs
            sections += 1
    return scalar, sections


def powers():
    total = 0
    for k in range(3, 13):
        for d in range(1, k):
            ell = max(d + 1, 3)
            levels = comb(k, ell)
            for i in range(k):
                inside = sum(i in subset for subset in combinations(range(k), ell))
                assert F(inside, levels) == F(ell, k)
                weight = (levels - inside) + inside * F(ell - d, ell)
                exponent = F(k, k - 1) * ((levels - inside) + inside * F(ell - 1, ell))
                assert weight == levels * F(k - d, k)
                assert exponent == levels
                total += 1
    return total


if __name__ == "__main__":
    s, n = variance()
    print("scalar power comparisons", s)
    print("section variances", n)
    print("pairs of subset exponents", powers())
