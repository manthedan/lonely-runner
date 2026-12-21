"""Arithmetic checks for the lost-prime argument. Assertions required."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23)


def valuation(x, r):
    assert x
    k = 0
    while x % r == 0:
        x //= r
        k += 1
    return k


def change(l, U, g, inverse=False):
    n = 0
    d = 1
    for r in PRIMES:
        if g % r:
            continue
        m = r ** valuation(g, r)
        a = U // r ** valuation(U, r)
        if inverse:
            a = pow(a, -1, m)
        n += d * ((a * l - n) * pow(d, -1, m) % m)
        d *= m
    assert d == g
    return n


def det(v, n, w, m):
    return (v * m - w * n) // gcd(v, w)


def states():
    X, Y = 12, 5
    P, Q = -5, -2
    assert X * Q - Y * P == 1
    systems = deletions = extensions = shared = decreased = distinct = 0
    for g in (1, 6, 21, 77, 84, 147, 385, 693, 1001):
        x, y = g * X, g * Y
        for ri, rj in ((6, 5), (17, 5), (22, 7), (33, 35), (5, 21)):
            for sign, S in product((-1, 1), (1, 13)):
                Ui, Uj, Uo = sign * 7 * ri, 11 * rj, 77
                for l0 in range(g):
                    systems += 1

                    def anchor(U, l0=l0, g=g, S=S, x=x, y=y):
                        l = change(l0, U, g)
                        assert change(l, U, g, True) == l0
                        J = S * U
                        a, b = P * J + X * l, Q * J + Y * l
                        assert det(x, a, y, b) == J
                        return J, l, a, b

                    first = anchor(Ui)
                    second = anchor(Uj)
                    output = anchor(Uo)

                    def keep(U, old, g=g):
                        J, l, nx, ny = old
                        return all(
                            gcd(nx, ny, r) == 1
                            and (P * (J // r) + X * l) % r
                            and (Q * (J // r) + Y * l) % r
                            for r in PRIMES
                            if gcd(U, g) % r == 0
                        )

                    if not (keep(Ui, first) and keep(Uj, second)):
                        deletions += 1
                        continue
                    results = []
                    for p, U, old in ((7, Ui, first), (11, Uj, second)):
                        J, _l, nx, ny = old
                        if gcd(g, U) != 1:
                            shared += 1
                        for idx, v in ((2, x), (3, y)):
                            d0 = gcd(v, old[idx])
                            d1 = gcd(v, output[idx])
                            assert d0 % d1 == 0
                            decreased += d0 != d1

                        u = max(
                            d
                            for d in (1, 2, 3, 5, 13)
                            if g % d == 0 and gcd(d, S * U * Uo) == 1
                        )
                        Z = 1 if p == 7 else 17
                        z = (g // u) * Z
                        D = -p * Z
                        A = (-D * l0 * pow(S, -1, u)) % u
                        if A % p == 0:
                            A += u
                        a, b, c = D * Q - A * Y, A * X - D * P, p * u
                        if not a or not b:
                            continue
                        assert a * x + b * y + c * z == 0 and gcd(a, b, c) == 1
                        assert g // gcd(g, z) == u
                        ni, rem = divmod(-a * nx - b * ny, c)
                        assert rem == 0
                        assert (
                            gcd(J, det(x, nx, z, ni), det(y, ny, z, ni)) == abs(J) // p
                        )
                        Jo, _lo, ox, oy = output
                        no, rem = divmod(-a * ox - b * oy, c)
                        assert rem == 0
                        assert c * (x * no - z * ox) == -b * g * Jo
                        assert c * (y * no - z * oy) == a * g * Jo
                        assert (
                            gcd(Jo, det(x, ox, z, no), det(y, oy, z, no))
                            == abs(Jo) // p
                        )
                        extensions += 1
                        results.append((a, b, c, z, no))

                    if len(results) == 2:
                        a, b, c, z, n = results[0]
                        aa, bb, cc, zz, nn = results[1]
                        assert (
                            c * cc * (z * nn - zz * n)
                            == (a * bb - b * aa) * g * output[0]
                        )
                        distinct += int(a * bb != b * aa)
    assert min(shared, decreased, distinct) > 0
    print(
        "states, deletions, extensions, shared factors, gcd drops, distinct centers",
        systems,
        deletions,
        extensions,
        shared,
        decreased,
        distinct,
    )


def real():
    branches = levels = cost = 0
    p, q = 7, 11
    for ri, rj, S, sig in product(range(23, 70), range(14, 50), (1, 3), (-1, 1)):
        Ji, Jj, Jo = sig * S * p * ri, S * q * rj, S * p * q
        W = max(abs(Ji), abs(Jj))
        lam = F(min(abs(Ji), abs(Jj)), W)
        rho = F(Jo, W)
        assert rho <= lam
        m = 0
        while 2 ** (m + 1) * rho <= lam:
            m += 1
        assert lam / 2 < 2**m * rho <= lam
        for J in (Ji, Jj):
            assert abs(Jo * 2**m) <= abs(J)
            branches += 1
        normalized = F(4**m * Jo, W**2)
        reference = F(1, S * p * q)
        assert lam**2 * reference / 4 < normalized <= lam**2 * reference
        cost += 1
        levels = max(levels, m)
    print(
        "window branches, density comparisons, largest dyadic index",
        branches,
        cost,
        levels,
    )


def colors():
    inherits = agreements = matched = tests = 0
    for q in (2, 3, 5, 7):
        for e in (0, 1, 2):
            w = (q + 1) * q**e
            for a in range(1, q + 1):

                def agrees(z, n, w=w, a=a, q=q):
                    return det(w, a, z, n) % q == 0

                hit = [
                    (z, n)
                    for z in range(1, 4 * q + 2)
                    if z % q or q == 2
                    for n in range(1, q + 1)
                ]
                extended = [(z * q**e, n) for z, n in hit]
                for (x, b), (y, c) in combinations(extended, 2):
                    if agrees(x, b) and agrees(y, c):
                        assert det(x, b, y, c) % q == 0
                        inherits += 1
                    if valuation(x, q) == valuation(y, q) == e:
                        u = 11 * 13

                        def digit(z, n, r, u=u, q=q, e=e):
                            # From n at the output reconstruct a normalized input
                            # modulo q, applying the same real translation to both points.
                            nu = (n * pow(u, -1, q) * r + 3 * (z // q**e)) % q
                            return nu * pow(z // q**e, -1, q) * pow(r, -1, q) % q

                        first = (digit(x, b, 11) - digit(w, a, 11)) % q
                        second = (digit(y, c, 13) - digit(w, a, 13)) % q
                        assert (first == second) == (det(x, b, y, c) % q == 0)
                        matched += first == second
                        tests += 1
                        agreements += agrees(x, b)
    print(
        "inherited, digit tests, anchor agreements, matched colors",
        inherits,
        tests,
        agreements,
        matched,
    )


if __name__ == "__main__":
    states()
    real()
    colors()
