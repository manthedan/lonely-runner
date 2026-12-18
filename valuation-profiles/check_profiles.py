"""Finite checks for the shift and compact-operator arguments."""

from fractions import Fraction as Q
from itertools import product
from math import lcm
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def order(v, p):
    k = 0
    while not v % p:
        k += 1
        v //= p
    return k


def centers():
    tested = nonempty = 0
    for labels in (
        (1, 2, 3, 4, 6, 8, 9, 12),
        (2, 3, 5, 7, 8, 15, 18),
        (6, 8, 9, 10, 12, 18, 24),
    ):
        for D in (4, 6, 8, 9, 12, 15, 18):
            common = lcm(D, *labels)
            for c in range(common):
                chosen = []
                for j in range(D):
                    idx = c + j * (common // D)
                    winner = next((v for v in labels if idx * v % common == 0), None)
                    if winner:
                        chosen.append((j, winner))
                if not chosen:
                    continue
                for p in (2, 3, 5):
                    k = order(D, p)
                    for b in range(1, k + 1):
                        low = [(j, v) for j, v in chosen if order(v, p) <= k - b]
                        tested += 1
                        if not low:
                            continue
                        nonempty += 1
                        assert len({j % (p**b) for j, _ in low}) == 1
                        assert len(low) * p**b <= D
                        signed = [v % 13 - 6 for _, v in low]
                        assert sum(signed) ** 2 * p**b <= D * sum(t * t for t in signed)
    print("pulled-center tests", tested)
    print("nonempty low-valuation orbits", nonempty)


def partitions():
    rng = Random(4177)
    checked = 0
    for p in (2, 3, 5, 7, 11, 17, 101, 251):
        for _ in range(200):
            size = rng.randrange(1, 500)
            weights = [
                rng.randrange(30) if rng.randrange(3) == 0 else 0 for _ in range(size)
            ]
            n = max(1, sum(weights))
            blocks = []
            i = 0
            while i < size - 1:
                k = i + 1
                total = weights[i]
                while k < size - 1 and (total + weights[k]) * p <= n:
                    total += weights[k]
                    k += 1
                blocks.append((i, k, total))
                i = k
            blocks.append((size - 1, size, weights[-1]))
            assert sum(b[2] for b in blocks) == sum(weights)
            assert all(k - i == 1 or total * p <= n for i, k, total in blocks)
            assert len(blocks) <= 2 * p + 2
            checked += 1
    print("ordered threshold partitions", checked)


def projections():
    v = (1, 2, -3, 0)
    cells = range(8)
    P = [
        [
            Q(1, 4) + Q(v[i % 4] * v[j % 4], 14) if i // 4 == j // 4 else Q(0)
            for j in cells
        ]
        for i in cells
    ]
    for i, j in product(cells, repeat=2):
        assert sum(P[i][k] * P[k][j] for k in cells) == P[i][j]
    w = [P[i][i] for i in cells]
    a = [[P[i][j] ** 2 / w[i] for j in cells] for i in cells]
    assert all(sum(row) == 1 for row in a)
    assert all(w[i] * a[i][j] == w[j] * a[j][i] for i, j in product(cells, repeat=2))
    gap = min(
        2 * a[i][j] / w[j] for i, j in product(cells, repeat=2) if i // 4 == j // 4
    )
    assert 0 < gap <= 1
    checks = 0
    for q in product((0, 1), repeat=8):
        comm = sum(
            P[i][j] ** 2 * (q[i] - q[j]) ** 2 for i, j in product(cells, repeat=2)
        )
        form = sum(
            w[i] * q[i] * (q[i] - sum(a[i][j] * q[j] for j in cells)) for i in cells
        )
        assert comm == 2 * form
        variance = 0
        for c in (0, 1):
            mass = sum(w[i] * q[i] for i in cells if i // 4 == c) / 2
            variance += 2 * mass * (1 - mass)
        assert form >= gap * variance
        checks += 1
    print("projection cuts and component variances", checks)


if __name__ == "__main__":
    centers()
    partitions()
    projections()
