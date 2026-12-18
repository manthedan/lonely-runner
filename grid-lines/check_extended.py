"""Exact examples for the two-line packing at C = 8/3."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import ceil, floor, gcd

if not __debug__:
    raise RuntimeError("Enable assertions")

C = F(8, 3)


def parity(n):
    return ((n & -n).bit_length() - 1) % 2


def choices(x, three):
    if x < F(1, 3):
        return 2
    if F(4, 9) < x < F(2, 3) and not three:
        return 4
    return 3


def geometry():
    totals = [0, 0, 0]
    for j in range(360):
        x = F(2 * j + 1, 720)
        for three in (True, False):
            first = F(1, 6) < x < F(1, 3)
            second = F(4, 9) < x < F(2, 3) and three
            if first:
                y = 3 - 2 * x - F(1, 10_000)
                z = F(1, 3) + F(1, 10_000_000)
                assert F(7, 3) < y < C
            elif second:
                y = C - x + F(1, 10_000)
                z = F(1, 4) + F(1, 10_000_000)
                assert 2 < y < F(7, 3)
            else:
                low = F(0)
                if x < F(1, 6):
                    low = F(1, 3)
                elif x < F(4, 9):
                    low = F(1, 4)
                elif x < F(7, 12):
                    low = F(1, 5)
                upper = (1 - x) / (C - x)
                assert low < upper
                z = (low + upper) / 2
                y = (C + (1 - x) / z + x) / 2
            assert 0 < z < 1 and x + C * z < 2
            assert floor(min(C / x, 1 / z)) <= choices(x, three)
            left = (1 - x) / z
            right = min(C, (1 + x) / z)
            hits = range(ceil((left - y) / x), floor((right - y) / x) + 1)
            assert list(hits) == ([0] if first or second else [])
            totals[int(first) + 2 * int(second)] += 1
    print("One line, first patch, second patch", *totals)


def images():
    count = 0
    for n in (143, 311, 727, 5003, 9991):
        seen = set()
        for m in range(1, n):
            if parity(m):
                continue
            for k in range(1, choices(F(m, n), m % 3 == 0) + 1):
                u = k * m
                assert u not in seen
                if u > 2 * n:
                    assert gcd(u, 6) != 1 and parity(u) == 0
                seen.add(u)
        count += len(seen)
    print("Disjoint primary images", count)


def coupling():
    count = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        grid = []
        for a in range(p):
            row = []
            for b in range(p):
                if not a and not b:
                    row.append(F(0))
                elif not a or not b:
                    row.append(F(p, p - 1))
                else:
                    row.append(F(p * (p - 2), (p - 1) ** 2))
            grid.append(row)
        assert all(sum(row) == p for row in grid)
        assert all(sum(col) == p for col in zip(*grid))
        assert sum(abs(x - 1) for row in grid for x in row) == 4
        count += p**2
    odd_valuation = F(1, 4) / (1 - F(1, 4))
    even_valuation = 1 - odd_valuation
    unit = F(1, 2)
    even_primary = 1 - unit / even_valuation
    assert even_primary == F(1, 4)
    for slot, slope, amount, allowed, even_second in [
        (even_valuation, 2, odd_valuation, F(2, 3), F(1, 2)),
        (even_valuation / 3, 1, odd_valuation * F(2, 3), F(5, 9), F(2, 5)),
    ]:
        assert amount + unit * F(2, 3) == allowed
        assert amount / allowed == even_second
        assert even_primary + even_second <= 1
        assert 2 * slot / slope <= allowed
    print("Local coupling entries", count)


def bonferroni(values):
    s = h = g = 0
    for v in values:
        g += v * h
        h += v * s
        s += v
    return 1 - s + h - g


def probability():
    patterns = 0
    for values in product(range(3), repeat=8):
        excess = bonferroni(values) - int(not any(values))
        expected = int(values.count(2) == 2 and 1 not in values)
        assert max(0, excess) == expected
        patterns += 1
    checks = 0
    for values in combinations_with_replacement(range(10), 8):
        if sum(values) > 18:
            continue
        s = F(sum(values), 12)
        lower = bonferroni(F(x, 12) for x in values)
        assert lower >= (F(7, 48) if s <= F(7, 6) else F(1, 16))
        assert lower - min(s / 2, F(3, 2) - s) ** 2 / 2 >= F(1, 144)
        checks += 1
    assert F(1, 16) - F(1, 18) == F(1, 144)
    assert F(7, 48) - F(1, 8) > F(1, 144)
    print("Indicator patterns and probability vectors", patterns, checks)


if __name__ == "__main__":
    geometry()
    images()
    coupling()
    probability()
