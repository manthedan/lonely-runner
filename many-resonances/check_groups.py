"""Exact certificates for the common-miss inequalities. Python 3.10+."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

K = Q(9, 5)
target = Q(11, 500)
slack = Q(1, 1000)
degrees = (4, 1, 2, 1)
grid = list(product(*(range(n + 1) for n in degrees)))
names = ["U", "G2", "G3", "G4", "C2", "C3", "C4", "C5", "C6"]


def rows(x, y, q, z, first):
    b = x if first else 1 - x + slack
    u = x * (1 - x * y / 2)
    v = (K - x) * q
    r = z * b * v
    w, gap = x - u, K - x - v
    yield 1 - u - v
    for k in range(2, 5):
        a, d = 2 * k - 1, k * (k + 1)
        yield (
            1
            - u
            - v
            + (
                (a - K) * (v * v - r + 2 * u * v)
                + 2 * (x * u * v + (u + v - b) * r)
                - (a - K + 2 * b) * gap * gap
                - 2 * (a - K + x + b) * w * gap
            )
            / d
        )
    for k in range(2, 7):
        a, d = 2 * k - 1, k * (k + 1)
        h = a * (1 - x) - (K - x)
        yield (
            (1 - u) * (1 - v)
            - w * gap
            + (h * (v * v - r) + 2 * (v - b) * r - (h + 2 * b) * gap * gap) / d
        )


def inverse(n):
    # Invert the Bernstein evaluation matrix on 0, 1/n, ..., 1.
    A = []
    for i in range(n + 1):
        t = Q(i, n)
        A.append(
            [comb(n, j) * t**j * (1 - t) ** (n - j) for j in range(n + 1)]
            + [Q(i == j) for j in range(n + 1)]
        )
    for i in range(n + 1):
        A[i] = [v / A[i][i] for v in A[i]]
        for j in range(n + 1):
            if j != i:
                A[j] = [u - A[j][i] * v for u, v in zip(A[j], A[i])]
    return [row[n + 1 :] for row in A]


def bisection(n, right):
    # Row i averages controls 0,...,i on the left and i,...,n on the right.
    def entry(i, j):
        if right:
            return Q(comb(n - i, j - i), 2 ** (n - i)) if j >= i else Q(0)
        return Q(comb(i, j), 2**i)

    return [[entry(i, j) for j in range(n + 1)] for i in range(n + 1)]


def transform(T, axis, mat):
    def row(index):
        old = [
            (c, T[index[:axis] + (i,) + index[axis + 1 :]])
            for i, c in enumerate(mat[index[axis]])
            if c
        ]
        if len(old) == 1 and old[0][0] == 1:
            return old[0][1]
        return tuple(sum(c * vals[j] for c, vals in old) for j in range(len(names)))

    return {i: row(i) for i in grid}


def valid(label, hi):
    if label[0] != "C":
        return True
    return (2 * int(label[1]) - 1) * (1 - hi) >= K - hi


def certify(T, lo, hi, depth=0):
    best, name = max(
        (min(v[j] for v in T.values()), name)
        for j, name in enumerate(names)
        if valid(name, hi)
    )
    if best > target:
        return best, Counter({name: 1}), depth
    assert depth < 36, (lo, hi, best, name)
    axis = (0, 2, 1, 3)[depth % 4]
    mid = (lo + hi) / 2
    sa, ca, da = certify(
        transform(T, axis, bisection(degrees[axis], False)),
        lo,
        mid if axis == 0 else hi,
        depth + 1,
    )
    sb, cb, db = certify(
        transform(T, axis, bisection(degrees[axis], True)),
        mid if axis == 0 else lo,
        hi,
        depth + 1,
    )
    return min(sa, sb), ca + cb, max(da, db)


for lo, hi in [(Q(0), Q(1, 2)), (Q(1, 2), Q(4, 5))]:
    T = {}
    for i in grid:
        a, y, q, z = (Q(j, n) for j, n in zip(i, degrees))
        T[i] = tuple(rows(lo + (hi - lo) * a, y, q, z, lo == 0))
    for axis, n in enumerate(degrees):
        T = transform(T, axis, inverse(n))
    score, counts, depth = certify(T, lo, hi)
    print(
        lo,
        hi,
        "minimum",
        score,
        "leaves",
        sum(counts.values()),
        "depth",
        depth,
        sorted(counts.items()),
    )
