"""Exact checks on common-start lists, finite histories and control probabilities."""

from fractions import Fraction as F
from itertools import product
from math import ceil, floor


def union_length(intervals):
    right = total = F()
    for a, b in sorted(intervals):
        if right < b:
            total += b - max(a, right)
            right = b
    return total


def missed(vs, n, shifts):
    intervals = []
    for v, shift in zip(vs, shifts):
        for j in range(-1, v + 2):
            left, right = (j + shift - F(1, n)) / v, (j + shift + F(1, n)) / v
            if right > 0 and left < 1:
                intervals.append((max(0, left), min(1, right)))
    return 1 - union_length(intervals)


def scoring_intervals(v, n, scale, d, q, delta):
    x = F(v, scale)
    a = max(-1 / x, q)
    b = min(1 / x, q + delta / x)
    if a >= b:
        return []
    a /= n * scale
    b /= n * scale
    out = []
    for j in range(floor(-v * b), ceil(v * (d - a)) + 1):
        left, right = F(j, v) + a, F(j, v) + b
        if right > 0 and left < d:
            out.append((max(0, left), min(d, right)))
    expected = d * v * (b - a)
    assert sum(right - left for left, right in out) == expected
    assert expected <= d * delta / n
    return out


tight = 0
for n, g in product(range(3, 25), (1, 2, 5, 11)):
    vs = tuple(g * i for i in range(1, n))
    assert missed(vs, n, (0,) * len(vs)) == 0
    assert all(v % g == 0 and v // g <= n for v in vs)
    tight += 1
# Arbitrary translates need not have the same missed measure as common starts.
assert missed((1, 2), 3, (0, 0)) == 0
assert missed((1, 2), 3, (0, F(1, 2))) > 0
print(tight, "tight grids and a different translated missed measure")

trials = speeds = 0
for n in (5, 9, 17):
    for vs in (
        tuple(range(1, n)),
        tuple(2**i for i in range(min(7, n))),
        (3, 7, 21, 35),
    ):
        for d, scale, q, delta in product(
            (1, 2, 5), (3, 13), (F(-2), F(-1, 5), F(1, 3)), (F(1, 10), F(2, 3))
        ):
            intervals = []
            for v in vs:
                intervals.extend(scoring_intervals(v, n, scale, d, q, delta))
                x = F(v, scale)
                us = [F(j, d * v) for j in range(3)]
                times = [n * scale * (F(2, 7) - u) for u in us]
                assert times[0] - times[1] == times[1] - times[2] == n / (d * x)
                speeds += 1
            assert union_length(intervals) / d <= len(vs) * delta / n
            trials += 1
print(trials, "independent control bounds and", speeds, "center spacings")
