"""Exact finite tests of the complementary-minor argument."""

from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def multiply(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            key = (i + k, j + l)
            out[key] = out.get(key, 0) + x * y
    return {key: v for key, v in out.items() if v}


def curve(e, d, slope, offset, scale):
    # (X+d)(Y-slope X-offset)^e - scale^e
    out = {(0, 0): d, (1, 0): 1}
    for _ in range(e):
        out = multiply(out, {(0, 1): 1, (1, 0): -slope, (0, 0): -offset})
    out[0, 0] = out.get((0, 0), 0) - scale**e
    return out


def substitute(f, x_image, y_image):
    result = {}
    for (i, j), z in f.items():
        term = {(0, 0): z}
        for _ in range(i):
            term = multiply(term, x_image)
        for _ in range(j):
            term = multiply(term, y_image)
        for key, v in term.items():
            result[key] = result.get(key, 0) + v
    return {key: v for key, v in result.items() if v}


def monomials(H, K):
    return [(i, j) for j in range(K + 1) for i in range(H - j + 1)]


def det(rows):
    a = [row.copy() for row in rows]
    n = len(a)
    sign = divisor = 1
    for i in range(n - 1):
        if not a[i][i]:
            j = next((k for k in range(i + 1, n) if a[k][i]), None)
            if j is None:
                return 0
            a[i], a[j] = a[j], a[i]
            sign = -sign
        pivot = a[i][i]
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                q, r = divmod(pivot * a[j][k] - a[j][i] * a[i][k], divisor)
                assert not r
                a[j][k] = q
        divisor = pivot
    return sign * a[-1][-1]


def scalar(monos, small, rows, poly, e):
    # Matrix for multiplication, then test each image column by evaluation.
    d = [[poly.get((i - k, j - l), 0) for k, l in small] for i, j in monos]
    for row in rows:
        for col in zip(*d):
            assert sum(u * v for u, v in zip(row, col)) == 0
    assert gcd(*poly.values()) == 1
    n = len(monos)
    r = len(small)
    # The coefficient of XY^e in the three polynomials is nonzero.
    fixed = tuple(monos.index((i + 1, j + e)) for i, j in small)
    assert fixed == tuple(sorted(fixed))

    def minors(excluded):
        keep = [i for i in range(n) if i not in excluded]
        u = det([[row[i] for i in keep] for row in rows])
        v = det([d[i] for i in excluded])
        return u, v * (-1) ** sum(keep)

    a, b = minors(fixed)
    assert b and a and a % b == 0
    h = a // b
    checks = 0
    if n <= 10:
        for excluded in combinations(range(n), r):
            u, v = minors(excluded)
            assert u == h * v
            checks += 1
    else:
        for i in range(n):
            if i in fixed:
                continue
            excluded = tuple(sorted((i,) + fixed[1:]))
            u, v = minors(excluded)
            assert u == h * v
            checks += 1
    return abs(h), checks


def example(e, H, K, W, scale):
    B = monomials(H, K)
    C = monomials(H - e - 1, K - e)
    r = len(C)
    m = len(B) - r
    i_delta, j_delta = [sum(z[k] for z in B) - sum(z[k] for z in C) for k in range(2)]
    T = 11
    slope, offset, d = -e - 1, W + 2, 1 - e
    F0 = curve(e, d, slope, offset + scale, scale)
    Ft = substitute(F0, {(1, 0): T}, {(0, 1): 1})
    Fw = substitute(F0, {(1, 0): 1}, {(1, 0): slope, (0, 0): offset, (0, 1): W})
    content = gcd(*Fw.values())
    assert content == scale**e
    Fw = {k: v // content for k, v in Fw.items()}
    p = 43
    A, Ac, At = [], [], []
    for j in range(m):
        t = 1 + p * j
        x = t**e - d
        L = slope * x + offset
        c = t * (W // scale)
        y = c * (L + scale) + W
        assert c % p and (y - c * L) % W == 0
        reduced = (y - c * L) // W
        assert e * (x + d) * (y - c * (L + scale)) ** (e - 1) % p
        row = [x**a * y**b * c ** (K - b) for a, b in B]
        A.append(row)
        Ac.append([x**a * reduced**b * c ** (K - b) for a, b in B])
        At.append([T ** (H - a) * z for (a, b), z in zip(B, row)])
    h, n1 = scalar(B, C, A, F0, e)
    hc, n2 = scalar(B, C, Ac, Fw, e)
    ht, n3 = scalar(B, C, At, Ft, e)
    assert hc * W**j_delta == h * content**r
    assert ht * T**i_delta == h * T ** (H * m)
    assert h % p ** comb(m, 2) == 0
    return n1 + n2 + n3, h % p ** (comb(m, 2) + 1) != 0


def examples():
    cases = checks = exact = 0
    for e in (1, 2, 3):
        for H, K in ((e + 1, e), (e + 2, e), (e + 2, e + 1)):
            for W in (4, 6, 9, 10):
                for scale in range(1, W + 1):
                    if W % scale:
                        continue
                    count, sharp = example(e, H, K, W, scale)
                    cases += 1
                    checks += count
                    exact += sharp
    print("examples, paired minors, exact regular prime orders", cases, checks, exact)


def exponents():
    checks = 0
    for j in range(219, 227):
        mu = F(j, 100)
        for i in range(60, 101):
            beta = F(i, 100)
            E = mu - 2 * beta
            xi = 1 - beta + F(1, 20000)
            gap = (3 * E**2 - 2 * mu * xi - xi**2) / (8 * xi)
            assert gap > 0
            for e in range(1, 7):
                for q in range(e, 4 * e + 1):
                    R = F(q, e)
                    Z = max(R, E / xi)
                    A = E * Z - xi * Z**2 / 2 - (E * R + beta) / 2 + xi * (R**2 - R) / 2
                    assert A >= gap
                    checks += 1
    print("exponent comparisons", checks)


if __name__ == "__main__":
    examples()
    exponents()
