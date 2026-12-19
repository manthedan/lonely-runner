"""Exact shared-sample, large-denominator and collision tests."""

from fractions import Fraction as F
from math import gcd


def dist(x):
    return min(x % 1, (-x) % 1)


tests = hits = 0
for d in (2, 3, 6, 12):
    for index in (1, 2, 5):
        q = F(index, d)
        for c in (F(0), F(1, 16), -F(5, 27), F(23, 72)):
            for beta in range(2 * d):
                b = beta % d
                subtract = (q * (beta + c)) % 1
                for j in range(17):
                    t = F(j, 17)
                    x = (t - b) / d
                    for h in range(1, 10):
                        direct = dist(h * (q * t - subtract))
                        lifted = dist(index * h * (x - (c / d) % 1))
                        assert direct == lifted
                        tests += 1
                        hits += direct <= F(1, 11)
print("quotient samples", tests, "ordinary hits", hits)

patterns = peers = 0
for d in (2, 3, 6, 12):
    for e in (1, 2, 3):
        for v in range(1, 11):
            for n in range(e * d * v):
                beta = d + v
                b = beta % d
                z = b + F(n, e * v)
                t = F(2, 19)
                x = (t - b) / d
                a = v * (beta - z)
                assert (e * a + n) % d == 0
                assert e * d * v * x - n == e * v * (t - z)
                g = gcd(n, e * v)
                den = e * v // g
                numerator = n // g % d
                for w in range(1, 11):
                    other = e * w * (beta - z)
                    valid = other.denominator == 1
                    assert valid == (e * w % den == 0)
                    if valid:
                        assert (other + e * w // den * numerator) % d == 0
                        peers += 1
                    patterns += 1
print("marked pattern tests", patterns, "shared incidences", peers)


def val(h, p):
    assert h > 0
    a = 0
    while h % p == 0:
        a += 1
        h //= p
    return a


readings = active = 0
products = (5 * 17, 5 * 19, 7 * 17, 7 * 19, 11 * 17, 11 * 19)
for p in (2, 3):
    max_gap = max(val(abs(q - r), p) for q in products for r in products if r != q)
    for k in range(1, 5):
        d = p ** (max_gap + k + 1)
        rows = (1, p**k, 5 * p ** (k - 1))
        for c in range(d):
            readings += 1
            seen = [q for q in products if any(h * (q * c - 1) % d == 0 for h in rows)]
            assert len(seen) <= 1
            active += bool(seen)
print("active gate tests", readings, "nonempty", active)

events = 0
for p in (2, 3, 5):
    for v in range(1, 65):
        for w in range(1, 65):
            gap = val(v, p) - val(w, p)
            if gap > 0:
                common = gcd(v, w)
                for n in range(common):
                    assert (n * (v // common)) % (p**gap) == 0
                    events += 1
print("separated-level shared hits", events)
