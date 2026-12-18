"""Exact finite illustrations for sparse rational projections and multiplier cuts."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run Python with assertions enabled.")


@lru_cache(None)
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@lru_cache(None)
def units(n):
    return tuple(a for a in range(n) if gcd(a, n) == 1)


@lru_cache(None)
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d != n)


def check_overlap():
    # Each nonzero difference mod 1 occurs at most gcd(r,s) times.
    tests = 0
    overlaps = 0
    for r in range(1, 57):
        for s in range(1, 57):
            period = lcm(r, s)
            a, b = period // r, period // s
            differences = Counter(
                (x * a - y * b) % period for x in units(r) for y in units(s)
            )
            assert differences.pop(0, 0) == (len(units(r)) if r == s else 0)
            assert all(v <= gcd(r, s) for v in differences.values())
            for den in (9, 29, 110, 471, 1830):
                pairs = sum(
                    v
                    for t, v in differences.items()
                    if den * min(t, period - t) <= period
                )
                assert den * pairs <= 2 * r * s
                tests += 1
                overlaps += pairs
    print("Reduced-fraction overlap tests", tests, "close ordered pairs", overlaps)


def exact_projection(z):
    # Restrict to units, then apply each prime's last-digit subtraction.
    n = len(z)
    v = [Fraction(x if gcd(i, n) == 1 else 0) for i, x in enumerate(z)]
    for p in divisors(n):
        if len(divisors(p)) != 2:
            continue
        h = n // p
        for i in range(h):
            group = tuple(j for j in range(i, n, h) if gcd(j, n) == 1)
            if group:
                average = sum(v[j] for j in group) / len(group)
                for j in group:
                    v[j] -= average
    return v


def additive_energy(z):
    # Exact additive Fourier energy over reduced numerators by Ramanujan sums.
    n = len(z)
    kernel = [sum(d * mobius(n // d) for d in divisors(gcd(i, n))) for i in range(n)]
    return sum(
        x * y * kernel[(i - j) % n] for i, x in enumerate(z) for j, y in enumerate(z)
    )


def check_projection():
    tests = 0
    strict = 0
    for n in range(1, 37):
        for c in range(7):
            weights = [((i + 11) ** (c + 1) + 2 * i) % 29 - 14 for i in range(n)]
            proj = exact_projection(weights)
            assert exact_projection(proj) == proj
            assert sum(u * (v - u) for u, v in zip(proj, weights)) == 0
            norm = n * sum(x * x for x in proj)
            assert additive_energy(proj) == norm
            rhs = additive_energy(weights)
            assert norm <= rhs
            strict += norm < rhs
            tests += 1
    assert 0 < strict < tests
    print("Conductor projection tests", tests, "strict norm bounds", strict)


def check_cut():
    tests = 0
    lifts = 0
    for q in range(1, 91):
        for m in range(1, 128):
            count = Counter()
            for g in divisors(q):
                for e in divisors(q // g):
                    if m % (g * e) == 0:
                        count[g.bit_length()] += mobius(e)
            assert all(
                v == (m_key == gcd(q, m).bit_length()) for m_key, v in count.items()
            )
            assert sum(count.values()) == 1
            tests += 1
        for d in divisors(q):
            for k in divisors(q // d):
                for r in divisors(q // (d * k)):
                    # d is D in the proof and d0 is the remaining modulus factor.
                    d0 = q // (d * k * r)
                    images = Counter(c % r for c in units(q))
                    assert set(images) == set(units(r))
                    assert max(images.values()) <= k * (d * d0)
                    assert len(set(images.values())) == 1
                    # After passing from theta to d theta, each original
                    # lifting count carries the Jacobian 1/d.
                    reduced = Counter(c % r for c in units(q // d))
                    assert all(Fraction(v, d) <= reduced[a] for a, v in images.items())
                    lifts += 1
    print("Multiplier restriction tests", tests, "conductor lifts", lifts)


check_overlap()
check_projection()
check_cut()
