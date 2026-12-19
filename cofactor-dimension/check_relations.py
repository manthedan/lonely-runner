"""Exact checks on primitive relations and a fourth-moment comparison."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm


def triples():
    tested = with_both = unbalanced = 0
    period = 73
    T = 14
    for i in range(period):
        hits = []
        for v in range(1, 70):
            n = (v * i + period // 2) // period
            if abs(v * i - n * period) <= T:
                hits.append((v, n))
        for rows in combinations(hits, 3):
            v, n = map(tuple, zip(*rows))
            G = gcd(*v)
            D = max(v) // G
            cross = []
            ds = []
            for l in range(3):
                j = (l + 1) % 3
                k = (l + 2) % 3
                x = v[j] * n[k] - v[k] * n[j]
                cross.append(x // G)
                ds.append(x // gcd(v[j], v[k]))
            if not all(cross):
                continue
            d = gcd(*ds)
            assert d == gcd(*cross)
            a = [x // d for x in cross]
            assert gcd(*a) == 1
            for y in (v, n):
                assert sum(x * z for x, z in zip(a, y)) == 0
            h = max(map(abs, a))
            assert d * h * period <= 2 * T * D
            for l in range(3):
                j = (l + 1) % 3
                k = (l + 2) % 3
                assert abs(ds[l]) * gcd(v[j], v[k]) <= d * h * G
                c = abs(ds[l]) // d
                assert abs(a[l]) == c * (gcd(v[j], v[k]) // G)
                with_both += d > 1 and c > 1
                unbalanced += gcd(v[j], v[k]) > G
            tested += 1
    assert min(tested, with_both, unbalanced) > 0
    print("triples", tested)
    print("both factors above one", with_both)
    print("nontrivial pair gcd multiplier", unbalanced)


def fourth():
    checks = 0
    for primes in ((2, 3, 5), (3, 5, 7, 11), (5, 7, 11, 13, 17)):
        m = sum(Q(1, p) for p in primes)
        moments = [
            sum(Q(1, lcm(*pp)) for pp in product(primes, repeat=r)) for r in range(5)
        ]
        independent = sum(
            x * y for x, y in zip(moments, (m**4, -4 * m**3, 6 * m**2, -4 * m, 1))
        )
        var = [Q(p - 1, p * p) for p in primes]
        target = sum(
            (Q(1, p) * (1 - Q(1, p)) ** 4 + (1 - Q(1, p)) * Q(1, p) ** 4)
            for p in primes
        )
        target += 6 * sum(x * y for x, y in combinations(var, 2))
        assert independent == target
        assert independent <= m + 3 * m * m
        for W in (1, 10, 100, 1000, 5000, 9999):
            actual = (
                sum((sum(n % p == 0 for p in primes) - m) ** 4 for n in range(1, W + 1))
                / W
            )
            assert abs(actual - independent) * W <= (len(primes) + m) ** 4
            checks += 1
    print("fourth moment comparisons", checks)


if __name__ == "__main__":
    triples()
    fourth()
