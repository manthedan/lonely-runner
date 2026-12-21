"""Finite tests for predicted divisors, formal numerators and recovery."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod


def smooth(n):
    value = 1
    for p in (2, 3):
        while n % p == 0:
            n //= p
            value *= p
    return value


def extension_pool(x, y, g, B, D):
    for L, c0, extra, b0 in product(
        (7, 11, 13), (1, 2, 3, 4, 6), (1, 7, 11), (-6, -3, -2, -1, 1, 2, 3, 4)
    ):
        c, b = D * L * c0, B * extra * b0
        if gcd(c, b) > 1 or gcd(x * y, L * D * B * extra) > 1:
            continue
        e = gcd(x, c)
        if b * y % e:
            continue
        m = c // e
        start = (-(b * y // e) * pow(x // e, -1, m)) % m
        for a in range(start - 4 * m, start, m):
            z, rem = divmod(-a * x - b * y, c)
            assert not rem
            if z <= 0 or z in (x, y) or not a or gcd(B * extra, z) > 1:
                continue
            G = gcd(g, z)
            ub, uc = gcd(x, z) // G, g // G
            assert c % uc == b % ub == 0
            bstar, cstar = abs(b) // ub, c // uc
            assert bstar // smooth(bstar) == B * extra
            assert cstar // smooth(cstar) == D * L
            yield a, b, c, z, L, extra, bstar, cstar


def test_state(x, y, B, D, S, l0, pool, stat):
    g = gcd(x, y)
    X, Y = x // g, y // g
    Q = pow(X, -1, Y)
    P = (X * Q - 1) // Y
    assert X * Q - Y * P == 1
    initial = {}
    for i, item in enumerate(pool):
        a, b, c, z, L, extra, bstar, cstar = item
        V = (1009, -1013, 1019, -1021)[i % 4]
        if gcd(V, x * y * z) > 1:
            continue
        U = D * L * V
        ell = U * l0 % g
        J = S * U
        nx, ny = P * J + X * ell, Q * J + Y * ell
        nz, rem = divmod(-a * nx - b * ny, c)

        test = ((a * P + b * Q) * S + (a * X + b * Y) * l0) % (c // (D * L))
        assert bool(rem) == bool(test)
        stat["input"] += 1
        if rem:
            continue
        assert smooth(J) == S and (x * ny - y * nx) // g == J
        assert abs((x * nz - z * nx) // gcd(x, z)) * cstar == bstar * abs(J)
        initial[item] = (V, J, nx, ny, nz)
    items = list(initial)
    items = items[:: max(1, len(items) // 17)]
    for i, j in product(items, repeat=2):
        a, b, c, z, L, extra, b1, c1 = i
        aa, bb, cc, zz, LL, _, _, _ = j
        d = a * bb - aa * b
        if not d or gcd(z, LL) > 1:
            continue
        r = 17 if gcd(17, x * y * z * zz) == 1 else 19
        if gcd(r, x * y * z * zz) > 1:
            continue
        Unew = D * L * LL * r
        Jbar = S * Unew
        lbar = (Unew * l0) % g
        k = -(P * Jbar + X * lbar) * pow(x, -1, B) % B
        lbar += g * k
        xx, rr = divmod(P * Jbar + X * lbar, B)
        assert not rr
        yy = Fraction(Q * Jbar + Y * lbar, B)
        zi, zj = -(a * xx + b * yy) / c, -(aa * xx + bb * yy) / cc
        assert zi.denominator == zj.denominator == 1
        zi, zj = int(zi), int(zj)
        formal = Fraction(Jbar, B)
        assert X * yy - Y * xx == formal
        assert c * (x * zi - z * xx) == -b * g * formal
        assert cc * (x * zj - zz * xx) == -bb * g * formal
        assert c * cc * (z * zj - zz * zi) == d * g * formal
        Jout = abs((x * zi - z * xx) // gcd(x, z))
        assert Jout * smooth(c1) == smooth(b1) * S * extra * LL * r
        assert Jout // smooth(Jout) == extra * LL * r
        V, J, nx, _, nz = initial[i]
        assert formal / J == Fraction(LL * r, B * V)
        assert abs(formal) < abs(J)
        assert B * V * xx % x == LL * r * nx % x
        assert B * V * zi % z == LL * r * nz % z
        assert gcd(nx, x) == gcd(xx, x) and gcd(nz, z) == gcd(zi, z)
        # Use a signed error linear in the original displacement.
        err = Fraction(J, 53)
        oldtime = (nx + err) / x
        newtime = (xx + err * formal / J) / x
        restored = B * V * xx * pow(LL * r, -1, x) % x
        implied = (restored + Fraction(B * V, LL * r) * (x * newtime - xx)) / x
        assert (implied - oldtime).denominator == 1
        inherited = {q for q in (2, 3) if S % q == 0 and gcd(q, c * cc * z * zz) == 1}
        fresh = {
            q
            for q in (2, 3, 5, 7)
            if d % q == 0 and gcd(q, S * x * y * z * zz * a * b * c * aa * bb * cc) == 1
        }
        assert inherited.isdisjoint(fresh)
        assert (z * zj - zz * zi) // gcd(z, zz) % prod(inherited | fresh) == 0
        stat["pairs"] += 1
        stat["revealed"] += D > 1
        stat["proper"] += extra > 1
        stat["unequal"] += abs(b) != abs(bb)
        stat["fractional"] += yy.denominator > 1
        stat["nontrivial"] += c != c1 or abs(b) != b1
        stat["negative"] += V < 0
        stat["surplus"] += bool(fresh)
        stat["both"] += bool(fresh and inherited)


def divisor_sets():
    tested = 0
    for v in range(1, 1501):
        k = smooth(v)
        tiny = [d for d in range(1, k + 1) if k % d == 0]
        big = [d for d in range(1, v // k + 1) if v // k % d == 0]
        assert {s * r for s in tiny for r in big} == {
            d for d in range(1, v + 1) if v % d == 0
        }
        tested += len(tiny) * len(big)
    assert Fraction(7, 10**5) < Fraction(1, 6000)
    return tested


stats = Counter()
for x, y in ((13, 2), (24, 6), (34, 12), (36, 27), (42, 12), (58, 26), (72, 36)):
    g = gcd(x, y)
    for B, D in ((5, 1), (7, 5), (13, 5)):
        if gcd(B * D, x * y) > 1:
            continue
        pool = list(extension_pool(x, y, g, B, D))
        for S, l0 in product((1, 2, 3, 6), range(min(3, g))):
            test_state(x, y, B, D, S, l0, pool, stats)
assert len(stats) == 10 and all(stats.values())
print("Input and pair tests", stats["input"], stats["pairs"])
print(
    "Revealed factor, proper divisor, unequal coefficients",
    stats["revealed"],
    stats["proper"],
    stats["unequal"],
)
print(
    "Fractional numerators, nontrivial reductions, negative displacements",
    stats["fractional"],
    stats["nontrivial"],
    stats["negative"],
)
print(
    "New prime, both kinds, divisor tests",
    stats["surplus"],
    stats["both"],
    divisor_sets(),
)
