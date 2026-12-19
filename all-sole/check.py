"""Exact proof of the conditional comparisons and the sixteen parameter boxes."""

from fractions import Fraction as Q
from itertools import pairwise, product
from math import comb
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

R = [Q(3, 20), Q(1, 5), Q(1, 4), Q(3, 8), Q(1, 2), Q(2, 3), Q(1), Q(9, 5)]
H = [Q(n, 10000) for n in (9800, 9656, 9478, 8887, 8090, 6666, 5000, 1000)]
L = [Q(11, 20), Q(11, 20), Q(7, 20), 0, 0, 0, 0]
SEG = [Q(0), Q(1, 2), Q(3, 4), Q(1), Q(3, 2), Q(2), Q(3), Q(6), Q(12)]


def blend(x, a, b):
    return (1 - x) * a + x * b


def bilinear(z, x, y):
    return blend(x, blend(y, *z[:2]), blend(y, *z[2:4]))


def boxes():
    for r, h in zip(R, H, strict=True):
        if r <= Q(2, 3):
            assert (1 - h) * (h + r) >= r * r
        else:
            assert h <= 1 - r / 2
    for i in range(13):
        for j in range(1 + int(i in [1, 7, 12])):
            yield i, j


def parameters(i, j, x, y):
    k = i // 2
    u = (j + x) / 2 if i == 12 else x
    v = (j + y) / 2 if i in [1, 7] else y
    r = blend(u, R[k], R[k + 1])
    lo = blend(u, H[k], H[k + 1]) if i % 2 == 0 else 1
    hi = 2 - r - L[k] if i % 2 or i == 12 else 1
    return r, blend(v, lo, hi)


def controls(row):
    # Two and six times the quadratic and cubic Bernstein coefficients.
    if len(row) == 3:
        a, b, c = row
        return (2 * a, 4 * b - a - c, 2 * c)
    a, b, c, d = row
    return (
        6 * a,
        -5 * a + 18 * b - 9 * c + 2 * d,
        2 * a - 9 * b + 18 * c - 5 * d,
        6 * d,
    )


def bivariate(n, f):
    nodes = [Q(j, n) for j in range(n + 1)]
    values = [[f(x, y) for y in nodes] for x in nodes]
    rows = [[controls(row) for row in zip(*line, strict=True)] for line in values]
    for j in range(n + 1):
        cols = [controls([row[i][j] for row in rows]) for i in range(len(rows[0]))]
        yield from zip(*cols, strict=True)


def states(x, y, t):
    outside = int(x + y + t not in [1, 4] and (x, y, t) != (0, 2, 0))
    return (
        1,
        x,
        y,
        t,
        x * (x - 1),
        y * (y - 1),
        t * (t - 1),
        x * y,
        x * t,
        y * t,
        x * t * (t - 1),
        y * t * (t - 1),
        t * (t - 1) * (t - 2),
        x * (x - 1) * t,
        x * (x - 1) * y,
        x * (x - 1) * (x - 2),
        outside,
    )


def differences():
    for x, y, t in product(range(7), repeat=3):
        if x + t == 0 and y < 2:
            continue
        for i, j, k in product(*(range(4) if v == 6 else range(1) for v in (x, y, t))):
            if i + j + k > 3:
                continue
            row = [0] * 17
            for b, c, d in product(range(i + 1), range(j + 1), range(k + 1)):
                fac = (
                    (-1) ** (i + j + k - b - c - d)
                    * comb(i, b)
                    * comb(j, c)
                    * comb(k, d)
                )
                for p, m in enumerate(states(x + b, y + c, t + d)):
                    row[p] += fac * m
            yield tuple(row)


DIFF = set(differences())


def local(i, j, z, v, segment):
    assert len(v) == 13 and v[12] <= 0
    theta, beta, gamma, alpha = z[8:]
    coeff = [*v, -beta, -gamma, -alpha, theta]
    assert all(sum(x * y for x, y in zip(row, coeff, strict=True)) <= 0 for row in DIFF)

    def polys(x, y):
        r, a = parameters(i, j, x, y)
        return (
            v[0]
            + a * v[1]
            + r * v[2]
            + a * a * v[4]
            + r * r * v[5]
            + a * r * v[7]
            - bilinear(z, x, y),
            v[3] + a * v[8] + r * v[9] - bilinear(z[4:], x, y),
            v[6] + a * v[10] + r * v[11],
            v[12],
        )

    for c0, c1, c2, c3 in bivariate(2, polys):
        for endpoint in [0, 1]:
            values = []
            for n in range(4):
                lam = blend(Q(n, 3), *segment)
                d = endpoint * min(lam, lam * lam)
                e = d * min(1, lam)
                values.append(
                    c0
                    + c1 * lam
                    + c2 * (lam * lam - d)
                    + c3 * (lam**3 - 3 * lam * d + 2 * e)
                )
            assert min(controls(values)) >= 0


def compare(i, j, z):
    assert len(z) == 12
    theta, beta, gamma, alpha = z[8:]
    assert min(theta, beta, gamma, alpha) >= 0 and gamma <= 3 * alpha
    if theta:
        assert i >= 6

    def polys(x, y):
        r, a = parameters(i, j, x, y)
        q = 2 * max(0, a - 1)
        z0 = bilinear(z, x, y)
        z1 = bilinear(z[4:], x, y)
        yield beta * q - z1
        yield q * (12 * beta + gamma * r + alpha * a) - z0 - 12 * z1 - theta
        for p in [L[i // 2], 2 - r - a]:
            w = 2 - r - p
            for g in [0, p]:
                t = p - g
                yield (
                    (1 - g) * (z0 + z1 * t)
                    + theta * (1 - 2 * g) / Q(8)
                    + beta * t * (g * q - a * a)
                    + gamma * r * (g * q - w * w)
                    + alpha * (g * q * a - w**3)
                )

    for row in bivariate(3, polys):
        assert min(row[:2]) >= 0 and min(row[2:]) > 0


def run():
    path = Path(__file__).with_name("certificate.txt")
    rows = iter(
        [int(x) for x in line.split()] for line in path.read_text().splitlines()
    )
    count = 0
    for i, j in boxes():
        assert next(rows) == [i, j]
        z = next(rows)
        compare(i, j, z)
        for segment in pairwise(SEG):
            local(i, j, z, next(rows), segment)
        count += 1
    assert next(rows, None) is None
    print(
        "boxes",
        count,
        "lambda intervals",
        len(SEG) - 1,
        "distinct state or difference rows",
        len(DIFF),
    )


if __name__ == "__main__":
    run()
