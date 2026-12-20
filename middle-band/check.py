"""Exact finite checks for the block and graph arguments."""

from itertools import combinations, product
from math import gcd
from random import Random


def height(x, y):
    return max(x, y) // gcd(x, y)


def edges(t):
    return {tuple(sorted(e)) for e in combinations(t, 2)}


def dyadic(x):
    return 1 << (x - 1).bit_length()


def blocks():
    rng = Random(1511)
    triples = congruences = 0
    for _ in range(30):
        labels = sorted(rng.sample(range(1, 220), 15))
        common = rng.randint(1, 1000)
        groups = {}
        for t in combinations([v * common for v in labels], 3):
            bands = tuple(map(dyadic, t))
            pairs = [(t[1], t[2]), (t[0], t[2]), (t[0], t[1])]
            ds = tuple(gcd(*p) for p in pairs)
            groups.setdefault((bands, ds), []).append(t)
        for (bands, ds), family in groups.items():
            g = gcd(*ds)
            assert all(gcd(p, q) == g for p, q in combinations(ds, 2))
            for t in family:
                assert g == gcd(*t)
                u = tuple(d // g for d in ds)
                y = tuple(x // g for x in t)
                assert all(
                    gcd(*p) == w
                    for p, w in zip(((y[1], y[2]), (y[0], y[2]), (y[0], y[1])), u)
                )
                assert max(bands) < 2 * g * max(y) <= 2 * max(bands)
                for j in range(3):
                    p, q = (i for i in range(3) if i != j)
                    assert height(t[p], t[q]) == height(y[p], y[q])
                    assert max(bands[p], bands[q]) < 2 * g * u[j] * height(y[p], y[q])
                    assert g * u[j] * height(y[p], y[q]) <= max(bands)
                    congruences += 1
                triples += 1
    return triples, congruences


def planes():
    cases = points = 0
    for d, a, b in product(range(1, 21), range(1, 11), range(1, 11)):
        length = d // gcd(d, b)
        r, f = next(
            (r, f)
            for r in range(1, d + 1)
            for f in range(length)
            if (a * r + b * f) % d == 0
        )
        step1 = (a * r + b * f) // d
        step2 = b * length // d
        assert r * length == d // gcd(d, a, b)
        for i, j in product(range(-12, 13), range(-17, 18)):
            if (a * i + b * j) % d:
                continue
            assert i % r == 0
            s = i // r
            assert (j - s * f) % length == 0
            t = (j - s * f) // length
            assert step1 * s + step2 * t == (a * i + b * j) // d
            assert abs(s) <= 12 and abs(t) <= 17 + 12
            points += 1
        cases += 1
    return cases, points


def triangle_tests():
    rng = Random(2702)
    tests = selected = completed = 0
    for _ in range(100):
        labels = sorted(rng.sample(range(1, 600), 20))
        exceptional = set(rng.sample(labels, 6))
        triples = list(combinations(labels, 3))
        eligible = []
        for t in triples:
            hs = [height(*p) for p in edges(t)]
            if max(hs) <= 2 * min(hs) and len(exceptional.intersection(t)) <= 1:
                eligible.append((t, dyadic(min(hs))))
        rng.shuffle(eligible)
        occupied = set()
        bins = {}
        for t, k in eligible:
            if edges(t) & occupied:
                continue
            occupied.update(edges(t))
            bins.setdefault(k, set()).update(edges(t))
            selected += 1
        tests += len(eligible)
        for t, _ in eligible:
            assert occupied & edges(t)
        for k, graph in bins.items():
            for t in triples:
                if edges(t) <= graph:
                    assert len(exceptional.intersection(t)) <= 1
                    assert all(k < 2 * height(*p) <= 4 * k for p in edges(t))
                    completed += 1
    assert completed > selected > 0
    return tests, selected, completed


def recombination():
    """A triangle on old edges may lose the common gcd."""
    p, q, r = 101, 103, 107
    a, b, c = p * q * 109, p * r * 113, q * r * 127
    witnesses = [(a, b, p * 12503), (a, c, q * 12511), (b, c, r * 12517)]
    all_edges = set().union(*(edges(t) for t in witnesses))
    assert len(all_edges) == 9 and edges((a, b, c)) <= all_edges
    assert all(10000 <= height(*pair) <= 14000 for pair in all_edges)
    assert all(gcd(*pair) == gcd(*t) for t in witnesses for pair in edges(t))
    assert gcd(a, b, c) == 1
    return [gcd(*pair) for pair in combinations((a, b, c), 2)]


if __name__ == "__main__":
    assert __debug__
    print("Blocks", blocks())
    print("Planes", planes())
    print("Triangles", triangle_tests())
    print("Recombined gcds", recombination())
