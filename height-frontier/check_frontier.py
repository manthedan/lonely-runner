"""Exact checks of the row thresholds, the envelope and the score constants."""

from fractions import Fraction as F
from itertools import pairwise
from math import comb, factorial


def rho(k):
    b = sum(
        (-1) ** j * comb(k, j) * (F(k, 2) - j) ** (k - 1) for j in range(k // 2 + 1)
    )
    return k / (F(k, 2) - factorial(k - 1) / (2 * b))


q = {k: rho(k) for k in range(4, 9)}
assert list(q.values()) == [
    F(16, 5),
    F(1150, 383),
    F(66, 23),
    F(82418, 29689),
    F(2416, 893),
]
endpoints = [
    F(5, 2),
    F(96, 37),
    F(47, 18),
    F(8050, 3067),
    F(8, 3),
    F(101112, 37331),
    F(227502, 83471),
    F(122407, 44160),
    F(18956140, 6835749),
    F(10425877, 3759298),
    F(11366405, 4097082),
]
beta = endpoints[-1]
assert beta == (11 + q[6] + q[7]) / 6
rows = [5, 5, 5, 6, 6, 7, 7, 7, 8, 8]
switches = {0, 3, 5, 8}


def formula(m, i):
    return [
        m / q[4],
        (15 * m - 30) / 11,
        3 * m - 7,
        m / q[5],
        (4 * m - 8) / q[5],
        m / q[6],
        (5 * m - 9) / (q[5] + q[6] - 1),
        (5 * m - 10) / (q[6] + 1),
        m / q[7],
        (6 * m - 11) / (q[6] + q[7]),
    ][i]


def cost(m, h, k):
    ell = 2 * h + 1 - m
    return (
        k * (1 - h) + 2 * ell + sum(min(ell, max(0, q[j] * h - m)) for j in range(4, k))
    )


def integral_cost(m, h, k):
    ell = 2 * h + 1 - m
    br = sorted(
        {0, ell} | {q[j] * h - m for j in range(4, k) if 0 < q[j] * h - m < ell}
    )
    area = k * (1 - h)
    for left, right in pairwise(br):
        s = min(
            [k - 2] + [j - 2 for j in range(4, k) if m + F(left + right, 2) > q[j] * h]
        )
        area += s * (right - left)
    return area


values = []
tests = 0
for i, k in enumerate(rows):
    l, r = endpoints[i : i + 2]
    assert l < r
    x, y = formula(l, i), formula(r, i)
    if i:
        assert x == formula(l, i - 1)
    for j in range(4, k):
        assert ((q[j] - 2) * x - 1) * ((q[j] - 2) * y - 1) >= 0
    assert (l + r) / 2 > q[k] * (x + y) / 2
    for m, h in [(l, x), (r, y)]:
        assert (m - 1) / 2 <= h <= 1
        assert q[k] * h <= m <= q[k - 1] * h
        if i in switches:
            assert m == q[k - 1] * h
            assert cost(m, h, k - 1) <= 1 <= cost(m, h, k)
        else:
            assert cost(m, h, k) == 1
        values.append((m, h))
    for d in range(101):
        m = l + (r - l) * d / 100
        h = formula(m, i)
        for j in range(4, 9):
            assert cost(m, h, j) == integral_cost(m, h, j)
            if m > q[j] * h:
                assert cost(m, h, j) >= 1
            tests += 1
        if m > F(5, 2):
            below = h - F(1, 10**9)
            assert min(cost(m, below, j) for j in range(4, 9) if m > q[j] * below) < 1
assert max((1 - h) / (beta - m) for m, h in values if m < beta) == F(3414235, 3108177)
assert max((m - h, m) for m, h in values) == (F(66, 37), F(96, 37))
assert 6 / (q[6] + q[7]) < F("1.063")
ep = F(1, 2**13)
assert beta - ep > endpoints[-2]
assert (beta - ep - 1) / 2 > F(".887")
assert (3 - beta + ep) / 2 < F(".113")
assert 1 - 2 * F("1.063") * ep > F(".887")
assert beta - ep - 2 > F(".774")
assert beta - 2 + F(".063") * ep < F(".775")
print(
    f"row thresholds {len(q)}, affine pieces {len(rows)}, integral comparisons {tests}"
)
print(f"height endpoint {beta}, maximum second exponent {F(66, 37)}")

s, r = F(21, 100), F(83, 200)
surplus = F(9461, 640000)
for m in [F(0), F(1), F(2)]:
    full = (
        (22 * m * m - 68 * m + 68) / 3
        + (4 - m) * s
        - F(11, 2) * s * s
        + (4 + m) * r
        - F(41, 6) * r * r
    )
    assert (
        full == 6 * m * m - 18 * m + 20 + F(4, 3) * (m - F(2677, 1600)) ** 2 + surplus
    )
for cost_bound, delta in [(F(".01450"), F(4, 10**8)), (F(".00927"), F(1, 10**6))]:
    assert surplus - F(32, 2**20) - cost_bound > 96 * 27 * 2 * delta
print(f"turnover surplus {surplus}, weight constants {F(4, 10**8)}, {F(1, 10**6)}")
