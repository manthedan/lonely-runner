"""Arithmetic tests for the overlap, polynomial layers and divisor cuts."""

from itertools import product
from math import gcd, lcm


def factors(a):
    out = {}
    p = 2
    while a > 1:
        if a % p == 0:
            d = 1
            while a % p == 0:
                a //= p
                d *= p
            out[p] = d
        p += 1
    return out


def gap_check():
    n = fail = 0
    for G in (1, 2, 6, 12, 30, 72, 90, 180, 360, 840, 1001, 2310, 2520, 30030):
        for Y in (1, 2, 3, 4, 5, 6, 8, 10, 12):
            L = lcm(*range(1, Y + 1))
            Q = G // gcd(G, L)
            for v in range(1, 240):
                b = G // gcd(G, v)
                q = Q // gcd(Q, v)
                P = max(factors(b).values(), default=1)
                assert q == b // gcd(b, L)
                assert (P <= Y) == (q == 1)
                assert P <= Y * q
                fail += q > 1
                n += 1
    print("Denominator cuts and failed divisibility tests:", n, fail)


def overlap_check():
    pairs = hits = forced = 0
    for G in (6, 12, 24, 30, 60, 120, 210):
        for v, w in product(range(1, 110), repeat=2):
            b = G // gcd(G, v)
            a = v // gcd(G, v)
            d = G // gcd(G, w)
            c = w // gcd(G, w)
            if b * b > d or d <= 1:
                continue
            pairs += 1
            for k in range(gcd(v, w)):
                nv = v * k // gcd(v, w)
                nw = w * k // gcd(v, w)
                assert a // gcd(a, nv) == c // gcd(c, nw)
                assert gcd(nw, c) * a >= c
                if w**4 * d >= v**4:
                    assert gcd(nw, c) ** 4 >= d
                    forced += 1
                hits += 1
    print("Separated label pairs, shared centers and gcd bounds:", pairs, hits, forced)


def layer_check():
    tuples = roots = ratios = tests = 0
    for L, M, Q in product((2, 5, 9), (4, 10, 16), (2, 3, 6, 10, 12)):
        # Freeze the first side and use a quadratic polynomial on the other.
        # Multiples of Q are selected after extracting the layer content.
        for i in range(1, L + 1):
            coeffs = [6 * (i + 1), 2 * i * i - 2, 3 * i + 3]
            g = gcd(*coeffs)
            J = lcm(Q, g)
            data = []
            for j in range(1, M + 1):
                v = sum(c * j**a for a, c in enumerate(coeffs))
                data.append(v // g)
                tuples += 1
                if v % Q:
                    continue
                a = v // J
                assert v % J == 0 and (v // g) % a == 0
                for w in range(1, 64):
                    if w % Q == 0:
                        continue
                    b = w // gcd(J, w)
                    q = J // gcd(J, w)
                    r = v // gcd(v, w)
                    s = w // gcd(v, w)
                    assert r == q * (a // gcd(a, b))
                    assert r % (Q // gcd(Q, w)) == 0
                    ratios += 1
                    for k in range(gcd(v, w)):
                        nv, nw = r * k, s * k
                        assert gcd(nv, a) % (r // q) == 0
                        assert nw % s == 0 and w % s == 0
                        tests += 1
            for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
                zeros = sum(x % p == 0 for x in data)
                assert zeros * p <= 2 * (M + p)
                roots += 1
    print(
        "Layer tuples, zero tests, ratio identities and shared numerators:",
        tuples,
        roots,
        ratios,
        tests,
    )


if __name__ == "__main__":
    gap_check()
    overlap_check()
    layer_check()
