"""Finite checks for copies of a pattern with scales among the speeds."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def growth():
    """Minimal growth for all nonempty pairs of subsets of Z/6Z."""
    n = 6
    rows = range(1 << n)
    masks = [[i for i in range(n) if x >> i & 1] for x in rows]
    sums = [
        [
            sum(1 << k for k in {(i + j) % n for i in masks[x] for j in masks[y]})
            for y in rows
        ]
        for x in rows
    ]
    sizes = [len(m) for m in masks]
    tests = removed = 0
    for g in rows[1:]:
        rates = [None] + [Fraction(sizes[sums[x][g]], sizes[x]) for x in rows[1:]]
        for x in rows[1:]:
            y = x
            covered = 0
            while sizes[y] * 2 >= sizes[x]:
                z = min((u for u in rows[1:] if u & y == u), key=rates.__getitem__)
                for c in rows:
                    lhs = sizes[sums[sums[z][g]][c]] * sizes[z]
                    rhs = sizes[sums[z][g]] * sizes[sums[z][c]]
                    assert lhs <= rhs
                    tests += 1
                covered |= z
                y ^= z
                removed += 1
            assert sizes[covered] * 2 >= sizes[x]
            expanded = covered
            for _ in range(3):
                expanded = sums[expanded][g]
            assert (
                sizes[expanded] * sizes[x] ** 3
                <= sizes[covered] * (2 * sizes[sums[x][g]]) ** 3
            )
    print("Growth tests", tests, "minimal subsets", removed)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def directions():
    """Check compensating directions in a prime field at a Schur scale."""
    p = 11
    D = 6
    vectors = list(product(range(p), repeat=3))
    shifts = [(0, 0), (1, 0), (0, 1), (-1, 1), (2, -1)]
    matrices = list(product(shifts, repeat=3))
    coordinate_forms = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    tests = 0
    for a, b in product(range(-2, 3), repeat=2):
        W = [(1, 0, a), (0, 1, b), (1, 1, a + b)]
        for w in W:
            choices = [t for t in vectors if D * dot(t, w) % p == 1]
            assert len(choices) == p**2
            for other in W + coordinate_forms:
                if other == w:
                    continue
                assert any(dot(t, other) % p == 0 for t in choices)
                tests += 1
            for Q in matrices:
                t = choices[0]
                X = tuple(-dot(row, t) % p for row in zip(*Q))
                assert D * dot(t, w) % p == 1
                assert all(
                    (u + dot(row, t)) % p == 0
                    for u, row in zip(X, zip(*Q), strict=True)
                )
                tests += 1
    print("Invariant directions", tests)


def grids():
    """Compare two successive intersections with all simultaneous shifts."""
    n = 9
    points = list(product(range(n), repeat=2))
    choices = [(0, 0), (1, 0), (0, 1)]

    def back(F, k):
        return set.intersection(
            *({((x - a * k) % n, (y - b * k) % n) for x, y in F} for a, b in choices)
        )

    tests = successes = 0
    for h in range(5):
        F = {(x, y) for x, y in points if (x * x + y * y + h * x * y + h) % 7}
        for j, k in points:
            iterative = back(back(F, j), k)
            direct = {
                (x, y)
                for x, y in points
                if all(
                    ((x + a * j + c * k) % n, (y + b * j + d * k) % n) in F
                    for (a, b), (c, d) in product(choices, repeat=2)
                )
            }
            assert direct == iterative
            tests += 1
            successes += len(direct)
    print("Simultaneous grids", tests, "successful anchors", successes)


def fibers():
    """Compare horizontal energy and counts through translated fibers."""
    A = [1, 2, 3]
    reps = Counter(a - b for a, b in product(A, repeat=2))
    points = list(product(range(3), repeat=2))
    totals = [0, 0, 0]
    for mask in range(1 << len(points)):
        E = {z for i, z in enumerate(points) if mask >> i & 1}
        direct = sum(
            y == v and x - u == a - b for (x, y), (u, v), a, b in product(E, E, A, A)
        )
        copies = {(x, y, t) for (x, y), t in product(E, A) if (x + t, y) in E}
        value = 0
        found = Counter()
        for x, y in E:
            F = {a for a in reps if (x + a, y) in E}
            value += sum(reps[a] for a in F)
            for a, t in product(F, A):
                if a + t in F:
                    found[x + a, y, t] += 1
        assert value == direct and set(found) == copies
        assert all(t <= len(reps) for t in found.values())
        totals[0] += 1
        totals[1] += direct
        totals[2] += len(copies)
    print("Horizontal sets", totals[0], "energy", totals[1], "copies", totals[2])


def heights():
    """Recover the anchor after translates of an integral progression."""
    pairs = neighbors = 0
    for g, x, v in product(range(1, 10), range(1, 7), range(1, 16)):
        points = [x + g * i for i in range(6)]
        for y, z in combinations(points, 2):
            a, b = Fraction(y, v).as_integer_ratio()
            c, d = Fraction(z, v).as_integer_ratio()
            m = (y - z) // g
            R = Fraction(m * b * d, a * d - c * b)
            D = R.denominator * b
            assert R == Fraction(v, g) and v * D % g == 0
            for w in points:
                assert w * D % g == 0
                assert gcd(v * D // g, w * D // g) * g == D * gcd(v, w)
                neighbors += 1
            pairs += 1
    print("Normalized anchors", pairs, "neighbor pairs", neighbors)


if __name__ == "__main__":
    growth()
    directions()
    grids()
    fibers()
    heights()
