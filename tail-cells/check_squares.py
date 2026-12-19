"""Exact square decomposition behind squares.md (2)–(4)."""

from fractions import Fraction as F
from itertools import product


def splitting():
    # Two child cells, two equally weighted conditional laws.
    # Check both nonnegative deficits separately.
    states = [(F(i, 3), F(j, 3)) for i, j in product(range(4), repeat=2) if i + j <= 3]
    comparisons = joint = equality = 0
    for first, second in product(states, repeat=2):
        parent = (sum(first) ** 2 + sum(second) ** 2) / 2
        restricted = sum(z * z for z in first + second) / 2
        projected = sum(((x + y) / 2) ** 2 for x, y in zip(first, second))
        cross = first[0] * first[1] + second[0] * second[1]
        variation = sum((x - y) ** 2 for x, y in zip(first, second)) / 4
        assert parent >= restricted >= projected
        assert parent - restricted == cross
        assert restricted - projected == variation
        assert (parent == projected) == (first == second and not first[0] * first[1])
        comparisons += 1
        joint += int(cross > 0)
        equality += int(parent == projected)
    print(
        f"{comparisons} square decompositions, {joint} genuine cross terms, {equality} equality cases"
    )


def variance():
    # Check that conditional variance of independent possible
    # time points is mean minus the sum of their squared masses.
    rates = (F(), F(1, 5), F(1, 2), F(3, 4), F(1))
    checked = 0
    for row in product(rates, repeat=4):
        probabilities = {0: F(1)}
        for probability in row:
            new = {}
            for n, p in probabilities.items():
                new[n] = new.get(n, F()) + p * (1 - probability)
                new[n + 1] = new.get(n + 1, F()) + p * probability
            probabilities = new
        mean = sum(n * p for n, p in probabilities.items())
        var = sum((n - mean) ** 2 * p for n, p in probabilities.items())
        assert mean == sum(row)
        assert mean - var == sum(a * a for a in row)
        checked += 1
    print(f"{checked} marked Bernoulli conditional variance identities")


if __name__ == "__main__":
    splitting()
    variance()
