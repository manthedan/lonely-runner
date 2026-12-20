"""Exact tests for the nineteen positions and the two kinds of recurrent list."""

from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, product


def h(k):
    return max(F(25, 4), F(25 * k * k, 4 * (5 * k - 4)))


def distances(parents):
    ds = [[0]]
    for j, p in enumerate(parents, 1):
        row = [1 + x for x in ds[p]]
        assert len(row) == j
        assert all(v <= i for i, v in enumerate(sorted(row), 1))
        for i in range(j):
            ds[i].append(row[i])
        ds.append(row + [0])
    return ds


def trees():
    cap = sum((19 - k) * h(k) for k in range(1, 19))
    assert cap < 1755
    assert (cap - 19) / 1000 < F(7, 4)
    score = ties = 0
    for n in range(2, 10):
        path = sum((n - k) * h(k) for k in range(1, n))
        for tree in product(*(range(k) for k in range(1, n))):
            ds = distances(tree)
            hist = Counter(d for i, row in enumerate(ds) for d in row[:i])
            s = sum(v * h(k) for k, v in hist.items())
            assert s <= path
            ties += int(s == path)
            score += 1
    print("tree sum", cap, "trees", score, "ties", ties)
    assert all(2 * m - 3 <= m * (m - 1) // 2 for m in range(20))


def shapes():
    # The exact distance for unit cells is linear between integers.
    # In units of 1/5040 every rising crossing of 3/2 is integral.
    unit = 5040
    level = 3 * unit // 2
    total = nonmonotone = branched = 0
    for mask in range(1, 1 << 10):
        a = {i for i in range(10) if mask >> i & 1}
        if len(a) < 2:
            continue
        d = [sum(x + t not in a for x in a) for t in range(11)]
        assert all(d[i + j] <= d[i] + d[j] for i in range(11) for j in range(11 - i))
        nonmonotone += int(any(x > y for x, y in pairwise(d)))
        roots = [
            j * unit + (level - unit * a0) // (a1 - a0)
            for j, (a0, a1) in enumerate(pairwise(d))
            if 2 * a0 < 3 < 2 * a1
        ]

        def distance(t, vals=d):
            j, s = divmod(t, unit)
            if j >= 10:
                return unit * vals[-1]
            return vals[j] * (unit - s) + vals[j + 1] * s

        assert all(distance(x) == level for x in roots)
        vertices = [0]
        parents = []
        for _ in range(18):
            x = vertices[-1]
            while True:
                ds = [distance(x - v) for v in vertices]
                bad = next(
                    (v for v, w in zip(vertices, ds, strict=True) if w < level), None
                )
                if bad is None:
                    break
                x = bad + next(s for s in roots if bad + s > x)
            assert min(ds) == level
            parents.append(ds.index(level))
            vertices.append(x)
        tree = distances(parents)
        assert all(
            level <= distance(x - y) <= level * tree[i][j]
            for i, x in enumerate(vertices)
            for j, y in enumerate(vertices[:i])
        )
        total += 1
        branched += int(any(v > 1 for v in Counter(parents).values()))
    assert branched and nonmonotone
    print("shapes", total, "nonmonotone", nonmonotone, "branched", branched)


def counts():
    cases = 0
    for a, b, c in product(range(12), repeat=3):
        # c members cover both. a and b cover one each.
        assert a <= a * b + max(a + c - 1, 0) + int(b + c == 0)
        if a + c > 0 and b + c > 0:
            assert a <= a * b + (a + c - 1)
        cases += 1
    # Weights in thousandths of a unit.
    trials = tight = 0
    for z in range(0, 2001, 25):
        for m in range(1000, 2001, 25):
            for both in range(0, min(1001, m - z + 1), 25):
                for r in range(both, m - z + 1, 25):
                    f = m - z - r + both
                    if max(r, f) > m - 1001:
                        continue
                    # outside real recurrences both finite pieces have
                    # to weigh at least 1000-z, and this suffices.
                    if f - both < 2 * max(0, 1000 - z):
                        continue
                    assert z >= 2000 - m + r
                    assert 2 * z >= 3001 - m + both
                    trials += 1
                    tight += int(z == 2000 - m + r)
    assert tight > 0
    print("counts", cases, "weight tests", trials, "tight second bounds", tight)


if __name__ == "__main__":
    trees()
    shapes()
    counts()
