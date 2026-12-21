"""Exact finite checks for the determinant, short paths and rational arcs."""

from fractions import Fraction as F
from itertools import pairwise, product
from math import floor, gcd
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def measured(v, n):
    # Integrate directly on the partition of the time circle by hit endpoints.
    edges = {F(0), F(1)}
    for w in v:
        for m in range(w):
            for sign in (-1, 1):
                edges.add(F(m * n + sign, w * n) % 1)
    edges = sorted(edges)
    total = F(0)
    for left, right in pairwise(edges):
        t = (left + right) / 2
        centers = set()
        for w in v:
            m = floor(w * t + F(1, 2))
            if abs(w * t - m) * n > 1:
                break
            centers.add(F(m, w) % 1)
        if len(centers) == 3:
            total += right - left
    return total


def determinant(v, n):
    # Formula (3) of speed-energy. Use the largest speed as upper endpoint.
    g = gcd(*v)
    w = tuple(i // g for i in v)
    h = F(max(w), n)
    x = tuple(i / (n * h) for i in w)
    norm2 = sum(i * i for i in x)
    cap = floor(2 * h)
    total = F(0)
    for b, c in product(range(-cap, cap + 1), repeat=2):
        if b * c == 0:
            continue
        a, rem = divmod(-b * w[1] - c * w[2], w[0])
        if rem or a == 0 or abs(a) > cap:
            continue
        p = (a, b, c)
        z = [
            (x[i - 2] * p[i - 1] - x[i - 1] * p[i - 2]) / (h * norm2) for i in range(3)
        ]
        left = max((-1 - y) / j for y, j in zip(z, x))
        right = min((1 - y) / j for y, j in zip(z, x))
        total += max(0, right - left)
    return total / (n * n * h)


def check_triples():
    rng = Random(31219)
    positive = 0
    count = 240
    for i in range(count):
        n = rng.randint(5, 13)
        triple = [rng.randint(1, 3 * n) for _ in range(3)]
        v = [(i % 3 + 1) * w for w in triple]
        answer = measured(v, n)
        assert answer == determinant(v, n)
        positive += answer > 0
    assert 0 < positive < count
    print("Exact triple moments", count, "positive", positive)


def check_slopes():
    count = 0
    for x in (6, 10, 14):
        z = 64 * x**3
        for q in range(2, 10):
            for a, b in product(range(1, q), repeat=2):
                # Exact rational endpoints with small displacements.
                u = F(a, q) + F(1, 2 * z)
                v = F(b, q) - F(1, 2 * z)
                pts = {}
                for i, j in product(range(x, 2 * x + 1), repeat=2):
                    n = floor(i * u - j * v + F(1, 2))
                    err = i * u - j * v - n
                    if abs(err) > 2 * x / z or gcd(i, j, n) > 1:
                        continue
                    t = F(i, j)
                    assert t not in pts
                    pts[t] = (i, j, n, err / j)
                if len(pts) < 2:
                    continue
                rows = sorted(pts.items())
                l, r = rows[0], rows[-1]
                for s, row in rows:
                    assert (r[0] - l[0]) * (row[3] - l[1][3]) == (s - l[0]) * (
                        r[1][3] - l[1][3]
                    )

                # Total variation in the normalized box is at most 4.
                def gap(pair, z=z):
                    left, right = pair
                    return right[0] - left[0] + z * abs(right[1][3] - left[1][3])

                first, second = min(pairwise(rows), key=gap)
                i, j, n, _ = first[1]
                k, h, m, _ = second[1]
                delta = i * h - j * k
                bound = F(16 * x * x, len(rows) - 1)
                assert 0 < abs(delta) <= bound
                assert abs(delta * u - n * h + m * j) * z <= bound
                count += 1
    assert count > 100
    print("Slope and approximation tests", count)


def check_lengths():
    # Integers in units of 1/d, with (8) relaxed by setting a=0.
    d = 48
    totals = [0, 0, 0]
    for z in range(d // 2 + 1):
        for p in range(z, d - z + 1):
            for b in range(p - z + 1):
                for w in range(1, d - z - b + 1):
                    if 2 * w > p:
                        j = 2
                    elif 3 * w > b:
                        j = 3
                    else:
                        j = 1 + b // w
                    totals[min(2, j - 2)] += 1
                    assert j * w <= 2 * d and 3 * j * w + z + b <= 6 * d
                    base = (3 - j) * (p - b) + b
                    assert base < j * w
                    assert base + j * w <= 3 * d - z - b
    assert min(totals) > 0
    print("Length choices for two, three and longer paths", *totals)


def check_mixed():
    # Check logarithms using integer multiples of the exponents.
    count = 0
    for q, qp, h, hp, k, r, u in product(
        range(4), range(4), range(-2, 4), range(-2, 4), range(3), range(1, 7), range(5)
    ):
        y = k + r - hp
        t = h - k
        lam = qp + h - q - hp
        b = min(0, -y) - 1
        # Four times the exponent of the square-root term after Holder.
        a4 = b + 2 * y - t - 2 * (q + qp) - 2 * abs(lam - u)
        assert a4 <= b + 3 * y - r - u
        c8 = 8 * b + 3 * (r + u)
        # Forty times the exponent of the 3/5, 2/5 interpolation.
        assert 6 * a4 + 2 * c8 <= 4 * b
        count += 1
    print("Mixed interpolation tests", count)


check_triples()
check_slopes()
check_lengths()
check_mixed()
