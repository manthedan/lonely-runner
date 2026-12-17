"""Exact degree-slice clipping for compatible signs on pairs of omitted slots."""

import sys
from fractions import Fraction
from functools import cache
from math import comb


@cache
def forests(n):
    if not n:
        return ((),)
    return tuple(
        (tree,) + f
        for m in range(1, n + 1)
        for tree in trees(m)
        for f in forests(n - m)
        if not f or tree <= f[0]
    )


@cache
def trees(n):
    return tuple((s, f) for f in forests(n - 1) for s in range(2))


def matrix(f):
    signs = []
    last = []

    def walk(t):
        s, children = t
        i = len(signs)
        signs.append(s)
        last.append(i)
        for child in children:
            walk(child)
        last[i] = len(signs) - 1

    walk((0, ()))
    for t in f:
        walk(t)
    return tuple(
        tuple(-1 if i == j else s ^ (i < j <= last[i]) for j in range(len(signs)))
        for i, s in enumerate(signs)
    )


def canonical(H):
    k = len(H)
    forms = []
    for root in range(k):
        if len(set(H[root])) != 2:
            continue
        flip = H[root][int(not root)]
        vertices = set(range(k)) - {root}
        desc = {
            i: {j for j in vertices if j != i and H[i][j] != H[i][root]}
            for i in vertices
        }

        def subtree(S, root=root, flip=flip, desc=desc):
            return tuple(
                sorted(
                    (H[i][root] ^ flip, subtree(desc[i]))
                    for i in S
                    if not any(i in desc[j] for j in S)
                )
            )

        forms.append(subtree(vertices))
    return min(forms)


def patterns(k, min_degree=1):
    representatives = []
    for f in forests(k - 1):
        H = matrix(f)
        if any(not min_degree <= sum(col) + 1 <= k - 1 - min_degree for col in zip(*H)):
            continue
        if f == canonical(H):
            representatives.append(f)
    return representatives


def central(k, d):
    return sum(
        (-1) ** i * comb(k, i) * comb(k * d // 2 - i * (d + 1) + k - 1, k - 1)
        for i in range(k * d // 2 // (d + 1) + 1)
    )


def clip(k, d, min_degree=1, *, progress=False):
    assert k >= 3 and d >= 1 and k * d % 2 == 0
    n = central(k, d)
    target = k * d // 2
    w = (k * d * n - (d + 1) ** k + n) // 2
    bits = ((d + 1) ** k).bit_length() + 1
    base = 1 << bits
    mask = base - 1
    trunc = (1 << (bits * (target + 1))) - 1
    monomial = [[1 << (bits * j) for j in range(d + 1)]]
    monomial.append(monomial[0][::-1])
    starts = patterns(k, min_degree)
    totals = {f: 0 for f in starts}
    if progress:
        print(k, d, min_degree, len(starts), flush=True)

    def state(v):
        suffix = [0] * (d + 2)
        for r in range(d, -1, -1):
            suffix[r] = suffix[r + 1] + v[r]
        return v, suffix

    def xsum(s, i, j):
        if i > j:
            return 0
        lo = i if s == 0 else d - j
        return ((1 << (bits * (j - i + 1))) - 1) // mask << (bits * lo)

    @cache
    def build(f):
        s, children = f[0]
        if len(f) == 1:
            if not children:
                return state(monomial[s])
            v, V = build(children)
            out = [0] * (d + 1)
            for r in range(d + 1):
                lower = max(r, t - d + r)
                first = V[lower] * monomial[s][r] if lower <= d else 0
                second = v[r] * xsum(s, r + 1, min(d, d + r - t))
                out[r] = (first + second) & trunc
            return state(out)
        a, A = build(f[:1])
        b, B = build(f[1:])
        out = [0] * (d + 1)
        for r in range(d + 1):
            p, q = max(r, t - r), max(r + 1, t - r)
            x = a[r] * B[p] if p <= d else 0
            y = b[r] * A[q] if q <= d else 0
            out[r] = (x + y) & trunc
        return state(out)

    for t in range(1, 2 * d + 1):
        weights = [xsum(0, max(0, t - r), d) for r in range(d + 1)]
        for f in starts:
            vals, _ = build(f)
            totals[f] += (
                sum(a * b for a, b in zip(vals, weights)) >> (bits * target) & mask
            )
        build.cache_clear()
        if progress and t % 10 == 0:
            print("finished", t, flush=True)
    M = max(totals.values())
    worst = [f for f in totals if totals[f] == M]
    bound = (k * d * n - (2 + Fraction(1, k - 1)) * M) / (w - M)
    if progress:
        print("maximizers", worst, flush=True)
        print("threshold", k, d, n, w, M, bound, float(bound), flush=True)
    return totals


if __name__ == "__main__":
    clip(*map(int, sys.argv[1:]), progress=True)
