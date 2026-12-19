"""Finite checks for the Poisson theorem. Run with assertions enabled."""

from collections import Counter
from fractions import Fraction
from functools import reduce
from itertools import combinations, product
from operator import xor


def subsets(points):
    points = sorted(points)
    for length in range(len(points) + 1):
        for subset in combinations(points, length):
            yield frozenset(subset)


def binary_span(points):
    span = {0}
    for x in points:
        span |= {x ^ y for y in span}
    return frozenset(span)


def rank(points):
    return len(binary_span(points)).bit_length() - 1


def independent(points):
    return rank(points) == len(points)


def petals(b, copies, counters):
    # Shared point 1. The other basis vectors are local to a single petal.
    flowers = []
    for index in range(copies):
        local = [1 << (1 + index * (b - 1) + j) for j in range(b - 1)]
        flowers.append(frozenset(local + [reduce(xor, local, 1)]))
    for flower in flowers:
        assert independent(flower)
        for part in subsets(flower):
            assert (1 in binary_span(part)) == (part == flower)
            counters["minimal supports"] += 1
    for selected in subsets(range(copies)):
        if not selected:
            continue
        union = frozenset().union(*(flowers[i] for i in selected))
        assert rank(union) == len(selected) * (b - 1) + 1
        if len(selected) == 2:
            assert all(independent(union - {x}) for x in union)
        counters["petal families"] += 1
    # The L^2 error of the finite average in (P5) against its limiting event.
    dim = 1 + copies * (b - 1)
    error = 0
    for form in range(1 << dim):
        kernel = [x for x in set().union(*flowers) if (form & x).bit_count() % 2 == 0]
        count = sum(flower.issubset(kernel) for flower in flowers)
        target = int(form & 1 == 0)
        assert not count or target
        error += (count * 2 ** (b - 1) - copies * target) ** 2
        counters["petal forms"] += 1
    assert Fraction(error, copies**2 * 2**dim) == Fraction(2 ** (b - 1) - 1, 2 * copies)


def contractions(n, counters):
    # Build triangles in independent planes, one plane per nonempty subset.
    # Contract interior points on crossing lines as in Growth.
    targets = sorted(subsets(range(n)), key=lambda s: (len(s), sorted(s)))[1:]
    planes = {}
    for j, target in enumerate(targets):
        a, b = 1 << (2 * j), 1 << (2 * j + 1)
        planes[target] = [a, b, a ^ b]
    basis = [planes[frozenset({j})][0] for j in range(n)]
    assigned = {}
    for target in targets:
        if len(target) == 1:
            assigned[target] = basis[next(iter(target))]
            continue
        j = min(target)
        x, y = assigned[target - {j}], basis[j]
        assert x and y and x != y
        plane = planes[target]
        for i, old in enumerate([x, y]):
            # Eliminate a fresh coordinate by the relation identifying it with old.
            fresh = plane[i]
            assert fresh.bit_count() == 1
            element = fresh ^ old
            assert element not in (0, fresh, old)
            for triangle in planes.values():
                for h, entry in enumerate(triangle):
                    if fresh & entry:
                        triangle[h] ^= element
            assert plane[i] == old
            assert all(not (fresh & entry) for entry in assigned.values())
            counters["contractions"] += 1
        assigned[target] = plane[2]
        assert assigned[target] == reduce(xor, (basis[i] for i in target))
    assert frozenset(assigned.values()) == binary_span(basis) - {0}


def translated_centers(counters):
    # Multiplier d=3/2. B has a factor 2 so the fixed denominator is harmless.
    d = Fraction(3, 2)
    for p in (5, 7, 11):
        for h in range(1, 5):
            for digit, j, n, u, b in product(
                range(1, p), range(h), range(-5, 6), (1, 2), (0, Fraction(1, 3))
            ):
                offset = Fraction(2 * digit, p**h)
                center = Fraction(n, u * p**j) - Fraction(1, 2)
                w = (d * (center + offset + b)).denominator
                assert w % (p**h) == 0
                before = d * w * (center + b)
                assert before.denominator == 1 and before % p == 0
                assert (d * w * offset).denominator == 1
                counters["shifted centers"] += 1


def profile_expansion(matroid, counters):
    """Test (C1) coefficient by coefficient for every flat of a restriction."""
    closed = {a: binary_span(a) & matroid for a in subsets(matroid) if independent(a)}
    bases = Counter(closed.values())
    weights = Counter()
    used = Counter()
    for a, flat in closed.items():
        # Compute broken circuits after contraction by flat, retaining parallels.
        broken = []
        for circuit in subsets(matroid - flat):
            if not independent(a | circuit) and all(
                independent(a | (circuit - {x})) for x in circuit
            ):
                broken.append(circuit - {min(circuit)})
        for b in subsets(matroid - flat):
            if any(missing <= b for missing in broken):
                continue
            full = a | b
            assert full in closed
            # Recompute the same condition using only the closure of full.
            for x in closed[full] - flat:
                assert x not in binary_span(a | {y for y in b if y > x})
            used[full] += 1
            weights[flat] += Fraction((-1) ** len(b), bases[flat])
            counters["profile terms"] += 1
    assert all(value == int(flat == matroid) for flat, value in weights.items())
    assert weights[matroid] == 1
    assert all(used[s] <= 2 ** len(s) for s in closed)
    counters["profile records"] += 1


if __name__ == "__main__":
    tests = Counter()
    for petal_size, number in product(range(2, 5), range(2, 5)):
        petals(petal_size, number, tests)
    for size in range(2, 8):
        contractions(size, tests)
    translated_centers(tests)
    for record in subsets(range(1, 8)):
        profile_expansion(record, tests)
    for record in (range(1, 10), range(7, 16), (1, 2, 4, 8, 16, 31)):
        profile_expansion(frozenset(record), tests)
    for label, total in sorted(tests.items()):
        print(label, total)
