"""Exact finite checks for rational rows and numerator levels. Standard library."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, pairwise, product
from math import gcd, lcm, prod
from random import Random

rng = Random(20261219)
checks = Counter()


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def denominator(row):
    return lcm(*(c.denominator for c in row))


def primitive(v):
    d = gcd(*v)
    return tuple(x // d for x in v)


def integral(row):
    assert denominator(row) == 1
    return tuple(int(c) for c in row)


def rows_and_stars():
    # Generate a single family including opposite signs after applying the star.
    n = (29, 31)
    star = (10**10, 10**10 + 1)
    g = 6
    rows = {}
    for d in range(1, 15):
        for x in range(-30, 31):
            y = (-29 * x * pow(31, -1, d)) % d + d * rng.randint(-2, 4)
            row = (Fraction(x, d), Fraction(y, d))
            value = g * dot(n, row)
            if value > 0:
                rows[int(value)] = row
    # Add a same-ray pair and a row reversing sign in the common model.
    for row in [(-2, 3), (-4, 6), (-30, 29)]:
        rows[g * dot(n, row)] = row
    omega = lcm(
        *range(1, 501),
        *(v * denominator(b) for v, b in rows.items()),
        *(d**3 for d in range(1, 15)),
    )
    starred = {v: int(omega * dot(star, b)) for v, b in rows.items()}
    assert min(starred.values()) < 0
    assert len(set(map(abs, starred.values()))) == len(rows)
    assert omega.bit_length() > 500
    for v, w in starred.items():
        assert w and w % v == 0
        # Divisibility tests in the original mask are periodic under starred shifts.
        for _ in range(10):
            m = rng.randrange(-(10**8), 10**8)
            assert gcd(v, m) == gcd(v, m + w) == gcd(v, gcd(w, m))
            checks["mask shifts"] += 1
    for v, w in combinations(starred, 2):
        if det(rows[v], rows[w]):
            pair = primitive((starred[v], starred[w]))
            assert max(map(abs, pair)) >= 10**5
            checks["independent pairs"] += 1
        else:
            assert v * starred[w] == w * starred[v]
            checks["shared rays"] += 1
    assert checks["shared rays"] > 0
    for _ in range(2500):
        v = rng.sample(list(rows), 3)
        b = [rows[x] for x in v]
        D = prod(map(denominator, b))
        assert omega % D == 0
        c = [integral([D * z for z in row]) for row in b]
        u = [dot(n, row) for row in c]
        assert all(g * s == D * x for s, x in zip(u, v, strict=True))
        assert primitive(u) == primitive(v)
        for j, k in combinations(range(3), 2):
            assert primitive([u[j], u[k]]) == primitive([v[j], v[k]])
        minors = [det(c[1], c[2]), det(c[2], c[0]), det(c[0], c[1])]
        if 0 in minors:
            continue
        a = primitive(minors)
        assert dot(a, u) == dot(a, v) == dot(a, [starred[x] for x in v]) == 0
        # An integral linear functional supplies a zero-level numerator tuple.
        direction = (rng.randint(-50, 50), rng.randint(-50, 50))
        m = [dot(direction, row) for row in c]
        assert dot(a, m) == 0
        for i in range(3):
            j, k = (i + 1) % 3, (i + 2) % 3
            assert (u[j] * m[k] - u[k] * m[j]) % a[i] == 0
            assert (v[j] * m[k] - v[k] * m[j]) % a[i] == 0
        checks["row triples"] += 1


def level_residues():
    # Exhaust all residue tuples for each trial, including levels near 0.
    for d in range(1, 17):
        for _ in range(30):
            a = primitive([rng.randrange(1, 200) for _ in range(3)])
            total = Counter()
            slot = [Counter() for _ in range(3)]
            for m in product(range(d), repeat=3):
                level = dot(a, m) % d
                total[level] += 1
                for i in range(3):
                    if m[i] == 0:
                        slot[i][level] += 1
            for i in range(3):
                s = gcd(d, a[(i + 1) % 3], a[(i + 2) % 3])
                for level in range(-d, d + 1):
                    n = slot[i][level % d]
                    assert total[level % d] == d * d
                    assert n == (0 if level % s else d * s)
                    if level:
                        assert n <= d * abs(level)
                    checks["level marginals"] += 1


def divisor_squares():
    for v in range(1, 301):
        div = [d for d in range(1, v + 1) if v % d == 0]
        for _ in range(8):
            banned = rng.sample(div[1:], rng.randrange(len(div)))
            mask = {d: int(all(d % e for e in banned)) for d in div}
            coeff = {}
            for d in div:
                coeff[d] = mask[d] - sum(x for e, x in coeff.items() if d % e == 0)
            assert sum(map(abs, coeff.values())) <= len(div) ** 2
            for cutoff in div:
                for h in div:
                    square = (
                        sum(x for e, x in coeff.items() if e <= cutoff and h % e == 0)
                        ** 2
                    )
                    assert mask[h] <= square <= len(div) ** 4
                    if h <= cutoff:
                        assert square == mask[h]
                    checks["sieve squares"] += 1


def level_cosets():
    # On a=(-a,-b,1), U,V form a basis of the integral homogeneous plane.
    # G may be huge. One cycle of each free parameter suffices here.
    G = lcm(*range(1, 101))
    for _ in range(500):
        a, b, r = (rng.randint(1, 20) for _ in range(3))
        U = (1, r, a + b * r)
        V = (0, 1, b)
        level = rng.randint(-30, 30)
        M = rng.randint(2, 25)
        div = [i for i in range(1, M + 1) if M % i == 0]
        d, e, h = (rng.choice(div) for _ in range(3))
        kind = rng.randrange(h)
        assert G % M == 0 and gcd(*U) == 1

        def accept(x, y, z, d=d, e=e, h=h, kind=kind):
            return x % d == 0 and y % e == 0 and (3 * x - 4 * y + 5 * z) % h == kind

        rows = Counter()
        for j, t in product(range(M), repeat=2):
            m = [j * x + t * y for x, y in zip(V, U, strict=True)]
            m[2] += level
            assert dot((-a, -b, 1), m) == level
            if accept(*m):
                rows[j] += 1
        direct = sum(
            accept(x, y, level + a * x + b * y) for x, y in product(range(M), repeat=2)
        )
        assert sum(rows.values()) == direct
        if rows:
            assert len(set(rows.values())) == 1
            offsets = sorted(rows)
            gaps = [
                y - x
                for x, y in zip(offsets, offsets[1:] + [M + offsets[0]], strict=True)
            ]
            assert len(set(gaps)) == 1
            assert Fraction(rows[offsets[0]] * G // M, G * gaps[0]) == Fraction(
                direct, M * M
            )
        checks["line cosets"] += 1


def centered_sections():
    # Inclusion-exclusion for the density of the sum of three uniforms.
    for _ in range(1600):
        a = primitive([rng.randint(1, 45) for _ in range(3)])
        radii = [rng.randint(1, 5) for _ in range(3)]
        N = rng.randint(1, 75)
        half = dot(a, radii)

        def twice_density(x, half=half, a=a, radii=radii):
            return sum(
                (-1) ** sum(subset)
                * max(
                    0,
                    x
                    + half
                    - 2
                    * sum(
                        ai * ri * bit
                        for ai, ri, bit in zip(a, radii, subset, strict=True)
                    ),
                )
                ** 2
                for subset in product((0, 1), repeat=3)
            )

        mass = [twice_density(t * N) for t in range(half // N + 1)]
        assert all(x >= y >= 0 for x, y in pairwise(mass))
        assert 2 * N * sum(mass[1:]) <= 2 * prod(a) * 8 * prod(radii)
        checks["centered sections"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    rows_and_stars()
    level_residues()
    divisor_squares()
    level_cosets()
    centered_sections()
    for name, count in sorted(checks.items()):
        print(f"{name}: {count}")
