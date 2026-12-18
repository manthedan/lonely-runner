"""Finite examples for coincidences, changes of time and retained coverage."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def coincidences():
    count = 0
    for g, j, v in product(range(1, 18), range(1, 20), range(1, 42)):
        x = g * j
        b, c = v // gcd(v, g), g // gcd(v, g)
        r, q = b // gcd(b, j), j // gcd(b, j)
        assert F(v, x) == F(r, c * q) and gcd(r, c * q) == 1
        for i in range(gcd(x, v)):
            n, m = i * r, i * c * q
            assert n * x == v * m and 0 <= n < v and 0 <= m < x
            assert v % r == n % r == m % q == j % q == 0
            count += 1
    print("Shared centers", count)


def wins(v, n, speeds):
    return all((n * w) % v for w in speeds if w < v)


def prime_changes():
    comparisons = 0
    for a, t, p in product((2, 3, 5, 7), (1, 5, 6, 30), (2, 3, 5, 7, 11)):
        speeds = [v for v in range(1, 30) if v % a]
        for v in speeds:
            period = t * v
            preimages = Counter((p * n) % period for n in range(period))
            for j in range(period):
                expected = 1 if period % p else p * int(j % p == 0)
                assert preimages[j] == expected
                assert not wins(v, p * j, speeds) or wins(v, j, speeds)
                comparisons += 1
    print("Prime multiplicities and retention", comparisons)


def phase_classes():
    # Formal coefficients in a rational basis modulo negligible phases.
    primes = (2, 3, 5, 7, 11)
    directions = [v for v in product(range(-3, 4), repeat=2) if v != (0, 0)]
    exceptional = 0
    for v, w in product(directions, repeat=2):
        pairs = [
            (p, q)
            for p, q in product(primes, repeat=2)
            if p != q and all(x * q == y * p for x, y in zip(v, w))
        ]
        assert len(pairs) <= 1
        exceptional += len(pairs)
    assert exceptional
    print("Phase pairs", len(directions) ** 2, "exceptional ratios", exceptional)


def two_times():
    cells = comparisons = 0
    for N in range(4, 12):
        speeds = list(range(1, N))
        # Translation by u is integral on the mesh. Sample open cells
        # between every pair of consecutive interval endpoints.
        mesh = N * lcm(*speeds, 11)
        for shift in (0, 1, mesh // (11 * N), mesh // N, 2 * mesh // N):
            endpoints = {0, mesh}
            for v in speeds:
                for j in range(v):
                    for side, offset in product((-1, 1), (0, shift)):
                        endpoints.add(
                            ((N * j + side) * (mesh // (N * v)) - offset) % mesh
                        )
            edges = sorted(endpoints)
            cases = []
            for a, b in pairwise(edges):
                active = []
                for time in (a + b, a + b + 2 * shift):
                    raw = set()
                    kept = set()
                    for v in speeds:
                        n = (v * time + mesh) // (2 * mesh)
                        if N * abs(v * time - 2 * mesh * n) <= 2 * mesh:
                            raw.add(v)
                            if wins(v, n, speeds):
                                kept.add((v, n))
                    assert kept
                    active.append((raw, kept))
                cases.append((b - a, *active))
                cells += 1

            winners = {v: sum(wins(v, n, speeds) for n in range(v)) for v in speeds}
            for W in combinations(speeds, N // 2):
                total = same = changes = 0
                for length, (left, x), (right, y) in cases:
                    t = {pair for pair in x if pair[0] in W}
                    u = {pair for pair in y if pair[0] in W}
                    z = len(t & u)
                    k = len(t ^ u)
                    if (left | right).issubset(W):
                        assert 1 <= z + k * (k - 1) // 2
                    total += length * len(t)
                    same += length * z
                    changes += length * k
                mass = sum(winners[v] * (2 * mesh // (N * v)) for v in W)
                lost = sum(winners[v] * min(shift, 2 * mesh // (N * v)) for v in W)
                assert (total, same, changes) == (mass, mass - lost, 2 * lost)
                comparisons += 1
    print("Time cells", cells, "weighted comparisons", comparisons)


if __name__ == "__main__":
    coincidences()
    prime_changes()
    phase_classes()
    two_times()
