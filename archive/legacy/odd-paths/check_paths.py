"""Finite odd paths and primitive terminal planes. Run with assertions."""

from itertools import product
from math import gcd, lcm


def paths():
    counts = [0, 0, 0]
    modulus = 2111
    for start in (1, 31, 887, 2011):
        for a, b, c, d, e in product(range(2, 9), repeat=5):
            if gcd(c, b) > 1 or gcd(e, b * d) > 1:
                continue
            t = start
            numer = den = 1
            offset = 0
            rows = []
            ok = True
            for f, r in ((a, b), (c, d)):
                s = f * t % modulus
                v = pow(r, -1, modulus) * s % modulus
                J, Jr = f * t // modulus, r * v // modulus
                offset = f * offset + den * (J - Jr)
                numer *= f
                den *= r
                t = v
                assert numer * start - den * t == modulus * offset
                if gcd(numer, den, offset) > 1:
                    ok = False
                rows.append((t, numer, den))
            if not ok:
                continue
            s = e * t % modulus
            offset = e * offset + den * (e * t // modulus)
            numer *= e
            assert numer * start - den * s == modulus * offset
            assert gcd(numer, den, offset) == 1
            counts[0] += 1
            counts[1] += offset != 0
            for v, n, q in rows:
                assert gcd(q, numer // n) == 1
                assert (q * v - n * start) % modulus == 0
                assert ((numer // n) * v - (den // q) * s) % modulus == 0
                counts[2] += 1
    return counts


def planes():
    counts = [0, 0, 0, 0]
    small = [(a, q) for q in range(1, 17) for a in range(q) if gcd(a, q) == 1]
    for (a, q), (b, r) in product(small, repeat=2):
        delta = lcm(q, r)
        u, v = a * (delta // q), b * (delta // r)
        assert gcd(u, v, delta) == 1
        rows = []
        for A in range(1, 26):
            for D in range(1, 10):
                C, e = divmod(A * u - D * v, delta)
                if e:
                    continue
                assert D % (delta // q) == 0
                rows.append((A, D, C))
                counts[0] += 1
                counts[1] += q < delta
        if not rows:
            continue
        x, y, z = rows[0]
        for A, D, C in rows[1:]:
            m = x * D - y * A
            if not m:
                continue
            assert m % delta == 0
            assert delta * (z * D - y * C) == m * u
            assert delta * (A * z - x * C) == m * v
            counts[2] += 1
            counts[3] += abs(m) > delta
    return counts


if __name__ == "__main__":
    print("Odd paths, nonzero offsets and prefix recoveries", *paths())
    print("Plane rows, mixed denominators, rank two and nonprimitive", *planes())
