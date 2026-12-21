"""Finite stress tests for filter-local.md, projected-rows.md and filter-transfer.md.

Run using python3 -IB check_filter.py with assertions enabled.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, lcm, prod
from random import Random

if not __debug__:
    raise RuntimeError("Use assertions")


@cache
def factor(n):
    out = []
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out.append((p, e))
        p += 1
    if n > 1:
        out.append((n, 1))
    return tuple(out)


@cache
def large_divisors(n):
    ds = [1]
    for p, e in factor(n):
        ds = [v * p**j for v in ds for j in range(e + 1)]
    return tuple(sorted(ds))


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def primes(n):
    return tuple(d for d in divisors(n) if d > 1 and len(divisors(d)) == 2)


@cache
def mu(n):
    return 0 if any(n % (p * p) == 0 for p in primes(n)) else (-1) ** len(primes(n))


@cache
def units(n):
    return tuple(d for d in range(n) if gcd(d, n) == 1)


def phi(n):
    return len(units(n))


def signed_add(out, sign, src):
    if sign:
        for a, val in enumerate(src):
            out[a] += sign * val


class RootRing:
    """Group-ring coefficients with an exact zero test in Q(zeta_q)."""

    def __init__(self, q):
        self.q = q
        # For p^j the last residue in each top-digit fiber is minus the
        # other p-1. CRT gives phi(q) spanning elements, hence a basis.
        factors = []
        for p in primes(q):
            u = q
            while u % p == 0:
                u //= p
            pe = q // u
            factors.append((p, pe, pow(u, -1, pe)))
        self.reduce = []
        for a in range(q):
            keys = [0]
            sign = 1
            for p, pe, inv in factors:
                j = a * inv % pe
                if j >= pe - pe // p:
                    vals = tuple(j - d * (pe // p) for d in range(1, p))
                    sign *= -1
                else:
                    vals = (j,)
                keys = [k * phi(pe) + i for k in keys for i in vals]
            self.reduce.append((sign, keys))

    def check_zero(self, v):
        out = [0] * phi(self.q)
        for a, c in enumerate(v):
            if c:
                sign, keys = self.reduce[a]
                for i in keys:
                    out[i] += sign * c
        assert not any(out), (self.q, out)

    def equal(self, v, w):
        self.check_zero(tuple(x - y for x, y in zip(v, w)))


@cache
def exact(q, r, x):
    """Direct exact-conductor projection of e(x a/q) at a=1, scaled by phi(q)."""
    assert q % r == 0
    out = [0] * q
    for t in divisors(r):
        c = mu(r // t) * phi(t)
        if c:
            for a in units(q):
                if (a - 1) % t == 0:
                    out[a * x % q] += c
    return tuple(out)


@cache
def formula(q, r, v, m, D0):
    """Projection via multiplier divisibility and the projector divisor."""
    assert m % D0 == q % D0 == q % r == 0
    k = gcd(v, q // D0)
    out = [0] * q
    if q % (k * D0 * r):
        return tuple(out)
    w, n = v // k, m // D0
    d = q // (k * r)
    d0 = d // D0
    assert gcd(w, d0 * r) == 1
    for a in divisors(d0):
        if not mu(a) or gcd(a, r) != 1:
            continue
        j = d0 // a
        if n % j:
            continue
        # The projected multiplier must be a unit at r.
        if gcd(n // j, r) != 1:
            continue
        unit_phase = n // j * w * pow(a, -1, r) % r
        c = phi(q) // phi(d0 * r) * j * mu(a)
        for b, val in enumerate(exact(r, r, unit_phase)):
            out[b * (q // r)] += c * val
    return tuple(out)


def cross(v, w):
    return tuple(v[i - 2] * w[i - 1] - v[i - 1] * w[i - 2] for i in range(3))


@cache
def rough_mu(n):
    return 0 if any(a > 1 for _, a in factor(n)) else (-1) ** len(factor(n))


def b_d(d, J):
    return sum(rough_mu(d // e) for e in large_divisors(d) if e >= J)


def determinant_check(rng, counts):
    for _ in range(12000):
        w = tuple(rng.randrange(1, 21) for _ in range(3))
        if gcd(*w) > 1:
            continue
        gp = rng.randrange(1, 31)
        a = tuple(rng.randrange(1, 17) for _ in range(3))
        n = tuple(rng.randrange(-12, 13) for _ in range(3))
        v = tuple(x * y * gp for x, y in zip(a, w))
        m = tuple(x * y for x, y in zip(a, n))
        g = gcd(*v)
        old = cross(tuple(x // g for x in v), m)
        new = cross(w, n)
        if not all(new):
            continue
        B = g // gp
        C = tuple(prod(a) // a0 for a0 in a)
        assert lcm(*a) % B == 0
        assert tuple(B * x for x in old) == tuple(c * x for c, x in zip(C, new))
        gold, gscaled = gcd(*old), gcd(*(c * x for c, x in zip(C, new)))
        assert gscaled == B * gold
        for j0 in {1 + gold, max(1, gold - 1), gold, rng.randrange(1, 15)}:
            actual = 0
            for D in large_divisors(gscaled):
                assert all(x % (D // gcd(c, D)) == 0 for c, x in zip(C, new))
                actual += b_d(D, B * j0)
            assert actual == int(gold >= j0)
            counts["determinant filters"] += 1
        counts["nontrivial changes g/g'"] += int(B > 1)
        counts["nonintegral individual rescalings"] += int(any(c % B for c in C))


@cache
def beta(m0, threshold):
    return tuple((d, b_d(d, threshold)) for d in divisors(m0) if b_d(d, threshold))


@cache
def all_b(Dmax, J):
    # Direct zeta recursion computes the conditional indicator on [1,Dmax].
    b = [int(j >= J) for j in range(Dmax + 1)]
    for i in range(1, Dmax + 1):
        for j in range(2 * i, Dmax + 1, i):
            b[j] -= b[i]
    return tuple((d, v) for d, v in enumerate(b) if v)


def vector_check(rng, counts):
    for _ in range(850):
        m0 = rng.choice((36, 48, 60, 72, 84, 96, 120, 144, 180))
        M = m0 + rng.randrange(16)
        threshold = m0 // rng.choice((2, 3, 4))
        T = max(1, threshold**3 // m0**2)
        if T <= 1:
            continue
        J = rng.randint(2, T)
        C = tuple(rng.randint(1, 12) for _ in range(3))
        betas = beta(m0, threshold)
        for ds in product((d for d, _ in betas), repeat=3):
            assert gcd(*ds) >= J
            counts["admitted divisor triples"] += 1
        # Three unrelated, arbitrarily signed vectors. These can model
        # central subtractions inconsistent with any multiplier cut.
        source = [[0] + [rng.randint(-80, 80) for _ in range(M)] for _ in range(3)]
        clustered = [
            [0]
            + [
                sum(b * U[lcm(d, E)] for d, b in betas if lcm(d, E) <= M)
                for E in range(1, M + 1)
            ]
            for U in source
        ]
        left = prod(U[1] for U in clustered)
        terms = []
        for D, b in all_b(M * max(C), J):
            e = [D // gcd(D, c) for c in C]
            if max(e) > M:
                continue
            terms.append(b * prod(U[d] for U, d in zip(clustered, e)))
        assert left == sum(terms)
        counts["arbitrary signed vector identities"] += 1
        counts["negative lcm products"] += sum(term < 0 for term in terms)
        # Test the adjoint transform exactly, including cancellation.
        phi0 = [0] + [rng.randint(-80, 80) for _ in range(M)]
        theta = phi0.copy()
        for d, b in betas:
            for E in range(1, M + 1):
                j = lcm(E, d)
                if j <= M:
                    theta[j] -= b * phi0[E]
        for m in range(1, M + 1):
            value = sum(theta[E] for E in divisors(m))
            assert value == (gcd(m, m0) < threshold) * sum(phi0[E] for E in divisors(m))
            counts["complementary projected masks"] += 1
        for pi in (2, 3, 5, 7, 11):
            theta0 = [0] * (M + 1)
            for E in range(1, M + 1):
                theta0[E // gcd(E, pi)] += theta[E]
            assert sum(x * x for x in theta0) <= 2 * sum(x * x for x in theta)
            for n in range(1, M // pi + 1):
                assert sum(theta0[E] for E in divisors(n)) == sum(
                    theta[E] for E in divisors(n * pi)
                )
                counts["compressed masks"] += 1


def projected_mask_check(rng, counts):
    for q in range(1, 85):
        ring = RootRing(q)
        for _ in range(22):
            v = rng.randint(1, 110)
            pi = rng.choice((1, 2, 3, 5, 7, 11))
            A = rng.choice(divisors(q))
            A0 = lcm(A, pi) if not q % pi else A
            m0 = rng.choice((24, 36, 48, 60, 72, 84, 120, 144, 180))
            threshold = m0 // rng.randint(2, 5)
            weights = dict(beta(m0, threshold))
            weights = {1: 1, **{d: -b for d, b in weights.items()}}
            for m in range(lcm(A, pi), 180, lcm(A, pi)):
                # For r>1 all central subtractions disappear even though
                # the multiplier mask uses angle-dependent cancellation.
                mask = sum(weights.get(E, 0) for E in divisors(m))
                assert mask == int(gcd(m0, m) < threshold)
                if m % 7 and rng.randrange(3):
                    continue
                center = 0
                for E, weight in weights.items():
                    if m % E:
                        continue
                    s = lcm(E, A, pi)
                    D0 = gcd(q, s)
                    E1 = s // D0
                    assert gcd(E1, q // D0) == 1
                    k0 = gcd(v, q // D0)
                    if q == D0 * k0:
                        center += weight
                    assert (s * v % q == 0) == (q == D0 * k0)
                if not mask and center:
                    counts["zero actual mask, nonzero central mask"] += 1
                for r in divisors(q):
                    direct, regrouped = [0] * q, [0] * q
                    for E, weight in weights.items():
                        if m % E:
                            continue
                        s = lcm(E, A, pi)
                        if s * v % q:
                            signed_add(direct, weight, exact(q, r, m * v % q))
                        if r == 1 and s * v % q:
                            D0 = gcd(q, s)
                            signed_add(regrouped, weight, formula(q, r, v, m, D0))
                    if r > 1:
                        signed_add(regrouped, mask, formula(q, r, v, m, A0))
                    ring.equal(direct, regrouped)
                    counts["conductor masks"] += 1
                # Shortening commutes with each projector divisor, even
                # when the removed divisor has common factors with E.
                k = gcd(v, q // A0)
                for r in divisors(q // (k * A0)):
                    d = q // (k * r)
                    for a in divisors(d // A0):
                        if gcd(a, r) > 1 or m % (d // a):
                            continue
                        n = m // (d // a)
                        inner = sum(
                            weight
                            for E, weight in weights.items()
                            if not n % (E // gcd(E, d // a))
                        )
                        assert inner == mask
                        counts["literal projection shortenings"] += 1


def twist_check(rng, counts):
    for r in range(1, 146):
        ring = RootRing(r)
        for x in units(r):
            out = [0] * r
            for t in divisors(r):
                d = r // t
                if not mu(t) or gcd(d, t) > 1:
                    continue
                assert phi(r) % phi(t) == 0
                y = x * pow(t, -1, d)
                out[(y * t) % r] += phi(r) // phi(t)
                for _ in range(2):
                    a = rng.choice((1, *units(r))) or 1
                    val = Fraction(t * x * pow(a, -1, r) * pow(t, -1, d), r) - Fraction(
                        x, a * r
                    )
                    assert (val * a * t).denominator == 1
                    counts["rational twists"] += 1
                    counts["nonintegral twists"] += int(val.denominator > 1)
            ring.equal(out, exact(r, r, x))
            counts["exact unit projections"] += 1


def main():
    counts = Counter()
    rng = Random(0x180A2026)
    twist_check(rng, counts)
    vector_check(rng, counts)
    projected_mask_check(rng, counts)
    determinant_check(rng, counts)
    for k, v in sorted(counts.items()):
        assert v, k
        print(f"{v}  {k}")


if __name__ == "__main__":
    main()
