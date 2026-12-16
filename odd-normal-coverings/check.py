"""Exact checks for the seven-fifteenths theorem. Only Python's standard library.

Each row has the sense >=. All arithmetic in the checks
is integral. Run with assertions enabled.
"""

import gzip
import json
from itertools import combinations_with_replacement, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable Python assertions")

PATH = Path(__file__).resolve().parent
RANKS = ((5, 5), (7, 7), (11, 11), (13, 13), (8, 9))
PENALTY = 10000


def rank_cases(d):
    return combinations_with_replacement(range(d + 1), 3)


def rank_rows(d, h, cuts):
    # x_ai sorted. Split at 4/5 where 5x/8 = (5x-3)/2.
    for a, cut in enumerate(cuts):
        b = a * d
        for i in range(b, b + d - 1):
            yield {i: -1, i + 1: 1}, 0
        if cut:
            yield {b: 1}, 0
            yield {b + cut - 1: -5}, -4
        if cut < d:
            yield {b + cut: 5}, 4
            yield {b + d - 1: -1}, -1
        # z_a is at least the cost of the average.
        yield {**{b + i: -5 for i in range(d)}, 3 * d + a: 8 * d}, 0
        yield {**{b + i: -5 for i in range(d)}, 3 * d + a: 2 * d}, -3 * d

    # 8 times the sum of three costs is at least 8.
    for i, j in product(range(d), repeat=2):
        k = h - i - j
        if 0 <= k < d:
            row, rhs = {}, 8
            for a, r in enumerate((i, j, k)):
                upper = r >= cuts[a]
                row[a * d + r] = 20 if upper else 5
                rhs += 12 * upper
            yield row, rhs


def goal(d):
    # PENALTY * sum z_a - sum ranges >= PENALTY, omitting the ranges at 5
    penalize = int(d != 5)
    return ([penalize] + [0] * (d - 2) + [-penalize]) * 3 + [PENALTY] * 3


def unpack(cert, size):
    den, terms = cert
    assert type(den) is int and den > 0
    for j, w in terms:
        assert type(j) is int and 0 <= j < size
        assert type(w) is int and w > 0
    return den, terms


def check_rank(d, h, cuts, cert):
    rows = list(rank_rows(d, h, cuts))
    den, terms = unpack(cert, len(rows))
    coeff, rhs = [0] * (3 * d + 3), 0
    for j, w in terms:
        row, b = rows[j]
        rhs += w * b
        for i, v in row.items():
            coeff[i] += w * v
    assert coeff == [den * v for v in goal(d)]
    assert rhs >= den * PENALTY



def main():
    with gzip.open(PATH / "ranks.json.gz", "rt") as f:
        ranks = json.load(f)
    checked = 0
    for (d, h), block in zip(RANKS, ranks, strict=True):
        for cuts, cert in zip(rank_cases(d), block, strict=True):
            check_rank(d, h, cuts, cert)
            checked += 1
        print(f"Length {d}, target rank sum {h}, {len(block)} cases.")
    print(f"Verified {checked:,} integer certificates.")


if __name__ == "__main__":
    main()
