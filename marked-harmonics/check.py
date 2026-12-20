"""Exact checks for Marked harmonic triples."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd

assert __debug__


def divs(x):
    return [j for j in range(1, x + 1) if x % j == 0]


def mu(x):
    if x == 1:
        return 1
    p = divs(x)[1]
    return 0 if x % (p * p) == 0 else -mu(x // p)


def phi(x):
    return sum(gcd(x, i) == 1 for i in range(x))


def cutoffs():
    lifts = extra = inside = 0
    for e, q, v in product(range(1, 25), range(1, 37), range(1, 33)):
        r = q // gcd(q, e)
        assert (v % r == 0) == ((e * v) % q == 0)
        assert q <= e * r
        lifts += 1
        if v % r:
            continue
        # Integer toy threshold h M N^tau = t at the original label height.
        for t in range(1, 17):
            if r <= t:
                assert q <= e * t
                inside += 1
            elif q <= e * t:
                assert Q(1, r) < Q(1, t)
                extra += 1
    return lifts, inside, extra


def expansion():
    matched = main = frames = 0
    for d in [2, 3, 5, 6, 10, 15, 30]:
        assert sum(Q(mu(b), b * d) for b in divs(d)) == Q(phi(d), d * d)
        for v1, v2, v3 in product(range(1, 11), repeat=3):
            if gcd(d, v2 * v3) > 1:
                continue
            for b in divs(d):
                w = d * v1, b * v2, v3
                assert gcd(*w) == gcd(v1, v2, v3)
                assert sum(phi(q) for q in divs(gcd(*w))) == gcd(*w)
                main += 1
            left, right = Counter(), Counter()
            for m1, m2 in product(range(-12, 13), repeat=2):
                if m1 == 0 or m2 == 0 or m1 % d:
                    continue
                t = -(v1 * m1 + v2 * m2)
                if t % v3 or t == 0 or abs(t) > 12 * v3:
                    continue
                m3 = t // v3
                if gcd(m2, d) == 1:
                    left[m1, m2, m3] += 1
            for b in divs(d):
                s1, s2 = 12 // d, 12 // b
                for a, c in product(range(-s1, s1 + 1), range(-s2, s2 + 1)):
                    if a == 0 or c == 0:
                        continue
                    t = -(d * v1 * a + b * v2 * c)
                    if t % v3 or not t or abs(t) > 12 * v3:
                        continue
                    right[d * a, b * c, t // v3] += mu(b)
            assert left == right
            matched += len(left)
            frames += 1
    return frames, main, matched


def numerators():
    hits = relations = 0
    for q in range(1, 61):
        for a in range(-60, 61):

            def r(f, a=a):
                return sum(d * mu(f // d) for d in divs(gcd(f, a)))

            assert sum(r(j) for j in divs(q)) == q * (a % q == 0)
            assert abs(r(q)) <= gcd(a, q)
            hits += 1
    for q in range(1, 21):
        for g in divs(q):
            for m1, m2 in product(range(1, 15), repeat=2):
                f1, f2 = gcd(m1, q), gcd(m2, q)
                a1, a2 = f1 // gcd(f1, g), f2 // gcd(f2, g)
                assert q % (a1 * g) == q % (a2 * g) == 0
                F = gcd(m1, m2)
                assert F * (q // g) >= a1 * a2
                for x, y in product(range(1, 5), repeat=2):
                    B = x * m1 - y * m2
                    h = gcd(q, B)
                    g0 = gcd(h, g) // gcd(h, g, F)
                    assert (B // F) % g0 == 0
                    assert g <= g0 * (q // h) * gcd(g, F)
                    relations += 1
    return hits, relations


def margins():
    total = 0
    for b in range(300, 400):
        beta = Q(b, 1200)
        eps = min(Q(1, 120), Q(1, 3) - beta)
        beta0 = Q(1, 3) - eps / 2
        k = 2 + (3 - beta) * Q(3, 8)
        assert k < Q(3032, 1000)
        for c in [1, 2, 3, 5, 7]:
            assert k + c * beta <= 3 + c * beta0
            total += 1
        psi = (1 + 2 * beta) / 3
        assert 5 * beta0 - 1 < Q(2, 3)
        assert 7 * beta0 - 1 < Q(4, 3)
        assert 7 * beta0 - 2 + 2 * psi < Q(13, 9)
    return total


if __name__ == "__main__":
    for test in (cutoffs, expansion, numerators, margins):
        print(test.__name__, test())
