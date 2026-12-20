"""Exact examples of finite steps for additive tags on winners."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm


def win(v, n, labels):
    return all(w >= v or (n * w) % v for w in labels)


def hits(t, labels, r):
    for v in labels:
        n = round(v * t)
        if abs(v * t - n) <= r:
            yield v, n


def thinning():
    triangles = competitions = choices = 0
    for labels in [
        (2, 3, 4, 6, 7, 8, 9),
        (4, 5, 8, 10, 12, 15, 16),
        (2, 4, 5, 6, 10, 11, 12, 13),
    ]:
        for i in range(257):
            active = dict(hits(Fraction(i, 257), labels, Fraction(29, 100)))
            for triple in combinations(active, 3):
                if len({Fraction(active[v], v) for v in triple}) < 3:
                    continue
                a, b, c = triple
                x, y, z = (active[v] for v in triple)
                d23 = b * z - c * y
                d31 = c * x - a * z
                d21 = b * x - a * y
                assert d23 * d31 * d21 and d23 * a + d31 * b == d21 * c
                triangles += 1
                competitors = {
                    w
                    for v in triple
                    for w in labels
                    if w < v and active[v] * w % v == 0
                }
                assert competitors <= active.keys() - set(triple)
                competitions += int(bool(competitors))
                ways = 0
                free = sorted(set(labels) - set(triple))
                for bits in product([0, 1], repeat=len(free)):
                    sub = set(triple) | {v for v, bit in zip(free, bits) if bit}
                    ways += int(all(win(v, active[v], sub) for v in triple))
                assert ways == 2 ** (len(free) - len(competitors))
                assert ways * 2 ** len(active) >= 2 ** len(labels)
                choices += ways
    assert competitions > 0
    return triangles, competitions, choices


def linear_maps():
    tables = collisions = equations = 0
    for p, h, r in [(2, 2, 3), (3, 1, 2), (2, 1, 4)]:
        vectors = list(product(range(p), repeat=r))
        tags = vectors + vectors[:3] + vectors[-2:]
        m = p**h
        excess = number = 0
        for entries in product(range(p), repeat=h * r):

            def image(v, entries=entries, h=h, r=r, p=p):
                return tuple(
                    sum(entries[i * r + j] * v[j] for j in range(r)) % p
                    for i in range(h)
                )

            values = {v: image(v) for v in vectors}
            counts = Counter(values[v] for v in tags)
            cost = m * sum(n * n for n in counts.values()) - len(tags) ** 2
            assert cost >= 0
            excess += cost
            number += 1
            collisions += sum(n * (n - 1) for n in counts.values())
            for x, y in product(vectors, repeat=2):
                z = tuple((a + b) % p for a, b in zip(x, y))
                assert values[z] == tuple(
                    (a + b) % p for a, b in zip(values[x], values[y])
                )
                equations += 1
        assert excess == number * (m - 1) * sum(n * n for n in Counter(tags).values())
        tables += number
    return tables, collisions, equations


def projections():
    labels = (2, 3, 4, 5, 6, 9, 10, 11, 12, 14, 15, 16, 18, 20)
    masks = windows = bits = 0
    for d in [1, 2, 3, 5, 6, 10, 30]:
        for v in labels:
            for n in range(v):
                assert win(v, d * n, labels) <= win(v, n, labels)
                assert bool(win(v, d * n, labels)) == bool(
                    win(v, d * gcd(n, v), labels)
                )
                masks += 1
            P = lcm(v, 30)
            for p in [2, 3, 5]:
                prev = [q for q in [2, 3, 5] if q < p]
                count = Counter()
                for n in range(P):
                    if win(v, n, labels):
                        count[tuple(n % q == 0 for q in prev), n % p == 0] += 1
                for pattern in product([False, True], repeat=len(prev)):
                    assert (p - 1) * count[pattern, True] <= count[pattern, False]
                    bits += 1
        for j in range(241):
            t = d * Fraction(j, 241)
            radius = Fraction(5, 17)
            left = {
                (v, n // d)
                for v, n in hits(t, labels, radius)
                if n % d == 0 and win(v, n, labels)
            }
            right = {
                (v, n)
                for v, n in hits(t / d, labels, radius / d)
                if win(v, d * n, labels)
            }
            assert left == right
            assert len({Fraction(n, v) for v, n in right}) == len(right)
            windows += 1
    return masks, windows, bits


def normalized(labels, n):
    return tuple(
        abs(a * n[j] - b * n[i]) // gcd(a, b)
        for i, a in enumerate(labels)
        for j, b in enumerate(labels)
        if i < j
    )


def lifted_masks():
    total = units = inverse = 0
    for d in [2, 3, 5, 6, 10, 15]:
        for G in [1, d, d * d]:
            labels = [G * (d + 1), G * (2 * d + 1), G * (3 * d + 1)]
            full = [1, 2, 3, 5, 7, G, 2 * G, *labels]
            for n in product(range(1, 8), repeat=3):
                if not win(labels[0], n[0], full) or 0 in normalized(labels, n):
                    continue
                for j in range(G):
                    target = [d * x + j * (v // G) for x, v in zip(n, labels)]
                    assert normalized(labels, target) == tuple(
                        d * x for x in normalized(labels, n)
                    )
                    total += 1
                    if gcd(j, d, G) == 1:
                        assert win(labels[0], target[0], full)
                        units += 1
            for target in range(3 * d):
                good = [
                    r for r in range(G * d) if (target + r * (labels[0] // G)) % d == 0
                ]
                assert len(good) == G
                inverse += 1
    return total, units, inverse


def growth_example():
    cases = odd = events = 0
    for N in (36, 52, 80):
        B = N**4
        L = N // 4
        labels = list(range(B + 1, B + L + 1)) + list(
            range(2 * B + 1, 2 * B + 2 * L + 1)
        )
        for x, y in combinations(labels, 2):
            if 2 * x != y:
                assert gcd(x, y) <= 2 * L
            cases += 1
        for i, j in combinations(range(1, L + 1), 2):
            if (i + j) % 2 == 0:
                continue
            x, y = B + i, B + j
            z = x + y
            assert z in labels and z % 2
            odd += 1
            n = round(Fraction(x, y - x))
            t = Fraction(n, x)
            assert abs(y * t - (n + 1)) <= Fraction(1, 2 * N)
            assert abs(z * t - (2 * n + 1)) <= Fraction(1, N)
            if all(win(v, m, labels) for v, m in [(x, n), (y, n + 1), (z, 2 * n + 1)]):
                centers = {Fraction(n, x), Fraction(n + 1, y), Fraction(2 * n + 1, z)}
                if len(centers) == 3:
                    events += 1
    assert events
    return cases, odd, events


if __name__ == "__main__":
    for test in (thinning, linear_maps, projections, lifted_masks, growth_example):
        print(test.__name__, *test())
