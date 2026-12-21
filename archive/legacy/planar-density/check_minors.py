"""Exact tests of local accounting and primitive projective heights."""

from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import gcd, lcm


def determinant(x, y):
    return x[0] * y[1] - x[1] * y[0]


@cache
def powers(n):
    assert n > 0
    r = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            r[p] = r.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        r[n] = 1
    return r


@cache
def factors(t):
    return {**powers(t.numerator), **{p: -e for p, e in powers(t.denominator).items()}}


def score(r, s):
    # Returns 3D of (10) and verifies (11) at rho=1/6.
    base = min(s)
    assert s.count(base) >= 2
    extra = max(s) - base
    diameter = max(r) - min(r)
    triple = 3 * min(x + y for x, y in zip(r, s, strict=True)) - sum(r)
    assert 2 * triple + diameter <= 6 * base + 3 * min(extra, diameter)
    return triple


def triples():
    # Each list gives one scalar for each primitive direction.
    U = [(a, b) for a in range(1, 5) for b in range(-4, 5) if gcd(a, b) == 1]
    tested = local = proper = 0
    for shift in range(5):
        T = [
            Fraction(1 + (7 * j + 3 * shift) % 21, 1 + (5 * j + shift) % 18)
            for j in range(len(U))
        ]
        for indexes in combinations(range(len(U)), 3):
            V = tuple(U[i] for i in indexes)
            t = tuple(T[i] for i in indexes)
            d = tuple(determinant(V[i - 2], V[i - 1]) for i in range(3))

            # Signed minors, normalized by hand.
            m = [t[i - 1] * t[i - 2] * d[i] for i in range(3)]
            g = lcm(*(a.denominator for a in m))
            z = [int(a * g) for a in m]
            h = gcd(*z)
            z = [a // h for a in z]
            for j in range(2):
                assert sum(z[i] * t[i] * V[i][j] for i in range(3)) == 0
            H = max(map(abs, z))
            finite = Fraction(1)
            vals = [factors(a) for a in (*t, *map(abs, d))]
            for p in set().union(*vals):
                r = [-f.get(p, 0) for f in vals[:3]]
                s = [f.get(p, 0) for f in vals[3:]]
                q3 = score(r, s)
                finite *= Fraction(p) ** q3
                local += 1
                proper += min(s) > 0
            # exp(3*sum D_p) times H^3 equals exp(2*sum r_p)
            # times the cube of the largest real minor.
            assert H**3 * finite == max(map(abs, m)) ** 3 / (t[0] * t[1] * t[2]) ** 2
            tested += 1
    print("rational triples", tested, "local tests", local, "common cells", proper)


def exhaustive():
    n = eq = 0
    for r in product(range(-5, 6), repeat=3):
        for extra, base, i in product(range(11), range(3), range(3)):
            s = [base] * 3
            s[i] += extra
            d3 = score(r, s)
            diam = max(r) - min(r)
            n += 1
            eq += 2 * d3 + diam == 6 * base + 3 * min(extra, diam)
    print("range inequalities", n, "equalities", eq)


if __name__ == "__main__":
    triples()
    exhaustive()
