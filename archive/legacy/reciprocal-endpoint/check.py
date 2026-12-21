"""Exact finite checks for the reciprocal height extension."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, prod
from random import Random


def slopes():
    slopes_count = eqs = shared = det_count = fiber_count = 0
    for n in (4, 8, 9, 12, 15, 25, 35, 42):
        A = [i for i in range(2, 23) if gcd(i, n) == 1][:6]
        rows = []
        for a, b, c in permutations(A, 3):
            P, Q = b * (a - c), a * (c - b)
            assert P % b == 0 and Q % a == 0 and (P + Q) % c == 0 and P + Q != 0
            assert gcd(P, Q) <= gcd(a, b) * gcd(a, c) * gcd(b, c) * gcd(a - c, c - b)
            assert F(P, Q) == -(F(1, a) - F(1, c)) / (F(1, b) - F(1, c))
            slopes_count += 1
            rows.append((P, Q, a, b, c))
        for u, w in product(range(-5, 6), repeat=2):
            d = gcd(u, n)
            unit = n // d
            good = []
            for P, Q, a, b, c in rows:
                if (Q * w - P * u) % n:
                    continue
                assert w % (d // gcd(d, Q)) == 0
                assert gcd(Q, n) == gcd(c - b, n)
                shared += gcd(Q, n) > 1
                eqs += 1
                good.append((P, Q, a, b, c))
            for first, second in combinations(good, 2):
                P, Q, a, b, c = first
                R, S, x, y, z = second
                cross = P * S - R * Q
                assert cross % unit == 0
                det_count += 1
                if (b, c) == (y, z):
                    assert cross == b * c * (c - b) * (a - x)
                    assert (a - x) % (unit // gcd(c - b, unit)) == 0
                    fiber_count += 1
    print(
        "slopes, congruences, nonunits, determinants, fixed pair",
        slopes_count,
        eqs,
        shared,
        det_count,
        fiber_count,
    )


def fractions():
    H = 15
    numbers = range(6, H + 1)
    diffs = {F(1, a) - F(1, b) for a, b in permutations(numbers, 2)}
    four = defaultdict(list)
    for a, b in product(diffs, repeat=2):
        if a != b:
            four[a - b].append((a, b))
    blocks = defaultdict(set)
    shared = edges = 0
    for d in range(2 * H**3 + 1, 2 * H**3 + 401):
        possible = {}
        for t in diffs:
            p, q = t.numerator, t.denominator
            if gcd(d, q) == 1:
                assert possible.setdefault((p * pow(q, -1, d)) % d, t) == t
        for x in four:
            if gcd(d, x.denominator) > 1:
                continue
            U = possible.get((x.numerator * pow(x.denominator, -1, d)) % d)
            if U is None:
                continue
            blocks[(d, U)].add(x)
            edges += 1
            shared += gcd(x.numerator, d) > 1
    pairs = 0
    for (d, U), rows in blocks.items():
        seen = {}
        for x in rows:
            for a, b in four[x]:
                if gcd(a.denominator * b.denominator, d) == 1:
                    assert seen.setdefault(a, b) == b
        for x, y in combinations(rows, 2):
            assert (x - y).numerator % d == 0
            pairs += 1
    print(
        "quartic values, edges, blocks, shared numerator, row pairs",
        len(four),
        edges,
        len(blocks),
        shared,
        pairs,
    )


def determinant(M):
    out = 1
    for k in range(len(M)):
        i = next((i for i in range(k, len(M)) if M[i][k]), None)
        if i is None:
            return 0
        if i != k:
            M[k], M[i] = M[i], M[k]
            out = -out
        pivot = M[k][k]
        out *= pivot
        for i in range(k + 1, len(M)):
            ratio = F(M[i][k], pivot)
            for j in range(k, len(M)):
                M[i][j] -= ratio * M[k][j]
    assert out.denominator == 1
    return int(out)


def minors():
    rng = Random(71)
    count = nonzero = common = num_shared = 0
    for k, h, j in ((2, 1, 2), (3, 1, 2), (3, 1, 3)):
        cols = [set(S) for r in range(h, j + 1) for S in combinations(range(k), r)]
        l = len(cols) - 2 ** (k - 1)
        for _ in range(30):
            ds = [rng.randint(2, 15) for _ in range(k)]
            modulus = prod(ds) ** l
            M = []
            for _ in cols:
                Y = prod(ds) + 1
                X = rng.randint(1, 20)
                B = [Y * (1 + rng.randint(1, 4) * prod(ds)) for _ in range(k)]
                C = [Y * rng.randint(-7, 7) for _ in range(k)]
                A = [(ds[i] * C[i] + X * B[i]) // Y for i in range(k)]
                for i in range(k):
                    assert A[i] * Y - X * B[i] == ds[i] * C[i]
                    num_shared += gcd(X, ds[i]) > 1
                row = []
                for S in cols:
                    size = len(S)
                    entry = (
                        X ** (j - size)
                        * Y ** (size - h)
                        * prod(A[i] if i in S else B[i] for i in range(k))
                    )
                    expansion = 0
                    for t in range(size + 1):
                        for T in combinations(S, t):
                            expansion += X ** (j - t) * prod(
                                C[i] * ds[i] if i in T else B[i] for i in range(k)
                            )
                    assert entry * Y**h == expansion
                    row.append(entry)
                M.append(row)
            det = determinant(M)
            assert det % modulus == 0
            count += 1
            common += gcd(*ds) > 1
            nonzero += det != 0
    print(
        "minors, nonsingular, common factors, shared numerator",
        count,
        nonzero,
        common,
        num_shared,
    )
    for k, num, den, factor in ((20000, 4, 1, 100), (50000, 16, 5, 200)):
        h, j = k // 2 - k // factor, k // 2 + k // factor
        m = 0
        coeff = 1
        for i in range(j + 1):
            if i >= h:
                m += coeff
            coeff = coeff * (k - i) // (i + 1)
        assert den * (2 * k + 3 * j - 4 * h) * m < num * k * (m - 2 ** (k - 1))
        print("band inequality at", k, "and exponent", F(num, den))


def incidences():
    points = list(product(range(1, 20), repeat=2))
    lines = set()
    for (x, y), (u, v) in combinations(points, 2):
        a, b = v - y, x - u
        g = gcd(a, b)
        if (a, b) < (0, 0):
            g = -g
        lines.add((a // g, b // g, (a * x + b * y) // g))
    bins = defaultdict(list)
    removed = 0
    for x, y in points:
        if x % 5 == 0 or y % 5 == 0 or x % 5 == y % 5:
            removed += 1
        else:
            bins[x // 5, y // 5, x % 5 < y % 5].append((x, y))
    contacts = extras = 0
    for (i, j, upper), group in bins.items():
        cnt = []
        for a, b, c in lines:
            # strict crossing of the triangle interior
            first = 5 * (a * i + b * j) - c
            mid = first + 5 * (b if upper else a)
            last = first + 5 * (a + b)
            if not min(first, mid, last) < 0 < max(first, mid, last):
                continue
            used = 0
            for x, y in group:
                if a * x + b * y == c:
                    if (a + b + c + x + y) % 3:
                        used += 1
                    else:
                        extras += 1
            cnt.append(used)
        edges = sum(cnt)
        off = sum(t * (t - 1) for t in cnt)
        assert off <= len(group) * (len(group) - 1)
        assert edges**2 <= len(cnt) * (edges + off)
        contacts += edges
    print(
        "lines, triangles, boundaries, edges, extra",
        len(lines),
        len(bins),
        removed,
        contacts,
        extras,
    )


if __name__ == "__main__":
    slopes()
    fractions()
    minors()
    incidences()
