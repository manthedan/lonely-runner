"""Exact small examples of the design and centered count arguments."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, pairwise
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

rng = Random(20261218)


def rank(rows):
    basis = {}
    for row in rows:
        x = list(map(F, row))
        for i in range(len(x)):
            v = x[i]
            if not v:
                continue
            if i not in basis:
                basis[i] = [y / v for y in x]
                break
            x = [a - v * b for a, b in zip(x, basis[i])]
    return len(basis)


def vertices(n):
    # Distinct slopes in the plane. Every triple has a full relation.
    scale = [rng.randint(1, 9) for i in range(n)]
    return [(s, (i - 1) * s) for i, s in enumerate(scale)]


def design(v, scaled):
    n = len(v)
    indices = range(n)
    rows = {}
    wt = {}
    masses = [0] * n if scaled else [rng.randint(1, 9) for i in indices]
    gamma = [rng.randint(1, 8) for i in indices]
    pair_weight = defaultdict(int)
    for e in combinations(indices, 3):
        if e[:2] != (0, 1) and rng.randrange(4) == 0:
            continue
        c = [0] * n
        scale = rng.randint(1, 5)
        for t in range(3):
            x, y = v[e[t - 2]], v[e[t - 1]]
            c[e[t]] = x[0] * y[1] - x[1] * y[0]
        for u in range(2):
            assert sum(c[i] * v[i][u] for i in e) == 0
        row = [c[i] * gamma[i] * scale for i in indices]
        rows[e] = row
        if scaled:
            wt[e] = sum(x * x for x in row)
            for i in e:
                masses[i] += row[i] ** 2
        else:
            wt[e] = rng.randint(1, 300)
        for pair in combinations(e, 2):
            pair_weight[pair] += wt[e]
    K = max(F(w, masses[i] * masses[j]) for (i, j), w in pair_weight.items())

    def weight(A):
        return sum(w for e, w in wt.items() if A.issuperset(e))

    def mass(A):
        return sum(masses[i] for i in A)

    subsets = [set(t) for r in range(1, n + 1) for t in combinations(indices, r)]
    A = max(subsets, key=lambda t: (F(weight(t), mass(t)), -len(t)))
    total = weight(A)
    M = mass(A)
    s = F(total, M)
    assert M >= 6 * s / K
    for U in subsets:
        if U < A:
            assert total - weight(A - U) > s * mass(U)
    selected = [
        [row[i] for i in sorted(A)] for e, row in rows.items() if A.issuperset(e)
    ]
    nullity = len(A) - rank(selected)
    assert rank(v[i] for i in A) <= nullity <= 2 * K * M / (3 * s)
    if scaled:
        assert A == set(indices) and s == 1
        offdiag = sum(
            F(2 * sum(row[i] * row[j] for row in selected) ** 2, masses[i] * masses[j])
            for i, j in combinations(indices, 2)
        )
        assert nullity <= offdiag <= 2 * K * M / 3
    return len(subsets)


def active(V, N, time):
    seen = set()
    wins = []
    for v in sorted(V):
        x = v * time
        n = int(x + F(1, 2))
        if N * abs(x - n) <= 1 and F(n, v) not in seen:
            seen.add(F(n, v))
            wins.append(v)
    return wins


def pair_counts(V, N):
    cuts = {F(0), F(1)}
    for v in V:
        for n in range(v):
            for sign in (-1, 1):
                cuts.add(F(N * n + sign, N * v) % 1)
    cuts = sorted(cuts)
    pairs = defaultdict(F)
    edges = defaultdict(F)
    for left, right in pairwise(cuts):
        winners = active(V, N, (left + right) / 2)
        for pair in combinations(winners, 2):
            pairs[pair] += right - left
        for e in combinations(winners, 3):
            for cap in (1, 2, 3, F(19, 3), 18):
                edges[e, cap] += 6 * min(1, F(cap, len(winners) - 2)) * (right - left)
    for i, j in combinations(V, 2):
        pair = tuple(sorted((i, j)))
        assert pairs[pair] <= F(4, N * N)
        for cap in (1, 2, 3, F(19, 3), 18):
            total = sum(
                w for (e, c), w in edges.items() if c == cap and i in e and j in e
            )
            assert total <= 6 * cap * pairs[pair] <= F(24 * cap, N * N)
    return len(cuts) - 1


def main():
    designs = subsets = atoms = 0
    for n in range(4, 10):
        for scaled in (False, True):
            for _ in range(10):
                subsets += design(vertices(n), scaled)
                designs += 1
    print(f"{designs} weighted designs, {subsets} nonempty subsets")
    for N in range(3, 13):
        for V in (
            list(range(1, N + 1)),
            rng.sample(range(1, 25), N),
            [N * i + 1 for i in range(1, N + 1)],
        ):
            atoms += pair_counts(V, N)
    print(f"{atoms} intervals with constant sets of winners")
    c = F(19, 3)
    alpha = F(73, 144)
    assert alpha / (2 * c) > F(1, 25)
    assert 49 < 4 * c / alpha < 50
    print("Size above 1/25 and rank at most 49")


if __name__ == "__main__":
    main()
