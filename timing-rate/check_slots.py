"""Exact checks of translated centers and the required multiplicity bound."""

import itertools
from fractions import Fraction
from math import floor


def valuation(n, p):
    a = 0
    while n and n % p == 0:
        n //= p
        a += 1
    return a


def labels_at_hit(t, u, labels, N):
    out = {}
    for v in labels:
        k = floor((t - u) * v + Fraction(1, 2))
        z = u + Fraction(k, v)
        if abs((t - z) * v) <= Fraction(1, N):
            out.setdefault(z, []).append(v)
            assert abs(t - z) <= Fraction(1, N * v)
            assert ((z - u) * v).denominator == 1
    return out


slots = same = highs = unique = 0
for p in (2, 3, 5):
    for m, n in itertools.product(range(3), range(1, 4)):
        labels = sorted(
            {a * p**e for a in (1, 2, 3, 5, 7) if a % p for e in range(m + n + 2)}
        )
        N = len(labels) + 1
        for k in range(11):
            t = Fraction(13 * k + 1, 151)
            ordinary = labels_at_hit(t, 0, labels, N)
            records = []
            for j in range(p**n):
                u = Fraction(j, p ** (m + n))
                hits = labels_at_hit(t, u, labels, N)
                slots += 1
                for z, choices in hits.items():
                    v0 = choices[0]
                    assert all(v0 <= v for v in choices)
                    for v in choices:
                        a = v * z
                        assert a.denominator == p ** valuation(a.denominator, p)
                        assert (a - u * v).denominator == 1
                        if valuation(v, p) >= m + n:
                            assert v in ordinary[z]
                            highs += 1
                    records.append((j, z, v0))
                for z, choices in ordinary.items():
                    for v in choices:
                        if valuation(v, p) >= m + n:
                            assert v in hits[z]
            for J in range(n + 1):
                centers = {}
                for j, z, v in records:
                    if abs(valuation(v, p) - m) <= J:
                        centers.setdefault(z, []).append(j)
                for z, js in centers.items():
                    assert len(js) <= p**J
                    assert len({j % p ** (n - J) for j in js}) == 1
                    unique += 1
                    if len(js) > 1:
                        same += 1
print("translated slots", slots, "high incidences", highs)
print("center tests", unique, "with repetitions", same)
assert same and highs
