"""Exact finite tests for joint-divisibility profiles, softening and resampling."""

from collections import defaultdict
from itertools import combinations, product
from math import gcd, lcm


def binary_law():
    # Every nonempty support on two two-bit vectors with uniform positive weights.
    table = list(product(range(4), repeat=2))
    comparisons = 0
    for mask in range(1, 1 << len(table)):
        rows = defaultdict(list)
        for i, (y, z) in enumerate(table):
            if (mask >> i) & 1:
                rows[y & z].append((y, z))
        for a, b in combinations(rows, 2):
            bit = (a ^ b) & -(a ^ b)
            ca, cb = len(rows[a]), len(rows[b])
            gap = 0
            for k in range(2):
                u = sum(bool(row[k] & bit) for row in rows[a])
                v = sum(bool(row[k] & bit) for row in rows[b])
                gap += abs(u * cb - v * ca)
            assert gap >= ca * cb
            comparisons += 1
    print(f"{(1 << len(table)) - 1} binary supports, {comparisons} density comparisons")


def softened():
    count = 0
    for x, m in product(range(1, 91), repeat=2):
        missing = 1
        for p in (2, 3, 5, 7, 11, 13, 17, 19):
            q = p
            while q <= 512:
                if x % (q // gcd(q, m)) == 0 and x % q:
                    missing *= p
                q *= p
        assert m % missing == 0
        count += 1
    print(f"{count} softened powers tables")


def deficit(a, b):
    return a // gcd(a, b)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def resampling():
    labels = divisors(60)
    rows = defaultdict(list)
    for x, y, z in product(labels, repeat=3):
        f = gcd(x, y, z)
        if gcd(x, y) == gcd(x, z) == gcd(y, z) == f:
            rows[x].append(f)
    draws = tests = strict = 0
    for x in labels:
        for f, h in product(rows[x], repeat=2):
            assert x % lcm(f, h) == 0
            assert lcm(f, h) == f * deficit(h, f)
            draws += 1
            strict += h > gcd(h, f)
            for u, v in product(divisors(x), repeat=2):
                assert deficit(lcm(f, h), lcm(u, v)) <= deficit(f, u) * deficit(h, v)
                tests += 1
    print(f"{draws} conditional draws, {strict} strict gains, {tests} lcm comparisons")


if __name__ == "__main__":
    binary_law()
    softened()
    resampling()
