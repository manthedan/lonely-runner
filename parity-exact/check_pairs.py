"""Independent geometric checks of Section 6 of one.md.

Coordinates and masses are integers with common mass denominator d.
Measure the slice at height one by filling from the two opposite slope ends.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


def slice_at_one(entries, d):
    ordered = sorted((Fraction(x, y), w * y) for x, y, w in entries if y)
    assert sum(w for _, w in ordered) > d

    def allocate(order):
        need = d
        value = 0
        for slope, w in order:
            take = min(need, w)
            value += take * slope
            need -= take
            if not need:
                return value
        raise AssertionError

    return (
        allocate(ordered),
        allocate(reversed(ordered)) + sum(w * x for x, y, w in entries if not y),
    )


def check_row(a, d, plane, off, counts):
    mass = sum(w for x, y, w in plane)
    assert 2 * d <= mass < 3 * d
    assert mass + sum(w for x, y, w in off) == 3 * d
    assert all(w < d for _, _, w in plane)
    assert all(x % a == 0 for x, y, w in plane)
    assert all(x > 0 or y > 0 for x, y, w in plane + off)
    assert all(
        x * y1 != x1 * y
        for i, (x, y, w) in enumerate(plane)
        for x1, y1, w1 in plane[:i]
    )
    height = sum(w * y for x, y, w in plane + off)
    assert height <= 2 * d
    b0 = sum(w for x, y, w in off if x % a == 0)
    assert (a - 1) * b0 <= mass - 2 * d
    bstar = sum(w for x, y, w in off if y and x % a == 0)
    lo, hi = slice_at_one(plane + off, d)
    lower = (a + 1) * d + (a - 1) * (mass - 2 * d) - bstar
    assert hi - lo >= lower >= (a + 1) * d
    counts["rows"] += 1
    counts["higher labels"] += any(y > 1 for x, y, w in plane + off)
    if hi - lo > (a + 1) * d:
        return
    counts["sharp"] += 1
    if not any(y for x, y, w in off):
        assert mass == 2 * d and all(x == 1 for x, y, w in off)
        return
    assert a == 2 and height == 2 * d
    labels = {(x, y) for x, y, w in off if y}
    assert len(labels) == 1
    x0, n0 = labels.pop()
    assert n0 == 1 and x0 % 2
    sheared = {(x + (1 - x0) * y, y) for x, y, w in plane}
    assert sheared <= {(2, 0), (0, 1), (2, 1), (2, 2)}
    if not lo % d:
        assert sheared == {(2, 0), (2, 1), (2, 2)}
        counts["integral endpoint"] += 1


def rows():
    counts = Counter()
    rng = Random(1427)
    # Include both sharp forms.
    for d in range(3, 11):
        for b, q in product(range(1, d), repeat=2):
            r = 2 * d - b - q
            if not 0 < r < d:
                continue
            plane = [(2, 0, b), (0, 1, q), (2, 1, r)]
            off = [(1, 0, d - b), (1, 1, b)]
            check_row(2, d, plane, off, counts)
            if q < b:
                plane = [(2, 0, b), (2, 2, q), (2, 1, r)]
                off = [(1, 0, d - b + q), (1, 1, b - q)]
                check_row(2, d, plane, off, counts)
    # Vary projected residues, capacities and heights, including b0 > 0.
    for a in range(2, 7):
        for d in (5, 7, 9):
            for _ in range(100000):
                mass = 2 * d + rng.randrange(d)
                beta = rng.randrange(1, d)
                s = rng.randrange(1, d)
                t = mass - beta - s
                if not 0 < t < d:
                    continue
                labels = [(rng.randint(-2, 2) * a, rng.randint(1, 2)) for _ in range(2)]
                (x1, y1), (x2, y2) = labels
                if x1 * y2 == x2 * y1:
                    continue
                plane = [(a, 0, beta), (x1, y1, s), (x2, y2, t)]
                off = [
                    (
                        rng.randint(-2, 2) * a + rng.randrange(1, a + 1),
                        rng.randrange(3),
                        1,
                    )
                    for _ in range(3 * d - mass)
                ]
                off = [(x if y else (x % a or a), y, w) for x, y, w in off]
                if sum(w * y for x, y, w in plane + off) > 2 * d:
                    continue
                if (a - 1) * sum(w for x, y, w in off if x % a == 0) > mass - 2 * d:
                    continue
                check_row(a, d, plane, off, counts)
    assert min(counts.values()) > 20
    return counts


def pairs():
    n = 0
    for a in range(2, 7):
        labels = [
            (x, y, plane)
            for x in range(-15, 16)
            for y in range(1, 7)
            for plane in (False, True)
            if not plane or x % a == 0
        ]
        for (x, y, p), (z, t, q) in product(labels, repeat=2):
            if p and q and x * t == y * z and min(y, t) == 1:
                continue
            c = a if p else int(x % a != 0)
            f = a if q else int(z % a != 0)
            assert abs(x * t - y * z) >= c * t + f * y - a * y * t
            n += 1
    return n


if __name__ == "__main__":
    print("Pair comparisons", pairs())
    print(rows())
