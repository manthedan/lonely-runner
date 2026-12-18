"""Exact finite tests for moving affine clocks and the marked first moment."""

from fractions import Fraction as Q
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def election(labels, v, n):
    return all((n * w) % v for w in labels if w < v)


def clocks():
    tests = nontrivial = blocked = 0
    h = 6
    b = 36
    lists = (
        (1, 2, 3, 4, 6, 8, 12, 16, 18, 24),
        (2, 5, 7, 9, 11, 15, 21, 36),
        (1, 5, 7, 13, 18, 24, 27, 48, 54, 81),
    )
    for labels, shift, j in product(
        lists, [Q(1, 8), Q(-5, 12), Q(5, 27), Q(1, 2), Q(0)], (1, 2, 5)
    ):
        tested = [w for w in labels if (h * w * shift).denominator == 1]
        numerators = {w: int(h * w * shift) for w in tested}
        for a in (5, 6, 7, 12, 18, 50, 108):
            for l in range(-a, 3 * a):
                d = gcd(a, l)
                r = (l // d) % (h * b)
                eligible = []
                direct = []
                for w in tested:
                    u = h * j * w
                    if (u * d) % a == 0:
                        scale = u * d // a
                        if (scale * r + numerators[w]) % h == 0:
                            eligible.append((w, scale))
                    n = w * (j * Q(l, a) + shift)
                    if n.denominator == 1:
                        direct.append((w, int(n)))
                assert [w for w, _ in eligible] == [w for w, _ in direct]
                tests += 1
                if not eligible:
                    continue
                w, scale = eligible[0]
                _, n = direct[0]
                residue = (scale * r + numerators[w]) // h % b
                assert n % b == residue
                if residue % 4 == 0 or residue % 9 == 0:
                    continue
                outside = w
                for p in (2, 3):
                    while outside % p == 0:
                        outside //= p
                common = gcd(outside, scale) * gcd(w // outside, residue)
                assert common == gcd(w, n)
                actual = next(
                    v for v in labels if (v * (j * Q(l, a) + shift)).denominator == 1
                )
                assert election(labels, w, common) == (actual == w)
                blocked += actual < w and actual not in tested
                nontrivial += 1
    assert blocked > 0
    print("eligibility comparisons", tests)
    print("retained winner comparisons", nontrivial)
    print("untested smaller winners", blocked)


def lifted():
    lifts = 0
    h = 6
    b = 36
    m = h * b
    p = 433
    assert (p - 1) % m == 0
    for shift, w, j in product(
        [Q(1, 8), Q(-5, 12), Q(5, 27)], (12, 24, 36, 72, 72 * p, 36 * p * p), (1, 2, 5)
    ):
        d = h * w * shift
        if d.denominator != 1:
            continue
        d = int(d)
        for n, s in product(range(-40, 41), (0, 1, 9, p - 1)):
            if n % 4 == 0 or n % 9 == 0:
                continue
            l = h * n - d
            image = p * l - s * m * h * j * w
            new = (image + d) // h
            assert image == h * new - d
            assert new % b == n % b
            assert gcd(w, new) == gcd(w, p * n)
            lifts += 1
    print("moving-shift lifts", lifts)


def incidence():
    checks = 0
    m = 13
    primes = (2, 3, 5, 7)
    modulus = 2 * 3 * 5 * 7
    harmonic = sum(Q(1, p) for p in primes)
    for speed in range(1, 101):
        expected_variance = sum(
            (Q(p - 1, p * p) for p in primes if speed % p == 0), Q(0)
        )
        values = []
        for n in range(modulus):
            total = Q(0)
            for p in primes:
                actual = sum((n + s * m * speed) % p == 0 for s in range(p))
                assert actual == (1 if speed % p else p * int(n % p == 0))
                total += Q(actual, p)
                checks += 1
            values.append(total)
        assert sum(values) / modulus == harmonic
        assert sum((v - harmonic) ** 2 for v in values) / modulus == expected_variance
        assert expected_variance <= harmonic
    print("column lift fractions", checks)
    print("joint discrepancy variances", 100)


if __name__ == "__main__":
    clocks()
    lifted()
    incidence()
