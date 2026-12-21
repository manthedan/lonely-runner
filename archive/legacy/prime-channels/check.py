"""Finite diagnostics for the hidden prime channel arguments."""

from itertools import combinations_with_replacement, product
from math import prod


def posterior_products():
    """Check posterior and index identities for independent local digit rules."""
    sizes = (2, 3, 5)
    points = list(product(*(range(size) for size in sizes)))
    masks = list(product(range(2), repeat=len(sizes)))
    labels = {
        point: tuple((1 - x) % q for x, q in zip(point, sizes)) for point in points
    }

    def project(point, mask):
        return tuple(x for x, keep in zip(point, mask) if keep)

    count = 0
    for sample in points:
        for observed in masks:
            choices = [
                x for x in points if project(x, observed) == project(sample, observed)
            ]
            counts = [
                sum(labels[x][i] == labels[sample][i] for x in choices)
                for i in range(len(sizes))
            ]
            for subset in masks:
                joint = sum(
                    project(labels[x], subset) == project(labels[sample], subset)
                    for x in choices
                )
                separate = prod(
                    n if keep else len(choices) for n, keep in zip(counts, subset)
                )
                assert joint * len(choices) ** (len(sizes) - 1) == separate
                modulus = prod(project(sizes, subset))
                index = prod(q for q, a, s in zip(sizes, observed, subset) if a and s)
                assert joint * modulus == index * len(choices)
                count += 1
    return count


def digit_rounding():
    """Check small terms cannot hide an integer discrepancy from a random subset."""
    checked = 0
    for numerators in product(range(-2, 3), repeat=6):
        if not sum(numerators) or sum(numerators) % 8:
            continue
        distribution = [1] + [0] * 7
        for x in numerators:
            distribution = [
                n + distribution[(i - x) % 8] for i, n in enumerate(distribution)
            ]
        assert sum(distribution) == 2 ** len(numerators)
        assert 2 * distribution[0] <= sum(distribution)
        checked += 1
    return checked


def lines(q):
    """List affine lines by their membership bit masks in a prime plane."""
    result = []
    full = (1 << (q * q)) - 1
    for a, b in [(1, x) for x in range(q)] + [(0, 1)]:
        cosets = []
        for z in range(q):
            cosets.append(
                sum(
                    1 << (q * x + y)
                    for x in range(q)
                    for y in range(q)
                    if (a * x + b * y) % q == z
                )
            )
        assert sum(cosets) == full
        result.extend(cosets)
    assert len(set(result)) == q * (q + 1)
    return result


def affine_scores():
    """Score optimization with one other label on the same finite plane."""
    checks = 0
    for q in (2, 3, 5, 7):
        full = (1 << (q * q)) - 1
        candidates = []
        planes = lines(q)
        for line in planes:
            candidates.append((line, full))
            candidates.extend((1 << i, line) for i in range(q * q) if line & (1 << i))
        for z in range(q):
            label = planes[z]

            def scaled_score(pair, given, label=label, q=q):
                small, large = pair
                assert (label & given).bit_count() * q == given.bit_count()
                return (
                    q * (small & given & label).bit_count()
                    - 2 * (small & given).bit_count()
                    + (large & given).bit_count()
                    - given.bit_count()
                )

            source = [scaled_score(pair, full) for pair in candidates]
            assert max(source) == q * (q - 2)
            for other in planes[q:]:
                target = [scaled_score(pair, other) for pair in candidates]
                assert max(target) == q - 2
                for old, new in zip(source, target):
                    if old == q * (q - 2):
                        assert new == q - 2
                    checks += 1
    return checks


def hyperplanes():
    """Test local dimension and the gap left by imperfect partitions."""
    compatible = tuples = partitions = 0
    for q in (2, 3, 5):
        planes = lines(q)
        for a, b, c in product(planes, repeat=3):
            common = a & b & c
            if common:
                assert common in (a & b, a & c, b & c)
                compatible += 1
        good = 0
        for family in combinations_with_replacement(range(len(planes)), q):
            union = 0
            for i in family:
                union |= planes[i]
            missing = q * q - union.bit_count()
            if missing:
                assert missing >= q - 1
            else:
                assert len({i // q for i in family}) == 1
                assert len(set(family)) == q
                good += 1
            tuples += 1
        assert good == q + 1
        partitions += good
    return compatible, tuples, partitions


def holder_bound():
    """All triples of events on a binary product with two users per bit."""
    tested = 0
    for first, second, third in product(range(16), repeat=3):
        intersection_size = sum(
            bool(first & (1 << (2 * i + j)))
            and bool(second & (1 << (2 * j + k)))
            and bool(third & (1 << (2 * k + i)))
            for i, j, k in product(range(2), repeat=3)
        )
        assert intersection_size**2 <= (
            first.bit_count() * second.bit_count() * third.bit_count()
        )
        tested += 1
    return tested


if __name__ == "__main__":
    print("posteriors, rounding", posterior_products(), digit_rounding())
    print("scores", affine_scores())
    print("compatible, families, partitions", *hyperplanes())
    print("product bounds", holder_bound())
