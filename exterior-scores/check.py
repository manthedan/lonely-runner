"""Exact arithmetic checks for the comparison of exterior scores."""

from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, prod


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def mu(n):
    if n == 1:
        return 1
    return -sum(mu(d) for d in divisors(n) if d != n)


def dot(x, y):
    return sum(s * t for s, t in zip(x, y, strict=True))


def cross(x, y):
    return tuple(x[i - 2] * y[i - 1] - x[i - 1] * y[i - 2] for i in range(3))


def signs():
    trials = points = cancellations = 0
    for x, y in product(range(1, 16), repeat=2):
        for d in divisors(gcd(x, y)):
            inputs = sorted(set(divisors(x // d)) | set(divisors(y // d)))
            total = 0
            for bits in product((-1, 1), repeat=len(inputs)):
                signs = dict(zip(inputs, bits, strict=True))
                left = sum(mu(j) * signs[j] for j in divisors(x // d))
                right = sum(signs[j] for j in divisors(y // d))
                total += left * right
                points += 1
            assert total == (gcd(x, y) == d) * 2 ** len(inputs)
            trials += 1
            cancellations += total == 0
    print("Signs", trials, points, cancellations)


@cache
def coefficient(q):
    return sum(Fraction(mu(q // a), a) for a in divisors(q))


def marks():
    trials = labels = numerators = nonunits = 0
    for cutoff in (1, 2, 6, 12, 35, 60):
        for v in range(1, 65):
            labels += 1
            d = gcd(v, cutoff)
            mean = 0
            for n in range(v):
                a = sum(coefficient(q) for q in divisors(gcd(n, d)))
                assert a == Fraction(1, gcd(n, d))
                mean += a
                numerators += 1
            assert mean / v == sum(coefficient(q) / q for q in divisors(d))
            for pair in divisors(v):
                modulus = pair // gcd(pair, cutoff)
                assert v % (modulus * d) == 0
                for z in range(1, 40):
                    g = gcd(z, pair)
                    g0 = g // gcd(g, cutoff)
                    assert v % (g0 * d) == 0
                    assert modulus // gcd(modulus, z) * cutoff >= pair // g
                    nonunits += gcd(pair, cutoff) > 1 and pair // g > 1
                    trials += 1
    print("Marks", labels, numerators, trials, nonunits)


def normals():
    trials = cutoffs = changed = 0
    for y in product(range(1, 8), repeat=3):
        g = gcd(*y)
        u = tuple(x // g for x in y)
        for q in product(*(divisors(x) for x in y)):
            yp = tuple(y[i] // q[i] for i in range(3))
            gp = gcd(*yp)
            up = tuple(x // gp for x in yp)
            Q = prod(q)
            B = tuple(Q // x for x in q)
            assert prod(B) == Q**2 and g % gp == 0
            for np in ((1, 0, 2), (-1, 2, 5), (4, -1, -2), (0, 3, 1), (5, 3, -7)):
                n = tuple(q[i] * np[i] for i in range(3))
                m = cross(u, n)
                mp = cross(up, np)
                assert dot(m, y) == dot(mp, yp) == 0
                bm = tuple(B[i] * mp[i] for i in range(3))
                assert all(g * m[i] == gp * bm[i] for i in range(3))
                for T in (1, 2, 5):
                    assert (gcd(*m) <= T) == (gcd(*bm) <= T * (g // gp))
                    cutoffs += 1
                trials += 1
                changed += g != gp
    print("Normals", trials, cutoffs, changed)


def measure():
    trials = coordinates = 0
    for sizes in product((1, 2, 4, 32, 64), repeat=3):
        H = max(sizes)
        r = tuple(Fraction(max(sizes[i - 1], sizes[i - 2]), H) for i in range(3))
        for c in product((1, 2), repeat=3):
            x = tuple(Fraction(sizes[i] * c[i], 2 * H) for i in range(3))
            # Use two free coordinates of A, with A_3 determined by the plane.
            a = (1, 0, -x[0] / x[2])
            b = (0, 1, -x[1] / x[2])
            assert dot(x, a) == dot(x, b) == 0
            jac = dot(cross(cross(x, a), cross(x, b)), x) / dot(x, x) ** 2
            assert jac == 1 / x[2]
            for q in ((1, 2, 3), (2, 1, 4), (6, 3, 10)):
                Q = prod(q)
                gp = 3
                B = tuple(Q // j for j in q)
                U = tuple(H * r[i] / (gp * B[i]) for i in range(3))
                assert gp**2 * prod(U) / H**3 * (gp * Q) == prod(r) / Q
                for i in range(3):
                    assert U[i] * x[i] / (H * q[i]) == r[i] * x[i] / (gp * Q)
                    coordinates += 1
            trials += 1
    print("Measure", trials, coordinates)


if __name__ == "__main__":
    signs()
    marks()
    normals()
    measure()
