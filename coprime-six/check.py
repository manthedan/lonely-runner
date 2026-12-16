"""Exact checks for the two-fifths theorem. Only Python's standard library.

Each row of the first proof has the sense >=. All arithmetic in both checks
is integral. Run with assertions enabled.
"""

import gzip
import json
from itertools import combinations_with_replacement, product
from math import gcd
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable Python assertions")

PATH = Path(__file__).resolve().parent
RANKS = ((11, 11), (13, 13), (17, 17), (19, 19), (23, 25))
PENALTY = 2000
M = 35
TRIPLES = sorted({
    tuple(sorted((i, j, (i + j) % M)))
    for i, j in product(range(M), repeat=2) if gcd(i, j, M) == 1
})
UNITS = [a for a in range(M) if gcd(a, M) == 1]


def rank_cases(d):
    return combinations_with_replacement(range(d + 1), 3)


def rank_rows(d, h, cuts):
    # x_ai sorted. Split at 9/13 where 5x/9 = 2x-1.
    for a, cut in enumerate(cuts):
        b = a * d
        for i in range(b, b + d - 1):
            yield {i: -1, i + 1: 1}, 0
        if cut:
            yield {b: 1}, 0
            yield {b + cut - 1: -13}, -9
        if cut < d:
            yield {b + cut: 13}, 9
            yield {b + d - 1: -1}, -1
        # z_a is at least the cost of the average.
        yield {**{b + i: -5 for i in range(d)}, 3 * d + a: 9 * d}, 0
        yield {**{b + i: -2 for i in range(d)}, 3 * d + a: d}, -d

    # 9 times the sum of three costs is at least 9.
    for i, j in product(range(d), repeat=2):
        k = h - i - j
        if 0 <= k < d:
            row, rhs = {}, 9
            for a, r in enumerate((i, j, k)):
                upper = r >= cuts[a]
                row[a * d + r] = 18 if upper else 5
                rhs += 9 * upper
            yield row, rhs


def goal(d):
    # PENALTY * sum z_a - sum ranges >= PENALTY
    return ([1] + [0] * (d - 2) + [-1]) * 3 + [PENALTY] * 3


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


def independent():
    # Adding index j is forbidden exactly if a triple with largest
    # entry j already has all its smaller entries.
    forbidden = [[] for _ in range(M)]
    for t in TRIPLES:
        forbidden[max(t)].append(sum(1 << v for v in set(t) if v < max(t)))

    def visit(start, mask):
        yield mask
        for j in range(start, M):
            if not any(mask & f == f for f in forbidden[j]):
                yield from visit(j + 1, mask | (1 << j))

    return visit(0, 0)


def orbit(mask):
    s = [i for i in range(M) if mask >> i & 1]
    return {sum(1 << (a * i % M) for i in s) for a in UNITS}


def packing_row(mask, t):
    # Low entries have variable -d_i, all others s_i. With one low
    # use -3d_i + 2s_j + 2s_k. With two use -d_i - d_j + s_k.
    low = [(mask >> v) & 1 for v in t]
    assert sum(low) in (1, 2)
    return [2 + x for x in low] if sum(low) == 1 else [1, 1, 1]


def check_packing(mask, cert):
    den, terms = unpack(cert, len(TRIPLES))
    coeff = [0] * M
    for j, w in terms:
        t = TRIPLES[j]
        for i, v in zip(t, packing_row(mask, t)):
            coeff[i] += w * v
    for i, v in enumerate(coeff):
        if mask >> i & 1:
            assert v >= 3 * den
        else:
            assert v <= den


def read(name):
    with gzip.open(PATH / (name + ".json.gz"), "rt") as f:
        return json.load(f)


def main():
    ranks = read("ranks")
    checked = 0
    for (d, h), block in zip(RANKS, ranks, strict=True):
        for cuts, cert in zip(rank_cases(d), block, strict=True):
            check_rank(d, h, cuts, cert)
            checked += 1
    print(f"Verified {checked:,} integer rank certificates.")
    covered, count = set(), 0
    for mask, cert in read("packing"):
        assert type(mask) is int and 0 <= mask < 1 << M
        assert mask not in covered
        check_packing(mask, cert)
        covered.update(orbit(mask))
        count += 1
    assert 0 not in covered
    covered.add(0)
    total, maximum = 0, set()
    for mask in independent():
        covered.remove(mask)
        total += 1
        if mask.bit_count() >= 14:
            maximum.add(mask)
    assert not covered
    assert maximum == orbit(sum(1 << i for i in range(M) if i % 5 in (1, 4)))
    print(f"Verified {count:,} integer packings covering all {total-1:,} nonempty masks.")
    print("The only independent sets of size >=14 are the two lifts from 5.")


if __name__ == "__main__":
    main()
