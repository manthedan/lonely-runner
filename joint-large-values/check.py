"""Exact finite diagnostics for the large-cluster estimate."""

from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def vp(n, p):
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def assignments():
    tests = retained = large = 0
    for q in range(1, 24):
        for a in range(q):
            if gcd(a, q) > 1:
                continue
            Y = 60
            L = 10
            for u in range(-2, 3):
                for v in range(Y // 2, Y + 1):
                    tests += 1
                    s = F(a, q) + F(u, Y * L)
                    x = v * s
                    n = round(x)
                    if abs(x - n) > F(1, L):
                        continue
                    if v % q == 0:
                        assert n * q == a * v
                        large += 1
                    else:
                        assert gcd(q, v) * L <= q * 3
                        retained += 1
    return tests, retained, large


def transported():
    incidences = shared = nontrivial = 0
    for p, r in product((2, 3, 5), (7, 11)):
        d = p * r
        for v in range(2, 80):
            if gcd(v, d) > 1:
                continue
            for nn in range(0, v, 3):
                t = F(nn, v) + F(1, 100 * d * v)
                k = int(d * t)
                s = d * t - k
                for m in range(1, 13):
                    j = int(m * s)
                    u = m * s - j
                    n = m * d * nn - (j + m * k) * v
                    assert abs(n - v * u) == F(m, 100)
                    c = gcd(n, v)
                    g = gcd(m, c)
                    q = m // g
                    x = v // c
                    y = n // c
                    assert gcd(x, q) == 1
                    assert (y + j * x) % q == 0
                    assert (-y * pow(x, -1, q)) % q == j % q
                    a = vp(m, p) + 1
                    assert a == vp(q, p) + 1
                    assert x % p and (y + (j + m * k) * x) % p**a == 0
                    choices = sum((n + b * v) % m == 0 for b in range(m))
                    assert choices == g
                    incidences += 1
                    shared += a > 1
                    nontrivial += g > 1
    return incidences, shared, nontrivial


def index_tests():
    moduli = predictions = nonunit = 0
    for l1, l2 in product(range(1, 10), repeat=2):
        if l1 % 3 == 0 or l2 % 2 == 0:
            continue
        # The extra prime of the first direction is 2, of the second 3.
        a = 2 ** (1 + vp(l1, 2))
        b = 3 ** (1 + vp(l2, 3))
        d = lcm(l1, l2)
        assert lcm(a, b, d) == 6 * d
        moduli += 1
        for prime in (2, 3, 5, 7):
            q = prime ** vp(6 * d, prime)
            if q == 1:
                continue
            # Test the local congruence lattice at all pairs of affine slopes
            # and a nonaffine direction at each modulus.
            e = prime ** vp(l1, prime)
            f = prime ** vp(l2, prime)
            z = prime ** vp(a * b, prime)
            for slope1, slope2, prediction in product(
                list(range(e)) + [None], list(range(f)) + [None], range(z)
            ):

                def line(x, y, slope, modulus):
                    if slope is None:
                        return x % modulus == 0
                    return (y + x * slope) % modulus == 0

                n = sum(
                    line(x, y, slope1, e)
                    and line(x, y, slope2, f)
                    and line(x, y, prediction, z)
                    for x, y in product(range(q), repeat=2)
                )
                assert n > 0 and q % n == 0
                predictions += 1
                nonunit += slope1 is None and e != 1 or slope2 is None and f != 1
    return moduli, predictions, nonunit


def exponent_tests():
    threshold = F(12, 5)
    beta_max = F(1, 10000)
    start = F(501, 1000)
    assert threshold * (1 + beta_max) < F(5, 2)
    assert (threshold + 1) / (threshold - 1) + (2 * threshold + 1) * beta_max < F(5, 2)
    assert (start + beta_max) / (start - beta_max) + 2 * start + beta_max < F(5, 2)
    assert 2 * (start - beta_max) > 1
    checked = 0
    for b in (10001, 11213, 13711, 15013, 16001):
        beta = F(1, b)
        eps = 21 * beta
        nu = F(5, 2) + eps
        for i in range(1, b):
            j = F(i, b)
            if 3 * j > nu - eps:
                continue
            if j < threshold * beta:
                k = int(1 / j) + 1
                m = int(1 / beta) + 1
                assert k * j > 1 and (k + 1) * j < nu
                assert m * j < nu and m * beta > 1
            else:
                k = 2 if j >= start else int(1 / (j - beta)) + 1
                assert k * (j - beta) > 1
                assert (k + 1) * j + k * beta < nu
            checked += 1
    return checked


if __name__ == "__main__":
    print("assignments", assignments())
    print("transport", transported())
    print("index", index_tests())
    print("exponents", exponent_tests())
