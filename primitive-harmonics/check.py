"""Exact finite diagnostics for the short primitive relation bounds."""

from functools import cache
from itertools import combinations, product
from math import gcd, lcm


@cache
def div(a):
    return tuple(d for d in range(1, a + 1) if a % d == 0)


@cache
def mu(d):
    return 1 if d == 1 else -sum(mu(c) for c in div(d) if c != d)


def arithmetic():
    roots = cutoffs = ramanujan = nonzero = 0
    for v in product(range(1, 25), repeat=3):
        # Three independent sums with the same random cube-root system.
        # The tuple survives averaging exactly when each index occurs thrice.
        avg = sum(mu(a) for a, b, c in product(*map(div, v)) if a == b == c)
        assert avg == int(gcd(*v) == 1)
        roots += 1
    for T in range(1, 11):
        alpha = {d: sum(mu(d // e) for e in div(d) if e <= T) for d in range(1, 121)}
        for h in range(1, 121):
            assert sum(alpha[d] for d in div(h)) == int(h <= T)
            cutoffs += 1
    for q in range(1, 61):
        for z in range(1, 21):
            if gcd(q, z) != 1:
                continue
            for m in range(-13, 14):
                if not m:
                    continue
                r = sum(d * mu(q // d) for d in div(q) if z * m % d == 0)
                g = gcd(q, m)
                assert abs(r) <= g
                assert r * len(
                    [a for a in range(1, q // g + 1) if gcd(a, q // g) == 1]
                ) == mu(q // g) * sum(gcd(a, q) == 1 for a in range(1, q + 1))
                ramanujan += 1
                nonzero += bool(r)
    print("Root, cutoff and Ramanujan identities", roots, cutoffs, ramanujan, nonzero)


def angular():
    pairs = touching = shared = 0
    for q, r in product(range(1, 19), repeat=2):
        grid = lcm(q, r) * 30
        diff = []
        for b in range(q):
            if gcd(b, q) > 1:
                continue
            for c in range(r):
                if gcd(c, r) > 1:
                    continue
                w = abs((grid // q) * b - (grid // r) * c)
                if w:
                    diff.append(min(w, grid - w))
                else:
                    assert q == r
                    shared += 1
        for u, v in product(range(1, 7), repeat=2):
            s = u * grid // (30 * q)
            t = v * grid // (30 * r)
            m = sum(w <= s + t for w in diff)
            assert m * grid <= 2 * q * r * (s + t)
            exact = sum(max(0, min(2 * s, 2 * t, s + t - w)) for w in diff)
            assert exact * grid <= 8 * q * r * s * t
            pairs += 1
            touching += bool(m)
    print("Unequal and equal center overlaps", pairs, touching, shared)


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def lattice():
    indices = planes = lines = tau = 0
    for a, b in combinations(range(1, 10), 2):
        for d in range(1, 18):
            if gcd(a, b, d) > 1:
                continue
            assert (
                sum((a * j + b * k) % d == 0 for j, k in product(range(d), repeat=2))
                == d
            )
            indices += 1
            for J, K in [(1, 2), (2, 3), (4, 4), (5, 3)]:
                U = [
                    (j, k)
                    for j, k in product(range(-J, J + 1), range(-K, K + 1))
                    if (a * j + b * k) % d == 0
                ]
                nonzero = [x for x in U if x != (0, 0)]
                if nonzero and any(det(nonzero[0], y) for y in nonzero[1:]):
                    assert (len(U) - 2) * d <= 8 * J * K
                    planes += 1
                elif nonzero:
                    lines += 1
                for j, k in nonzero:
                    t = gcd(j, k)
                    f = d // gcd(d, (j * a + k * b) // t)
                    assert t % f == 0
                    tau += 1
    print("Indices, planes, lines and scalar divisors", indices, planes, lines, tau)


def records():
    raw = nontrivial = displ = tied = 0
    for a, b in [(71, 79), (141, 167), (257, 341)]:
        assert gcd(a, b) == 1
        for A, B, C in product(range(3, 6), repeat=3):
            if gcd(B, C) != 1:
                continue
            mult = (-A * pow(B, -1, C)) % C
            ij = [
                (i, j)
                for i, j in product(range(3, 10), repeat=2)
                if (j - i * mult) % C == 0
            ]
            for (j, k), (p, s) in product(ij, repeat=2):
                x = a * j + b * p
                y = a * k + b * s
                delta = j * s - p * k
                if not delta or gcd(j, p) != 1:
                    continue
                assert delta % C == 0
                z = a * ((A * j + B * k) // C) + b * ((A * p + B * s) // C)
                G = gcd(x, y, z)
                d = gcd(x, y)
                assert A * x + B * y == C * z and delta % G == 0
                assert d % G == 0 and delta % d == 0
                raw += 1
                nontrivial += G > 1
                for m, n in [(j, k), (p, s), (j + p, k + s), (3 * j - p, 3 * k - s)]:
                    o = (A * m + B * n) // C
                    r = (x * n - y * m) // d
                    ell = -(x * n - y * m) // (G * C)
                    assert r and (y * o - z * n, z * m - x * o, x * n - y * m) == (
                        ell * G * A,
                        ell * G * B,
                        -ell * G * C,
                    )
                    assert r % (C // gcd(C, d)) == 0
                    displ += 1
                    tied += gcd(C, d) > 1
    print(
        "Records, content, displacements and shared factors",
        raw,
        nontrivial,
        displ,
        tied,
    )


if __name__ == "__main__":
    arithmetic()
    angular()
    lattice()
    records()
