"""Finite tests for the density, restriction and transfer steps."""

from collections import Counter
from itertools import combinations, product
from math import gcd


def height(x, y):
    return max(x, y) // gcd(x, y)


def subsets(v):
    for r in range(1, len(v) + 1):
        yield from combinations(v, r)


def energy(v):
    return sum(m * m for m in Counter(x - y for x in v for y in v).values())


def threshold_tests():
    alphabet = tuple(range(1, 9))
    equations = [
        (a, b, c)
        for a, b, c in product(
            range(1, 4), (-3, -2, -1, 1, 2, 3), (-3, -2, -1, 1, 2, 3)
        )
        if gcd(a, b, c) == 1
    ]
    full = {
        (a, b, c): [
            (x, y, z)
            for x, y, z in product(alphabet, repeat=3)
            if a * x + b * y + c * z == 0
        ]
        for a, b, c in equations
    }
    comparisons = losses = dense = 0
    for v in subsets(alphabet):
        g = gcd(*v)
        table = {(x, y): height(x, y) for x in v for y in v}
        for (x, y), h in table.items():
            d = gcd(x, y)
            assert height(x // g, y // g) == h == height(210 * x, 210 * y)
            assert y % d == 0 and y // d <= h
        counts = {
            cut: sum(h <= cut for h in table.values()) for cut in set(table.values())
        }
        for (a, b, c), rows in full.items():
            events = [q for q in rows if all(x in v for x in q)]
            if not events:
                continue
            assert all(
                a * (x // g) + b * (y // g) + c * (z // g) == 0 for x, y, z in events
            )
            columns = [
                [(q[i], q[j]) for q in events] for i, j in combinations(range(3), 2)
            ]
            assert all(len(set(col)) == len(events) for col in columns)
            for cut, n in counts.items():
                lost = sum(
                    min(table[pair] for pair in combinations(q, 2)) <= cut
                    for q in events
                )
                occupancies = [
                    sum(table[pair] <= cut for pair in col) for col in columns
                ]
                assert max(occupancies) <= n
                assert lost <= 3 * max(occupancies)
                if 2 * lost >= len(events):
                    assert 6 * n >= len(events)
                    losses += 1
                else:
                    dense += 1
                comparisons += 1
    assert losses and dense
    print(
        f"{comparisons} height cuts, {losses} pair transfers and {dense} surviving majorities"
    )


def mixed_energy():
    alphabet = (1, 2, 3, 4, 5, 7, 10)
    energies = {v: energy(v) for v in subsets(alphabet)}
    tests = positive = 0
    for v in subsets(alphabet):
        for w in subsets(v):
            for a, b in product(range(1, 4), (-3, -2, -1, 1, 2, 3)):
                r = Counter(a * x + b * y for x in w for y in v)
                second = sum(m * m for m in r.values())
                assert second**2 <= energies[w] * energies[v]
                for c in (-3, -2, -1, 1, 2, 3):
                    hits = sum(r[-c * z] for z in v)
                    assert hits**2 <= len(v) * second
                    assert hits**4 <= len(v) ** 2 * energies[w] * energies[v]
                    positive += hits > 0
                    tests += 1
    print(f"{tests} restricted counts, {positive} nonempty")


if __name__ == "__main__":
    threshold_tests()
    mixed_energy()
