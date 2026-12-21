"""Exact comparisons for primitive determinants of three rank-two vectors."""

from fractions import Fraction as F
from functools import cache
from itertools import pairwise, product
from math import comb, lcm

if not __debug__:
    raise RuntimeError("Run without -O")


def turn(s, x, y):
    a = s * x / 3
    b = a + (s - 3 * a) * y / 2
    c = s - a - b
    return a, b, c


def scalar_t(s, x, y):
    a, b, c = turn(s, x, y)
    A, B, C = 1 - a, 1 - b, 1 - c
    w = 1 - F(68, 100) + F(3, 10) * s
    rhs = a * b + b * c + c * a - a * b * c
    loss = (2 - s) * (
        (a * (A * B + B * C + C * A) + (b - a) * A * (B + C)) * (A + B)
        + (c - b) * A * B * (3 - s)
    )
    return (F(99, 100) * (s + a * a + b * b + c * c) - 3 * rhs) * (3 - s) * (
        A + B
    ) - 3 * w * loss


def scalar_e(s, x, y):
    s = (1 + 3 * s) / 2
    a, b, c = turn(s, x, y)
    loss = ((1 - c) * (a * b + b * c + c * a) + (c - b) * c * (a + b)) * (b + c) + (
        b - a
    ) * b * c * s
    # Valid even for c>1 only as a polynomial, skip there if necessary.
    return (F(99, 100) * s - 3 * a * b * c) * s * (b + c) - 3 * loss


def direction(u, v):
    t = 1 + u
    c = t * v / 3
    a = (t - c) / 2
    r = 2 - t
    return F(99, 100) * (2 * a * a + c * c) - 3 * a * a * (
        c + F(68, 100) * r - F(15, 100) * r * r
    )


@cache
def interpolate(n):
    mat = [
        [F(comb(n, j) * i**j * (n - i) ** (n - j), n**n) for j in range(n + 1)]
        + [F(i == j) for j in range(n + 1)]
        for i in range(n + 1)
    ]
    for i in range(n + 1):
        z = mat[i][i]
        mat[i] = [v / z for v in mat[i]]
        for j in range(n + 1):
            if j != i:
                mat[j] = [v - mat[j][i] * w for v, w in zip(mat[j], mat[i])]
    return [row[n + 1 :] for row in mat]


def along(data, n, k, f):
    for key in list(data):
        if key[k]:
            continue
        seq = [key[:k] + (i,) + key[k + 1 :] for i in range(n + 1)]
        vals = f([data[i] for i in seq])
        for idx, val in zip(seq, vals):
            data[idx] = val


def to_bernstein(f, n, d):
    data = {u: f(*(F(j, n) for j in u)) for u in product(range(n + 1), repeat=d)}
    mat = interpolate(n)
    for k in range(d):
        along(
            data,
            n,
            k,
            lambda row: [sum(a * b for a, b in zip(vec, row)) for vec in mat],
        )
    mult = lcm(*(v.denominator for v in data.values()))
    return {u: int(mult * v) for u, v in data.items()}


def split(row, reverse):
    if reverse:
        row = row[::-1]
    n = len(row) - 1
    out = []
    for i in range(n + 1):
        out.append(row[0] << (n - i))
        row = [a + b for a, b in pairwise(row)]
    return out[::-1] if reverse else out


def certify(f, n, d):
    data = to_bernstein(f, n, d)
    z = (
        to_bernstein(lambda s, x, y: turn((1 + 3 * s) / 2, x, y)[-1] - 1, n, d)
        if f == scalar_e
        else None
    )
    stack = [(data, z, 0)]
    good, bad, maxlevel = 0, 0, 0
    while stack:
        data, z, l = stack.pop()
        maxlevel = max(maxlevel, l)
        if min(data.values()) >= 0:
            good += 1
            continue
        if z and min(z.values()) >= 0:
            bad += 1
            continue
        assert l < 30, l
        for side in [False, True]:
            a, b = data.copy(), z.copy() if z else None
            along(a, n, l % d, lambda x, side=side: split(x, side))
            if b:
                along(b, n, l % d, lambda x, side=side: split(x, side))
            stack.append((a, b, l + 1))
    print(f.__name__, "verified", good, "outside", bad, "depth", maxlevel)


certify(scalar_t, 7, 3)
certify(scalar_e, 6, 3)
certify(direction, 5, 2)
