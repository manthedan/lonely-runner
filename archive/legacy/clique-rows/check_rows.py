"""Exact diagnostics for the polynomial and its use on incidence rows."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import ceil, comb, gcd, prod
from random import Random


def equation_count(r, m):
    total, c = 0, 1
    for s in range(m):
        total += (r - s + 1) * c
        c = c * (r - s) // (s + 1)
    return total


def codimension():
    checked = []
    for w in (Fraction(1, 2), Fraction(2, 3), Fraction(4, 5), Fraction(9, 10)):
        r = 32
        gamma = (1 + w) / 4
        while True:
            m = ceil(r * gamma)
            if 1 + r * w / 2 < m and comb(r, r // 2) > (3 * r + 2) * equation_count(
                r, m
            ):
                checked.append((r, m))
                break
            r *= 2
            assert r <= 65536
    print("dimension bounds at r,m", checked)


def mat(A, x):
    (a, b), (c, d) = A
    u, v = x
    return a * u + b * v, c * u + d * v


def jet_column(word, matrices, m):
    r = len(matrices)
    for size in range(m):
        for exc in combinations(range(r), size):
            # coefficient vector in t for X=(t,1), with X_i=(1,0) on exc
            poly = [1]
            for i, B in enumerate(matrices):
                a, b = B[int(i not in word)]
                if i in exc:
                    poly = [a * z for z in poly]
                else:
                    poly = [a * x + b * y for x, y in zip([0] + poly, poly + [0])]
            yield from poly


def kernel(words, matrices, m):
    # Keep the integer linear combination of columns alongside each pivot.
    pivots = {}
    n = equation_count(len(matrices), m)
    for i, word in enumerate(words):
        v = list(jet_column(word, matrices, m))
        assert len(v) == n
        v += [int(j == i) for j in range(len(words))]
        for k in range(n):
            if v[k] == 0:
                continue
            if k not in pivots:
                pivots[k] = v
                break
            old = pivots[k]
            a, b = old[k], v[k]
            v = [a * x - b * y for x, y in zip(v, old)]
            g = gcd(*v)
            v = [x // g for x in v]
        else:
            return v[n:], len(pivots)
    raise AssertionError("No dependency")


def jet():
    r, m = 10, 2
    indices = (6, 10, 14, 22, 26, 34, 38, 46, 58, 62)
    # One-based M_i=((1,0),(2i,p_i)) and its adjugate B_i.
    matrices = [((p, 0), (-2 * i - 2, 1)) for i, p in enumerate(indices)]
    words = list(combinations(range(r), r // 2))
    rng = Random(1696)
    rng.shuffle(words)
    coeffs, pivots = kernel(words, matrices, m)
    terms = [
        (b, tuple(int(i not in word) for i in range(r)))
        for b, word in zip(coeffs, words)
        if b
    ]

    def evaluate(U):
        return sum(b * prod(x[j] for x, j in zip(U, word)) for b, word in terms)

    ident = 0
    for X in product(range(-2, 3), repeat=2):
        for Y in product(range(-1, 2), repeat=2):
            for j in range(r):
                assert (
                    evaluate(
                        [mat(B, X if i != j else Y) for i, B in enumerate(matrices)]
                    )
                    == 0
                )
                ident += 1
    print(
        "columns, first pivots, support, repeated-vector identities",
        len(words),
        pivots,
        len(terms),
        ident,
    )

    # Test several moduli sharing factors with the indices.
    count, nonzero, reduced, tight = 0, 0, 0, 0
    for q in range(2, 74):
        loss = gcd(q**m, prod(indices))
        assert loss <= prod(gcd(q, p) ** m for p in indices)
        for _ in range(500 if q == 2 else 15):
            y = (rng.randrange(1, q), rng.randrange(q))
            U = []
            for i, p in enumerate(indices, 1):
                g = gcd(q, p)
                a = rng.randrange(q) * (g // gcd(g, y[1] - 2 * i * y[0]))
                u = a * y[0] + q * rng.randint(-3, 3)
                v = ((a * (y[1] - 2 * i * y[0]) // g) * pow(p // g, -1, q // g)) % (
                    q // g
                ) + (q // g) * rng.randint(-3, 3)
                x = mat(((1, 0), (2 * i, p)), (u, v))
                assert all((z - a * b) % q == 0 for z, b in zip(x, y))
                assert mat(matrices[i - 1], x) == (p * u, p * v)
                U.append((u, v))
            F = evaluate(U)
            assert F % (q**m // loss) == 0
            count += 1
            nonzero += int(F != 0)
            reduced += int(loss > 1)
            tight += int(loss > 1 and gcd(q**m, F) == q**m // loss)
    assert nonzero and tight
    print(
        "evaluations, nonzero, with common factors, exact gcd loss",
        count,
        nonzero,
        reduced,
        tight,
    )


def grouping(p, R):
    # All affine lines on F_p^2 are cliques. Row colors are slopes, encoded
    # by integers. Partition the two old coordinates into consecutive bins.
    def color(L, T):
        dx, dy = T[0] - L[0], T[1] - L[1]
        return p if dx == 0 else (dy * pow(dx, -1, p)) % p

    V = list(product(range(p), repeat=2))
    A, B = (0, 0), (1, 0)

    def cell(u):
        return R * u // (p + 1)

    labels = {T: (color(A, T), color(B, T)) for T in V if T not in (A, B)}
    bins = Counter((cell(u), cell(v)) for u, v in labels.values())
    groups = Counter()
    exceptional = 0
    for L in V:
        if L in (A, B):
            continue
        k = L[0] + L[1]
        for T, (u, v) in labels.items():
            if T == L:
                continue
            t = color(L, T)
            if (t - L[0]) * (u + v - t - k):
                continue
            if t == L[0]:
                exceptional += 1
                continue
            groups[L, t, cell(u), cell(v)] += 1
    crossed = Counter((L, t) for L, t, _, _ in groups)
    assert max(crossed.values()) <= 2 * R - 1
    M = sum(groups.values())
    within = sum(z * (z - 1) for z in groups.values())
    upper = p * sum(z * (z - 1) for z in bins.values())
    assert 0 < within <= upper
    assert M * M <= len(groups) * (within + M)
    assert 0 < exceptional <= p * len(V)
    print(
        "columns, selected, exceptional, groups, ordered pairs, upper",
        len(labels),
        M,
        exceptional,
        len(groups),
        within,
        upper,
    )


codimension()
jet()
grouping(23, 4)
