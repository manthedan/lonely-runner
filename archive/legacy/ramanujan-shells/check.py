"""Finite exact checks for the Ramanujan transform, sieve and examples.

Uses only the standard library. These tests check identities in the proofs.
The asymptotic norm bounds are proved in the companion text.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import gcd, lcm, prod


@cache
def factors(n):
    assert n > 0
    ans = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            k = 0
            while n % p == 0:
                k += 1
                n //= p
            ans.append((p, k))
        p += 1
    if n > 1:
        ans.append((n, 1))
    return tuple(ans)


@cache
def phi(n):
    return prod((p - 1) * p ** (e - 1) for p, e in factors(n))


@cache
def mu(n):
    return prod(-1 if e == 1 else 0 for _, e in factors(n))


@cache
def divisors(n):
    ds = [1]
    for p, e in factors(n):
        ds = [d * p**k for d in ds for k in range(e + 1)]
    return tuple(sorted(ds))


@cache
def c(q, n):
    return sum(a * mu(q // a) for a in divisors(gcd(q, n)))


def divide_monic(a, b):
    """Polynomials over Z with coefficients from low to high order."""
    a = list(a)
    assert b[-1] == 1
    quo = [0] * max(0, len(a) - len(b) + 1)
    support = [(j, v) for j, v in enumerate(b) if v]
    for i in reversed(range(len(quo))):
        quo[i] = a[i + len(b) - 1]
        if not quo[i]:
            continue
        for j, val in support:
            a[i + j] -= val * quo[i]
    return quo, a[: len(b) - 1]


@cache
def cyclotomic(q):
    a = [-1] + [0] * (q - 1) + [1]
    for d in divisors(q):
        if d != q:
            a, rem = divide_monic(a, cyclotomic(d))
            assert not any(rem)
    return a


def check_characters():
    count = 0
    for q in range(1, 61):
        for n in range(101):
            a = [0] * q
            for j in range(q):
                if gcd(j, q) == 1:
                    a[j * n % q] += 1
            a[0] -= c(q, n)
            assert not any(divide_monic(a, cyclotomic(q))[1])
            count += 1
    return count


def check_orthogonality():
    count = 0
    for p in (2, 3, 5, 7, 11, 13):
        for i in range(6):
            for j in range(6):
                m = max(i, j)
                moment = sum(
                    F(p - 1, p ** (k + 1)) * c(p**i, p**k) * c(p**j, p**k)
                    for k in range(m)
                )
                moment += F(c(p**i, p**m) * c(p**j, p**m), p**m)
                assert moment == (phi(p**i) if i == j else 0)
                count += 1
    return count


def check_commutator():
    count = 0
    for n in range(1, 172):
        for q in range(1, 116):
            for p, _ in factors(n * q):
                i = dict(factors(n)).get(p, 0)
                j = dict(factors(q)).get(p, 0)
                raising = sum(c(q, n // p**k) for k in range(1, i + 1))
                lowering = sum(c(q // p**k, n) for k in range(1, j + 1))
                assert (i - j) * c(q, n) == raising + lowering
                for k in range(1, j + 1):
                    # Square of the coefficient after removing normalization.
                    d_squared = F(p - 1, p) if k == j else F(1)
                    assert F(phi(q), phi(q // p**k) * p**k) / d_squared == 1
                count += 1
    return count


def check_rough_expansion():
    count = 0
    for cutoff in (2, 3, 5, 7, 13):
        for n in range(1, 136):
            coefficients = lambda q, n=n: q * q - (q % 11) * n + (q % 7) * n * n
            direct = sum(c(q, n) * coefficients(q) for q in range(1, 127))
            b = defaultdict(int)
            for q in range(1, 127):
                t = prod(p**e for p, e in factors(q) if p > cutoff)
                d = q // t
                for a in divisors(t):
                    b[a, d] += mu(t // a) * coefficients(q)
            expanded = sum(
                a * z * c(d, n // a) for (a, d), z in b.items() if n % a == 0
            )
            assert expanded == direct
            count += 1
    return count


def check_sieve():
    count = 0
    for Y in range(2, 42):
        G = sum(F(mu(m) ** 2, phi(m)) for m in range(1, Y + 1))
        y = {m: F(mu(m), phi(m)) / G for m in range(1, Y + 1)}
        lam = {
            d: d * sum(mu(m // d) * y[m] for m in range(d, Y + 1, d))
            for d in range(1, Y + 1)
        }
        assert lam[1] == 1
        assert all(abs(x) <= d for d, x in lam.items())
        assert all(sum(lam[d] / d for d in range(m, Y + 1, m)) == y[m] for m in y)
        assert (
            sum(x * z / lcm(d, e) for d, x in lam.items() for e, z in lam.items())
            == 1 / G
        )
        for n in range(1, 128):
            majorant = sum(lam.get(d, 0) for d in divisors(n)) ** 2
            assert majorant >= int(all(p > Y for p, _ in factors(n)))
            count += 1
    return count


def check_large_row():
    count = 0
    for Y, ps in ((5, (7, 11, 13, 17)), (11, (13, 17, 19, 23, 29))):
        h = prod(ps)
        for k in (1, 2, 3):
            Q = h // Y ** (k - 1)
            z = {}
            lower = F(0)
            for primes in combinations(ps, k):
                P = prod(primes)
                d = h // P
                for r in range(1, Y + 1):
                    if mu(r) == 0:
                        continue
                    q = d * r
                    assert q <= Q and q not in z
                    z[q] = F(c(q, h), phi(q))
                    lower += F(phi(h), phi(P) * phi(r))
                    count += 1
            row = sum(v * c(q, h) for q, v in z.items())
            norm = sum(phi(q) * v**2 for q, v in z.items())
            assert row == norm == lower
    return count


def check_intervals():
    # Rational circle grid. Compare the exact point count for all coprime
    # translates with the interval footprint, denominator by denominator.
    count = 0
    L = 2**4 * 3**2 * 5
    for q in divisors(L):
        for lo, hi in ((-1, 1), (-4, 1), (-2, 0), (0, 3)):
            values = [0] * L
            for a in range(q):
                if gcd(a, q) == 1:
                    for t in range(lo, hi):
                        values[(a * (L // q) + t) % L] += 1
            assert sum(values) == phi(q) * (hi - lo)
            # For each input h check exact Fourier equality modulo Phi_L.
            for h in (0, 1, 2, 3, 5, 6, 7, 8, 15, 24, 29, 72, 120, 360):
                a = [0] * L
                for t, v in enumerate(values):
                    a[-t * h % L] += v
                for t in range(lo, hi):
                    a[-t * h % L] -= c(q, h)
                assert not any(divide_monic(a, cyclotomic(L))[1])
                count += 1
    return count


if __name__ == "__main__":
    for test in (
        check_characters,
        check_orthogonality,
        check_commutator,
        check_rough_expansion,
        check_sieve,
        check_large_row,
        check_intervals,
    ):
        print(test.__name__, test())
