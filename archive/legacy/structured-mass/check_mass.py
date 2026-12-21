"""Exact checks for the integer and real inequalities in counts.md."""

from fractions import Fraction as Q
from itertools import pairwise, product
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

ROWS = [None] + [
    tuple(map(Q, line.split()))
    for line in [
        "20 7 14 -3 -2/3 2 0",
        "332/17 117/17 273/17 -141/34 -12/17 1 8/17",
        "16 6 51/4 -27/8 -3/8 1 1/4",
        "1245/41 741/82 1092/41 -253/41 -181/82 1 30/41",
    ]
]
RECTANGLES = [
    (0, 0, 140, 1500, 2000, "1/80", "140047/4281250"),
    (1, 140, 200, 1500, 2000, "8753/375000", "37/750"),
    (2, 200, 440, 1500, 2000, "1519/51000", "1897/375000"),
    (4, 440, 475, 1500, 1680, "26427/256250", "9723471/131200000"),
    (2, 440, 475, 1680, 1980, "367913/6375000", "803453/163200000"),
    (3, 440, 475, 1980, 2000, "74131/1500000", "57979/9600000"),
]


def pair(n):
    return n * (n - 1)


def bonus(n):
    return Q(1, 2) if n >= 7 else Q(n in (2, 3, 5, 6))


def slack(row, x, y):
    a, b, c, d, e, r, j = ROWS[row]
    z = x + y
    return pair(x) * (x - 2) - (
        a * (1 - z)
        + b * pair(x)
        + c * x * y
        + d * pair(x) * y
        + e * x * pair(y)
        + r * (3 * (z == 2) + (z == 3))
        + j * bonus(z)
    )


def diff(row, x, y, i, j):
    return sum(
        (-1) ** (i + j - k - lag)
        * comb(i, k)
        * comb(j, lag)
        * slack(row, x + k, y + lag)
        for k in range(i + 1)
        for lag in range(j + 1)
    )


def integers():
    for a, j in product(range(1, 8), (1, 2)):
        assert bonus(a) + bonus(a + j) >= 1
    for row in range(1, 5):
        assert min(ROWS[row][-2:]) >= 0
        for x, y in product(range(8), repeat=2):
            if x + y:
                assert slack(row, x, y) >= 0, (row, x, y)
        for i, j in product(range(4), range(3)):
            assert diff(row, 8, 0, i, j) >= 0, (row, i, j)
        for x, j in product(range(8), range(3)):
            assert diff(row, x, 8, 0, j) >= 0, (row, x, j)
    print("4 inequalities, 252 finite points, 144 tail coefficients")


def residual(row, M, t):
    m = M - t
    U = (2 - t) ** 3 - 6 * (m - 1) * (2 - M)
    if not row:
        D = 6 * M**2 - 18 * M + 20 + Q(4, 3) * (M - Q(67, 40)) ** 2 + Q(1, 80)
        return D - U - 3 * m * m * t - (8 + 2 * m) * t * t
    a, b, c, d, e, r, j = ROWS[row]
    return (
        a * (1 - M)
        + b * m * m
        + c * m * t
        + d * m * m * t
        + e * m * t * t
        + r * (Q(29, 50) - M / 5)
        + j / 6
        - U
    )


def endpoint(row, t, lo, hi):
    def value(M):
        return residual(row, Q(M), t)

    a = (value(-1) + value(1)) / 2 - value(0)
    b = (value(1) - value(-1)) / 2
    best = min(value(lo), value(hi))
    if a > 0 and lo < -b / (2 * a) < hi:
        best = min(best, value(-b / (2 * a)))
    return best


def rectangles():
    cuts = [
        {r[i] for r in RECTANGLES for i in pair_indices}
        for pair_indices in [(1, 2), (3, 4)]
    ]
    ts, ms = map(sorted, cuts)
    assert (ts[0], ts[-1], ms[0], ms[-1]) == (0, 475, 1500, 2000)
    for (l, h), (a, b) in product(pairwise(ts), pairwise(ms)):
        assert any(
            left <= l < h <= right and low <= a < b <= high
            for _, left, right, low, high, *_ in RECTANGLES
        )
    for row, left, right, lo, hi, x, y in RECTANGLES:
        lft, rgt, low, high = [Q(n, 1000) for n in (left, right, lo, hi)]
        for t, M in product([lft, rgt], [low, high]):
            # Central second difference is exact on cubics.
            assert residual(row, M, t + 1) + residual(row, M, t - 1) <= 2 * residual(
                row, M, t
            )
        actual = [endpoint(row, t, low, high) for t in (lft, rgt)]
        assert actual == [Q(x), Q(y)], (row, actual)
        assert min(actual) > Q(1, 250)
        print("Row", row, "endpoint minima", *actual)
    print("All rectangles covered, lower bound > 1/250")


if __name__ == "__main__":
    integers()
    rectangles()
