"""Finite checks of the displacement chart and simultaneous lifts."""

from fractions import Fraction
from itertools import product
from math import gcd, lcm


def part(n, cutoff):
    g = 1
    for d in range(2, cutoff + 1):
        while n % d == 0:
            n //= d
            g *= d
    return g


def chart(x, y):
    gamma = gcd(x, y)
    X, Y = x // gamma, y // gamma
    Q = pow(X, -1, Y)
    P = (X * Q - 1) // Y
    assert X * Q - Y * P == 1
    return gamma, X, Y, P, Q


def states():
    seen = same = large = lengths = 0
    for x, y in product(range(1, 37), repeat=2):
        if x == y:
            continue
        gamma, X, Y, P, Q = chart(x, y)
        fixed = {}
        for J in range(-15, 16):
            if J == 0:
                continue
            S = part(abs(J), 3)
            units = J // S
            if gcd(units, x * y) > 1:
                continue
            crt = set()
            for ell in range(gamma):
                nx, ny = P * J + X * ell, Q * J + Y * ell
                key = S, ell * pow(units, -1, gamma) % gamma
                assert key[1] not in crt
                crt.add(key[1])
                assert X * ny - Y * nx == J
                assert Fraction(ny, y) - Fraction(nx, x) == Fraction(J, gamma * X * Y)
                seen += 1
                levels = gcd(nx, x), gcd(ny, y)
                if key in fixed:
                    assert fixed[key] == levels
                    same += 1
                fixed[key] = levels
                large += any(g != part(g, 3) for g in levels)
                # Real-line intersections at error radius 4.
                if abs(J) <= max(X, Y) * 2:
                    lo = max(Fraction(nx - 4, x), Fraction(ny - 4, y))
                    hi = min(Fraction(nx + 4, x), Fraction(ny + 4, y))
                    assert 4 <= (hi - lo) * max(x, y) <= 8
                    lengths += 1
            assert len(crt) == gamma
    assert large and same
    return seen, same, large, lengths


def extensions(x, y, cutoff):
    gamma, X, Y, P, Q = chart(x, y)
    for c in range(1, 17):
        for a, b in product(range(-c, c + 1), repeat=2):
            if a * b == 0 or gcd(a, b, c) != 1:
                continue
            z, r = divmod(-a * x - b * y, c)
            if r or z <= 0 or z in (x, y):
                continue
            u = gamma // gcd(gamma, z)
            c_star = c // u
            m = c_star // part(c_star, cutoff)
            sm = c // m
            if gcd(m, x * y) != 1:
                continue
            A, B = a * P + b * Q, a * X + b * Y
            assert c // gcd(B, c) == u
            assert gcd(A, m) == 1 and B % m == 0
            yield a, b, c, z, sm, m


def congruences():
    records = recovered = excludes = multis = 0
    for x, y in [(5, 7), (6, 14), (8, 24), (9, 15), (12, 30), (20, 35), (42, 56)]:
        gamma, X, Y, P, Q = chart(x, y)
        ext = list(extensions(x, y, 3))
        records += len(ext)
        for J in (-55, -28, -10, -3, 1, 4, 6, 13, 15, 42):
            S = part(abs(J), 3)
            unit = J // S
            if gcd(unit, x * y) != 1:
                continue
            for ell in range(gamma):
                e0 = ell * pow(unit, -1, gamma) % gamma
                nx, ny = P * J + X * ell, Q * J + Y * ell
                nx0, ny0 = P * S + X * e0, Q * S + Y * e0
                for a, b, c, z, sm, m in ext:
                    u = gamma // gcd(gamma, z)
                    good = (a * nx + b * ny) % c == 0
                    assert good == (J % m == 0 and (a * nx0 + b * ny0) % sm == 0)
                    if good:
                        assert J % (c // u) == 0
                        recovered += 1
                        multis += u > 1
                    else:
                        excludes += 1
    assert multis
    return records, recovered, excludes, multis


def pairs():
    paired = diagonal = common = collisions = 0
    for x, y in [(4, 5), (5, 7), (10, 15), (12, 21), (30, 45), (56, 77)]:
        gamma, X, Y, P, Q = chart(x, y)
        for S, e0 in [(1, 1), (2, 0), (6, 2)]:
            ix, iy = P * S + X * e0, Q * S + Y * e0
            rows = [
                row
                for row in extensions(x, y, 3)
                if (row[0] * ix + row[1] * iy) % row[4] == 0 and gcd(row[5], x * y) == 1
            ]
            # Subsample independently of the two residue tests.
            for i, j in product(rows[::4], rows[1::5]):
                a, b, c, z, _, m = i
                d, e, f, w, _, r = j
                det = a * e - b * d
                if not det:
                    h = gcd(a, b)
                    assert (a // h * x + b // h * y) % f == 0
                    diagonal += 1
                    continue
                prime = 1009
                J = prime * S * lcm(m, r)
                ell = (J // S) * e0 % gamma
                nx, ny = P * J + X * ell, Q * J + Y * ell
                nz, r1 = divmod(-a * nx - b * ny, c)
                nw, r2 = divmod(-d * nx - e * ny, f)
                assert not r1 and not r2
                assert c * (x * nz - z * nx) == -b * gamma * J
                assert f * (x * nw - w * nx) == -e * gamma * J
                assert c * f * (z * nw - w * nz) == det * gamma * J
                paired += 1
                if w == z:
                    # Distinct numerator lifts on one speed cannot both
                    # be hits at the thin windows used in the proof.
                    assert nz != nw
                    continue
                dxz = (x * nz - z * nx) // gcd(x, z)
                dxw = (x * nw - w * nx) // gcd(x, w)
                dzw = (z * nw - w * nz) // gcd(z, w)
                assert gcd(dxz, dxw, dzw) % prime == 0
                common += 1
                for q in [2, 3]:
                    if x * y * S * a * b * c * z * d * e * f * w % q == 0:
                        continue
                    assert dxz % q != 0 and dxw % q != 0
                    assert (det % q == 0) == (dzw % q == 0)
                    collisions += det % q == 0
    assert common and diagonal and collisions
    return paired, diagonal, common, collisions


if __name__ == "__main__":
    print("charts, equal states, large, lengths", *states())
    print("extensions, true, false, nontrivial", *congruences())
    print("pairs, diagonal, common, collisions", *pairs())
