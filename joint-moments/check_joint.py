"""Exact finite checks for conditional sparse pairs. Run with assertions enabled."""

from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random


def ppart(n, p):
    assert n
    h = 1
    while n % p == 0:
        n //= p
        h *= p
    return h


def elect(v, n, competitors, p=1):
    for u in competitors:
        if u >= v:
            continue
        q = v // gcd(v, u)
        if (p == 1 or q % p) and n % q == 0:
            return False
    return True


def lifts():
    rng = Random(399012)
    checked = common = translated = 0
    for p in (2, 3, 5, 7, 11):
        for _ in range(800):
            m = p - 1
            base = p ** rng.randrange(3)
            v, w = (base * rng.randrange(1, 44) for _ in range(2))
            n, t = (rng.randrange(-100, 101) for _ in range(2))
            g = gcd(v, w)
            d = (v * t - w * n) // g
            if not d or v == w:
                continue
            h = ppart(g, p)
            comps = [v, w] + [rng.randint(1, max(v, w)) for _ in range(3)]
            masks = [elect(a, b, comps, p) for a, b in ((v, n), (w, t))]
            copies = 0
            for s in range(h):
                n0 = n + s * m * (v // h)
                t0 = t + s * m * (w // h)
                translated += 1
                assert (v * t0 - w * n0) // g == d
                assert [elect(a, b, comps, p) for a, b in ((v, n0), (w, t0))] == masks
                for k in range(p):
                    x, y = n0 + k * m * v, t0 + k * m * w
                    if x % p or y % p:
                        continue
                    copies += 1
                    assert p * (v * (y // p) - w * (x // p)) == g * d
                    for a, b, c in ((v, n0, x // p), (w, t0, y // p)):
                        assert b % m == c % m
                        assert elect(a, b, comps, p) == elect(a, c, comps, p)
                        assert not elect(a, b, comps) or elect(a, c, comps)
            assert copies == h * int(d % p == 0)
            checked += 1
            common += h > 1
    print(
        checked,
        "simultaneous lifts,",
        common,
        "common prime powers,",
        translated,
        "translations",
    )


def shear():
    """Compare the moving sum with its inverse-character formula."""
    checks = both = 0
    for m, p in [(1, 43), (2, 43), (3, 43), (4, 41), (6, 43), (10, 41)]:
        assert (p - 1) % m == 0
        for a in range(-35, 36):
            if not a:
                continue
            q = abs(a)
            q1 = q
            while (d := gcd(q1, m)) > 1:
                q1 //= d
            q0 = q // q1
            if q1 == 1:
                continue
            for n in (-3, -1, 2):
                c = -(1 if a > 0 else -1) * n * p * pow(q0 * m, -1, q1) % q1
                assert gcd(c, q1) <= abs(n)
                constants = {}
                for b in range(-2 * q * m, 2 * q * m + 1):
                    if gcd(b, q) > 1:
                        continue
                    alpha = (-pow(b, -1, q)) % q
                    gamma = (1 + b * alpha) // a
                    assert a * gamma - b * alpha == 1
                    s1, s2 = alpha % m, gamma % m
                    ell = (alpha - s1) // m
                    assert (b * ell - (a * s2 - b * s1 - 1) // m) % q == 0
                    assert (m * ell + s1 + pow(b, -1, q1)) % q1 == 0
                    key = (s1, s2, b % (m * q0))
                    value = (
                        ell % q0,
                        (F(n * p * alpha, m * a) - F(c * pow(b, -1, q1), q1)) % 1,
                    )
                    assert constants.setdefault(key, value) == value
                    checks += 1
                    both += q0 > 1
    print(checks, "shear substitutions, including", both, "mixed moduli")


def frames():
    matrices = [
        (a, b, c, d)
        for a, b, c, d in product(range(-3, 4), repeat=4)
        if a * d - b * c == 1
    ]
    singular = 0
    for (a, b, c, d), (x, y, z, t) in product(matrices, repeat=2):
        A, B, C, D = a + x, b + y, c + z, d + t
        assert A * D - B * C == D * a - B * c - C * b + A * d
        singular += A * D == B * C and any((A, B, C, D))
    print(len(matrices) ** 2, "frame pairs,", singular, "nonzero singular sums")


def caps():
    checks = 0
    for n in range(2, 1601):
        a2 = n * (n - 1)
        for k in (1, 2, 4, 9, 30, n - 1, n):
            t = a2 * min(n - 2, k)
            assert a2 * k * (n > k + 1) <= t
            if n >= 3:
                assert F(t, n * (n - 1) * (n - 2)) <= F(k + 2, n)
        tail = sum(2 ** (2 * j // 5) for j in range(n.bit_length()) if n > 2**j + 1)
        assert a2 <= (2 * (1 + tail)) ** 5
        checks += 1
    assert 1 + F(1, 2) - 2 * F(5, 6) == -F(1, 6)
    print(checks, "integer cap and dyadic tail checks")


def displacement():
    cases = 0
    for a, b, c, x, y in product(range(8), repeat=5):
        if a + b + x >= 1 and a + c + y >= 1:
            assert b <= a + b - 1 + x + b * (c + y)
            cases += 1
    print(cases, "two-time inequalities")


if __name__ == "__main__":
    lifts()
    shear()
    frames()
    caps()
    displacement()
