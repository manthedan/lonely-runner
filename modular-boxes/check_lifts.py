"""Exact finite checks for signed fractions over arbitrary moduli."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd


def fractions(modulus, p, q):
    return [
        Fraction(a, b)
        for a in range(-p, p + 1)
        for b in range(1, q + 1)
        if a and gcd(a, b) == gcd(a * b, modulus) == 1
    ]


def residue(r, modulus):
    return r.numerator * pow(r.denominator, -1, modulus) % modulus


def height(r):
    return max(abs(r.numerator), r.denominator)


def spacing():
    checked = other = 0
    for m in range(2, 80):
        lifts = defaultdict(list)
        for r in fractions(m, 22, 22):
            lifts[residue(r, m)].append(r)
        for group in lifts.values():
            group.sort(key=height)
            shortest = group[0]
            total = Fraction()
            for i, r in enumerate(group):
                t = height(r)
                assert (i + 1) * m <= 2 * m + 4 * t * t
                if i:
                    determinant = (
                        r.numerator * shortest.denominator
                        - shortest.numerator * r.denominator
                    )
                    assert determinant and determinant % m == 0
                    assert 2 * t * t >= m
                    total += Fraction(1, t)
                    assert total * m <= 32 * t
                    other += 1
            checked += 1
    return checked, other


def common_neighbors():
    checked = negative = nonminimal = 0
    for m in range(2, 35):
        for p, q in ((2, 5), (4, 3), (5, 5)):
            anchors = fractions(m, p, q)
            shortest = {}
            for r in fractions(m, p * q, p * q):
                x = residue(r, m)
                shortest[x] = min(shortest.get(x, p * q + 1), height(r))
            # By scaling all three positions we may test the common neighbor 1.
            for first, second in product(anchors, repeat=2):
                a, b = first.as_integer_ratio()
                c, d = second.as_integer_ratio()
                u, v = gcd(a, c), gcd(b, d)
                a0, c0, b0, d0 = a // u, c // u, b // v, d // v
                r = first / second
                assert gcd(a0 * d0, b0 * c0) == 1
                assert r == Fraction(a0 * d0, b0 * c0)
                cap_u = p // max(abs(a0), abs(c0))
                cap_v = q // max(b0, d0)
                assert u <= cap_u and v <= cap_v
                assert cap_u * cap_v * height(r) <= p * q
                x, y = residue(first, m), residue(second, m)
                assert x * b0 * v % m == a0 * u % m
                assert residue(r, m) == x * pow(y, -1, m) % m
                assert gcd(a0 * b0 * u * v, m) == 1
                nonminimal += height(r) > shortest[residue(r, m)]
                negative += r < 0
                checked += 1
    return checked, negative, nonminimal


def enlargement():
    checked = repeated = 0
    for a, b, y in product(range(1, 5), range(1, 5), (2, 3, 4)):
        for extra in (1, 2, 7):
            m = 2 * y * y * a * b + extra
            box = fractions(m, a, b)
            small = fractions(m, y, y)
            known = {}
            for z, w_over_z in product(box, small):
                lift = z * w_over_z
                w = residue(lift, m)
                if w in known:
                    assert known[w] == lift
                    repeated += 1
                known[w] = lift
                assert abs(lift.numerator) <= y * a
                assert lift.denominator <= y * b
                checked += 1
            short = {residue(r, m) for r in small}
            for w, lift in known.items():
                for z in box:
                    if w * pow(residue(z, m), -1, m) % m not in short:
                        continue
                    p, q = lift.as_integer_ratio()
                    c, d = z.as_integer_ratio()
                    assert height(lift / z) <= y
                    assert gcd(p * d, q * c) == gcd(p, c) * gcd(q, d)
    return checked, repeated


if __name__ == "__main__":
    print("Residue groups and unchosen lifts", *spacing())
    print("Two-anchor decompositions, negative, nonminimal", *common_neighbors())
    print("Products and repeated lifts under enlargement", *enlargement())
