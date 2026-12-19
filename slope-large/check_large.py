"""Exact finite tests for the sparse pair estimates. Python 3.9 or later."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Run without -O to enable the checks")


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def prime(n):
    return n > 1 and all(n % i for i in range(2, isqrt(n) + 1))


def factors(n):
    return [d for d in divisors(n) if prime(d)]


def valuation(n, p):
    assert n > 0
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


def root(n):
    """An exact n-th root of unity of order n over a small prime field."""
    mod = n + 1
    while not prime(mod):
        mod += n
    for w in range(1, mod):
        if pow(w, n, mod) == 1 and all(pow(w, n // p, mod) != 1 for p in factors(n)):
            return mod, w
    raise AssertionError("root missing")


def lift_checks():
    total = excluded = powers = 0
    for V in range(2, 37):
        mod, z = root(V)
        for gamma in divisors(V):
            C = V // gamma
            for p in factors(C):
                for k in range(1, valuation(C, p) + 1):
                    P = p**k
                    P1 = p ** ((k + 1) // 2)
                    Pstar = P * p ** valuation(gamma, p)
                    A = V // Pstar
                    for b in range(C):
                        if b % P == 0 or (p * b) % P == 0:
                            for i in divisors(b or C * P):
                                if b % P == 0:
                                    assert i % P1 == 0 or (b // i) % P1 == 0
                                assert (p * i) % P1 == 0 or (b // i) % P1 == 0
                        for y in range(A):
                            if gcd(y, A) != 1:
                                continue
                            original = sum(
                                pow(z, b * r * gamma, mod)
                                for r in range(y, V, A)
                                if gcd(r, V) == 1
                            )
                            expected = 0
                            if b % P == 0:
                                expected = Pstar * pow(z, b * y * gamma, mod)
                            if A % p and (p * b) % P == 0:
                                t = y * pow(p, -1, A) % A
                                expected -= (Pstar // p) * pow(
                                    z, p * b * t * gamma, mod
                                )
                                excluded += 1
                            assert (expected - original) % mod == 0
                            total += 1
                            powers += k > 1
    print(f"prime-power lifts {total}, subtraction {excluded}, k>1 {powers}")


def residual_checks():
    total = old = 0
    for V in range(2, 27):
        mod, z = root(V)
        for gamma in divisors(V):
            C = V // gamma
            for g in divisors(V):
                A = V // g
                beta = g // gcd(g, gamma)
                delta = gamma // gcd(g, gamma)
                assert A * beta == C * delta and gcd(beta, delta) == 1
                unit_scalar = (
                    prod(
                        (p - 1) * pow(p, -1, mod)
                        for p in factors(V)
                        if A % p and beta % p
                    )
                    % mod
                )
                for d in range(1, min(A, 4) + 1):
                    if gcd(d, A) != 1:
                        continue
                    for w in range(A):
                        if gcd(w, A) != 1:
                            continue
                        for b in range(C):
                            original = sum(
                                pow(z, gamma * b * r, mod)
                                for r in range(V)
                                if gcd(r, V) == 1 and (d * r - w) % A == 0
                            )
                            expected = 0
                            for ell in divisors(beta):
                                if gcd(ell, A) != 1 or prod(factors(ell)) != ell:
                                    continue
                                if (ell * delta * b) % beta:
                                    continue
                                j = ell * delta * b // beta * pow(ell * d, -1, A)
                                sign = (-1) ** len(factors(ell))
                                expected += sign * (g // ell) * pow(z, g * j * w, mod)
                            assert (unit_scalar * expected - original) % mod == 0
                            total += 1
                            old += g > beta
    print(f"residual checks {total}, shared content {old}")


def ray_checks():
    total = 0
    for k in range(1, 31):
        for d in range(1, 31):
            counts = Counter(i * u for i in range(1, k + 1) for u in range(1, d + 1))
            direct = sum(x * x for x in counts.values())
            via_gcd = sum(
                (d // max(i, j)) * (k // max(i, j))
                for i in range(1, k + 1)
                for j in range(1, k + 1)
                if gcd(i, j) == 1
            )
            assert direct == via_gcd
            total += direct
    print(f"positive ray collisions {total}")


def denominator_checks():
    fractions = {Fraction(a, b) for a in range(-4, 5) if a for b in range(1, 13)}
    total = nondeg = 0
    for a, b, c in product(fractions, repeat=3):
        d = -a - b - c
        if d not in fractions:
            continue
        total += 1
        f = [a, b, c, d]
        e = [q.denominator for q in f]
        parts = {}
        for p in factors(prod(e)):
            ranks = [valuation(x, p) for x in e]
            for level in range(1, max(ranks) + 1):
                I = tuple(i for i in range(4) if ranks[i] >= level)
                assert len(I) >= 2
                parts[I] = p * parts.get(I, 1)
        assert e == [prod(x for I, x in parts.items() if i in I) for i in range(4)]
        if -a in f:
            continue
        nondeg += 1
        for I, x in parts.items():
            if len(I) == 2:
                inside = sum(f[i] * x for i in I)
                outside = sum(f[i] for i in range(4) if i not in I)
                assert outside and -inside / outside == x
    print(f"four fractions {total}, nondegenerate {nondeg}")


if __name__ == "__main__":
    lift_checks()
    residual_checks()
    ray_checks()
    denominator_checks()
