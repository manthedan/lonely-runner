"""Finite identities for sparse agreement tests and invariant rational directions."""

from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def subsets(indices):
    data = list(indices)
    for n in range(len(data) + 1):
        for terms in combinations(data, n):
            yield frozenset(terms)


def profiles():
    primes = (2, 3, 5, 7, 11, 13)
    masks = list(subsets(primes))
    weights = {mask: F(1, prod(mask)) for mask in masks}
    total = prod(primes)
    counts = dict.fromkeys(masks, 0)
    for t in range(total):
        counts[frozenset(p for p in primes if t % p == 0)] += 1
    cases = 0
    for mask in masks:
        assert F(counts[mask], total) == weights[mask] * prod(
            F(p - 1, p) for p in primes if p not in mask
        )
        for scale in (2, 7, 19):
            assert sum(
                w * scale ** len(mask & active) for active, w in weights.items()
            ) == prod(1 + F(scale if p in mask else 1, p) for p in primes)
            cases += 1
    joint = 0
    for minimum in range(2, total + 1, 47):
        tail = sum(w * w for active, w in weights.items() if prod(active) >= minimum)
        assert tail <= sum(weights.values()) / minimum
        joint += 1
    return total, cases, joint


def matching():
    primes = (2, 3, 5, 7, 11, 13, 17)
    masks = list(subsets(primes))
    total_weight = prod(1 + F(1, p) for p in primes)
    tests = disjoint = 0
    for k in (1, 2, 3):
        words = list(combinations(primes, k))
        for modulus in range(2, 13):
            graph = [set(e) for e in words if sum(e) % modulus < (modulus + 1) // 2]
            b = sum(F(1, prod(e)) for e in graph)
            weighted = 0
            for active in masks:
                edges = [e for e in graph if e <= active]
                pairs = sum(x.isdisjoint(y) for x in edges for y in edges)
                collisions = k * k * max(1, len(active)) ** (k - 1)
                assert pairs >= len(edges) * (len(edges) - collisions)
                weighted += F(pairs, prod(active))
                disjoint += pairs
                tests += 1
            direct = sum(
                F(1, prod(x | y)) * prod(1 + F(1, p) for p in primes if p not in x | y)
                for x in graph
                for y in graph
                if x.isdisjoint(y)
            )
            assert direct == weighted <= total_weight * b**2
    return tests, disjoint


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def prime_lines(rank, ell):
    for j in range(rank):
        for tail in product(range(ell), repeat=rank - j - 1):
            yield (0,) * j + (1,) + tail


def cross_pairings():
    # Gamma = p (Z^r + v/ell Z) with Gamma_0 = Z^r.
    # At the other end use q,u,m in place of p,v,ell.
    rows = tests = extensions = impossible = 0
    for rank, p, q, ell, m in (
        (2, 3, 5, 3, 5),
        (2, 5, 7, 7, 5),
        (3, 3, 5, 2, 3),
    ):
        for v in prime_lines(rank, ell):
            for a in product(range(-3, 4), repeat=rank):
                if not any(a) or dot(a, v) % ell:
                    continue
                w = tuple(F(j, p) for j in a)
                assert dot(w, tuple(F(p * j, ell) for j in v)).denominator == 1
                rows += 1
                for u in prime_lines(rank, m):
                    extends = dot(a, u) % m == 0
                    transported = tuple(F(p, q) * j for j in w)
                    assert all((q * x).denominator == 1 for x in transported)
                    for t in range(m):
                        target = tuple(
                            q * (F(t * j, m) - (i % 2)) for i, j in enumerate(u)
                        )
                        value = F(p, q) * dot(w, target)
                        assert value == dot(transported, target)
                        assert value.denominator == (1 if extends or not t else m)
                        if t and value == 0:
                            assert extends
                            impossible += 1
                        extensions += int(extends)
                        tests += 1
    return rows, tests, extensions, impossible


def scaled_frequencies():
    tests = 0
    for p, q in ((2, 3), (3, 5), (5, 7), (7, 3)):
        for s in (F(-2, 3), F(5, 2)):
            for w in product(range(-4, 5), repeat=3):
                scaled = tuple(F(p, q) * t for t in w)
                u = (1, F(1, 3), F(1, 5))
                assert s * dot(w, u) == F(q, p) * s * dot(scaled, u)
                tests += 1
    return tests


if __name__ == "__main__":
    print("profiles, weighted tests, joint tails", *profiles())
    print("patterns, disjoint choices", *matching())
    print("rows, pairings, extensions, zero witnesses", *cross_pairings())
    print("scaled frequencies", scaled_frequencies())
