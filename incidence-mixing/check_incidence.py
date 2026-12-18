"""Checks for the simultaneous congruences, density argument and block exponents."""

from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from random import Random


def p_part(n, p):
    assert n != 0
    a = 1
    while n % p == 0:
        n //= p
        a *= p
    return a


def test_lifts():
    rng = Random(27091)
    cases = common = shifts = 0
    for p in (2, 3, 5, 7, 11):
        for _ in range(1200):
            m = p - 1
            g = p ** rng.randrange(3) * rng.randint(1, 8)
            a = rng.choice([r for r in range(-15, 16) if r % p])
            v = g * a
            w = p ** rng.randrange(3) * rng.randint(1, 25)
            n, b = rng.randint(-1000, 1000), rng.randint(-1000, 1000)
            d = (v * b - w * n) // gcd(v, w)
            if not d:
                continue
            h = p_part(gcd(g, w), p)
            assert h == p_part(gcd(v, w), p)
            # A one-dimensional contribution of the horizontal vector j=(a,0).
            if gcd(n, a) > 1:
                continue
            competitors = [rng.randint(1, w) for _ in range(4)]

            def win(t, w=w, competitors=competitors, p=p):
                r = gcd(t, w)
                r //= p_part(r, p)
                return all(x >= w or x % (w // r) for x in competitors)

            tot = 0
            for s in range(h):
                n0 = n - s * m * (v // h)
                b0 = b - s * m * (w // h)
                assert (n0 - n) % m == 0 and gcd(n0, a) == 1
                assert win(b0) == win(b)
                count = 0
                for k in range(p):
                    r = n0 - k * m * v
                    t = b0 - k * m * w
                    if r % p or t % p:
                        continue
                    count += 1
                    assert gcd(r // p, a) == 1
                    assert win(t // p) == win(b)
                    assert (r // p) % m == n % m
                    assert p * (v * (t // p) - w * (r // p)) == d * gcd(v, w)
                tot += count
                shifts += 1
            assert tot == h * (d % p == 0)
            cases += 1
            common += int(h > 1)
    assert common > 100
    print(
        "Verified",
        cases,
        "prime lifts including",
        common,
        "common powers and",
        shifts,
        "translations",
    )


def test_windows():
    checks = 0
    for d in (2, 3, 4):
        for den in range(2, 8):
            for num in range(den + 1, den + 4):
                step = F(num, den)
                z = step ** (-d)
                L = int(1 / z)
                for K in (F(1, 2), F(1), F(3, 2)):
                    if K >= step:
                        continue
                    R = (step - K) / (2 * L)
                    assert (K + L * R) ** d < L + 1
                    coords = [R, *([F(0)] * (d - 1))]
                    for v in product((-1, 0, 1), repeat=d):
                        if not any(v):
                            continue
                        # The minimum norm in the segment occurs at one endpoint
                        # for nonzero first coordinate and at zero otherwise.
                        for c in (-L, 0, L):
                            vector = [c * x + n * step for n, x in zip(v, coords)]
                            assert sum(y * y for y in vector) > K * K
                            checks += 1
    print("Checked", checks, "lattice window exclusions")


def test_totient():
    n = 500
    phi = [0] + [sum(gcd(j, i) == 1 for j in range(i)) for i in range(1, n + 1)]
    for a in range(1, n + 1):
        primes = [p for p in range(2, a + 1) if a % p == 0 and phi[p] == p - 1]
        expanded = sum(
            F(1, phi[prod(p for p, b in zip(primes, bits) if b)])
            for bits in product((0, 1), repeat=len(primes))
        )
        assert expanded == F(a, phi[a])
    print("Checked", n, "totient expansions")


def test_exponents():
    for D in range(2, 1001):
        s = 2 * (D + 2)
        r = F(1, 2 * s)
        assert F(1, 2) / s + 1 - F(1, s) == 1 - r
        exponent = (1 - F(1, s)) * (-2) + F(D - 1, 2 * s)
        assert exponent == -2 + F(D + 3, 2 * s)
        assert 1 + exponent + F(1, 2) - r == -F(1, 4)
    print("Verified 999 block exponents")


if __name__ == "__main__":
    test_lifts()
    test_windows()
    test_totient()
    test_exponents()
