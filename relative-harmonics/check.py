"""Finite tests for the three height scales, using exact integer arithmetic."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm, prod


def valuation(n, p):
    s = 0
    while n % p == 0:
        s += 1
        n //= p
    return s


def direction(x, y, z):
    g = gcd(x, y, z)
    u = gcd(y, z) // g
    v = gcd(x, z) // g
    w = gcd(x, y) // g
    return g, u, v, w


def preparation():
    totals = Counter()
    # The scale dominates every ratio and has many irrelevant divisors.
    scale = prod(range(1, 2049))
    ratios = [(a, b) for a, b in product(range(1, 9), repeat=2) if gcd(a, b) == 1]
    xy = [scale * a // b for a, b in ratios]
    for i, j, k in combinations(range(len(xy)), 3):
        x, y, z = xy[i], xy[j], xy[k]
        den = [ratios[l][1] for l in (i, j, k)]
        R = scale // lcm(*den)
        xx, yy, zz = (v // R for v in (x, y, z))
        assert all(v % R == 0 for v in (x, y, z))
        assert max(xx, yy, zz) <= 8**4
        g, u, v, w = direction(xx, yy, zz)
        assert direction(x, y, z) == (R * g, u, v, w)
        for t in range(3):
            d = den[t]
            f = lcm(*(gcd(d, den[s]) for s in range(3) if s != t))
            assert (f * (u, v, w)[t]) % d == 0
            totals["menu"] += 1
            totals["excess"] += d > f
        # Opposite gcd conditions at both pairs determine all common powers.
        for a, b in product(range(1, 8), range(-6, 7)):
            if b == 0 or (a * xx + b * yy) % zz:
                continue
            c = -(a * xx + b * yy) // zz
            if c == 0 or gcd(a, b, c) > 1:
                continue

            # Verify divisibility in the reduced equations in every orientation.
            assert a % u == b % v == c % w == 0
            rows = (
                (xx, yy, zz, a, b, c, v, w),
                (yy, zz, xx, b, c, a, w, u),
                (zz, xx, yy, c, a, b, u, v),
            )
            for X, Y, Z, A, B, C, U, V in rows:
                m = gcd(X, Y)
                assert (A * (X // m) + B * (Y // m)) % (C // V) == 0
                d = gcd(B // U, X // gcd(X, Z)) * gcd(C // V, X // m)
                assert d % gcd(B, C) == 0
                totals["orders"] += 1
                totals["repeated"] += gcd(B, C) > 1
    return [totals[k] for k in ("menu", "excess", "orders", "repeated")]


def partitions():
    # Two moving vertices use two potentially different cost truncations.
    primes = (2, 3, 5)
    pairs = 0
    costs = 0
    active = 0
    for y, z in combinations(range(1, 17), 2):
        M = [tuple(valuation(v, p) for p in primes) for v in (y, z)]
        needed = prod(p ** abs(i - j) for p, i, j in zip(primes, *M))
        for lengths in product((1, 2, 4, 8), repeat=3):
            possible = prod(max(0, h - abs(i - j)) for i, j, h in zip(*M, lengths))
            if not possible:
                continue
            pairs += 1
            # Take the component of all nonnegative exponent triples in
            # these common cells.  The origin of each cell gives a minimum.
            for shifts in product(*(range(h) for h in lengths)):
                starts = [
                    h * ((e + s) // h) - s for e, h, s in zip(M[0], lengths, shifts)
                ]
                if any(not a <= e < a + h for a, e, h in zip(starts, M[1], lengths)):
                    continue
                possible -= 1
                floor = [max(0, a) for a in starts]
                for row in M:
                    loss = prod(p ** (e - f) for p, e, f in zip(primes, row, floor))

                    # Test (11) without logarithms.
                    charge = prod(
                        p ** min(h, e) for p, e, h in zip(primes, row, lengths) if h > 1
                    )
                    assert loss <= charge
                    costs += 1
            assert possible == 0
            if all(
                i == j or 2 * abs(i - j) <= h < 4 * abs(i - j)
                for i, j, h in zip(*M, lengths)
            ):
                charged = prod(
                    p**h for i, j, h, p in zip(*M, lengths, primes) if i != j
                )
                assert charged <= needed**4
                active += 1
    return pairs, costs, active


def endpoints():
    tests = 0
    nontrivial = 0
    zeros = 0
    bends = 0
    for x, y, z in product(range(1, 39), repeat=3):
        m = gcd(x, y)
        n = gcd(x, z)
        ell = gcd(x, y, z)
        extra = m // ell
        assert extra == (x // n) // gcd(x // n, x // m)
        for b, c in ((1, -1), (3, -5), (2, -4), (-6, 9), (4, 6)):
            if (b * y + c * z) % x:
                continue
            a = -(b * y + c * z) // x
            if a == 0:
                assert ((y // m) * extra) % (c // gcd(b, c)) == 0
                zeros += 1
            # Add an arbitrarily long linear piece.  It cancels before
            # listing divisors of the corrected determinant.
            T = 10**130 + 51
            f, g, h = (T * x + b, T * y - a, T * z)
            assert a * f + b * g + c * h == 0
            D = (x * g - y * f) // m
            assert D == c * z // m
            assert (extra * b * D) % c == 0
            nontrivial += extra > 1
            bends += (b * D) % c != 0
            tests += 1
    return tests, nontrivial, zeros, bends


def rows():
    D = 2**4 * 3**2 * 5 * 7
    tested = classes = covered = 0
    QN = 19
    U = 5
    for q in range(1, 12):
        for e in range(-8, 6):
            r = Fraction(2) ** e
            candidate = {
                b
                for b in range(2, 101)
                for j in range(1, U + 1)
                if D % b == 0
                and gcd(q * j, b) == 1
                and r <= Fraction(b, QN * q * j) < 2 * r
            }
            if not candidate:
                continue
            assert max(candidate) < 2 * U * min(candidate)
            tested += 1
            for pair in (1, 2, 3, 5, 7, 12):
                # Use a negative lift of the projected numerator.
                h = -2 * q - 1
                allowed = {b for b in candidate if gcd(b, pair) == 1}
                M = lcm(*allowed)
                base = sum(any(k % b == 0 for b in allowed) for k in range(M))
                counts = [0] * pair
                for k in range(pair * M):
                    if any((q * k + h) % b == 0 for b in allowed):
                        counts[k % pair] += 1
                assert counts == [base] * pair
                classes += pair
                covered += pair * base
    return tested, classes, covered


if __name__ == "__main__":
    for test in (preparation, partitions, endpoints, rows):
        print(test.__name__, *test())
