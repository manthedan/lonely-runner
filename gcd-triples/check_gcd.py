"""Finite checks of the reciprocal reduced height argument. Python 3.10+."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, prod
from random import Random


def height(x):
    return max(x) // gcd(*x)


def subsets(xs):
    for k in range(1, len(xs) + 1):
        yield from combinations(xs, k)


def row(d, m):
    return set(range(d, 2 * m * d + 1, d))


def check_incidence():
    # Perfect squares keep every local factor and both sides rational.
    ds = [i**2 for i in range(1, 17)]
    random = Random(823)
    a = [random.randrange(1, 10) for _ in ds]

    def val(d, p):
        v = 0
        while d % p == 0:
            v += 1
            d //= p
        return v

    kernel = {}
    for d, e in product(ds, repeat=2):
        k = prod(
            F(1, p ** (abs(val(d, p) - val(e, p)) // 2)) for p in (2, 3, 5, 7, 11, 13)
        )
        assert k**2 == F(gcd(d, e) ** 2, d * e)
        kernel[d, e] = k
    upper = sum(x * y * kernel[d, e] for d, x in zip(ds, a) for e, y in zip(ds, a))
    tests = 0
    for m in (1, 2, 4, 8, 16, 32):
        rows = {d: row(d, m) for d in ds}
        s = set(range(1, m * 16, 3)) | set(ds)
        pair = 0
        for d, x in zip(ds, a):
            for e, y in zip(ds, a):
                count = len(rows[d] & rows[e])
                assert count == 2 * m // height((d, e))
                pair += x * y * count
                tests += 1
        lhs = sum(x * len(rows[d] & s) for d, x in zip(ds, a))
        assert lhs**2 <= len(s) * pair <= len(s) * 2 * m * upper
    print(f"{tests:,} incidence intersections with prime factorizations")


def check_sets():
    universe = (1, 2, 6, 10, 15)
    sets = list(subsets(universe))
    scales = (1, 2, 4, 8)
    rows = {m: [row(d, m) for d in range(1, 16)] for m in scales}
    counts = {
        (s, m): [len(r.intersection(s)) for r in rows[m]] for s in sets for m in scales
    }
    tests = 0
    for triple in product(sets, repeat=3):
        size = prod(map(len, triple))
        hist = {m: 0 for m in scales}
        for x in product(*triple):
            h = height(x)
            m = 1 << (h.bit_length() - 1)
            assert all(t in rows[m][gcd(*x) - 1] for t in x)
            hist[m] += 1
        assert sum(hist.values()) == size
        for m in scales:
            r = [counts[s, m] for s in triple]
            majorant = sum(map(prod, zip(*r)))
            assert hist[m] <= min(majorant, size)
            assert majorant**3 <= prod(sum(v**3 for v in c) for c in r)
            tests += 1
    print(f"{tests:,} ordered triples of sets and dyadic scales")


def check_weights():
    # The scale factor is much larger than the support size.
    random = Random(103)
    tests = 0
    for k in (3, 4, 5):
        for beta in range(1, k - 1):
            for j in range(8):
                g = (2**100 * 3**75 + 7) if j % 2 else 1
                supp = [g * t for t in random.sample(range(1, 125), 5)]
                f = sorted([random.randrange(1, 50) ** 4 for _ in supp], reverse=True)
                block = [f[(1 << (t.bit_length() - 1)) - 1] for t in range(1, 6)]
                total = sorted_total = majorant = 0
                den = lcm(*(t // g for t in supp), *range(1, 6)) ** beta
                for indices in product(range(5), repeat=k):
                    h = height(tuple(supp[i] for i in indices))
                    h2 = height(tuple(i + 1 for i in indices))
                    w = prod(f[i] for i in indices)
                    total += (den // (h**beta)) * w
                    majorant += (den // (h**beta)) * prod(block[i] for i in indices)
                    sorted_total += (den // (h2**beta)) * w
                assert total <= majorant
                assert sorted_total >= den * sum(
                    t ** (k - 1 - beta) * ft**k for t, ft in enumerate(f, 1)
                )
                tests += 1
    print(f"{tests} weighted forms with rank blocks and sorted lower bounds")


def check_interpolation():
    random = Random(101)
    tests = 0
    for k in range(3, 9):
        for beta in range(1, k - 1):
            r = beta + 2
            p = F(k, k - beta)
            p_r = F(r, r - beta)
            subsets_r = list(combinations(range(k), r))
            powers = [
                sum(p / p_r if j in i else p for i in subsets_r) for j in range(k)
            ]
            assert powers == [len(subsets_r)] * k
            for _ in range(100):
                x = tuple(
                    random.randrange(1, 11) * random.randrange(1, 55) for _ in range(k)
                )
                hs = [height(tuple(x[j] for j in i)) for i in subsets_r]
                assert prod(hs) <= height(x) ** len(hs)
                tests += 1
    print(f"{tests:,} subset interpolation checks")


def check_endpoints():
    for h in range(2, 64):
        primitive = sum(gcd(*v) == 1 for v in product(range(1, h + 1), repeat=2))
        assert 4 * primitive >= h * h
    t = 8
    primes = (2, 3, 5, 7)
    length = 6
    ds = {
        prod(p**e for p, e in zip(primes, es))
        for es in product(range(length + 1), repeat=len(primes))
    }
    for j in range(1, t + 1):
        eligible = {d for d in ds if d * j in ds}
        assert all(height((d, j * d)) == j for d in eligible)
        expected = 1
        temp = j
        for p in primes:
            v = 0
            while temp % p == 0:
                v += 1
                temp //= p
            expected *= length + 1 - v
        assert len(eligible) == expected >= len(ds) // 2 + 1
    print(f"62 primitive counts and {len(ds):,} divisors tested at {t} dilations")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required for these checks.")
    check_incidence()
    check_sets()
    check_weights()
    check_interpolation()
    check_endpoints()
