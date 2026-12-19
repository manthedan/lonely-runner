"""Finite checks of the one-grid offset argument."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random


def check_congruences():
    count = 0
    for b in range(2, 26):
        for a, c in product(range(1, b), repeat=2):
            pairs = [
                (m, n)
                for m in range(1, b + 1)
                for n in range(1, b + 1)
                if (a * m + c * n) % b == 0
            ]
            shortest = min(
                max(abs(i), abs(j))
                for i in range(-b, b + 1)
                for j in range(-b, b + 1)
                if (i or j) and (a * i + c * j) % b == 0
            )
            for m, n in pairs:
                g = gcd(m, n)
                i, j = m // g, n // g
                assert (a * i + c * j) % (b // gcd(g, b)) == 0
                assert max(i, j) * gcd(g, b) >= shortest
                count += 1
    print("short vector reductions", count)


def check_bins():
    count = 0
    for H in range(2, 14):
        N = 7 * H + 1
        for m, n in product(range(H, 2 * H + 1), repeat=2):
            for sign in (-1, 1):
                occupancies = Counter(
                    (m * t // H % N, sign * n * t // H % N) for t in range(N * H)
                )
                assert max(occupancies.values()) <= 3 * gcd(m, n)
                count += 1
    print("paired bin systems", count)


def cross(v, w):
    a, b, c = v
    x, y, z = w
    return b * z - c * y, c * x - a * z, a * y - b * x


def dot(v, w):
    return sum(a * b for a, b in zip(v, w))


def check_rank_three():
    rng = Random(71341)
    counts = Counter()
    for H in range(3, 12):
        for M in (H + 2, 2 * H + 1, H * H - 1, 2 * H * H + 1):
            b = M * H
            for _ in range(100):
                t, u = rng.randrange(b), rng.randrange(b)
                rows = []
                for m, n in product(range(-H, H + 1), repeat=2):
                    diff = m * t - n * u
                    a = (diff + b // 2) // b
                    if abs(diff - a * b) <= H:
                        rows.append((m, n, a))
                nonzero = next((v for v in rows if any(v)), None)
                if not nonzero:
                    counts[0] += 1
                    continue
                normal = next(
                    (cross(nonzero, v) for v in rows if any(cross(nonzero, v))), None
                )
                if not normal:
                    counts[1] += 1
                    continue
                if all(dot(normal, v) == 0 for v in rows):
                    assert any(
                        m * n1 != n * m1
                        for (m, n, _), (m1, n1, _) in combinations(rows, 2)
                    )
                    counts[2] += 1
                    continue
                assert len(rows) * M <= 8**3 * H**2
                counts[3] += 1
    assert all(counts[r] for r in range(4))
    print("coarse ranks", [counts[r] for r in range(4)])


def check_changes():
    rng = Random(330441)
    count = 0
    for _ in range(200000):
        x, y = rng.randrange(1, 101), rng.randrange(1, 101)
        h, b = rng.randrange(1, 31), rng.randrange(1, 40)
        d1, d2, d3, gp = (rng.randrange(1, 7) for _ in range(4))
        if h * x % (d1 * gp) or h * y % (d2 * gp):
            continue

        X, Y = h * x // (d1 * gp), h * y // (d2 * gp)
        bp = h * b // gcd(h * b, d3 * gp)
        i, j = rng.randrange(-10, 11), rng.randrange(-10, 11)
        if not (i or j) or (i * X + j * Y) % bp:
            continue
        factor = h * b // bp
        assert factor * (d2 * i * x + d1 * j * y) % b == 0
        assert factor <= d3 * gp
        count += 1
    assert count > 100
    print("relations after division", count)


def check_mergers():
    rng = Random(3315)
    count = 0
    for _ in range(60000):
        s, S = rng.randrange(2, 71), rng.randrange(2, 71)
        v = rng.randrange(1, 10000)
        r, R, q, Q = (rng.randrange(1, 10) for _ in range(4))
        if gcd(r, s) > 1 or gcd(R, S) > 1:
            continue
        a, A = v * q * pow(r, -1, s) % s, v * Q * pow(R, -1, S) % S
        if not a or not A:
            continue
        n, m = (q * v - r * a) // s, (Q * v - R * A) // S
        other = v + s * S // gcd(s, S)
        dn = (q * other - r * a) // s - n
        dm = (Q * other - R * A) // S - m
        ratio = F(Q * dn, q * dm)
        assert ratio == F(S, s)
        first = F(Q * r, q * R)
        second = F(Q * n, q * R) - F(m, R) * ratio
        assert first * a + second * s == A
        assert first
        count += 1
    print("merger identities", count)


def check_exponents():
    count = 0
    for nu, omega in product(
        [F(14, 5), F(3), F(4), F(20)], [F(i, 80) for i in range(81)]
    ):
        assert 8 - 2 * nu < 4
        exponent = 2 - omega + F(3, 8) * (2 + omega) - nu + max(0, 2 + omega - nu)
        assert exponent <= -F(1, 20)
        for p, k in product([F(i, 8) for i in range(17)], repeat=2):
            ps, ks = p + omega, k + omega
            assert 3 * k - 2 * p - nu + omega == 3 * ks - 2 * ps - nu
            assert 19 * p - 5 - 8 * nu + 8 * omega == 19 * ps - 5 - 8 * nu - 11 * omega
            count += 1
    print("exponent substitutions", count)


if __name__ == "__main__":
    check_congruences()
    check_bins()
    check_rank_three()
    check_changes()
    check_mergers()
    check_exponents()
