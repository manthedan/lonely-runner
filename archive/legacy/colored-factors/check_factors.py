"""Finite diagnostics for the colored factor argument."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import floor, gcd, prod


def check_shears():
    count = 0
    for length in range(3, 10):
        size = length**2
        z = floor(length**1.5)
        for a in (size + 1, size + 3, 2 * size):
            for b in (1, a - 1, a + 1):
                # The primitive horizontal relation is (z,-1,0).
                # Use the row (a,az,b), with one offset.
                for t in (F(1, a * z * size * length), F(1, a * size * length)):
                    lam = (t * a * size * length, t * a * z * size * length)
                    xi = t * b * size
                    assert lam[1] == z * lam[0]
                    assert lam[1] >= 1
                    for x, y, k in product(range(-2, 3), repeat=3):
                        lhs = size * t * (a * x + a * z * y + b * k)
                        rhs = (lam[0] * x + lam[1] * y) / length + xi * k
                        assert lhs == rhs
                        count += 1
                # The two projected frequency coordinates before normalizing
                # are (x+zy,k). Check spacing of all surviving classes here.
                for l in range(-3, 4):
                    points = set()
                    for y in range(-4, 5):
                        x, k = -l * b - z * y, a * l
                        assert a * x + a * z * y + b * k == 0
                        points.add((x + z * y, k))
                    assert points == {(-l * b, a * l)}
                    assert not l or abs(a * l) >= size
    return count


def check_cuts():
    count = 0
    for p in (3, 5, 7):
        # SL_2 and one offset, testing the image of (1,0,1).
        lifts = Counter()
        for a, b, c, d in product(range(p), repeat=4):
            if (a * d - b * c) % p != 1:
                continue
            for x, y in product(range(p), repeat=2):
                lifts[a, b, (x + 1) % p] += 1
        assert len(lifts) == (p**2 - 1) * p
        assert set(lifts.values()) == {p**2}
        for dim, offsets in ((2, 1), (3, 0), (3, 1), (2, 2)):
            width = dim + offsets
            columns = [tuple(int(i == j) for i in range(width)) for j in range(width)]
            columns += [(1,) * width, tuple((-1) ** j for j in range(width))]
            rows = [x for x in product(range(p), repeat=width) if any(x[:dim])]
            assert len(rows) == (p**dim - 1) * p**offsets
            cuts = []
            for column in columns:
                zero = {
                    i
                    for i, x in enumerate(rows)
                    if sum(a * b for a, b in zip(x, column)) % p == 0
                }
                assert abs(F(len(zero), len(rows)) - F(1, p)) <= F(1, p**dim)
                cuts.append(zero)
            for i, j in combinations(range(len(cuts)), 2):
                prob = F(len(cuts[j] - cuts[i]), len(rows) - len(cuts[i]))
                assert abs(prob - F(1, p)) <= F(3, p**dim)
                count += 1
    return count


def check_dilations():
    buckets = ((2, 3), (5, 7), (11, 13), (17, 19, 23, 29))
    modulus = prod(prod(bucket) for bucket in buckets)
    options = [list(combinations(bucket, len(bucket) // 2)) for bucket in buckets]
    family = {prod(prod(f) for f in row) for row in product(*options)}
    assert len(family) == 48
    lines = {}
    targets = swaps = 0
    for q in family:
        for j, n, k in product(range(-11, 12), range(-16, 17), range(3)):
            if gcd(j, n, k) != 1:
                continue
            if gcd(n, q) == gcd(j, modulus // q) == 1:
                primitive = (q * j, n, q * k)
                assert gcd(*primitive) == 1
                ray = max(primitive, tuple(-x for x in primitive))
                assert lines.setdefault(ray, q) == q
                targets += 1
            for bucket in buckets:
                for p in bucket:
                    if q % p or n % p:
                        continue
                    others = [r for r in bucket if q % r]
                    assert 2 * len(others) >= len(bucket)
                    for r in others:
                        q1 = q // p * r
                        n1 = n // p * r
                        assert q1 in family and q1 != q
                        assert q1 * n == q * n1 and q < 2 * q1 and q1 < 2 * q
                        swaps += 1
    return targets, swaps


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions.")
    print("scaled shears", check_shears())
    print("conditional row cuts", check_cuts())
    t, s = check_dilations()
    print("retained targets", t)
    print("prime exchanges", s)
