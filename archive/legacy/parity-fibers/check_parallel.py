"""Exact finite consistency checks for parallel.md.

Run with Python 3.9 or later. All geometry uses integer facet inequalities.
"""

from collections import defaultdict
from itertools import combinations, product
from math import comb, gcd
from random import Random


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def subtract(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def supporting_facets(columns, origin):
    seen = set()
    facets = []
    for a, b in combinations(columns, 2):
        n = cross(a, b)
        div = gcd(*n)
        if not div:
            continue
        if next(x for x in n if x) < 0:
            div = -div
        n = tuple(x // div for x in n)
        if n in seen:
            continue
        seen.add(n)
        lo = hi = dot(origin, n)
        for v in columns:
            val = dot(v, n)
            lo += min(val, 0)
            hi += max(val, 0)
        facets.append((n, lo, hi))
    return facets


def grid(columns, d):
    facets = supporting_facets(columns, (0, 0, 0))
    ranges = [
        range(sum(min(0, x) for x in row), sum(max(0, x) for x in row) + 1)
        for row in zip(*columns)
    ]
    interior = defaultdict(list)
    boundary = defaultdict(list)
    for x in product(*ranges):
        edge = False
        for n, l, h in facets:
            a = dot(n, x)
            if a < l or a > h:
                break
            edge |= a == l or a == h
        else:
            r = tuple(i % d for i in x)
            (boundary if edge else interior)[r].append(tuple(i // d for i in x))
    return interior, boundary


def geometry():
    directions = list(product(range(2), repeat=3))[1:]
    basis = [d for d in directions if sum(d) == 1]
    extra = [d for d in directions if sum(d) > 1] + [(1, -1, 0), (0, 1, -1), (1, -1, 1)]
    shapes = planes = interiors = edges = cross_fibers = 0
    for size in product((3, 5, 7), repeat=3):
        for pair in combinations(extra, 2):
            cols = [tuple(h * i for i in v) for h, v in zip(size, basis)] + list(pair)
            inside, bd = grid(cols, 3)
            shapes += 1
            for chi in directions:
                common = None
                points = []
                for key, x in inside.items():
                    deltas = [subtract(v, x[0]) for v in x]
                    if any(dot(chi, v) % 2 for v in deltas):
                        continue
                    points.append((key, x[0], deltas))
                    if common is None:
                        for a, b in combinations(deltas, 2):
                            n = cross(a, b)
                            g = gcd(*n)
                            if g:
                                common = tuple(y // g for y in n)
                                break
                if common is None:
                    continue
                assert tuple(y % 2 for y in common) == chi
                planes += 1
                cross_fibers += len(points) - 1
                for key, base, deltas in points:
                    assert all(dot(common, v) == 0 for v in deltas)
                    interiors += len(deltas)
                    for x in bd[key]:
                        d = subtract(x, base)
                        if dot(chi, d) % 2 == 0:
                            assert dot(common, d) == 0
                            edges += 1
    assert min(planes, interiors, edges, cross_fibers) > 0
    print("Geometry", shapes, "bodies", planes, "planes", cross_fibers, "other fibers")
    print(
        "Coplanarity", interiors, "interior points", edges, "matching boundary points"
    )


def binomial(n, p):
    return comb(n, p) if n >= 0 else (-1) ** p * comb(p - n - 1, p)


def alternation():
    rng = Random(61752)
    tests = groups = nonzero = 0
    for p, repeats in [(3, 75), (5, 20), (7, 4)]:
        for _ in range(repeats):
            k = rng.randrange(1, p)
            size = 4 * p - 2 - k
            assert size > 3 * (p - 1)
            # Keep W as an integer. Tabulate signed multiplicities on the main list.
            tab = {(0, 0, 0, 0): 1}
            for _ in range(size):
                a, b, c = (rng.randrange(p) for _ in range(3))
                w = rng.randrange(-p, p + 1)
                updated = defaultdict(int, tab)
                for (x, y, z, t), count in tab.items():
                    updated[(x + a) % p, (y + b) % p, (z + c) % p, t + w] -= count
                tab = {key: v % p for key, v in updated.items() if v % p}
            ind = defaultdict(int)
            moment = defaultdict(int)
            for (x, y, z, t), count in tab.items():
                ind[x, y, z] += count
                moment[x, y, z] += count * binomial(t, p)
            exc = [tuple(rng.randrange(p) for _ in range(3)) for _ in range(k)]
            total = 0
            for subset in product(range(2), repeat=k):
                r = tuple(
                    -sum(i * j for i, j in zip(subset, row)) % p for row in zip(*exc)
                )
                assert ind[r] % p == 0
                groups += 1
                nonzero += int(moment[r] % p != 0)
                total += (-1) ** sum(subset) * moment[r]
            assert total % p == 0
            tests += 1
    assert nonzero
    print(
        "Alternation",
        tests,
        "lists",
        groups,
        "groups",
        nonzero,
        "nonzero group moments",
    )


if __name__ == "__main__":
    geometry()
    alternation()
