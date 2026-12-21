"""Finite identities for the estimates with two unrestricted lists."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd, lcm, prod
from random import Random


@cache
def divisors(n):
    assert n > 0
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d < n)


def cross(v, w):
    return tuple(v[i - 2] * w[i - 1] - v[i - 1] * w[i - 2] for i in range(3))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def pairs():
    tested, cuts, periodic = 0, 0, 0
    for x, y in product(range(1, 34), repeat=2):
        D = gcd(x, y)
        for l in range(-9, 10):
            if not l:
                continue
            branches = [n for n in range(x) if (l * D + y * n) % x == 0]
            assert len(branches) == D
            for d in divisors(x):
                d0 = gcd(x // D, d)
                count = sum(n % d == 0 for n in branches)
                assert count * d == (D * d0 if l % d0 == 0 else 0)
                tested += 1
        for a, b in product(divisors(x), divisors(y)):
            Dp = D // gcd(D, a * b)
            assert x % (a * Dp) == 0 and y % (b * Dp) == 0
            periodic += 1
        for c in range(1, 8):

            def f(e, y=y):
                return Q((e * 7 + y * (e + 1)) % 37, 36)

            beta = {
                d: sum(mobius(d // e) * f(e) for e in divisors(d)) for d in divisors(x)
            }
            coeff = Counter()
            for a, b in product(divisors(x), repeat=2):
                if max(a, b) <= c:
                    coeff[lcm(a, b)] += beta[a] * beta[b]
            mean = 0
            for g in divisors(x):
                val = sum(h for d, h in coeff.items() if g % d == 0)
                assert (
                    val == sum(v for d, v in beta.items() if d <= c and g % d == 0) ** 2
                )
                if g <= c:
                    assert val == f(g) ** 2
                mean += val * sum(gcd(n, x) == g for n in range(x))
            assert mean / x == sum(h / d for d, h in coeff.items())
            cuts += 1
    print("pair branches, periodicities, squared mask means", tested, periodic, cuts)


def transfer():
    rng = Random(900232)
    tests, survive, invert, short = 0, 0, 0, 0
    for _ in range(6500):
        q = tuple(rng.randrange(1, 7) for _ in range(3))
        vp = tuple(rng.randrange(1, 18) for _ in range(3))
        np = tuple(rng.randrange(-6, 7) for _ in range(3))
        v = tuple(a * b for a, b in zip(q, vp, strict=True))
        n = tuple(a * b for a, b in zip(q, np, strict=True))
        P = prod(q)
        B = tuple(P // a for a in q)
        g, gp = gcd(*v), gcd(*vp)
        assert g % gp == 0
        m = tuple(t // g for t in cross(v, n))
        mp = tuple(t // gp for t in cross(vp, np))
        if 0 in mp:
            continue
        t = tuple(a * b for a, b in zip(B, mp, strict=True))
        assert tuple(g * u for u in m) == tuple(gp * u for u in t)
        assert dot(mp, vp) == 0
        assert Q(q[2], prod(B)) * Q(P, q[2]) == Q(1, P)
        w = tuple(q[2] * a for a in vp)
        assert gcd(*w) == q[2] * gp
        assert (
            sum(1 for d in divisors(gcd(*w)) for j in range(d) if gcd(j, d) == 1)
            == q[2] * gp
        )
        for bound in [1, 3, 11]:
            cut = bound * g // gp
            total = 0
            for ell in divisors(gcd(*t)):
                alpha = sum(mobius(ell // j) for j in divisors(ell) if j <= cut)
                a = gcd(ell, lcm(*B))
                d = ell // a
                for i in range(3):
                    e = a // gcd(a, B[i])
                    assert ell // gcd(ell, B[i]) == d * e
                    assert mp[i] % (d * e) == 0
                if ell > 1 and alpha:
                    assert ell > cut
                    invert += 1
                total += alpha
            assert total == int(gcd(*m) <= bound)
            survive += total
            short += int(gcd(*m) > bound)
        tests += 1
    assert min(short, invert, survive) > 0
    print(
        "cross products, retained, excluded, nontrivial divisor terms",
        tests,
        survive,
        short,
        invert,
    )


def offsets():
    rng = Random(7812)
    zeros, away, lifts = 0, 0, 0
    for s in ((101, 57), (-109, 75), (130, -73), (17, 65)):
        K = s[1], -s[0]
        H = Q(rng.randint(18, 40), 3)
        L = (13, 23)
        sigma = tuple(Q(k, H * l) for k, l in zip(K, L, strict=True))
        for q in range(1, 13):
            for f in divisors(q):
                fibers = Counter(
                    (i % f, j % f, (K[0] * i + K[1] * j) % q)
                    for i, j in product(range(q), repeat=2)
                )
                assert set(fibers.values()) == {q // f}
                lifts += len(fibers)
            for _ in range(52):
                a = tuple(rng.randrange(q) for _ in range(2))
                if gcd(*a, q) != 1:
                    continue
                M = Q(rng.randrange(5, 19), 2)
                u = Q(rng.randrange(300), 300)
                J = tuple(rng.randrange(-80, 81) for _ in range(2))
                w = dot(J, s)
                rot = tuple(c * u - Q(t, q) for c, t in zip(s, a, strict=True))
                Delta = tuple(
                    M * l * (r - round(r)) for l, r in zip(L, rot, strict=True)
                )
                k = q * H * dot(sigma, Delta) / M
                assert k.denominator == 1 and (k + dot(a, K)) % q == 0
                if k == 0:
                    zeros += 1
                    b = next(
                        t
                        for t in range(q)
                        if all((c * t - j) % q == 0 for c, j in zip(s, a, strict=True))
                    )
                    assert gcd(b, q) == 1
                else:
                    away += 1
                i = rng.randrange(-7, 8)
                Y = tuple(j - Q(i * z, H) for j, z in zip(J, K, strict=True))
                for m in (-10, -5, 3, 6, 12):
                    r, f = Q(m, q).as_integer_ratio()
                    b = tuple(r * t % f for t in a)
                    T = tuple(m * e / M for e in Delta)
                    n = r * k
                    assert gcd(*b, f) == 1 and (n + dot(K, b)) % f == 0
                    assert dot(sigma, T) == n / (f * H)
                    phase = (
                        Q(dot(b, J), f)
                        + i * n / (f * H)
                        + dot(T, tuple(y / l for y, l in zip(Y, L, strict=True)))
                    )
                    assert (m * w * u - phase) % 1 == 0
                    arg = Q(q, M) * dot(
                        Delta, tuple(Q(j, l) for j, l in zip(J, L, strict=True))
                    )
                    assert arg == k * i / H + Q(q, M) * dot(
                        Delta, tuple(y / l for y, l in zip(Y, L, strict=True))
                    )
    assert min(zeros, away) > 0
    print(
        "offset phases, zero offsets, nonzero offsets, lift fibers",
        5 * (zeros + away),
        zeros,
        away,
        lifts,
    )


def residues():
    atoms, branches = 0, 0
    for q in range(1, 32):
        for w in range(1, 53):
            c = gcd(q, w)
            assert Counter(w * b % q for b in range(q)) == Counter(
                {j: c for j in range(0, q, c)}
            )
            atoms += q
    for r in range(1, 24):
        for d in range(1, 24):
            g = gcd(d, r)
            for t in [Q(5, 19), Q(2, 7), Q(3, 5)]:
                before = Counter(((t + j) / d * r) % 1 for j in range(d))
                after = Counter(
                    {(t * r / d + Q(j * g, d)) % 1: g for j in range(d // g)}
                )
                assert before == after
                branches += d
    print("complete grid terms, dilated fibers", atoms, branches)


if __name__ == "__main__":
    pairs()
    transfer()
    offsets()
    residues()
