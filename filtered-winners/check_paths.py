"""Exact endpoint and arrival tests for freeze-short.md.

Run with python3 -IB check_paths.py in this directory. No external modules.
These finite checks exercise identities and weights, not asymptotic bounds.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import pairwise
from math import gcd, isqrt, lcm, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions")


def normalize(x, y, z, a, b, c):
    assert a * b * c and a * x + b * y + c * z == 0
    d = gcd(a, b, c)
    a, b, c = a // d, b // d, c // d
    G = gcd(x, y, z)
    ux, uy, uz = gcd(y, z) // G, gcd(x, z) // G, gcd(x, y) // G
    assert gcd(ux, uy) == gcd(uy, uz) == gcd(uz, ux) == 1
    assert not (a % ux or b % uy or c % uz)
    X, Y, Z = x // (G * uy * uz), y // (G * ux * uz), z // (G * ux * uy)
    assert gcd(X, Y) == gcd(Y, Z) == gcd(Z, X) == 1
    a0, b0, c0 = a // ux, b // uy, c // uz
    assert a0 * X + b0 * Y + c0 * Z == 0
    assert X % gcd(b0, c0) == 0
    assert X * uy == x // gcd(x, y) and X * uz == x // gcd(x, z)
    return max(abs(a), abs(b), abs(c)), b0, c0


def relation(rng, x, y, z):
    G = gcd(x, y, z)
    ux, uy, uz = gcd(y, z) // G, gcd(x, z) // G, gcd(x, y) // G
    X, Y, Z = x // (G * uy * uz), y // (G * ux * uz), z // (G * ux * uy)
    # Choose normalized coefficients modulo X, allowing any common powers
    # with x before and after making the equation primitive.
    b = rng.choice((-18, -12, -9, -6, -4, -3, -2, -1, 1, 2, 3, 6, 9, 12, 16))
    c = (-b * Y * pow(Z, -1, X)) % X + rng.randrange(-2, 3) * X
    while c == 0 or b * Y + c * Z == 0:
        c += X
    a = -(b * Y + c * Z) // X
    return normalize(x, y, z, a * ux, b * uy, c * uz)


def check_record(x, v, f, residual, counts, modulus=None):
    m = len(residual)
    assert m % 2 == 0 and len(v) == len(f) == m + 1
    M = [x // gcd(x, y) for y in v]
    n = [y // gcd(x, y) for y in v]
    Mstar = gcd(*M) if modulus is None else modulus
    assert all(y % Mstar == 0 for y in M)
    assert all(gcd(t, Mstar) == 1 for t in n)
    assert x // gcd(x, v[0], v[-1]) == lcm(M[0], M[-1])
    S, R = 1, 1
    for j, (a, b) in enumerate(residual):
        congruence = a * f[j] * n[j] + b * f[j + 1] * n[j + 1]
        assert congruence % Mstar == 0
        ub = gcd(S, R) * gcd(a, b) * gcd(a, S * R) * gcd(b, S * R)
        S *= a
        R *= b
        assert ub % gcd(S, R) == 0
        rhs = (-1) ** (j + 1) * R * f[j + 1] * n[j + 1]
        assert (S * f[0] * n[0] - rhs) % Mstar == 0
        counts["edge congruences and gcd recursions"] += 1
    interior = prod(f[1:-1])
    common = gcd(interior, Mstar)
    assert prod(gcd(Mstar, y) for y in f[1:-1]) % common == 0
    delta = S * f[0] * n[0] - R * f[-1] * n[-1]
    assert interior * delta % Mstar == 0
    Mp = Mstar
    assert delta % Mp == 0
    C = delta // Mp
    k = f[0] * (M[0] // Mp)
    t = f[-1] * (M[-1] // Mp)
    A, B, D = -C, S * k, -R * t
    assert A * x + B * v[0] + D * v[-1] == 0 and B * D
    assert D % R == B % S == 0
    assert (gcd(S, R) * k * t) % gcd(B, D) == 0
    if not C:
        assert v[0] % (D // gcd(B, D)) == 0
        counts["vanishing first coefficient"] += 1
    if common > 1:
        counts["interior nonunits"] += 1
    if common > lcm(*(gcd(Mstar, y) for y in f[1:-1])):
        counts["repeated-power interior factors"] += 1
    if any(gcd(fj, Mstar) > 1 for fj in f[1:-1]) and common == Mstar:
        counts["interior product divisible by full modulus"] += 1
    counts["endpoint records"] += 1
    return (v[-1], A, B, D), R


def randomized(rng, counts):
    for _ in range(9500):
        x = 2 ** rng.randrange(1, 10) * 3 ** rng.randrange(0, 6) * rng.randrange(1, 51)
        m = rng.choice((2, 4, 6, 8, 10, 12, 16))
        v = [rng.randrange(1, 4 * x + 1) for _ in range(m + 1)]
        edges = [relation(rng, x, v[j], v[j + 1])[1:] for j in range(m)]
        f = [gcd(x, edges[0][0])]
        f += [gcd(r[1], s[0]) for r, s in pairwise(edges)]
        f.append(gcd(x, edges[-1][1]))
        for j in range(len(f)):
            if rng.randrange(4) == 0:
                f[j] = 1
        residual = [(a // f[j], b // f[j + 1]) for j, (a, b) in enumerate(edges)]
        check_record(x, v, f, residual, counts)
    for p in (2, 3, 5, 7):
        for e in range(2, 13):
            x = p**e
            for m in (2, 4, 6, 8, 12, 16, 24):
                for mode in range(4):
                    v = [1]
                    edges = []
                    for j in range(m):
                        b = p if mode < 2 else -p
                        z = (x - b * v[-1]) // p
                        assert z > 0
                        edges.append(normalize(x, v[-1], z, -1, b, p)[1:])
                        v.append(z)
                    f = [
                        p if 0 < j < m and (mode % 2 == 0 or j % 3) else 1
                        for j in range(m + 1)
                    ]
                    residual = [
                        (a // f[j], b // f[j + 1]) for j, (a, b) in enumerate(edges)
                    ]
                    check_record(x, v, f, residual, counts)


@cache
def divisors(n):
    d = [i for i in range(1, isqrt(n) + 1) if n % i == 0]
    return tuple(d + [n // i for i in reversed(d) if n // i != i])


def weighted(rng, counts):
    for scenario in range(18):
        x = rng.choice((20, 24, 30, 36, 48, 60, 84))
        vertices = rng.sample(range(1, 2 * x), 8)
        modulus = gcd(*(x // gcd(x, v) for v in vertices))
        graph = defaultdict(list)
        # Every pair is an edge. Splittings at individual vertices depend
        # only on the edge. The edge chooses a single copy at either end.
        for y in vertices[:4]:
            for z in vertices[4:]:
                h, b, c = relation(rng, x, y, z)
                f, t = gcd(b, 6), gcd(c, 6)
                if scenario % 3 == 0:
                    f = t = 1
                u, v = (y, f), (z, t)
                w = Fraction(1, 4 * h)
                graph[u].append((v, b // f, c // t, w))
                graph[v].append((u, c // t, b // f, w))
        for u, edges in graph.items():
            frequencies = defaultdict(Fraction)
            for v, _, b, w in edges:
                for d in divisors(abs(b) * v[1]):
                    frequencies[d] += w
            assert all(d * wt <= 1 for d, wt in frequencies.items())
            counts["opposite divisor frequencies"] += len(frequencies)

        for y in vertices[:4]:
            start = min(u for u in graph if u[0] == y)
            check_start(graph, x, modulus, start, counts)


def check_start(graph, x, modulus, start, counts):
    lists, by_R, records = (
        defaultdict(Fraction),
        defaultdict(Fraction),
        defaultdict(Fraction),
    )
    by_R_count = Counter()
    record_lists = defaultdict(set)
    products_by_record = defaultdict(set)

    def walk(path, coeff, wt):
        if len(coeff) < 6:
            for u, a, b, w in graph[path[-1]]:
                walk(path + [u], coeff + [(a, b)], wt * w)
            return
        v, f = zip(*path)
        record, R = check_record(x, v, f, coeff, counts, modulus)
        arrivals = tuple(b for _, b in coeff)
        assert prod(arrivals) == R
        lists[arrivals] += wt
        by_R[R] += wt
        records[record] += wt
        record_lists[record].add(arrivals)
        products_by_record[record].add(R)
        counts["weighted walks"] += 1

    walk([start], [], Fraction(1))
    for key, wt in lists.items():
        assert wt * abs(prod(key)) <= 1
        by_R_count[prod(key)] += 1
    for R, wt in by_R.items():
        assert wt * abs(R) <= by_R_count[R]
    for record, wt in records.items():
        assert wt <= sum(Fraction(1, abs(prod(key))) for key in record_lists[record])
        assert all(record[-1] % R == 0 for R in products_by_record[record])
        if len(record_lists[record]) > 1:
            counts["records with multiple arrival lists"] += 1
        if len(products_by_record[record]) > 1:
            counts["records with multiple arriving products"] += 1
    assert sum(by_R.values()) == sum(records.values()) == sum(lists.values()) <= 1
    counts["weighted lists"] += len(lists)
    counts["distinct records within a start"] += len(records)
    counts["distinct arriving products within a start"] += len(by_R)


def valuation_test(counts):
    # Prime-exponent recurrence checks, including very uneven valuations.
    for i in range(17):
        for j in range(17):
            for a in range(17):
                for b in range(17):
                    lhs = min(i + a, j + b)
                    rhs = min(i, j) + min(a, b) + min(a, i + j) + min(b, i + j)
                    assert lhs <= rhs
                    counts["valuation inequalities"] += 1


if __name__ == "__main__":
    counts = Counter()
    rng = Random(292538)
    randomized(rng, counts)
    weighted(rng, counts)
    valuation_test(counts)
    for k in sorted(counts):
        print(f"{k}: {counts[k]}")
