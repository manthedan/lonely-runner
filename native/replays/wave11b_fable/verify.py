#!/usr/bin/env python3
"""
Wave 11B exact verification: carry subshift Y_V(q,p;a,m), jitter plateau, entropy trichotomy, 2*delta barrier.
Pure int / Fraction arithmetic. No binary floats. No `assert` statements (safe under `python3 -O`).
Reuses native/oracle.py (exact_L, dist_to_int, CANONICAL_SETS, run_all_checks) unmodified.
"""
import os
import sys

sys.dont_write_bytecode = True  # never write __pycache__ into ../native

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "native"))
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd

import oracle
from oracle import CANONICAL_SETS, dist_to_int, exact_L


def check(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)


def good(r, q, p):
    r %= q
    return p <= r <= q - p


def floor_fr(x):
    return x.numerator // x.denominator


def ceil_fr(x):
    return -((-x.numerator) // x.denominator)


# ---------- carry subshift Y_V(q,p;a,m): lifted increments e_n in {a..a+m-1}, ----------
# ---------- every v-window sum (v in V) has residue mod q in [p, q-p]          ----------

def essential_graph(V, q, p, a, m):
    """Essential graph (states on bi-infinite paths) of the SFT; states = valid K-blocks, K = max(H-1, 1)."""
    Vs = sorted(set(V))
    H = Vs[-1]
    K = max(H - 1, 1)
    vset = set(Vs)
    letters = range(a, a + m)

    def ok_last(w):
        s, n = 0, len(w)
        for i in range(1, min(n, H) + 1):
            s += w[n - i]
            if i in vset and not good(s, q, p):
                return False
        return True

    blocks = [()]
    for _ in range(K):
        blocks = [w + (e,) for w in blocks for e in letters if ok_last(w + (e,))]
    nodes = set(blocks)
    succ = {w: [(w + (e,))[1:] for e in letters if ok_last(w + (e,))] for w in nodes}
    pred = {w: [] for w in nodes}
    for w, outs in succ.items():
        for x in outs:
            pred[x].append(w)
    outdeg = {w: len(succ[w]) for w in nodes}
    indeg = {w: len(pred[w]) for w in nodes}
    removed = {w for w in nodes if outdeg[w] == 0 or indeg[w] == 0}
    stack = list(removed)
    while stack:
        w = stack.pop()
        for x in succ[w]:
            if x not in removed:
                indeg[x] -= 1
                if indeg[x] == 0:
                    removed.add(x)
                    stack.append(x)
        for x in pred[w]:
            if x not in removed:
                outdeg[x] -= 1
                if outdeg[x] == 0:
                    removed.add(x)
                    stack.append(x)
    return {w: [x for x in succ[w] if x not in removed] for w in nodes if w not in removed}


def scc_ids(succ):
    index, low, comp = {}, {}, {}
    onstack, st = set(), []
    idx = c = 0
    for root in succ:
        if root in index:
            continue
        index[root] = low[root] = idx
        idx += 1
        st.append(root)
        onstack.add(root)
        work = [(root, iter(succ[root]))]
        while work:
            v, it = work[-1]
            advanced = False
            for w in it:
                if w not in index:
                    index[w] = low[w] = idx
                    idx += 1
                    st.append(w)
                    onstack.add(w)
                    work.append((w, iter(succ[w])))
                    advanced = True
                    break
                if w in onstack and index[w] < low[v]:
                    low[v] = index[w]
            if advanced:
                continue
            work.pop()
            if work and low[v] < low[work[-1][0]]:
                low[work[-1][0]] = low[v]
            if low[v] == index[v]:
                while True:
                    w = st.pop()
                    onstack.discard(w)
                    comp[w] = c
                    if w == v:
                        break
                c += 1
    return comp


def classify_sft(succ):
    """EMPTY / FINITE (disjoint cycles) / POSENT (an SCC with two cycles) / OTHER (infinite, zero entropy)."""
    if not succ:
        return "EMPTY"
    if all(len(o) == 1 for o in succ.values()):
        return "FINITE"
    comp = scc_ids(succ)
    nodes_in, edges_in = {}, {}
    for w, outs in succ.items():
        nodes_in[comp[w]] = nodes_in.get(comp[w], 0) + 1
        for x in outs:
            if comp[x] == comp[w]:
                edges_in[comp[w]] = edges_in.get(comp[w], 0) + 1
    if any(edges_in.get(c, 0) > n for c, n in nodes_in.items()):
        return "POSENT"
    return "OTHER"


def periodic_word(succ):
    """Increment word of one cycle of the essential graph."""
    s = next(iter(succ))
    seen, path = {}, []
    while s not in seen:
        seen[s] = len(path)
        path.append(s)
        s = succ[s][0]
    return [w[-1] for w in path[seen[s]:]]


def lonely_class(V, delta, x, y):
    """Exact class of G = {t in [x,y] : ||v t|| >= delta for all v}: EMPTY / FINITE / POSENT (has an interval)."""
    ivs = []
    for v in V:
        for c in range(floor_fr(x * v) - 1, ceil_fr(y * v) + 2):
            ivs.append(((Fr(c) - delta) / v, (Fr(c) + delta) / v))
    ivs.sort()
    merged = []
    for l, r in ivs:
        if merged and l < merged[-1][1]:
            if r > merged[-1][1]:
                merged[-1][1] = r
        else:
            merged.append([l, r])
    cls = "EMPTY"
    for (_, r0), (l1, _) in zip(merged, merged[1:]):
        lo, hi = max(r0, x), min(l1, y)
        if lo < hi:
            return "POSENT"
        if lo == hi:
            cls = "FINITE"
    return cls


def plateau_conclusion(F, V, q, p, a, m):
    """Steps 3-6 on a finite lifted word F[0..W-1]: gap confinement, Helly, explicit lonely time t'. Exact."""
    W = len(F)
    lo_max, hi_min = Fr(a), Fr(a + m - 1)
    for v in V:
        ds = [F[n + v] - F[n] for n in range(W - v)]
        check(ds, "window too short")
        js = {(d - p) // q for d in ds}
        check(len(js) == 1, f"gap confinement failed v={v}")
        j = js.pop()
        check(all(j * q + p <= d <= (j + 1) * q - p for d in ds), "gap bounds")
        lo_max = max(lo_max, Fr(j * q + p, v))
        hi_min = min(hi_min, Fr((j + 1) * q - p, v))
    check(lo_max <= hi_min, "Helly intersection empty")
    t = lo_max / q
    check(all(dist_to_int(t * v) >= Fr(p, q) for v in V), "rotation time not lonely")
    return t, lo_max, hi_min


def all_window_words(V, q, p, a, m, W):
    """All lifted words F[0..W-1] (F[0]=0, steps in {a..a+m-1}) valid on the window. DFS with exact pruning."""
    Vs = sorted(set(V))
    out, F = [], [0]

    def rec():
        if len(F) == W:
            out.append(tuple(F))
            return
        n = len(F)
        for e in range(a, a + m):
            x = F[-1] + e
            if all(good(x - F[n - v], q, p) for v in Vs if v <= n):
                F.append(x)
                rec()
                F.pop()

    rec()
    return out


def valid_cyclic(word, V, q, p):
    P = len(word)
    return all(good(sum(word[(n + i) % P] for i in range(v)), q, p) for n in range(P) for v in V)


def christoffel(x):
    """Lower Christoffel word of slope x = r/P in [0,1]: s_n = floor((n+1)x) - floor(n x), n < P."""
    P = x.denominator
    return [floor_fr((n + 1) * x) - floor_fr(n * x) for n in range(P)]


class LCG:
    def __init__(self, seed=20261221):
        self.x = seed

    def next(self, n):
        self.x = (1103515245 * self.x + 12345) % (1 << 31)
        return (self.x >> 8) % n


# ---------- CHECK 0: native oracle ----------
def check0():
    check(oracle.run_all_checks(verbose=False), "oracle")
    print("[PASS] C0 native oracle.run_all_checks (exact_L etc. reused unmodified)")


# ---------- CHECK 1: per-cell trichotomy  class(Y_a) == class(G_a)  for all 1 <= m <= 2p ----------
def check1(max_v=6, max_k=3, max_q=7):
    family = [list(c) for k in range(1, max_k + 1) for c in combinations(range(1, max_v + 1), k)]
    family += [[1, 3, 4, 7], [2, 3, 4, 6], [1, 2, 5, 7], [1, 2, 3, 4], [1, 4, 5, 6], [2, 3, 5, 7]]
    tally = {"EMPTY": 0, "FINITE": 0, "POSENT": 0}
    n = periodic = 0
    for V in family:
        for q in range(2, max_q + 1):
            for p in range(1, q // 2 + 1):
                for m in sorted({1, 2, 2 * p}):
                    for a in range(q):
                        g = essential_graph(V, q, p, a, m)
                        cs = classify_sft(g)
                        cg = lonely_class(V, Fr(p, q), Fr(a, q), Fr(a + m - 1, q))
                        check(cs == cg, f"trichotomy mismatch V={V} q={q} p={p} a={a} m={m}: SFT={cs} lonely={cg}")
                        if g:  # Step 9: the mean slope of a periodic point is a lonely time R/(qP)
                            w = periodic_word(g)
                            t = Fr(sum(w), len(w) * q)
                            check(all(dist_to_int(t * v) >= Fr(p, q) for v in V), f"periodic slope not lonely V={V}")
                            periodic += 1
                        tally[cs] += 1
                        n += 1
                # global form: L(V) <,=,> p/q  <=>  union over a is EMPTY / FINITE / POSENT
                L = exact_L(V)[0]
                classes = {classify_sft(essential_graph(V, q, p, a, 2 * p)) for a in range(q)}
                glob = "POSENT" if "POSENT" in classes else ("FINITE" if "FINITE" in classes else "EMPTY")
                want = "POSENT" if L > Fr(p, q) else ("FINITE" if L == Fr(p, q) else "EMPTY")
                check(glob == want, f"global trichotomy V={V} p/q={p}/{q} L={L}: {glob} vs {want}")
    print(f"[PASS] C1 trichotomy class(Y_a)==class(G_a): {n} subshifts over {len(family)} sets, tally={tally}, 0 OTHER; "
          f"{periodic} periodic points have lonely slope R/(qP)")


# ---------- CHECK 2: finite-window plateau on {0..2H-1}, exhaustive over ALL valid words ----------
def check2(max_v=5, max_q=7):
    family = [list(c) for k in range(1, max_v + 1) for c in combinations(range(1, max_v + 1), k)]
    words = inst = 0
    for V in family:
        H = max(V)
        L = exact_L(V)[0]
        for q in range(2, max_q + 1):
            for p in range(1, q // 2 + 1):
                for m in sorted({2, 2 * p}):
                    for a in range(q):
                        ws = all_window_words(V, q, p, a, m, 2 * H)
                        inst += 1
                        if ws:
                            check(L >= Fr(p, q), f"window word exists but L<p/q: V={V} {p}/{q}")
                        for F in ws:
                            plateau_conclusion(F, V, q, p, a, m)
                        words += len(ws)
    print(f"[PASS] C2 finite-window plateau: {words} valid words on windows {{0..2H-1}} over {inst} instances, all flat")


# ---------- CHECK 3: sharp barrier at jitter exactly 2*delta (m = 2p+1) for V = {1,3,4,7} ----------
def check3():
    V = [1, 3, 4, 7]
    L = exact_L(V)[0]
    check(L == Fr(1, 5), "L(1347)")
    for q, p in ((4, 1), (9, 2), (14, 3), (13, 3), (12, 3)):
        check(L < Fr(p, q), "level above L")
        check(all(classify_sft(essential_graph(V, q, p, a, 2 * p)) == "EMPTY" for a in range(q)),
              f"m=2p must be empty at {p}/{q}")
        hit = None
        for a in range(q):
            g = essential_graph(V, q, p, a, 2 * p + 1)
            if g:
                hit = (a, periodic_word(g))
                break
        check(hit is not None, f"m=2p+1 must be nonempty at {p}/{q}")
        a, w = hit
        check(valid_cyclic(w, V, q, p) and set(w) <= set(range(a, a + 2 * p + 1)), "periodic witness invalid")
        P = len(w)
        ext = w * (2 * (2 * max(V) // P + 2))
        F = [0]
        for e in ext:
            F.append(F[-1] + e)
        broken = [v for v in V if len({(F[n + v] - F[n] - p) // q for n in range(len(F) - v)}) > 1]
        check(broken, "witness must jump a forbidden band")
        print(f"       delta={p}/{q}: jitter=2*delta={Fr(2 * p, q)}, a={a}, period {P} word {w}, band-jumping speeds {broken}")
    print("[PASS] C3 barrier: Lambda_w({1,3,4,7}) = w/2 > L = 1/5 at w in {1/2, 4/9, 3/7, 6/13}; m=2p empty, m=2p+1 nonempty")


# ---------- CHECK 4: canonical sets at the LRC level 1/(k+1): mechanical point, jitter, entropy ----------
def check4():
    sets = dict(CANONICAL_SETS)
    sets["EX_COPRIME_1347"] = ([1, 3, 4, 7], 4)
    rng = LCG()
    for name, (V, N) in sets.items():
        q, p, m = N + 1, 1, 2
        H, W = max(V), 4 * max(V)
        L, tstar = exact_L(V)
        check(L >= Fr(1, q), f"LRC fails?! {name}")
        rho = q * tstar
        # mechanical (Sturmian) point of Y: F(n) = floor(n*rho); increments in {a, a+1}
        F = [floor_fr(n * rho) for n in range(W)]
        a = min(F[i + 1] - F[i] for i in range(W - 1))
        check(all(a <= F[i + 1] - F[i] <= a + 1 for i in range(W - 1)), "two-letter increments")
        check(all(good(F[n + v] - F[n], q, p) for v in V for n in range(W - v)), f"mechanical word invalid {name}")
        plateau_conclusion(F, V, q, p, a, m)
        # jitter: adjacent swaps 01<->10 (only F[i+1] moves); keep those preserving all window constraints
        acc = 0
        for _ in range(400):
            i = rng.next(W - 2)
            e0, e1 = F[i + 1] - F[i], F[i + 2] - F[i + 1]
            if e0 == e1:
                continue
            old = F[i + 1]
            F[i + 1] = F[i] + e1
            j = i + 1
            if all((j + v >= W or good(F[j + v] - F[j], q, p)) and (j - v < 0 or good(F[j] - F[j - v], q, p))
                   for v in V):
                acc += 1
            else:
                F[i + 1] = old
        check(all(good(F[n + v] - F[n], q, p) for v in V for n in range(W - v)), "perturbed word invalid")
        t2, lo, hi = plateau_conclusion(F, V, q, p, a, m)
        # trichotomy prediction at the cell(s) around rho
        tight = (L == Fr(1, q))
        ent = "-"
        for a2 in (floor_fr(rho), floor_fr(rho) - 1):
            j = {v: floor_fr(v * tstar) for v in V}
            r1 = max([Fr(a2)] + [Fr(j[v] * q + p, v) for v in V])
            r2 = min([Fr(a2 + 1)] + [Fr((j[v] + 1) * q - p, v) for v in V])
            if r1 < r2:
                w1 = [a2 + s for s in christoffel(r1 - a2)]
                w2 = [a2 + s for s in christoffel(r2 - a2)]
                check(w1 + w2 != w2 + w1, "Christoffel words must not commute")
                word = []
                while len(word) < W:
                    word += w1 if rng.next(2) == 0 else w2
                G = [0]
                for e in word:
                    G.append(G[-1] + e)
                check(all(good(G[n + v] - G[n], q, p) for v in V for n in range(len(G) - v)),
                      f"free Christoffel concatenation invalid {name}")
                ent = f"free pair |w1|={len(w1)},|w2|={len(w2)}"
                break
        check(tight == (ent == "-"), f"entropy/tightness mismatch {name}")
        if tight:
            lo_b = [v for v in V if Fr(floor_fr(v * tstar) * q + p, v) == rho]
            hi_b = [v for v in V if Fr((floor_fr(v * tstar) + 1) * q - p, v) == rho]
            check((lo_b and hi_b) or rho.denominator == 1, "tight point needs a binding pair")
        print(f"[PASS] C4 {name:22s} k={N:2d} H={H:2d} L={str(L):6s} t*={str(tstar):6s} "
              f"{'TIGHT ' if tight else 'STRICT'} swaps_kept={acc:3d} t'={t2} entropy:{ent}")


if __name__ == "__main__":
    check0()
    check1()
    check2()
    check3()
    check4()
    print("ALL WAVE-11B CHECKS PASSED (exact int/Fraction; 0 floats in assertions).")
