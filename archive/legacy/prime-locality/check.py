"""Exact finite checks for the operator and information identities."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import comb, factorial, prod


def test_gram():
    # A cyclic list of coordinates with values in L² of the same finite set.
    # Diagonal translations act on each list by a common permutation.
    entries = averages = 0
    for n in range(2, 13):
        base = [(3 * j * j + 4 * j + 1) % 17 - 8 for j in range(n)]
        for clip in (2, 6, 9):
            rows = [
                [max(-clip, min(clip, base[(x + j) % n])) for j in range(n)]
                for x in range(n)
            ]

            def inner(x, y, rows=rows, n=n):
                return sum(a * b for a, b in zip(rows[x % n], rows[y % n]))

            def size(shift, weights, rows=rows, n=n):
                vector = [
                    sum(weights[x] * rows[(x + shift) % n][j] for x in range(n))
                    for j in range(n)
                ]
                return sum(a * a for a in vector)

            for shift in range(n):
                for x, y in product(range(n), repeat=2):
                    assert inner(x + shift, y + shift) == inner(x, y)
                    entries += 1
                for stop in range(1, n + 1):
                    weights = [j % 3 - 1 if j < stop else 0 for j in range(n)]
                    assert size(shift, weights) == size(0, weights)
                    averages += 1
    print("Gram and vector checks", entries, averages)


def test_priorities():
    # All Boolean functions on three bits, every random order.
    n = 3
    size = 2**n
    tests = local = 0
    for values in product((0, 1), repeat=size):
        conditional = [
            [
                sum(values[y] for y in range(size) if not (y ^ x) & mask)
                * (2 ** mask.bit_count())
                for x in range(size)
            ]
            for mask in range(size)
        ]
        for source in range(n):
            site_only = all(values[x] == values[x & (1 << source)] for x in range(size))
            seen = set()
            for order in permutations(range(n)):
                mask = 0
                costs = 0
                for j in order:
                    nxt = mask | (1 << j)
                    ds = [
                        conditional[nxt][x] - conditional[mask][x] for x in range(size)
                    ]
                    if any(ds):
                        seen.add(j)
                    costs += sum(d * d for d in ds)
                    mask = nxt
                    tests += 1
                assert costs == sum((size * v - sum(values)) ** 2 for v in values)
            assert site_only == (seen <= {source})
            local += 1
    print("priority projections and local tests", tests, local)


def test_poisson():
    # Coefficients of the split Poisson generating function before exp(-2λ).
    splits = insertions = 0
    for rate in range(1, 10):
        for n in range(18):
            coeff = F((2 * rate) ** n, factorial(n))
            for m in range(n + 1):
                a = F(rate**m, factorial(m))
                b = F(rate ** (n - m), factorial(n - m))
                assert coeff * F(comb(n, m), 2**n) == a * b
                splits += 1
                if m:
                    assert m * a == rate * F(rate ** (m - 1), factorial(m - 1))
                    insertions += 1
    print("Poisson splitting and insertion checks", splits, insertions)


def test_products():
    # First digits under two independent Haar coordinates.
    total = 0
    for p in range(2, 101):
        if any(p % j == 0 for j in range(2, p)):
            continue
        counts = Counter(a * b % p for a, b in product(range(p), repeat=2))
        assert counts[0] == 2 * p - 1
        assert all(counts[c] == p - 1 for c in range(1, p))
        total += p**2
    # Subset probabilities for an independent denominator on a small set.
    primes = (2, 3, 5, 7, 11)
    n = prod(primes)
    count = 0
    for mask in range(2 ** len(primes)):
        q = [p for i, p in enumerate(primes) if mask & (1 << i)]
        observed = sum(all(x % p for p in q) for x in range(n))
        assert observed == n * prod(F(p - 1, p) for p in q)
        count += n
    print("product digits and denominator checks", total, count)


def test_hermite():
    # Distinct centered Gaussian factors have conditional covariance -1/k.
    # After multiplication by sqrt(k) per factor the off-diagonal is -1.
    h = [Counter({0: 1}), Counter({1: 1})]
    checks = 0
    for k in range(2, 40):
        row = Counter({j + 1: x for j, x in h[-1].items()})
        for j, x in h[-2].items():
            row[j] -= (k - 1) * x
        for j in range(k + 1):
            factor = 0
            if not (k - j) % 2:
                pairs = (k - j) // 2
                matchings = factorial(2 * pairs) // (2**pairs * factorial(pairs))
                factor = (-1) ** pairs * comb(k, j) * matchings
            assert factor == row[j]
            checks += 1
        h.append(row)
    print("Hermite coefficients", checks)


def test_covers():
    rows = [x for x in product(range(2), range(2), range(3)) if sum(x)]
    checks = passed = 0
    for n in range(1, 8):
        for law in combinations_with_replacement(rows, n):
            checks += 1
            a, b, z = map(sum, zip(*law))
            if any(
                sum(row[i] * row[2] for row in law) * n != z * s
                for i, s in enumerate((a, b))
            ):
                continue
            passed += 1
            assert (a + b) * n >= n * (n - z) + max(a, b) * z
            if min(a, b) == 0 and z < n:
                assert max(a, b) == n
    print("covering laws and feasible conditional means", checks, passed)


if __name__ == "__main__":
    test_gram()
    test_priorities()
    test_poisson()
    test_products()
    test_hermite()
    test_covers()
