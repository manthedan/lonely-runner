"""Exact finite checks of erasing.md for atomic incidence laws."""

from fractions import Fraction as Q
from itertools import product
from math import prod


def contained(t, s):
    return t & s == t


def allocation_exists(s, weights, capacity):
    """Integer max flow for patterns replicated as needed."""
    vertices = [i for i in range(3) if s >> i & 1]
    occupants = [[] for _ in weights]

    def augment(i, seen):
        for j, m in enumerate(weights):
            if j not in seen and m and j >> i & 1:
                seen.add(j)
                if len(occupants[j]) < m:
                    occupants[j].append(i)
                    return True
                for k, old in enumerate(occupants[j]):
                    if augment(old, seen):
                        occupants[j][k] = i
                        return True
        return False

    return all(augment(i, set()) for i in vertices for _ in range(capacity))


n_laws = n_bounds = n_assignments = n_products = 0
patterns = range(8)
for row in product(range(2), repeat=8):
    if not sum(row):
        continue
    n_laws += 1
    density = [sum(row[t] for t in patterns if contained(t, s)) for s in patterns]
    freq = [sum(row[t] for t in patterns if t >> i & 1) for i in range(3)]
    for base in (Q(3, 4), Q(6, 7)):
        for w in ([1, 1, 1], freq):
            penalty = [
                base ** sum(w[i] for i in range(3) if t >> i & 1) for t in patterns
            ]
            for norm in (0, 1):
                den = [1 + norm * t.bit_count() for t in patterns]
                for bound in (2, 3):
                    choices = [t for t in patterns if t.bit_count() <= bound]
                    selected = max(
                        choices, key=lambda t: density[t] * penalty[t] / den[t]
                    )
                    mass = density[selected]
                    if not mass:
                        continue
                    for t in patterns:
                        if contained(t, selected):
                            left = density[selected ^ t] * den[selected]
                            right = mass * penalty[t] * den[selected ^ t]
                            assert left <= right
                            n_bounds += 1
                    if norm:
                        capacities = [
                            row[t] * den[selected] * int(contained(t, selected))
                            for t in patterns
                        ]
                        assert allocation_exists(selected, capacities, mass)
                        n_assignments += 1
                    q = (Q(0), Q(1, 3), Q(3, 4))
                    left = sum(
                        row[t] * prod(q[i] for i in range(3) if t >> i & 1)
                        for t in patterns
                        if contained(t, selected)
                    )
                    right = mass * prod(
                        q[i] + (1 - q[i]) * base ** w[i]
                        for i in range(3)
                        if selected >> i & 1
                    )
                    assert left <= right
                    n_products += 1

for i in range(1, 101):
    eps = Q(i, 100)
    assert (1 - eps / 8) * (1 + eps / 3) >= 1 + eps / 6

print("binary laws", n_laws, "subset comparisons", n_bounds)
print("fractional assignments", n_assignments, "product inequalities", n_products)
