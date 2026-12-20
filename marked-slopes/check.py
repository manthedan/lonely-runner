"""Exact finite diagnostics for marked slope predictions, Python 3.10+."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product


def affine(x, y, u, v):
    slope = F(v - u, y - x)
    return slope, u - slope * x


def multiply(g, h):
    a, b = g
    c, d = h
    return a * c, a * d + b


def inverse(g):
    a, b = g
    return 1 / a, -b / a


def image(g, x):
    a, b = g
    return a * x + b


def lifts():
    maps = projected = repeated = records = 0
    for n in range(6, 11):
        for a in ((1, 0, 3), (1, 0, 5), (2, 1, n)):
            k, b, m = a
            points = [(x, (k * x + b) % m, (k * x + b) // m) for x in range(n)]
            # The second coordinate permutes blocks and keeps the offsets.
            vals = [(x, r * (n + 1) + j) for x, r, j in points]
            assert len({y for _, y in vals}) == n
            domains = defaultdict(set)
            for i, j in permutations(range(n), 2):
                (x, y), (x1, y1) = vals[i], vals[j]
                for u, v in permutations(range(n), 2):
                    (r, s), (r1, s1) = vals[u], vals[v]
                    map_pair = affine(x, x1, r, r1), affine(y, y1, s, s1)
                    domains[map_pair].update((i, j))
                    records += 1

            grouped = defaultdict(list)
            for (f, g), domain in domains.items():
                if len(domain) >= 3:
                    assert domain == {
                        i
                        for i, (x, y) in enumerate(vals)
                        if (image(f, x), image(g, y)) in vals
                    }
                    grouped[f].append(domain)
                    maps += 1
            for pieces in grouped.values():
                pairs = [p for domain in pieces for p in permutations(domain, 2)]
                assert len(pairs) == len(set(pairs)) <= n * (n - 1)
                projected += 1
                repeated += len(pieces) > 1
    assert repeated
    return records, maps, projected, repeated


def walks():
    edge_total = path_total = endpoints = quotient_total = 0
    for grid in (set(range(12)), {1, 2, 4, 8, 16, 32, 64, 128}):
        lines = [(F(a), F(b)) for a in (1, 2, F(1, 2), -1) for b in (0, 1, 4, 8)]
        outputs = {g: grid & {image(g, x) for x in grid} for g in lines}
        edges = [
            (g, h) for g in lines for h in lines if len(outputs[g] & outputs[h]) >= 5
        ]
        adjacency = defaultdict(set)
        differences = set()
        edge_total += len(edges)
        for g, h in edges:
            adjacency[g].add(h)
            d = multiply(inverse(g), h)
            assert sum(image(d, x) in grid for x in grid) >= 5
            differences.add(d)
        quotient_total += len(differences)

        identity = F(1), F(0)
        for start in adjacency:
            paths = [(start, (), identity)]
            for step in range(4):
                advanced = []
                for u, word, value in paths:
                    for v in adjacency[u]:
                        d = multiply(inverse(u), v)
                        assert (inverse(d) if step % 2 == 0 else d) in differences
                        advanced.append((v, word + (d,), multiply(value, d)))
                paths = advanced
            assert len(paths) == len({word for _, word, _ in paths})
            path_total += len(paths)
            endpoints += len({v for v, _, _ in paths})
            for v, _, value in paths:
                assert value == multiply(inverse(start), v)
    return edge_total, quotient_total, endpoints, path_total


def groups():
    slopes = [F(k, d) for k in (-3, -1, 1, 3) for d in (1, 2)]
    products = nonzero = cosets = 0
    for a, b, t in product(slopes, range(-4, 5), range(-3, 4)):
        g = a, F(b)
        h = F(1), F(t)
        for step in range(1, 5):
            h = multiply(multiply(g, h), inverse(multiply(h, g)))
            assert h == (1, t * (a - 1) ** step)
            products += 1
            nonzero += h[1] != 0
        for line in slopes:
            f = line, (1 - line) * t
            assert image(multiply(g, f), t) == image(g, t)
            assert image(multiply(f, g), image(inverse(g), t)) == t
            cosets += 1
    return products, nonzero, cosets


def gaps():
    counts = upper = exact = 0
    N = 8
    for mask in range(1, 1 << N):
        points = [i for i in range(N) if mask >> i & 1]
        first = [i for i in points if (mask + i) % 3]
        for num, den in ((-1, 1), (2, 1), (1, 2), (3, 2), (-2, 3)):
            pairs = [(x, den * y - num * x) for x in first for y in points if x != y]
            total = sum(v * v for v in Counter(w for _, w in pairs).values())
            for m in range(1, N + 1):
                local = sum(
                    v * v for v in Counter((x // m, w) for x, w in pairs).values()
                )
                initial = Counter(
                    u - x for x in first for u in first if 0 < abs(x - u) <= m - 1
                )
                second = sum(
                    0 < den * abs(v - y) <= abs(num) * (m - 1)
                    for y in points
                    for v in points
                )
                factor = (N + m - 1) // m
                assert total <= factor * local
                assert local <= len(pairs) + max(initial.values(), default=0) * second
                counts += 1
                upper += local > len(pairs)
                exact += 0 < total == factor * local
    return counts, upper, exact


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("lifts", *lifts())
    print("walks", *walks())
    print("groups", *groups())
    print("gaps", *gaps())
