"""Finite tests of the reductions for marked high-pair scores."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def denominator(values):
    return lcm(*(x.denominator for x in values))


def height(s, t):
    return max(abs(s), abs(t)) // gcd(s, t)


def clips():
    labels = [a for a in range(1, 57) if a % 7]
    incidence = Counter()
    accepted = [Counter() for _ in range(4)]
    checks = kept = 0
    for v in labels:
        for n in range(v):
            center = F(n, v)
            before = incidence[center]
            assert before == sum(w < v and w % (v // gcd(v, n)) == 0 for w in labels)
            for k, bucket in enumerate(accepted, 1):
                if before < k:
                    bucket[center] += 1
                    kept += 1
            incidence[center] += 1
            checks += 1
    for k, bucket in enumerate(accepted, 1):
        assert all(bucket[x] == min(k, j) for x, j in incidence.items())
    print("Clips", checks, len(incidence), kept)


def periods():
    checked = shifts = times = 0
    for v in ((1, 2, 3), (2, 3, 5), (1, 6, 7), (3, 7, 8)):
        for u, z, m in product(range(1, 5), range(1, 6), (2, 3, 4, 6)):
            if gcd(u, z) > 1:
                continue
            orig = tuple(u * j for j in v)
            scaled = tuple(z * j for j in v)
            for j, k in ((0, 1), (1, 2), (2, 0)):
                assert height(orig[j], orig[k]) == height(scaled[j], scaled[k])
            for n in ((0, 0, 0), (0, 1, -1), (1, 1, 1), (3, -2, 5)):
                for a in range(5):
                    t = F(a, 5)
                    s = F(u, z) * t
                    for i in range(3):
                        d = gcd(orig[i], m)
                        r = orig[i] * t - n[i]
                        assert r == scaled[i] * s - n[i]
                        moved = n[i] + z * m * orig[i]
                        assert moved == n[i] + u * m * scaled[i]
                        assert gcd(d, n[i]) == gcd(d, moved)
                        times += 1
                    shifts += 1
                orig_orbit = Counter(
                    tuple((n[i] + k * orig[i]) % gcd(orig[i], m) for i in range(3))
                    for k in range(z * m)
                )
                assert len(orig_orbit) == 1
                sc_orbit = Counter(
                    tuple((n[i] + k * scaled[i]) % gcd(orig[i], m) for i in range(3))
                    for k in range(u * m)
                )
                short = Counter(
                    tuple((n[i] + k * scaled[i]) % gcd(orig[i], m) for i in range(3))
                    for k in range(m)
                )
                assert sc_orbit == Counter({x: u * y for x, y in short.items()})
                checked += 1
    print("Periods", checked, shifts, times)


def matching():
    maps = indices = nonintegral = 0
    for y, z in product(product(range(-2, 3), repeat=2), repeat=2):
        d = det(y, z)
        if not d:
            continue
        x, w = (2, 1), (-1, 3)
        step = (11, 23)
        v = (step[0] * x[0] + step[1] * x[1], step[0] * w[0] + step[1] * w[1])
        partner = (F(v[0] * z[1] - v[1] * y[1], d), F(y[0] * v[1] - z[0] * v[0], d))
        maps += 1
        for q in product(range(-3, 4), repeat=2):
            a = F(det(q, z), d)
            b = F(det(y, q), d)
            row = (a * x[0] + b * w[0], a * x[1] + b * w[1])
            assert d % denominator(row) == 0
            assert (
                partner[0] * q[0] + partner[1] * q[1]
                == step[0] * row[0] + step[1] * row[1]
            )
            indices += 1
            nonintegral += denominator(row) > 1
    print("Matching", maps, indices, nonintegral)


def covers():
    # Assign one role in each product and charge discarded pairs.
    labels = range(19)
    total = lost = full = 0
    for n, m in product((2, 3, 4), (1, 2, 3)):
        hits = Counter()
        charged = set()
        for y in labels:
            if y >= 2 * n:
                continue
            box = y // n
            dropped_x = {(box + j) % 19 for j in range(m)}
            dropped_z = {(3 * box + j) % 19 for j in range(m)}
            for x, z in product(labels, repeat=2):
                if x in dropped_x or z in dropped_z:
                    if x in dropped_x:
                        charged.add((0, x, y))
                    if z in dropped_z:
                        charged.add((2, z, y))
                    continue
                hits[x, y, z] += 1
        for x in labels:
            part = x // n
            dropped_y = {2 * n + (part + j) % (19 - 2 * n) for j in range(m)}
            for y, z in product(range(2 * n, 19), labels):
                if y in dropped_y:
                    charged.add((1, x, y))
                    continue
                hits[x, y, z] += 1
        assert max(hits.values()) == 1
        assert len(charged) <= m * (2 * 2 * n + 19)
        assert len(labels) ** 3 - len(hits) <= len(labels) * len(charged)
        total += len(hits)
        lost += len(charged)
        full += len(labels) ** 3
    print("Charges", total, lost, full)


if __name__ == "__main__":
    clips()
    periods()
    matching()
    covers()
