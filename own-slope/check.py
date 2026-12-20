"""Exact finite checks for the product energy and grid extraction steps."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd, isqrt


def tau(n):
    assert n > 0
    return 2 * sum(n % k == 0 for k in range(1, isqrt(n) + 1)) - (isqrt(n) ** 2 == n)


def products(X, Y, Z, L):
    factors = defaultdict(list)
    for x, a in product(X, range(1, L + 1)):
        factors[a * x].append((a, x))
    owners = defaultdict(list)
    signed = [i for i in range(-L, L + 1) if i]
    for z in Z:
        for c in {signed[z % (2 * L)], signed[(2 * z + 1) % (2 * L)]}:
            owners[-c * z].append((c, z))
    records = Counter()
    for y, v, u in product(Y, factors, owners):
        if (u - v) % y:
            continue
        b = (u - v) // y
        if b not in signed:
            continue
        for (a, x), (c, z) in product(factors[v], owners[u]):
            assert a * x + b * y + c * z == 0
            records[y, u, b] += 1
    shifts = defaultdict(set)
    for (y, u, b), n in records.items():
        assert n <= tau(abs(u)) * tau(u - b * y)
        shifts[y, u].add(b)
    groups = defaultdict(list)
    for (y, u), bs in shifts.items():
        if len(bs) >= max(2, L // 2):
            groups[y, u % y].append(u)
    collisions = Counter()
    pairs = Counter()
    for (y, r), us in groups.items():
        for u, w in product(us, repeat=2):
            if u != w:
                assert (u - w) % y == 0
                collisions[u, w] += 1
        u = max(us, key=lambda u: len(shifts[y, u]))
        points = [u - b * y for b in shifts[y, u]]
        assert all(v % y == r and v in factors for v in points)
        for v, w in product(points, repeat=2):
            if v != w:
                assert 0 < abs((v - w) // y) <= 2 * L
                pairs[v, w] += 1
    for counter in (collisions, pairs):
        for (u, v), n in counter.items():
            assert n <= tau(abs(u - v))
    diffs = Counter(v - w for v, w in product(factors, repeat=2))
    restricted = Counter(v - w for v, w in pairs)
    assert len(restricted) <= 4 * L * len(Y)
    energy = sum(m * m for m in diffs.values())
    assert energy * len(restricted) >= len(pairs) ** 2
    assert (
        len(groups) * sum(len(g) ** 2 for g in groups.values())
        >= sum(len(g) for g in groups.values()) ** 2
    )
    return (
        records.total(),
        len(records),
        len(groups),
        collisions.total(),
        pairs.total(),
        len(pairs),
    )


def extract(X, L):
    tests = 0
    for g, m in product(range(1, 19), range(1, 31)):
        for x in X:
            eligible = [a for a in range(1, L + 1) if a * x % g == 0 and a * x <= m * g]
            if not eligible:
                continue
            k = g // gcd(g, x)
            assert x % (g // k) == 0
            assert len(eligible) * k <= L
            assert len(eligible) * k * x <= m * g
            tests += 1
    return tests


def main():
    results = []
    for L in range(2, 9):
        for offsets in product(range(1, 4), repeat=3):
            X, Y, Z = (tuple(range(1, 24, step)) for step in offsets)
            results.append(products(X, Y, Z, L))
    systems = len(results)
    totals = tuple(map(sum, zip(*results)))
    print(
        "Systems, lifts and distinct triples, residue classes, collisions, pairs and distinct",
        systems,
        totals,
    )
    assert all(n > 0 for n in totals)
    print("Grid extractions", sum(extract(range(1, 48), L) for L in range(2, 16)))


if __name__ == "__main__":
    main()
