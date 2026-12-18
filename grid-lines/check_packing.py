"""Exact examples for the one-line test and the third Bonferroni bound."""

from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import ceil, floor

if not __debug__:
    raise RuntimeError("Enable assertions")

C = F(16, 7)


def geometry():
    count = 0
    for j in range(840):
        x = F(2 * j + 1, 1680)
        lower = F(1, 3) if x < F(1, 3) else F(1, 4) if x < F(4, 7) else F(0)
        upper = (1 - x) / (C - x)
        assert lower < upper
        z = (lower + upper) / 2
        y = (C + min(C, (1 - x) / z) + x) / 2
        w = (z * y - 1) / x
        assert x * w - y * z == -1
        assert 0 < z < 1 and x + C * z < 2
        # A candidate k*p + h*q has determinant -h against p.
        for h in range(ceil(-x), floor(x + C * z) + 1):
            for k in range(floor(-h * y / x) + 1, floor((C - h * y) / x) + 1):
                if abs(k * z + h * w) <= 1:
                    assert h == 0 and 1 <= k <= 2 + (x > F(1, 3))
                    count += 1
    print("One-line patches", 840, "total hits", count)


def images():
    for n in (210, 840, 5250):
        taken = set()
        for j in range(1, n):
            if ((j & -j).bit_length() - 1) % 2:
                continue
            for k in (1, 2, 3):
                if k == 3 and 3 * j <= n:
                    continue
                assert k * j not in taken
                taken.add(k * j)
        print("Image test at", n, "distinct indices", len(taken))


def probability():
    tests = 0
    for r in range(1, 10):
        for numerators in combinations_with_replacement(range(1, 10), r):
            if sum(numerators) > 18:
                continue
            e = [F(1), F(0), F(0), F(0)]
            for n in numerators:
                for i in range(3, 0, -1):
                    e[i] += F(n, 12) * e[i - 1]
            assert e[0] - e[1] + e[2] - e[3] >= F(1, 16)
            tests += 1
    print("Bonferroni tests", tests)


if __name__ == "__main__":
    geometry()
    images()
    probability()
