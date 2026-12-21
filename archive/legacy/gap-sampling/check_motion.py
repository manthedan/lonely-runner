"""Exact interval sweeps for the displacement comparison."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, pairwise, permutations
from math import gcd


def centers(labels, n):
    election = {}
    for label in sorted(labels):
        for j in range(label):
            election.setdefault(Q(j, label), Q(1, n * label))
    return election


def dist(x, y):
    d = abs(x - y)
    return min(d, 1 - d)


def check(n, a, b):
    m = max(b)
    front, back = centers(a, n), centers(b, n)
    width = Q(1, n * m)
    w = (
        2
        * width
        * sum(
            all(dist(x, y) > r + s + width for y, s in front.items())
            for x, r in back.items()
        )
    )
    eps = Q(4, n * n) * sum(
        min(3, Q(n * gcd(v, u), max(v, u))) for v, u in permutations(b, 2)
    )
    h = (w - eps) / 8 if w > eps else Q(1, 4)
    shift = h * width
    changes = defaultdict(lambda: [0] * 4)

    def add(start, end, kind):
        assert 0 < end - start < 1
        start %= 1
        end %= 1
        if start > end:
            changes[0][kind] += 1
        changes[start][kind] += 1
        changes[end][kind] -= 1

    for x, r in front.items():
        add(x - r, x + r, 0)
        add(x - r - shift, x + r - shift, 1)
    for x, r in back.items():
        add(x - r, x + r, 2)
        add(x - r - shift, x - r, 3)
        add(x + r - shift, x + r, 3)

    changes[0]
    changes[1]
    edges = sorted(changes)
    stats = [0] * 4
    mass = defaultdict(Q)
    pair = exposure = single = Q(0)
    for left, right in pairwise(edges):
        stats = [x + y for x, y in zip(stats, changes[left])]
        p, s, count, t = stats
        assert min(stats) >= 0
        length = right - left
        if p == 0:
            mass[count] += length
            if s == 0:
                exposure += t * length
                if t == 1:
                    single += length
        pair += t * (t - 1) * length
    assert pair <= 4 * h * h + eps * h
    assert exposure >= h * w
    assert single >= h * (w - eps) - 4 * h * h
    noncritical = sum(v for k, v in mass.items() if k not in (1, 4))
    assert 2 * noncritical >= single
    score = sum(v / (1 + k) for k, v in mass.items())
    upper = sum(v * (k * (k - 1) - 9 * k + 34) / 50 for k, v in mass.items())
    assert score <= upper + mass[0] * Q(33, 100) - max(0, w - eps) ** 2 * Q(1, 3200)
    return len(edges) - 1, w > eps


if __name__ == "__main__":
    samples = []
    for r in range(1, 7):
        for later in combinations(range(2, 8), r):
            samples.append(check(max(r, 3), [], later))
            samples.append(check(max(r + 1, 3), [1], later))
    for r in range(2, 5):
        for later in combinations([79, 83, 89, 97], r):
            samples.append(check(r + 1, [1], later))
            samples.append(check(r + 1, [], later))
    print(
        "List pairs",
        len(samples),
        "cells",
        sum(x for x, y in samples),
        "positive corrections",
        sum(y for x, y in samples),
    )
