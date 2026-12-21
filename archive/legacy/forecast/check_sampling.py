"""Finite checks of the disclosure exchange and the sampling inversion."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, prod


def check_exchange(n, u, m):
    # Each label below denotes one root coordinate. Repeated coordinates
    # still represent separately sampled occurrences.
    labels = tuple(i // 2 for i in range(n))
    seen = defaultdict(F)
    hidden = defaultdict(F)
    for mask in product((0, 1), repeat=n):
        weight = u ** sum(mask) * (1 - u) ** (n - sum(mask))
        for side, out in ((1, seen), (0, hidden)):
            pool = [i for i in range(n) if mask[i] == side]
            for seq in permutations(pool, m):
                after = tuple(labels[i] for i in range(n) if mask[i] and i not in seq)
                key = after, tuple(labels[i] for i in seq)
                out[key] += weight
    ratio = (u / (1 - u)) ** m
    assert seen.keys() == hidden.keys()
    for key in seen:
        assert seen[key] == ratio * hidden[key]
    return len(seen)


def rank(rows):
    rows = [list(row) for row in rows]
    r = 0
    for j in range(len(rows[0])):
        pivots = [i for i in range(r, len(rows)) if rows[i][j]]
        if not pivots:
            continue
        p = pivots[0]
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            scale = rows[i][j] / rows[r][j]
            rows[i] = [x - scale * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def check_transform(d, bound, u):
    vectors = list(product(range(bound + 1), repeat=d))
    grid = [F(i + 1, bound + 2) for i in range(bound + 1)]
    matrix = []
    tests = 0
    for w in product(grid, repeat=d):
        row = []
        for n in vectors:
            total = F()
            for k in product(*(range(m + 1) for m in n)):
                weight = prod(
                    comb(a, b) * u**b * (1 - u) ** (a - b) for a, b in zip(n, k)
                )
                observed = prod(x**b for x, b in zip(w, k)) - int(not any(k))
                total += weight * observed
            expected = prod((1 - u + u * x) ** a for x, a in zip(w, n)) - (
                1 - u
            ) ** sum(n)
            assert total == expected
            if any(n):
                row.append(total)
            tests += 1
        matrix.append(row)
    assert rank(matrix) == len(vectors) - 1
    return tests, len(vectors) - 1


exchanges = tests = ranks = 0
for u in (F(1, 7), F(1, 2), F(4, 5)):
    for n in range(1, 8):
        for m in range(1, min(n, 3) + 1):
            exchanges += check_exchange(n, u, m)
    for d, bound in ((1, 8), (2, 3), (3, 2)):
        t, r = check_transform(d, bound, u)
        tests += t
        ranks += r
print(exchanges, "exchange coefficients with ordered roots")
print(tests, "binomial identities and", ranks, "independent nonempty count vectors")
