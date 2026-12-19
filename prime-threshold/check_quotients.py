"""Exact cell comparisons, marginal caps and reconstruction counts."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd


def trim(value, anchor):
    while (g := gcd(value, anchor)) > 1:
        value //= g
    return value


def cell(x, y, d, h):
    return (y * pow(d, -1, x) % x, h * y // (x * d))


def compare(h):
    comparisons, nonzero, caps = 0, 0, 0
    for x in range(2, 14):
        fibers = defaultdict(list)
        before = defaultdict(Fraction)
        after = defaultdict(Fraction)
        for y, c in product(range(1, 5 * x + 1), range(1, h + 1)):
            d = trim(c, x)
            w = 1 + (7 * y + 3 * c) % 5
            fibers[cell(x, y, d, h)].append((y, c, d, w))
            for n in range(1, h + 1):
                if c % n == 0:
                    before[y, n] += w
        for points in fibers.values():
            total = sum(t[-1] for t in points)
            f = gcd(*(t[-2] for t in points))
            for left, right in product(points, repeat=2):
                y1, c1, d1, w1 = left
                y2, _c2, d2, w2 = right
                b, r = d2 // f, d1 // f
                diff = b * y1 - r * y2
                assert diff % x == 0
                assert abs(diff) * h * f < d1 * d2 * x
                comparisons += 1
                if diff:
                    nonzero += 1
                for n in range(1, r + 1):
                    if r % n == 0:
                        assert c1 % n == 0
                        after[y1, n] += Fraction(w1 * w2, total)
        for setting, w in after.items():
            assert w <= before[setting]
            caps += 1
    assert nonzero > 0
    print(
        "Cell pairs",
        comparisons,
        "nonzero anchor coefficients",
        nonzero,
        "cap comparisons",
        caps,
    )


def reconstruction(h):
    cases, groups, nonunits = 0, 0, 0
    for x in range(2, 23):
        projections = defaultdict(set)
        indices = defaultdict(set)
        for y, z, c in product(range(1, x + 1), range(1, x + 1), range(1, h + 1)):
            d = trim(c, x)
            residue, bin_no = cell(x, y, d, h)
            for b in range(-h, h + 1):
                if not b or (b * y + c * z) % x:
                    continue
                a = -(b * y + c * z) // x
                if not 1 <= abs(a) <= h:
                    continue
                assert (b * residue + (c // d) * z) % x == 0
                assert (c * z) % gcd(b, x) == 0
                assert abs(b * y + c * z) <= h * x
                projections[z, b, c // d, d].add((residue, bin_no))
                indices[d, residue, bin_no].add(y)
                cases += 1
                nonunits += int(gcd(b, x) > 1)
        for (_, b, _, d), cells in projections.items():
            assert len({v[0] for v in cells}) <= gcd(b, x)
            assert len({v[1] for v in cells}) <= 2 + (2 * h * h) // (abs(b) * d)
            groups += 1
        assert all(len(items) == 1 for items in indices.values())
    assert cases > nonunits > 0
    print("Reconstructions", cases, "nonunit multipliers", nonunits, "groups", groups)


if __name__ == "__main__":
    compare(15)
    reconstruction(12)
