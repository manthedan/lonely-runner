"""Exact finite checks for the product rectangle inverse theorem."""

from collections import Counter
from itertools import combinations, permutations, product
from math import gcd


def test_rectangles():
    tests = 0
    for b, c, points in [
        (2, 3, (0, 2, 3, 5)),
        (2, 3, (0, 6, 12, 18)),
        (3, 4, (1, 4, 13, 16)),
    ]:
        sides = [
            (i, j, k, l)
            for i, j, k, l in product(range(4), repeat=4)
            if (points[j] - points[i]) % b == 0
            and (points[k] - points[i]) % c == 0
            and points[i] + points[l] == points[j] + points[k]
        ]

        def count(masks, sides=sides):
            return sum(
                all(mask & (1 << x) for x, mask in zip(side, masks)) for side in sides
            )

        diagonal = [count((m,) * 4) for m in range(16)]
        for m in range(1, 16):
            w = [p for i, p in enumerate(points) if m & (1 << i)]
            buckets = Counter(
                (t, u, ((s - t) // b) % c)
                for t, s, u in product(w, repeat=3)
                if (s - t) % b == 0 and (u - t) % c == 0 and s + u - t in w
            )
            assert sum(buckets.values()) == diagonal[m]
            paired = sum(n * n for n in buckets.values())
            distinct = 0
            for t, s, r, u in product(w, repeat=4):
                if (s - t) % b or (u - t) % c or (s - r) % (b * c):
                    continue
                if s + u - t in w and r + u - t in w and s != r:
                    distinct += 1
            assert paired == diagonal[m] + distinct
            assert paired * len(buckets) >= diagonal[m] ** 2
            tests += 1
        for masks in product(range(1, 16), repeat=4):
            a, d, e, f = masks
            assert (
                count(masks) ** 4
                <= diagonal[a] * diagonal[d] * diagonal[e] * diagonal[f]
            )
            tests += 1
    print("mixed rectangles and common sides", tests)


def test_types():
    tests = 0
    total = 0
    for b, c, t in [(2, 15, 2), (3, 20, 8), (5, 21, -5), (5, 12, 7), (4, 9, 3)]:
        for h in range(1, c):
            if c % h:
                continue
            C = c // h
            xs = [x for x in range(-14, 15) if gcd(t + b * x, c) == h]
            u = {x: ((t + b * x) // h) % C for x in xs}
            assert all(gcd(z, C) == 1 for z in u.values())
            scales = [p for p in range(1, 10) if gcd(p, C) == 1]
            counts = {}
            for p in scales:
                inv = pow(p, -1, C)
                counts[p] = Counter(
                    ((x - y) // p, u[x] * inv % C, u[y] * inv % C)
                    for x, y in permutations(xs, 2)
                    if (x - y) % p == 0
                )
                for (w, r, s), load in counts[p].items():
                    assert counts[p][-w, s, r] == load
            for p, q in product(scales, repeat=2):
                if gcd(p, q) != 1:
                    continue
                shifts = Counter(
                    (q * (t + b * x) - p * (t + b * y)) // c
                    for x, y in product(xs, repeat=2)
                    if (q * u[x] - p * u[y]) % C == 0
                )
                pairs = sum(n * (n - 1) for n in shifts.values())
                overlap = sum(n * counts[q][key] for key, n in counts[p].items())
                assert pairs == overlap
                total += pairs
                tests += 1
    assert total > 0
    print("type comparisons", tests)
    print("off-diagonal pairs", total)


def det(m):
    if not m:
        return 1
    return sum(
        (-1) ** j * entry * det([r[:j] + r[j + 1 :] for r in m[1:]])
        for j, entry in enumerate(m[0])
    )


def minors(vectors):
    return [
        det([[v[i] for i in columns] for v in vectors])
        for columns in combinations(range(4), len(vectors))
    ]


def test_cycles():
    total = 0
    for C in [5, 7, 25, 35]:
        for k, rank in [(1, 1), (2, 1), (2, 2), (3, 2)]:
            vectors = []
            types = set()
            for a in range(1, 9):
                if gcd(a, C) > 1:
                    continue
                for t in range(1, 4):
                    if rank == 1:
                        A = a + 4 * C
                        w = (1, 1, -1, -1)
                        start = 3 * A
                        if k == 2:
                            p = (A + t * C, A - t * C, A, A)
                        else:
                            p = (A * (C + 1), A, A * (C + 1), A)
                    else:
                        H = C * t
                        J = H if k == 2 else C * t**2
                        p = (a, a + H, a + H + J, a + J)
                        w = (1, -1, 1, -1)
                        start = 2 * a
                    assert min(p) > 0 and sum(x * y for x, y in zip(p, w)) == 0
                    cycle = [start]
                    for step, m in zip(w, p):
                        cycle.append(cycle[-1] - step * m)
                    assert cycle[-1] == start and len(set(cycle)) == 4
                    assert all(gcd(x, C) == 1 for x in cycle)
                    key = tuple(
                        (step, x * pow(m, -1, C) % C, y * pow(m, -1, C) % C)
                        for step, m, x, y in zip(w, p, cycle, cycle[1:])
                    )
                    types.add(key)
                    for i in range(4):
                        j = (i + 1) % 4
                        assert (key[i][2] * p[i] - key[j][1] * p[j]) % C == 0
                    if rank == 1:
                        assert (cycle[2] - cycle[0]) % gcd(p[2], p[3]) == 0
                    vectors.append(p)
            vectors = sorted(set(vectors))
            assert len(types) == 1
            assert (
                any(v[2] * u[3] != v[3] * u[2] for v, u in combinations(vectors, 2))
            ) == (rank == 2)
            assert not any(any(minors(vs)) for vs in combinations(vectors, k + 1))
            normal = None
            for simplex in combinations([(0,) * 4] + vectors, k + 1):
                base, *others = simplex
                a = minors([tuple(x - y for x, y in zip(v, base)) for v in others])
                g = gcd(*a)
                if not g:
                    continue
                assert g % C ** (k - 1) == 0
                if next(s for s in a if s) < 0:
                    g = -g
                value = tuple(x // g for x in a)
                if normal is None:
                    normal = value
                assert normal == value
                total += 1
            assert normal is not None
    print("nondegenerate cycle simplices", total)


if __name__ == "__main__":
    test_rectangles()
    test_types()
    test_cycles()
