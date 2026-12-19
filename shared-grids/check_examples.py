"""Finite diagnostics for the prime winner and separate-grid examples."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import prod


def winners():
    speeds = (41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89)
    n = len(speeds)
    changes = defaultdict(list)
    changes[0], changes[1] = [], []
    for v in speeds:
        r = Fraction(2, n * v)
        for a in range(v + 1):
            if a in (0, v) and v != speeds[0]:
                continue
            z = Fraction(a, v)
            changes[max(0, z - r)].append((v, True))
            changes[min(1, z + r)].append((v, False))

    active = set()
    counts, pairs = Counter(), Counter()
    t = 0
    for s in sorted(changes):
        counts[len(active)] += s - t
        for pair in combinations(sorted(active), 2):
            pairs[pair] += s - t
        for v, add in changes[s]:
            if add:
                assert v not in active
                active.add(v)
            else:
                active.remove(v)
        t = s

    assert not active and sum(counts.values()) == 1
    assert sum(k * val for k, val in counts.items()) == 4 - sum(
        Fraction(4, n * v) for v in speeds[1:]
    )
    assert all(mass <= Fraction(16, n * n) for mass in pairs.values())
    assert sum(value for k, value in counts.items() if k >= 3) > Fraction(1, 2)
    print(f"{len(changes)} prime winner endpoints, {len(pairs)} pair integrals")


def lines(q):
    rows = []
    for a, b in product(range(q), repeat=2):
        c = (a + b) % q
        row = {(a, j) for j in range(q)}
        col = {(j, b) for j in range(q)}
        diag = {(j, (c - j) % q) for j in range(q)}
        assert row & col == row & diag == col & diag == {(a, b)}
        rows.append((a, b, c))
    return rows


def separate():
    levels = (2, 3, 4, 5)
    rows = list(product(*(lines(q) for q in levels)))
    assert len(rows) == prod(levels) ** 2
    for i, j in combinations(range(3), 2):
        assert len({tuple((z[i], z[j]) for z in row) for row in rows}) == len(rows)
    for i, q in enumerate(levels):
        counts = Counter((row[i][0], row[i][1]) for row in rows)
        assert len(counts) == q * q
        assert all(val * q * q == len(rows) for val in counts.values())
    print(f"{len(rows)} level patterns, {3 * len(rows)} independent pairs")


if __name__ == "__main__":
    winners()
    separate()
