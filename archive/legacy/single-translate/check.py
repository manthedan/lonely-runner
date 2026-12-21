"""Finite identities for the translated-progression comparison. Run with assertions enabled."""

import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import gcd
from pathlib import Path


def direct(N, speeds, radii, Q, H):
    cuts = {F(0), F(1)}
    for v, r in zip(speeds, radii):
        for j, sign in product(range(v + 1), [-1, 1]):
            t = F(N * j + sign * r, N * v)
            if 0 < t < 1:
                cuts.add(t)
    cuts = sorted(cuts)
    ans = Counter()
    for left, right in pairwise(cuts):
        t = (left + right) / 2
        n = [round(t * v) for v in speeds]
        if all(abs(N * (t * v - m)) < r for v, m, r in zip(speeds, n, radii)):
            ell = Q * (n[2] - n[0]) - H * (n[1] - n[0])
            ans[ell] += right - left
    return ans


def mesh(N, vx, g, c, Q, H, radii, ell):
    d = gcd(vx, c)
    X, B = vx // d, g * c // d
    j0 = -ell * X * pow(H, -1, Q) % Q
    theta = F(j0, Q)
    total = F(0)
    bound = 1 + (B * radii[0] * Q + X * sum(radii[:2])) // (N * Q)
    for i in range(-bound - 1, bound + 1):
        intercept = F(N, B) * (i + theta)
        slope = F(X, B * Q)
        centers = [intercept, intercept, intercept - F(N * ell, Q)]
        slopes = [slope, slope + 1, slope + F(H, Q)]
        left = max((-r - t) / a for r, t, a in zip(radii, centers, slopes))
        right = min((r - t) / a for r, t, a in zip(radii, centers, slopes))
        total += max(0, right - left)
    return total / (N * B * Q)


def check_mesh():
    tests = nonzero = both = 0
    for N, (A, g), (x, z, y) in product(
        [5, 7, 11],
        [(0, 1), (-2, 3), (1, 4), (2, 5), (4, 3), (1, 3)],
        combinations(range(1, 8), 3),
    ):
        q, h = y - x, z - x
        c = gcd(q, h)
        Q, H = q // c, h // c
        speeds = [A + g * i for i in (x, y, z)]
        radii = [1 + (i % 2) for i in (x, y, z)]
        by_intervals = direct(N, speeds, radii, Q, H)
        # |ell| <= 2 max(radii) Q/N by convexity of the endpoint errors.
        for ell in range(-Q, Q + 1):
            val = mesh(N, speeds[0], g, c, Q, H, radii, ell)
            assert val == by_intervals[ell]
            tests += 1
            nonzero += ell != 0 and val != 0
            both += ell != 0 and val != 0 and gcd(speeds[0], c) > 1
    assert both > 0
    print(
        "Exact integrals, nonzero determinant contributions, nontrivial multiplicity",
        tests,
        nonzero,
        both,
    )


def prime_parts(Q, s):
    a, b = 1, Q
    while (p := gcd(b, s)) > 1:
        b //= p
        a *= p
    return a, b


def check_lifts():
    lifts = split = nontrivial = 0
    for Q in range(2, 24):
        for H in range(1, Q):
            if gcd(Q, H) > 1:
                continue
            inv = pow(H, -1, Q)
            for g, c, vx, ell in product(
                range(1, 5), range(1, 6), range(1, 10), [-2, 1, 3]
            ):
                if gcd(vx, g) > 1:
                    continue
                d = gcd(vx, c)
                B, X = g * c // d, vx // d
                Z = X + B * H
                j = (-ell * X * inv) % Q
                m0 = (-ell * inv) % Q
                residues = Counter(
                    vx * (m0 + k * Q) % (g * c * Q) for k in range(g * c)
                )
                assert residues == Counter({d * (j + Q * i): d for i in range(B)})
                assert gcd(j, Q) == gcd(ell * X, Q)
                assert gcd(j - ell * B, Q) == gcd(ell * Z, Q)
                lifts += 1
                Q0, R = prime_parts(Q, c * ell * B * X * Z)
                assert gcd(Q0, R) == 1 and gcd(R, d * g) == 1
                if R > 1:
                    nu = Z * pow(X, -1, R) % R
                    assert gcd(nu - 1, R) == 1
                    assert (j * (nu - 1) + ell * B) % R == 0
                    assert (j * (Z - X) + ell * B * X) % R == 0
                    split += Q0 > 1
                    nontrivial += Q0 > 1 and d > 1
    assert nontrivial > 0
    print(
        "Lift multisets, two moduli, with nontrivial multiplicity",
        lifts,
        split,
        nontrivial,
    )


def check_matrices():
    trace = twists = 0
    for D in range(2, 27):
        units = [x for x in range(D) if gcd(x, D) == 1]
        inv = {x: pow(x, -1, D) for x in units}
        for j in range(D):
            valid = [w for w in units if (w + j) % D in inv]
            for w, v in product(valid, repeat=2):
                coef = inv[w] - inv[(w + j) % D] - inv[v] + inv[(v + j) % D]
                for b in (0, 1, 4):
                    R = D // gcd(b * j, D)
                    assert (b * coef % D == 0) == ((w - v) * (w + v + j) % R == 0)
                    trace += 1
        for a, u in product(units, repeat=2):
            row = sorted(
                (v * inv[u] % D, a * u * inv[(v - u) % D] % D)
                for v in units
                if (v - u) % D in inv
            )
            expected = sorted(
                ((j + a) * inv[j] % D, j) for j in units if (j + a) % D in inv
            )
            assert row == expected
            twists += 1
    print("Trace congruences, twisted rows", trace, twists)


def divisors(n):
    return [i for i in range(1, n + 1) if n % i == 0]


def sieve_steps(R, D):
    primes = [p for p in divisors(R) if D % p and len(divisors(p)) == 2]
    out = [(1, 1, 1)]
    for p in primes:
        out += [(x * h, y * k, -mu) for x, y in ((p, 1), (1, p)) for h, k, mu in out]
    return out


def check_primitive():
    tests = many = 0
    for R in range(2, 25):
        for D, Q0 in product(divisors(R), range(1, 5)):
            if gcd(Q0, R) > 1:
                continue
            Q = Q0 * R
            for a, j0, I in product(
                (-3, 1, 2, 5), range(Q0), (range(-7, 5), range(1, 17), range(-2, 2))
            ):
                if gcd(a, R) > 1:
                    continue
                # Collect the coefficient vector on units modulo D before applying a character.
                left, right = Counter(), Counter()
                for j in range(R):
                    if gcd(j * (j + a), R) == 1:
                        left[(j + a) * pow(j, -1, D) % D] -= len(I)
                for j in I:
                    if j % Q0 == j0 and gcd(j * (j + a), R) == 1:
                        left[(j + a) * pow(j, -1, D) % D] += Q
                steps = sieve_steps(R, D)
                for h, k, mu in steps:
                    m = Q0 * h * k
                    rs = [
                        i
                        for i in range(m)
                        if i % Q0 == j0 and i % h == 0 and (i + a) % k == 0
                    ]
                    assert len(rs) == 1 and Q % (m * D) == 0
                    for j in range(D):
                        if gcd(j * (j + a), D) == 1:
                            right[(j + a) * pow(j, -1, D) % D] -= (
                                len(I) * mu * (Q // (m * D))
                            )
                    for j in I:
                        if j % m == rs[0] and gcd(j * (j + a), D) == 1:
                            right[(j + a) * pow(j, -1, D) % D] += Q * mu
                assert left == right
                tests += 1
                many += len(steps) > 3
    assert many > 0
    print("Primitive coefficient identities, two or more removed primes", tests, many)


def check_products():
    exact = unit = unequal = 0
    for a in range(-7, 8):
        if a == 0:
            continue
        js = [j for j in range(-12, 13) if j not in [0, -a]]
        values = defaultdict(list)
        for j, k in product(js, repeat=2):
            p, q = (j + a) * (k + a), j * k
            b = F(p, q)
            u, v = b.numerator, b.denominator
            if b == 1:
                assert j + k == -a
                unit += 1
            else:
                assert ((u - v) * j - a * v) * ((u - v) * k - a * v) == a * a * u * v
                exact += 1
            values[b].append((p, q))
        for pairs in values.values():
            p, q = pairs[0]
            for r, s in pairs:
                assert p * s - r * q == 0
        for b, c in combinations(values, 2):
            p, q = values[b][0]
            r, s = values[c][0]
            h = p * s - r * q
            assert h != 0
            for D in [7, 12]:
                if gcd(p * q * r * s, D) == 1:
                    assert ((p * pow(q, -1, D) - r * pow(s, -1, D)) % D == 0) == (
                        h % D == 0
                    )
            unequal += 1
    print(
        "Ratio products, product one, distinct rational products", exact, unit, unequal
    )


def check_scaled():
    cells = products = spacings = 0
    for A, g in product(range(-4, 9), range(1, 10)):
        if gcd(A, g) > 1:
            continue
        vs = [A + g * i for i in range(1, 14) if A + g * i > 0]
        ns = []
        for v, w in product(vs, repeat=2):
            assert (v * w - A * A) % g == 0
            ns.append((v * w - A * A) // g)
            products += 1
        assert max(ns) - min(ns) <= 2 * max(vs) * 13
        for D0 in range(2, 9):
            fs = sorted(
                F((g * u) % D, D)
                for D in range(D0, 2 * D0)
                if gcd(g, D) == 1
                for u in range(D)
                if gcd(u, D) == 1
            )
            if not fs:
                continue
            assert all(
                y - x >= F(1, 4 * D0 * D0) for x, y in zip(fs, fs[1:] + [fs[0] + 1])
            )
            spacings += len(fs)
        for d, b, V in product(range(1, 6), range(1, 12), [7, 19, 80]):
            l = b // gcd(b, d)
            members = [v for v in vs if d * v % b == 0 and d * v <= b * V]
            if members:
                assert gcd(l, g) == 1
                assert len(members) <= 1 + min(F(V, g), F(13, l))
                assert max(vs) <= l * V + 13 * g
                cells += 1
    print(
        "Product lifts, frequency spacings, grid intersections",
        products,
        spacings,
        cells,
    )


def check_profiles(path):
    rows = [list(map(int, row.split())) for row in path.read_text().splitlines()]
    coeffs = [row[-3:] for row in rows if len(row) == 21]
    assert len(coeffs) == 10
    assert min(beta for _, beta, _ in coeffs) == 6732486
    assert all(x >= 0 for row in coeffs for x in row)
    print("Rows with nonnegative coefficients", len(coeffs))


if __name__ == "__main__":
    check_mesh()
    check_lifts()
    check_matrices()
    check_primitive()
    check_products()
    check_scaled()
    check_profiles(
        Path(sys.argv[1] if len(sys.argv) > 1 else "../positive-grid/common.txt")
    )
