"""Exact checks for the threshold cubic proof."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, lcm


def odd():
    """Rational images, denominator factors and first-edge counts in (12)-(14)."""
    paths = unaligned = overlapping = repeats = 0
    for a, b, c in product(range(1, 7), repeat=3):
        for q in range(1, 14):
            first = Counter()
            for num in range(q):
                if gcd(num, q) != 1:
                    continue
                t = Fraction(num, q)
                i = int(a * t)
                y1 = a * t - i
                for j in range(b):
                    t1 = (y1 + j) / b
                    k = int(c * t1)
                    y = c * t1 - k
                    w = c * (i - j) + b * k
                    assert a * c * t - b * y == w
                    assert gcd(a * c, b, w) <= gcd(b, c) * gcd(a, b, i - j)
                    s, r = t1.denominator, y.denominator
                    e = lcm(q, r)
                    assert (a * s) % q == s % r == (b * q) % s == (c * r) % s == 0
                    assert gcd(a, q) % (e // gcd(e, s)) == 0
                    assert gcd(b, c) % (s // gcd(e, s)) == 0
                    assert b % (e // q) == 0
                    first[t1] += 1
                    paths += 1
                    unaligned += e != s
                    overlapping += gcd(b, c) > 1 and gcd(a, q) > 1
            for count in first.values():
                assert count <= gcd(a, q)
                repeats += count > 1
    return paths, unaligned, overlapping, repeats


def planes():
    """Project the lattice plane and check the two other minors with errors."""
    trials = negative = proper = 0
    for a, b, c, d in product(range(1, 9), repeat=4):
        det = a * d - b * c
        if not det:
            continue
        for h, k in product(range(-1, 2), repeat=2):
            # Rows (a,-b,h), (c,-d,k) annihilate (t0,y0,-1).
            t0 = Fraction(d * h - b * k, det)
            y0 = Fraction(c * h - a * k, det)
            assert a * t0 - b * y0 == h and c * t0 - d * y0 == k
            e = lcm(t0.denominator, y0.denominator)
            assert abs(det) % e == 0
            # Work at denominator 509 to include both signs and nonintegral centers.
            t = Fraction(round(t0 * 509), 509)
            y = Fraction(round(y0 * 509), 509)
            err1 = a * t - b * y - h
            err2 = c * t - d * y - k
            assert det * (t - t0) == d * err1 - b * err2
            assert det * (y - y0) == c * err1 - a * err2
            trials += 1
            negative += det < 0
            proper += e < abs(det)
    return trials, negative, proper


def lifts():
    """Build an integer-label lift with arbitrary gcd and signed carries."""
    count = shift = nonunit = incidences = 0
    for p, r in product(range(1, 12), repeat=2):
        g = gcd(p, r)
        p0, r0 = p // g, r // g
        shifts = {(p0 * i - r0 * j) % g: (i, j) for i, j in product(range(g), repeat=2)}
        assert len(shifts) == g
        for h in range(5):
            t = Fraction(h, 5)
            for j0 in range(r):
                # p*t-r*s=integer+1/997.
                s = ((p * t - j0 - Fraction(1, 997)) / r) % 1

                nu = round(p * t - r * s)
                assert p * t - r * s - nu == Fraction(1, 997)
                i, j = shifts[nu % g]
                carry = (nu - p0 * i + r0 * j) // g
                branch = (-pow(p0, -1, r0) * carry) % r0
                u = ((t - Fraction(i, g) + branch) / r0) % 1
                assert (r0 * u + Fraction(i, g) - t).denominator == 1
                assert (
                    p0 * u + Fraction(j, g) - s - Fraction(1, r * 997)
                ).denominator == 1
                for m in range(1, 5):
                    assert (m * r0 * u + m * Fraction(i, g) - m * t).denominator == 1
                    assert (
                        m * p0 * u + m * Fraction(j, g) - m * s - Fraction(m, r * 997)
                    ).denominator == 1
                    assert (g * m * t - r * m * u).denominator == 1
                    incidences += 1
                nonunit += g > 1
                shift += nu % g != 0
                count += 1
    return count, nonunit, shift, incidences


def energy_tests():
    """Discrete versions of the projection and common preimage square identities."""
    # Group of order Q, with labels acting as integer multiplications.
    systems = fibers = 0
    for Q in range(2, 11):
        divisors = [p for p in range(1, Q + 1) if Q % p == 0]
        for mask in range(1, 2**Q):
            A = {x for x in range(Q) if (mask >> x) & 1}
            for p in divisors:
                count = Counter((p * x) % Q for x in A)
                assert sum(k * k for k in count.values()) == sum(
                    (x + j * Q // p) % Q in A for x in A for j in range(p)
                )
                fibers += 1

            cells = [{t for t in range(Q) if (t * p) % Q in A} for p in divisors]
            assert sum(len(x & y) for x in cells for y in cells) == sum(
                sum(t in x for x in cells) ** 2 for t in range(Q)
            )
            systems += 1
    return systems, fibers


def mixed():
    """Check the powers in Lemma 3 by additive exponents, allowing both terms."""
    options = defaultdict(set)
    # D, D_i, K_i, W, X_i are entered as logarithms throughout.
    for d, w, k, x in product(range(8), range(1, 8), range(1, 9), range(1, 12)):
        if x <= w:
            continue
        for di in range(d + 1):
            for p in range(w - (d - di) + 1):
                for n in range(p + 1):
                    if di + n <= k or di + n - k > 2 * p - x:
                        continue
                    if n <= k + p - x:
                        mode = "first"
                    elif 3 * di + 6 * n <= 4 * k + 5 * p - 2 * x:
                        mode = "second"
                    else:
                        continue
                    options[d, w].add((k, x, n, mode))
    tested = principal = 0
    for (d, w), possible in options.items():
        for (k, x, m, i), (l0, y, n, j) in product(possible, repeat=2):
            delta = k + l0 + 4 * w - 2 * x - 2 * y
            if delta >= 0:
                continue
            ratio = 2 * (d + m + n - w) - k - l0
            assert 3 * ratio <= delta
            if "first" in {i, j}:
                assert ratio <= delta
                principal += 1
            tested += 1
    assert 0 < principal < tested
    return tested, principal


if __name__ == "__main__":
    assert __debug__
    print("odd", *odd())
    print("planes", *planes())
    print("lifts", *lifts())
    print("energy tests", *energy_tests())
    print("mixed", *mixed())
