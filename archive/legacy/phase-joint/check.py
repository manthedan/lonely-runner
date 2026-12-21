"""Finite checks for the conditional phase argument. Run with assertions."""

from fractions import Fraction as F
from itertools import product
from math import prod


def bits(mask):
    return [1 << j for j in range(mask.bit_length()) if mask >> j & 1]


def subsets(mask):
    return [s for s in range(mask + 1) if s & mask == s]


def event_tables(n):
    """Compare the two-test exclusion with the smallest-set rule."""
    full = 2**n - 1
    sets = list(range(full + 1))
    edges = [(i, c) for c in sets for i in bits(full ^ c)]
    counts = [0, 0, 0]
    for word in range(0, 1 << len(sets), 2):
        table = [(word >> j) & 1 for j in sets]
        if not all(table[c] <= table[i | c] for i, c in edges):
            continue
        counts[0] += 1
        steps = [(i, c) for i, c in edges if table[c] < table[c | i]]
        allowed = all(i == k or k & c for i, c in steps for k, _ in steps)
        closed = all(table[s & t] == table[s] * table[t] for s in sets for t in sets)
        assert closed == allowed
        if closed:
            counts[1] += 1
            if word:
                first = min(s for s in sets if table[s])
                assert all(table[s] == (s & first == first) for s in sets)
        else:
            counts[2] += 1
    assert counts[1] == full + 1
    return counts


def tests(n, primes):
    """Count adaptive tests in a triangular order and in both directions."""
    full = 2**n - 1
    total = prod(primes)
    rows = list(product(range(total), repeat=n))

    def accept(row, i, c, d):
        x = row[i.bit_length() - 1]
        y = sum(row[b.bit_length() - 1] for b in bits(c))
        return (x - y * y - c - d // 2) % d == 0

    checks = overlaps = cycles = 0
    for d in (d for d in range(2, total + 1) if total % d == 0):
        events = {}
        for i in bits(full):
            for c in subsets(full ^ i):
                events[i, c] = {r for r in rows if accept(r, i, c, d)}
                assert d * len(events[i, c]) == len(rows)
                checks += 1

        for (i, c), s in events.items():
            for (k, _), t in events.items():
                if i == k:
                    continue
                if not k & c:
                    assert len(s & t) * d * d == len(rows)
                    overlaps += 1
                elif len(s & t) * d * d > len(rows):
                    cycles += 1
    assert cycles
    return checks, overlaps, cycles


def interactions(n, q):
    """Model each active support by one additive equation modulo q."""
    full = 2**n - 1
    rows = list(product(range(q), repeat=n))

    def total(row, s):
        return sum(row[b.bit_length() - 1] for b in bits(s))

    def law(s):
        # Density relative to uniform measure. At fixed q these laws
        # are absolutely continuous, representing finite partitions.
        if not s:
            return [1] * len(rows)
        return [q * int((total(row, s) - s) % q == 0) for row in rows]

    measures = [law(s) for s in range(full + 1)]
    projected = deletions = 0
    for s, weights in enumerate(measures):
        assert sum(weights) == len(rows)
        for j in range(full + 1):
            hist = {}
            for row, weight in zip(rows, weights, strict=True):
                key = tuple(row[b.bit_length() - 1] for b in bits(j))
                hist[key] = hist.get(key, 0) + weight
            projected += 1
            if not s or s & j != s:
                assert set(hist.values()) == {q ** (n - j.bit_count())}
                deletions += 1
            else:
                assert len({k for k, v in hist.items() if v}) * q == len(hist)

    masses = [F(1 + s, (full + 1) * (full + 2) // 2) for s in range(full + 1)]
    mixed = [
        sum(m * w for m, w in zip(masses, ws, strict=True))
        for ws in zip(*measures, strict=True)
    ]
    assert sum(mixed) == len(rows)
    tested = 0
    for s in range(1, full + 1):
        # A product of mean-zero factors on support s.
        values = [
            prod((q - 1 if row[b.bit_length() - 1] == 0 else -1) for b in bits(s))
            for row in rows
        ]

        def integral(weights, values=values):
            return F(
                sum(v * w for v, w in zip(values, weights, strict=True)), len(rows)
            )

        assert integral(mixed) == masses[s] * integral(measures[s])
        assert abs(integral(mixed)) <= masses[s] * max(map(abs, values))
        if q == 2:
            assert abs(integral(mixed)) == masses[s]
        tested += 1
    return projected, deletions, tested


if __name__ == "__main__":
    print("Upper sets, allowed and excluded", event_tables(4))
    print("Individual, triangular and excess cyclic tests", tests(3, (2, 3, 5)))
    for q in (2, 3, 4, 5):
        print("Projection, uniform and interaction tests", q, interactions(4, q))
