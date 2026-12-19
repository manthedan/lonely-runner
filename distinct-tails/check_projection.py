"""Exact finite tests of the class projection and the first stopping event."""

from fractions import Fraction as F
from itertools import pairwise
from math import gcd


def val(a, p):
    assert a
    j = 0
    while a % p == 0:
        a //= p
        j += 1
    return j


def hits(rows, t, radius):
    out = {}
    for v in sorted(rows):
        m = (t * v + F(1, 2)) // 1
        if abs(t * v - m) <= radius:
            out.setdefault(F(m, v) % 1, []).append((v, m))
    return out


def data(rows, p, t, radius):
    pairs = hits(rows, t, radius)
    counts = [0] * (max(val(v, p) for v in rows) + 1)
    for offered in pairs.values():
        counts[max(val(v, p) for v, m in offered)] += 1
    return counts


def run(rows, p, r, limit):
    total = [0] * 5
    classes = {}
    for v in rows:
        classes.setdefault(val(v, p), []).append(v)
    steps = sorted(classes, reverse=True)
    period = p ** (max(steps) + 1)
    ends = {F(0), F(1, period)}
    for v in rows:
        for m in range(v):
            for dx in (-r, r):
                ends.add(((m + dx) / v) % F(1, period))
    ends = sorted(ends)
    for a, b in list(pairwise(ends))[::11]:
        base = (a + b) / 2
        times = [base + F(i, period) for i in range(period)]
        assignments = [data(rows, p, t, r) for t in times]
        proj = {}
        for j in steps:
            own = classes[j]
            step = period // p ** (j + 1)
            larger = [len(hits(own, t, r)) for t in times]
            proj[j] = []
            for i, t in enumerate(times):
                assert assignments[i][j] == assignments[(i + p * step) % period][j]
                assert larger[i] == larger[(i + p * step) % period]
                small = hits([p * v for v in own], t, p * r)
                for z, offered in small.items():
                    accepted = []
                    for pv, m in offered:
                        v = pv // p
                        keep = all(m * (w // p**j) % (v // p**j) for w in own if w < v)
                        if keep:
                            accepted.append((pv, m))
                    assert accepted == [offered[0]]
                numerator = sum(larger[(i + k * step) % period] for k in range(p))
                assert numerator == len(small)
                proj[j].append(F(numerator, p))
                total[0] += 1
                total[1] += sum(len(a) for a in small.values())

        products = []
        for i, t in enumerate(times):
            seen = set()
            all_counts = {}
            ratio = F(1)
            past = 0
            for j in steps:
                for z, offered in hits([p * v for v in classes[j]], t, p * r).items():
                    pv, m = offered[0]
                    d = val(gcd(m, p ** (j + 1)), p)
                    assert val(z.denominator, p) == j + 1 - d
                    assert (z, d) not in seen
                    seen.add((z, d))
                    all_counts[z] = 1 + all_counts.get(z, 0)
                    total[2] += 1
                z = min(limit, assignments[i][j])
                if past >= limit:
                    ratio *= (limit + z) / (limit + proj[j][i])
                past += z
            if past >= limit:
                products.append(ratio)
                total[3] += 1
            total[4] += sum(n > 1 for n in all_counts.values())
        assert sum(products) <= len(products)
    return total


totals = [0] * 5
for p, rows, r, limit in (
    (2, [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 25, 27], F(1, 6), 2),
    (3, [1, 2, 3, 4, 6, 9, 10, 15, 18, 21, 27, 28, 32], F(1, 9), 3),
    (5, [1, 2, 3, 4, 5, 6, 7, 9, 10, 15, 20, 25, 29, 41], F(1, 11), 2),
):
    totals = [x + y for x, y in zip(totals, run(rows, p, r, limit))]
assert min(totals) > 0
print("projection", *totals)
