"""Exact checks of paths, denominator lists and exponents."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations
from math import gcd, prod


def paths():
    primes = (5, 7, 11, 13, 17)
    P = 11
    totals = Counter()
    for d in (8, 9, 12, 19):
        for a in range(1, d):
            if gcd(a, d) != 1:
                continue
            for j in (3, 4):
                products = defaultdict(Counter)
                for qs in permutations(primes, j):
                    b = a
                    U = F(117, 4)
                    for i, q in enumerate(qs):
                        forward = i % 2 == 0
                        r = q if forward else pow(q, -1, d)
                        b = b * r % d
                        err = F((q + i) % 5 - 2, 4)
                        U = F(q, P) * U + err if forward else F(P, q) * (U - err)
                    A, B = prod(qs[::2]), prod(qs[1::2])
                    assert gcd(A, B) == 1
                    assert (A * a - B * b) % d == 0
                    e = F(A, P ** ((j + 1) // 2)) * F(117, 4) - F(B, P ** (j // 2)) * U
                    assert abs(e) < 10
                    products[b][A, B] += 1
                    totals[j] += 1
                    totals["error"] += bool(e)
                for rows in products.values():
                    assert all(size <= 4 for size in rows.values())
                    for (A, B), (C, D) in combinations(rows, 2):
                        assert A * D != B * C and (A * D - B * C) % d == 0
                        totals["determinants"] += 1
    print("paths", totals[3], totals[4], totals["error"], totals["determinants"])


def lists():
    labels = (3, 5, 7, 11, 13, 17, 19, 23)
    totals = Counter()
    for d in (29, 31, 37, 41):
        edges = defaultdict(set)
        rows = defaultdict(set)
        for a in range(1, d):
            for p in labels:
                if (p + a * d) % 5 == 0:
                    continue
                b = a * p % d
                rows[a].add(p)
                edges[b].add((a, p))
        menu = {p for choices in rows.values() for p in choices}
        deg = Counter(p for choices in rows.values() for p in choices)
        assert len(menu) * min(deg.values()) <= sum(map(len, rows.values()))
        memberships = defaultdict(set)
        vertices = defaultdict(set)
        for a, choices in rows.items():
            for p, q in permutations(choices, 2):
                I, b = divmod(p * a, d)
                II, bp = divmod(q * a, d)
                L, z = divmod(q * b, d)
                LL, zp = divmod(p * bp, d)
                assert z == zp and q * I + L == p * II + LL
                assert (z + d * L) % q == (z + d * LL) % p == 0
                assert (a, p) in edges[b] and (a, q) in edges[bp]
                # Coarsen to preserve multiple memberships at one vertex.
                Z = z // 4
                v = (q, b // 4)
                vertices[Z].add(v)
                memberships[Z].add((v, z))
                totals["pairs"] += 1
        A = {z: len(vs) for z, vs in vertices.items()}
        M = {z: len(ms) for z, ms in memberships.items()}
        assert all(M[z] <= 4 * A[z] for z in M)
        assert sum(M.values()) <= len(menu) * len(edges)
        assert sum(A[z] * M[z] for z in M) <= 4 * sum(a * a for a in A.values())
        totals["vertices"] += sum(A.values())
        totals["classes"] += sum(M.values())
        totals["extra"] += sum(M[z] > A[z] for z in M)
    assert totals["extra"]
    print("lists", *(totals[k] for k in ("pairs", "vertices", "classes", "extra")))


def witnesses():
    cases = memberships = multiple = dominated = 0
    for m in range(3, 30):
        values = defaultdict(Counter)
        sets = defaultdict(set)
        for r in range(2, m + 4):
            for p in range(1, 15):
                if gcd(r, p) != 1:
                    continue
                a = (p * p + m * p) % 7
                values[r][a] += 1
                sets[a].add(p)
        sizes = Counter()
        count = 0
        for counts in values.values():
            sizes.update(counts)
            count += sum(h * h for h in counts.values())
        total = sum(sizes[a] * len(ps) for a, ps in sets.items())
        assert count <= total <= max(sizes.values()) * sum(map(len, sets.values()))
        cases += 1
        memberships += count
        multiple += len(sets) > 1
        dominated += total > count
    print("witnesses", cases, memberships, multiple, dominated)


def margins():
    unit = 60
    states = active = viable = boundary = first = 0
    for t in range(unit // 4, unit // 3 + 1):
        for c in range(t, unit + 1):
            for D in range(unit - c - t + 1):
                rho = t + c + D
                for e in range(D + 1):
                    states += 1
                    if c + 3 * t + 2 * D - e <= unit * 4 // 3:
                        continue
                    assert 3 * rho > 2 * unit
                    for u in range(rho, unit + 1):
                        active += 1
                        h = unit + t - u
                        # Twice the lower bound on lambda.
                        lo = 2 * (unit // 3 - t) + 3 * h
                        assert lo <= 2 * (unit * 2 // 3 + h)
                        assert lo > 2 * (2 * unit + t - 2 * u)
                        first += 1
                        gamma = max(0, 2 * u - unit - t)
                        assert 3 * unit - h - gamma < 2 * unit + 2 * c
                        if gamma > t or lo > 2 * (2 * unit - 2 * c - gamma):
                            continue
                        viable += 1
                        assert 3 * (5 * c + D) <= 7 * unit
                        boundary += 3 * (5 * c + D) == 7 * unit
    assert first == active and boundary > 0
    print("margins", states, active, viable, boundary)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    paths()
    lists()
    witnesses()
    margins()
