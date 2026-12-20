"""Finite checks for moving-band counts and factor recovery."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod


def factor(n):
    out = Counter()
    d = 2
    while d * d <= n:
        while n % d == 0:
            n //= d
            out[d] += 1
        d += 1
    if n > 1:
        out[n] += 1
    return out


def select(n, start, end):
    return prod(p**a for p, a in factor(n).items() if start < p <= end)


def divisor_list(F):
    result = [1]
    for p, a in F.items():
        result = [x * p**j for x in result for j in range(a + 1)]
    return result


def count_identity():
    cap = 4096
    table = [factor(i) for i in range(1, cap + 1)]
    cases = elements = 0
    for y in (2, 3, 5, 11, 23, 47, 67):
        for k in range(1, 13):
            z = 2**k
            if z < y:
                continue
            left = Counter()
            right = Counter()
            for n in range(z // 2 + 1, z + 1):
                F = table[n - 1]
                if all(p > y for p in F):
                    left.update(F)
                    elements += 1
            for m in range(1, z + 1):
                if any(p <= y for p in table[m - 1]):
                    continue
                for p in range(y + 1, z // m + 1):
                    if table[p - 1] != Counter({p: 1}):
                        continue
                    n = p * m
                    while n <= z:
                        if n > z // 2:
                            right[p] += 1
                        n *= p
            assert right == left
            cases += 1
    print("rough bands, rough values", cases, elements)


def moments():
    tests = terms = 0
    for n in range(1, 601):
        for start, end in ((1, 7), (2, 11), (3, 5), (5, 47)):
            F = factor(select(n, start, end))
            ds = divisor_list(F)
            for a in (1, 2, 4, 8, 20, 40):
                total = 0
                for d in ds:
                    total += prod((i + 1) ** a - i**a for i in factor(d).values())
                    terms += 1
                assert total == len(ds) ** a
                tests += 1
    print("restricted divisor moments, terms", tests, terms)


def recovery():
    choices = wide = overlap = negative = shifts = 0
    # Cutoff at 3 and movable primes through 13.
    for E, M, r in product(
        (1, 5, 7, 25, 35, 121), (5, 7, 49, 77, 169, 221, 323, 1955), (5, 11, 13)
    ):
        rough = E * M * r
        n = rough * 72
        small = select(n, 0, 3)
        movable = divisor_list(factor(select(n, 3, 13)))
        candidates = set()
        for e, q in product(movable, repeat=2):
            if rough % (e * q) == 0 and e <= 121 and q in (5, 11, 13):
                candidates.add((e, rough // (e * q), q))
        assert small == 72 and n // small == rough
        assert (E, M, r) in candidates and len(candidates) <= len(movable) ** 2
        choices += len(candidates)
        wide += select(M, 3, 13) != M
        overlap += gcd(E, M * r) > 1
        for B, V, x in product((5, 11, 19, 35), (-17, -5, 7, 23), (16, 27, 31, 45, 49)):
            if gcd(B * V * M * r, x) > 1:
                continue
            for num in (-7, 3, 29):
                nx = B * V * num * pow(M * r, -1, x) % x
                err = Fraction(5, 37)
                time = (num + err) / x
                original = (nx + err * B * V / (M * r)) / x
                assert M * r * nx % x == B * V * num % x
                assert gcd(nx, x) == gcd(num, x)
                assert M * r * (x * original - nx) == B * V * (x * time - num)
                assert (M * r * original - B * V * time).denominator == 1
                shifts += 1
                negative += V < 0
    print(
        "candidate triples, outside factors, shared factors, lifts, negative",
        choices,
        wide,
        overlap,
        shifts,
        negative,
    )


def scales():
    k = Fraction(1, 10**6)
    assert 7 * k < Fraction(1, 14000)
    points = 0
    # Work in units of log R. Reserve delta/10 for small factors
    # and fixed constants in addition to the small part of d.
    for i in range(1, 40):
        d = Fraction(i, 40)
        for j in range(41):
            t = 1 + Fraction(j, 40)
            for a in (1, 3, 7):
                for ratio in ((d - 1) * t, a * t):
                    for residual in (-d / 10, d / 10):
                        for smooth in (0, d / 10):
                            u = t - smooth + ratio + residual
                            assert d / 2 <= u <= 2 * a + 3
                            points += 1
    print("scale endpoints", points)


if __name__ == "__main__":
    count_identity()
    moments()
    recovery()
    scales()
