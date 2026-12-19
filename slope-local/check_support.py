"""Rank loss after projection and multiplicities for a two-row minor."""

from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random


def combine(row1, u, row2, v):
    return [x * u + y * v for x, y in zip(row1, row2, strict=True)]


def dot(values, coefficients):
    return sum(x * y for x, y in zip(values, coefficients, strict=True))


def det(rows, columns):
    if not rows:
        return 1
    return sum(
        (-1) ** i * rows[0][j] * det(rows[1:], columns[:i] + columns[i + 1 :])
        for i, j in enumerate(columns)
    )


def shear(rng, vectors, residues, indices):
    if len(indices) < 2:
        return
    for _ in range(12):
        i, j = rng.sample(indices, 2)
        scale = rng.choice([-2, -1, 1, 2])
        vectors[j] = combine(vectors[j], 1, vectors[i], scale)
        residues[i] -= scale * residues[j]


def setup(rng, d, k, p):
    # Unimodular basis of (horizontal index, numerator) with the long
    # coefficients in its vertical expansion having gcd p.
    vectors = [[int(i == j) for j in range(d + 1)] for i in range(d + 1)]
    coeff = [0] * d + [-1]
    vectors[-1] = combine(vectors[-1], 1, vectors[0], p)
    coeff[0] = p
    length = d + 1 - k
    shear(rng, vectors, coeff, range(length))
    shear(rng, vectors, coeff, range(length, d + 1))
    for _ in range(3 * d):
        i, j = rng.sample(range(d), 2)
        scale = rng.choice([-1, 1])
        for vec in vectors:
            vec[i] += scale * vec[j]
    assert gcd(*coeff[:length]) == p
    assert [dot(v, coeff) for v in zip(*vectors, strict=True)] == [0] * d + [-1]
    assert abs(det(vectors, tuple(range(d + 1)))) == 1
    return vectors[length:], coeff[length:]


def quotient(rng, d, k, p, r):
    vectors, coeff = setup(rng, d, k, p)
    b = [rng.randrange(-7, 8) for _ in range(d)]
    pairs = []
    for v in vectors:
        z = dot(b, v[:-1])
        n = v[-1]
        a1, a2 = 2 * r * n - z, 2 * z - 3 * r * n
        assert 3 * a1 + 2 * a2 == z
        assert 2 * a1 + a2 == r * n
        pairs.append([a1, a2])
    assert all(
        dot(c, coeff) % p == 0 for c in zip(*(v[:-1] for v in vectors), strict=True)
    )
    assert (dot([v[-1] for v in vectors], coeff) + 1) % p == 0
    for rank in [2, 1]:
        found = False
        for subset in combinations(range(k), rank):
            for cols in combinations(range(2), rank):
                delta = det([pairs[i] for i in subset], cols)
                if delta:
                    found = True
                    break
            if found:
                break
        if found:
            break
    assert found
    selected = [vectors[i][:-1] for i in subset]
    killed = []
    for i in range(k):
        if i in subset:
            continue
        row = [x * delta for x in vectors[i]]
        for j in subset:
            determinant = det([pairs[i if m == j else m] for m in subset], cols)
            row = combine(row, 1, vectors[j], -determinant)
        assert row[-1] == 0 and dot(b, row[:-1]) == 0
        killed.append(row[:-1])
    for lead in combinations(range(d), len(killed)):
        if det(killed, lead):
            break
    assert det(killed, lead)
    projected = [[det(killed + [v], lead + (j,)) for j in range(d)] for v in selected]
    nonzero = 0
    for positions in combinations(range(d), rank):
        minor = det(projected, positions)
        if minor:
            assert (minor * delta) % p == 0
            nonzero += 1
    assert nonzero
    return rank, delta % p == 0, nonzero


def boxes():
    total = lines = 0
    for a0 in range(1, 10):
        for b0 in range(1, a0 + 1):
            for c, d in product(range(-b0, b0 + 1), repeat=2):
                if not c and not d:
                    continue
                g = gcd(c, d)
                u, v = d // g, c // g
                width = max(abs(u), abs(v))
                points = Counter()
                for a, b in product(range(-a0, a0 + 1), repeat=2):
                    m = a * u - b * v
                    assert m * g == a * d - b * c
                    if m:
                        assert abs(m) <= 2 * a0 * width
                        points[m] += 1
                        total += 1
                assert max(points.values()) <= 1 + 2 * a0 // width
                lines += len(points)
    return total, lines


if __name__ == "__main__":
    rng = Random(798006)
    counts = Counter()
    minors = 0
    for dimension in range(2, 6):
        for short in range(1, dimension + 1):
            for prime in [2, 3, 5, 7, 13, 29]:
                for factor in [1, prime, 6]:
                    for _ in range(12):
                        rank, exceptional, number = quotient(
                            rng, dimension, short, prime, factor
                        )
                        counts[rank, exceptional] += 1
                        minors += number
    assert len(counts) == 4
    print(f"Quotient systems {sum(counts.values()):,}, nonzero minors {minors:,}.")
    print(
        f"Rank-one and rank-two systems off the exceptional minor {counts[1, False]:,} and {counts[2, False]:,}."
    )
    totals, lines = boxes()
    print(
        f"Nonzero box determinants {totals:,}, distinct lines at fixed row {lines:,}."
    )
