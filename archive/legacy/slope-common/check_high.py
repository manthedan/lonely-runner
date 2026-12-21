"""Exact finite identities for the divisor classes and the high cubic calculation."""

from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, lcm, prod

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


@cache
def divs(n):
    return tuple(i for i in range(1, n + 1) if n % i == 0)


@cache
def primes(n):
    return tuple(i for i in divs(n) if len(divs(i)) == 2)


@cache
def phi(n):
    return sum(gcd(i, n) == 1 for i in range(1, n + 1))


def power(n, p):
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


def weight(p):
    return F(p + 2, p)


@cache
def discount(n):
    return prod((weight(p) for p in primes(n)), start=F(1))


def graph():
    eulers = edges = orientations = 0
    for z in range(1, 401):
        total = sum(phi(z // s) * discount(s) ** 2 for s in divs(z))
        main = z * prod(1 + (weight(p) ** 2 - 1) / p for p in primes(z))
        assert total == main
        eulers += 1
    # At fixed primes 2,3 freely prescribe the valuation on each side.
    # The other three primes have an adjacent or unchanged valuation.
    for i, j in product((1, 2, 9, 12, 18), repeat=2):
        fixed = i * j // gcd(i, j) ** 2
        for local in product(((0, 0), (1, 0), (0, 1), (-1, 0), (0, -1)), repeat=3):
            center = 5 * 7 * 11
            d, e = i * center, j * center
            rs = [1, 1]
            ss = [1, 1]
            for p, pair in zip((5, 7, 11), local):
                for h, a in enumerate(pair):
                    if a:
                        (rs if a > 0 else ss)[h] *= p
            d = d * rs[0] // ss[0]
            e = e * rs[1] // ss[1]
            de = d * e // gcd(d, e) ** 2
            # W depends on prime support only, also for large d,e.
            wd = prod(weight(p) for p in (2, 3, 5, 7, 11) if de % p == 0)
            height = lcm(d, e) / F(wd)
            recovered = lcm(i, j) * center / discount(fixed)
            for r, s in zip(rs, ss):
                recovered *= r / (discount(r) * discount(s))
            assert height == recovered
            edges += 1
    masses = {d: F(d * d % 29 + 1, 1024) for d in range(1, 65)}
    for d, e in product(masses, repeat=2):
        rd, re = masses[d] / phi(d), masses[e] / phi(e)
        if rd <= re:
            x = d // gcd(d, e)
            assert 1 / (max(rd, re) * lcm(d, e)) == F(phi(e), e * x) / masses[e]
            orientations += 1
    print(
        "totient products, surviving edges, oriented prices",
        eulers,
        edges,
        orientations,
    )


def cofactor(beta):
    if beta == 1:
        return 1
    p = max(primes(beta), key=lambda p: p ** power(beta, p))
    return p ** ((power(beta, p) + 1) // 2)


def local():
    restrictions = orders = 0
    for C in range(1, 101):
        for beta in divs(C):
            for J in {1, cofactor(beta)}:
                Cp, bp = C // J, beta // J
                for m in range(C):
                    old, D = gcd(C, m), gcd(Cp, m)
                    factor = J * D // old
                    assert old * factor == J * D and factor >= 1
                    # Both vertical numerator and displacement change by this factor.
                    assert (C // old) == factor * (Cp // D)
                    assert beta * D == factor * bp * old
                    restrictions += 1
                for D in divs(Cp):
                    a_star = D // gcd(D, Cp // bp)
                    bs = bp // a_star
                    for k0 in divs(bs):
                        B = bs // k0
                        for F0 in divs(B):
                            assert (Cp // D) % B == 0
                            for t in (1, 2, 7):
                                # U=30240, delta=11, qK=15, k=3.
                                # Compare the first and second forms of (5).
                                U, delta, qK, k = 30240, 11, 15, 3
                                H = F(U, J * qK * D)
                                amplitude = F(
                                    qK * beta * D, U**2 * delta * a_star * F0 * k0 * t
                                )
                                assert amplitude == B / (U * delta * H * F0 * t)
                                # Same-D price in (11), leaving factor 1/F.
                                count = F(U, D * B // F0) * H**2 * F(delta, k * B)
                                physical = amplitude**2 * count * F(U * delta, beta)
                                assert physical == F(1, beta * D * k * F0 * t**2)
                                orders += 1
    print("cofactor restrictions, square normalizations", restrictions, orders)


def phases(C, b, L):
    # A dual basis in which the quotient is the first coordinate.
    for a, c in ((1, 1), (2, 3), (-1, 2), (3, 5), (-2, 7), (1, 4)):
        for bs in divs(b):
            mod = C // bs
            for eta in (1, 2, 5):
                for lam in range(C):
                    if (c * lam - L * b * a * eta) % mod == 0:
                        yield a, c, eta, lam


def aliases():
    counts = [0, 0, 0]
    cases = ((12, 2, 1), (18, 6, 3), (20, 5, 5), (24, 4, 1), (45, 9, 1))
    for C, b, L in cases:
        options = list(phases(C, b, L))
        for i in range(97):
            a0 = [options[(i * j + j**2) % len(options)] for j in (7, 11, 13)]
            for count, R, z, T in product((2, 3), (1, 3), (1, 5), (1, 4)):
                slots = a0[:count]
                m = lcm(*(c for a, c, e, l in slots))
                r = T * R * z * sum(l for a, c, e, l in slots) % (C * L)
                g = b * b * L * T * R * z
                # Coordinate one of (9), with nu having index one.
                j0 = g * sum((m // c) * a * e for a, c, e, l in slots) - b * r * m
                assert j0 % C == 0
                counts[count - 2] += 1
                for index, (a, c, e, lam) in enumerate(slots):
                    rest = lcm(*(slot[1] for k, slot in enumerate(slots) if k != index))
                    Q = m // rest
                    if Q > 1:
                        assert (j0 - g * (m // c) * a * e) % Q == 0
                        assert gcd(m // c, Q) == 1
                        target = ((j0 + b * r * m) // g) * pow(m // c, -1, Q)
                        assert (target - a * e) % Q == 0
                        counts[2] += 1
    print("two-frequency shifts, three-frequency shifts, private residues", *counts)


if __name__ == "__main__":
    graph()
    local()
    aliases()
