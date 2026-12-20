"""Finite checks for the split-chart examples. Python 3.10+, standard library."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial


def valuation(n):
    assert n
    return (n & -n).bit_length() - 1


def permutations_at_zero(widths):
    # Unrestricted child permutations off the zero branch.
    if not widths:
        yield (0,)
        return
    size = 1 << widths[0]
    sub = list(permutations_at_zero(widths[1:]))
    order = 1 << sum(widths[1:])
    all_offsets = [
        tuple((a + offset) % order for a in child)
        for child in sub
        for offset in range(order)
    ]
    for rest in permutations(range(1, size)):
        image = (0,) + rest
        for choices in product(sub, *(all_offsets for _ in rest)):
            yield tuple(
                image[i] + size * choices[i][j]
                for j in range(order)
                for i in range(size)
            )


def check_translations():
    trees = paths = distortions = 0
    for widths in ((2,), (3,), (1, 2), (2, 1), (1, 1, 1, 1)):
        size = 1 << sum(widths)
        group = set(permutations_at_zero(widths))
        count = 1
        depth = 0
        for width in widths:
            count *= factorial(1 << width) ** (1 << depth)
            depth += width
        assert len(group) * size == count
        for f in group:
            assert f[0] == 0 and sorted(f) == list(range(size))
            assert tuple(f.index(x) for x in range(size)) in group
            for i in range(size):
                for j in range(i):
                    loss = abs(valuation(i - j) - valuation(f[i] - f[j]))
                    assert loss < max(widths)
                    distortions += bool(loss)
            trees += 1

        for a in range(size):
            for inverse in (False, True):
                frequencies = Counter()
                for f in group:
                    root = f.index(a) if inverse else a
                    frequencies[
                        tuple(
                            (f[(root + x) % size] - f[root]) % size for x in range(size)
                        )
                    ] += 1
                    paths += 1
                assert frequencies == Counter(group)
    return trees, paths, distortions


def check_splits():
    pairs = incompatible = tests = 0
    for m in range(4):
        length = 2 * m + 2
        size = 1 << length
        counts = Counter(valuation(i - j) for i, j in permutations(range(size), 2))
        pairs += counts.total()
        blocked = counts[0] * counts[length - 1]
        assert Fraction(blocked, counts.total() ** 2) == Fraction(
            size // 2, (size - 1) ** 2
        )
        incompatible += blocked
        for i in range(-m, m + 1):
            for j in range(-m, m + 1):
                assert i != length - 1 + j
                tests += 1
    return pairs, incompatible, tests


def check_fibers():
    # Two independently matched parents, offsets between the source child
    # coordinates arbitrary.  Test every isometry on the output children.
    size = 4
    perms = list(permutations(range(size)))
    isometries = [
        a
        for a in perms
        if all(
            valuation(a[i] - a[j]) == valuation(i - j)
            for i, j in permutations(range(size), 2)
        )
    ]
    assert len(isometries) == 8
    successes = maps = fibers = 0
    for first, second, offset in product(perms, perms, range(size)):
        shifted = second[offset:] + second[:offset]
        if valuation(first[0] - first[1]) or valuation(shifted[0] - shifted[1]) != 1:
            continue
        successes += 1

        for a, b in product(isometries, repeat=2):
            values = Counter((b[j] - a[i]) % size for i, j in zip(first, shifted))
            assert max(values.values()) <= size - 1
            maps += 1
            fibers += len(values)
    assert Fraction(successes, len(perms) ** 2 * size) == Fraction(2, 9)
    return successes, maps, fibers


def check_displacements():
    # Summed pair measure in finite cells, with weights as in Separation §3.
    cells = changes = atoms = 0
    order = 12
    for subset in range(1, 1 << order):
        points = [x for x in range(order) if subset >> x & 1]
        counts = Counter(x % 3 for x in points)
        expected = Counter()
        observed = Counter()
        for x, y in permutations(points, 2):
            if (y - x) % 3 == 0:
                expected[(y - x) % order] += Fraction(1, 3 * (1 + counts[x % 3]) ** 2)
        for a in range(3):
            here = [x for x in points if x % 3 == a]
            mu = Counter()
            for x, y in permutations(here, 2):
                mu[(y - x) % order] += Fraction(1, (1 + len(here)) ** 2)
            assert mu.total() <= 1
            for d, mass in mu.items():
                observed[d] += mass / 3
            cells += 1
        assert observed == expected
        for r in (1, 3, 5, 9, 25):
            selected = {d for d, mass in observed.items() if r * mass >= 1}
            assert len(selected) <= r
            atoms += len(selected)
            for a in points:
                shifted = {(x - a) % order for x in points}
                assert all(
                    any((x + d) % order in shifted for x in shifted) for d in selected
                )
                changes += 1
    return cells, changes, atoms


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization so assertions are enabled.")
    print("translations", *check_translations())
    print("splits", *check_splits())
    print("fibers", *check_fibers())
    print("displacements", *check_displacements())
