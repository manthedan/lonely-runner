"""Exact tests of shifted denominator elections and the overlap estimate."""

from fractions import Fraction as F
from math import gcd, lcm


def val(n, p):
    assert n > 0
    t = 0
    while n % p == 0:
        t += 1
        n //= p
    return t


def read_denominator(h, n, delta, cut):
    g = gcd(h, n)
    a = n // g % (6**cut)
    d = h // g
    new = d
    for p in (2, 3):
        l = val(d, p)
        r = val(delta.denominator, p)
        exponent = max(l, r)
        if l == r and l > 0:
            candidate = a + d * delta
            assert candidate.denominator % p
            residue = candidate.numerator
            if l > cut and residue % (p**cut) == 0:
                return None
            depth = min(l, cut) if residue == 0 else min(val(abs(residue), p), l, cut)
            exponent = l - depth
        new = new // (p**l) * p**exponent
    return new


checked = discarded = 0
for q in (1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 27, 36, 48, 72, 81):
    for a in range(q):
        if gcd(a, q) != 1:
            continue
        delta = F(a, q)
        for h in range(1, 29):
            for cut in (1, 2):
                missed = 0
                for n in range(h):
                    den = read_denominator(h, n, delta, cut)
                    checked += 1
                    assert den == read_denominator(h, n + h, delta - 1, cut)
                    if den is None:
                        discarded += 1
                        missed += 1
                    else:
                        assert den == (F(n, h) + delta).denominator
                assert F(missed, h) <= F(1, 2**cut) + F(1, 3**cut)
print("denominator decisions", checked, "loss", discarded)


def election(units):
    rows = (
        (0, (1, 4, 6, 8, 9, 10)),
        (F(1, 8), (2, 4, 5, 9)),
        (F(5, 18), (1, 3, 4, 6, 9)),
    )
    leaders = {}
    for i, (s, labels) in enumerate(rows):
        for h in labels:
            for n in range(h):
                center = (s * units + F(n, h)) % 1
                leaders[center] = min(leaders.get(center, (100, 0)), (h, i))
    return leaders


original = election(1)
modulus = lcm(*(x.denominator for x in original))
rotations = 0
for k in range(modulus):
    if gcd(k, modulus) == 1:
        assert election(k) == {(k * x) % 1: y for x, y in original.items()}
        rotations += 1
print("rotation tests", rotations, "centers", len(original))


def positive_overlap(a, b, t):
    return max(0, min(a, t + b) - max(-a, t - b))


pairs = 0
for d in (1, 2, 3, 4, 6, 8, 9, 12, 18, 24, 27, 36):
    units = [i for i in range(d) if gcd(i, d) == 1]
    for v in range(1, 10):
        for w in range(1, 10):
            h = lcm(v, w, d)
            for N in (7, 23):
                # Integer distances in units 1/(N*h).
                interval_sum = 0
                for k in units:
                    shift = k * (h // d)
                    for n in range(v):
                        for m in range(w):
                            r = (shift + n * (h // v) - m * (h // w)) % h
                            if r:
                                interval_sum += positive_overlap(
                                    h // v, h // w, N * min(r, h - r)
                                )
                assert F(interval_sum, N * h * len(units)) <= F(
                    4 * d, N * N * len(units)
                )
                pairs += 1
print("overlap bounds", pairs)
