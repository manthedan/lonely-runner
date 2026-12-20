"""Finite tests for the proofs in boxes.md and descent.md."""

from fractions import Fraction
from itertools import combinations, product
from math import ceil, comb, gcd
from random import Random


def determinant(x, y):
    return x[0] * y[1] - x[1] * y[0]


def rank(rows):
    """Rational dimension, with fraction-free elimination."""
    remaining = list(rows)
    result = 0
    for i in range(len(rows[0])):
        pivot = next((u for u in remaining if u[i]), None)
        if pivot is not None:
            result += 1
            remaining = [
                tuple(x * pivot[i] - y * u[i] for x, y in zip(u, pivot))
                for u in remaining
                if u != pivot
            ]
    return result


def grid(step, lengths):
    return {
        step[0] * x + step[1] * y: (x, y)
        for x in range(-lengths[0], lengths[0] + 1)
        for y in range(-lengths[1], lengths[1] + 1)
    }


def size(bounds):
    return (2 * bounds[0] + 1) * (2 * bounds[1] + 1)


def check_map(source, target, lengths, bounds, row, other):
    """Construct one direction of the rational map and check its costs."""
    pairs = list(combinations(range(len(source)), 2))
    minors = {p: determinant(*(source[i] for i in p)) for p in pairs}
    index = gcd(*minors.values())
    i, j = max(pairs, key=lambda p: abs(minors[p]))
    d = minors[i, j]
    assert 0 < index <= abs(d)
    assert (len(source) - 2) * index <= 8 * lengths[0] * lengths[1]
    assert len(source) - 2 <= 8 * abs(d)

    def transport(x):
        a = Fraction(determinant(x, source[j]), d)
        b = Fraction(determinant(source[i], x), d)
        return tuple(a * y + b * z for y, z in zip(target[i], target[j]))

    for x, y in zip(source, target):
        assert transport(x) == y
    for h, e in enumerate(((1, 0), (0, 1))):
        image = transport(e)
        assert sum(a * b for a, b in zip(image, other)) == row[h]
        for v in image:
            assert index % v.denominator == 0
    for a, b in product((-1, 1), repeat=2):
        for z, bound in zip(transport((a * lengths[0], b * lengths[1])), bounds):
            assert abs(z * d) <= 4 * lengths[0] * lengths[1] * bound


def boxes():
    rng = Random(1511)
    totals = [0, 0, 0, 0]
    for _ in range(600):
        lengths = tuple(rng.randint(1, 4) for _ in range(2))
        bounds = tuple(rng.randint(1, 4) for _ in range(2))
        row = (rng.randint(2, 13), rng.randint(15, 100))
        other = (
            (row[0], row[1] + rng.randint(-2, 2) * row[0])
            if rng.randrange(2)
            else (rng.randint(2, 13), rng.randint(15, 100))
        )
        left = grid(row, lengths)
        right = grid(other, bounds)
        if len(left) != size(lengths) or len(right) != size(bounds):
            continue
        values = sorted(left.keys() & right.keys())
        source = [left[n] for n in values]
        target = [right[n] for n in values]
        matches = [x + y for x, y in zip(source, target)]
        d = rank(matches)
        assert d <= 3
        totals[d] += 1
        if d == 2 and rank(source) == rank(target) == 2:
            check_map(source, target, lengths, bounds, row, other)
            check_map(target, source, bounds, lengths, other, row)
        if d >= 2:
            # Test the subgroup index when the grid matches span both axes.
            for b in (3, 7, 12, 20):
                indices = [left[n] for n in values if n % b == 0]
                if rank(indices) == 2:
                    index = gcd(
                        *(determinant(x, y) for x, y in combinations(indices, 2))
                    )
                    assert all(index * v % b == 0 for v in row)
    assert all(totals)
    return totals


def sumsets():
    rng = Random(723)
    totals = [0] * 4
    for _ in range(160):
        row = (rng.randint(1, 7), rng.randint(4, 13))
        other = (rng.randint(1, 7), rng.randint(4, 13))
        indices = list(product(range(-2, 3), repeat=2))
        a = [
            (x, y, u, v)
            for x, y in indices
            for u, v in indices
            if row[0] * x + row[1] * y == other[0] * u + other[1] * v
        ]
        if len(a) > 11:
            a = [(0, 0, 0, 0)] + rng.sample([p for p in a if any(p)], 10)
        d = rank(a)
        totals[d] += 1
        r = 6
        s = {(0, 0, 0, 0)}
        for _ in range(r):
            s = {(x + i, y + j, u + k, v + l) for x, y, u, v in s for i, j, k, l in a}
        assert len(s) >= (len(a) - d) * comb(r - 1, d)
        if len(grid(other, (2 * r, 2 * r))) == size((2 * r, 2 * r)):
            assert len({p[:2] for p in s}) == len(s)
    assert totals[3] > 0
    return totals


def cap(x, k):
    return x * (x - 1) * min(max(0, x - 2), k)


def winners(labels, t, a, n):
    centers = {}
    for v in sorted(labels):
        z = round(v * t)
        centers.setdefault(Fraction(z, v), v)
    return {v for c, v in centers.items() if abs(t - c) * v * n <= a[v]}


def elections():
    rng = Random(42)
    trials = changes = mesh = 0
    for _ in range(160):
        n = 9
        labels = tuple(sorted(rng.sample(range(1, 24), n)))
        a = {v: Fraction(rng.randrange(9), 8) for v in labels}
        t = rng.choice(
            (
                Fraction(0),
                Fraction(1, rng.randint(2, 9)),
                Fraction(rng.randint(1, 399), 400),
            )
        )
        all_won = winners(labels, t, a, n)
        for keep in (
            labels,
            *[tuple(v for v in labels if rng.randrange(3)) for _ in range(14)],
        ):
            re_elected = winners(keep, t, a, n)
            surviving = all_won.intersection(keep)
            assert surviving <= re_elected
            changes += int(surviving != re_elected)
            x, y = len(all_won), len(surviving)
            for k in (1, 2, 4):
                weight = min(1, Fraction(k, max(1, x - 2)))
                assert weight * max(0, x - 2) <= k
                assert weight * y * (y - 1) * (y - 2) <= cap(len(re_elected), k)
                trials += 1
            for L in (2, 5, 8):
                groups = [0] * (L + 1)
                for v in keep:
                    groups[ceil(a[v] * L)] += 1
                w = sum(2 * a[v] / n for v in keep)
                z = sum(i * c for i, c in enumerate(groups))
                cube = sum(
                    i * j * l * groups[i] * groups[j] * groups[l]
                    for i, j, l in product(range(L + 1), repeat=3)
                )
                assert z**3 == cube
                assert w**3 <= cube * Fraction(2, n * L) ** 3 <= w**3 + Fraction(24, L)
                mesh += 1
    assert changes > 0
    return trials, changes, mesh


if __name__ == "__main__":
    assert __debug__
    print("Box matches by rank", boxes())
    print("Sumsets by rank", sumsets())
    print("Cap, election changes, mesh", elections())
