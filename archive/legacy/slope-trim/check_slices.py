"""Exact tests of the two-row projection, line coincidences and exponent bounds."""

from collections import Counter
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def dot(a, b):
    return sum(i * j for i, j in zip(a, b))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def project(r, x):
    return tuple(dot(row, x) for row in r)


def independent_rows():
    vectors = [v for v in product(range(-1, 2), repeat=3) if v > (0, 0, 0)]
    return [r for r in combinations(vectors, 2) if any(cross(*r))]


def residues():
    # Three saturated column subgroups, with a cyclic cokernel for P.
    tests = lifts = singleton = 0
    for order in (1, 2, 6, 10):
        P = ((1, 2, 0), (0, 1, -1), (0, 0, order))
        det = dot(P[0], cross(P[1], P[2]))
        adj = tuple(zip(cross(P[1], P[2]), cross(P[2], P[0]), cross(P[0], P[1])))
        for q in range(2, 10):
            box = list(product(range(q), repeat=3))
            for cols in (
                ((1, 0, 0), (0, 1, 0)),
                ((1, 1, 2), (1, 0, -1)),
                ((2, 3, 5), (3, 5, 8)),
            ):
                assert gcd(*cross(*cols)) == 1
                allowed = {
                    tuple((u * a + v * b) % q for a, b in zip(*cols))
                    for u, v in product(range(q), repeat=2)
                }
                assert len(allowed) == q * q
                valid = [
                    j for j in box if tuple(t % q for t in project(P, j)) in allowed
                ]
                for r in independent_rows():
                    (a, b), (c, d) = [project(r, project(adj, col)) for col in cols]
                    kernel_bound = gcd(det, q) ** 3 * gcd(a * d - b * c, q) ** 2
                    fibers = Counter(tuple(t % q for t in project(r, j)) for j in valid)
                    assert 1 <= max(fibers.values()) <= kernel_bound
                    assert len(set(fibers.values())) == 1
                    tests += 1
                    lifts += len(valid)
                    singleton += max(fibers.values()) == 1
    print("residue tests, lifted normals, injective cases", tests, lifts, singleton)


def primitive(x):
    divisor = gcd(*x)
    if next(t for t in x if t) < 0:
        divisor = -divisor
    return tuple(t // divisor for t in x)


def line_pairs():
    # The base point moves along an integral normal to the coordinate plane.
    # Two different hyperplanes agree there as lines for at most one base point.
    pairs = repeated = transverse = 0
    for r in independent_rows():
        normal = cross(*r)
        groups = {}
        for j in product(range(-1, 2), repeat=3):
            m = project(r, j)
            if not any(m):
                continue
            for z in range(-2, 3):
                lines = set()
                for b in range(-4, 5):
                    lines.add((b, primitive((*m, z - b * dot(j, normal)))))
                groups.setdefault(primitive(m), []).append((primitive((*j, z)), lines))
        for group in groups.values():
            for (left, first), (right, second) in combinations(group, 2):
                common = len(first & second)
                if left == right:
                    assert common == 9
                    repeated += 1
                else:
                    assert common <= 1
                    transverse += common
                pairs += 1
    assert repeated and transverse
    print(
        "projected pairs, repeated hyperplanes, single coincidences",
        pairs,
        repeated,
        transverse,
    )


def exponents(n, s, plane):
    # Units of 1/n. The limiting exponents only, without the positive margins.
    checks = ties = denominators = 0
    for h in range((s + 2) // 3, n + 1):
        for B in range(3 * h - s + 1):
            e = 3 * h - s - B
            for b in product(range(min(h, B) + 1), repeat=3):
                if sum(b) > 2 * B or sum(b) - max(b) < B:
                    continue
                q = sorted(h - t for t in b)
                assert q[2] + q[1] > e
                denominators += 1
            for u in range(h, n + 1):
                p = 2 * (u - h) + 2 * B
                for k, lam, alpha in product(range(u + 1), range(e + 1), (0, 1, n)):
                    T = 2 * u + B + alpha
                    Z = 2 * u + k + B
                    P = 2 * s + 2 * k - u - alpha
                    L = e + lam + Z
                    A = e - lam + (p if plane else max(p, Z - s - k))
                    first = L - P - T
                    second = 2 * L + A - P - 3 * T
                    heavy = L + A - P + s + k - lam - 2 * T
                    assert first <= 7 * n - 4 * s < 0
                    assert second <= 0
                    assert heavy < 0
                    if second == 0:
                        assert h == u == n and B == alpha == 0 and lam == e
                        ties += 1
                    checks += 1
    assert checks and ties and denominators
    label = "plane" if plane else "general"
    print(
        label,
        "denominator cases, exponent tests, limiting ties",
        denominators,
        checks,
        ties,
    )


def sharpen():
    # Work on the endpoint 11/6, in units of 1/36. Here v is the exponent
    # of the reciprocal covolume after projection, k=u-v.
    n, s = 36, 66
    single = small = short = incidences = ties = 0
    for h in range(s // 2 + 1, n + 1):
        for B in range(2 * h - s):
            sigma = 2 * h - s - B
            e = h + sigma
            for delta in range(sigma):
                lam = e - delta
                assert e + delta < s
                for u in range(h, n + 1):
                    p, T = 2 * (u - h) + 2 * B, 2 * u + B
                    for v in range(u + 1):
                        k = u - v
                        Z, P = 2 * u + k + B, 2 * s + 2 * k - u
                        L = e + lam + Z
                        A = p + 2 * delta
                        assert L - P < T
                        assert 2 * L + A - P - 3 * T <= 11 * n - 6 * s
                        assert L + A - P + s + k - lam < 2 * T
                        incidences += 1
                        ties += 2 * L + A - P == 3 * T
                        for ell in range(v + 1):
                            D = max(0, v - 2 * ell)
                            L1 = L - 2 * (v - ell)
                            assert D + delta + p < T
                            assert D + L1 - P < T
                            assert 3 * D + 2 * L1 + delta + p - P <= 3 * T
                            single += 1
                        for b in range(B + 1):
                            q, q2 = h - b, h - B + b
                            if 3 * v <= n:
                                assert 3 * v + 4 * e - q + B + p < 3 * h + 2 * u
                                small += 1
                                continue
                            assert 2 * q - e - delta > 2 * sigma
                            for ell in range(v + 1):
                                D = max(0, v - 2 * ell)
                                for other in range(min(ell, v - ell) + 1):
                                    bound = D + e + delta - q + ell
                                    bound += max(other, v - q2) + B + 3 * k
                                    assert bound <= Z - sigma + delta
                                    short += 1
    assert min(single, small, short, incidences, ties) > 0
    print("one direction, small volume, short normals", single, small, short)
    print("sharpened incidence tests, limiting ties", incidences, ties)


residues()
line_pairs()
exponents(21, 39, False)
exponents(18, 33, True)
sharpen()
