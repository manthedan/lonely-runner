"""Check the two median cuts and the projection inequalities by enumeration."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

POINTS = list(product((0, 1), repeat=3))
PAIRS = list(combinations(range(3), 2))


def probability_cut(weights, scores, d, normalizer, median, high):
    # The lower cut uses low = {s < median}, the upper cut low = {s <= median}.
    flags = [
        tuple(s[k] <= median if high else s[k] < median for k in range(d))
        for s in scores
    ]
    total_low = sum(weight * sum(row) for weight, row in zip(weights, flags))
    crossing = sum(
        weight for weight, row in zip(weights, flags) if any(row) and not all(row)
    )
    terms = Fraction(0)
    for i, j in product(range(d), repeat=2):
        if i == j:
            continue
        for value in range(2):
            mass = sum(
                weight
                for weight, point, row in zip(weights, POINTS, flags)
                if point[i] == value and row[i]
            )
            if mass:
                count = sum(
                    weight
                    for weight, point, row in zip(weights, POINTS, flags)
                    if point[i] == value and row[i] and not row[j]
                )
                terms += Fraction(count * count, mass)
    assert terms * (d - 1) * total_low >= crossing * crossing
    return Fraction(total_low, d * normalizer)


def likelihood(weights, positions):
    counts = Counter()
    for num, row in zip(weights, POINTS):
        counts[tuple(row[i] for i in positions)] += num
    out = 1
    for num in counts.values():
        out *= num**num
    return out


def potential(weights, d):
    # Exponentiate total weight times the sum of pair mutual informations.
    total = sum(weights)
    result = Fraction(1)
    singles = [likelihood(weights, [i]) for i in range(d)]
    for i, j in combinations(range(d), 2):
        result *= Fraction(
            total**total * likelihood(weights, [i, j]), singles[i] * singles[j]
        )
    return result


def split_cost(weights, flags, d):
    return potential(
        [n if yes else 0 for n, yes in zip(weights, flags)], d
    ) * potential([0 if yes else n for n, yes in zip(weights, flags)], d)


def check_law(weights, levels, d):
    total = sum(weights)
    scores = [tuple(levels[i][point[i]] for i in range(3)) for point in POINTS]
    all_values = sorted(
        v
        for weight, row in zip(weights, scores)
        for v in row[:d]
        for _ in range(weight)
    )
    median = all_values[len(all_values) // 2]
    lower = probability_cut(weights, scores, d, total, median, False)
    upper = 1 - probability_cut(weights, scores, d, total, median, True)
    assert lower <= Fraction(1, 2) and upper <= Fraction(1, 2)
    pair_masses = {}
    all_high = tuple(all(v > median for v in row[:d]) for row in scores)
    joint = Fraction(sum(k for k, yes in zip(weights, all_high) if yes), total)
    information = potential(weights, d)
    if joint:
        n = joint * total
        n = n.numerator
        children = split_cost(weights, all_high, d)
        event_entropy = Fraction(total**total, n**n * (total - n) ** (total - n))
        assert information / children >= (1 / upper) ** (
            d * (d - 1) * n
        ) / event_entropy ** (d * (d - 1) // 2)
    if upper and upper == joint:
        assert (
            split_cost(weights, all_high, d) * event_entropy ** (d * (d - 1) // 2)
            == information
        )
    for i, j in PAIRS:
        counts = {}
        for weight, point in zip(weights, POINTS):
            if weight:
                pair = point[i], point[j]
                counts[pair] = counts.get(pair, 0) + weight
        pair_masses[i, j] = counts
    checked = [0, 0]
    for i in range(d):
        event = [all(row[i] < row[j] for j in range(3) if j != i) for row in scores]
        event_mass = Fraction(sum(k for k, yes in zip(weights, event) if yes), total)
        for case in range(2):
            chosen = [
                point
                for k, row, point, yes in zip(weights, scores, POINTS, event)
                if k and yes and (row[i] >= median) == case
            ]
            if not chosen:
                continue
            value = Fraction(1)
            for j, l in PAIRS:
                if 3 - j - l >= d:
                    continue
                support = {(point[j], point[l]) for point in chosen}
                numerator = sum(pair_masses[j, l][pair] for pair in support)
                value *= Fraction(numerator, total)
            if d == 3:
                bound = 9 * upper**2 * (event_mass + joint) if case else 9 * lower**2
            else:
                bound = event_mass + joint if case else 2 * lower
            assert value <= bound
            checked[case] += 1
    return checked


def main():
    for d in (2, 3):
        laws, counts = 0, [0, 0]
        for weights in product(range(3), repeat=8):
            if not any(weights):
                continue
            # Includes ties, unequal ranges, negative levels, and repeat values.
            levels = tuple((weights[i] - 1, 2 * weights[i + 3] - 1) for i in range(3))
            increments = check_law(weights, levels, d)
            counts = [a + b for a, b in zip(counts, increments)]
            laws += 1
        print(f"d={d}, laws={laws}, median cuts={2 * laws}, projected events={counts}")


if __name__ == "__main__":
    main()
