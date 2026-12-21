"""Independent exact checks of the rectangle, pivot and multistage arguments."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, pairwise, product
from math import comb, factorial, gcd, prod
from random import Random


def shell(k, D):
    assert (k * D) % 2 == 0
    m = k * D // 2
    hist = [1]
    for _ in range(k):
        new = [0] * (len(hist) + D)
        for i, a in enumerate(hist):
            for t in range(i, i + D + 1):
                new[t] += a
        hist = new
    n = hist[m]
    w = sum(n - z for z in hist[:m])
    assert 2 * w == (2 * m + 1) * n - (D + 1) ** k
    return m, n, w


@cache
def rho(k):
    b = sum(
        (-1) ** j * comb(k, j) * (F(k, 2) - j) ** (k - 1) for j in range(k // 2 + 1)
    )
    return k / (F(k, 2) - factorial(k - 1) / (2 * b))


def parameters():
    assert shell(7, 24) == (84, 124853275, 7498343925)
    m, n, w = shell(7, 24)
    assert 14 * w - 5 * 2 * m * n == 100063950
    assert shell(6, 8) == (24, 32661, 534474)
    assert [rho(k) for k in (6, 7, 8)] == [F(66, 23), F(82418, 29689), F(2416, 893)]
    beta = (11 + rho(6) + rho(7)) / 6
    assert beta == F(11366405, 4097082)
    assert rho(8) < beta < rho(7) < rho(6) < 3
    count = 0
    for i in range(-1, 240):
        mu = beta + (3 - beta) * F(i + 1, 240)
        for j in range(int(i == -1), 241):
            t = (3 - mu) * F(j, 480)
            alpha = 1 - t
            L = 2 * alpha + 1 - mu
            x = max(0, rho(7) * alpha - mu)
            y = max(0, rho(6) * alpha - mu)
            eps = min((1 - 8 * t - 4 * L - x - y) / 30, (F(1, 4) - L) / 6)
            u1 = x + eps
            u2 = y + 2 * eps
            U = L + 3 * eps
            S = 6 * u1 + 5 * (u2 - u1) + 4 * (U - u2)
            assert eps > 0 and 0 < u1 < u2 < U < F(1, 4)
            assert mu + u1 > rho(7) * alpha and mu + u2 > rho(6) * alpha
            assert 8 * t + S < 1 and S == 4 * U + u1 + u2
            assert 2 * alpha - 1 + L - U > F(1, 2) > 2 * (3 - mu)
            assert 2 * alpha + 2 * L < mu
            if mu > F(14, 5):
                assert 5 * L + 7 * t < 1
            count += 1
    print("Parameter cases", count, "beta", beta)


def det(matrix):
    A = [row[:] for row in matrix]
    n = len(A)
    sign = last = 1
    for j in range(n - 1):
        if A[j][j] == 0:
            for h in range(j + 1, n):
                if A[h][j]:
                    A[j], A[h] = A[h], A[j]
                    sign = -sign
                    break
            else:
                return 0
        for h in range(j + 1, n):
            for i in range(j + 1, n):
                v = A[h][i] * A[j][j] - A[h][j] * A[j][i]
                A[h][i], r = divmod(v, last)
                assert not r
        last = A[j][j]
    return sign * A[-1][-1]


def determinants(rng):
    counts = [0, 0, 0]
    for k, D in [(2, 1), (2, 2), (3, 2), (4, 1), (4, 2)]:
        m, n, w = shell(k, D)
        E = [e for e in product(range(D + 1), repeat=k) if sum(e) == m]
        for _ in range(90):
            P = rng.choice([1, 3, 5, 6, 10, 15, 21, 25, 35])

            def unit(P=P):
                a = rng.randrange(1, 51)
                while gcd(a, P) != 1:
                    a = rng.randrange(1, 51)
                return a

            X = unit()
            Y = [unit() for _ in range(k)]
            Z = [unit() for _ in range(n)]
            r = [unit() for _ in range(k)]
            s = [unit() for _ in range(n)]
            T = [[] for _ in range(n)]
            for j in range(n):
                B, C = [], []
                for i in range(k):
                    c = unit()
                    d = c * (r[i] * s[j] * Y[i] - Z[j]) * pow(
                        X, -1, P
                    ) % P + P * rng.choice([-4, -3, -2, 1, 2, 3])
                    if not c * Z[j] + X * d:
                        d += P * 5
                    b = c * Z[j] + X * d
                    C.append(Y[i] * c)
                    B.append(b)
                    assert B[i] * Y[i] - C[i] * Z[j] == X * d * Y[i]
                    assert (B[i] - r[i] * s[j] * C[i]) % P == 0
                for j0, e in enumerate(E):
                    T[j0].append(prod(b**v * c ** (D - v) for b, c, v in zip(B, C, e)))
            val = det(T)
            multiplier = prod(Z) ** m * prod(
                prod(y**v for y, v in zip(Y, e)) for e in E
            )
            lost = gcd(multiplier, X**w)
            assert val % (P**w) == 0 and (val * multiplier) % (X**w) == 0
            assert val % ((X**w // lost) * P**w) == 0
            counts[0] += 1
            counts[1] += val != 0
            counts[2] += lost > 1
    print("Determinants, nonzero, nontrivial cancellation", *counts)


def derivative(poly, index):
    result = {}
    for e, a in poly.items():
        if e[index]:
            v = list(e)
            v[index] -= 1
            result[tuple(v)] = a * e[index]
    return result


def value(poly, X):
    return sum(a * prod(z**v for z, v in zip(X, e)) for e, a in poly.items())


def evaluate_mod(poly, X, p):
    return (
        sum(a * prod(pow(z, v, p) for z, v in zip(X, e)) for e, a in poly.items()) % p
    )


def pivots(rng):
    # The product (x0 x1 - x2 x3)^2 (x4 x5 - x6 x7).
    poly = {}
    for i, j in product(range(3), range(2)):
        e = (i, i, 2 - i, 2 - i, j, j, 1 - j, 1 - j)
        poly[e] = (-1) ** (3 - i - j) * comb(2, i)
    candidates = []
    for i in range(8):
        for j in range(i, 8):
            J = derivative(derivative(poly, i), j)
            if not J:
                continue
            candidates.append(J)
    tests = 0
    Q = 7 * 11 * 13
    pool = [v for v in range(-25, 26) if gcd(v, Q) == 1]
    for _ in range(75):
        X = [F(rng.choice(pool), rng.choice(pool)) for _ in range(8)]
        for i in [0, 4]:
            X[i + 3] = X[i] * X[i + 1] / X[i + 2]
        assert value(poly, X) == 0
        assert all(value(derivative(poly, i), X) == 0 for i in range(8))
        assert all(value(J, X) == 0 for J in candidates)
        for i in range(8):
            J = next(J for J in candidates if value(derivative(J, i), X))
            for ref in range(8):
                if ref == i:
                    continue
                x = [z / X[ref] for z in X]
                assert value(J, x) == 0 and value(derivative(J, i), x)
                xs = [z.numerator * pow(z.denominator, -1, Q) % Q for z in x]
                crt = [0]
                modulus = 1
                for p in [7, 11, 13]:
                    assert evaluate_mod(derivative(J, i), xs, p) != 0
                    roots = [
                        v
                        for v in range(p)
                        if evaluate_mod(J, xs[:i] + [v] + xs[i + 1 :], p) == 0
                    ]
                    assert xs[i] % p in roots and len(roots) <= 2
                    crt = [
                        v + t * modulus
                        for v in crt
                        for t in range(p)
                        if (v + t * modulus) % p in roots
                    ]
                    modulus *= p
                    tests += 1
                assert xs[i] in crt and len(crt) <= 8
    print("Singular normalized pivot specializations", tests)


def footprints():
    count = classes = 0
    for p in [3, 5, 7]:
        for B in range(1, 4):
            if B >= p:
                continue
            size = 0
            for v in product(range(p), repeat=6):
                size += sum(x >= B for x in v) < 5
                count += 1
            assert size == sum(
                comb(6, j) * (p - B) ** j * B ** (6 - j) for j in range(5)
            )
            assert size <= 15 * B**2 * p**4
        # Every five-variable projection has a nontrivial quadratic relation.
        grid = [
            v
            for v in product(range(1, p), repeat=6)
            if v[0] * v[1] % p == v[2] * v[3] % p == v[4] * v[5] % p
        ]
        assert len(grid) == (p - 1) ** 4
        for rows in combinations(range(6), 5):
            pairs = [q for q in [(0, 1), (2, 3), (4, 5)] if set(q) <= set(rows)]
            (i, j), (a, b) = pairs
            assert all((v[i] * v[j] - v[a] * v[b]) % p == 0 for v in grid)
        classes += len(grid)
    print("Footprint monomials, extremal classes", count, classes)


def ratios(rng):
    tests = losses = 0
    for Q in (2, 6, 35, 77, 7 * 11 * 13):
        for _ in range(20):
            pool = [v for v in range(1, 60) if gcd(v, Q) == 1]
            X, Z, Zp = [rng.choice(pool) for _ in range(3)]
            groups = {}
            for _ in range(160):
                Y = rng.choice(pool)
                b = rng.choice(pool)
                bp = rng.choice(pool)
                B = b * Z + X * Q * rng.randint(-10, 10)
                Bp = bp * Zp + X * Q * rng.randint(-10, 10)
                C = b * Y
                Cp = bp * Y
                a = B * Cp
                c = C * Bp
                d = gcd(a, c)
                assert (a * Zp - c * Z) % X == 0
                e = gcd(B, Bp)
                assert (a // d * gcd(B // e, C)) % (B // e) == 0
                groups.setdefault(a * pow(c, -1, Q) % Q, []).append((a // d, c // d, d))
            for group in groups.values():
                for (a, c, d), (a2, c2, d2) in pairwise(group):
                    diff = a * c2 - a2 * c
                    assert diff % Q == 0
                    assert (d * d2 * Zp * diff) % (Q * X) == 0
                    tests += 1
                    losses += diff % (Q * X) != 0
    print("Reduced-ratio determinants, nontrivial modulus losses", tests, losses)


if __name__ == "__main__":
    rng = Random(70424)
    parameters()
    determinants(rng)
    pivots(rng)
    footprints()
    ratios(rng)
