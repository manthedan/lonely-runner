"""Exact conditional Bessel and Bernoulli law checks for separation.md."""

from fractions import Fraction as F
from itertools import product
from math import prod


def bessel():
    comparisons = 0
    equal = 0
    probabilities = (F(1, 3), F(1, 2), F(4, 5))
    for context in range(4):
        rates = tuple(x if i != context else 1 - x for i, x in enumerate(probabilities))
        configurations = list(product((0, 1), repeat=len(rates)))
        masses = [
            prod(p if b else 1 - p for p, b in zip(rates, bits))
            for bits in configurations
        ]

        def inner(f, g, w=masses):
            return sum(p * x * y for p, x, y in zip(w, f, g))

        centered = [
            [bits[i] - q for bits in configurations] for i, q in enumerate(rates)
        ]
        for i, f in enumerate(centered):
            assert inner(f, [1] * len(f)) == 0
            for j, g in enumerate(centered):
                assert inner(f, g) == (rates[i] * (1 - rates[i]) if i == j else 0)
        for mask in range(2 ** len(configurations)):
            g = [(mask >> i) & 1 for i in range(len(configurations))]
            lhs = sum(inner(f, g) ** 2 / inner(f, f) for f in centered)
            rhs = inner(g, g)
            assert lhs <= rhs
            comparisons += 1
            equal += int(lhs == rhs)
    print(f"{comparisons} conditional Bessel inequalities, {equal} equality cases")


def bernoulli():
    tests = 0
    for rates in product((F(), F(1, 4), F(1, 2), F(1)), repeat=4):
        outcomes = list(product((0, 1), repeat=4))
        masses = [
            prod(p if bit else 1 - p for bit, p in zip(bits, rates))
            for bits in outcomes
        ]
        assert sum(masses) == 1
        assert (masses[0] == 0) == any(p == 1 for p in rates)
        for choose in outcomes:
            realized = sum(
                weight
                for bits, weight in zip(outcomes, masses)
                if all(x >= y for x, y in zip(bits, choose))
            )
            assert realized == prod(p for p, y in zip(rates, choose) if y)
            tests += 1
    print(f"{tests} Bernoulli joint occurrence identities")


if __name__ == "__main__":
    bessel()
    bernoulli()
