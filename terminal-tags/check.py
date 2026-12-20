"""Exact identities and finite counting probes for the large-tag transfer."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm


def carry():
    tested = negative = cancel = both = 0
    for d in range(2, 111):
        for a in range(1, d):
            if gcd(a, d) > 1:
                continue
            for p, q in combinations((5, 7, 11, 13), 2):
                u = F(a, d)
                i, j = p * u // 1, q * u // 1
                w = p * u - i
                v = q * u - j
                c = p * j - q * i
                assert q * w - p * v == c
                m = lcm(w.denominator, v.denominator)
                assert m == d
                assert (w + i) / p == (v + j) / q == u
                if gcd(p * q, m) == 1:
                    assert w.denominator == v.denominator == m
                elif m % (p * q) == 0:
                    both += 1
                else:
                    cancel += 1
                tested += 1
                negative += c < 0
    assert negative and both and cancel
    print("carries, negative, cancellation, double", tested, negative, cancel, both)


def strip():
    tested = planes = perturbed = 0
    for m in range(2, 26):
        for a, b in product(range(m), repeat=2):
            if gcd(m, a, b) > 1:
                continue
            for h, k in [(1, 1), (-1, 0), (0, 0), (2, -3), (5, 7)]:
                box = 9
                # Exact plane q a-p b=0 mod m, intersected with a strip.
                points = [
                    (p, q)
                    for p, q in product(range(-box, box + 1), repeat=2)
                    if (q * a - p * b) % m == 0 and abs(q * h - p * k) <= box
                ]
                tested += 1
                p, q = points[0]
                if not any(p * t - q * s for s, t in points):
                    continue
                assert (len(points) - 2) * m <= 8 * box * box
                assert (len(points) - 2) * m * max(abs(h), abs(k)) <= 8 * box * box
                assert all((p * t - q * s) % m == 0 for s, t in points)
                planes += 1
                perturbed += h != k
    assert planes and perturbed
    print("strips, rank two, perturbed", tested, planes, perturbed)


def occupancy():
    tests = multiple = high = 0
    for t in (61, 113, 179, 257):
        for m in range(2, 40, 3):
            for a in range(t):
                centers = {}
                visible = set()
                for d in range(1, m + 1):
                    v = round(F(d * a, t))
                    if abs(d * a - t * v) <= m:
                        centers[F(v, d)] = centers.get(F(v, d), 0) + 1
                        if gcd(d, v) == 1:
                            visible.add(d)
                assert len(visible) <= 2 + 8 * m * m // t
                after = sum(centers.values()) - max(centers.values(), default=0)
                assert after >= len(visible) - 1
                tests += 1
                multiple += len(visible) >= 2
                high += len(visible) >= 5 and max(centers.values()) >= 2
    assert multiple and high
    print("occupancy samples, multiple, high", tests, multiple, high)


def scales():
    # Integers are exponents with unit coefficient in a common base.
    n = 40
    bands = terminal = selection = 0
    for p in range(2, n // 2):
        for d in range(1, p + 1):
            for h in range(2 * p):
                if h + 2 * p >= 4 * d:
                    continue
                t = n + h - d
                k = h + 2 * p
                for ell in range(p + 1):
                    w = h + 2 * ell - 2 * d
                    if w < 0:
                        continue
                    assert w < 2 * d and w + d < t
                    assert 3 * w - 2 * t == (w - 2 * d) + 2 * (w + d - t) < 0
                    assert 2 * w - t - d == (w - 2 * d) + (w + d - t) < 0
                    for cost in range(w + 1):
                        assert cost - max(0, 2 * cost - t) > w + cost - t
                        bands += 1
                    for level in range(p + 1):
                        j = h + 2 * level
                        edge = 2 * p - ell
                        assert j + w - 2 * t == 2 * (level + ell - n) < 0
                        assert edge + j + w + d - t - level == k + ell + level - n < k
                        selection += 1
                        terminal += p == d
    print("occupancy gaps, level identities, equal scales", bands, selection, terminal)


if __name__ == "__main__":
    carry()
    strip()
    occupancy()
    scales()
