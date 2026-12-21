"""Integer certificates for the partial character in singletons.md."""

from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import isqrt

SCALE = 10**15
STEP = 100000
P = [
    p for p in range(31, 10001, 6)
    if all(p % d for d in range(2, isqrt(p) + 1))
]


def ceil(a, b):
    return -(-a // b)


def exp_upper(a, b):
    # At scale SCALE, upper bound exp(a/b) by
    # (1-a/(2**16 b))^(-2**16), rounding up.
    b *= 65536
    x = ceil(SCALE * b, b - a)
    for _ in range(16):
        x = ceil(x * x, SCALE)
    return x


def tail(k):
    """T(s) bounds Pr(sum 1/p >= s), inclusion probabilities k/p."""
    parts = [(0, 1)]
    den = 1
    for p in P[:13]:
        parts = [(x, w * (p - k)) for x, w in parts] + [
            (x + ceil(STEP, p), w * k) for x, w in parts
        ]
        den *= p
    assert sum(w for _, w in parts) == den
    # Chernoff bounds on the independent remainder, at steps of 1/STEP.
    best = [SCALE] * (STEP + 1)
    for L in (50, 100, 200, 300, 400, 500, 700, 900, 1200, 1600):
        current = exp_upper(k * L, 10000 - L)
        for p in P[13:]:
            current = ceil(
                current * ((p - k) * SCALE + k * exp_upper(L, p)),
                p * SCALE,
            )
        for x in range(STEP + 1):
            best[x] = min(best[x], current)
            current = ceil(current * STEP, STEP + L)

    def bound(s):
        n = min(STEP, int(Q(s) * STEP) - 1)
        return Q(sum(w * best[max(n - x, 0)] for x, w in parts), SCALE * den)

    return bound


def probabilities(verbose=False):
    F, G = tail(1), tail(3)
    p, q = Q(1, 13), Q(1, 19)
    a, b, c = Q(".010"), Q(".009"), Q(".041")

    def full(r):
        return (
            p * q * F(r - p - q) + p * (1 - q) * F(r - p)
            + (1 - p) * q * F(r - q) + (1 - p) * (1 - q) * F(r)
        )

    assert full(Q(".07")) < Q(".09")
    assert full(Q(".145")) < Q(".00056")
    assert full(Q(".087")) < Q(".0185")
    assert full(Q(".11")) < Q(".0072")
    assert full(Q(".05")) < Q(".16")
    missing = (
        p * q + p * (1 - q) * F(a) + q * (1 - p) * F(b)
        + (1 - p) * (1 - q) * F(c)
    )
    if verbose:
        print("Tail", float(missing), float(full(Q(".145"))))
    assert missing < Q(".0335")
    for i, j in product(range(2), repeat=2):
        t = i * a + j * b + (3 - i - j) * c
        bad = 0
        for u, v in product((i, i + 1), (j, j + 1)):
            f, g = (3 - 2 * i) * p, (3 - 2 * j) * q
            w = (f if u > i else 1 - f) * (g if v > j else 1 - g)
            score = (
                p * (0, 3, 5)[u] + q * (0, 3, 5)[v]
                + 2 * max(c, (a + p) * (u == 1), (b + q) * (v == 1))
            )
            bad += w * G((Q(".99") - score) / 3 - t)
        charge = i * p + j * q + t + 4 * bad
        if verbose:
            print(i, j, float(charge))
        assert charge < Q(".23")
    assert Q(".23") + Q(9, 2) * Q(".170") < 1


# Cyclic upper bounds on the trimmed alphabet.
rows = [frozenset(i for i in range(7) if m >> i & 1) for m in range(128)]
aps = {frozenset((i + j) % 7 for i in range(3)) for j in range(7)}
trim = [U for U in rows if len(U) <= 2 or U in aps]


def cycle(marker, scores, upper):
    edges = []
    for i, U in enumerate(trim):
        sums = {(x + y) % 7 for x in marker for y in U if x or y}
        edges.extend((i, j) for j, V in enumerate(trim) if V.isdisjoint(sums))
    potential = [0] * len(trim)
    for _ in trim:
        old = potential.copy()
        for i, j in edges:
            potential[j] = max(potential[j], potential[i] + scores[i] - upper)
        if old == potential:
            break
    assert all(potential[j] - potential[i] >= scores[i] - upper for i, j in edges)


def support():
    for i in range(7):
        cycle({i, (i + 3) % 7}, [3 * len(U) - int(0 in U) for U in trim], 6)
    lo = Q(7, 3) - Q(".0001")
    assert lo - Q(22, 117) - 2 > Q(".145")
    for marker, a, b, d, e, f, upper, extra in [
        ({1, 2, 3}, 13, 13, 5, 3, 1, 24, 3),
        ({2, 3, 4}, 8, 7, 3, 1, 0, 14, 2),
        ({0, 1, 6}, 11, 9, 3, 2, 1, 17, 2),
    ]:
        scores = []
        for U in trim:
            k = lambda j, U=U: len(U & {0, j, -j % 7})
            corner = (U == {0, 1, 2}) or (U == {0, 5, 6})
            scores.append(
                a * (U <= {0}) + b * len(U) - d * (2 * (len(U) == 3) - corner)
                - e * k(2) - f * k(3)
            )
        cycle(marker, scores, upper)
        assert max(scores) <= upper + extra
        bound = upper + Q(".07") * extra - b * lo + Q(2, 3) * d + Q(21, 19) * (e + f)
        assert bound < a * Q(".134")


# Winding tests on four marked vertices and six translated rows.
vertices = tuple(range(4))
edges = tuple(combinations(vertices, 2))
templates = [
    ((1, 3, 1), (2, 3, 2, 3, 2, 3), 26),
    ((1, 4, 1), (3, 5, 3, 3, 2, 3), 26),
    ((1, 5, 2), (6, 6, 4, 6, 4, 4), 24),
]


def faces(t):
    a, b, c, d, e, f = t
    return tuple(s % 7 for s in (a + d - b, b + f - c, c - e - a, e - f - d))


def templates_cover():
    have = set()
    for t, _, _ in templates:
        labels = dict(zip(edges, (0, 0, 0) + t))

        def lab(i, j, labels=labels):
            return labels[i, j] if i < j else -labels[j, i]

        for p in permutations(vertices):
            for sgn in (1, -1):
                have.add(faces(tuple(sgn * lab(p[i], p[j]) for i, j in edges)))
    for F in product(range(1, 7), repeat=4):
        if sum(F) in (7, 21):
            assert F in have


def octahedron(t, penalty, cap):
    R = [U for U in trim if len(U) < 2 or not any((j + 3) % 7 in U for j in U)]
    # Opposite pairs of vertices are (01,23), (02,13), (03,12).
    order = (0, 5, 1, 4, 2, 3)
    N = list(range(len(R)))
    full = list(product(N, repeat=2))
    tiny = [s for s in full if R[s[0]] in (set(), {0}, {0, 1}, {0, 2}, {0, 1, 2})]
    assert len(R) == 29 and len(tiny) == 5 * len(R)
    size = [len(U) for U in R]
    tables = []
    for d, charge in zip((0, 0, 0) + t, penalty):
        tables.append([
            [charge * bool({(x + d) % 7 for x in U} & V) for V in R]
            for U in R
        ])

    def make(i, j):
        A = set(edges[order[i]])
        B = set(edges[order[j]])
        a, b = (A - B).pop(), (B - A).pop()
        if a < b:
            return tables[edges.index((a, b))]
        return list(zip(*tables[edges.index((b, a))]))

    def profiles(g, h, ids):
        X, Y, Z, W = [make(i, j) for i in (g, g + 1) for j in (h, h + 1)]
        return [
            [
                size[a] + size[b] + size[c] + size[d]
                - X[a][c] - Y[a][d] - Z[b][c] - W[b][d]
                for c, d in full
            ]
            for a, b in ids
        ]

    # For (x,y,z) opposite-pair states, the expression is
    # A[x,y]+B[x,z]+C[y,z]. Encode the last index by bits.
    A = profiles(0, 2, tiny)
    B = profiles(0, 4, tiny)
    C = profiles(2, 4, full)

    def bits(row):
        groups = {}
        for z, val in enumerate(row):
            groups[val] = groups.get(val, 0) | (1 << z)
        return groups

    def above(row):
        groups = bits(row)
        # Each pair contribution lies in [-24,12]. Threshold lies in [0,74].
        out = [0] * 75
        for v in reversed(range(12)):
            out[v] = out[v + 1] | groups.get(v + 1, 0)
        return out

    columns = list(map(above, C))
    for row, other in zip(A, B):
        by_val = bits(other)
        for v, col in zip(row, columns):
            assert not any(group & col[cap - v - w] for w, group in by_val.items())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    probabilities()
    support()
    templates_cover()
    for test in templates:
        octahedron(*test)
    print("All tail, cycle and octahedron checks passed.")
