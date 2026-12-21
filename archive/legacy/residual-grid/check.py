"""Small exact checks for the reductions, independent of the asymptotic estimates."""

from fractions import Fraction as Q
from itertools import combinations, pairwise, product
from math import gcd

if not __debug__:
    raise RuntimeError("Run without -O")


def geometry():
    count = 0
    for h, a, b in product(range(-7, 8), range(1, 8), range(-6, 7)):
        g = gcd(h, a, b)
        size = max(abs(h), 3 * a, 4 * abs(b))
        for i, j in product(range(-3, 4), range(-4, 5)):
            z = h + a * i + b * j
            if z <= 0:
                continue
            assert z % g == 0 and z <= 3 * size
            for x in range(1, 12):
                reduced = gcd(x, g)
                height = Q(max(x, z), gcd(x, z))
                test = Q(max(x, size), reduced)
                assert height <= 3 * test
                assert gcd(x, z) <= reduced * gcd(x, z // g)
                assert height * gcd(x, z // g) * max(size, z) >= test * z
                count += 1
    print("Box comparisons", count)


def division():
    count = 0
    for x, g, a in product(range(1, 121), range(1, 51), range(1, 41)):
        if a * x % g:
            continue
        step = g // gcd(a, g)
        assert x % step == 0 and x // step <= a * x // g
        c = a * x // g
        assert x // gcd(x, g) <= c
        assert g // gcd(x, g) <= a
        count += 1
    print("Division and cyclic equations", count)


def miss(speeds, n):
    cuts = {Q(0), Q(1)}
    for v in speeds:
        for j in range(v):
            for side in (-1, 1):
                cuts.add(Q(j * n + side, n * v) % 1)
    ordered = sorted(cuts)
    cells = []
    for a, b in pairwise(ordered):
        t = (a + b) / 2
        active = {v for v in speeds if min(t * v % 1, -t * v % 1) <= Q(1, n)}
        elected = {}
        for v in sorted(active):
            center = Q(round(v * t), v) % 1
            elected.setdefault(center, v)
        cells.append((b - a, active, set(elected.values())))
    return cells


def gaps():
    count = 0
    multiple = 0
    for n in (4, 5, 6):
        for speeds in combinations(range(1, 11), n):
            cells = miss(speeds, n)
            original = sum(w for w, h, _ in cells if not h)
            groups = [{v for v in speeds if v % 3 == i} for i in range(3)]
            for mask in range(1, 8):
                members = [s for i, s in enumerate(groups) if mask >> i & 1]
                removed = set.union(*members)
                uncovered = [(w, h, e) for w, h, e in cells if h <= removed]
                delta = sum(w for w, _, _ in uncovered) - original
                if not delta:
                    continue
                if any(
                    sum(w for w, h, _ in uncovered if not h & s) > original
                    for s in members
                ):
                    continue
                assert all(h & s for _, h, _ in uncovered if h for s in members)
                assert sum(w * len(e & removed) for w, _, e in cells) >= delta
                count += 1
                multiple += int(len(members) > 1)
    assert multiple > 0
    print("Minimal deletions", count, "including", multiple, "with several groups")


if __name__ == "__main__":
    geometry()
    division()
    gaps()
