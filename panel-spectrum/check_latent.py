"""Finite affine row, additive energy, covering and index checks."""

from fractions import Fraction
from itertools import combinations, product
from math import prod


def subsets(n):
    for mask in range(1 << n):
        yield frozenset(x for x in range(n) if mask >> x & 1)


def martingale():
    checked = 0
    for row in subsets(8):
        if not row:
            continue
        for marks in subsets(8):
            mean = Fraction(len(row & marks), len(row))
            difference = 0
            old = 0
            for label in (0, 1):
                cell = frozenset(x for x in row if x >> 2 == label)
                if not cell:
                    continue
                value = Fraction(len(cell & marks), len(cell))
                difference += len(cell) * (value - mean) ** 2
                old += len(cell) * value**2
            assert old - len(row) * mean**2 == difference
            checked += 1
    print(checked, "row identities")


def mixed():
    sets = list(subsets(4))
    energy = {}
    for a in sets:
        energy[a] = sum(x ^ y ^ z in a for x, y, z in product(a, repeat=3))
        assert energy[a] <= len(a) ** 3
    checked = 0
    for rows in product(sets, repeat=4):
        a, b, c, d = rows
        t = sum(x ^ y ^ z in d for x, y, z in product(a, b, c))
        assert t**4 <= prod(energy[row] for row in rows)
        sizes = sorted(map(len, rows))
        assert t <= prod(sizes[:3])
        if t:
            lower = Fraction(t, prod(sizes[1:]))
            assert sizes[0] >= lower * sizes[-1]
            assert all(energy[row] >= len(row) ** 3 * lower**4 for row in rows)
        checked += 1
    print(checked, "mixed counts")


def direction(space):
    return frozenset(x ^ min(space) for x in space)


def affine():
    spaces = []
    for s in subsets(8):
        if s and all(x ^ y ^ z in s for x, y, z in product(s, repeat=3)):
            spaces.append(s)
    vectors = [direction(s) for s in spaces]
    count = 0
    for i, j in combinations(range(len(spaces)), 2):
        a, b = spaces[i], spaces[j]
        u, v = vectors[i], vectors[j]
        joined = min(len(s) for s in spaces if (a | b) <= s)
        assert joined * len(u & v) <= 2 * len(u) * len(v)
        for p in spaces:
            assert len(p & a) * len(p & b) <= len(p) * len(u & v)
            count += 1
    print(count, "direction bounds")

    count = 0
    for a in subsets(8):
        if not a:
            continue
        single = [s for s in spaces if len(s) <= len(a)]
        double = [s for s in spaces if len(s) <= 2 * len(a)]
        old = max(single, key=lambda s: len(a & s))
        new = max((s | t for s in double for t in double), key=lambda s: len(a & s))
        for extra in double:
            assert len((a & extra) - old) <= len(a & new) - len(a & old)
            count += 1
    print(count, "coverage bounds")


if __name__ == "__main__":
    martingale()
    mixed()
    affine()
