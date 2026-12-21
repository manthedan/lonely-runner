"""Exact finite checks for the polynomial and strip estimates."""

from itertools import product
from math import comb


def cutoff(p, d, h):
    k = len(h)
    r = k - d + 1
    return max(0, min(p - max(h), (d * p - k + 2 - sum(h) + r - 1) // r))


def forms(p, d, k):
    if k == d + 1:
        return [tuple(int(i == j) for i in range(d)) for j in range(d)] + [(1,) * d]
    if not d <= k <= p + 1:
        raise ValueError((p, d, k))
    return [tuple(pow(t, j, p) for j in range(d)) for t in range(k - 1)] + [
        (0,) * (d - 1) + (1,)
    ]


def times_linear(f, v, p):
    out = {}
    for a, c in f.items():
        for j, b in enumerate(v):
            if b and a[j] < p - 1:
                i = a[:j] + (a[j] + 1,) + a[j + 1 :]
                out[i] = (out.get(i, 0) + b * c) % p
    return {a: c for a, c in out.items() if c}


def low_degree_rank(f, p, m, monomials):
    pivots = {}
    for u in monomials:
        if sum(u) >= m:
            continue
        row = {}
        for a, c in f.items():
            z = tuple(x + y for x, y in zip(a, u, strict=True))
            if max(z) < p:
                row[z] = c
        while row:
            key = min(row)
            if key not in pivots:
                inv = pow(row[key], -1, p)
                pivots[key] = {a: c * inv % p for a, c in row.items()}
                break
            t = row[key]
            for a, c in pivots[key].items():
                diff = (row.get(a, 0) - t * c) % p
                if diff:
                    row[a] = diff
                else:
                    row.pop(a, None)
        else:
            raise AssertionError("low-degree kernel")
    return len(pivots)


def ranks(p, d, k):
    cols = forms(p, d, k)
    monomials = list(product(range(p), repeat=d))
    totals = [0, 0, 0]

    def walk(h, f):
        if len(h) == k:
            totals[0] += 1
            if not f:
                assert sum(h) >= d * p - k + 2
                totals[1] += 1
            m = cutoff(p, d, h)
            if m > 0:
                r = low_degree_rank(f, p, m, monomials)
                assert r == comb(d + m - 1, d)
                totals[2] += r
        else:
            for a in range(p):
                walk(h + (a,), f)
                f = times_linear(f, cols[len(h)], p)

    walk((), {(0,) * d: 1})
    return totals


def strips(p, d, k):
    points = list(product(range(p), repeat=d))
    levels = []
    for col in forms(p, d, k):
        fibers = [0] * p
        for i, x in enumerate(points):
            j = sum(a * b for a, b in zip(col, x, strict=True)) % p
            fibers[j] |= 1 << i
        levels.append(
            [
                (s.bit_count(), sum(y for b, y in enumerate(fibers) if s & (1 << b)))
                for s in range(1 << p)
            ]
        )
    full = (1 << len(points)) - 1
    counts = covers = sharp = 0
    for rows in product(*levels):
        missed = full
        h = []
        for b, mask in rows:
            missed &= ~mask
            h.append(b)
        counts += 1
        assert missed.bit_count() >= comb(d + cutoff(p, d, h) - 1, d)
        if missed == 0 and max(h) < p:
            covers += 1
            assert sum(h) >= d * p - k + 2
            sharp += sum(h) == d * p - k + 2
    if k == d + 1:
        assert sharp > 0
    return counts, covers, sharp


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cases = [
        (2, 2, 3),
        (2, 3, 4),
        (2, 4, 5),
        (3, 2, 4),
        (3, 3, 4),
        (3, 4, 5),
        (5, 2, 3),
        (5, 3, 4),
    ]
    all_ranks = [
        ranks(*args) for args in [*cases, (3, 3, 3), (5, 2, 6), (5, 3, 6), (7, 3, 4)]
    ]
    n, r, z = map(sum, zip(*all_ranks, strict=True))
    print(f"{n:,} powers, {r:,} vanishing products, {z:,} independent images checked")
    all_strips = [strips(*args) for args in cases]
    n, r, z = map(sum, zip(*all_strips, strict=True))
    print(f"{n:,} strip systems, {r:,} proper covers, {z:,} sharp thresholds")
