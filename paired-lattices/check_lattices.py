"""Exact diagnostics for the equality case in candidate pairing."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def determinant(x, y):
    return x[0] * y[1] - x[1] * y[0]


def triples():
    primes = (11, 13, 17, 19)
    # Three labels force a unique primitive vector when every
    # determinant has absolute value below their product.
    pairs = groups = tests = double = 0
    for v in range(0, 23, 3):
        by_3 = {}
        by_2 = defaultdict(list)
        for c in range(1, 81):
            for a in range(-5, 81):
                if abs(23 * a - c * v) > 120 or gcd(c, a) > 1:
                    continue
                matches = [(p, (-a * pow(c, -1, p)) % p) for p in primes if c % p]
                for tag in combinations(matches, 3):
                    assert tag not in by_3
                    by_3[tag] = (c, a)
                    tests += 1
                for tag in combinations(matches, 2):
                    by_2[tag].append((c, a))
        groups += len(by_2)
        for ((p, _), (q, _)), values in by_2.items():
            double += len(values) > 1
            for x, y in combinations(values, 2):
                det = determinant(x, y)
                assert det and det % (p * q) == 0 and abs(det) * 23 <= 2 * 80 * 120
                assert abs(det) < 11 * 13 * 17
                pairs += 1
    assert double
    print(
        "Three-prime tests, two-prime classes, nonsingletons, pairs",
        tests,
        groups,
        double,
        pairs,
    )


def progressions():
    starts = hits = triples = short = 0
    for I, J, Z in ((13, 2, 5), (19, 9, 4), (20, 1, 6)):
        A = {(x, y) for x in range(-I, I + 1) for y in range(-J, J + 1) if (x + y) % 3}
        for dx in range(-(I // Z), I // Z + 1):
            for dy in range(-(J // Z), J // Z + 1):
                if dx == dy == 0:
                    continue
                count = 0
                for x in range(-2 * I, 2 * I + 1):
                    for y in range(-2 * J, 2 * J + 1):
                        starts += 1
                        positions = [
                            (i, (x + i * dx, y + i * dy))
                            for i in range(1, Z + 1)
                            if (x + i * dx, y + i * dy) in A
                        ]
                        count += len(positions)
                        if len(positions) < 3:
                            continue
                        (i, u), (j, v), (k, w) = positions[:3]
                        for axis in (0, 1):
                            assert (j - i) * w[axis] == (j - k) * u[axis] + (k - i) * v[
                                axis
                            ]
                            assert (j - i) * (dx, dy)[axis] == v[axis] - u[axis]
                        triples += 1
                        short += J < Z
                assert count == Z * len(A)
                hits += count
    print("Starts, hits, triples, short-side cases", starts, hits, triples, short)


def shared():
    basis = ((3, 1), (-2, 3), (4, 1), (-1, 3))
    assert determinant(*basis[:2]) == 11
    assert determinant(*basis[2:]) == 13
    z = (-1, 1, 1, -1)

    def image(a):
        return tuple(sum(e * g[i] for e, g in zip(a, basis)) for i in range(2))

    assert image(z) == (0, 0)
    common = image(z[:2] + (0, 0))
    assert common == (-5, 2) and gcd(*common) == 1

    def coords(x):
        return tuple(
            product(
                range(-2 * x, 2 * x + 1),
                range(-x, x + 1),
                range(-2 * x, 2 * x + 1),
                range(-x, x + 1),
            )
        )

    Q = defaultdict(list)
    for a in coords(1):
        Q[image(a)].append(a)
    comparisons = 0
    for values in Q.values():
        for a, b in combinations(values, 2):
            t = a[1] - b[1]
            assert t and all(x - y == t * c for x, y, c in zip(a, b, z))
            comparisons += 1
    # Test multiples modulo the common relation, including short
    # second sides and both signs of the projection coordinate.
    tests = shifts = 0
    for a in coords(1):
        if image(a) == (0, 0):
            continue
        for n in (-3, -1, 1, 3):
            for d in range(-3, 4):
                b = tuple(n * x + d * k for x, k in zip(a, z))
                assert image(b) == tuple(n * x for x in image(a))
                w = tuple(Fraction(x, n) for x in b)
                r = Fraction(a[1] - w[1], z[1])
                assert all(x == y + r * k for x, y, k in zip(a, w, z))
                tests += 1
                shifts += r != 0
    print(
        "Box points, equal-image pairs, quotient tests, nonzero shifts",
        len(Q),
        comparisons,
        tests,
        shifts,
    )


if __name__ == "__main__":
    triples()
    progressions()
    shared()
