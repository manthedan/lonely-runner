"""Exact finite checks for selection and one-sided approximation."""

from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import prod

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def bits(mask):
    return [1 << i for i in range(mask.bit_length()) if mask & (1 << i)]


def select(items, k, minimum, reverse):
    """One insertion at a time, counting only currently infrequent primes."""
    selected = set()
    contacts = {b: 0 for b in bits(15)}
    charges = contacts.copy()
    frequent = 0
    order = list(range(len(items)))
    if reverse:
        order.reverse()
    while True:
        for i in order:
            if i not in selected and (items[i] & ~frequent).bit_count() < k:
                break
        else:
            break
        selected.add(i)
        for b in bits(items[i]):
            contacts[b] += 1
            if not b & frequent:
                charges[b] += 1
            if contacts[b] >= minimum:
                frequent |= b
    assert sum(charges.values()) <= (k - 1) * len(selected)
    assert all(charges[b] == minimum for b in bits(frequent))
    assert frequent.bit_count() * minimum <= (k - 1) * len(items)
    for i, support in enumerate(items):
        rare = bits(support & ~frequent)
        if i in selected:
            assert len(rare) < k
        else:
            assert len(rare) >= k
            assigned = sum(rare[:k])
            touched = sum(bool(items[u] & assigned) for u in selected)
            assert touched <= k * (minimum - 1)
    return selected


def selections():
    cases = 0
    for items in combinations_with_replacement(range(16), 5):
        for k, minimum in ((1, 1), (2, 1), (2, 2), (3, 2), (3, 3)):
            left = select(items, k, minimum, False)
            right = select(items, k, minimum, True)
            assert left == right
            cases += 1
    return cases


def projections(rows, sizes, points):
    """Compute each orthogonal component by successive averaging."""
    parts = {0: rows}
    for i, size in enumerate(sizes):
        groups = [j for j in range(len(points)) if points[j][i] == 0]
        step = prod(sizes[i + 1 :])
        new = {}
        for mask, values in parts.items():
            low = [None] * len(rows)
            for start in groups:
                ids = range(start, start + size * step, step)
                mean = sum((values[j] for j in ids), Q(0)) / size
                for j in ids:
                    low[j] = mean
            high = [v - a for a, v in zip(low, values, strict=True)]
            new[mask] = low
            new[mask | (1 << i)] = high
        parts = new
    assert all(
        sum(values[j] for values in parts.values()) == v for j, v in enumerate(rows)
    )
    return parts


def majorant(sizes, width, degree, offset):
    points = list(product(*(range(s) for s in sizes)))
    zero = [0] * len(points)
    true_union = zero.copy()
    estimate = zero.copy()
    count = 0
    tail = Q(0)
    supports = [m for m in range(1, 1 << len(sizes)) if m.bit_count() <= width]
    for counter in range(1, 7):
        mask = supports[(counter * 5 + offset) % len(supports)]
        terms = [
            int(
                all(
                    (counter * (i + 1) + offset - z) % sizes[i] == 0
                    for i, z in enumerate(p)
                    if mask >> i & 1
                )
            )
            for p in points
        ]
        parts = projections(true_union, sizes, points)
        for j, active in enumerate(terms):
            low = sum(vals[j] for m, vals in parts.items() if m.bit_count() <= degree)
            estimate[j] += active * (1 - low)
            true_union[j] |= active
            tail += (
                sum(vals[j] for m, vals in parts.items() if m.bit_count() > degree)
            ) ** 2
        count += 1

    upper = [(1 - x) ** 2 for x in estimate]
    assert all(u >= 1 - v for u, v in zip(upper, true_union, strict=True))
    error = sum((g - v) ** 2 for g, v in zip(estimate, true_union, strict=True))
    assert sum(upper) - len(points) + sum(true_union) == error <= count * tail
    parts = projections(upper, sizes, points)
    assert all(
        row == zero
        for mask, row in parts.items()
        if mask.bit_count() > 2 * (width + degree)
    )
    return len(points)


if __name__ == "__main__":
    print("Selection instances", selections())
    cases = cells = 0
    for sizes in ((2, 3, 5), (2, 2, 2, 2, 2), (2, 3, 2, 4)):
        for w, d, s in product((1, 2), (0, 1, 2), range(3)):
            cells += majorant(sizes, w, d, s)
            cases += 1
    print("One-sided polynomials", cases)
    print("Product cells", cells)
