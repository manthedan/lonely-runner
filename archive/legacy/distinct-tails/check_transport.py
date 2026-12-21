"""Check the branch weights after a dilation, including the new least speeds."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations
from math import gcd


def val(v, p):
    assert v
    j = 0
    while v % p == 0:
        j += 1
        v //= p
    return j


def labels(rows, t, r):
    out = defaultdict(list)
    for v in sorted(rows):
        n = (t * v + F(1, 2)) // 1
        if abs(t * v - n) <= r:
            out[F(n, v)].append(v)
    return out


def check(rows, p, r, counters):
    vals = {v: val(v, p) for v in rows}
    for i in range(0, 37, 2):
        s = F(2 * i + 1, 74)
        dst = labels(rows, s, p * r)
        mass = defaultdict(F)
        for j in sorted(set(vals.values())):
            shifts = [k for k in range(p**j) if gcd(k, p**j) == 1]
            for u in shifts:
                for k in range(p):
                    t = (s - F(u, p**j) + k) / p
                    src = labels(rows, t, r)
                    mapped = {}
                    for z, candidates in src.items():
                        if max(vals[v] for v in candidates) != j:
                            continue
                        v = min(v for v in candidates if vals[v] == j)
                        a = p * z + F(u, p**j) - k
                        assert a not in mapped and v in dst[a]
                        assert val(a.denominator, p) == j
                        assert val(z.denominator, p) <= j
                        assert (
                            a.numerator
                            - u * (a.denominator // p**j)
                            + k * a.denominator
                        ) % p == 0
                        mapped[a] = (v, min(candidates))
                        counters[0] += 1
                    for a, b in permutations(mapped, 2):
                        v, w = dst[a][0], dst[b][0]
                        d = (b - a) * v * w / gcd(v, w)
                        assert d.denominator == 1 and d and d % p == 0
                        mass[a, b] += F(1, p * len(shifts))
                        counters[1] += 1
                        assert (v, w) == (mapped[a][0], mapped[b][0])
                        counters[2] += (v, w) != (mapped[a][1], mapped[b][1])
                        counters[3] += len(mapped) >= 3
                        counters[4] += j == 0
                        counters[5] += j > 0
        for m in mass.values():
            assert m <= F(1, p - 1)
            counters[6] += 1


counters = [0] * 7
for p in (2, 3, 5):
    check(range(1, 38), p, F(1, 2 * p + 1), counters)
assert min(counters) > 0, counters
print("transport", *counters)
