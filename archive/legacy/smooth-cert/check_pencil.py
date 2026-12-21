"""Exact verification of the shifted-count inequality."""

from fractions import Fraction as Fr
from itertools import product

A = (
    (-183848, 207558, 1022, 207558),
    (207558, 254239, -138178, 93263),
    (1022, -138178, 341892, -138178),
    (207558, 93263, -138178, 254239),
)
B = (
    (93324, -379161, -61749, 259154),
    (972953, -117671, -787505, -117671),
    (93324, 259154, -61749, -379161),
)
G = (
    (124044, 0, -124044),
    (0, 0, 0),
    (-124044, 0, 124044),
)
H = (
    (128405, 78722, -97670),
    (78722, 203588, -90291),
    (-97670, -90291, 80247),
)
J = (
    (22661, 22931, 22661),
    (22931, 226157, 22931),
    (22661, 22931, 22661),
)
M = tuple(
    tuple(tuple(C[i][j] + 20 * (i == j) for j in range(3)) for i in range(3))
    for C in (G, H, J, [a[::-1] for a in H[::-1]])
)


def border(c, b, Mx):
    return [[c, *b]] + [[a, *row] for a, row in zip(b, Mx)]


def positive(Mx):
    assert all(len(row) == len(Mx) for row in Mx)
    assert all(tuple(row) == column for row, column in zip(Mx, zip(*Mx)))
    m = Mx
    # Schur complement times a positive scalar at each step.
    while m:
        pivot = m[0][0]
        assert pivot > 0
        m = [
            [pivot * x - y * row[0] for x, y in zip(row[1:], m[0][1:])] for row in m[1:]
        ]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def test():
    for matrix in M:
        positive(matrix)
    for i in range(1, 4):
        d = A[i][i] + sum(min(0, A[i][j]) for j in range(1, 4) if j != i)
        assert d > 0 and 50 * d - A[i][i] + 2 * A[0][i] >= 2900000
        positive(border(2900000, [row[i] for row in B], M[i]))
    total = 0
    for x, y, z in product(range(25), repeat=3):
        bad = not (x + y and y + z)
        v = (1, x, y, z)
        scalar = dot(v, [dot(row, v) for row in A])
        b = [dot(row, v) for row in B]
        mx = [[dot(v, [w[i][j] for w in M]) for j in range(3)] for i in range(3)]
        positive(border(scalar + 50_000_000_000 * bad, b, mx))
        total += not bad
    assert total == 15576
    print(
        "small states",
        total,
        "exceptions",
        25**3 - total,
        "increments",
        3,
        "coefficient matrices",
        4,
    )
    v = (100, 31, 169, 31)
    c = dot(v, [dot(row, v) for row in A]) + sum(
        100 * v[i] * (A[i][i] + 2 * B[i - 1][i] + M[i][i - 1][i - 1])
        for i in range(1, 4)
    )
    d = sum(v[i] * v[j] * M[i][j - 1][j - 1] for i in range(4) for j in range(1, 4))
    print("C D", c, d)
    assert c == -11039581612 and d == 10001538263
    assert (c + 1_000_000) * 9061 + d * 10000 < 0
    u = Fr(56, 625)
    bound = sum(u**k / k for k in range(1, 4)) + u**4 / (4 * (1 - u))
    assert 1 - u == Fr(569, 625) and 1 - bound > Fr(9061, 10000)


if __name__ == "__main__":
    test()
