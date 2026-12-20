"""Finite calculations for the auxiliary prime and the compression."""

from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def projective(r, p):
    for place in range(r):
        for tail in product(range(p), repeat=r - place - 1):
            yield (0,) * place + (1,) + tail


def dot(v, w):
    return sum(x * y for x, y in zip(v, w, strict=True))


def aligned():
    cases = survive = mismatch = transports = 0
    for r, p, q, ell in ((2, 5, 7, 3), (2, 7, 3, 2), (3, 2, 3, 5)):
        hp = list(projective(r, p))
        hq = list(projective(r, q))
        he = list(projective(r, ell))
        for v in product(range(-2, 3), repeat=r):
            if gcd(*v) != 1 or next(x for x in v if x) < 0:
                continue
            inside_p = [dot(v, h) % p == 0 for h in hp]
            assert sum(inside_p) == (p ** (r - 1) - 1) // (p - 1)
            for h, b in product(hp, hq):
                cases += 1
                on_p = dot(v, h) % p == 0
                on_q = all(
                    (x * j - y * i) % q == 0
                    for x, i in zip(v, b, strict=True)
                    for y, j in zip(v, b, strict=True)
                )
                t = next(i for i, x in enumerate(b) if x)
                assert b[t] == 1

                def member(m, v=v, h=h, p=p, q=q, t=t, b=b):
                    return dot(tuple(m * x for x in v), h) % p == 0 and all(
                        (m * x - m * v[t] * j) % q == 0
                        for x, j in zip(v, b, strict=True)
                    )

                first = next(m for m in range(1, p * q + 1) if member(m))
                assert first == (1 if on_p else p) * (1 if on_q else q)
                assert member(q) == on_p
                survive += on_p
                mismatch += first == p * q
                for g in he:
                    transports += 1
                    assert (dot(v, g) % ell == 0) == (
                        dot(tuple(first * x for x in v), g) % ell == 0
                    )
    assert survive and mismatch
    print("Alignment", cases, survive, mismatch, transports)


def rank_two():
    cases = raw = prim = no_first = 0
    for p, q, ell in ((7, 11, 5), (11, 17, 3), (17, 19, 7)):
        for h in projective(2, p):
            points = [
                (x, y)
                for x in range(-p, p + 1)
                for y in range(-p, p + 1)
                if (x, y) > (0, 0) and dot((x, y), h) % p == 0
            ]

            def norm2(v):
                return v[0] ** 2 + v[1] ** 2

            a = min(points, key=norm2)
            d = norm2(a)
            assert gcd(*a) == 1
            b = next(
                (x, y)
                for x, y in product(range(-p, p + 1), repeat=2)
                if a[0] * y - a[1] * x == p
            )
            for g in projective(2, ell):
                c, e = dot(g, a) % ell, dot(g, b) % ell
                assert c or e
                for R in (2, 5, 7):
                    cases += 1
                    no_first += c == 0
                    assert R * R < p * q
                    s = isqrt(d * R * R) // p
                    count = 0

                    for w in points:
                        if norm2(w) >= R * R or dot(g, w) % ell:
                            continue
                        raw += 1
                        m0 = w[0] * b[1] - w[1] * b[0]
                        n0 = a[0] * w[1] - a[1] * w[0]
                        assert m0 % p == n0 % p == 0
                        m, n = m0 // p, n0 // p
                        assert abs(n) <= s and (c * m + e * n) % ell == 0
                        if not c:
                            assert n % ell == 0
                        else:
                            assert m % ell == (-n * e * pow(c, -1, ell)) % ell
                        if gcd(m, n) == 1:
                            count += 1
                            prim += 1
                    # S = R a_1/p and a_1 = sqrt(d).
                    excess = F(count - 1) - F(2 * R * R, ell * p)
                    assert excess <= 0 or excess**2 <= F(d * R * R, p * p)
    assert prim < raw and no_first
    print("Rank two", cases, raw, prim, no_first)


def weights():
    products = first = tilts = 0
    for p, k in ((7, 2), (7, 3), (11, 5), (19, 5), (29, 13)):
        t = F(k, p)
        assert F(1, 4) <= t <= F(1, 2)
        for n in range(6):
            for rs in product((2, 3, 5), repeat=n):
                products += 1
                pr_l = pr_k = F(1)
                for r in rs:
                    pr_l *= F(p ** (r - 1) - 1, p**r - 1)
                    pr_k *= t * (F(k ** (r - 1) - 1, k**r - 1) + F(1, k**r))
                assert p**n * pr_l <= 1
                assert p**n * pr_k <= (1 + F(1, k)) ** n

                for r in rs:
                    first += 1
                    assert p ** (n - 1) * pr_l / F(p ** (r - 1) - 1, p**r - 1) <= 1
        for d in range(1, p):
            residues = {(d * j) % p for j in range(p) if j % 3}
            for u in range(1, p):
                tilts += 1
                perm = {(u * j) % p for j in residues}
                assert len(perm) == len(residues)

                def f(i, d=d, u=u):
                    return (i * i + d + u) % 7

                lhs = sum(F(f(i), k) for j in perm for i in range(k))
                assert lhs == F(len(residues), p) * F(p, k) * sum(
                    f(i) for i in range(k)
                )
    print("Weights", products, first, tilts)


def overlap():
    cases = tight = 0
    for L, A in product(range(1, 41), repeat=2):
        if A * 8 < L:
            continue
        for i in range(-8, 9):
            gap = F(L + A, 2) + F(i * L, 32)
            for j in range(4, 9):
                t = F(j, 16)
                width = max(
                    0,
                    min(F(L, 2), gap * t + F(A, 2)) - max(-F(L, 2), gap * t - F(A, 2)),
                )
                assert width >= F(L, 8)
                tight += width == F(L, 8)
                cases += 1
    assert tight
    print("Intervals", cases, tight)


if __name__ == "__main__":
    aligned()
    rank_two()
    weights()
    overlap()
