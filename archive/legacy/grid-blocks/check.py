"""Finite checks for the reduction to triples with three large pair heights."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm


def height(a, b):
    return max(a, b) // gcd(a, b)


def merging():
    cases = 0
    for a, b in combinations(range(1, 45), 2):
        for m, n in product((2, 6, 10, 13, 30, 61), repeat=2):
            x = set(range(a, a * m + 1, a))
            y = set(range(b, b * n + 1, b))
            k = len(x & y)
            assert k == min(a * m, b * n) // lcm(a, b)
            if k:
                assert max(m, n) >= k * height(a, b)
                g = gcd(a, b)
                assert max(x | y) <= g * max(m, n) * height(a, b)
                assert all(v % g == 0 for v in x | y)
            cases += 1
    return cases


def loss():
    cases = 0
    for g in range(1, 29):
        for v in (g, 2 * g, 3 * g):
            for w in range(1, v):
                d = g // gcd(g, w)
                for m in range(v):
                    if (m * w) % v == 0:
                        assert m % d == 0
                        for soft in (1, 6, 15, 72):
                            if soft % d == 0:
                                assert w % (g // gcd(g, soft)) == 0
                        cases += 1
    return cases


def prime_powers(n):
    values = []
    for p in range(2, n + 1):
        if all(p % k for k in range(2, p)):
            q = p
            while n % q == 0:
                values.append((q, p))
                q *= p
    return values


def softening():
    cases = 0
    for b in range(1, 130):
        powers = prime_powers(b)
        for m in (1, 2, 6, 12, 64, 72, 360):
            for x in range(1, 120):
                lost = 1
                for q, p in powers:
                    if x % q and x % (q // gcd(q, m)) == 0:
                        lost *= p
                assert m % lost == 0
                cases += 1
    return cases


def anchors():
    cases = 0
    for u, d, y in product(range(1, 36), repeat=3):
        q = Fraction(u, d)
        a, b = q.numerator, q.denominator
        g = gcd(a, y)
        h = height(u, d * y)
        assert h == max(a, b * y) // g
        assert y // g <= h
        assert a <= y * h
        cases += 1
    return cases


def height_bound():
    cases = 0
    for a, b, u, v in product(range(1, 19), repeat=4):
        t = gcd(a, v) * gcd(b, u) * gcd(u, v)
        assert gcd(a * u, b * v) <= gcd(a, b) * t
        assert height(a * u, b * v) * t >= height(a, b) * min(u, v)
        assert height(a * u, b * v) <= height(a, b) * max(u, v)
        cases += 1
    return cases


def triangle_checks():
    # Verify the charging to removed pairs on every five-vertex graph.
    # A maximal disjoint family here supplies an edge deletion, without
    # any claim that this alone gives the asymptotic removal lemma.
    edges = list(combinations(range(5), 2))
    triples = [set(combinations(s, 2)) for s in combinations(range(5), 3)]
    tested = 0
    for mask in range(1 << len(edges)):
        graph = {e for j, e in enumerate(edges) if (mask >> j) & 1}
        present = [s for s in triples if s <= graph]
        removed = set()
        for s in present:
            if not removed & s:
                removed.update(s)
        assert not any(s <= graph - removed for s in triples)
        loads = {e: sum(e in s for s in present) for e in graph}
        assert sum(loads.values()) == 3 * len(present)
        for k in range(1, 4):
            weights = [min(Fraction(k, loads[e]) for e in s) for s in present]
            assert sum(weights) <= k * len(removed)
            assert sum(n >= k for n in loads.values()) * k <= 3 * len(present)
            tested += 1
    return tested


if __name__ == "__main__":
    for check in (merging, loss, softening, anchors, height_bound, triangle_checks):
        print(check.__name__, check())
