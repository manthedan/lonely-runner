"""Exact tests for the divisor profile argument."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def bits(mask, n):
    return [i for i in range(n) if mask & (1 << i)]


def all_subsets(mask):
    s = mask
    while True:
        yield s
        if not s:
            return
        s = (s - 1) & mask


def closure_tests():
    # A binary line, a ternary line, one always-kept point and an absent one.
    n = 9
    cuts = Counter()
    for a, b in product(range(2), repeat=2):
        for u, v in product(range(3), repeat=2):
            values = (a, b, (a + b) % 2, u, v, (u + v) % 3, (u + 2 * v) % 3, 0, 1)
            cuts[sum(1 << i for i, x in enumerate(values) if x == 0)] += 1
    full = (1 << 7) - 1
    d = [
        Q(sum(count for m, count in cuts.items() if (s & m) == s), 36)
        for s in range(1 << n)
    ]

    def closure(s):
        return sum(1 << i for i in range(7) if d[s | (1 << i)] == d[s])

    classes = [d[1 << i] for i in range(n)]
    circuits = []
    moves = 0
    for s in range(full + 1):
        cl = closure(s)
        assert closure(cl) == cl and cl & s == s
        for m in cuts:
            if s & m == s:
                assert cl & m == cl
        dependent = False
        for i in bits(full ^ s, 7):
            ratio = d[s | 1 << i] / d[s]
            assert ratio in (1, classes[i])
            for j in bits(full ^ cl, 7):
                if closure(s | 1 << i) & (1 << j):
                    assert closure(s | 1 << j) & (1 << i)
                    moves += 1
        for i in bits(s, 7):
            dependent |= d[s] == d[s ^ (1 << i)]
        if dependent and not any(s & c == c for c in circuits):
            circuits.append(s)
            assert len({classes[i] for i in bits(s, 7)}) == 1
    assert len(circuits) == 5
    tests = 0
    for u in range(full + 1):
        relevant = [c for c in circuits if c & u == c]
        tally = 0
        for s in all_subsets(u):
            heads = [c & -c for c in relevant if (c ^ (c & -c)) & s == (c ^ (c & -c))]
            if not heads:
                tally += (-1) ** s.bit_count()
                continue
            x = max(heads)
            t = s ^ x
            assert x & closure(s)
            assert (
                max((c & -c) for c in relevant if (c ^ (c & -c)) & t == (c ^ (c & -c)))
                == x
            )
            tests += 1
        assert tally == int(not u)
    return moves, tests


def compare(rows):
    k = len(rows)
    means = [Q(sum(col), k) for col in zip(*rows)]
    centered = [[x - a for x, a in zip(row, means)] for row in rows]

    def gram(m):
        return sum(
            sum(x * y for x, y in zip(a, b)) ** 2 for a, b in product(m, repeat=2)
        )

    assert gram(centered) == gram(list(zip(*centered)))
    assert sum(
        sum(x != y for x, y in zip(a, b)) for a, b in product(rows, repeat=2)
    ) == k * k * sum(2 * a * (1 - a) for a in means)
    return means


def profile_tests():
    tests = 0
    for n in range(2, 10):
        for r in range(1, n):
            rows = [
                tuple(int(i in c) for i in range(n)) for c in combinations(range(n), r)
            ]
            assert len(rows) == comb(n, r)
            assert compare(rows) == [Q(r, n)] * n
            tests += 1
    for size in range(1, 4):
        for entries in product((0, 1), repeat=3 * size):
            rows = [entries[i : i + size] for i in range(0, len(entries), size)]
            compare(rows)
            tests += 1
    return tests


def numerical_tests():
    for j in range(301):
        b = Q(j, 900)
        assert (1 - 2 * b) ** 2 / (4 * (1 - b)) >= Q(1, 24)
        assert 2 * b * (1 - b) <= Q(4, 9)
        m = 1 + Q(j, 300)
        if m <= Q(3, 2):
            assert 1 - m + m * m / 2 - m**3 / 6 >= Q(1, 16)
        s = (6 - m) / 17
        assert 0 < s < m
        gap = 18 - 18 * m + Q(13, 2) * m * m + (6 - m) * s - Q(17, 2) * s * s - m**3
        assert gap >= Q(8, 17)
    return 301


if __name__ == "__main__":
    moves, toggles = closure_tests()
    print(moves, "exchange tests and", toggles, "broken-circuit toggles")
    print(profile_tests(), "incidence matrices")
    print(numerical_tests(), "parameter tests")
