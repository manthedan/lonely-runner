"""Finite tests for assigning path weights to families of rational windows."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def exponents(n=32):
    # Unit 1/n. After cancellation the weakest inequalities have
    # y=rho=0, k=k_0 and no extra saving except at w=p-b=0.
    counts = Counter()
    for z in range(n // 2 + 1):
        for p in range(z, n - z + 1):
            for b in range(p - z + 1):
                for w in range(n - z - b + 1):
                    sigma = int(not w and p == b)
                    if w == 0:
                        j = max(4, (3 * p - 2 * b) // (p - b + sigma) + 1)
                    elif 2 * w > p:
                        j = 2
                    elif 3 * w > b:
                        j = 3
                    else:
                        j = b // w + 1
                    e = (3 - j) * (p - b) + b
                    s = j * w - e + z + j * sigma
                    d = b + 2 * j * w - s
                    k = 3 * p - z
                    cap = 3 * n - 3 * z
                    assert 2 * j * w + z + b <= 4 * n
                    assert s > 0 and j * w + d + z <= 5 * n
                    assert d <= min(cap, 2 * n + p) - z
                    counts["lengths"] += 1
                    for c in range(1, n):
                        v = 6 * n - c - z
                        g = d + cap - v
                        if g < 0:
                            continue
                        assert k >= 2 * p + n - c
                        if 2 * d >= v + b:
                            assert j == 2
                            assert 2 * d - v - b <= g
                            assert g <= c + p - n - b
                            assert k + v - 2 * (d + b + g) >= 3 * (n - c)
                            counts["plane"] += 1
                        else:
                            assert k + v - 2 * (d + b) >= n - c
                            counts["line"] += 1
    print(
        "Length tests",
        counts["lengths"],
        "rank one",
        counts["line"],
        "rank two allowed",
        counts["plane"],
    )


def graph(d, degree, seed):
    # YM=d with one representative i/(10d) per cell. A rational r
    # at i has a single dyadic U. Give each cell one to three copies.
    size = 10 * d
    windows = defaultdict(list)
    band = {}
    for q in range(1, 17):
        for a in range(q):
            if gcd(a, q) > 1:
                continue
            for i in range(size):
                dist = abs(a * size - i * q)
                u = max(1, min(dist, q * size - dist) // (10 * q))
                u = 1 << (u.bit_length() - 1)
                if u * q <= 32:
                    windows[i].append((q, a))
                    band[i, (q, a)] = (q, u)
    cells = sorted(i for i in windows if len(windows[i]) >= 2)
    copies = [i for i in cells for _ in range(1 + (i + seed) % 3)]
    # Use a fixed step on the copy circle. Both ends receive weights,
    # even in a pair with coinciding cells or copies.
    cap = 65536
    edges = []
    at = defaultdict(Counter)
    opposite = defaultdict(set)
    for x, i in enumerate(copies):
        for step in range(degree):
            y = (x + step) % len(copies)
            j = copies[y]
            r = windows[i][(seed * y + step + x) % len(windows[i])]
            t = windows[j][(seed + x + step * y) % len(windows[j])]
            q, u = band[i, r]
            h, v = band[j, t]
            mass = cap // max(q * u, h * v)
            at[i][r] += mass
            at[j][t] += mass
            edges.append((i, r, j, t, mass))
            opposite[y, 0].add((q, u))
            opposite[x, 1].add((h, v))
    assert len(copies) >= degree
    totals = Counter()
    for i in cells:
        for r, mass in at[i].items():
            f = band[i, r]
            totals[f] = max(totals[f], mass)
    cost = sum(q * u * m for (q, u), m in totals.items())
    assert cost <= 3 * cap * sum(map(len, opposite.values()))
    all_mass = sum(e[-1] for e in edges)
    assert sum(sum(row.values()) for row in at.values()) == 2 * all_mass

    # The constant 345 for cells of width 1/(10d) comes from the
    # overlap test in below-four, including unequal offsets.
    collisions = losses = small = 0
    tau = max(1, all_mass // (5 * len(cells)))
    kept = {}
    for i in cells:
        row = at[i]
        total = sum(row.values())
        cross = sum(a * b for r, a in row.items() for t, b in row.items() if r != t)
        collisions += cross
        if total < tau:
            small += total
            continue
        r, best = row.most_common(1)[0]
        assert tau * (total - best) <= cross
        if 2 * best < tau:
            losses += total
        else:
            kept[i] = r
            losses += total - best
    assert d * collisions <= 345 * cost**2
    assert 4 * small < all_mass and losses * tau <= 2 * collisions
    left = sum(m for i, r, j, t, m in edges if kept.get(i) == r and kept.get(j) == t)
    assert all_mass - left <= small + losses
    surviving = {band[i, r] for i, r in kept.items()}
    assert tau * sum(q * u for q, u in surviving) <= 2 * cost
    return len(cells), len(edges), len(surviving)


if __name__ == "__main__":
    exponents()
    runs = [graph(*args) for args in product((23, 71, 191, 641), (2, 9, 24), (1, 7))]
    cells, edges, bands = map(sum, zip(*runs))
    print(
        "Weighted graphs",
        len(runs),
        "cells",
        cells,
        "edges",
        edges,
        "selected bands",
        bands,
    )
