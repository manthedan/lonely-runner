"""Exact checks of prime transfer, row variables and exponents."""

from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from random import Random


def elected(speeds, v, n):
    return all(n * u % v for u in speeds if u < v)


def check_transfer():
    rng = Random(1710)
    tests = 0
    hits = 0
    for p in (2, 3, 5, 7, 11, 13):
        for _ in range(3200):
            m, w, v, b = (rng.randrange(1, 42) for _ in range(4))
            if m * w * v % p == 0:
                continue
            ap, np, lp = (rng.randrange(-500, 501) for _ in range(3))
            lp *= m
            candidates = [
                j
                for j in range(0, m * p, m)
                if (lp + j * v) % p == 0 and (np + j * w) % p == 0
            ]
            assert len(candidates) == int((np * v - lp * w) % p == 0)
            tests += 1
            if not candidates:
                continue
            hits += 1
            (j,) = candidates
            a, n, l = ap + j * b, (np + j * w) // p, (lp + j * v) // p
            assert l % m == 0
            assert gcd(w, np) == gcd(w, n)
            assert gcd(b, ap) == gcd(b, a)
            assert p * F(a, p * b) - j == F(ap, b)
            assert p * F(n, w) - j == F(np, w)
            assert p * F(l, v) - j == F(lp, v)
            assert (ap * w == np * b) == (a * w == n * p * b)
            u = F(rng.randrange(0, 113 * m), 113)
            t = (u + j) / p
            assert 0 <= t < m
            assert b * u - ap == p * b * t - a
            assert w * u - np == p * (w * t - n)
            assert v * u - lp == p * (v * t - l)

    assert tests > 8000 and hits > 1200
    print("inverse tests", tests, "compatible lifts", hits)


def check_elections():
    primes = (3, 5, 7)
    bases = [b for b in range(1, 40) if all(b % p for p in primes)]
    full = [b * p for b, p in product(bases, primes)]
    assert len(full) == len(set(full))
    counted = lost = 0
    for b, p in product(bases, primes):
        for n in range(b * p):
            original = elected(full, b * p, n)
            base = elected(bases, b, n)
            assert original <= base
            if base and not original:
                assert n % p == 0
                lost += 1
            counted += 1
    assert lost > 0
    print("election tests", counted, "losses", lost)


def check_rows():
    rng = Random(151)
    primes = (2, 3, 5)
    period = prod(primes)
    tests = pairs = 0
    for _ in range(16):
        # Synthetic ordinary marker columns with arbitrary repeated residues.
        columns = [(rng.randrange(1, 12), rng.randrange(11)) for _ in range(14)]
        signs = {p: rng.choice((-1, 1)) for p in primes}

        def vectors(w, columns=columns, signs=signs):
            out = []
            for n in range(period):
                row = []
                for v, l in columns:
                    val = 0
                    for p in primes:
                        if v * w % p:
                            same = (v * n - w * l) % p == 0
                            val += signs[p] * (period // p) ** 2 * (p * same - 1)
                    row.append(val)
                out.append(tuple(row))
            for seq in zip(*out):
                assert sum(seq) == 0
            return out

        w, u = (rng.randrange(1, 8) for _ in range(2))
        xs = vectors(w)
        ys = vectors(u)
        tests += len(columns) * 2
        for x in xs:
            dots = [sum(a * b for a, b in zip(x, y)) for y in ys]
            assert sum(dots) == 0
            # Conditional variance from independent choices of the second hit.
            variance = 0
            for p in primes:
                if u % p == 0:
                    continue
                sums = [0] * p
                for (v, l), a in zip(columns, x):
                    if v % p:
                        sums[l * pow(v, -1, p) % p] += a
                variance += (period // p) ** 4 * (
                    p * sum(a * a for a in sums) - sum(sums) ** 2
                )
            assert sum(t * t for t in dots) == period * variance
            pairs += len(ys)
    print("centered rows", tests, "conditional inner products", pairs)


def check_bounds():
    count = 0
    for i in range(1, 100):
        epsilon = F(i, 300)
        tau = epsilon / 100
        for k in (F(2, 3) + epsilon, F(1)):
            # k represents the exponent of the family size.
            assert k / 2 >= 3 * tau
            assert F(1, 2) + 5 * tau - 3 * k / 4 < -tau
            assert 4 * tau < 6 * tau
            count += 1
    print("exponent comparisons", count)


if __name__ == "__main__":
    check_transfer()
    check_elections()
    check_rows()
    check_bounds()
