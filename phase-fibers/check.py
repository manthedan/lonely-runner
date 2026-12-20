"""Exact finite diagnostics for Conditional phase classes. Use Python with assertions."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def subsets(items):
    for k in range(len(items) + 1):
        yield from combinations(items, k)


def exchange():
    primes = (2, 3, 5, 7, 11, 13)
    bins = defaultdict(list)
    for subset in subsets(primes):
        d = prod(subset)
        bins[d.bit_length()].append(d)
    branches = marks = primes_only = 0
    for choices in bins.values():
        for d, q in product(choices, repeat=2):
            assert d < 2 * q and q < 2 * d
            for x0, first, new in product((-31, 0, 19), (0, 2, 6), (0, 1, 4)):
                j0, b = first % d, new % q
                j, j1 = d * x0 + j0, q * x0 + b
                assert (j - j % d) // d == (j1 - j1 % q) // q
                weight = Fraction(1, q * len(choices)) * Fraction(q, d)
                assert weight == Fraction(1, d * len(choices))
                branches += 1
        for bad in subsets(primes):
            all_hits = [x for x in choices if gcd(x, prod(bad)) > 1]
            hit_primes = sum(x in bad for x in all_hits)
            nontrivial = sum(x % p == 0 and x > p for p in bad for x in choices)
            assert len(all_hits) <= hit_primes + nontrivial
            primes_only += hit_primes
            marks += len(all_hits)
    return branches, marks, primes_only


def local():
    factors = (2, 3, 5, 7)
    comparisons = matches = nontrivial = 0
    cubes = list(subsets(factors))
    valuations = [
        prod(p**v for p, v in zip(factors, values))
        for values in product(range(3), repeat=len(factors))
    ]
    for users in cubes:
        U = set(users)
        for witness in cubes:
            count = sum((U & set(test)) == (U & set(witness)) for test in cubes)
            assert count == 2 ** (len(factors) - len(U))
            matches += count

        def part(x, users=users):
            v = 1
            for p in users:
                while x % p == 0:
                    x //= p
                    v *= p
            return v

        for a0, d, q in product(
            valuations, (1, 2, 4, 12, 15, 35), (1, 3, 9, 10, 14, 21)
        ):
            v = part(a0)
            assert d * v % part(a0 * d) == q * v % part(a0 * q) == 0
            assert Fraction(q * v, d * v) == Fraction(q, d)
            nontrivial += gcd(a0, d * q) > 1 and v > 1
            comparisons += 1
    return matches, comparisons, nontrivial


def cosets():
    total = parallel = different = 0
    for p in (2, 3, 5, 7, 11):
        vectors = list(product(range(p), repeat=2))
        lines = {}
        for a, b in [(1, t) for t in range(p)] + [(0, 1)]:
            for u in range(p):
                line = {(x, y) for x, y in vectors if (a * x + b * y - u) % p == 0}
                assert len(line) == p
                lines[a, b, u] = line
                total += 1

        for first, second in combinations(lines, 2):
            intersection = lines[first] & lines[second]
            if first[:2] == second[:2]:
                assert not intersection
                parallel += 1
            else:
                assert len(intersection) == 1
                different += 1
    return total, parallel, different


def incidence():
    primes = (3, 5, 7, 11, 13)
    vectors = list(product(range(-2, 3), repeat=2))
    digits = {v: tuple((v[0] + p // 2 * v[1]) % p for p in primes) for v in vectors}
    tests = shared = 0
    for x, y in combinations(vectors, 2):
        delta = tuple(b - a for a, b in zip(x, y))
        seen = [p for p, a, b in zip(primes, digits[x], digits[y]) if a == b]
        assert seen == [p for p in primes if (delta[0] + p // 2 * delta[1]) % p == 0]
        shared += len(seen)
        tests += 1
    collisions = 0
    for indices in subsets(range(len(primes))):

        def tag(v, indices=indices):
            return tuple(digits[v][i] for i in indices)

        masses = Counter()
        law = {v: 1 + abs(v[0]) * abs(v[1]) for v in vectors}
        for v, w in law.items():
            masses[tag(v)] += w
        left = sum(
            law[v] * law[w] for v, w in product(vectors, repeat=2) if tag(v) == tag(w)
        )
        assert left == sum(m * m for m in masses.values())
        collisions += 1
    return tests, shared, collisions


if __name__ == "__main__":
    print("Exchange", *exchange())
    print("Local", *local())
    print("Cosets", *cosets())
    print("Incidence", *incidence())
