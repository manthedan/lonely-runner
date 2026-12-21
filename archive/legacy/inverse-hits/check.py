"""Finite checks for inverse hits. Run python3 -IB check.py."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

PRIMES = (2, 3, 5, 7)


def hits(labels, t, radius):
    out = []
    for v in labels:
        n = round(v * t)
        if abs(v * t - n) <= radius:
            out.append((v, n))
    return out


def after_deletion(table):
    return sum(table.values()) - max(table.values(), default=0)


def lifts():
    nh = nd = nb = nu = nv = 0
    for top in (14, 24, 37):
        labels = range((top + 1) // 2, top + 1)
        for a, rad in product(range(41), (F(1, 5), F(1, 9))):
            t = F(a, 41)
            row = hits(labels, t, rad)
            for v, n in row:
                d = F(n, v).denominator
                c = sum(x % d == 0 for x in labels)
                assert F(v, d) >= F(c, 2)
                assert abs(d * t - F(n, v).numerator) <= 2 * rad / c
                nh += 1
            for q in PRIMES:
                branches = [Counter() for _ in range(q)]
                units = 0
                for v, n in row:
                    if v % q == 0:
                        continue
                    j = (-n * pow(v, -1, q)) % q
                    m = (n + j * v) // q
                    assert q * m == n + j * v
                    assert F(m, v) == (F(n, v) + j) / q
                    assert abs(v * (t + j) / q - m) <= rad / q
                    branches[j][F(m, v)] += 1
                    units += 1
                    nb += 1
                total = 0
                for j, branch in enumerate(branches):
                    narrow = Counter(
                        F(n, v) for v, n in hits(labels, (t + j) / q, rad / q)
                    )
                    assert not (branch - narrow)
                    assert after_deletion(narrow) >= after_deletion(branch)
                    total += after_deletion(narrow)
                    nd += 1
                max_mult = max(Counter(F(n, v) for v, n in row).values(), default=0)
                assert total >= units - q * max_mult
                nu += total > 0
                nv += 1
    print("Lifts", nh, nb, nd, nu, nv)


def projections():
    n = nonzero = tight = 0
    for m in range(2, 10):
        for bits in range(1, 2**m - 1):

            def in_set(num, den, bits=bits, m=m):
                return (bits >> ((num // den) % m)) & 1

            var = {}
            for p in PRIMES:
                # Project onto multiples of p by averaging over p equally spaced shifts.
                var[p] = F(
                    sum(
                        sum(in_set(i + j * m, p) for j in range(p)) ** 2
                        for i in range(m)
                    ),
                    m * p * p,
                )
            for p, q in combinations(PRIMES, 2):
                pair = F(
                    sum(in_set(i, q) * in_set(i, p) for i in range(m * p * q)),
                    m * p * q,
                )
                mu = F(bits.bit_count(), m)
                assert (pair - mu**2) ** 2 <= (var[p] - mu**2) * (var[q] - mu**2)
                n += 1
                nonzero += pair != mu**2
                tight += (pair - mu**2) ** 2 == (var[p] - mu**2) * (var[q] - mu**2)
    print("Projections", n, nonzero, tight)


def cross(v, n):
    return tuple(v[j] * n[k] - v[k] * n[j] for j, k in ((1, 2), (2, 0), (0, 1)))


def records():
    pairs = normals = nonzero = common = 0
    for a, b in product(range(1, 14), repeat=2):
        residues = defaultdict(set)
        for i, j in product(range(a), range(b)):
            residues[a * j - b * i].add(i)
        for group in residues.values():
            assert len(group) <= gcd(a, b)
            pairs += 1
    for v in product(range(1, 10), repeat=3):
        mult = Counter()
        g = gcd(*v)
        for n in product(*(range(a) for a in v)):
            m = cross(v, n)
            assert sum(a * b for a, b in zip(v, m)) == 0
            assert all(c % g == 0 for c in m)
            shifted = tuple(i + a // g for a, i in zip(v, n))
            assert m == cross(v, shifted)
            mult[m] += 1
            nonzero += all(m)
            common += all(m) and g > 1
        for number in mult.values():
            assert number <= g
            normals += 1
    print("Records", pairs, normals, nonzero, common)


def directions():
    primitive = [(x, y) for x in range(-3, 4) for y in range(1, 4) if gcd(x, y) == 1]
    settings = lines = restored = mixed = 0
    for a, b in product(range(1, 5), repeat=2):
        for r, s, q in product(range(-2, 3), range(-2, 3), PRIMES):
            if (b * r - a * s) % q == 0:
                continue
            settings += 1
            coefficients = set()
            for j in range(q):
                u, w = r + a * j, s + b * j
                assert gcd(u, w, q) == 1
                slope = (w * pow(u, -1, q)) % q if u % q else None
                coefficients.add(slope)
                lines += 1
                centers = set()
                for x, y in primitive:
                    if (u * x + w * y) % q or a * x + b * y == 0:
                        continue
                    hit = F(u * x + w * y, q * (a * x + b * y))
                    assert hit not in centers
                    centers.add(hit)
                    for k in (-2, 1, 3):
                        v = k * (a * x + b * y)
                        n = k * (u * x + w * y) // q
                        assert F(n, v) == hit
                        restored += 1
                mixed += len(centers) >= 2
            assert len(coefficients) == q
    print("Directions", settings, lines, restored, mixed)


def branches():
    residues = shifts = bounds = changes = 0
    for d, w, u in product(range(1, 28), range(1, 26), range(-5, 6)):
        for g in range(1, d + 1):
            if d % g:
                continue
            actual = sum((u + j * w) % g == 0 for j in range(d))
            assert actual <= d // g * gcd(g, w)
            residues += 1
        for j in range(d):
            z = u + j * w
            f0 = d // gcd(d, z)
            assert sum((k * z) % d == 0 for k in range(1, 44)) == 43 // f0
            shifts += 1

    for L, w, G in product((13, 24, 31), range(1, 60), range(1, 24)):
        total = sum(F(gcd(w, g), g) * (L // g) for g in range(G, L + 1))
        num = sum(w % e == 0 for e in range(1, w + 1))
        assert G * total <= 2 * num * L
        bounds += 1

    for D in range(1, 19):
        ds = [d for d in range(1, D + 1) if D % d == 0]
        for e, c, f0 in product(ds, ds, range(1, 25)):
            f = f0 // gcd(c, f0)
            for t in range(1, 11):
                x = f0 * t
                m = x * (D // e)
                if m % c:
                    continue
                assert (m // c) % f == 0
                changes += 1
    print("Branches", residues, shifts, bounds, changes)


def dimensions():
    total = 0
    for N, h, A, L, B in product(
        range(20, 28), range(2, 9), range(2, 9), range(1, 5), range(2, 5)
    ):
        M = L * A
        Y = N * h
        Q = F(N, L * B)
        sigma = F(L, N * A * A)
        m = Q * sigma
        H = F(Y, M) / Q
        assert m == F(1, A * A * B)
        assert H == F(h * B, A)
        assert m * Y * M * Q * B**3 == N * N * H
        total += 1
    print("Dimensions", total)


if __name__ == "__main__":
    lifts()
    projections()
    records()
    directions()
    dimensions()
    branches()
