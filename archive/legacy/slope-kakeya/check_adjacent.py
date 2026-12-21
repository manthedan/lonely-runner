"""Finite illustrations of the square, common-step and sumset arguments."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def sub(p, q):
    return p[0] - q[0], p[1] - q[1]


def det(p, q):
    return p[0] * q[1] - p[1] * q[0]


def slopes(n):
    for j in product(range(-n, n + 1), repeat=2):
        if j > (0, 0) and gcd(*j) == 1:
            yield j


def check_strips():
    # Unit cells with integral centers. Bound the strip intersection
    # by applying two independent integer linear forms to all their cells.
    points = list(product(range(-10, 11), repeat=2))
    directions = list(slopes(4))
    widths = {j: sum(map(abs, j)) for j in directions}
    offsets = range(-4, 5)
    strips = {
        (j, b): {p for p in points if abs(det(j, p) - b) <= widths[j]}
        for j, b in product(directions, offsets)
    }
    tests = 0
    for j, k in combinations(directions, 2):
        area = abs(det(j, k))
        assert area > 0
        for b, c in product(offsets, repeat=2):
            size = len(strips[j, b] & strips[k, c])
            # Each unit cell adds at most half the l1 norm on either side.
            assert size * area <= 9 * widths[j] * widths[k]
            tests += 1
    print("primitive directions, transverse strip tests", len(directions), tests)


def residue(p, t):
    return p[0] % t, p[1] % t


def check_stars():
    square = list(product(range(-8, 9), repeat=2))
    leaves = ((-3, 0), (0, 4), (2, -4), (4, 4), (1, -3), (3, 1))
    choices = range(1, 9)
    classes = {
        (q, t): {p for p in square if residue(p, t) == residue(q, t)}
        for q, t in product(leaves, choices)
    }
    tests = nonempty = 0
    for neighbors in combinations(leaves, 3):
        for labels in product(choices, repeat=3):
            possible = set.intersection(*(classes[qt] for qt in zip(neighbors, labels)))
            L = lcm(*labels)
            assert len(possible) <= ((17 + L - 1) // L) ** 2
            if possible:
                assert len({residue(p, L) for p in possible}) == 1
                nonempty += 1
            tests += 1
    print("ordered step tests, nonempty residue intersections", tests, nonempty)


def check_walks():
    # At gaps 1,2 the three points give edge value -2x+3y.
    values = (
        frozenset(range(-1, 7)),
        frozenset(range(-4, 12, 2)),
        frozenset(range(-2, 9, 3)),
    )
    tests = labels = 0
    for allowed in values:
        graph = defaultdict(list)
        for x, y in product(range(6), repeat=2):
            v = -2 * x + 3 * y
            if v in allowed:
                graph[0, x].append((y, v))
                graph[1, y].append((x, v))
        for length in (4, 5, 6):
            side = int(length == 6)
            for x in range(6):
                paths = {(x, ())}
                for i in range(length):
                    paths = {
                        (v, word + (label,))
                        for u, word in paths
                        for v, label in graph[side ^ (i % 2), u]
                    }
                assert len(paths) == len({word for y, word in paths})
                for y, word in paths:
                    alternating = sum(word[::2]) - sum(word[1::2])
                    if length == 5:
                        assert alternating == -2 * x + 3 * y
                    elif length == 4:
                        assert alternating == -2 * (x - y)
                    else:
                        assert alternating == 3 * (x - y)
                    labels += 1
                tests += 1
    print("walk families, alternating identities", tests, labels)


def check_triangles():
    square = list(product(range(5), repeat=2))
    tests = nonzero = shifts = 0
    for t in range(1, 7):
        for j in slopes(3):
            lines = defaultdict(list)
            step_classes = defaultdict(Counter)
            for p in square:
                lines[det(p, j) % t].append(p)
                for n in range(-8, 9):
                    q = (p[0] + n * j[0], p[1] + n * j[1])
                    key = residue(p, t), residue(q, t)
                    step_classes[key][n % t] += 1
            for family in lines.values():
                for p, q, r in combinations(family, 3):
                    area = det(sub(q, p), sub(r, p))
                    assert area % t == 0
                    tests += 1
                    nonzero += area != 0
            for possibilities in step_classes.values():
                assert len(possibilities) == 1
                shifts += 1
    print("triangle determinants, nonzero, translation classes", tests, nonzero, shifts)


check_strips()
check_stars()
check_walks()
check_triangles()
