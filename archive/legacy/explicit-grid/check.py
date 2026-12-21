"""Finite arithmetic checks for the explicit single-grid range."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

top = F(37, 27)
base = F(15, 11)


def scales():
    count = 0
    for j in range(1, 1001):
        a = base + F(j, 1001) * (top - base)
        step = (top - a) / 4
        cut, a0, alpha = a + step, a + 2 * step - 1, a + 3 * step - 1
        assert base < a < cut < 1 + a0 < 1 + alpha < top
        assert 2 * alpha < F(20, 27) < F(3, 4)
        assert 1 / alpha > F(27, 10) > F(13, 5) > F(5, 2) + F(1, 20)
        assert 2 - 1 / alpha < -F(7, 10) and 5 - 2 / alpha < -F(2, 5)
        for k in range(1, 51):
            theta = (cut - 1) * F(k, 50)
            gamma = F(9, 10) * theta
            assert 1 < 1 + gamma < 1 + theta < 1 + a0 < 1 + alpha
            count += 1
    return count


def height(v, w):
    return max(v, w) // gcd(v, w)


def bands():
    count = 0
    for x in combinations(range(1, 73), 3):
        g = gcd(*x)
        t = [1 << (v - 1).bit_length() for v in x]
        assert max(t) < 2 * max(x) <= 2 * max(t)
        for i, j in combinations(range(3), 2):
            u = gcd(x[i], x[j]) // g
            assert max(t[i], t[j]) < 2 * g * u * height(x[i], x[j]) <= 2 * max(t)
            assert max(t) <= 2 * g * u * height(x[i], x[j]) * F(max(t), sorted(t)[1])
            count += 1
    return count


def partitions():
    count = 0
    for m, b, c in product(
        range(2, 13), [1, 2, 7, 25, 2**90], [1, 3, 7, 13, 2**91 + 1]
    ):
        u = {b * j for j in range(1, m + 1) if j % 3 != 0}
        w = {c * j for j in range(1, m + 1) if j % 4 != 0}
        extra = {41 * m + 1, 143 * m + 7} - (u | w)
        v = u | w | extra
        edges = {t for t in combinations(sorted(v), 2) if height(*t) > m}
        bad = 0
        for tri in combinations(sorted(v), 3):
            if all(e in edges for e in combinations(tri, 2)):
                assert extra.intersection(tri)
                bad += 1
            count += 1
        assert 2 * bad <= len(extra) * (len(v) - 1) * (len(v) - 2)
    return count


if __name__ == "__main__":
    print("exponent checks", scales())
    print("band comparisons", bands())
    print("partition triples", partitions())
