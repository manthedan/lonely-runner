"""Finite tests of projective branch changes and simultaneous cylinders."""

from itertools import combinations, product
from math import gcd


def determinant(x, y):
    return x[0] * y[1] - x[1] * y[0]


def valuation(x, p):
    assert x
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def balance(V):
    n = branch = other = 0
    for p in (2, 3, 5, 7):
        for m in range(p + 1):

            def coordinates(a, b, m=m, p=p):
                if m == p:
                    return b, -a
                return a, b - m * a

            W = []
            for x in V:
                a, b = coordinates(*x)
                d = gcd(p * a, b)
                assert d == p if b % p == 0 else d == 1
                y = (p * a // d, b // d)
                assert gcd(*y) == 1
                W.append((x, y, d))
            for (x, y, d), (s, t, e) in combinations(W, 2):
                before = abs(determinant(x, s))
                after = abs(determinant(y, t))
                assert before * p == after * d * e
                if d == e == p:
                    assert valuation(before, p) == valuation(after, p) + 1
                    branch += 1
                if d == e == 1:
                    assert after % p == 0
                    other += 1
                for q in (2, 3, 5, 7):
                    if q != p:
                        assert valuation(before, q) == valuation(after, q)
                n += 1
    print("basis comparisons", n, "inside", branch, "outside", other)


def packing(V):
    # On the rational slope chart b/a, angular separation in radians
    # is at most slope separation. All cylinder counts are integral.
    n = anchored = mixed = 0
    for d, depth in product((1, 2, 3, 4, 5, 6, 9, 10, 12, 15, 18, 30, 36), range(7)):
        q = 2**depth
        for x in V:
            a, b = x
            shell = {}
            for y in V:
                c, e = y
                if e * q // c != b * q // a or determinant(x, y) % d:
                    continue
                for f in (9, 25, 64, 128, 325):
                    if c * c + e * e <= f:
                        shell.setdefault(f, []).append(y)
            for f, points in shell.items():
                n += 1
                assert (len(points) - 1) * d * q <= f
                if any(x != y for y in points):
                    anchored += 1
                    assert (d * q) ** 2 <= (a * a + b * b) * f
                    mixed += depth > 0 and d > 1 and gcd(d, 6) == 6
    print("slope cells", n, "anchored", anchored, "mixed", mixed)


if __name__ == "__main__":
    vectors = [(a, b) for a in range(1, 17) for b in range(a + 1) if gcd(a, b) == 1]
    balance(vectors)
    packing(vectors)
