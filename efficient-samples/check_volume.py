"""Exact low-dimensional checks for the simultaneous coefficient box."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor, gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Use assertions.")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def det(a):
    if not a:
        return 1
    return sum(
        (-1) ** i * x * det([r[:i] + r[i + 1 :] for r in a[1:]])
        for i, x in enumerate(a[0])
    )


def column(a, i):
    return [r[i] for r in a]


def solve(a, b):
    denom = det(a)
    return [
        F(det([r[:i] + [x] + r[i + 1 :] for r, x in zip(a, b, strict=True)]), denom)
        for i in range(len(a))
    ]


def split(s, bound):
    """Find pivot coordinates of maximal determinant on the short span."""
    rows = []
    for v in product(range(-bound, bound + 1), repeat=len(s)):
        if dot(s, v) or not any(v):
            continue
        candidate = [*rows, list(v)]
        if any(
            det([column(candidate, i) for i in ii])
            for ii in combinations(range(len(s)), len(candidate))
        ):
            rows = candidate
    piv = max(
        combinations(range(len(s)), len(rows)),
        key=lambda ii: abs(det([column(rows, i) for i in ii])),
    )
    free = [i for i in range(len(s)) if i not in piv]
    r = [[row[i] for i in piv] for row in rows]
    a = [solve(r, [-row[i] for row in rows]) for i in free]
    assert all(abs(x) <= 1 for row in a for x in row)
    for i, h in enumerate(piv):
        assert dot([s[j] for j in free], column(a, i)) == s[h]
    return piv, free, a


def triangular(a):
    """Lower triangular columns for integers y with integral A y."""
    k = len(a[0])
    q = lcm(*(x.denominator for row in a for x in row))
    bounds, columns = [], []
    for i in reversed(range(k)):
        for t in range(1, q + 1):
            for tail in product(*(range(b) for b in bounds)):
                v = [0] * i + [t, *tail]
                if all(dot(row, v).denominator == 1 for row in a):
                    break
            else:
                continue
            break
        bounds.insert(0, t)
        columns.insert(0, v)
    return columns, bounds


def egcd(a, b):
    if not b:
        return abs(a), 1 if a > 0 else -1, 0
    g, u, v = egcd(b, a % b)
    return g, v, u - (a // b) * v


def first_column(cols, coeff):
    """Make a primitive shortest vector the first basis vector."""
    c = [*coeff]
    b = [*cols]
    for i in range(1, len(c)):
        g, x, y = egcd(c[0], c[i])
        if g:
            old = list(zip(b[0], b[i], strict=True))
            b[0] = [(c[0] * r + c[i] * s) / g for r, s in old]
            b[i] = [x * s - y * r for r, s in old]
            c[0], c[i] = g, 0
    assert abs(c[0]) == 1 and abs(det(b)) == abs(det(cols))
    b[0] = [c[0] * x for x in b[0]]
    return b


def shortest(cols):
    """Search the grid through the shortest basis length, testing membership."""
    k = len(cols)
    den = lcm(*(x.denominator for col in cols for x in col))
    upper = min(max(abs(x) for x in col) for col in cols)
    rows = [column(cols, i) for i in range(k)]
    for size in range(1, int(upper * den) + 1):
        for z in product(range(-size, size + 1), repeat=k):
            if max(map(abs, z)) != size:
                continue
            y = [F(x, den) for x in z]
            c = solve(rows, y)
            if all(x.denominator == 1 for x in c):
                c = list(map(int, c))
                assert gcd(*c) == 1
                return y, c
    raise AssertionError("No shortest vector")


def projection(cols, lengths, stats, limit):
    """Project once per dimension, returning caps and a reduction map."""
    if not cols:
        return [], lambda y: y
    u, c = shortest(cols)
    basis = first_column(cols, c)
    assert basis[0] == u
    pivot = max(range(len(u)), key=lambda j: abs(u[j]))
    size = abs(u[pivot])
    assert size <= limit
    if lengths:
        assert 2 * size >= lengths[-1]
    lengths.append(size)
    stats["shortest vectors"] += 1
    stats["nonintegral lengths"] += size.denominator != 1
    cap = ceil(sum(lengths) / 2)
    assert cap <= 2 ** len(lengths) * size

    def project(y):
        return [
            v - x * y[pivot] / u[pivot]
            for j, (v, x) in enumerate(zip(y, u, strict=True))
            if j != pivot
        ]

    nxt = [project(col) for col in basis[1:]]
    assert size * abs(det(nxt)) == abs(det(cols))
    caps, reduce = projection(nxt, lengths, stats, 2 * limit)
    caps = caps[:pivot] + [cap] + caps[pivot:]

    def lift(y):
        z = project(y)
        rz = reduce(z)
        coeff = solve(
            [column(nxt, i) for i in range(len(nxt))],
            [x - w for x, w in zip(rz, z, strict=True)],
        )
        assert all(x.denominator == 1 for x in coeff)
        v = [y[i] + dot(column(basis[1:], i), coeff) for i in range(len(u))]
        m = floor(v[pivot] / u[pivot] + F(1, 2))
        answer = [w - m * b for w, b in zip(v, u, strict=True)]
        assert all(abs(w) <= h for w, h in zip(answer, caps, strict=True))
        return answer

    return caps, lift


def check(s, limit, stats):
    k_set, j_set, a = split(s, limit)
    k, d = len(k_set), len(j_set)
    cols, bounds = triangular(a)
    lengths = []
    caps, reduce = projection([[F(x) for x in c] for c in cols], lengths, stats, limit)
    index = prod(bounds)
    assert prod(lengths) == index
    assert sum(caps) <= k + (1 << k) * limit
    assert prod(2 * c + 1 for c in caps) <= 3**k * 2 ** (k * (k + 1) // 2) * index
    reps = []
    for z in product(*(range(b) for b in bounds)):
        z2 = reduce(list(map(F, z)))
        assert all(x.denominator == 1 for x in z2)
        diff = [x - y for x, y in zip(z2, z, strict=True)]
        assert all(F(dot(row, diff)).denominator == 1 for row in a)
        reps.append(tuple(map(int, z2)))
    assert len(set(reps)) == index
    stats["cosets"] += index
    buckets = Counter(tuple(x // (limit + 1) for x in y) for y in reps)
    group = max(buckets, key=buckets.get)
    sums = set()
    for y in reps:
        if tuple(x // (limit + 1) for x in y) == group:
            for free in product(range(limit + 1), repeat=d):
                sums.add(
                    dot([s[i] for i in k_set], y) + dot([s[j] for j in j_set], free)
                )
    assert len(sums) == buckets[group] * (limit + 1) ** d
    stats["distinct sums"] += len(sums)
    for x in product(range(-2, 3), repeat=len(s)):
        if sum(map(abs, x)) > 2:
            continue
        y = [F(x[i]) for i in k_set]
        z = reduce(y)
        diff = [v - w for v, w in zip(z, y, strict=True)]
        result = [*x]
        for i, v in zip(k_set, z, strict=True):
            result[i] = v
        for j, row in zip(j_set, a, strict=True):
            result[j] -= dot(row, diff)
            assert abs(result[j]) <= 2 + sum(caps)
        assert all(F(v).denominator == 1 for v in result)
        assert dot(result, s) == dot(x, s)
        stats["lifted targets"] += 1
    stats[f"rank {k}"] += 1
    stats["lists"] += 1


if __name__ == "__main__":
    stats = Counter()
    for m in range(1, 5):
        for s in combinations(range(1, 9), m):
            for limit in (1, 2):
                check(s, limit, stats)
    for s in ((1, 2, 4, 8), (3, 8, 17, 31), (2, 4, 100, 200), (6, 10, 15, 30)):
        check(s, 3, stats)
    assert stats["nonintegral lengths"]
    for key in sorted(stats):
        print(key, stats[key])
