"""Exact finite tests for additive recovery, Python 3.10+."""

import runpy
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

base = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else Path(__file__).resolve().parents[1] / "ordered-slots"
)
det = runpy.run_path(str(base / "check_volume.py"))["det"]


def schedules():
    eps = F(1, 10000)
    gaps = []
    for a, mu in product((F(".992"), F(1)), (F("2.70"), F("2.71"))):
        u = F("2.795") * a - mu + eps
        v = F("2.953") * a - mu + 2 * eps
        w = 1 + 2 * a - mu + 3 * eps
        assert mu > F("2.699") * a and 0 < u < v < w
        S = 4 * u + 3 * (v - u) + 2 * (w - v)
        assert S == 2 + F("9.748") * a - 4 * mu + 9 * eps
        assert 4 * a - mu - w == 2 * a - 1 - 3 * eps
        gaps.append(1 - S - 16 * (1 - a) - 2 * eps)
    assert min(gaps) == F(884, 10**6)
    assert F(".010477") < F(".00694") * F("1.510477")
    print("minimum incidence margin", min(gaps))


def paths(k, D):
    """Return the allowable exponent tuples and their bracket factorizations."""
    out = {}

    def add(i, right, pairs, e):
        if i < 0:
            out[e] = pairs
            return
        for u in range(min(D, len(right)) + 1):
            add(
                i - 1,
                right[u:] + [i] * (D - u),
                pairs + [(i, j) for j in right[:u]],
                (u,) + e,
            )

    add(k - 1, [], [], ())
    return out


def bases():
    runs = total = 0
    for k, D in product(range(2, 9), (2, 4, 6)):
        if k >= 7 and D == 6:
            continue
        P = paths(k, D)
        m = k * D // 2
        levels = [0] * (m + 1)
        for e, p in P.items():
            assert all(
                0 <= e[i] <= min(D, sum(D - 2 * v for v in e[i + 1 :]))
                for i in range(k)
            )
            assert all(sum(i in b for b in p) <= D for i in range(k))
            assert all(sum(i == b[0] for b in p) == e[i] for i in range(k))
            levels[sum(e)] += 1
        hist = [1]
        for _ in range(k):
            hist = [sum(hist[max(0, j - D) : j + 1]) for j in range(len(hist) + D)]
        assert levels == [hist[s] - (hist[s - 1] if s else 0) for s in range(m + 1)]
        assert sum(map(sum, P)) == m * len(P) - sum(hist[:m])
        total += len(P)
        runs += 1
    print("basis families, bracket products", runs, total)


def determinants():
    k, D = 3, 2
    P = paths(k, D)
    weight = sum(map(sum, P))

    def column(M, r, t, slot):
        C = [1 + M * (1 + (i * i + 2 * t * t) % (13 + i)) for i in range(k)]
        A = [r[i] + t + M * (i + 2 * t + 1) for i in range(k)]
        for i in range(k):
            while gcd(A[i], C[i]) > 1:
                A[i] += M
        if slot < k:
            c = -M * pow(A[slot], -1, C[slot]) % C[slot]
            a = (M + c * A[slot]) // C[slot]
            assert a * C[slot] - c * A[slot] == M
            A[slot] += a
            C[slot] += c
        out = []
        for p in P.values():
            z = prod(A[i] * C[j] - A[j] * C[i] for i, j in p)
            out.append(
                z * prod(C[i] ** (D - sum(i in edge for edge in p)) for i in range(k))
            )
        return out

    tests = nz = 0
    for M, s in product([4, 5, 7, 9, 10, 11, 15, 21], range(10)):
        r = (1, 2 + s, 6 + s * s)
        a = []
        for i in range(len(P)):
            b = column(M, r, i + s, k)
            if i % 2:
                b = [y - x for x, y in zip(b, column(M, r, i + s, (s + i) % k))]
            a.append(b)
        z = det(a)
        assert z % (M**weight) == 0
        tests += 1
        nz += bool(z)
    assert nz > 0
    print("column determinants, nonsingular, order", tests, nz, weight)


def reduction():
    total = nonunit = 0
    for v, w, c, a in product(range(5, 31), range(5, 31), range(1, 21), range(-9, 10)):
        g = gcd(v, w)
        V, W = v // g, w // g
        e = gcd(W, c)
        if a * g % e:
            continue
        M = W // e
        if M < 2:
            continue
        for b in range(1, 9):
            z, r = divmod(a * v + b * w, c)
            if r or gcd(a, b, c) > 1:
                continue
            h = gcd(g * a, c)
            A, C = g * a // h, c // h
            assert h % e == 0 and gcd(C, M) == 1
            assert (V * A - z * C) % M == 0
            total += 1
            nonunit += e > 1
    print("reduced residues, common factors removed", total, nonunit)


def slots():
    cases = unions = ranks = 0
    for d, k, n in [(6, 9, 14), (5, 8, 11), (4, 6, 8)]:
        for s in range(2, k + 1):
            for S in combinations(range(k), s):
                cases += 1
                target = {5: 8, 6: 11}.get(s, s)
                if s <= d:
                    moves = [tuple(b[i] for i in S) for b in combinations(range(n), k)]
                    W = set().union(*moves)
                    assert len(W) >= s + n - k and len(W) >= target
                    # One recovered support reaches the whole union.
                    D = set(moves[0])
                    while True:
                        M = D.union(*(w for w in moves if len(set(w) - D) <= 1))
                        if M == D:
                            break
                        D = M
                    assert D == W
                    unions += 1
                    continue
                T = tuple(i - S[0] for i in S)
                j = T[-1] + 1
                assert n - k + j >= j + (j - d)
                assert n - k + j >= {6: 11, 5: 8, 4: 2}[d]
                for m in range(j + 1, j + j - d + 1):
                    U = set().union(
                        *(tuple(b[i] for i in T) for b in combinations(range(m), j))
                    )
                    if m == j + 1 and len(T) < j:
                        assert len(U) >= s + 2
                    else:
                        assert len(U) == m
                    ranks += 1
    print("support patterns, sliding unions, rank tests", cases, unions, ranks)


if __name__ == "__main__":
    schedules()
    bases()
    determinants()
    reduction()
    slots()
