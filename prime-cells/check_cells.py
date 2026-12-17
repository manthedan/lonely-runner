"""Finite checks for product cells. These do not test the limiting arguments."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd


def check_exponents():
    count = 0
    for unit in (17, 30, 43, 80):
        for a in range(3 * unit // 4 + 1, unit + 1):
            for m in range(5 * unit // 2 + 1, 2 * a + unit + 1):
                limit = 2 * a + unit - m
                for f, u in product(range(limit // 2 + 1), repeat=2):
                    extra = max(0, 3 * a - 2 * f - u - m)
                    threshold = 2 * a - unit - f - extra
                    assert threshold == min(2 * a - unit - f, m - unit - a + f + u)
                    assert threshold >= m - 2 * unit
                    if f == u == 0:
                        assert threshold == a - max(unit - a, limit)
                    count += 1
    return count


def check_paths():
    counts = Counter()
    for x, h in product((3, 6, 11, 16, 25, 40), (4, 5, 8)):
        for sign in (1, -1):
            # Each ordered speed triple gets one relation if available.
            by_y = defaultdict(list)
            by_yb = defaultdict(list)
            for y in range(1, 3 * x + 12):
                for z in range(1, 3 * x + 12):
                    if x == y or x == z or y == z:
                        continue
                    for b, c in product(range(1, h + 1), repeat=2):
                        delta = b * y - sign * c * z
                        if delta % x or not 0 < abs(delta) <= h * x:
                            continue
                        by_y[y].append((b, c, z))
                        by_yb[y, b].append((c, z))
                        break
            seen = set()
            second_incidences = set()
            for (y, b), rows in by_yb.items():
                cell = b * y % x, b * y // (h * x)
                if cell in seen:
                    continue
                seen.add(cell)
                for c, z in rows:
                    right = sign * c * z
                    assert right % x == cell[0]
                    assert abs(right // (h * x) - cell[1]) <= 1
                    second_incidences.add((c, z, cell[1]))
            assert len(second_incidences) <= 3 * len(
                {(c, z) for c, z, _ in second_incidences}
            )
            counts["cell"] += len(seen)
            directions = defaultdict(set)
            for y, rows in by_y.items():
                # First edge only uses b, so keep one per distinct b.
                for b1, (b2, c, z) in product({row[0] for row in rows}, rows):
                    a = gcd(b1, b2)
                    d = gcd(c, 6)
                    p, q = (b1 // a) * (c // d), b2 // a
                    width = h * x
                    u = (b1 * y // width) * width + b1 * y % x
                    assert 0 <= b1 * y - u < width
                    assert (q * u - sign * p * d * z) % x == 0
                    assert abs(q * u - sign * p * d * z) <= width * (q + b1 // a)
                    assert gcd(p, q) <= gcd(c, b2)
                    directions[u, z, d].add((p, q))
                    counts["path"] += 1
            for (_, z, d), pairs in directions.items():
                for (p1, q1), (p2, q2) in product(pairs, repeat=2):
                    delta = p1 * q2 - p2 * q1
                    if delta == 0:
                        continue
                    mod = x // gcd(x, d * z)
                    assert delta % mod == 0
                    assert abs(Fraction(p1, q1) - Fraction(p2, q2)) >= Fraction(
                        mod, q1 * q2
                    )
                    counts["separation"] += 1
    return counts


if __name__ == "__main__":
    assert __debug__
    print("Cell exponents", check_exponents())
    print("Product cell checks", dict(sorted(check_paths().items())))
