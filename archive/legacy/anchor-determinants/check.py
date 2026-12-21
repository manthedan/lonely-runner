"""Exact tests for anchor projections, small steps and the exponent comparisons."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd


def det(u, v):
    return u[0] * v[1] - v[0] * u[1]


def sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def divisors(h):
    return [d for d in range(1, h + 1) if h % d == 0]


def anchors():
    # Pick one sign of each primitive point. Each lattice is y = z*x mod p.
    primes = (23, 29, 31, 37, 41, 43, 47, 53, 59, 61)
    side = 16
    assert 2 * side**2 < min(primes) ** 2
    shell = [
        v
        for v in product(range(1, side + 1), range(-side, side + 1))
        if gcd(*v) == 1 and 2 * max(map(abs, v)) > side
    ]
    directions = defaultdict(set)
    lines = defaultdict(set)
    for p in primes:
        for v in shell:
            z = v[1] * pow(v[0], -1, p) % p
            directions[v].add((p, z))
            lines[p, z].add(v)
    assert all(
        len(directions[v] & directions[w]) <= 1 for v, w in combinations(shell, 2)
    )
    assert all(len(lines[v] & lines[w]) <= 1 for v, w in combinations(lines, 2))
    neighbors = collisions = targets = triples = records = repeats = 0
    for y in shell:
        factors = {}
        fiber = defaultdict(list)
        for p, z in directions[y]:
            for x in lines[p, z] - {y}:
                d = det(y, x)
                assert d != 0 and d % p == 0 and x not in factors
                factors[x] = (p, d // p)
                fiber[d].append(x)
        neighbors += len(factors)
        for group in fiber.values():
            assert len(group) <= 5
            for x, w in combinations(group, 2):
                delta = sub(x, w)
                k = delta[0] // y[0]
                assert delta == (k * y[0], k * y[1]) and 0 < abs(k) < 4
                collisions += 1
        by_line = defaultdict(list)
        for x in factors:
            for key in directions[x] - directions[y]:
                by_line[key].append(x)
        raw = Counter()
        for pts in by_line.values():
            targets += 1
            assert len({factors[v][0] for v in pts}) == len(pts)
            for v, w, x in combinations(sorted(pts), 3):
                h, j = sub(w, v), sub(x, w)
                if det(h, j):
                    continue
                triples += 1
                aa, bb = gcd(*h), gcd(*j)
                p, m = factors[v]
                q, n = factors[w]
                r, l = factors[x]
                for g in divisors(gcd(aa, bb)):
                    a, b = aa // g, bb // g
                    assert all(b * i + a * k == (a + b) * j for i, j, k in zip(v, w, x))
                    A, B, C = b * m, -(a + b) * n, a * l
                    assert A * B * C and A * p + B * q + C * r == 0
                    raw[p, q, r, A, B, C] += 1
                    records += 1
        for (_, _, _, A, _, C), count in raw.items():
            assert count <= 5**3 * len(divisors(abs(A))) * len(divisors(abs(C)))
            repeats += count > 1
    assert min(neighbors, collisions, targets, triples, records - triples, repeats) > 0
    print(
        "anchors", len(shell), neighbors, collisions, targets, triples, records, repeats
    )


def starts():
    examined = hits = triples = short = 0
    for I, J, Z in [(12, 1, 8), (24, 8, 9), (24, 15, 7), (20, 11, 5)]:
        points = {
            (i, j)
            for i, j in product(range(-I, I + 1), range(-J, J + 1))
            if (i**2 + 5 * i * j + 2 * j) % 11 < 8
        }
        seen = Counter()
        for h, k in product(range(-(I // Z), I // Z + 1), range(-(J // Z), J // Z + 1)):
            if not (h or k):
                continue
            count = 0
            for u, v in product(range(-2 * I, 2 * I + 1), range(-2 * J, 2 * J + 1)):
                indices = [
                    a for a in range(1, Z + 1) if (u + a * h, v + a * k) in points
                ]
                examined += 1
                count += len(indices)
                triples += comb(len(indices), 3)
                for a, b, c in combinations(indices, 3):
                    x = (u + a * h, v + a * k)
                    y = (u + b * h, v + b * k)
                    i, j = b - a, c - b
                    assert sub(y, x) == (i * h, i * k)
                    assert (x[0] + (i + j) * h, x[1] + (i + j) * k) in points
                    seen[x, y, i, j] += 1
                    short += J < Z
            assert count == Z * len(points)
            hits += count
        assert all(m <= Z - i - j for (_, _, i, j), m in seen.items())
    assert short > 0
    print("starts", examined, hits, triples, short)


def exponents():
    alpha_top = F(35, 94)
    beta_top = 3 - 1 / alpha_top
    assert 1 + alpha_top == F(129, 94)
    assert 2 * alpha_top < F(3, 4)
    assert 1 / alpha_top > F(268, 100)
    assert beta_top == F(11, 35)
    bands = checks = mixed = 0
    # On a finite mesh include equality at the upper limiting exponent.
    for a in range(11):
        beta0 = (a * beta_top + (10 - a) * F(3, 10)) / 10
        alpha = 1 / (3 - beta0)
        omega = 5 * beta0 - 1
        assert 1 + omega < 2
        assert 5 * omega + max(2 * omega - 1, 0) <= 3
        assert (5 * omega + max(2 * omega - 1, 0) == 3) == (a == 10)
        for H, tau in product((F(1), F(3, 2)), (omega * F(2, 3), omega)):
            lam = H - tau
            assert lam > omega / 2
            lower = H + 3 * lam - omega
            upper = lam + 2 * omega + max(0, 2 * omega - 1)
            assert lower >= upper
            assert lower > upper or a == 10
            bands += 1
        for b in range(11):
            beta = (b * beta0 + (10 - b) * F(1, 4)) / 10
            for k in (2, 2 + (3 - beta) * alpha):
                assert k < F(3025, 1000)
                assert 4 - k - 3 * beta > 0
                assert 0 <= 2 * beta - F(1, 2) < F(13, 100)
                assert F(64, 100) + 2 * (2 * beta - F(1, 2)) < 1
                assert k - 3 + 5 * beta <= 1 + omega
                assert k - 5 + 7 * beta <= F(1, 5)
                g = 4 - 3 * beta - k
                assert g > max(0, 2 + beta - k)
                assert 4 - k + beta - 2 * g <= F(6, 5)
                assert 2 * F(1, 5) < F(68, 100) < 1 - beta
                checks += 1
                corner = (beta + F(1, 2)) / 3
                for t, sigma in [(F(1, 4), 0), (corner, beta - corner), (beta, 0)]:
                    assert 0 <= sigma <= min(2 * t - F(1, 2), beta - t)
                    psi = 1 - 2 * t + 2 * sigma
                    assert psi <= (1 + 2 * beta) / 3 <= F(19, 35)
                    l = 1 - beta - sigma
                    theta = 1 + sigma
                    r = k - sigma + psi - l
                    g = 2 * (l + theta) - r
                    assert g > max(0, 3 + beta - k)
                    assert 5 - k + beta - 2 * g <= F(129, 100)
                    assert l + theta - psi > 1 > 2 * F(29, 100)
                    mixed += 1
    print("exponents", bands, checks, mixed)


if __name__ == "__main__":
    anchors()
    starts()
    exponents()
