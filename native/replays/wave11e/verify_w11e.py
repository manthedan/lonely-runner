#!/usr/bin/env python3
"""Independent exact Fraction/int cross-audit verifier for Wave 11A (Phase 1).
Zero binary floats anywhere in this file. Reads Wave 11A certificates read-only.
"""
import json
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as cr
from math import comb, factorial, gcd, isqrt
from pathlib import Path
from random import Random

import oracle as o

W11A = Path("/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-375b0ca0")
EX_W11A_SQRT15 = sorted({p * j for p in (2, 3, 5, 7) for j in range(1, 5)})
rng = Random(1157)
RANDOM = {f"RANDOM{k}": sorted(rng.sample(range(1, 3 * k + 2), k)) for k in (3, 5, 7)}

SETS = {name: list(V) for name, (V, _) in o.CANONICAL_SETS.items()}
SETS["EX_W11A_SQRT15"] = EX_W11A_SQRT15
SETS["EX_COPRIME_1347"] = [1, 3, 4, 7]
SETS.update(RANDOM)

# ---------- 0. Baseline drift check vs 24246bd oracle.py ----------
assert len(EX_W11A_SQRT15) == 15 and max(EX_W11A_SQRT15) == 28
assert o.exact_L(EX_W11A_SQRT15) == (F(2, 17), F(1, 17))
V_sqrt16 = o.CANONICAL_SETS["EX_SQRT_GRIDS_4x4"][0]
assert len(V_sqrt16) == 16 and max(V_sqrt16) == 52
assert o.exact_L(V_sqrt16) == (F(1, 6), F(1, 6))
assert o.exact_p_N(V_sqrt16, 16) > 0
assert RANDOM == {
    "RANDOM3": [4, 7, 10],
    "RANDOM5": [3, 8, 10, 12, 14],
    "RANDOM7": [3, 4, 6, 10, 16, 18, 20],
}
expected_L = {
    "EX_CONSEC_12": F(1, 13),
    "EX_DOUBLES_12": F(1, 13),
    "EX_TRIPLES_PLUS1_12": F(1, 12),
    "EX_TWOGRID_ZERO": F(1, 4),
    "EX_N12_CAP": F(1, 12),
    "EX_N32_OUTLIER": F(3, 91),
    "EX_V6PP_12": F(9, 41),
    "EX_ODDS_2N_12": F(1, 2),
    "EX_COPRIME_POWERS_12": F(1, 6),
    "EX_W11A_SQRT15": F(2, 17),
    "EX_COPRIME_1347": F(1, 5),
    "RANDOM3": F(3, 7),
    "RANDOM5": F(4, 11),
    "RANDOM7": F(3, 13),
}
for name, L_exp in expected_L.items():
    assert o.exact_L(SETS[name])[0] == L_exp, (name, L_exp)
print("[PASS] 0. Baseline table exact_L & EX_W11A_SQRT15 vs 24246bd EX_SQRT_GRIDS_4x4 drift check")

# ---------- 1. Rigidity, {1,3,4,7} barrier & rational table rows ----------
def poly_mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r

def cheb_polys(N):
    T = [[F(1)], [F(0), F(1)]]
    for _ in range(2, N + 1):
        p = [F(0)] + [2 * c for c in T[-1]]
        q = T[-2] + [F(0), F(0)]
        T.append([a - b for a, b in zip(p, q)])
    return T

def bernstein_nonneg(quo, depth=24):
    d = len(quo) - 1
    h = [sum(quo[j] * comb(j, i) * (2 ** i) * ((-1) ** (j - i)) for j in range(i, d + 1)) for i in range(d + 1)]
    bern = [sum(h[i] * comb(j, i) / comb(d, i) for i in range(j + 1)) for j in range(d + 1)]
    def sub(r, k):
        if min(r) >= 0:
            return True
        assert k > 0 and r[0] >= 0 and r[-1] >= 0
        l, u = [], []
        cur = r[:]
        for _ in range(d + 1):
            l.append(cur[0])
            u.append(cur[-1])
            cur = [(a + b) / 2 for a, b in zip(cur, cur[1:])]
        return sub(l, k - 1) and sub(u[::-1], k - 1)
    return sub(bern, depth)

def cos_ub(x_frac):
    r = x_frac - (x_frac.numerator // x_frac.denominator)
    if r > F(1, 2):
        r = 1 - r
    pi_lo, pi_hi = F(333, 106), F(355, 113)
    if r > F(1, 4):
        s = F(1, 2) - r
        h2 = (2 * pi_hi * s) ** 2
        lb = 1 - h2 / 2 + h2 ** 2 / 24 - h2 ** 3 / 720 + h2 ** 4 / 40320 - h2 ** 5 / 3628800
        return -lb
    h2 = (2 * pi_lo * r) ** 2
    return 1 - h2 / 2 + h2 ** 2 / 24 - h2 ** 3 / 720 + h2 ** 4 / 40320

# {1,3,4}: C = -1/3 via 01012323, yet M < -1/3 strictly!
f8 = [0, 1, 0, 1, 2, 3, 2, 3]
assert all(f8[i] != f8[(i + v) % 8] for i in range(8) for v in [1, 3, 4])
R134 = sum(F(f8.count(a), 8) ** 2 for a in range(4))
assert R134 == F(1, 4) and -R134 / (1 - R134) == F(-1, 3)
pts134 = [(F(27, 200), F(68, 200)), (F(77, 200), F(68, 200)), (F(1, 2), F(64, 200))]
assert sum(w for _, w in pts134) == 1
assert max(sum(w * cos_ub(v * t) for t, w in pts134) for v in [1, 3, 4]) < F(-1, 3)
# {1,2,4}: t = 1/3 gives ||v/3|| = 1/3 for all v in {1,2,4}, hence cos(2 pi v / 3) = -1/2 < -1/3
assert all(o.dist_to_int(v * F(1, 3)) == F(1, 3) for v in [1, 2, 4])

# {1,3,4,7} barrier
V1347 = [1, 3, 4, 7]
assert all(f8[i] != f8[(i + v) % 8] for i in range(8) for v in V1347)
probs = [F(sum(f8[i] == f8[(i + lag) % 8] for i in range(8)), 8) for lag in range(8)]
assert probs == [F(1), F(0), F(1, 2), F(0), F(0), F(0), F(1, 2), F(0)]
z1347 = F(5 * F(1, 4) - 1, 4)
assert z1347 == F(1, 16)
nhat = [((5 * p - 1) / 4 - z1347) / (1 - z1347) for p in probs]
cos8 = {0: (1, 0), 1: (0, F(1, 2)), 2: (0, 0), 3: (0, F(-1, 2)), 4: (-1, 0), 5: (0, F(-1, 2)), 6: (0, 0), 7: (0, F(1, 2))}
masses = [(sum(nhat[n] * cos8[(n * j) % 8][0] for n in range(8)) / 8,
           sum(nhat[n] * cos8[(n * j) % 8][1] for n in range(8)) / 8) for j in range(8)]
assert masses == [(0, 0), (F(1, 6), 0), (0, 0), (F(1, 6), 0), (F(1, 3), 0), (F(1, 6), 0), (0, 0), (F(1, 6), 0)]
T23 = cheb_polys(23)
lhs = [F(2)] + [F(0)] * 7
for v, w in zip(V1347, [1, 2, 2, 1]):
    for i, c in enumerate(T23[v]):
        lhs[i] += w * c
rhs = [F(4)]
for fac in [[F(1), F(1)], [F(-1), F(2)], [F(-1), F(2)], [F(-1), F(0), F(2)], [F(-1), F(0), F(2)]]:
    rhs = poly_mul(rhs, fac)
assert lhs == rhs
for t in [F(1, 8), F(3, 8), F(1, 2), F(1, 6)]:
    assert min(o.dist_to_int(v * t) for v in V1347) < F(1, 5)
# Exact rational rows: EX_TRIPLES_PLUS1_12, EX_TWOGRID_ZERO, E12a
for j in range(1, 12):
    assert F(1, 3) < F(12 + j, 36) < F(2, 3)  # cos(2 pi t) < -1/2 < -1/11
assert F(2, 3) * F(-1, 2) == F(-1, 3) and 2 * F(1, 2) ** 2 < 1  # EX_TWOGRID_ZERO v=3 < -1/3
Ve = o.E12A_CAP
c12 = {0: (1, 0), 1: (0, F(1, 2)), 2: (F(1, 2), 0), 3: (0, 0), 4: (F(-1, 2), 0), 5: (0, F(-1, 2)), 6: (-1, 0)}
for v in Ve:
    assert sum(c12[min((v * p) % 12, (-v * p) % 12)][0] for p in [1, 3, 4, 4, 5]) == -1
    assert sum(c12[min((v * p) % 12, (-v * p) % 12)][1] for p in [1, 3, 4, 4, 5]) == 0
we = [303, 154, 576, 427, 308, 208, 213, 154, 414, 24, 51, 168]
assert sum(we) == 3000 and min(we) > 0
pe = [F(600)] + [F(0)] * 23
for v, w in zip(Ve, we):
    for i, c in enumerate(T23[v]):
        pe[i] += w * c
div = poly_mul([F(0), F(1)], poly_mul([F(1), F(2)], [F(-3), F(0), F(4)]))
div2 = poly_mul(div, div)
rem = pe[:]
quo = [F(0)] * (len(rem) - len(div2) + 1)
for i in range(len(quo) - 1, -1, -1):
    q = rem[i + len(div2) - 1] / div2[-1]
    quo[i] = q
    for j, c in enumerate(div2):
        rem[i + j] -= q * c
assert all(r == 0 for r in rem) and bernstein_nonneg(quo)
print("[PASS] 1. Rigidity ({1,3,4} M<-1/3=C), {1,3,4,7} barrier & rational table rows")

# ---------- 2. Flat coloring 0..4H, duals, cutoff, period, edge spectrum ----------
def is_proper(f, V, q):
    return all(f[i] != f[i + v] for v in V for i in range(len(f) - v))

def is_flat(f, V, q):
    for u, v in combinations(V, 2):
        for i in range(len(f) - u - v):
            if (f[i + u] - f[i]) % q + (f[i + u + v] - f[i + u]) % q != (f[i + v] - f[i]) % q + (f[i + u + v] - f[i + v]) % q:
                return False
    return True

def extract_t(f, V, q):
    H = max(V)
    assert gcd(*V) == 1 and len(f) == 4 * H + 1 and is_proper(f, V, q) and is_flat(f, V, q)
    paths = {0: []}
    queue = [0]
    for x in queue:
        for v in V:
            y = (x + v) % H
            if y not in paths:
                paths[y] = paths[x] + [v] + ([-H] if x + v >= H else [])
                queue.append(y)
    W = paths[1] if H > 1 else [1]
    pos = 0
    for s in W:
        pos += s
        assert 0 <= pos <= 2 * H - 1
    assert pos == 1
    def edge(i, v): return (f[i + v] - f[i]) % q
    def D(i):
        cur, tot = i, 0
        for s in W:
            tot += edge(cur, s) if s > 0 else -edge(cur + s, -s)
            cur += s
        return tot
    Ds = [D(i) for i in range(2 * H)]
    lo, hi = [], []
    for v in V:
        cs = {edge(i, v) - sum(Ds[i:i + v]) for i in range(2 * H - v + 1)}
        assert len(cs) == 1
        c = cs.pop()
        assert c % q == 0
        lo.append(F(1 - c, v))
        hi.append(F(q - 1 - c, v))
    assert max(lo) <= min(hi)
    t = max(lo) / q
    assert all(o.dist_to_int(v * t) >= F(1, q) for v in V)
    return t, Ds

def enum_flat(V, q):
    H = max(V)
    f = [0]
    cnt = nonmono = 0
    def dfs():
        nonlocal cnt, nonmono
        i = len(f)
        if i == 4 * H + 1:
            _, Ds = extract_t(f, V, q)
            cnt += 1
            if min(Ds) < 0 or max(Ds) >= q:
                nonmono += 1
            return
        for c in range(q):
            if any(i >= v and f[i - v] == c for v in V):
                continue
            if any(i >= u + v and (c - f[i - v]) % q + (f[i - v] - f[i - u - v]) % q != (c - f[i - u]) % q + (f[i - u] - f[i - u - v]) % q for u, v in combinations(V, 2)):
                continue
            f.append(c)
            dfs()
            f.pop()
    dfs()
    return cnt, nonmono

for V, q in [([1], 2), ([1, 2], 3), ([2, 3], 3), ([2, 3], 4), ([1, 3], 2), ([1, 3], 3), ([1, 2, 3], 3), ([1, 2, 3], 4), ([1, 3, 4], 4)]:
    cnt, nm = enum_flat(V, q)
    assert (cnt > 0) == (o.exact_L(V)[0] >= F(1, q))
    if V == [2, 3] and q == 4:
        assert cnt == 14676 and nm == 9169
# Pairwise non-coprime gcd(V)=1
for V, q in [([6, 10, 15], 3), ([6, 10, 15], 4)]:
    L, t = o.exact_L(V)
    assert L >= F(1, q)
    f_lin = [int(q * ((n * t) % 1)) for n in range(4 * max(V) + 1)]
    extract_t(f_lin, V, q)
# Cutoff 1/4 & period barrier
V8 = [1, 3, 4, 5, 7, 9, 11, 12]
assert all(f8[i] != f8[(i + v) % 8] for i in range(8) for v in V8) and o.exact_L(V8)[0] == F(2, 15)
for qv in range(4, 41):
    P = 4 * (qv // 2)
    Vp = sorted(set(range(1, qv + 1)) - {2})
    fp = [2 * (i // 4) + (i % 2) for i in range(P)]
    assert max(fp) < qv and all(fp[i] != fp[(i + v) % P] for i in range(P) for v in Vp)
    assert not any(all(min((a * v) % P, (-a * v) % P) * qv >= P for v in Vp) for a in range(P))
# Potential dual on 2H-word digraph
for V, q in [([1, 2], 3), ([1, 3], 3)]:
    L = 2 * max(V)
    words = [()]
    for pos in range(L):
        words = [w + (c,) for w in words for c in range(q) if all(pos < v or w[pos - v] != c for v in V)]
    idx = {w: i for i, w in enumerate(words)}
    edges = []
    for ui, w in enumerate(words):
        for c in range(q):
            if all(w[L - v] != c for v in V):
                ext = w + (c,)
                cost = sum((((ext[u] - ext[0]) % q + (ext[u + v] - ext[u]) % q - (ext[v] - ext[0]) % q - (ext[u + v] - ext[v]) % q) // q) ** 2 for u, v in combinations(V, 2))
                edges.append((ui, idx[ext[1:]], cost))
    def has_pot(beta):
        h = [F(0)] * len(words)
        for _ in range(len(words)):
            changed = False
            for u, v, cost in edges:
                if h[u] + cost - beta < h[v]:
                    h[v] = h[u] + cost - beta
                    changed = True
            if not changed:
                return True
        return False
    assert has_pot(F(0)) and not has_pot(F(1, 2 * L + 1))
# Edge spectrum Parseval + relabeling counterexample
def check_edge_spec(V, y_seq, mod):
    P = len(y_seq)
    def d(i, v): return (y_seq[(i + v) % P] - y_seq[i % P]) % mod
    lhs = F(0)
    rhs = F(0)
    Y = {v: [d(i, v) / mod for i in range(P)] for v in V}
    for u, v in combinations(V, 2):
        for i in range(P):
            K = (d(i, u) + d(i + u, v) - d(i, v) - d(i + v, u)) / mod
            assert K in (-1, 0, 1)
            lhs += K * K
        yu, yv = Y[u], Y[v]
        rhs += (sum((yv[(i + u) % P] - yv[i]) ** 2 for i in range(P))
                + sum((yu[(i + v) % P] - yu[i]) ** 2 for i in range(P))
                - 2 * sum((yv[(i + u) % P] - yv[i]) * (yu[(i + v) % P] - yu[i]) for i in range(P)))
    assert lhs == rhs
    return lhs / P
assert check_edge_spec([1, 2, 3], [F(0), F(1), F(2), F(3)], 4) == 0
assert check_edge_spec([1, 2, 3], [F(0), F(1), F(3), F(2)], 4) == 1
assert all(([0, 1, 2, 3][i] == [0, 1, 2, 3][j]) == ([0, 1, 3, 2][i] == [0, 1, 3, 2][j]) for i in range(4) for j in range(4))
assert check_edge_spec([1, 3, 4], [F(x, 4) for x in f8], F(1)) == F(1, 2)
assert check_edge_spec(V8, [F(x, 4) for x in f8], F(1)) > 0
print("[PASS] 2. Flat 0..4H (incl. 9169 non-monotone D), duals, cutoff, period & edge spectrum")

# ---------- 3. Independent integer-interval verification of all 7 JSON certificates ----------
expected_floors = {
    "EX_N32_OUTLIER": -122665,
    "EX_V6PP_12": -299817,
    "EX_COPRIME_POWERS_12": -354412,
    "EX_W11A_SQRT15": -139060,
    "RANDOM3": -900969,
    "RANDOM5": -710115,
    "RANDOM7": -313208,
}
S, R = 10 ** 82, 10 ** 38
class Iv:
    __slots__ = ("l", "u")
    def __init__(self, l, u=None):
        self.l = l
        self.u = l if u is None else u
        assert type(self.l) is int and type(self.u) is int and self.l <= self.u
    def __neg__(self): return Iv(-self.u, -self.l)
    def __add__(self, b):
        if type(b) is int: b = Iv(b * S)
        return Iv(self.l + b.l, self.u + b.u)
    def __radd__(self, b): return self + b
    def __sub__(self, b): return self + (-b)
    def __mul__(self, b):
        if type(b) is int:
            return Iv(b * self.l, b * self.u) if b >= 0 else Iv(b * self.u, b * self.l)
        ps = (self.l * b.l, self.l * b.u, self.u * b.l, self.u * b.u)
        return Iv(min(ps) // S, -(-max(ps) // S))
    def __rmul__(self, b): return self * b
    def mag(self): return max(abs(self.l), abs(self.u))

def cheb_iv(t, N):
    T, D, DD = [Iv(S), t], [Iv(0), Iv(S)], [Iv(0), Iv(0)]
    for _ in range(2, N + 1):
        T.append(2 * t * T[-1] - T[-2])
        D.append(2 * T[-2] + 2 * t * D[-1] - D[-2])
        DD.append(4 * D[-2] + 2 * t * DD[-1] - DD[-2])
    return T, D, DD

for key, exp_fl in expected_floors.items():
    jname = "EX_SQRT_GRIDS_4x4" if key == "EX_W11A_SQRT15" else key
    V = SETS[key]
    data = json.loads((W11A / "certificates" / f"{jname}.json").read_text())
    A, n, e, h, z, B = data["A"], data["n"], data["e"], data["h"], data["z"], data["B"]
    U = [v // h for v in V if v % h == 0]
    s, dim = len(A), len(z)
    assert e in (0, 1) and set(A) <= set(U) and len(set(A)) == s and dim == s + 2 * n - e + 1 and len(B) == dim
    def eval_sys(vec):
        a, m = vec[:s], vec[s:s + n]
        x = vec[s + n:-1] + ([Iv(-S)] if e else [])
        c = vec[-1]
        T, D, DD = zip(*(cheb_iv(t, max(U)) for t in x))
        y, J = [], []
        for i in range(n):
            y.append(sum((a[j] * T[i][A[j]] for j in range(s)), Iv(0)) - c)
            row = [Iv(0)] * dim
            for j in range(s): row[j] = T[i][A[j]]
            if i < n - e: row[s + n + i] = sum((a[j] * D[i][A[j]] for j in range(s)), Iv(0))
            row[-1] = Iv(-S); J.append(row)
        for i in range(n - e):
            y.append(sum((a[j] * D[i][A[j]] for j in range(s)), Iv(0)))
            row = [Iv(0)] * dim
            for j in range(s): row[j] = D[i][A[j]]
            row[s + n + i] = sum((a[j] * DD[i][A[j]] for j in range(s)), Iv(0))
            J.append(row)
        for v in A:
            y.append(sum((m[i] * T[i][v] for i in range(n)), Iv(0)) - c)
            row = [Iv(0)] * dim
            for i in range(n): row[s + i] = T[i][v]
            for i in range(n - e): row[s + n + i] = m[i] * D[i][v]
            row[-1] = Iv(-S); J.append(row)
        y.append(sum(a, Iv(0)) - 1)
        J.append([Iv(S)] * s + [Iv(0)] * (dim - s))
        off = [sum((m[i] * T[i][v] for i in range(n)), Iv(0)) - c for v in U if v not in A]
        return y, J, off
    box = [Iv(zi - R, zi + R) for zi in z]
    y0, _, _ = eval_sys([Iv(zi) for zi in z])
    _, Jb, off = eval_sys(box)
    for i, brow in enumerate(B):
        bi = [Iv(v) for v in brow]
        err = sum((sum((bi[k] * Jb[k][j] for k in range(dim)), Iv(0)) - int(i == j)).mag() for j in range(dim))
        bfy = sum((bi[k] * y0[k] for k in range(dim)), Iv(0)).mag()
        assert 2 * err < S and 2 * bfy < R
    a, m, x, c = box[:s], box[s:s + n], box[s + n:-1], box[-1]
    assert all(t.l > 0 for t in a + m) and c.u < 0
    assert all(-S < t.l <= t.u < S for t in x) and all(t.l > u.u for t, u in zip(x, x[1:]))
    assert all(t.u < 0 for t in off)
    assert (10 ** 6 * c.l) // S == (10 ** 6 * c.u) // S == exp_fl
    tp = [[1], [0, 1]]
    for _ in range(2, max(A) + 1):
        tp.append([u - v for u, v in zip([0] + [2 * w for w in tp[-1]], tp[-2] + [0, 0])])
    poly = [-c] + [Iv(0)] * max(A)
    for v, w in zip(A, a):
        for j, coeff in enumerate(tp[v]):
            if coeff: poly[j] = poly[j] + coeff * w
    def div_lin(p, rt):
        q = [p[-1]]
        for ci in p[-2:0:-1]: q.append(ci + rt * q[-1])
        rem = p[0] + rt * q[-1]
        assert rem.l <= 0 <= rem.u
        return q[::-1]
    for rt in x:
        poly = div_lin(div_lin(poly, rt), rt)
    if e: poly = div_lin(poly, Iv(-S))
    deg = len(poly) - 1
    hp = [sum((poly[j] * (comb(j, i) * (2 ** i) * ((-1) ** (j - i))) for j in range(i, deg + 1)), Iv(0)) for i in range(deg + 1)]
    bc = [sum((hp[i] * (comb(j, i) * factorial(i) * factorial(deg - i)) for i in range(j + 1)), Iv(0)).l for j in range(deg + 1)]
    def bsub(r, k):
        if min(r) >= 0: return
        assert k > 0 and r[0] >= 0 and r[-1] >= 0
        l, u, cur = [], [], r
        for i in range(deg + 1):
            l.append(cur[0] << (deg - i)); u.append(cur[-1] << (deg - i))
            cur = [p + q for p, q in zip(cur, cur[1:])]
        bsub(l, k - 1); bsub(u[::-1], k - 1)
    bsub(bc, 24)
    if h == 2:
        odd = [v for v in V if v % 2]
        assert len(odd) == 1 and not e
        if key == "RANDOM5":
            assert odd == [3] and A == [4, 5, 6, 7] and n == 2
        else:
            gain = [Iv(isqrt(max(0, (S + cheb_iv(t, odd[0])[0][-1].l) * S // 2))) for t in x]
            assert sum((g * mi for g, mi in zip(gain, m)), c).l > 0
print("[PASS] 3. All 7 integer-interval Newton/Bernstein certificates verified (read-only)")

# ---------- 4. Algebraic invariants: rank boundaries, W32@97, Mersenne ----------
for V, p in [([1, 2, 3], 7), ([1, 2, 3, 4, 5], 7), ([1, 3, 4, 7], 5), ([1, 2, 3, 4], 5), ([1, 3, 4, 7], 11), (o.W32_OUTLIER, 97)]:
    q, h, b = len(V) + 1, (p - 1) // 2, (p - 1) // (len(V) + 1)
    assert p % 2 == 1 and all(v % p != 0 for v in V)
    A = sorted({pow(v, -2, p) for v in V})
    d = b * len(A)
    assert d < 2 * h
    c, roots = [1], []
    for z in A:
        for j in range(1, b + 1):
            roots.append((z * j * j) % p)
            c.append(0)
            for i in range(len(c) - 1, 0, -1):
                c[i] = (c[i] - z * j * j * c[i - 1]) % p
    R_poly = [0] * h
    for i, y in enumerate(c):
        R_poly[(d - i) % h] = (R_poly[(d - i) % h] + y) % p
    nonzeros = {pow(a, 2, p) for a in range(1, h + 1)}
    good = sum(all(q * min((a * v) % p, (-a * v) % p) >= p for v in V) for a in range(1, h + 1))
    assert good == h - len(set(roots))
    assert good == sum(sum(R_poly[j] * pow(sq, j, p) for j in range(h)) % p != 0 for sq in nonzeros)
    if d >= h:
        s = d - h
        assert (good == 0) == (all(x == 0 for x in c[s + 1:h]) and all((c[i] + c[h + i]) % p == 0 for i in range(s + 1)))
    if p == 97:
        assert d == 62 and d - h == 14 and c[15] == 81 and good == 1
        assert [a for a in range(1, h + 1) if all(q * min((a * v) % p, (-a * v) % p) >= p for v in V)] == [3]

# Multiplication-by-2 cycle bound incl. M=5 (ell=2) and Mersenne d=5,7,9,11,13,15
for M in [5, 7, 9, 11, 13, 15, 21, 25, 27, 29, 31]:
    U = [v for v in range(1, M // 2 + 1) if gcd(v, M) == 1]
    seen, cycles = set(), []
    for a in U:
        if a in seen: continue
        cyc, x = [], a
        while x not in seen:
            seen.add(x); cyc.append(x); x = min((2 * x) % M, (-2 * x) % M)
        cycles.append(cyc)
    ell, cc, hh = len(cycles[0]), len(cycles), len(U)
    assert all(len(t) == ell for t in cycles) and cc * ell == hh
    if M <= 15:
        for m in range(hh + 1):
            exp = hh - min(hh, 2 * m, m + cc * (ell // 2))
            assert min(hh - len({min((a * r) % M, (-a * r) % M) for a in sub for r in (1, 2)}) for sub in combinations(U, m)) == exp
for d, c_exp in [(5, 3), (7, 9), (9, 24), (11, 88), (13, None), (15, None)]:
    M = 2 ** d - 1
    qm = (M - 1) // 2
    phi = o.euler_phi(M)
    hm = phi // 2
    assert hm % d == 0 and phi * phi >= M
    cm = hm // d
    if c_exp is not None: assert cm == c_exp
    if d >= 13: assert M > (4 * d) ** 2
    assert cm >= 3 and (hm + 1) // 2 < cm * (d + 1) // 2 <= qm - 1
print("[PASS] 4. Algebraic rank, W32@97, M=5 boundary & Mersenne d=5..15 verified")

# ---------- 5. Topology: nerve cocycle, nonanchor guard q=3..8, EX_V6PP_12 26-grid ----------
for q in range(3, 9):
    for W in cr(range(1, q // 2 + 1), q - 2):
        covered = {0}
        for v in W:
            opts = {sum(1 << j for j in range(q) if min((x + 2 * j * v) % (2 * q), (-(x + 2 * j * v)) % (2 * q)) < 2) for x in range(2 * q)}
            covered = {a | b for a in covered for b in opts}
        assert (((1 << q) - 1) in covered) == (q >= 5 or (q == 4 and W != (1, 2)))

def nerve_nonexact(V, q):
    arcs = [(j, v) for v in V for j in range(v)]
    pot = {}
    for s in range(len(arcs)):
        if s in pot: continue
        pot[s] = 0
        stack = [s]
        while stack:
            i = stack.pop()
            x, r = arcs[i]
            for j, (y, t) in enumerate(arcs):
                b = (2 * (x * t - y * r) + r * t) // (2 * r * t)
                if q * abs(x * t - y * r - b * r * t) >= r + t:
                    continue
                if j in pot:
                    if pot[j] != pot[i] + b:
                        return True
                else:
                    pot[j] = pot[i] + b
                    stack.append(j)
    return False

for name in ["EX_CONSEC_12", "EX_DOUBLES_12", "EX_TRIPLES_PLUS1_12", "EX_TWOGRID_ZERO", "EX_N12_CAP", "EX_V6PP_12", "EX_ODDS_2N_12", "EX_COPRIME_POWERS_12", "EX_SQRT_GRIDS_4x4", "EX_W11A_SQRT15", "EX_COPRIME_1347"]:
    V = SETS[name]
    L = o.exact_L(V)[0]
    for q in (len(V), len(V) + 1):
        assert nerve_nonexact(V, q) == (q * L < 1), (name, q, L)
Vv6 = o.CANONICAL_SETS["EX_V6PP_12"][0]
assert [v for v in Vv6 if v % 13 == 0] == [13]
assert not any(all(min((j * v) % 26, (-j * v) % 26) * 13 >= 26 for v in Vv6) for j in range(26))
# Wave 11D compatibility witness: q=4, V={1,2,8} (empty 8-grid, no 4|v_s, sole anchor 8)
assert not any(all(min((j * v) % 8, (-j * v) % 8) * 4 >= 8 for v in [1, 2, 8]) for j in range(8))
assert o.exact_L([1, 2, 8])[0] == F(1, 3)
print("[PASS] 5. Nerve cocycle, nonanchor guard q=3..8, EX_V6PP_12 & Wave 11D compatibility")
print("ALL WAVE 11E CROSS-AUDIT CHECKS PASSED (0 floats used).")
