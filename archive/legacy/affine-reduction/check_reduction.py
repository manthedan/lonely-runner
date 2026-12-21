"""Exact section integrals, direction substitutions, and shrinking-radius elections."""

from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import gcd

if not __debug__:
    raise RuntimeError("Run without -O")


def length(arcs):
    last = total = F(0)
    for lo, hi in sorted(arcs):
        lo, hi = max(0, lo), min(1, hi)
        total += max(0, hi - max(lo, last))
        last = max(last, hi)
    return total


def section_area(horizontal, rows):
    # Vertical endpoints v=m*u+c. The uncovered length is affine between
    # successive exchanges of endpoints, including the two clipping endpoints.
    intervals = []
    endpoints = {(F(0), F(i)) for i in (0, 1)}
    for a, b, arcs in rows:
        assert b > 0
        for lo, hi in arcs:
            for k in range(min(0, a) - 1, max(0, a) + b + 1):
                lower = (F(-a, b), (lo + k) / b)
                upper = (F(-a, b), (hi + k) / b)
                intervals.append((lower, upper))
                endpoints.update([lower, upper])
    breaks = {z for arc in horizontal for z in arc}
    for (m, c), (n, d) in combinations(endpoints, 2):
        if m != n and 0 < (d - c) / (m - n) < 1:
            breaks.add((d - c) / (m - n))
    breaks = sorted(breaks | {F(0), F(1)})
    area = F(0)
    for left, right in pairwise(breaks):
        u = (left + right) / 2
        if any(lo < u < hi for lo, hi in horizontal):
            covered = length((m * u + c, n * u + d) for (m, c), (n, d) in intervals)
            area += (right - left) * (1 - covered)
    return area


def widths(rows):
    groups = {}
    for a, b, arcs in rows:
        q = gcd(a, b)
        group = groups.setdefault((a // q, b // q), [])
        group.extend(((lo + j) / q, (hi + j) / q) for lo, hi in arcs for j in range(q))
    return list(map(length, groups.values()))


def psi(x, s):
    return x * (1 - s) if s <= 1 - x else max(0, 1 + x - s) ** 2 * F(1, 4)


def areas():
    half = F(1, 2)
    horizontal = (
        [(F(0), F(1))],
        [(F(0), F(1, 7)), (half, F(5, 6))],
        [(F(1, 6), F(3, 4))],
    )
    sets = (
        [(F(0), F(1, 8)), (F(7, 8), F(1))],
        [(F(1, 7), F(2, 7))],
        [(F(1, 6), F(2, 3))],
    )
    cases = (
        [(1, 2)],
        [(-1, 1), (2, 1)],
        [(0, 1), (0, 2), (1, 1)],
        [(-1, 1), (-2, 2), (1, 2), (0, 1)],
    )
    total = equal = 0
    for h in horizontal:
        x = length(h)
        for forms in cases:
            for arcs in product(sets, repeat=len(forms)):
                rows = [(a, b, i) for (a, b), i in zip(forms, arcs)]
                result = section_area(h, rows)
                w = widths(rows)
                s = 1 - x + sum(w)
                b = max(1 - x, max(w), half * s)
                bound = max(0, 1 - b) * max(0, 1 - s + b)
                assert result >= bound >= psi(x, sum(w)) - half**2 * max(w) ** 2
                if x == 1 and len(forms) == 1:
                    assert result == psi(x, sum(w)) - half**2 * max(w) ** 2
                total += 1
                equal += result == bound
    print(f"{total} exact section integrals, {equal} equalities in the width bound")


def directions():
    count = 0
    for d, r in [(1, 1), (1, 2), (2, 2), (2, 3), (4, 1)]:
        t = 5
        forms = []
        for v in product((-1, 0, 1), repeat=d + r):
            if next((z for z in v[d:] if z), 0) != 1:
                continue
            p = sum(t**i * y for i, y in enumerate(v))
            q = sum(t ** ((i + 1) * (d + r)) * y for i, y in enumerate(v[d:]))
            assert q != 0
            forms.append((p, q))
        for (p, q), (a, b) in combinations(forms, 2):
            assert p * b != a * q
            count += 1
    print(f"{count} transverse pairs after substitution")


def elections():
    total = 0
    n = 19
    for size in range(1, 6):
        for labels in combinations(range(1, 10), size):
            elected = {}
            for m in labels:
                for j in range(m):
                    elected.setdefault(F(j, m), m)
            w = sum(F(2, n * m) for m in elected.values())
            assert w <= F(2 * size, n)
            for scale in (F(1), F(1, 2), F(2, 5)):
                arms = [(F(0), scale / n), (1 - scale / n, F(1))]
                merged = widths([(m, m, arms) for m in labels])
                assert merged == [scale * w]
                total += 1
    print(f"{total} elections at three radii")


def endpoints():
    def f(y):
        return 2 * y - 1 - y**4 / 2

    assert f(1 - F("0.482001")) < 0 < f(1 - F("0.482000"))
    x = F("0.482001")
    left = (1 - x) ** 2 - (2 * F("0.24175") - x) ** 2
    assert left > 0 and left**2 > 2 - 4 * x
    assert x - F("0.4725") > F("0.0095")
    assert F(1, 2) - F("2.5e-13") == (2 - (1 + F("1e-6") ** 2 / 2)) / 2
    print("f(0.482001) > 0.24175, coverage cut 1/2 - 2.5e-13")
    print("0.482000 < 1 - y_* < 0.482001")


if __name__ == "__main__":
    directions()
    areas()
    elections()
    endpoints()
