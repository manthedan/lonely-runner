"""Exact spacing and collisions for ordered speed triples."""

from collections import Counter
from itertools import combinations, permutations, product
from math import gcd


def directions(x, y, z, L):
    out = []
    for b in range(1, L + 1):
        for c in range(-L, L + 1):
            if not c:
                continue
            a, r = divmod(-b * y - c * z, x)
            if r == 0 and 0 < abs(a) <= L and gcd(a, b, c) == 1:
                out.append((a, b, c))
    for (a, b, c), (A, B, C) in combinations(out, 2):
        det = b * C - c * B
        assert abs(det) >= x // gcd(x, y, z) and det % (x // gcd(x, y, z)) == 0
        assert det * y == x * (c * A - a * C)
        assert det * z == x * (a * B - b * A)
    return len(out) * (len(out) - 1) // 2


def lower(x, y, z, K):
    hist = Counter((i * y + j * z) % x for i, j in product(range(K), repeat=2))
    total = sum(m * m for m in hist.values())
    assert total * x >= K**4
    witness = 0
    duplicates = 0
    for b, c in product(range(1 - K, K), repeat=2):
        if b == c == 0:
            continue
        a, r = divmod(-b * y - c * z, x)
        if r:
            continue
        assert a * b * c != 0 and abs(a) <= 4 * K
        witness += 1
        duplicates += (K - abs(b)) * (K - abs(c))
    assert duplicates + K**2 == total
    assert witness * K**2 >= duplicates
    return duplicates, witness


def test():
    primes = (47, 53, 59, 61, 67, 71, 73, 79, 83)
    count = coll = records = spaced = 0
    for x, y, z in permutations(primes, 3):
        count += 1
        m, t = lower(x, y, z, 11)
        coll += m
        records += t
        spaced += directions(x, y, z, 22)
        spaced += directions(3 * x, 3 * y, 3 * z, 22)
    assert spaced and coll and records
    print("triples", count, "spacing comparisons", spaced)
    print("ordered collisions", coll, "distinct records", records)


if __name__ == "__main__":
    test()
