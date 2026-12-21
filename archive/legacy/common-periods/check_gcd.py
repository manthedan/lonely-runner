"""Check identities used in the transferred GCD-graph argument."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, lcm
from random import Random

counter = Counter()
rng = Random(33762922)


@lru_cache(None)
def divs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def t3(n):
    return sum(len(divs(d)) for d in divs(n))


def mask(v, n, V):
    return not any(n * w % v == 0 for w in V if w < v)


def cap(v, U):
    d = v
    for p in range(U + 1, v + 1):
        if len(divs(p)) == 2:
            while d % p == 0:
                d //= p
    return d


def msk(v, m, V, U):
    return mask(v, gcd(m, cap(v, U)), V)


def test_det():
    for trial in range(500):
        V = sorted(rng.sample(range(1, 51), rng.randrange(2, 30)))
        v, w = rng.sample(V, 2)
        g = gcd(v, w)
        a, b = v // g, w // g
        l = g * a * b
        U = rng.randrange(2, 14)
        b0 = lcm(cap(v, U), cap(w, U))
        prob1 = sum(msk(v, m, V, U) for m in range(v))
        prob2 = sum(msk(w, n, V, U) for n in range(w))
        det = Counter(
            (a * n - b * m) % l
            for m in range(v)
            if msk(v, m, V, U)
            for n in range(w)
            if msk(w, n, V, U)
        )
        assert sum(det.values()) == prob1 * prob2
        for m in range(v):
            assert not mask(v, m, V) or msk(v, m, V, U)
        for k in range(l):
            assert det[k] == det[gcd(k, b0) % l]
            counter["determinants"] += 1
        assert sum(det[k] for k in range(b0)) * l == b0 * prob1 * prob2
        c = {}
        for d in divs(b0):
            c[d] = det[d % l] - sum(c[e] for e in divs(d) if e != d)
            assert abs(c[d]) <= g * len(divs(d))
        for z in divs(b0):
            diff = det[z % l] - sum(c[d] for d in divs(z) if d <= U)
            assert abs(diff) <= 2 * g * sum(t3(e) for e in divs(z) if U < e <= U**2)
            for d in divs(z):
                if d <= U < z:
                    assert any(e % d == 0 and U < e <= U**2 for e in divs(z))
            counter["truncations"] += 1


def test_gcd_graph():
    for _ in range(30000):
        z1 = z2 = v = w = 1
        for p in (2, 3, 5, 7, 11, 13):
            i, j = rng.randrange(3), rng.randrange(3)
            if rng.randrange(3) == 0:
                ip, jp = i, j
            else:
                j = i
                ei, ej = rng.choice(((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)))
                ip, jp = max(0, i + ei), max(0, j + ej)
            z1 *= p**i
            z2 *= p**j
            v *= p**ip
            w *= p**jp
        a, b = F(v, z1), F(w, z2)
        r, s = a.numerator, a.denominator
        u, t = b.numerator, b.denominator
        Z = lcm(z1, z2)
        assert s <= z1 and t <= z2
        assert lcm(v, w) == Z * r * u
        assert F(v * w, gcd(v, w) ** 2) == r * s * u * t * F(Z * Z, z1 * z2)
        counter["graph_edges"] += 1


def test_scales():
    nu = F(2001, 1000)
    xi = F(7999, 8000)
    kappa = F(1, 1000)
    assert (2 * nu - 2) * xi > nu
    assert 2 + 3 * nu < 9
    assert 3 * nu + 72000 * xi < 72008
    assert (72010 + 72008) * F(1, 10**10) < F(1, 1000)
    assert nu * (1 + kappa) - 2 < F(31, 10000) < F(4, 1000)
    assert nu * (1 + kappa) + 32 * xi < 35
    assert F(36, 16000) < F(1, 100)
    assert F(1, 6) - F(1, 32) > F(1, 8)
    assert F(1, 16) - F(1, 1000) > F(1, 20)
    for e in range(1000):
        assert (e + 1) ** 2 * 6 <= (e + 1) * (e + 2) * (e + 3)
        counter["prime powers"] += 1


if __name__ == "__main__":
    test_det()
    test_gcd_graph()
    test_scales()
    print("All translated gcd checks passed.")
    for label, n in sorted(counter.items()):
        print(label, n)
