"""Finite checks for the harmonic comparison. No third-party imports."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd, lcm, prod


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d != n)


def alpha(ell, T):
    return sum(mobius(ell // j) for j in divisors(ell) if j <= T)


def recombination():
    # Direct and expanded coefficients including nonzero signs and frequency cutoff.
    identities = terms = frequencies = 0
    labels = (4, 5, 7)
    support = tuple(range(-5, 0)) + tuple(range(1, 6))
    for B in product(range(1, 4), repeat=3):
        base = lcm(*B)
        for T in (1, 2, 4):
            direct = Counter()
            expanded = Counter()
            for m in product(support, repeat=3):
                key = gcd(*(r * j for r, j in zip(B, m, strict=True)))
                w = prod((m[i] - 2 * i) ** 2 - 3 for i in range(3))
                freq = sum(x * y for x, y in zip(labels, m, strict=True))
                direct[freq] += w * (key <= T)
                mass = 0
                for ell in divisors(key):
                    h = alpha(ell, T)
                    assert not h or ell == 1 or ell > T
                    a = gcd(ell, base)
                    d = ell // a
                    e = tuple(a // gcd(a, r) for r in B)
                    assert all(
                        d * j == ell // gcd(ell, r) for j, r in zip(e, B, strict=True)
                    )
                    k = tuple(m[i] // (d * e[i]) for i in range(3))
                    assert all(k[i] * d * e[i] == m[i] for i in range(3))

                    newfreq = sum(k[i] * labels[i] * e[i] for i in range(3))
                    assert d * newfreq == freq
                    expanded[d * newfreq] += w * h
                    terms += 1
                    mass += h
                assert mass == (key <= T)
                identities += 1
            assert direct == expanded
            frequencies += len(direct)
    print("Cutoff", identities, terms, frequencies)


def central():
    grids = origins = 0
    for q, v, m in product(range(1, 35), range(1, 24), range(1, 11)):
        row = Counter((m * v * z) % q for z in range(q) if gcd(z, q) == 1)
        lifted = Counter()
        ram = 0
        for d in divisors(q):
            for z in range(0, q, d):
                lifted[(m * v * z) % q] += mobius(d)
            if m * v % (q // d) == 0:
                ram += mobius(d) * (q // d)
        assert lifted == row
        assert abs(ram) <= gcd(m * v, q) <= gcd(v, q) * gcd(m, q)
        grids += 1
    for x, y, z in product(range(1, 31), repeat=3):
        g = gcd(x, y, z)
        assert sum(gcd(i, q) == 1 for q in divisors(g) for i in range(q)) == g
        origins += 1
    print("Centers", grids, origins)


def basis():
    tested = pairs = 0
    for a, b, B in product(range(1, 10), range(-8, 8, 2), range(1, 10)):
        c = B // gcd(a, B)
        d = min(j for j in range(1, B + 1) if (b * j) % gcd(a, B) == 0)
        f = next(i for i in range(c) if (a * i + b * d) % B == 0)
        assert c * d * gcd(a, b, B) == B
        A = a * c // B
        C = (a * f + b * d) // B
        tested += 1

        for x, y in product(range(-10, 11), range(-5, 6)):
            if (a * x + b * y) % B:
                continue
            assert y % d == 0
            j = y // d
            assert (x - j * f) % c == 0
            i = (x - j * f) // c
            assert A * i + C * j == (a * x + b * y) // B
            assert abs(i) <= abs(x) + abs(y)
            pairs += 1
    print("Basis", tested, pairs)


def projection():
    tested = passed = excluded = 0
    for g, e, N in product(range(1, 21), range(1, 6), range(4, 19)):
        labels = tuple(3 * v + v * v // 4 + 7 for v in range(N))
        cap = max(Counter(v % g for v in labels).values())
        parts = tuple(tuple(v for v in labels if v % 3 == r) for r in range(3))
        coeff = Counter()
        for k in range(-7, 8):
            if k == 0:
                continue
            step = g // gcd(g, e * k)
            count = 0
            for part in parts:
                for v, w in product(part, repeat=2):
                    f = e * k * (v - w)
                    if f % g == 0:
                        assert (v - w) % step == 0
                        coeff[f] += 1
                        passed += 1
                        count += 1
                    else:
                        assert (v - w) % step
                        excluded += 1
            assert count <= N * cap * gcd(g, e * k)
        assert coeff[0] == N * 14
        assert all(c <= 2 * N * len(divisors(abs(f))) for f, c in coeff.items() if f)
        tested += 1
    print("Projection", tested, passed, excluded)


def orthogonality():
    tested = collisions = retained = weighted = 0
    for g, b1, b2, p in product(
        (37, 44, 106, 177), range(1, 9), range(1, 31), range(1, 7)
    ):
        a = gcd(g, p)
        relation = any(
            a * (r * b1 + s * b2) % g == 0
            for r, s in product(range(-4, 5), repeat=2)
            if r or s
        )
        coeff = Counter()
        squares = 0
        for m, n in product((-2, -1, 1, 2), repeat=2):
            w = (m * 7 + n * 11) ** 2 + 1
            squares += w * w
            coeff[p * (m * b1 + n * b2) % g] += w
        tested += 1
        norm = sum(c * c for c in coeff.values())
        if not relation:
            assert 0 not in coeff and len(coeff) == 16 and norm == squares
            retained += 1
            weighted += a > 1
        if len(coeff) < 16 or 0 in coeff:
            assert relation
            collisions += 1
    assert retained > weighted > 0
    print("Characters", tested, collisions, retained, weighted)


def averaged():
    tested = values = 0
    # Fourier coefficients after integrating an interval against all inverse
    # branches. Here we count on a common cyclic refinement.
    for d, n in product(range(1, 20), range(2, 15)):
        fine = d * n
        selected = [j for j in range(fine) if j * j % 17 < 6]
        for f in range(-n, n + 1):
            projected = Counter((f * (j % n)) % n for j in selected)
            pulled = Counter(((f * d * j) % fine) // d for j in selected)
            assert projected == pulled
            tested += 1
            values += len(selected)
    print("Averaging", tested, values)


if __name__ == "__main__":
    recombination()
    central()
    basis()
    projection()
    orthogonality()
    averaged()
