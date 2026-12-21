"""Exact finite diagnostics for strip-covers."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd, isqrt
from random import Random


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return b * f - c * e, c * d - a * f, a * e - b * d


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def coll(u, m):
    return sum(n * n for n in Counter(x % m for x in u).values())


def cell(x, g, length):
    return x % g, x // (g * length)


def cells(xs, g, length):
    d = defaultdict(list)
    for x in xs:
        d[cell(x, g, length)].append(x)
    assert len(d) <= g + max(xs) // length
    return d


def power_cauchy(d, H):
    n = sum(map(len, d.values()))
    # Floor square roots test the sum with no rounding up.
    s = sum(isqrt((H + len(u)) * len(u)) for u in d.values())
    assert s * s <= 2 * (n * H * len(d) + n * n)


def enumerate_records(xs, ys, zs, H):
    records = []
    coefs = [i for i in range(-H, H + 1) if i]
    for x, y, a, b in product(xs, ys, range(1, H + 1), coefs):
        value = -a * x - b * y
        if not value:
            continue
        for n in range(1, H + 1):
            c = n if value > 0 else -n
            if value % c == 0 and value // c in zs and gcd(a, b, c) == 1:
                records.append(((x, y, value // c), (a, b, c)))
    return records


def analyze(rows, H, g, length):
    x0, y0, z0 = rows[0][0]
    triples = Counter(t for _, t in rows)
    d = (x0, y0, z0)
    radius = 4 * H * g * length
    index = g // gcd(g, *d)
    for t in triples:
        assert abs(dot(t, d)) <= radius and dot(t, d) % g == 0

    # Detect rank without floating point arithmetic.
    t0 = rows[0][1]
    normal = next((cross(t0, t) for t in triples if any(cross(t0, t))), None)
    if normal is None:
        assert len(triples) == 1
        return 1
    determinant = max(abs(dot(normal, t)) for t in triples)
    if determinant:
        assert determinant % index == 0
        assert len(triples) * index <= 64 * (2 * H) ** 3
        assert len(triples) * index * max(d) <= 64 * (2 * H) ** 2 * 2 * radius
        return 3
    u, v, w = normal
    for (x, y, z), (a, b, c) in rows:
        if u == 0:
            assert b * v + c * w == 0
        elif u * y != v * x:
            assert b * (u * y - v * x) % c == 0
        else:
            assert u * z == w * x
    return 2


def run():
    rng = Random(1548)
    counts = Counter()
    bounds = spaced = arcs = 0
    for _ in range(75):
        H = rng.randrange(3, 7)
        g = rng.randrange(1, 9)
        length = rng.randrange(2, 14)
        base = rng.randrange(1, 50)
        zs = set(range(base, base + g * length, g))
        xs, ys = [sorted(rng.sample(range(1, 121), 16)) for _ in range(2)]
        X, Y = cells(xs, g, length), cells(ys, g, length)
        power_cauchy(X, H)
        power_cauchy(Y, H)
        parts = defaultdict(list)
        labels = Counter()
        for d, t in enumerate_records(xs, ys, zs, H):
            labels[d] += 1
            x, y, _ = d
            parts[cell(x, g, length), cell(y, g, length)].append((d, t))
        for d, n in labels.items():
            if max(d) > 2 * H**2 * gcd(*d):
                assert n == 1
                spaced += 1

        # Check the local estimates throughout every occupied triple of cells.
        for (i, j), rows in parts.items():
            counts[analyze(rows, H, g, length)] += 1
            A, B = X[i], Y[j]
            for (a, b, c), n in Counter(t for _, t in rows).items():
                r, s = abs(c) // gcd(a, c), abs(c) // gcd(b, c)
                assert n * n <= coll(A, r) * coll(B, s)
                bounds += 1
                arcs += n
    assert min(counts[k] for k in [1, 2, 3]) > 0
    print("ranks one, two, three", counts[1], counts[2], counts[3])
    print("local inequalities, records, spaced labels", bounds, arcs, spaced)


if __name__ == "__main__":
    run()
