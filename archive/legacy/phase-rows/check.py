"""Finite diagnostics for the row law. Run with assertions enabled."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod


def subsets(primes):
    for i in range(len(primes) + 1):
        yield from combinations(primes, i)


def dot(row, vector):
    return sum(x * y for x, y in zip(row, vector, strict=True))


def column(p):
    return 1, (3 * p // 4 + 1) % p


def exchange():
    """Use the lattice d Z² enlarged by (d/p) times column(p) for p|d."""
    primes = (2, 3, 5, 7, 11)
    bins = defaultdict(list)
    for part in subsets(primes):
        d = prod(part)
        bins[d.bit_length()].append(d)
    transfers = shared = repeated = 0
    for choices in bins.values():
        for d in choices:
            images = Counter()
            for q in choices:
                assert d < 2 * q and q < 2 * d
                for u in product(range(-14, 15), repeat=2):
                    if u == (0, 0):
                        continue
                    w = tuple(F(x, q) for x in u)
                    eligible = tuple(p for p in primes if dot(u, column(p)) % p == 0)
                    integral = all(
                        dot(w, tuple((q // p) * a for a in column(p))).denominator == 1
                        for p in primes
                        if q % p == 0
                    )
                    assert integral == (prod(eligible) % q == 0)
                    if not integral:
                        continue
                    v = tuple(x * F(q, d) for x in w)
                    assert tuple(x * d for x in v) == u
                    assert dot(v, (d, 2 * d)) == dot(w, (q, 2 * q))
                    for j in range(2):
                        assert (d * v[j] - q * w[j]) % 13 == 0
                    images[u] += 1
                    transfers += 1
                    shared += gcd(q, d) > 1
                # Sum over all b at the target after the clock change.
                assert F(1, q * len(choices)) * F(q, d) == F(1, d * len(choices))
            for u, count in images.items():
                eligible = prod(p for p in primes if dot(u, column(p)) % p == 0)
                assert count == sum(eligible % q == 0 for q in choices)
                repeated += count > 1
    assert repeated and shared
    return transfers, shared, repeated


def congruences():
    """Compare the divisor-expanded bound against direct low-residue counts."""
    low = 4
    primes = (3, 5, 7)
    modulus = low * prod(primes)
    divisors = [prod(a) for a in subsets(primes)]
    rows = Counter()
    weights = Counter()
    for x, y in product(range(modulus), repeat=2):
        hits = tuple(p for p in primes if dot((x, y), column(p)) % p == 0)
        test = x % low, y % low
        passing = [d for d in divisors if prod(hits) % d == 0]
        assert len(passing) == 2 ** len(hits)
        for d in passing:
            rows[test, d] += 1
        weights[test] += 2 ** len(hits)
    for (_, d), v in rows.items():
        assert v * d * low**2 == modulus**2
    expected = prod(F(p + 1, p) for p in primes)
    for v in weights.values():
        assert F(v * low**2, modulus**2) == expected
    return modulus**2, len(rows), sum(weights.values())


def omissions():
    primes = (2, 3, 5, 7, 11, 13, 17)
    all_sets = [frozenset(t) for t in subsets(primes)]
    checks = positive = 0
    for omitted in all_sets:
        cost = prod(p - 1 for p in omitted)
        total = 0
        for observed in all_sets:
            weight = prod(p - 1 for p in primes if p not in observed)
            if observed.isdisjoint(omitted):
                positive += 1
                active = [p for p in primes if p not in omitted]
                conditional = prod(p - 1 for p in active if p not in observed)
                assert weight == conditional * cost
                total += weight
            checks += 1
        assert total * prod(omitted) == prod(primes) * cost
    return len(all_sets), checks, positive


if __name__ == "__main__":
    print("rows, shared factors, repeated images", *exchange())
    print("grid, congruences, weighted total", *congruences())
    print("omission patterns, tests, positive cells", *omissions())
