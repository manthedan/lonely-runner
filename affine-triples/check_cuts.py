"""Exact finite checks for the affine coefficient and heavy-ball estimates."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def valuation(value, p):
    assert value
    power = 0
    while value % p == 0:
        power += 1
        value //= p
    return power


def normal(edge):
    x, y, z = edge
    divisor = gcd(y - z, z - x)
    return tuple(b // divisor for b in (y - z, z - x, x - y))


def examine(vertices, report):
    size = len(vertices)
    edges = {edge: normal(edge) for edge in combinations(vertices, 3)}
    height = {e: max(map(abs, b)) for e, b in edges.items()}
    weights = {e: Fraction(1, size * h) for e, h in height.items()}
    assert all(
        sum(b) == 0 and sum(x * c for x, c in zip(e, b)) == 0 for e, b in edges.items()
    )
    for p in PRIMES:
        report["prime tests"] += 1
        max_level = 1 + max(valuation(x - y, p) for x, y in combinations(vertices, 2))
        branch = {}
        for level in range(max_level + 1):
            for x in vertices:
                branch[x, level] = frozenset(
                    y for y in vertices if (x - y) % p**level == 0
                )
        heavy = {ball for ball in branch.values() if 4 * len(ball) >= size}
        report["heavy balls"] += len(heavy)
        special = not any(4 * len(ball) <= 3 * size for ball in heavy)
        root = min(heavy, key=len)
        if special:
            assert all(root <= ball for ball in heavy)
            report["proper large balls"] += int(len(root) < size)
        for edge, coefficients in edges.items():
            report["digit triples"] += 1
            crossed = any(0 < len(ball.intersection(edge)) < 3 for ball in heavy)
            if special and len(root.intersection(edge)) == 2:
                i = next(i for i, x in enumerate(edge) if x not in root)
                assert coefficients[i] % p == 0
            witnessed = False
            for index, label in enumerate(edge):
                j, k = sorted(set(range(3)) - {index})
                y, z = edge[j], edge[k]
                level = valuation(y - z, p)
                if coefficients[index] % p == 0:
                    report["divisible coefficients"] += 1
                    assert valuation(label - y, p) < level
                    if special and label in root:
                        assert branch[y, level] not in heavy
                elif all(c % p for c in coefficients):
                    assert level == valuation(label - y, p)
                    if branch[label, level + 1] in heavy:
                        witnessed = True
                        a = -coefficients[j] * pow(coefficients[k], -1, p) % p
                        for hidden in branch[label, level + 1]:
                            n = (z - hidden) // p**level
                            d = (y - hidden) // p**level
                            assert a == n * pow(d, -1, p) % p
            if crossed:
                assert witnessed or any(c % p == 0 for c in coefficients)

    lower = min(height.values())
    upper = max(height.values())
    for y, z in combinations(vertices, 2):
        scores = {}
        divisible = Counter()
        for x in vertices:
            if x in (y, z):
                continue
            edge = tuple(sorted((x, y, z)))
            ratio = Fraction(z - x, y - x)
            assert ratio not in scores
            scores[ratio] = weights[edge]
            coefficient = abs(edges[edge][edge.index(x)])
            for d in range(1, coefficient + 1):
                if coefficient % d == 0:
                    divisible[d] += weights[edge]
        assert all(d * s <= 1 for d, s in divisible.items())
        collisions = 0
        for p in PRIMES:
            counts = Counter()
            for frac, weight in scores.items():
                if frac.denominator % p:
                    counts[frac.numerator * pow(frac.denominator, -1, p) % p] += weight
            collisions += sum(w * w for w in counts.values())
        bound = Fraction(len(PRIMES), lower) + (2 * upper**2).bit_length()
        assert collisions <= bound
        report["weighted pairs"] += 1


def main():
    report = Counter()
    for sample in (
        range(14),
        [29 * i for i in range(13)] + [378],
        [0, 1, 2, 10, 12, 13, 20, 21, 25, 27, 47],
        [-24, -17, -12, -2, 4, 9, 10, 14, 15, 19, 31, 42],
    ):
        examine(sample, report)
    assert report["proper large balls"] and report["divisible coefficients"]
    for key, count in report.items():
        print(key, count)


if __name__ == "__main__":
    main()
