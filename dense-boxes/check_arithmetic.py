"""Finite checks for congruences, projected levels and path cancellation."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return b * f - c * e, c * d - a * f, a * e - b * d


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def mobius(n):
    return 1 if n == 1 else -sum(mobius(d) for d in divisors(n) if d != n)


def ramanujan(q, n):
    return sum(d * mobius(q // d) for d in divisors(gcd(q, n)))


def planar():
    # Compare both character calculations to a direct congruence test.
    rows = [(x, y) for x, y in product((-2, 1, 2, 3), range(-2, 3))]
    count = feasible = 0
    for triple in combinations(rows, 3):
        z, j = zip(*triple, strict=True)
        minor = cross(z, j)
        if not all(minor):
            continue
        M = gcd(*z)
        D = gcd(*minor)
        zp = tuple(t // M for t in z)
        assert D == M * gcd(*cross(zp, j))
        residue_pairs = {
            (
                sum(a * x for a, x in zip(t, z, strict=True)) % D,
                sum(a * y for a, y in zip(t, j, strict=True)) % D,
            )
            for t in product(range(D), repeat=3)
        }
        assert len(residue_pairs) == D
        for A, B in ((1, 3), (2, 5), (3, 4)):
            g = gcd(*(A * x + B * y for x, y in triple))
            assert D % g == 0
            for k in (-3, 1, 2, 4):
                count += 1
                possible = (k * B % D, -k * A % D) in residue_pairs
                assert possible == (k % (D // g) == 0)
                expected = D * int(possible)
                feasible += int(possible)
                total = F()
                for q in divisors(D):
                    phi = ramanujan(q, 0)
                    for a, b in product(range(q), repeat=2):
                        if gcd(a, b, q) != 1 or any(
                            (a * x + b * y) % q for x, y in triple
                        ):
                            continue
                        total += F(ramanujan(q, k * (a * B - b * A)), phi)
                assert total == expected
                short = 0
                if k * B % M == 0:
                    C = k * B // M
                    for q in divisors(D // M):
                        roots = [
                            b
                            for b in range(q)
                            if all(
                                (y - b * x) % q == 0 for x, y in zip(zp, j, strict=True)
                            )
                        ]
                        assert len(roots) == 1
                        short += M * ramanujan(q, k * A + roots[0] * C)
                assert short == expected
    assert 0 < feasible < count
    print(f"{count} planar character comparisons, {feasible} feasible levels")


def repeated():
    # Factor the three denominators by gcds, independently of prime sorting.
    cases = 0
    for q in range(1, 161):
        for d in product(divisors(q), repeat=3):
            s = [q // a for a in d]
            e = gcd(*d)
            m = gcd(*s)
            opp = [gcd(s[i - 1], s[i - 2]) // m for i in range(3)]
            single = [s[i] // (m * opp[i - 1] * opp[i - 2]) for i in range(3)]
            assert q == e * m * prod(opp) * prod(single)
            assert all(
                d[i] == e * opp[i] * single[i - 1] * single[i - 2] for i in range(3)
            )
            assert all(gcd(d[i - 1], d[i - 2]) % (e * single[i]) == 0 for i in range(3))
            cases += 1
    print(f"{cases} repeated-multiplier factorizations")
    levels = 0
    for k in product(range(1, 8), repeat=3):
        D = tuple(lcm(k[i - 1], k[i - 2]) for i in range(3))
        M = lcm(*k)
        assert prod(D) == M * M * gcd(*D)
        for x in product(range(1, 10), repeat=3):
            left = gcd(*(a * b for a, b in zip(D, x, strict=True))) // gcd(*x)
            assert M % left == 0
            assert left <= gcd(*D) * gcd(M, prod(x))
            levels += 1
    print(f"{levels} gcd bounds in the higher-dimensional arithmetic factor")


def path_family(a, b):
    # Anchor at (1,0), with functional (a,b). The local values are the
    # nonzero second coordinates. Each copy factor is fixed across its path.
    rows = list(product(range(1, 4), range(1, 5)))
    tests = unequal = 0
    X = (1, 0)

    def val(row):
        return a * row[0] + b * row[1]

    def normalized(row):
        return F(row[1], gcd(a, val(row)))

    def residuals(U, V):
        minor = cross(*zip(X, U, V, strict=True))
        if 0 in minor:
            return None
        primitive = tuple(t // gcd(*minor) for t in minor)
        G = gcd(a, val(U), val(V))
        uy = gcd(a, val(V)) // G
        uz = gcd(a, val(U)) // G
        assert primitive[1] % uy == primitive[2] % uz == 0
        s, t = primitive[1] // uy, primitive[2] // uz
        assert s * normalized(U) == -t * normalized(V)
        return s, t

    edges = {(u, v): residuals(u, v) for u, v in product(rows, repeat=2)}
    for start, mid, end in product(rows, repeat=3):
        if not edges[start, mid] or not edges[mid, end]:
            continue
        s, t = edges[start, mid]
        u, v = edges[mid, end]
        for f0, f1, f2 in product(
            divisors(abs(s)), divisors(gcd(t, u)), divisors(abs(v))
        ):
            depart = (s // f0) * (u // f1)
            arrive = (t // f1) * (v // f2)
            assert F(depart, arrive) == f2 * normalized(end) / (f0 * normalized(start))
            tests += 1
            unequal += int(gcd(a, val(start)) != gcd(a, val(mid)))
    return tests, unequal


def paths():
    tests = unequal = 0
    for a, b in ((6, 5), (10, 3), (12, 5), (15, 2)):
        t, u = path_family(a, b)
        tests += t
        unequal += u
    assert unequal
    print(f"{tests} exact recovery paths, {unequal} with unequal initial pair gcds")


if __name__ == "__main__":
    planar()
    repeated()
    paths()
