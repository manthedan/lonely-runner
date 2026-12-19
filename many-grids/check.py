"""Finite arithmetic checks for the many-grid and local-label criteria."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import factorial, gcd


def height(v, w):
    return max(v, w) // gcd(v, w)


def grids():
    pairs = kept = 0
    for divisor, anchor in product(range(1, 60), range(1, 74)):
        reduced = anchor // gcd(anchor, divisor)
        denominator = divisor // gcd(anchor, divisor)
        for quotient in range(1, 90):
            speed = divisor * quotient
            bound = height(anchor, speed)
            step = gcd(reduced, quotient)
            assert bound * step == max(reduced, denominator * quotient)
            assert quotient // step <= bound
            pairs += 1
            if speed % anchor == 0:
                assert quotient % reduced == 0
                assert quotient // reduced <= speed // anchor
                kept += 1
    return pairs, kept


def cutoff():
    ncases = 0
    for grid, n, k in product(range(1, 101), (3, 17, 39), range(1, 7)):
        scale = factorial(k)
        new = grid // gcd(grid, scale)
        for h in (scale**2, scale**2 + 1, 2 * scale**2):
            # Largest retained multiple satisfies (new * u)^2 <= h * (N*g)^2.
            assert (new * (h * n + 1)) ** 2 > h * (n * grid) ** 2
            ncases += 1
    return ncases


def cells(vlist, n):
    jumps = {}
    for v in vlist:
        for j in range(v):
            for sign in (-1, 1):
                point = Fraction(n * j + sign, n * v) % 1
                jumps.setdefault(point, set()).add(v)
    current = set(vlist)
    prev = 0
    for point in sorted(jumps):
        yield point - prev, current
        current.symmetric_difference_update(jumps[point])
        prev = point
    yield 1 - prev, current
    assert current == set(vlist)


def moments(vlist, n, rare):
    sizes = Counter()
    conditional = Counter()
    mixed = 0
    for width, active in cells(vlist, n):
        for v in active:
            sizes[v] += width
            conditional[v] += width * len(active) ** 2 * Fraction(n, 2)
        mixed += width * len(active & rare) * len(active) ** 2
    assert all(sizes[v] == Fraction(2, n) for v in vlist)
    assert mixed == Fraction(2, n) * sum(conditional[v] for v in rare)
    for group in combinations(vlist, 3):
        step = gcd(*group)
        length = max(group) // step
        for v in group:
            assert length * conditional[v] >= len(group) ** 2
    return len(vlist)


def relations(vlist, rare, bound):
    # Count full-support equations through the first list in two ways.
    domain = [x for x in range(-bound, bound + 1) if x]
    counts = Counter(a * v for a in domain for v in vlist)
    conv = sum(
        counts[-a * v - x] * m for a in domain for v in rare for x, m in counts.items()
    )
    direct = sum(
        1
        for v, w, u in product(rare, vlist, vlist)
        for a, b in product(domain, repeat=2)
        if 0 < abs(a * v + b * w) <= bound * u and (a * v + b * w) % u == 0
    )
    assert conv == direct
    return direct


if __name__ == "__main__":
    print("anchor and grid reductions", *grids())
    print("height cutoffs", cutoff())
    labels = solutions = 0
    for speeds in combinations(range(1, 12), 5):
        special = {speeds[0], speeds[-1]}
        labels += moments(speeds, 6, special)
        solutions += relations(speeds, special, 3)
    print("conditional moments", labels)
    print("full-support relation witnesses", solutions)
