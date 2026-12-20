"""Exact checks on two observations at a common sample."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd


def representative(x, q):
    return (x + q // 2) % q - q // 2


def fractions_in_band(D):
    return [
        (r, d)
        for d in range(D, 2 * D)
        for r in range(-2 * D + 1, 2 * D)
        if D <= abs(r) and gcd(d, r) == 1
    ]


def check_edges():
    nroots = naccept = ndiag = ntrans = nlong = nneg = nvectors = 0
    for D in [1, 2, 3, 4]:
        edges = fractions_in_band(D)
        for s in [(1,), (-1,), (11, 29), (101, -201), (203, 401, 600), (1, 0, 67)]:
            assert gcd(*s) == 1
            for q in (3, 17, 37, 97, 101, 149, 200, 201):
                for u in [1, -1, q // 2]:
                    for d in range(D, 2 * D):
                        # gamma = shift/192 - d*u*s/q. The half width is 1/96.
                        shift = tuple((u + d + j) % 3 - 1 for j in range(len(s)))
                        seen = {}
                        for r, d0 in edges:
                            if d != d0:
                                continue
                            for a, b in edges:
                                w = r * b - d * a
                                n = 0
                                for j in range(abs(a)):
                                    nroots += 1
                                    # u'=(r*u/q+j)/a, second multiplier denominator b.
                                    num = [
                                        192 * b * (r * u + j * q) * v
                                        - 192 * d * u * a * v
                                        + e * q * a
                                        for v, e in zip(s, shift)
                                    ]
                                    q2 = 192 * q * abs(a)
                                    rem = [representative(t, q2) for t in num]
                                    if any(96 * abs(z) > q2 for z in rem):
                                        continue
                                    n += 1
                                    naccept += 1
                                    nneg += a < 0
                                    Z = [
                                        (t - e) // (192 * q * a)
                                        for t, e in zip(num, rem)
                                    ]
                                    z = tuple(
                                        a * val - b * j * v for val, v in zip(Z, s)
                                    )
                                    assert all(
                                        192 * (w * u * v - t * q) == e - sh * q * a
                                        for v, t, e, sh in zip(s, z, rem, shift)
                                    )
                                    assert all(
                                        96 * abs(w * u * v - t * q) <= 2 * abs(a) * q
                                        for v, t in zip(s, z)
                                    )
                                    assert seen.setdefault(w, z) == z
                                    assert all(
                                        (t + b * j * v) % a == 0 for t, v in zip(z, s)
                                    )
                                    minors = [
                                        s[i] * z[k] - s[k] * z[i]
                                        for i, k in combinations(range(len(s)), 2)
                                    ]
                                    assert all(delta % a == 0 for delta in minors)
                                    assert w + d * a == b * r != 0
                                    if w == 0:
                                        assert (r, d) == (a, b)
                                        ndiag += 1
                                    elif any(minors):
                                        ntrans += 1
                                    else:
                                        i = next(i for i, v in enumerate(s) if v)
                                        k = z[i] // s[i]
                                        assert tuple(k * v for v in s) == z
                                        assert (
                                            96 * max(map(abs, s)) * abs(w * u - q * k)
                                            <= 2 * abs(a) * q
                                        )
                                        nlong += 1
                                assert n <= 1
                        nvectors += len(seen)
    assert naccept == ndiag + ntrans + nlong
    print("Preimages, retained, negative second numerator", nroots, naccept, nneg)
    print(
        "Equal, transverse, longitudinal, differences", ndiag, ntrans, nlong, nvectors
    )
    assert min(ntrans, nlong, nneg) > 0


def check_preimages():
    tests = roots = 0
    for a in range(-8, 9):
        if a == 0:
            continue
        for l in range(-5, 6):
            if not l:
                continue
            for tau in (Fraction(0), Fraction(5, 17), Fraction(-1, 7)):
                counts = defaultdict(int)
                for j in range(abs(a * l)):
                    t = ((tau + j) / (a * l)) % 1
                    assert (a * l * t - tau) % 1 == 0
                    counts[(l * t) % 1] += 1
                    roots += 1
                assert counts == {((tau + j) / a) % 1: abs(l) for j in range(abs(a))}
                tests += 1
    print("Root laws, points", tests, roots)


def check_areas():
    tests = two = one = 0
    for q in range(2, 26):
        for a in range(1, q):
            for radius in (1, 2, 5, 8, 12):
                for tol in (1, 2, 3, 5, 7):
                    pts = [
                        (w, z)
                        for w in range(-radius, radius + 1)
                        for z in range(
                            (a * w - tol + q - 1) // q, (a * w + tol) // q + 1
                        )
                        if w or z
                    ]
                    tests += 1
                    if not pts:
                        continue
                    u, v = pts[0]
                    if any(u * z != v * w for w, z in pts):
                        assert len(pts) * q <= 8 * tol * radius
                        two += 1
                    else:
                        g = gcd(u, v)
                        assert len(pts) * abs(u) <= 2 * radius * g
                        assert len(pts) * abs(a * u - q * v) <= 2 * tol * g
                        one += 1
    print("Area tests, rank two, rank one", tests, two, one)


if __name__ == "__main__":
    check_preimages()
    check_edges()
    check_areas()
