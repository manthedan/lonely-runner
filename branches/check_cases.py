"""Checks for short relations, Boolean sign choices and residue recovery."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")


rng = Random(1729122)


def det(rows):
    if not rows:
        return 1
    return sum(
        (-1) ** j * x * det(tuple(y[:j] + y[j + 1 :] for y in rows[1:]))
        for j, x in enumerate(rows[0])
    )


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def kernel(matrix):
    """Primitive row vector w with w A = 0 for a tall rank-r matrix."""
    signed = tuple(
        (-1) ** j * det(matrix[:j] + matrix[j + 1 :]) for j in range(len(matrix))
    )
    divisor = gcd(*signed)
    assert divisor > 0
    w = tuple(c // divisor for c in signed)
    assert all(dot(w, col) == 0 for col in zip(*matrix))
    return w


def smooth(x, z):
    d = 1
    while (g := gcd(x, z)) > 1:
        d *= g
        x //= g
    return d


def sample_rows(r, n):
    basis = tuple(tuple(int(i == j) for j in range(r)) for i in range(r))
    rows = basis
    h = tuple(rng.randrange(1, 16) for _ in range(r))
    q = [1] * r
    while len(rows) < n + r:
        row = tuple(rng.randrange(1, 6) * rng.choice((-1, 1)) for _ in range(r))
        a = dot(row, h)
        if not a or any(not det(sub + (row,)) for sub in combinations(rows, r - 1)):
            continue
        rows += (row,)
        divisors = [i for i in range(1, abs(a) + 1) if a % i == 0 and gcd(*row, i) == 1]
        q.append(rng.choice(divisors))
    return rows, q, h


def rank(matrix):
    a = [list(map(F, row)) for row in matrix]
    h = 0
    for j in range(len(a[0])):
        p = next((i for i in range(h, len(a)) if a[i][j]), None)
        if p is None:
            continue
        a[h], a[p] = a[p], a[h]
        for i in range(h + 1, len(a)):
            coeff = a[i][j] / a[h][j]
            if coeff:
                for t in range(j, len(a[0])):
                    a[i][t] -= coeff * a[h][t]
        h += 1
    return h


def check_packing():
    counts = Counter()
    for r in (1, 2, 3, 4):
        for ell in (1, 2, 3):
            k = r + ell
            for _ in range(60):
                rows, q, h = sample_rows(r, k)
                rows, q = rows[r:], q[r:]
                labels = tuple(dot(a, h) // b for a, b in zip(rows, q, strict=True))
                # Form a dependence by combining independent signed-minor relations.
                c = [0] * k
                for j in range(r, k):
                    indices = (*range(r), j)
                    w = kernel([rows[i] for i in indices])
                    multiple = (
                        rng.choice((-2, -1, 1, 2)) if j == r else rng.randrange(-2, 3)
                    )
                    for i, x in zip(indices, w, strict=True):
                        c[i] += x * multiple * q[i]
                divisor = gcd(*c)
                c = [a // divisor for a in c]
                assert dot(labels, c) == 0
                counts["dependencies"] += 1
                if 0 in c:
                    counts["zeros"] += 1
                g = gcd(*(det(a) for a in combinations(rows, r)))
                bad = g * prod(gcd(a, b) for a, b in combinations(q, 2))
                z, m = [], []
                for a, b in zip(c, q, strict=True):
                    shared = smooth(b, bad)
                    unique = b // shared
                    assert a % unique == 0
                    other = a // unique
                    part = smooth(abs(other), bad) if other else 1
                    z.append(F(part, shared) if a else F(1))
                    m.append(other // part)
                    assert z[-1] * m[-1] == F(a, b)
                i = max(range(k), key=lambda j: abs(m[j]))
                others = [j for j in range(k) if j != i]
                g0 = gcd(*(det(a) for a in combinations([rows[j] for j in others], r)))
                assert smooth(bad, g0 * prod(q[j] for j in others)) == bad
                mi = abs(m[i])
                assert mi > 0 and gcd(mi, bad) == 1
                d = smooth(mi, g0)
                e = mi // d
                if d > 1:
                    counts["rank_drop_primes"] += 1
                for a in range(r):
                    total = sum(z[j] * m[j] * rows[j][a] for j in others)
                    assert -total / (z[i] * m[i]) == rows[i][a]
                recovered = dot(rows[i], h)
                assert recovered and recovered == labels[i] * q[i]
                counts["recovered"] += 1
                for modulus, upper, key in ((e, e ** (ell - 1), "e"), (d, d**ell, "d")):
                    if modulus == 1 or modulus ** (k - 1) > 5000:
                        continue
                    units = [
                        z[j].numerator * pow(z[j].denominator, -1, modulus) % modulus
                        for j in others
                    ]
                    matrix = [
                        tuple(a * u for a in rows[j])
                        for j, u in zip(others, units, strict=True)
                    ]
                    cols = tuple(zip(*matrix))
                    solutions = {
                        candidate
                        for candidate in product(range(modulus), repeat=k - 1)
                        if all(dot(candidate, col) % modulus == 0 for col in cols)
                    }
                    assert len(solutions) <= upper
                    assert key == "d" or len(solutions) == upper
                    assert tuple(m[j] % modulus for j in others) in solutions
                    counts[f"nontrivial_{key}_kernels"] += 1
    return counts


def check_boolean():
    """Enumerate every path-consistent system of nonempty Boolean pairs on four slots."""
    pairs = tuple(product(range(2), repeat=2))
    relations = {
        frozenset(p for i, p in enumerate(pairs) if mask & (1 << i))
        for mask in range(1, 16)
    }

    def admissible(edges, values):
        return all((values[i], values[j]) in r for (i, j), r in edges.items())

    def extends(edges, n):
        solutions = [v for v in product(range(2), repeat=n) if admissible(edges, v)]
        return all(
            {(v[i], v[j]) for v in solutions} == r for (i, j), r in edges.items()
        )

    good = {}
    for a, b in product(relations, repeat=2):
        good[a, b] = {
            c for c in relations if extends({(0, 1): a, (0, 2): b, (1, 2): c}, 3)
        }
    triples = sum(map(len, good.values()))
    systems = 0
    for a, b, c in product(relations, repeat=3):
        for d, e in product(good[a, b], good[a, c]):
            for f in good[b, c] & good[d, e]:
                edges = dict(
                    zip(combinations(range(4), 2), (a, b, c, d, e, f), strict=True)
                )
                assert extends(edges, 4)
                systems += 1
    return {"three_slot_systems": triples, "four_slot_systems": systems}


def check_middle():
    counts = Counter()
    positions = tuple(range(9))
    subsets = list(combinations(positions, 8))
    for slots in combinations(range(8), 6):
        supports = [{sub[i] for i in slots} for sub in subsets]
        union = set.union(*supports)
        assert union == set(slots) | {i + 1 for i in slots}
        unused = set(range(8)) - set(slots)
        if len(union) < 8:
            assert len(union) == 7 and slots == tuple(range(slots[0], slots[0] + 6))
            # Two common fillers work on every six-subset of the central seven.
            fillers = set(positions) - union
            for six in combinations(sorted(union), 6):
                full = sorted(set(six) | fillers)
                assert tuple(full[i] for i in slots) == six
                counts["common_fillers"] += 1
        for size in (1, 2):
            for external in combinations(sorted(unused), size):
                known = union.copy()
                for sub in subsets:
                    possible = {sub[i] for i in external}
                    if len(possible - known) <= 1:
                        known |= possible
                assert len(known) >= 8
                counts["external_cases"] += 1
    # Also check the choice of a final missing slot and the extra-record rule.
    for length in range(6, 10):
        for family in combinations(positions, length):
            for size in range(2, 6):
                for support in combinations(positions, size):
                    if set(family).isdisjoint(support):
                        assert size <= 4
                        counts["extra_record"] += 1
                    counts["final_supports"] += 1
    return counts


def check_initial():
    """Enumerate the patterns of the first stage, including pivot recovery."""
    counts = Counter()
    for s in range(2, 9):
        for slots in combinations(range(8), s):
            counts["patterns"] += 1
            if s <= 5:
                assert s - 2 <= 3
                continue
            supports = [{sub[j] for j in slots} for sub in combinations(range(9), 8)]
            union = set.union(*supports)
            if slots != tuple(range(slots[0], slots[0] + s)):
                assert len(union) >= s + 2
                for i in union:
                    known = next(x for x in supports if i in x) - {i}
                    while known != union:
                        candidates = [x for x in supports if len(x - known) == 1]
                        assert candidates
                        known |= set.union(*candidates)
                    counts["sliding"] += 1
                continue
            central = set(range(slots[0], slots[-1] + 2))
            outside = set(range(9)) - central
            for omitted in central:
                eight = sorted(set(range(9)) - {omitted})
                assert {eight[j] for j in slots} == central - {omitted}
                assert not {eight[j] for j in slots} & outside
            # Degree-two evaluations vanish at one coordinate exactly.
            xs = list(range(1, s + 2))
            vecs = [[(x - y) * (x + 2 * y) for x in xs] for y in xs]
            assert rank(vecs) == 3
            denominators = [prod(x - y for y in xs if y != x) for x in xs]
            h = [prod(denominators) // v for v in denominators]
            assert all(dot(row, h) == 0 for row in vecs)
            for i in range(s + 1):
                valid = 0
                for pivots in combinations(range(s + 1), 3):
                    if i not in pivots:
                        continue
                    minor = [[row[col] for col in pivots] for row in vecs[:3]]
                    div = det(minor)
                    if not div:
                        continue
                    valid += 1
                    rest = set(range(s + 1)) - set(pivots)
                    assert len(rest) == s - 2
                    rhs = [-sum(row[col] * h[col] for col in rest) for row in vecs[:3]]
                    for j, p in enumerate(pivots):
                        test = [
                            row[:j] + [x] + row[j + 1 :]
                            for row, x in zip(minor, rhs, strict=True)
                        ]
                        assert det(test) == div * h[p]
                    counts["pivot_tests"] += 1
                assert valid
    return counts


A = F(8528094367435635, 3010511040874706)
B = F(1019577625654783815, 372499488388604182)
BETA = (8 + A + B) / 5
C = F(66, 23)
E = F(374, 127)


def check_parameters():
    assert BETA == F(
        3804367766993658379340179206368224, 1401767278142590296989514612025615
    )
    assert F(2416, 893) < BETA < F(2714, 1000) < B < A < C < E < 3
    assert 3 * (3 - BETA) + 3 * (1 - BETA / A) < F(984, 1000)
    assert 3 * (3 - BETA) + 2 * (1 - BETA / C) < F(967, 1000)
    assert 3 * (3 - BETA) + (1 - BETA / E) < F(937, 1000)
    assert 3 * (3 - BETA) < F(859, 1000)
    assert 3 - A > F(167, 1000) > F(119, 1000) > A - BETA
    counts = Counter()
    for i in range(-8, 101):
        mu = BETA + ((3 - BETA) * i / 100 if i >= 0 else F(i, 2**16))
        points = {1 - mu / q for q in (A, B, C, E)} | {
            (3 - mu) * j / 200 for j in range(101)
        }
        for t in points:
            if not 0 <= t <= (3 - mu) / 2:
                continue
            alpha, l = 1 - t, 3 - mu - 2 * t
            if mu <= B * alpha:
                u, v = B * alpha - mu, A * alpha - mu
                assert 0 <= u < v < l and l - v > v - u
                cost = 9 * t + 5 * u + 4 * (v - u) + 3 * (l - v)
                assert cost == 9 + A + B - 5 * mu + (3 - A - B) * t
                m = 9
            elif mu <= A * alpha:
                v = A * alpha - mu
                assert 0 <= v < l and l - v > v
                cost = 9 * t + 4 * v + 3 * (l - v)
                assert cost == 9 + A - 4 * mu + (3 - A) * t
                m = 9
            else:
                m = 8 if mu <= C * alpha else 7 if mu <= E * alpha else 6
                cost = m * t + 3 * l
            if cost >= 1:
                assert mu <= BETA and t <= 5 * (BETA - mu) / (A + B - 3)
                assert t <= F(1946, 1000) * (BETA - mu)
                assert mu < BETA or not t
            counts[f"rows_{m}"] += 1
    return counts


if __name__ == "__main__":
    for test in (
        check_packing,
        check_boolean,
        check_initial,
        check_middle,
        check_parameters,
    ):
        print(test.__name__, dict(test()))
