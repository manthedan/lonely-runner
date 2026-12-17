"""Finite checks for lifting dense modular ratio graphs."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, prod
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions to run this replay")


def determinant(rows):
    table = [list(row) for row in rows]
    n = len(table)
    prev = sign = 1
    for i in range(n - 1):
        pivot = next((h for h in range(i, n) if table[h][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            table[pivot], table[i] = table[i], table[pivot]
            sign = -sign
        for h in range(i + 1, n):
            for j in range(i + 1, n):
                table[h][j], rem = divmod(
                    table[i][i] * table[h][j] - table[i][j] * table[h][i], prev
                )
                assert rem == 0
        prev = table[i][i]
    return sign * table[-1][-1]


def coefficient(a, b, ac, bc, i, j, d):
    return sum(
        comb(i, h)
        * comb(d - i, j - h)
        * a ** (i - h)
        * ac**h
        * b ** (d - i - j + h)
        * bc ** (j - h)
        for h in range(max(0, i + j - d), min(i, j) + 1)
    )


def perturbations():
    random = Random(20261217)
    total = nonzero = repeated = 0
    for (k, d), (modulus, aux) in product(
        [(4, 1), (3, 2)],
        [(8, 1), (9, 10), (15, 14), (20, 3), (21, 10), (25, 6), (36, 35)],
    ):
        m = k * d // 2
        exponents = [s for s in product(range(d + 1), repeat=k) if sum(s) == m]
        n = len(exponents)
        w = m * n - ((d + 1) ** k - n) // 2
        t = modulus * aux
        assert gcd(modulus, aux) == 1
        units = [u for u in range(1, t) if gcd(u, t) == 1]
        for case in range(60):
            row = [random.choice(units) for _ in range(k)]
            columns = []
            for _ in range(n):
                col = random.choice(units)
                entries = []
                for r in row:
                    while True:
                        b = random.choice(units)
                        a = col * r * b % t + t * random.randint(-6, 6)
                        if gcd(a, b) == 1:
                            break
                    bc = -t * pow(a, -1, b) % b
                    ac = (t + a * bc) // b
                    assert ac * b - a * bc == t
                    assert (ac - col * r * bc) % t == 0
                    entries.append((a, b, ac, bc))
                columns.append(entries)
            matrix = []
            for h in range(n):
                j = h if case % 3 else h // 2
                powers = (
                    [0] * k
                    if case % 3 == 1
                    else [random.randint(0, d) for _ in range(k)]
                )
                matrix.append(
                    [
                        prod(
                            coefficient(*entry, i, degree, d)
                            for entry, i, degree in zip(columns[j], s, powers)
                        )
                        for s in exponents
                    ]
                )
            value = determinant(matrix)
            assert value % t**w == 0
            total += 1
            nonzero += bool(value)
            repeated += bool(value and case % 3 == 0)
    assert repeated > 100 and nonzero > 500
    return total, nonzero, repeated


def residue(x, m):
    return x.numerator * pow(x.denominator, -1, m) % m


def spacing():
    groups = others = 0
    for m in range(2, 66):
        for a, b in [(1, 6), (4, 2), (5, 3), (3, 5)]:
            lifts = defaultdict(list)
            for p, q in product(range(-5 * a, 5 * a + 1), range(1, 5 * b + 1)):
                if not p or gcd(p, q) != 1 or gcd(p * q, m) != 1:
                    continue
                r = max(F(abs(p), a), F(q, b))
                lifts[residue(F(p, q), m)].append((r, p, q))
            for values in lifts.values():
                values.sort()
                _, p0, q0 = values[0]
                groups += 1
                partial = F()
                for i, (r, p, q) in enumerate(values):
                    assert i + 1 <= 2 + 4 * a * b * r * r / m
                    if i:
                        det = p * q0 - q * p0
                        assert det and det % m == 0 and m <= 2 * a * b * r * r
                        partial += 1 / r
                        assert partial * m <= 32 * a * b * r
                        others += 1
    return groups, others


def recover():
    # Two successive column decompositions with signed residual factors.
    base = [F(2, 3), F(5, 7), F(11, 13), F(17, 19), F(23, 29)]
    tail = [F(31, 37), F(41, 43), F(47, 53)]
    levels = [
        [F(59, 61), F(67, 71), F(73, 79)],
        [F(-83, 89), F(97, 101), F(103, 107)],
    ]
    edges = merged = recovered = 0
    for m in [113**6, 127**4 * 131**3, 137 * 139**5]:
        h = 109
        rows = [h * residue(1 / r, m) % m for r in base]
        cloud = {h * residue(col, m) % m: col for col in tail}
        levels_data = []
        for factors in levels:
            new = {}
            origin = {}
            for t, col in cloud.items():
                for f in factors:
                    z = t * residue(f, m) % m
                    assert z not in new
                    new[z] = col * f
                    origin[z] = t
            cloud = new
            levels_data.append(origin)
        graph = {
            (y, z): r * col for y, r in zip(rows, base) for z, col in cloud.items()
        }
        for (y, z), slope in graph.items():
            assert y * residue(slope, m) % m == z
        history = []
        for origin in reversed(levels_data):
            coarser = {}
            signed = {}
            for (y, z), slope in graph.items():
                partner = next(
                    zp for zp in origin if zp != z and origin[zp] == origin[z]
                )
                other = graph[y, partner]
                a, b = slope.as_integer_ratio()
                c, d = other.as_integer_ratio()
                reduced = F(gcd(a, c), gcd(b, d))
                factor = slope / reduced
                t = z * residue(1 / factor, m) % m
                assert t == origin[z] and y * residue(reduced, m) % m == t
                assert signed.setdefault(z, (factor, t)) == (factor, t)
                merged += (y, t) in coarser
                assert coarser.setdefault((y, t), reduced) == reduced
                edges += 1
            history.append((graph, signed))
            graph = coarser
        anchor = next(iter(graph))[1]
        row_lifts = {y: 1 / graph[y, anchor] for y in rows}
        col_lifts = {t: s / graph[y, anchor] for (y, t), s in graph.items()}
        assert all(s == col_lifts[t] / row_lifts[y] for (y, t), s in graph.items())
        for graph, signed in reversed(history):
            col_lifts = {z: f * col_lifts[t] for z, (f, t) in signed.items()}
            for (y, z), s in graph.items():
                assert col_lifts[z] / row_lifts[y] == s
                assert anchor * residue(row_lifts[y], m) % m == y
                assert anchor * residue(col_lifts[z], m) % m == z
                recovered += 1
    assert edges == recovered
    return edges, merged, recovered


def parameters():
    constants = []
    for k, n, w, c in [
        (7, 8900296670665, 3586606202358372, 576095161483666),
        (8, 1344173387700257, 635219431692567568, 76470199109661295),
    ]:
        d = 160
        m = k * d // 2
        assert n == sum(
            (-1) ** j * comb(k, j) * comb(m - j * (d + 1) + k - 1, k - 1)
            for j in range(m // (d + 1) + 1)
        )
        assert 2 * w == 2 * m * n - (d + 1) ** k + n
        assert w > c and 2 * w > m * n + c
        constants.append(F(2 * k * d * n - 5 * c, 2 * (w - c)))
    c7, c8 = constants
    beta = (8 + c7 + c8) / 5
    lam = 4 - beta
    assert c7 == F(8528094367435635, 3010511040874706)
    assert c8 == F(1019577625654783815, 372499488388604182)
    assert F(2416, 893) < beta < c8 < F(11, 4) < c7 < 3
    assert beta + F(1, 2) > F(82418, 29689) * F(9, 8)
    assert F("2.7139795787") < beta < F("2.7139795788")
    stages = orders = 0

    def score(t, nu):
        return 3 * t + sum(min(t, max(x - nu, 0)) for x in (c8, c7))

    assert score(3 - beta, beta) == 1
    for nu in [beta, c8, c7, F(3)] + [beta + (3 - beta) * i / 50 for i in range(51)]:
        for t in [F(), 3 - nu] + [max(x - nu, 0) for x in (c7, c8)]:
            cost = prev = F()
            for x, slots in [(c8, 5), (c7, 4), (F(3), 3)]:
                if nu > x:
                    continue
                end = min(x - nu, t)
                cost += slots * (end - prev)
                prev = end
                if end == t:
                    break
            assert cost == score(t, nu)
            assert cost + 3 * (3 - nu - t) <= 1 - 3 * (nu - beta)
            for i in range(5):
                tau = t * i / 8
                assert score(t - 2 * tau, nu) <= cost - 6 * tau
            stages += 1
    for s, t, r, p in product([F(i, 8) for i in range(9)], repeat=4):
        threshold = max(beta + lam * r - s, beta + lam * p - t)
        support = max(0, 1 - r - s) + max(0, 1 - p - t)
        bound = 2 - s - t
        needed = 2 * bound - lam * min(bound, support) / 2
        assert threshold - needed >= (3 - lam) * (s + t) / 2
        assert beta + lam * r <= 3 + r
        orders += 1
    return beta, stages, orders


if __name__ == "__main__":
    print("Threshold, stage schedules and order comparisons", *parameters())
    print(
        "Perturbation determinants, nonzero and nonzero with reused columns",
        *perturbations(),
    )
    print("Column factorizations, merged edges and lifted edges", *recover())
    print("Rectangular residue groups and nonminimal lifts", *spacing())
