#!/usr/bin/env python3
"""Companion verifier for

    "Half-Integer Shifts and Collision Defects
     in the Shifted Lonely Runner Conjecture" (version 3).

Standalone (Python 3 standard library only), exact int/Fraction arithmetic only:
no binary floats, no assert statements, safe under ``python3 -OB``.

    python3 -OB verify_paper.py          default run (about 30 s)
    python3 -OB verify_paper.py --full   adds the heavier box exhaustions (about 70 s)

The only accepted argument is the ASCII option ``--full``; anything else is rejected with exit status 2,
so that a mistyped or typographically altered flag cannot silently fall back to the default run.

Notation.  V is a set of k distinct positive integer speeds, q = k + 1,
||x|| is the distance from x to the nearest integer, and

    L(V; alpha) = max_t min_i ||v_i t + alpha_i||.

Each block below prints one line ``[Cnn] ... PASS``; the appendix of the paper maps
every theorem, proposition and table to these labels (the numbering below is that of the paper).
"""
import sys
import time
from fractions import Fraction as F
from functools import reduce
from itertools import combinations, product
from math import comb, gcd, lcm

H = F(1, 2)
Z = F(0)

# The five 6-sets with a failing half-integer shift (Table 3): (V, B), B = runners started at 1/2.
FAIL6 = [
    ((1, 2, 3, 4, 6, 9), (2, 3, 4, 6)),
    ((1, 2, 3, 4, 7, 9), (2, 3, 4)),
    ((1, 2, 3, 4, 8, 12), (2, 3, 4, 8)),
    ((1, 3, 4, 5, 6, 9), (3, 4, 5, 6)),
    ((2, 3, 4, 5, 6, 9), (4, 6, 9)),
]
L0_FAIL6 = [F(1, 5), F(1, 5), F(1, 5), F(2, 13), F(1, 5)]
# The three 8-sets with a failing half-integer shift: (V, B, L(V; alpha), L(V)).
FAIL8 = [
    ((1, 3, 4, 5, 6, 7, 9, 11), (3, 4, 5, 6, 7), F(3, 28), F(2, 15)),
    ((1, 2, 3, 4, 6, 8, 10, 15), (2, 3, 4, 6, 8, 10), F(5, 46), F(1, 6)),
    ((1, 2, 3, 4, 8, 11, 12, 16), (2, 3, 4, 8, 16), F(1, 10), F(1, 5)),
]


def check(ok, info):
    if not ok:
        raise ValueError(info)


def dist(x):
    x = x % 1
    return min(x, 1 - x)


def half(V, B):
    return [H if v in B else Z for v in V]


def unit(k, j, a):
    return [F(a) if i == j else Z for i in range(k)]


class Lcg:
    """Deterministic generator, independent of the ``random`` module."""

    def __init__(self, seed):
        self.s = seed

    def below(self, n):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.s >> 33) % n

    def subset(self, N, k):
        S = set()
        while len(S) < k:
            S.add(1 + self.below(N))
        return sorted(S)


# ----------------------------------------------------------------------------
# Exact engines
# ----------------------------------------------------------------------------

def exact_L(V, al):
    """Exact L(V; alpha) (Lemma 2.1 of the paper).

    A maximum of f(t) = min_i ||v_i t + alpha_i|| is attained where a rising branch of
    runner i meets a falling branch of runner j (i = j being the tent peak), that is at
    (v_i + v_j) t + alpha_i + alpha_j in Z.  All candidates are evaluated in integers.
    """
    k = len(V)
    D = reduce(lcm, [F(a).denominator for a in al], 1)
    A = [int(F(a) * D) for a in al]
    bn, bd = -1, 1
    for i in range(k):
        for j in range(i, k):
            s = V[i] + V[j]
            M = D * s
            for m in range(s):
                num = m * D - A[i] - A[j]
                r = M
                for x in range(k):
                    y = (V[x] * num + A[x] * s) % M
                    if 2 * y > M:
                        y = M - y
                    if y < r:
                        r = y
                        if r * bd <= bn * M:
                            break
                if r * bd > bn * M:
                    bn, bd = r, M
    return F(bn, bd)


def brute_L(V, al, N):
    """max over the grid t = n/N of min_i ||v_i t + alpha_i|| (integer arithmetic; N alpha_i must be integral)."""
    A = [int(F(a) * N) for a in al]
    best = 0
    for n in range(N):
        cur = N
        for v, a in zip(V, A):
            y = (v * n + a) % N
            cur = min(cur, y, N - y)
        best = max(best, cur)
    return F(best, N)


def centres(V, al):
    """Map p -> list of speeds v_i with v_i p + alpha_i in Z (the zero set of runner i is C_i(alpha))."""
    cen = {}
    for v, a in zip(V, al):
        for m in range(v):
            cen.setdefault(((m - F(a)) / v) % 1, []).append(v)
    return cen


def collision_number(V, al):
    return max(len(x) for x in centres(V, al).values())


def keff(V, al):
    return sum(F(1, min(vs)) for vs in centres(V, al).values())


def half_masks(speeds, q):
    """Bitmask decision data for half-integer shifts at threshold 1/q.

    Candidate times are all right end points of the open bad arcs, t = (q i + 2)/(2 q v):
    there v t = i/2 + 1/q.  A non-empty closed good set {t : all ||v_i t + b_i/2|| >= 1/q}
    is a proper closed subset of the circle, so it contains the right end point of a bad arc
    of one of its own runners.  masks[b][v] flags the candidates at which a runner of speed v
    started at b/2 is at distance >= 1/q.
    """
    D = 2 * q * reduce(lcm, speeds, 1)
    grid = sorted({(q * i + 2) * (D // (2 * q * v)) for v in speeds for i in range(2 * v)})
    masks = [
        {v: sum(1 << n for n, t in enumerate(grid) if D // q <= (v * t + b * (D // 2)) % D <= D - D // q)
         for v in speeds}
        for b in range(2)
    ]
    return masks


def failing_half_classes(V, masks):
    """Half-integer shifts of V below 1/q, one per class of the gauge t -> t + 1/2 (pivot odd runner kept at 0)."""
    k = len(V)
    piv = next((i for i in range(k) if V[i] % 2), None)
    out = []
    bits = [0] * k

    def rec(i, m):
        if i == k:
            if m == 0:
                out.append(tuple(bits))
            return
        for b in ((0,) if i == piv else (0, 1)):
            bits[i] = b
            rec(i + 1, m & masks[b][V[i]])

    rec(0, -1)
    return out


def half_survives(V, bits, masks):
    m = -1
    for v, b in zip(V, bits):
        m &= masks[b][v]
    return m != 0


# ----------------------------------------------------------------------------
# Section 2: half-integer shifts
# ----------------------------------------------------------------------------

def c01_engines():
    """Lemma 2.1: the exact engine against a brute-force grid and against known values."""
    rng = Lcg(31)
    n = 0
    for _ in range(40):
        k = 2 + rng.below(3)
        V = rng.subset(7, k)
        den = (2, 3, 4, 5, 6)[rng.below(5)]
        al = [F(rng.below(den), den) for _ in V]
        N = 2 * den * reduce(lcm, [a + b for a in V for b in V])
        check(exact_L(V, al) == brute_L(V, al, N), ("engine vs grid", V, al))
        n += 1
    for k in range(1, 17):
        V = list(range(1, k + 1))
        check(exact_L(V, [Z] * k) == F(1, k + 1), ("L([k]) = 1/(k+1)", k))
    check(exact_L([1, 3, 4, 7], [Z] * 4) == F(1, 5), "L({1,3,4,7})")
    # gauge invariance alpha -> alpha + t0 v
    for V, al, t0 in (([1, 2, 4], [F(1, 7), Z, F(3, 7)], F(2, 9)), ([2, 3, 5, 7], [H, Z, F(1, 3), Z], F(5, 11))):
        sh = [(a + t0 * v) % 1 for v, a in zip(V, al)]
        check(exact_L(V, al) == exact_L(V, sh), "gauge invariance of L")
        check(collision_number(V, al) == collision_number(V, sh), "gauge invariance of c")
    return n


def c02_dictionary():
    """Proposition 2.3: 1 - 2 L(V; alpha) = min over n = 1_A mod 2 of max_{i<j} |n_i v_j - n_j v_i|/(v_i+v_j)."""
    n = 0
    for V in ([1, 2], [2, 3], [1, 2, 3], [1, 3, 4], [2, 3, 5], [1, 3, 5], [1, 2, 3, 4]):
        k = len(V)
        par = tuple(v % 2 for v in V)
        for bits in product((0, 1), repeat=k):
            sigma = tuple(1 - b for b in bits)
            Lv = exact_L(V, [F(b, 2) for b in bits])
            best = None
            for nn in product(*[range(-1, v + 1) for v in V]):
                m = [2 * nn[i] + sigma[i] for i in range(k)]
                cur = max(F(abs(m[i] * V[j] - m[j] * V[i]), V[i] + V[j]) for i in range(k) for j in range(i + 1, k))
                if best is None or cur < best:
                    best = cur
            check(1 - 2 * Lv == best, ("coset dictionary", V, bits))
            twin = tuple((b + p) % 2 for b, p in zip(bits, par))
            check(exact_L(V, [F(b, 2) for b in twin]) == Lv, ("gauge t -> t + 1/2", V, bits))
            check((Lv == H) == (sigma == (0,) * k or sigma == par), ("class of value 1/2", V, bits))
            n += 1
    # Remark 2.4: N(y) = min_t max_i |y_i - t v_i|, so N is the gauge of the projection of [-1,1]^k along v and
    # 2N is the gauge of the projection of [-1/2,1/2]^k.  The minimum over t is attained where two of the
    # functions |y_i - t v_i| cross, or at a zero of one of them.
    m = 0
    for V in ([1, 2], [1, 2, 3], [2, 3, 5], [1, 3, 4, 7]):
        k = len(V)
        for y in product(range(-2, 3), repeat=k):
            Nv = max(F(abs(V[j] * y[i] - V[i] * y[j]), V[i] + V[j]) for i in range(k) for j in range(i + 1, k))
            ts = {F(y[i], V[i]) for i in range(k)}
            ts |= {F(y[i] + y[j], V[i] + V[j]) for i in range(k) for j in range(i + 1, k)}
            ts |= {F(y[i] - y[j], V[i] - V[j]) for i in range(k) for j in range(i + 1, k)}
            check(min(max(abs(y[i] - t * V[i]) for i in range(k)) for t in ts) == Nv, ("gauge of the cube", V, y))
            m += 1
    y = (1, -1)
    check(F(abs(2 * y[0] - 1 * y[1]), 3) == 1, "N(1,-1) = 1 for v = (1,2): the cube [-1,1]^2 has gauge N, not 2N")
    return n, m


def c03_floors():
    """Proposition 2.5: L(V; a/m) >= L(V)/m; equal 2-adic valuation gives the floor 1/4, sharp on {1,3,5,7}."""
    n = 0
    for V in combinations(range(1, 7), 3):
        if reduce(gcd, V) != 1:
            continue
        L0 = exact_L(V, [Z] * 3)
        for m in (2, 3):
            mn = min(exact_L(V, [F(x, m) for x in a]) for a in product(range(m), repeat=3))
            check(L0 / m <= mn <= L0, ("torsion floor", V, m))
            n += 1
    for k in (2, 3, 4):
        for V0 in combinations((1, 3, 5, 7, 9, 11), k):
            for scale in (1, 2, 4):
                t = F(1, 4 * scale)
                for bits in product((0, 1), repeat=k):
                    check(all(dist(scale * v * t + F(b, 2)) == F(1, 4) for v, b in zip(V0, bits)), "quarter time")
                n += 1
    V = [1, 3, 5, 7]
    lh = min(exact_L(V, [F(b, 2) for b in bits]) for bits in product((0, 1), repeat=4))
    check(lh == F(1, 4) and exact_L(V, [Z] * 4) == H, "L_half({1,3,5,7}) = 1/4 = L/2")
    return n


def c04_range(top):
    """Theorem 2.6 without use of its proof: L_half([k]) = 1/(k+1) for all k <= top, by exhaustion of all starts.

    The first loop checks the times 1/q and 1/q + 1/2 for k = 1 mod 4 (the case q = 2 mod 4 of the proof).
    """
    for k in (5, 9, 13):
        h, q = (k + 1) // 2, k + 1
        for bits in product((0, 1), repeat=k):
            e = bits[h - 1]  # use t = 1/q + e/2: the half turn moves the odd runner h to the start 0
            check(all(q * dist(F(i, q) + F(e * i + bits[i - 1], 2)) >= 1 for i in range(1, k + 1)),
                  ("proof time", k, bits))
    for k in range(1, top + 1):
        V = tuple(range(1, k + 1))
        masks = half_masks(V, k + 1)
        check(not failing_half_classes(V, masks), ("[k] has a failing half-integer shift", k))
        check(exact_L(list(V), [Z] * k) == F(1, k + 1), ("L([k])", k))
    return top


def c05_census(full):
    """Theorems 2.7 and 2.8, Tables 2 and 3: the 3/22 certificate and the half-integer census."""
    sizes = {3: 20, 4: 16, 5: 36 if full else 20, 6: 26 if full else 14, 7: 18 if full else 13,
             8: 16 if full else 13}
    counts, fails = {}, {}
    for k, N in sizes.items():
        masks = half_masks(range(1, N + 1), k + 1)
        counts[k] = 0
        fails[k] = []
        for V in combinations(range(1, N + 1), k):
            if reduce(gcd, V) != 1:
                continue
            counts[k] += 1
            cl = failing_half_classes(V, masks)
            if cl:
                fails[k].append((V, cl))
    check(not fails[3] and not fails[4] and not fails[5] and not fails[7], "unexpected failure for k in {3,4,5,7}")
    check([V for V, _ in fails[6]] == [V for V, _ in FAIL6], ("6-set failures", fails[6]))
    for (V, B), (_, classes), L0 in zip(FAIL6, fails[6], L0_FAIL6):
        bits = tuple(int(v in B) for v in V)
        twin = tuple((b + v) % 2 for b, v in zip(bits, V))
        check(len(classes) == 1 and classes[0] in (bits, twin), ("unique failing class", V))
        check(exact_L(V, half(V, B)) == F(3, 22) < F(1, 7) <= exact_L(V, [Z] * 6) == L0, ("values", V))
        check(sum(v % 2 for v in V) >= 2, ("two odd speeds", V))
        # exact values on all 64 half-integer shifts: exactly the two gauge twins are below 1/7
        low = [b for b in product((0, 1), repeat=6) if exact_L(V, [F(x, 2) for x in b]) < F(1, 7)]
        check(sorted(low) == sorted({bits, twin}), ("exact 64-shift scan", V))
    check(F(1, 7) - F(3, 22) == F(1, 154), "gap 1/154")
    # Table 2: the explicit chain of closed arcs of radius 3/22 covering [0, 1/2] (proof of Theorem 2.7)
    V0, B0, rad = (1, 2, 3, 4, 6, 9), (2, 3, 4, 6), F(3, 22)
    pos = [(v * F(7, 22) + (H if v in B0 else Z)) % 1 for v in V0]
    check(pos == [F(7, 22), F(3, 22), F(5, 11), F(17, 22), F(9, 22), F(19, 22)], ("positions at t = 7/22", pos))
    check(min(dist(x) for x in pos) == rad, "f(7/22) = 3/22")
    chain = [(1, Z, F(-3, 22), F(3, 22)), (3, F(1, 6), F(4, 33), F(7, 33)), (2, F(1, 4), F(2, 11), F(7, 22)),
             (9, F(1, 3), F(7, 22), F(23, 66)), (4, F(3, 8), F(15, 44), F(9, 22)), (6, F(5, 12), F(13, 33), F(29, 66)),
             (9, F(4, 9), F(85, 198), F(91, 198)), (3, H, F(5, 11), F(6, 11))]
    for v, p, lo, hi in chain:
        check((v * p + (H if v in B0 else Z)) % 1 == 0 and lo == p - rad / v and hi == p + rad / v, ("arc", v, p))
    check(chain[0][2] <= 0 and chain[-1][3] >= H and all(b[2] <= a[3] for a, b in zip(chain, chain[1:])), "chain")
    check(chain[2][3] == chain[3][2] == F(7, 22), "the arcs of runners 2 and 9 touch at t = 7/22")
    check(exact_L([1, 2, 3, 4, 6, 9], [H, H, Z, H, H, H]) == F(3, 22), "twin form: runner 3 alone at 0")
    want8 = sorted(r[0] for r in FAIL8) if full else [FAIL8[0][0]]
    check(sorted(V for V, _ in fails[8]) == want8, ("8-set failures", fails[8]))
    for V, B, val, L0 in FAIL8:
        check(exact_L(V, half(V, B)) == val < F(1, 9) <= exact_L(V, [Z] * 8) == L0, ("8-set values", V))
    exp = {3: 997, 4: 1745, 5: 15246, 6: 2996, 7: 1716, 8: 1287}
    if not full:
        check(counts == exp, ("census counts", counts))
    else:
        check(counts == {3: 997, 4: 1745, 5: 367616, 6: 228486, 7: 31788, 8: 12869}, ("deep census counts", counts))
    return ", ".join("k=%d: [1,%d] %d sets" % (k, sizes[k], counts[k]) for k in sizes)


# ----------------------------------------------------------------------------
# Section 3: the one-defect fold
# ----------------------------------------------------------------------------

def c06_pointwise():
    """Lemma 3.1: max(||x+a||, ||x-a||) >= min(||x||, 1/2 - ||a||) on the grid (1/120) Z."""
    N, eq = 120, 0
    d = [min(n % N, N - n % N) for n in range(2 * N)]
    for x in range(N):
        for a in range(N):
            lhs = max(d[x + a], d[(x - a) % N])
            rhs = min(d[x], N // 2 - d[a])
            check(lhs >= rhs, ("pointwise fold", x, a))
            eq += lhs == rhs
    return N * N, eq


def fold_table(V, base, N):
    """Theorem 3.3 on one (V, beta): reflection symmetry and all three lower bounds along every coordinate circle."""
    k = len(V)
    tests, low = 0, None
    for j in range(k):
        tab = []
        for n in range(N // 2 + 1):
            al = list(base)
            al[j] = (al[j] + F(n, N)) % 1
            tab.append(exact_L(V, al))
            if 0 < n < N // 2 and n % 5 == 0:  # reflection L(beta + a e_j) = L(beta - a e_j)
                al[j] = (base[j] - F(n, N)) % 1
                check(exact_L(V, al) == tab[n], ("reflection", V, j, n))
        for n in range(N // 2 + 1):
            a = F(n, N)
            check(tab[n] >= min(tab[0], H - a), ("fold bound at beta", V, j, n))
            check(tab[n] >= min(tab[N // 2], a), ("fold bound at beta + e_j/2", V, j, n))
            check(tab[n] >= min(F(1, 4), tab[0], tab[N // 2]), ("two-point floor", V, j, n))
            tests += 1
        m = min(tab)
        low = m if low is None or m < low else low
    return exact_L(V, base), low, tests


def c07_fold():
    """Theorem 3.3, Corollaries 3.5 and 3.6, and Table 4 (global coordinate-circle minimality on the five 6-sets)."""
    rng = Lcg(39)
    total = 0
    for (V, B), L0 in zip(FAIL6, L0_FAIL6):
        Lb, low, t = fold_table(V, [Z] * 6, 44)
        check(Lb == low == L0 > F(1, 7), ("origin is a coordinate-circle minimum", V))
        total += t
        Lb, low, t = fold_table(V, half(V, B), 44)
        check(Lb == low == F(3, 22), ("failing class is a coordinate-circle minimum", V))
        total += t
        # the hypotheses used in the proof of Corollary 3.6
        singles = [exact_L(V, unit(6, j, H)) for j in range(6)]
        check(min(singles) >= L0 and L0 <= F(1, 5) and H - L0 >= F(3, 10), ("single half defects", V))
    exp_rows = [["1/5", "1/4", "1/4", "1/4", "1/5", "1/5"], ["3/11", "1/5", "3/11", "1/4", "1/5", "1/5"],
                ["1/4", "1/4", "1/4", "2/9", "1/5", "1/5"], ["1/4", "1/5", "1/4", "1/4", "1/6", "2/9"],
                ["1/4", "1/5", "1/4", "1/5", "2/7", "1/4"]]
    for (V, _), row in zip(FAIL6, exp_rows):
        check([str(exact_L(V, unit(6, j, H))) for j in range(6)] == row, ("Table 4 row", V))
    jobs = [(list(range(1, k + 1)), [Z] * k, 24) for k in range(1, 8)]
    jobs += [([1, 3, 4, 7], [Z] * 4, 24), ([1, 3, 4, 7], half([1, 3, 4, 7], [3]), 24),
             ([1, 2, 3, 4, 5], half([1, 2, 3, 4, 5], [2, 5]), 24)]
    for k in (4, 5, 6):
        for _ in range(4):
            V = rng.subset(14, k)
            jobs.append((V, [H if rng.below(2) else Z for _ in V], 14))
    for V, base, N in jobs:
        Lb, low, t = fold_table(V, base, N)
        total += t
        if base == [Z] * len(V) and V == list(range(1, len(V) + 1)) and len(V) >= 2:
            check(Lb == low == F(1, len(V) + 1), ("[k] coordinate-circle minimum", V))
    check(exact_L([1], [F(1, 3)]) == H, "k = 1")
    return total


def c08_cap():
    """Example 3.4: the cap 1/4 cannot be removed ({2,3,4}, runner 3 at 1/4)."""
    V = [2, 3, 4]
    vals = (exact_L(V, [Z] * 3), exact_L(V, unit(3, 1, H)), exact_L(V, unit(3, 1, F(1, 4))))
    check(vals == (F(1, 3), F(1, 3), F(3, 10)) and F(1, 4) <= vals[2] < min(vals[0], vals[1]), ("cap witness", vals))
    w = exact_L([1, 2, 4], unit(3, 2, H))
    check(w == F(3, 10) and F(1, 4) < w < F(1, 3), ("single half defect below 1/k", w))
    return vals[2]


def top_peaks(V):
    """Top peaks of f_0 with their rising and falling active sets."""
    k = len(V)
    L0 = exact_L(V, [Z] * k)
    peaks = {}
    for i in range(k):
        for j in range(i, k):
            s = V[i] + V[j]
            for m in range(s):
                t = F(m, s)
                if min(dist(v * t) for v in V) == L0:
                    peaks[t] = (tuple(v for v in V if (v * t) % 1 == L0), tuple(v for v in V if (v * t) % 1 == 1 - L0))
    return L0, peaks


def phi(V, peaks, al):
    """The peak-cone function Phi_V(alpha) of Proposition 3.7."""
    a = dict(zip(V, al))
    return max(min(F(vj * a[vi] - vi * a[vj], vi + vj) for vi in R for vj in Fs) for R, Fs in peaks.values())


def c09_saddles():
    """Proposition 3.7 and Theorem 3.8: peak cone, strict saddles, and the two-defect counterexample 17/72."""
    V = [1, 2, 4]
    L0, pk = top_peaks(V)
    check(L0 == F(1, 3) and pk == {F(1, 3): ((1, 4), (2,)), F(2, 3): ((2,), (1, 4))}, ("peaks of {1,2,4}", pk))
    corners = [exact_L(V, [x, y, Z]) for x, y in product((Z, H), repeat=2)]
    check(corners == [F(1, 3)] * 4, ("corners of {1,2,4}", corners))
    for n in (12, 48, 1000, -12, -48, -1000):
        e = F(1, n)
        check(exact_L(V, [e % 1, e % 1, Z]) == F(1, 3) - abs(e) / 3 == L0 + phi(V, pk, [e, e, Z]), ("saddle 124", n))
        check(exact_L(V, [Z, e % 1, Z]) == F(1, 3) + abs(e) / 3 == L0 + phi(V, pk, [Z, e, Z]), ("axis e_2", n))
        check(exact_L(V, [e % 1, Z, Z]) == F(1, 3) == L0 + phi(V, pk, [e, Z, Z]), ("flat axis e_1", n))
        check(exact_L(V, [Z, Z, e % 1]) == F(1, 3) == L0 + phi(V, pk, [Z, Z, e]), ("flat axis e_4", n))
    W = [1, 2, 3, 5]
    L0, pk = top_peaks(W)
    check(L0 == F(1, 4) and pk == {F(1, 4): ((1, 5), (3,)), F(3, 4): ((3,), (1, 5))}, ("peaks of {1,2,3,5}", pk))
    corners = [exact_L(W, [x, Z, y, Z]) for x, y in product((Z, H), repeat=2)]
    check(corners == [F(1, 4), F(1, 3), F(2, 7), F(1, 4)], ("corners of {1,2,3,5}", corners))
    for n in (24, 48, 1000, -24, -48, -1000):
        e = F(1, n)
        check(exact_L(W, [e % 1, Z, e % 1, Z]) == F(1, 4) - abs(e) / 2 == L0 + phi(W, pk, [e, Z, e, Z]), ("saddle", n))
        check(exact_L(W, [Z, Z, e % 1, Z]) == F(1, 4) + abs(e) / 4 == L0 + phi(W, pk, [Z, Z, e, Z]), ("axis e_3", n))
        for j in (0, 1, 3):
            al = unit(4, j, e)
            check(exact_L(W, [x % 1 for x in al]) == F(1, 4) == L0 + phi(W, pk, al), ("flat axis", j, n))
    # the peak-cone formula on seeded small perturbations of several sets
    rng = Lcg(310)
    n_cone = 0
    for X in ([1, 2, 3], [1, 2, 4], [1, 3, 4], [2, 3, 5], [1, 2, 3, 5], [1, 2, 3, 4], [1, 2, 3, 4, 5]):
        L0, pk = top_peaks(X)
        for _ in range(12):
            al = [F(rng.below(41) - 20, 4000) for _ in X]
            check(exact_L(X, [x % 1 for x in al]) == L0 + phi(X, pk, al), ("peak cone", X, al))
            n_cone += 1
    v = exact_L(W, [F(1, 12), Z, F(1, 12), Z])
    check(v == F(17, 72) and F(1, 5) < v < F(1, 4) == min(F(1, 4), *corners), ("two-defect witness", v))
    return v, n_cone


# ----------------------------------------------------------------------------
# Section 4: collision counts
# ----------------------------------------------------------------------------

def coset_union(vs, xs):
    return {(x + F(m, v)) % 1 for v, x in zip(vs, xs) for m in range(v)}


def c10_compression():
    """Lemma 4.1, Lemma 4.2 (coset compression), Theorem 4.4 (k_eff minimality), Example 4.3 (non-cyclic groups)."""
    rng = Lcg(2026)
    tests = unions = 0
    for _ in range(1200):
        k = 2 + rng.below(6)
        V = rng.subset(24, k)
        D = (2, 3, 4, 6, 7, 11, 12, 24, 35, V[0] * V[-1], reduce(lcm, V))[rng.below(11)]
        al = [F(rng.below(D), D) for _ in V]
        check(keff(V, al) >= keff(V, [Z] * k), ("k_eff minimality", V, al))
        for m in range(1, k + 1):
            check(len(centres(V[:m], al[:m])) >= len(centres(V[:m], [Z] * m)), ("prefix union", V, al, m))
        # layer-cake formula of Lemma 4.1(b)
        lay = sum((F(1, V[m]) - (F(1, V[m + 1]) if m + 1 < k else 0)) * len(centres(V[:m + 1], al[:m + 1]))
                  for m in range(k))
        check(lay == keff(V, al), ("layer cake", V, al))
        if k <= 4:  # the exact value of L is computed only for at most four speeds
            check(exact_L(V, al) >= 1 / (2 * keff(V, al)), ("union bound", V, al))
            unions += 1
        tests += 1
    # repeated speeds are allowed in the lemma
    for _ in range(300):
        n = 2 + rng.below(5)
        vs = [1 + rng.below(12) for _ in range(n)]
        D = (5, 8, 9, 30, 36)[rng.below(5)]
        xs = [F(rng.below(D), D) for _ in vs]
        check(len(coset_union(vs, xs)) >= len(coset_union(vs, [Z] * n)), ("coset compression", vs, xs))
        tests += 1
    # cyclicity is needed: Klein four-group (4 against 3) and (Z/3)^2 (9 against 7)
    klein = [(0, 0), (1, 0), (0, 1), (1, 1)]
    subs = [{(0, 0), g} for g in klein[1:]]
    shifted = [subs[0], subs[1], {(1, 0), (0, 1)}]  # the coset (1,0) + <(1,1)>
    check(len(set().union(*subs)) == 4 and len(set().union(*shifted)) == 3, "Klein four-group")
    gens = [(1, 0), (0, 1), (1, 1), (1, 2)]
    lines = [{(i * a % 3, i * b % 3) for i in range(3)} for a, b in gens]
    best = 9
    for tr in product(product(range(3), repeat=2), repeat=4):
        u = set()
        for (x, y), Ln in zip(tr, lines):
            u |= {((a + x) % 3, (b + y) % 3) for a, b in Ln}
        best = min(best, len(u))
    check(len(set().union(*lines)) == 9 and best == 7, ("(Z/3)^2", best))
    check(unions > 0, "no instance of the union bound was tested")
    return "%d cases, the bound L >= 1/(2 k_eff) tested on the %d of them with k <= 4" % (tests, unions)


def c11_zero_scale():
    """Proposition 4.5 and Table 5 (zero-scale barrier) on the five 6-sets."""
    k0 = [F(11, 3), F(88, 21), F(11, 3), F(253, 60), F(119, 30)]
    kf = [F(50, 9), F(362, 63), F(11, 2), F(256, 45), F(241, 45)]
    cnum = [2, 3, 2, 2, 3]
    eqs = []
    for (V, B), a0, a1, c, L0 in zip(FAIL6, k0, kf, cnum, L0_FAIL6):
        al = half(V, B)
        check(keff(V, [Z] * 6) == a0 and keff(V, al) == a1 > a0, ("k_eff values", V))
        check(collision_number(V, al) == c and collision_number(V, [Z] * 6) == 6, ("collision numbers", V))
        check(1 / (2 * a0) <= F(3, 22) == exact_L(V, al) < F(1, 7) <= L0, ("zero-scale barrier", V))
        check(exact_L(V, al) >= 1 / (2 * a1), "union bound at the failing class")
        eq = []
        for bits in product((0, 1), repeat=6):
            x = keff(V, [F(b, 2) for b in bits])
            check(x >= a0, ("k_eff on half shifts", V, bits))
            if x == a0:
                eq.append(bits)
        eqs.append(len(eq))
        if V == (1, 2, 3, 4, 6, 9):
            moved = sorted(tuple(v for v, b in zip(V, bits) if b) for bits in eq)
            want = sorted(tuple(s) for r in range(4) for s in combinations((1, 3, 9), r))
            check(moved == want, ("minimisers move subsets of {1,3,9}", moved))
            check({exact_L(V, [F(b, 2) for b in bits]) for bits in eq} == {F(1, 5), F(1, 4)}, "their L values")
    check([1 / (2 * x) for x in k0] == [F(3, 22), F(21, 176), F(3, 22), F(30, 253), F(15, 119)], "1/(2 k_eff)")
    check(eqs == [8, 8, 4, 8, 8], ("number of half-integer minimisers of k_eff", eqs))
    return eqs


# ----------------------------------------------------------------------------
# Section 5: defect one and defect two
# ----------------------------------------------------------------------------

def phi_int(n):
    return sum(1 for r in range(1, n + 1) if gcd(r, n) == 1)


def strips(points, v, D, w):
    for a in sorted({v * t % D for t in points}):
        yield [t for t in points if (v * t - a) % D >= w]


def survives(points, u, v, D, w):
    """Lemma 5.3 (two-strip test).  True certifies that the sample points (u t, v t) mod D cannot be covered by
    one open vertical and one open horizontal strip of width w.  The empty sample certifies nothing."""
    if not points:
        return False
    chosen = []
    for t in points:
        if all(w <= u * (t - s) % D <= D - w and w <= v * (t - s) % D <= D - w for s in chosen):
            chosen.append(t)
            if len(chosen) == 3:
                return True
    for left in strips(points, u, D, w):
        if not left:
            return False
        x = sorted(v * t % D for t in left)
        if x[-1] - x[0] < w or any(b - a > D - w for a, b in zip(x, x[1:])):
            return False
    return True


def contact(A, u, v, q, num_off=1):
    """Theorem 5.6 (contact decision), for the ordered pair (u, v) of moving speeds.

    Works at the closed radius z = (M - num_off)/(q M), M = 16 R^2, R = lcm(V) (for num_off = 1 this is the
    radius z_0 of the paper), in the integer scale
    D = R q M per unit of time.  Returns (alpha_u, alpha_v, z) if the stationary combs of A together with a
    comb of u in contact with a stationary arc and one comb of v cover the circle, else None.
    """
    R = lcm(*A, u, v)
    M = 16 * R * R
    D = R * q * M
    h = R * (M - num_off)
    for a in A:
        for i in range(a):
            s = (i * D + h) // a + h // u          # centre of the contact arc: s - z/u = i/a + z/a
            j0 = (u * s) // D                      # fixed integer part of u s (constant on [d, 1/q))
            s0 = s - j0 * (D // u)
            check(0 <= s0 < D // u, ("reduced centre", A, u, v))
            check(s0 + 2 * R - 2 * (D // u) + (R * M) // u < 0, ("arc j = -2 stays left of 0", A, u, v))
            check(s0 + (u + 1) * (D // u) - (R * M) // u > D, ("arc j = u+1 stays right of 1", A, u, v))
            arcs = []
            for x in (*A, u):
                for j in range(-1, x + 1):
                    c = j * (D // x) + (s0 if x == u else 0)
                    arcs.append((c - h // x, c + h // x))
            end = 0
            gaps = []
            for lo, hi in sorted(arcs):
                if lo > end and end < D:
                    gaps.append((v * end, v * min(lo, D)))
                end = max(end, hi)
            if not gaps:  # no gap is left for the second comb: any start of v works, and b = 0 is returned
                return (F(-u * s, D) % 1, Z, F(h, D))
            for b, _ in gaps:
                if all((lo - b) % D + hi - lo <= 2 * h for lo, hi in gaps):
                    return (F(-u * s, D) % 1, F(-(b + h), D) % 1, F(h, D))
    return None


def two_defect_free(A, u, v, q, pts=None, D=None):
    """True iff no real shifts of u and v push L(A + {u,v}) below 1/q (sample certificate, else contact engine)."""
    if pts is not None and survives(pts, u, v, D, 2 * (D // q)):
        return True, False
    return contact(A, u, v, q) is None and contact(A, v, u, q) is None, True


def c12_residue():
    """Theorem 5.1: the unit-time count, the order-three exception, and sharpness."""
    for q in range(7, 152, 2):
        check(phi_int(q) >= 6, ("phi(q) >= 6", q))
        cost = {}
        for u in range(1, q):
            m = q // gcd(u, q)
            cost[u] = F(2, phi_int(q)) if m == q else F(1, phi_int(m))
            check(cost[u] == H if m == 3 else cost[u] <= F(1, 3), ("cost", q, u))
        for u in range(1, q):
            for v in range(u + 1, q):
                if cost[u] + cost[v] >= 1:
                    check(q >= 9 and 3 * u == q and 3 * v == 2 * q, ("order-three pair", q, u, v))
    n_inst = 0
    for q in range(4, 101):
        units = [r for r in range(1, q) if gcd(r, q) == 1]
        for u in range(1, q):
            # one displaced runner: the bad units never exhaust the admissible times
            if q % 2 == 0:
                times = [r for r in (1, q - 1, 2) if all(r * x % q for x in range(1, q) if x != u)]
                im = sorted({u * r % q for r in times})
                check(len(im) >= 2 and all(2 <= (b - a) % q <= q - 2 for a in im for b in im if a != b),
                      ("even q, one displacement", q, u))
            elif q >= 5:
                x = sorted(u * r % q for r in units)
                check(not (x[-1] - x[0] < 2 or any(b - a > q - 2 for a, b in zip(x, x[1:]))),
                      ("odd q, one displacement", q, u))
            if q % 2 == 1 and q >= 7:
                for v in range(u + 1, q):
                    T = units + [3] if (3 * u == q and 3 * v == 2 * q) else units
                    check(survives(T, u, v, q, 2), ("odd q, two displacements", q, u, v))
                    if q <= 35 and not survives(units, u, v, q, 2):
                        check(3 * u == q and 3 * v == 2 * q, ("unexpected unit-only failure", q, u, v))
                    n_inst += 1
        if q % 2 == 0 and 6 <= q <= 12:  # for even q the unit argument alone does not handle two displacements
            check(any(not survives(units, u, v, q, 2) for u in range(1, q) for v in range(u + 1, q)),
                  ("even q unit-only failure expected", q))
    # independent exact confirmation on non-consecutive residue systems
    V = (1, 3, 5, 9, 11, 13)  # residues 1,3,5,2,4,6 modulo 7
    check(sorted(x % 7 for x in V) == [1, 2, 3, 4, 5, 6], "residue system mod 7")
    for u, v in combinations(V, 2):
        A = tuple(x for x in V if x not in (u, v))
        check(two_defect_free(A, u, v, 7)[0], ("two displacements on", V, u, v))
    W = [1, 2, 3, 4, 11]  # residues 1..5 modulo 6
    for j in range(5):
        for n in range(0, 61):
            check(exact_L(W, unit(5, j, F(n, 120))) >= F(1, 6), ("one displacement on", W, j, n))
    return n_inst


def c13_gauge():
    """Lemma 2.2(c),(d): half-to-half gauges; a single half defect is removable iff it sits on the unique minimal 2-adic valuation."""
    n = 0
    for V in ((1, 2, 3, 4, 6, 9), (2, 3, 4, 6, 8, 12), (2, 4, 6, 8, 10), (1, 2, 4), (2, 4, 5), (4, 6, 12, 20),
              (3, 5, 6), (2, 6, 8, 16)):
        g = reduce(gcd, V)
        t0 = F(1, 2 * g)
        tog = tuple((v * t0) % 1 for v in V)
        check(all(x == (H if (v // g) % 2 else Z) for v, x in zip(V, tog)), ("toggle pattern", V))
        vals = [min(i for i in range(64) if (v >> i) & 1) for v in V]
        k = len(V)
        for j in range(k):
            removable = tuple(unit(k, j, H)) == tog
            check(removable == (vals[j] == min(vals) and vals.count(min(vals)) == 1), ("removable singleton", V, j))
            if removable:
                check(exact_L(V, unit(k, j, H)) == exact_L(V, [Z] * k), ("removable value", V, j))
            n += 1
    return n


def c14_contact_engine():
    """Theorem 5.6 and Remark 5.7: adversarial checks of the contact decision and of the sign-constancy margin."""
    check(not survives([], 1, 2, 10, 2), "the empty sample certifies nothing")
    w1 = contact((2, 3, 4), 1, 5, 6, num_off=0)
    w2 = contact((2, 3, 4), 5, 1, 6, num_off=0)
    check(w1 is None and w2 is not None, ("both orders are needed", w1, w2))
    check(contact((1, 2, 3), 4, 5, 6, num_off=0) is not None and contact((1, 2, 3), 5, 4, 6, num_off=0) is not None,
          "covers of [5] at z = 1/6")
    # positive instances: the engine finds a closed cover, and the extracted shifts really give L <= d
    n = 0
    for A, u, v, q in (((2, 3, 4), 1, 5, 5), ((1, 2, 3, 4), 5, 6, 6), ((1, 2, 3), 4, 5, 5), ((1, 2), 3, 4, 4)):
        w = contact(A, u, v, q) or contact(A, v, u, q)
        check(w is not None, ("expected cover", A, u, v, q))
        if contact(A, u, v, q) is None:
            u, v = v, u
        au, av, d = contact(A, u, v, q)
        Lv = exact_L(list(A) + [u, v], [Z] * len(A) + [au, av])
        check(Lv <= d < F(1, q), ("extracted witness", A, u, v, q, Lv, d))
        n += 1
    # negative instances, cross-checked against a rational grid of shifts with the exact engine
    for A, u, v, q in (((1, 3), 2, 4, 5), ((2, 3), 1, 5, 5), ((1, 2), 3, 5, 5), ((1, 4), 2, 3, 5)):
        check(two_defect_free(A, u, v, q)[0], ("expected no cover", A, u, v, q))
        Vv = list(A) + [u, v]
        for x in range(12):
            for y in range(12):
                check(exact_L(Vv, [Z, Z, F(x, 12), F(y, 12)]) >= F(1, q), ("grid cross-check", A, u, v, x, y))
        n += 1
    for A, u, v, q in (((1, 3, 4), 5, 10, 6), ((2, 3, 4), 1, 5, 6), ((3, 4, 9), 1, 5, 6), ((4, 6, 8), 2, 10, 6),
                       ((6, 9, 12), 3, 15, 6)):
        R = lcm(*A, u, v)
        M = 16 * R * R
        check(F(8 * R, q * M) == F(1, 2 * q * R) < F(1, q * R) and 6 * max(u, v) + 2 <= 8 * R, ("slope margin", R))
        check(max(u, v) + 1 <= 8 * R, "slope of u s(z)")
        check(two_defect_free(A, u, v, q)[0], ("trigger instance", A, u, v, q))
        n += 1
    return n


def box(k, N):
    """Theorem 5.8(a): every k-subset of [1,N], every pair of moving runners, all real shifts: L >= 1/(k+1)."""
    q = k + 1
    D = q * lcm(*range(1, N + 1))
    h = D // q
    speeds = range(1, N + 1)
    grid = list(dict.fromkeys(D // (q * n) * i for n in speeds for i in range(q * n)))
    good = {v: sum(1 << i for i, t in enumerate(grid) if h <= v * t % D <= D - h) for v in speeds}
    count = contacts = 0
    for A in combinations(speeds, k - 2):
        bits = -1
        for v in A:
            bits &= good[v]
        check(bits != 0, ("empty stationary-good sample", k, N, A))
        pts = []
        b0 = bits
        while b0 and len(pts) < 10:
            b = b0 & -b0
            pts.append(grid[b.bit_length() - 1])
            b0 -= b
        for u, v in combinations(sorted(set(speeds) - set(A)), 2):
            if not survives(pts[:10], u, v, D, 2 * h):
                while b0:
                    b = b0 & -b0
                    pts.append(grid[b.bit_length() - 1])
                    b0 -= b
                if not survives(pts[:30], u, v, D, 2 * h) and not survives(pts, u, v, D, 2 * h):
                    check(contact(A, u, v, q) is None and contact(A, v, u, q) is None, ("box failure", k, N, A, u, v))
                    contacts += 1
            count += 1
    check(count == comb(N, k) * comb(k, 2), ("box count", k, N, count))
    return count, contacts


def structured_sets(ks=range(5, 11), ms=(2, 3, 4, 6), only_i=None):
    """The sets {1,...,i} + {m j : floor(i/m) < j <= floor(i/m) + k - i} of Theorem 5.8(b)."""
    for k in ks:
        for m in ms:
            for i in (range(1, k - 1) if only_i is None else only_i):
                V = tuple(range(1, i + 1)) + tuple(m * j for j in range(i // m + 1, i // m + k - i + 1))
                check(len(set(V)) == k, ("structured set", V))
                yield V


def structured(sets):
    """Theorem 5.8(b), exactly as described in the paper.

    For each pair (u, v) of moving runners the sample consists of ALL multiples of 1/(60 q), in increasing order,
    at which every stationary runner is at distance >= 1/q.  Stage 1 applies the two-strip test to the first 40
    sample times.  If stage 1 does not exclude a cover, stage 2 applies the test to the complete sample, and the
    contact procedure is run as well (for both orders), as an independent confirmation.
    Returns (pairs, pairs not settled by stage 1, pairs not settled by stage 2).
    """
    count = stage1 = stage2 = 0
    for V in sets:
        q = len(V) + 1
        D = q * lcm(60, *V)
        w = 2 * (D // q)
        for u, v in combinations(V, 2):
            A = tuple(x for x in V if x not in (u, v))
            pts = [t for t in range(0, D, D // (q * 60)) if all(D // q <= x * t % D <= D - D // q for x in A)]
            check(pts, ("empty structured sample", V, u, v))
            if not survives(pts[:40], u, v, D, w):
                stage1 += 1
                if not survives(pts, u, v, D, w):
                    stage2 += 1
                check(contact(A, u, v, q) is None and contact(A, v, u, q) is None, ("structured failure", V, u, v))
            count += 1
    return count, stage1, stage2


def half_box(k, N):
    """Theorem 5.8(c): zero start, one half start, two half starts on every k-subset of [1,N]."""
    q = k + 1
    speeds = range(1, N + 1)
    masks = half_masks(speeds, q)
    pairs = singles = zeros = 0
    for A in combinations(speeds, k - 2):
        bits = -1
        for v in A:
            bits &= masks[0][v]
        rest = [x for x in speeds if x not in A]
        for i, u in enumerate(rest):
            x = bits & masks[1][u]
            for v in rest[i + 1:]:
                check(x & masks[1][v], ("two half starts fail", k, N, A, u, v))
                pairs += 1
    for A in combinations(speeds, k - 1):
        bits = -1
        for v in A:
            bits &= masks[0][v]
        for u in speeds:
            if u not in A:
                check(bits & masks[1][u], ("one half start fails", k, N, A, u))
                singles += 1
    for V in combinations(speeds, k):
        bits = -1
        for v in V:
            bits &= masks[0][v]
        check(bits != 0, ("zero start fails", k, N, V))
        zeros += 1
    check(pairs == comb(N, k) * comb(k, 2) and singles == comb(N, k) * k and zeros == comb(N, k), "half box counts")
    return pairs, singles, zeros


def c15_boxes(full):
    out = []
    plan = [(5, 16), (6, 16), (7, 16), (8, 16), (9, 14), (10, 14)] if full else [(5, 16), (6, 12), (7, 11)]
    want = {(5, 16): (43680, 5), (6, 16): (120120, 0), (7, 16): (240240, 0), (8, 16): (360360, 0),
            (9, 14): (72072, 0), (10, 14): (45045, 0)}
    for k, N in plan:
        got = box(k, N)
        if (k, N) in want:
            check(got == want[(k, N)], ("box result", k, N, got))
        out.append("(%d,%d): %d pairs, %d by contact" % (k, N, got[0], got[1]))
    return "; ".join(out)


def c16_structured(full):
    """Theorem 5.8(b).  Under --full all 3900 pairs; by default only the four sets with k in {5,6}, m in {2,3}, i = 2."""
    if full:
        got = structured(structured_sets())
        check(got == (3900, 845, 0), ("structured counts", got))
        return ("%d pairs; first 40 sample times undecided for %d (contact engine run on these: no cover); "
                "complete sample undecided for %d" % got)
    got = structured(structured_sets(ks=(5, 6), ms=(2, 3), only_i=(2,)))
    check(got[0] == 2 * (comb(5, 2) + comb(6, 2)) and got[2] == 0, ("structured sample counts", got))
    return ("%d pairs on the 4 sets with k in {5,6}, m in {2,3}, i = 2; first 40 undecided for %d, complete "
            "sample for %d (all 3900 pairs under --full)" % got)


def c17_half_boxes(full):
    out = []
    plan = [(k, 20) for k in range(5, 11)] if full else [(5, 20), (6, 16), (7, 14), (8, 13), (9, 13), (10, 13)]
    want = {5: 155040, 6: 581400, 7: 1627920, 8: 3527160, 9: 6046560, 10: 8314020}
    for k, N in plan:
        pairs, singles, zeros = half_box(k, N)
        if N == 20:
            check(pairs == want[k], ("half box pair count", k, pairs))
        out.append("(%d,%d): %d/%d/%d" % (k, N, zeros, singles, pairs))
    # k = 3, 4 single half defects (these cases are also covered by the literature)
    for k, N in ((3, 24), (4, 20)):
        masks = half_masks(range(1, N + 1), k + 1)
        for V in combinations(range(1, N + 1), k):
            for j in range(k):
                check(half_survives(V, [int(i == j) for i in range(k)], masks), ("single half defect", V, j))
    # one half start plus one arbitrary start, as deduced from the fold theorem: a direct spot check
    V = [1, 2, 3, 4, 5, 7]
    for n in range(0, 15):
        for (i, j) in ((0, 5), (2, 3), (1, 4)):
            al = unit(6, i, H)
            al[j] = F(n, 28)
            check(exact_L(V, al) >= F(1, 7), ("half plus arbitrary", V, i, j, n))
    return "; ".join(out)


LEDGER = [
    ((1, 2, 3, 4, 5), (0, 46, 38, 47, 72), 94, F(15, 94), 1),
    ((1, 2, 3, 4, 5), (0, 8, 9, 7, 2), 17, F(11, 68), 1),
    ((1, 2, 3, 4, 5, 6), (0, 39, 37, 51, 62, 54), 67, F(9, 67), 1),
    ((1, 2, 3, 4, 5, 6), (0, 6, 5, 6, 7, 4), 15, F(23, 165), 1),
    ((2, 3, 4, 5, 6, 8), (0, 29, 17, 0, 16, 22), 30, F(2, 15), 2),
    ((2, 3, 4, 5, 6, 8), (0, 9, 7, 8, 8, 4), 17, F(26, 187), 1),
]


def c18_ledger():
    """Proposition 5.9 and Table 6: exact L and collision number of the fourteen explicit shifted counterexamples."""
    rows = [(V, [F(p, m) for p in P], Lexp, c) for V, P, m, Lexp, c in LEDGER]
    rows += [(V, half(V, B), F(3, 22), c) for (V, B), c in zip(FAIL6, (2, 3, 2, 2, 3))]
    rows += [(V, half(V, B), val, 3) for V, B, val, _ in FAIL8]
    defects = []
    for V, al, Lexp, c in rows:
        k = len(V)
        check(exact_L(V, al) == Lexp < F(1, k + 1), ("ledger value", V))
        check(collision_number(V, al) == c, ("ledger collision number", V, collision_number(V, al)))
        # the defect is the least support in the gauge orbit: check against a direct orbit scan
        den = reduce(lcm, [a.denominator for a in al]) * reduce(lcm, V)
        supp = min(sum(1 for v, a in zip(V, al) if (a + F(n, den) * v) % 1 != 0) for n in range(den))
        check(supp == k - c, ("defect = least support", V, supp))
        defects.append(k - c)
    check(defects == [4, 4, 5, 5, 4, 5, 4, 3, 4, 4, 3, 5, 5, 5] and min(defects) == 3 and max(defects) == 5, defects)
    return defects


# ----------------------------------------------------------------------------
# Section 2.7: reflection symmetry characterises the half-integer starts
# ----------------------------------------------------------------------------

def weighted_zeros(V, al):
    """The zeros p of f_alpha with the speed m(p) of the slowest runner vanishing there.  Near p, f = m(p)|t - p|."""
    return {p: min(vs) for p, vs in centres(V, al).items()}


def c20_reflection():
    """Proposition 2.9: f_alpha(-t) = f_alpha(t) for all t if and only if 2 alpha is integral.

    f_alpha(-t) = f_{-alpha}(t).  If f_alpha is even, the zero sets of alpha and -alpha agree together with the
    slopes m(p).  The check confirms, exhaustively over rational starts, that this weaker symmetry already forces
    2 alpha in Z^k, and that for 2 alpha in Z^k the two functions agree on a grid containing all break points.
    It also constructs the zero p of exact order d v used in the proof.
    """
    n = sym = 0
    for V in ((1,), (2,), (1, 2), (2, 3), (1, 3), (2, 4), (1, 2, 3), (2, 3, 4), (1, 2, 4), (3, 4, 6), (2, 4, 6),
              (1, 2, 3, 4), (2, 3, 4, 6)):
        k = len(V)
        for D in ((2, 3, 4, 5, 6, 8, 12) if k <= 3 else (2, 3, 4, 6)):
            for num in product(range(D), repeat=k):
                al = [F(x, D) for x in num]
                neg = [(-a) % 1 for a in al]
                is_half = all((2 * a) % 1 == 0 for a in al)
                check((weighted_zeros(V, al) == weighted_zeros(V, neg)) == is_half, ("reflection converse", V, al))
                if is_half:
                    N = 2 * reduce(lcm, [a + b for a in V for b in V])
                    Aa = [int(a * N) for a in al]
                    for t in range(N):
                        check(min(min((v * t + a) % N, (-(v * t + a)) % N) for v, a in zip(V, Aa)) ==
                              min(min((-v * t + a) % N, (v * t - a) % N) for v, a in zip(V, Aa)), ("evenness", V, al))
                    sym += 1
                else:
                    # the proof: slowest runner v with 2a not integral, a = b/d reduced, d >= 3
                    v, a = min((v, a) for v, a in zip(V, al) if (2 * a) % 1 != 0)
                    b, d = a.numerator, a.denominator
                    units = [x for x in range(d * v) if gcd(x, d * v) == 1 and (x + b) % d == 0]
                    check(d >= 3 and units, ("unit lifting", V, al))
                    pz = F(units[0], d * v)
                    wz = weighted_zeros(V, al)
                    check(pz.denominator == d * v and wz.get(pz) == v, ("zero of exact order d v", V, al))
                    check(wz.get((-pz) % 1) != v, ("the mirror point is not a zero of slope v", V, al))
                n += 1
    return "%d rational starts, %d of them half-integer" % (n, sym)


# ----------------------------------------------------------------------------
# Section 6: the signed criterion of Yi, Gill, Kim and Bu at the starts of the paper
# ----------------------------------------------------------------------------

def fourier_PJ(V, al):
    """P = int W and J for a HALF-INTEGER start, by exact Fourier convolution.

    Every entry of alpha must be exactly 0 or 1/2 (anything else is rejected).  Then the phase factor of a ternary
    vector e is (-1)^(number of i with e_i != 0 and alpha_i = 1/2).  Coefficients are tracked per
    (frequency, support size).  For other rational starts use relation_PJ.
    """
    check(all(a in (Z, H) for a in al), ("fourier_PJ needs a half-integer start", al))
    poly = {(0, 0): F(1)}
    for v, a in zip(V, al):
        sgn = F(1, 2) if a == H else F(-1, 2)
        nxt = {}
        for (fr, s), co in poly.items():
            for df, ds, w in ((0, 0, F(1)), (v, 1, sgn), (-v, 1, sgn)):
                key = (fr + df, s + ds)
                nxt[key] = nxt.get(key, Z) + co * w
        poly = nxt
    P = sum(co for (fr, _), co in poly.items() if fr == 0)
    J = sum(s * co for (fr, s), co in poly.items() if fr == 0)
    return P, J


COS_TURN = {F(0): F(1), F(1, 2): F(-1), F(1, 4): F(0), F(3, 4): F(0), F(1, 6): F(1, 2), F(5, 6): F(1, 2),
            F(1, 3): F(-1, 2), F(2, 3): F(-1, 2)}


def relation_PJ(V, al):
    """P and J of (18) for a rational start, by direct enumeration of the ternary relations.

    cos(2 pi e.alpha) must be rational: every e.alpha that occurs must be a multiple of 1/4 or of 1/6
    (otherwise the lookup fails and the check raises).
    """
    P = J = Z
    for e in product((-1, 0, 1), repeat=len(V)):
        if sum(a * v for a, v in zip(e, V)) == 0:
            x = sum(a * F(b) for a, b in zip(e, al)) % 1
            check(x in COS_TURN, ("irrational cosine", V, al, e))
            s = sum(map(abs, e))
            w = F((-1) ** s, 2 ** s) * COS_TURN[x]
            P += w
            J += s * w
    return P, J


def signed_hist(V, B):
    """H_s = sum over ternary relations e with s(e) = s of (-1)^(number of i with e_i != 0, v_i not in B)."""
    hist = [0] * (len(V) + 1)
    for e in product((-1, 0, 1), repeat=len(V)):
        if sum(a0 * v for a0, v in zip(e, V)) == 0:
            hist[sum(map(abs, e))] += (-1) ** sum(1 for a0, v in zip(e, V) if a0 and v not in B)
    return hist


def odd_outside_relation(V, B):
    """Some nonzero e in {-1,0,1}^k with e.v = 0 and an odd number of nonzero entries outside B (meet in the middle)."""
    k = len(V)
    h = k // 2
    left = {}
    for e in product((-1, 0, 1), repeat=h):
        s = sum(a * v for a, v in zip(e, V[:h]))
        p = sum(1 for a, v in zip(e, V[:h]) if a and v not in B) % 2
        left.setdefault(s, set()).add(p)
    for e in product((-1, 0, 1), repeat=k - h):
        s = sum(a * v for a, v in zip(e, V[h:]))
        p = sum(1 for a, v in zip(e, V[h:]) if a and v not in B) % 2
        if (1 - p) in left.get(-s, ()):
            return True
    return False


# Table 9: (P, J) at the origin and at the failing start, for the eight sets of Table 3.
PHASE8 = [((F(9, 16), F(-15, 16)), (F(3, 16), F(-45, 16))), ((F(9, 16), F(-3, 4)), (F(3, 16), F(-3))),
          ((F(9, 16), F(-1)), (F(3, 16), F(-19, 8))), ((F(1, 4), F(-27, 16)), (F(1, 8), F(-33, 16))),
          ((F(7, 16), F(-23, 16)), (F(3, 16), F(-35, 16))), ((F(13, 128), F(-47, 32)), (F(11, 128), F(-67, 32))),
          ((F(35, 64), F(-61, 64)), (F(7, 64), F(-337, 64))), ((F(1, 2), F(-27, 32)), (F(1, 16), F(-51, 32)))]
MEANS8 = [(F(28, 3), F(36)), (F(26, 3), F(38)), (F(86, 9), F(94, 3)), (F(39, 2), F(39)), (F(88, 7), F(88, 3)),
          (F(480, 13), F(624, 11)), (F(402, 35), F(730, 7)), (F(91, 8), F(59))]


def c19_signed():
    """Section 6: Proposition 6.1, Lemma 6.2, Proposition 6.3, Remark 6.4, Examples 6.5 and 6.6, Proposition 6.7."""
    c = F(22, 7)
    a = c * c / 2
    f10 = 3 * (c / 10) / (1 - (c / 10) ** 2 / 2)
    check(f10 == F(2310, 2329) < 1, ("f(10)", f10))
    check(c * c * 100 * 9 / (100 - a) ** 2 == f10 * f10, "g(10) = f(10)^2")
    for q in range(3, 200):
        check(q * q > a and -q * q * (q - 2) - a * (3 * q - 2) < 0, ("monotone", q))
        # polynomial identity behind the logarithmic derivative
        lhs = 2 * (q - 1) * (q * q - a) + q * (q * q - a) - 4 * q * q * (q - 1)
        check(lhs == -q * q * (q - 2) - a * (3 * q - 2), ("derivative numerator", q))
        if q >= 10:
            check(c * c * q * q * (q - 1) < (q * q - a) ** 2, ("g(q) < 1", q))
    # sharpness at k = 8: tan(pi/9) > x + x^3/3 with x = 157/450 < pi/9, and (x + x^3/3)^2 > 1/8
    x = F(157, 450)
    check((x + x ** 3 / 3) ** 2 > F(1, 8), "cot^2(pi/9) < 8")
    # ... and k = 9 is the first k: for q <= 9 the rational upper bound of Lemma 6.2 is not below 1
    check(c * c * 81 * 8 >= (81 - a) ** 2, "the rational bound itself fails at q = 9")

    # --- Example 6.5: on [9] with runner 1 at 1/2, J = -5/32 < 0 although L = 2/11 > 1/10 -------------------
    V9, B9 = tuple(range(1, 10)), (1,)
    al9 = half(V9, B9)
    h9 = signed_hist(V9, B9)
    check(h9 == [1, 0, 0, -4, 10, 8, -62, 84, -38, 0], ("Table 7, start B = {1}", h9))
    P9 = sum(F(h9[s], 2 ** s) for s in range(10))
    J9 = sum(F(s * h9[s], 2 ** s) for s in range(10))
    check((P9, J9) == (F(117, 128), F(-5, 32)) == fourier_PJ(V9, al9) == relation_PJ(V9, al9), ("P, J on [9]", P9, J9))
    h0 = signed_hist(V9, ())
    check(h0 == [1, 0, 0, -32, 82, -104, 130, -136, 62, 0], ("Table 7, origin", h0))
    check((sum(F(h0[s], 2 ** s) for s in range(10)), sum(F(s * h0[s], 2 ** s) for s in range(10)))
          == (F(11, 128), F(-17, 16)) == fourier_PJ(V9, [Z] * 9), "P, J at the origin of [9]")
    # lower bound: the single time t = 1/11
    pos = [(v * F(1, 11) + b) % 1 for v, b in zip(V9, al9)]
    check(pos == [F(13, 22)] + [F(i, 11) for i in range(2, 10)], ("positions at t = 1/11", pos))
    check(min(dist(y) for y in pos) == F(2, 11) > F(1, 10), "f(1/11) = 2/11 > 1/10")
    # upper bound: Table 8, a chain of closed arcs of position radius 2/11 covering [0, 1/2]; f is even
    rad = F(2, 11)
    chain = [(2, Z, F(-1, 11), F(1, 11)), (9, F(1, 9), F(1, 11), F(13, 99)), (7, F(1, 7), F(9, 77), F(13, 77)),
             (5, F(1, 5), F(9, 55), F(13, 55)), (4, F(1, 4), F(9, 44), F(13, 44)), (3, F(1, 3), F(3, 11), F(13, 33)),
             (1, H, F(7, 22), F(15, 22))]
    for v, p, lo, hi in chain:
        check((v * p + (H if v in B9 else Z)) % 1 == 0 and lo == p - rad / v and hi == p + rad / v, ("arc on [9]", v, p))
    check(chain[0][2] <= 0 and chain[-1][3] >= H and all(b2[2] <= a2[3] for a2, b2 in zip(chain, chain[1:])),
          "chain on [9]")
    check(chain[0][3] == chain[1][2] == F(1, 11), "the arcs of runners 2 and 9 touch at t = 1/11")
    check(exact_L(V9, al9) == F(2, 11), "L([9]; e_1/2) = 2/11 by the exact engine")

    # --- Example 6.6 and Tables 9, 10: phase data at the census failures -------------------------------------
    X = (1, 2, 3, 4, 6, 9)
    exp = [[-8, 12, -6], [-4, -4, -2], [0, -8, 2], [0, -4, 6], [4, -4, 2], [0, -4, 6], [0, -4, 6], [-4, 0, 2]]
    for B, row in zip([(), (2, 3, 4, 6)] + [(x,) for x in X], exp):
        hist = signed_hist(X, B)
        check(hist[:3] == [1, 0, 0] and hist[6] == 0 and hist[3:6] == row, ("Table 10 row", B, hist))
        P = sum(F(hist[s], 2 ** s) for s in range(7))
        J = sum(F(s * hist[s], 2 ** s) for s in range(7))
        check((P, J) == fourier_PJ(X, half(X, B)) == relation_PJ(X, half(X, B)) and P > 0, ("P, J by three routes", B))
    fails = FAIL6 + [(r[0], r[1]) for r in FAIL8]
    for (V, B), (pj0, pj1), (m0, m1) in zip(fails, PHASE8, MEANS8):
        k = len(V)
        check(fourier_PJ(V, [Z] * k) == pj0 and fourier_PJ(V, half(V, B)) == pj1, ("Table 9 row", V))
        check((k - 2 * pj0[1] / pj0[0], k - 2 * pj1[1] / pj1[0]) == (m0, m1) and m1 > m0, ("Table 9 means", V))
        check(pj0[0] > 0 and pj1[0] > 0 and pj0[1] < 0 and pj1[1] < 0 and pj1[1] < pj0[1], ("signs in Table 9", V))
        # Proposition 6.1(c) with delta = L:  k - 2J/P >= cot^2(pi L), and cot^2(pi L) < 1/(pi L)^2 < 1/(9 L^2)
        for al, mean in (([Z] * k, m0), (half(V, B), m1)):
            Lv = exact_L(V, al)
            check(mean >= 1 / (9 * Lv * Lv), ("inequality (c) at delta = L", V))

    # --- Proposition 6.3 on k >= 9 instances with L <= 1/(k+1): J < 0 and an odd-outside-B relation ----------
    n_tight = 0
    for V, B in ((tuple(range(1, 10)), ()), (tuple(range(1, 11)), ()), (tuple(range(1, 12)), ()),
                 (tuple(range(1, 13)), ())):
        k = len(V)
        check(exact_L(V, half(V, B)) == F(1, k + 1), ("tight instance", V, B))
        P, J = fourier_PJ(V, half(V, B))
        check(P > 0 and J < 0 and odd_outside_relation(V, B), ("signed relation", V, B))
        n_tight += 1
    # J < 0 without failure: three k = 9 half-integer starts with L > 1/10 (necessary, not sufficient)
    n_free = 0
    for V, B, Lexp in ((V9, (1,), F(2, 11)), (V9, (2, 3, 4, 6), F(3, 22)),
                       ((1, 2, 3, 4, 6, 9, 11, 13, 17), (2, 3, 4, 6), F(3, 22))):
        check(exact_L(V, half(V, B)) == Lexp > F(1, 10), ("non-failing instance", V, B))
        P, J = fourier_PJ(V, half(V, B))
        check(P > 0 and J < 0 and odd_outside_relation(V, B), ("signed data", V, B))
        n_free += 1
    # a set with no nonzero ternary relation at all has J = 0, hence L > 1/(k+1) for every start (k = 9)
    V = tuple(2 ** i for i in range(9))
    P, J = fourier_PJ(V, [Z] * 9)
    check(P == 1 and J == 0 and not odd_outside_relation(V, ()), "dissociated set")
    check(exact_L(V, [Z] * 9) > F(1, 10), "dissociated set is not tight")

    # --- starts that are not half-integer: the general helper, and Proposition 6.7 ---------------------------
    check(relation_PJ((1, 2, 3), [F(1, 4), Z, Z]) == (F(1), F(0)), "quarter start on {1,2,3}: P = 1, J = 0")
    check(relation_PJ((1, 2, 3), [Z, Z, Z]) == (F(3, 4), F(-3, 4)) == fourier_PJ((1, 2, 3), [Z] * 3), "{1,2,3}, origin")
    n_circ = 0
    rng = Lcg(67)
    for V in ((1, 2, 3), (1, 2, 3, 4), (1, 2, 3, 5), X, (1, 2, 3, 4, 5, 6, 7)):
        k = len(V)
        for _ in range(3):
            beta = [H if rng.below(2) else Z for _ in V]
            for j in range(k):
                beta2 = list(beta)
                beta2[j] = (beta[j] + H) % 1
                pj0, pj1 = fourier_PJ(V, beta), fourier_PJ(V, beta2)
                for av in (F(1, 6), F(1, 4), F(1, 3), F(2, 3), F(3, 4), F(5, 6)):
                    al = list(beta)
                    al[j] = (beta[j] + av) % 1
                    cs = COS_TURN[av]
                    want = tuple((1 + cs) / 2 * y0 + (1 - cs) / 2 * y1 for y0, y1 in zip(pj0, pj1))
                    check(relation_PJ(V, al) == want, ("coordinate-circle interpolation", V, beta, j, av))
                    n_circ += 1
    return ("%d tight k >= 9 instances, %d non-failing k = 9 instances with J < 0, 8 census rows, "
            "%d coordinate-circle interpolations" % (n_tight, n_free, n_circ))


# ----------------------------------------------------------------------------
# Version 3: all half-integer starts on [k] (Theorem 2.6) and one further runner moved (Corollary 3.9)
# ----------------------------------------------------------------------------

def proof_times(q):
    """The times listed after Theorem 2.6 for q = k + 1 >= 4, each with the values eps_v that it forces.

    Every speed that is not listed is free at that time.
    """
    if q % 2:
        return [(F(1, 3 * q), {1: 1, 2: 1}), (F(pow(q - 2, -1, 2 * q), 2 * q), {q - 2: 1, 2: 0})]
    out = [(F(1, q), {q // 2: 0})]
    if q == 4:
        out.append((F(1, 12), {1: 1, 2: 1}))
    elif q % 8 == 4:
        x = q // 4
        r = pow(4, -1, x)
        out.append((F(2, q - 2), {q // 2 - 1: 1, q - 2: 1}))
        out.append((F(4 * r, q) + F(4, 3 * q * q), {x: 1, 2 * x: 1, q - 2: 0}))
    elif q % 8 == 0:
        x = q
        while x % 2 == 0:
            x //= 2
        out.append((F(1, x) + F(1, 3 * x * q), {x: 1, 2 * x: 1}))
        y = 2 * x
        while 8 * y <= q:
            out.append((F(1, 2 * y) + F(1, 3 * y * q), {y: 0, 2 * y: 1}))
            y *= 2
        out.append((F(2, q) + F(4, 3 * q * q), {q // 4: 0, q // 2: 1, q - 1: 1}))
    return out


def forced_values(q, t):
    """{v: value of eps_v forced at time t} for the speeds 1, ..., q - 1, from the definition in the proof of 2.6."""
    D = t.denominator
    num = t.numerator % D
    out = {}
    for v in range(1, q):
        x = num * v % D
        near0 = q * min(x, D - x) < D
        near_half = q * abs(2 * x - D) < 2 * D
        check(not (near0 and near_half), ("exclusive conditions", q, t, v))
        if near0:
            out[v] = 1
        elif near_half:
            out[v] = 0
    return out


def covers_all(rows, coords):
    """True if every assignment coords -> {0,1} agrees with one of the partial assignments in rows (truth table)."""
    size = 1 << len(coords)
    full = (1 << size) - 1
    ones = {}
    for i, v in enumerate(coords):
        block = 1 << i
        m = ((1 << block) - 1) << block
        width = 2 * block
        while width < size:
            m |= m << width
            width *= 2
        ones[v] = m
    seen = 0
    for row in rows:
        m = full
        for v, e in row.items():
            m &= ones[v] if e else full ^ ones[v]
        seen |= m
    return seen == full


def c21_forced(top, large):
    """Theorem 2.6: forced values at the listed times and coverage of all 2^k starts, for every q <= top and larger q."""
    for e2, times in ((1, (Z, H)), (0, (F(1, 6), F(2, 3)))):
        for e1 in (0, 1):
            check(any(dist(t + F(e1, 2)) >= F(1, 3) and dist(2 * t + F(e2, 2)) >= F(1, 3) for t in times),
                  ("k = 2", e1, e2))
    longest = 0
    qs = sorted(set(range(4, top + 1)) | set(large))
    for q in qs:
        rows = []
        for t, want in proof_times(q):
            check(forced_values(q, t) == want, ("forced values", q, t))
            flip = {v: (1 - e if v % 2 else e) for v, e in want.items()}
            check(forced_values(q, t + H) == flip, ("forced values at the half translate", q, t))
            rows += [want, flip]
        coords = sorted({v for row in rows for v in row})
        check(covers_all(rows, coords), ("a half-integer start is missed", q))
        check(2 ** len(rows) <= max(64, q * q), ("number of times", q))
        if q % 4 == 0:
            check(not covers_all(rows[2:], coords), ("the time 1/q cannot be omitted", q))
        longest = max(longest, len(rows))
    check(forced_values(8, F(1, 8)) == forced_values(8, F(5, 8)) == {4: 0}, "[7]: 1/8 and 5/8 fail if eps_4 = 1")
    return "%d moduli up to %d, at most %d times" % (len(qs), qs[-1], longest)


def c22_one_free(kmax):
    """Corollary 3.9 on whole coordinate circles: all real a, for every half-integer start of the other runners.

    The times at which the other runners are at distance >= 1/q are projected to t -> j t.  Some of them works for
    every a if and only if these points do not lie in one open arc of length 2/q, that is, if and only if the
    largest cyclic gap between them is at most 1 - 2/q.
    """
    n = 0
    for q in range(4, kmax + 2):
        T = sorted({s * t % 1 for t0, _ in proof_times(q) for t in (t0, t0 + H) for s in (1, -1)})
        rows = [(t, forced_values(q, t)) for t in T]
        for j in range(1, q):
            others = [v for v in range(1, q) if v != j]
            for bits in product((0, 1), repeat=q - 2):
                eps = dict(zip(others, bits))
                pts = sorted({j * t % 1 for t, row in rows if all(v == j or eps[v] == e for v, e in row.items())})
                check(pts, ("no time for the other runners", q, j, bits))
                gap = max(y - x for x, y in zip(pts, pts[1:] + [pts[0] + 1]))
                check(gap <= 1 - F(2, q), ("one free coordinate", q, j, bits))
                n += 1
    return "%d circles, k = 3..%d" % (n, kmax)


# ----------------------------------------------------------------------------
# Version 3: defect two on residue systems with q even (Theorems 5.11, 5.14, 5.16, Propositions 5.13, 5.15)
# ----------------------------------------------------------------------------

def exceptional(q):
    """Definition 5.10 for even q: tuples (type, u, w, ca, cb) with residues u, w and centres ca/q, cb/q of a, b."""
    out = []
    if q % 4 == 0:
        x = q // 4
        out += [("E1", 2 * x, w, 2 * x, 2 * x) for w in (x, 3 * x)]
        out += [("E2", x, 3 * x, s * x, s * x) for s in (1, -1)]
    if q % 6 == 0:
        x = q // 6
        out += [("E3", x, 5 * x, s * x, s * x) for s in (1, -1)]
        out += [("E4", 2 * e * x % q, f * x % q, 2 * r * e * x, -r * f * x) for e in (1, -1) for f in (1, -1)
                for r in (1, -1)]
    return out


def fits(lo, hi, d):
    """The closed interval [lo, hi] of positions stays at distance >= d from the origin of the circle."""
    return lo <= hi and (lo - d) % 1 + (hi - lo) <= 1 - 2 * d


def rectangle_ok(V, u, w, A, B, t, d):
    """All runners at distance >= d at time t for every real (a, b) in the closed rectangle A x B.

    V maps residues to speeds; the runners of residues u and w start in A and B, the others at 0.
    """
    for r, v in V.items():
        lo, hi = A if r == u else B if r == w else (Z, Z)
        if not fits(v * t + lo, v * t + hi, d):
            return False
    return True


def c23_grid(top):
    """Theorem 5.11 and Corollary 5.12: the exact failure set of all times r/q, for all real a, b.

    A runner at c/q + a is within less than 1/q of the origin exactly for a in the open arc (-c-1, -c+1)/q.  So
    failure is constant on the 2q cells consisting of the points j/q (index 2j) and the open arcs between them
    (index 2j + 1).  Only the integers r at which no stationary runner is at the origin matter.
    """
    cells = 0
    empty = []
    for q in range(4, top + 1, 2):
        D = 2 * q
        full = (1 << D) - 1
        near = [sum(1 << ((2 * c + i) % D) for i in (-1, 0, 1)) for c in range(q)]
        want = {}
        for _, u, w, ca, cb in exceptional(q):
            for x, y, cx, cy in ((u, w, ca, cb), (w, u, cb, ca)):
                for i in (-1, 0, 1):
                    key = (x, y, (2 * cx + i) % D)
                    want[key] = want.get(key, 0) | near[cy % q]
        if not want:
            empty.append(q)
        zero = [frozenset(v for v in range(1, q) if r * v % q == 0) for r in range(q)]
        for u, w in combinations(range(1, q), 2):
            images = {(-u * r % q, -w * r % q) for r in range(q) if zero[r] <= {u, w}}
            rows = {i: full for i in range(D)}
            for x, y in images:
                bad = {}
                for i, m in rows.items():
                    if not near[x] >> i & 1:
                        m &= near[y]
                    if m:
                        bad[i] = m
                rows = bad
            for i in range(D):
                check(rows.get(i, 0) == want.get((u, w, i), 0), ("failure set of the times r/q", q, u, w, i))
            cells += D * D
    check(empty == [q for q in range(4, top + 1, 2) if q % 12 in (2, 10)], "no exceptional data iff q = 2, 10 mod 12")
    return "%d cell pairs, even q = 4..%d" % (cells, top)


def c24_controls():
    """Proposition 5.13(b), (c), the example after Theorem 5.14 on estimate (R), and a sign control for (E4)."""
    start = {2: H, 4: H}
    for r in range(8):
        check(any((F(v * r, 8) + start.get(v, Z)) % 1 == 0 for v in range(1, 8)), ("[7] at r/8", r))
    row = [dist(v * F(25, 48) + start.get(v, Z)) for v in range(1, 8)]
    check(row == [F(x, 48) for x in (23, 22, 21, 20, 19, 6, 17)] and min(row) == F(1, 8), "[7] at 25/48")
    check(dist(F(1, 4) - F(1, 6)) < F(1, 6), "starts 1/4 are of type (E3) for q = 6")
    quarter = {1: F(1, 4), 5: F(1, 4)}
    check([F(j, 12) + quarter.get(j, Z) for j in range(1, 6)] == [F(x, 12) for x in (4, 2, 3, 4, 8)], "phases at 1/12")
    for j in range(1, 6):
        for n in (0, 1):
            check(dist(F(j + 6 * n, 12) + quarter.get(j, Z)) >= F(1, 6), ("uniform time 1/12", j, n))
    for V in ((1, 2, 3, 4, 5), (7, 8, 9, 10, 11), (601, 62, 27, 1204, 5)):
        al = [quarter.get(v % 6, Z) for v in V]
        check(all(any(dist(F(v * r, 6) + a) < F(1, 6) for v, a in zip(V, al)) for r in range(6)), ("grid fails", V))
        check(all(dist(F(v, 12) + a) >= F(1, 6) for v, a in zip(V, al)), ("1/12 succeeds", V))
    start = {4: F(2, 5), 6: H}
    check(dist(F(4, 6) + start[4]) == F(1, 15) < F(1, 8), "(R) does not apply to displaced runners")
    row = [dist(F(-v, 6) + start.get(v, Z)) for v in range(1, 8)]
    check(row[3] == F(4, 15) and min(row) == F(1, 6), "the time -1/6")
    n = 0
    for q in range(6, 98, 6):
        for typ, u, w, ca, cb in exceptional(q):
            if typ != "E4":
                continue

            def works(r, c):
                return all((v * r + (ca if v == u else c if v == w else 0)) % q != 0 for v in range(1, q))

            check(not any(works(r, cb) for r in range(q)), ("(E4) at its centre", q, u, w))
            check(works(1, -cb) or works(-1, -cb), ("(E4) with one sign reversed is not exceptional", q, u, w))
            n += 1
    return "[7], q = 6, estimate (R), %d (E4) sign controls" % n


def c25_consecutive(top, large):
    """Theorem 5.14, odd k >= 7: the time chosen in the proof works on the whole closed exceptional rectangle."""
    n = {"E1": 0, "E2": 0, "E3": 0, "E4": 0}
    for q in list(range(8, top + 1, 2)) + list(large):
        d = F(1, q)
        V = {r: r for r in range(1, q)}
        for typ, u, w, ca, cb in exceptional(q):
            A, B = ((ca - 1) * d, (ca + 1) * d), ((cb - 1) * d, (cb + 1) * d)
            sa, sb = (1 if ca > 0 else -1), (1 if cb > 0 else -1)
            if typ == "E1" and 4 * w == 3 * q:
                parts = [(F(1, w), (H, A[1])), (F(-1, w), (A[0], H))]
            elif typ == "E1":
                parts = [(F(4, q) + F(4, 3 * q * q), A)]
            elif typ in ("E2", "E3"):
                parts = [(F(sa, w), A)]
            elif 6 * w == 5 * q:
                parts = [(F(sb, w), A)]          # b is close to rho/6
            elif 3 * u == 2 * q:
                parts = [(F(sa, u), A)]          # a is close to -rho/3
            else:
                parts = [(F(6, q) + F(2 * sb, q * q), A)]   # b is close to -rho/6
            for t, A1 in parts:
                check(rectangle_ok(V, u, w, A1, B, t, d), ("exceptional rectangle on [k]", q, typ, u, w))
            n[typ] += 1
    return "%d rectangles, even q up to %d" % (sum(n.values()), max(large))


def c26_spread(top):
    """Proposition 5.15 on sample systems, with whole closed rectangles, and the example after it."""
    n = systems = 0
    for q in range(14, top + 1, 2):
        special = [r for r in range(1, q) if 4 * r % q == 0 or 6 * r % q == 0]
        lifts = []
        for off in (-1, 0, 1):          # max V close to 3 min V
            V = {r: q + r for r in range(1, q)}
            V[3 + off] = 3 * (q + 1) + off
            lifts.append(V)
        for base in (q, (10 ** 10 + 7) * q):
            for i in special:           # the least special speed is z0; the others are as large as allowed, or small
                z0 = base + i
                V = {r: (z0 + (r - z0) % q if r in special else r) for r in range(1, q)}
                if 3 * i % q not in (0, i):
                    V[3 * i % q] = 3 * z0
                lifts.append(V)
                lifts.append({r: (z0 if r == i else 3 * z0 - (3 * z0 - r) % q) for r in range(1, q)})
        for V in lifts:
            top_speed = max(V.values())
            check(all(v > 0 and v % q == r for r, v in V.items()), ("complete system", q))
            check(all(top_speed <= 3 * V[r] for r in special), ("spread condition", q))
            systems += 1
            for typ, u, w, ca, cb in exceptional(q):
                m = 4 if typ in ("E1", "E2") else 6
                z = min(v for r, v in V.items() if r not in (u, w) and m * r % q == 0)
                A, B = (F(ca - 1, q), F(ca + 1, q)), (F(cb - 1, q), F(cb + 1, q))
                for s in ((1, -1) if typ == "E1" else (1 if cb > 0 else -1,)):
                    check(rectangle_ok(V, u, w, A, B, F(m, q) + F(s, q * z), F(1, q)), ("spread", q, typ, u, w))
                    n += 1
    V = {r: 18 + r for r in range(1, 18)}
    V[3], V[6] = 57, 42
    al = {3: F(1, 6), 15: F(1, 6)}
    check(max(V.values()) == 57 == 3 * min(V.values()) and V[15] == 33, "the example for q = 18")
    check(min(v for r, v in V.items() if r not in al and 6 * r % 18 == 0) == 27, "z = 27")
    plus, minus = F(6, 18) + F(1, 18 * 27), F(6, 18) - F(1, 18 * 27)
    check(all(dist(v * plus + al.get(r, Z)) >= F(1, 18) for r, v in V.items()), "the sign tau = sigma works")
    check(dist(57 * minus + F(1, 6)) == F(4, 81) < F(1, 18), "the other sign fails")
    return "%d rectangles on %d systems, even q = 14..%d" % (n, systems, top)


def c27_lifts(k, N, expected):
    """Theorem 5.16: every exceptional closed rectangle on every complete system of nonzero residues in [1, N].

    Each rectangle is divided into h x h closed squares, h = 1, 2, 4, 8, and one time i/(120 q) is sought for each
    square.  Bit i of a mask says that a runner is at distance >= 1/q at time i/(120 q), for all starts in a side.
    """
    q = k + 1
    M = 120
    D = q * M
    memo = {}

    def mask(v, lo, width, h):
        """Starts in [lo, lo + width]/(q h); positions are computed in units of 1/(D h)."""
        key = (v, lo, width, h)
        if key not in memo:
            memo[key] = sum(1 << i for i in range(D)
                            if M * h <= (i * v * h + lo * M) % (D * h) <= (D - M) * h - width * M)
        return memo[key]

    def side(v, c, h):
        return [mask(v, lo, 2, h) for lo in range((c - 1) * h, (c + 1) * h, 2)]

    counts = {}
    left = []
    for typ, u, w, ca, cb in exceptional(q):
        if ca < 0:
            continue                    # equivalent under t -> -t
        for sp in product(*(range(r, N + 1, q) for r in range(1, q))):
            good = -1
            for r, v in enumerate(sp, 1):
                if r not in (u, w):
                    good &= mask(v, 0, 0, 1)
            for h in (1, 2, 4, 8):
                X, Y = side(sp[u - 1], ca, h), side(sp[w - 1], cb, h)
                if all(good & x & y for x in X for y in Y):
                    counts[h] = counts.get(h, 0) + 1
                    break
            else:
                m = min(sp)
                check(q == 6 and typ == "E3" and ca == cb == 1 and sorted(sp) == [m * i for i in range(1, 6)] and
                      {sp[u - 1], sp[w - 1]} == {m, 5 * m}, ("rectangle without certificate", sp, typ))
                left.append(m)
    check(counts == expected and sorted(left) == ([1, 5, 7] if k == 5 else []), ("subdivision counts", counts, left))
    return sum(counts.values()) + len(left)


def c27_polygons():
    """The last part of the proof of Theorem 5.16: V = [5], runners 1, 5 started at 0 <= a, b <= 1/3.

    On each polygon all positions are affine in (a, b), so their extreme values are taken at the vertices.
    """
    e = F(1, 12)
    cases = (
        (((e, Z), (4 * e, Z), (4 * e, 4 * e), (e, 4 * e)), lambda a, b: e),
        (((Z, e), (4 * e, e), (4 * e, 4 * e), (Z, 4 * e)), lambda a, b: 5 * e),
        (((Z, Z), (e, Z), (e, e), (e / 5, e)), lambda a, b: 2 * e - a),
        (((Z, Z), (Z, e), (e / 5, e)), lambda a, b: -2 * e - a),
    )
    for vertices, clock in cases:
        for v in range(1, 6):
            ys = [v * clock(a, b) + (a if v == 1 else b if v == 5 else 0) for a, b in vertices]
            check(fits(min(ys), max(ys), F(1, 6)), ("polygon", v, vertices))
    # the four polygons cover the square: every point of a fine grid lies in one of the four regions of the proof
    for i in range(121):
        for j in range(121):
            a, b = F(i, 360), F(j, 360)
            check(a >= e or b >= e or (a <= e and b <= e and (b <= 5 * a or (b >= 5 * a and a <= F(1, 60)))),
                  ("regions", a, b))


def c27_all():
    n5 = c27_lifts(5, 53, {1: 295211, 2: 25, 4: 3, 8: 3})
    c27_polygons()
    n7 = c27_lifts(7, 31, {1: 49081, 2: 71})
    check((n5, n7) == (5 * 9 ** 5, 3 * 4 ** 7) == (295245, 49152), "numbers of rectangles")
    return n5, n7


def c28_classes():
    """Proposition 2.10: residue tests for (a), (b), the coset count for (c), and direct checks on small sets."""
    for q in range(2, 403, 4):
        for r in range(1, q):
            for v in (r, r + 7 * q):
                for a in (Z, H):
                    n = sum(dist(v * t + a) >= F(1, q) for t in (F(1, q), F(1, q) + H))
                    check(n == (1 if 2 * r == q else 2), ("class (a)", q, v, a))
    for v in range(1, 121):
        for a in (Z, H):
            if v % 6:
                n = sum(dist(v * t + a) >= F(1, 6) for t in (F(1, 3), F(5, 6)))
                check(n == (1 if v % 3 == 0 else 2), ("class (b)", v, a))
    # (c): the times t0 + j/p spoiled by one outside runner, for every residue of its speed and every real position at
    # t0.  The set changes only when the position passes a multiple of 1/(6p); odd multiples of 1/(12p) lie between.
    primes = [p for p in range(3, 32) if all(p % x for x in range(2, p))]
    for p in primes:
        D = 12 * p
        spoiled = set()
        for v in range(1, p):
            for x in range(D):
                bits = sum(1 << j for j in range(p) if not 2 * p <= (x + 12 * v * j) % D <= 10 * p)
                check(bin(bits).count("1") <= (p + 2) // 3, ("points of a coset in an open third", p, v, x))
                spoiled.add(bits)
        check(all(x | y != (1 << p) - 1 for x in spoiled for y in spoiled), ("two outside runners", p))
    check(sum(dist(F(1, 6) + F(j, 3)) <= F(1, 6) for j in range(3)) == 2, "a closed third can contain two points")
    # direct checks with half-integer starts and with arbitrary rational starts
    n = 0
    for V in combinations(range(1, 17), 5):
        a_ok = all(v % 6 for v in V) and sum(v % 6 == 3 for v in V) <= 1
        b_ok = all(v % 6 for v in V) and sum(v % 3 == 0 for v in V) <= 1
        check(a_ok == b_ok, ("for k = 5 the classes (a) and (b) coincide", V))
        if a_ok:
            check(not failing_half_classes(V, half_masks(V, 6)), ("classes (a), (b)", V))
            n += 1
    rng = Lcg(48)
    m = 0
    while m < 60:
        V = rng.subset(16, 5)
        if not any(sum(v % p == 0 for v in V) == 3 for p in (3, 5)):
            continue
        den = 2 + rng.below(16)
        check(exact_L(V, [F(rng.below(den), den) for _ in V]) >= F(1, 6), ("class (c)", V))
        m += 1
    check(exact_L([1, 2, 3, 4, 5], [F(x, 17) for x in (0, 8, 9, 7, 2)]) == F(11, 68) < F(1, 6), "no such bound on [5]")
    return "%d five-element sets with all half-integer starts, %d primes, %d seeded starts for (c)" % (n, len(primes), m)


def main(argv):
    unknown = [x for x in argv if x != "--full"]
    if unknown:
        print("verify_paper.py: unknown argument(s) %r; the only option is the ASCII flag --full" % (unknown,),
              file=sys.stderr)
        return 2
    full = "--full" in argv
    t0 = time.monotonic_ns()

    def seconds():
        return (time.monotonic_ns() - t0) // 10 ** 9

    def run(tag, text, fn, *args):
        res = fn(*args)
        print("[%s] %s: %s -- PASS (%d s)" % (tag, text, res, seconds()), flush=True)

    run("C01", "exact engine vs grid, L([k]), gauge (cases)", c01_engines)
    run("C02", "coset dictionary (half-integer shifts, gauge-of-cube points)", c02_dictionary)
    run("C03", "torsion floor and 2-adic floor (cases)", c03_floors)
    run("C04", "L_half([k]) = 1/(k+1) for all k <=", c04_range, 20)
    run("C05", "half-integer census", c05_census, full)
    run("C06", "pointwise fold lemma (grid points, equalities)", c06_pointwise)
    run("C07", "fold theorem and coordinate-circle minimality (one-defect shifts)", c07_fold)
    run("C08", "quarter cap witness L({2,3,4}; e_3/4)", c08_cap)
    run("C09", "saddles, peak cone, two-defect witness", c09_saddles)
    run("C10", "coset compression / k_eff minimality", c10_compression)
    run("C11", "zero-scale table, half-integer k_eff minimisers", c11_zero_scale)
    run("C12", "residue-class theorem (odd-q two-displacement instances)", c12_residue)
    run("C13", "half-to-half gauge (singletons)", c13_gauge)
    run("C14", "contact engine adversarial checks", c14_contact_engine)
    run("C15", "continuous two-defect boxes (k,N)", c15_boxes, full)
    run("C16", "structured families", c16_structured, full)
    run("C17", "half-start boxes (k,N): zero/one/two half starts", c17_half_boxes, full)
    run("C18", "defect ledger of 14 witnesses", c18_ledger)
    run("C19", "signed criterion of Yi-Gill-Kim-Bu at the starts of the paper", c19_signed)
    run("C20", "reflection symmetry forces half-integer starts", c20_reflection)
    run("C21", "half-integer starts on [k]: forced values and coverage", c21_forced, 512,
        [2 ** i for i in range(10, 17)] + [780, 2328, 6096, 12288, 40960, 65535, 65538, 65540])
    run("C22", "one runner moved from a half-integer start on [k]", c22_one_free, 11)
    run("C23", "times r/q and the exceptional pairs (E1)-(E4)", c23_grid, 64)
    run("C24", "scope of the grid obstruction and controls", c24_controls)
    run("C25", "defect two on [k], k >= 7 odd", c25_consecutive, 192, (256, 384, 512))
    run("C26", "defect two on residue systems of bounded spread", c26_spread, 96)
    run("C27", "bounded lifts, all exceptional rectangles for (k,N) = (5,53), (7,31)", c27_all)
    run("C28", "three classes of arbitrary speeds", c28_classes)
    print("VERIFY_PAPER OK (%s mode, %d s)" % ("full" if full else "default", seconds()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
