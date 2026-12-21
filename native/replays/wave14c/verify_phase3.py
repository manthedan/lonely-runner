#!/usr/bin/env python3
"""
Wave 14C (Phase 3) exact verification: mean-index law on carry subshifts, threshold jump squares,
component structure of the ternary flip cell, base-b linear deformation, and the flip/palette evader family.
Pure int / Fraction arithmetic. No binary floats. No `assert` statements (safe under `python3 -O -B`).
Every failure raises ValueError. Reuses native/oracle.py, verify.py and verify_phase2.py unmodified.
"""
import os
import sys

sys.dont_write_bytecode = True  # never write __pycache__ into ../native or here
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "native"))
sys.path.insert(0, HERE)
from fractions import Fraction as Fr
from functools import reduce
from itertools import combinations
from math import gcd

from oracle import dist_to_int, exact_L
from verify import LCG, essential_graph, periodic_word, scc_ids
from verify_phase2 import even_valuations, require, val2


# ---------- exact rotation data of a periodic increment word ----------

def profile(word, V, q, p):
    """t = R/(qP) and, per speed, (mean gap index, mean residue fraction, gap indices, residues)."""
    P, R = len(word), sum(word)
    out = {}
    for v in V:
        S = [sum(word[(n + i) % P] for i in range(v)) for n in range(P)]
        js = [(s - p) // q for s in S]
        rs = [s - q * j for s, j in zip(S, js)]
        require(all(p <= r <= q - p for r in rs), f"window sum outside the band V={V} v={v}")
        require(sum(S) == v * R, "window-sum identity")
        out[v] = (Fr(sum(js), P), Fr(sum(rs), q * P), js, rs)
    return Fr(R, q * P), out


def dist_z(x):
    return dist_to_int(x)


def sample_cycles(succ, rng, tries):
    """Increment words of cycles of the essential graph: the deterministic one plus pseudo-random walks."""
    words = [periodic_word(succ)]
    nodes = list(succ)
    for _ in range(tries):
        s = nodes[rng.next(len(nodes))]
        seen, path = {}, []
        while s not in seen:
            seen[s] = len(path)
            path.append(s)
            s = succ[s][rng.next(len(succ[s]))]
        words.append([w[-1] for w in path[seen[s]:]])
    return words


NAMED4 = [[1, 3, 4, 7], [3, 4, 5, 7], [1, 3, 4, 5], [1, 4, 5, 7]]
LEVELS = [(4, 1), (5, 1), (5, 2), (6, 1), (6, 2), (7, 2), (7, 3)]


# ---------- Q1: mean-index law (Theorem F) and corollaries F1-F3 ----------
def q1():
    rng = LCG(20261221)
    sets = [list(c) for c in combinations(range(1, 7), 3)] + NAMED4
    n_graphs = n_words = n_jump = n_balanced_jump = n_excess = 0
    example = None
    for V in sets:
        L = exact_L(V)[0]
        for q, p in LEVELS:
            d = Fr(p, q)
            for m in sorted({2, 2 * p, 2 * p + 1, min(2 * p + 2, 5)}):
                if len(V) == 4 and m > 3:
                    continue
                for a in range(q):
                    succ = essential_graph(V, q, p, a, m)
                    if not succ:
                        continue
                    n_graphs += 1
                    for word in sample_cycles(succ, rng, 4):
                        t, prof = profile(word, V, q, p)
                        n_words += 1
                        jumpers, worst = [], Fr(0)
                        for v in V:
                            jbar, rbar, js, _ = prof[v]
                            require(v * t == jbar + rbar, "mean-index law: v*t = jbar + rbar")
                            require(d <= rbar <= 1 - d, "mean residue fraction outside [d, 1-d]")
                            require(dist_z(jbar) >= d - dist_z(v * t), "F1: index imbalance below d - ||vt||")
                            if len(set(js)) > 1:
                                jumpers.append(v)
                            elif dist_z(v * t) < d:
                                raise ValueError(f"FAIL: F1 non-jumping speed is bad V={V} v={v}")
                            worst = max(worst, dist_z(jbar))
                        if jumpers:
                            n_jump += 1
                        if d > L:
                            n_excess += 1
                            require(worst >= d - L, "F2: imbalance below clearance excess d - L")
                        if all(prof[v][0].denominator == 1 for v in V):
                            require(all(dist_z(v * t) >= d for v in V), "F3: integral means but t not lonely")
                            require(L >= d, "F3: integral means although L < d")
                            if jumpers:
                                n_balanced_jump += 1
                                if example is None:
                                    example = (V, q, p, a, m, word, str(t))
                        if m <= 2 * p:
                            require(not jumpers, "plateau alphabet has a jump")
    # F3 is strictly weaker than jump-freeness: a word whose jumps balance (integral mean index 1 on speed 3)
    bw, bV = [1, 1, 1, 3, 3, 3], [1, 3, 5]
    t, prof = profile(bw, bV, 4, 1)
    require(prof[3][2] == [0, 1, 1, 2, 1, 1] and all(prof[v][0].denominator == 1 for v in bV), "balanced-jump example")
    require(t == Fr(1, 2) and all(dist_z(v * t) >= Fr(1, 4) for v in bV), "balanced-jump example is not lonely")
    print(f"[PASS] Q1 mean-index law v*t = jbar_v + rbar_v, rbar in [d,1-d]: {n_words} periodic words on "
          f"{n_graphs} subshifts ({len(sets)} sets, alphabets 2, 2p, 2p+1, and 4 at p=1); {n_jump} words jump")
    print(f"       F1 dist(jbar_v,Z) >= d - ||vt|| and bad(t) inside J(e): all words; "
          f"F2 imbalance >= d - L(V): {n_excess} words above L")
    print(f"       F3 integral mean indices force a lonely time on every sampled word ({n_balanced_jump} of them jump); "
          f"explicit balanced jumper V={bV} (q,p,a,m)=(4,1,1,3) word={bw}: j_3 = {prof[3][2]}, t = {t}")


# ---------- Q2: threshold jumps are tight unit squares (Proposition G) ----------
WITNESSES = [(4, 1, [1, 3, 3, 3]), (9, 2, [6, 4, 5, 5, 2, 4, 5, 5]), (14, 3, [9, 6, 8, 8, 3, 6, 8, 8]),
             (13, 3, [9, 6, 7, 7, 3, 6, 7, 7]), (12, 3, [3, 9, 3, 3])]


def square_check(letters, V, q, p, a, m):
    """All speed-v unit squares at the start of a word of H+1 letters. Returns the number of jumps."""
    jumps = 0
    for v in V:
        s0, s1 = sum(letters[:v]), sum(letters[1:v + 1])
        j0, j1 = (s0 - p) // q, (s1 - p) // q
        kappa = j1 - j0
        if m <= 2 * p:
            require(kappa == 0, "jump below the threshold alphabet")
            continue
        require(kappa in (-1, 0, 1), "gap index moved by more than one")
        if kappa == 1:
            require((letters[0], letters[v]) == (a, a + 2 * p), "up-jump letters are not (min, max)")
            require((s0 - q * j0, s1 - q * j1) == (q - p, p), "up-jump residues are not (q-p, p)")
        if kappa == -1:
            require((letters[0], letters[v]) == (a + 2 * p, a), "down-jump letters are not (max, min)")
            require((s0 - q * j0, s1 - q * j1) == (p, q - p), "down-jump residues are not (p, q-p)")
        jumps += abs(kappa)
    return jumps


def q2():
    sets = [list(c) for c in combinations(range(1, 7), 2)] + [list(c) for c in combinations(range(1, 7), 3)]
    n_sq = n_jump = n_graphs = 0
    for V in sets:
        for q, p in LEVELS:
            for m in (2 * p, 2 * p + 1):
                if m > 5:
                    continue
                for a in range(q):
                    succ = essential_graph(V, q, p, a, m)
                    if not succ:
                        continue
                    n_graphs += 1
                    for u, outs in succ.items():
                        for x in outs:
                            for y in succ[x]:
                                n_jump += square_check(u + (x[-1], y[-1]), V, q, p, a, m)
                                n_sq += len(V)
    print(f"[PASS] Q2 jump squares on {n_graphs} subshifts ({len(sets)} sets): {n_sq} unit squares, "
          f"0 jumps at m=2p, {n_jump} jumps at m=2p+1, every one tight (letters (a,a+2p), residues (q-p,p))")
    V = [1, 3, 4, 7]
    L = exact_L(V)[0]
    rows = []
    for q, p, word in WITNESSES:
        d = Fr(p, q)
        a, m = min(word), 2 * p + 1
        require(max(word) - a == 2 * p, "witness does not use the full threshold alphabet")
        t, prof = profile(word, V, q, p)
        P = len(word)
        for n in range(P):
            square_check([word[(n + i) % P] for i in range(max(V) + 1)], V, q, p, a, m)
        J = [v for v in V if len(set(prof[v][2])) > 1]
        bad = [v for v in V if dist_z(v * t) < d]
        require(d > L and bad and set(bad) <= set(J), "witness: bad set must be nonempty and jump")
        require(all(dist_z(prof[v][0]) >= d - dist_z(v * t) for v in V), "witness: F1")
        rows.append(f"d={d}: t={t} J={J} bad={bad}")
    print("[PASS] Q2 {1,3,4,7} threshold witnesses, jump set J(e) and bad set of the rotation time: " + "; ".join(rows))


# ---------- Q3: component structure of the ternary flip cell (q = k+1 = 5, letters {1,2,3}) ----------
def karp(nodes, sub, weight, sign):
    """Exact extreme cycle mean of a strongly connected digraph: min for sign=+1, max for sign=-1."""
    idx = {u: i for i, u in enumerate(nodes)}
    n = len(nodes)
    D = [[None] * n for _ in range(n + 1)]
    D[0][0] = 0
    for k in range(1, n + 1):
        prev, cur = D[k - 1], D[k]
        for u in nodes:
            du = prev[idx[u]]
            if du is None:
                continue
            for x in sub[u]:
                c = du + sign * weight(u, x)
                if cur[idx[x]] is None or c < cur[idx[x]]:
                    cur[idx[x]] = c
    best = None
    for v in range(n):
        if D[n][v] is None:
            continue
        worst = max(Fr(D[n][v] - D[k][v], n - k) for k in range(n) if D[k][v] is not None)
        if best is None or worst < best:
            best = worst
    return sign * best


def blocks_of(word, K):
    P = len(word)
    return [tuple(word[(i + j) % P] for j in range(K)) for i in range(P)]


def flip_word(V, q):
    g = 1 << max(even_valuations(V))
    F = [(q * n + (1 if (n // g) % 2 == 0 else -1)) // 2 for n in range(2 * g + 1)]
    return [F[n + 1] - F[n] for n in range(2 * g)]


def reach(succ, sources):
    seen, stack = set(sources), list(sources)
    while stack:
        for x in succ[stack.pop()]:
            if x not in seen:
                seen.add(x)
                stack.append(x)
    return seen


def flip_cell(V):
    q, K = len(V) + 1, max(V) - 1
    fw = flip_word(V, q)
    a = min(fw)
    require(max(fw) - a == 2, "flip word is not ternary")
    succ = essential_graph(V, q, 1, a, 3)
    comp = scc_ids(succ)
    fcomp = {comp[b] for b in blocks_of(fw, K)}
    require(len(fcomp) == 1, "flip word leaves the essential graph or spans two components")
    fc = fcomp.pop()
    nodes = [u for u in succ if comp[u] == fc]
    sub = {u: [x for x in succ[u] if comp[x] == fc] for u in nodes}
    lo = karp(nodes, sub, lambda u, x: x[-1], 1) / q
    hi = karp(nodes, sub, lambda u, x: x[-1], -1) / q
    binaries = []
    for a2 in (a, a + 1):
        s2 = essential_graph(V, q, 1, a2, 2)
        if s2:
            w = periodic_word(s2)
            bl = blocks_of(w, K)
            require(all(b in succ for b in bl), "binary word missing from the ternary cell")
            fwd = bool(reach(succ, nodes) & set(bl))
            back = bool(reach(succ, bl) & set(nodes))
            binaries.append((w, Fr(sum(w), q * len(w)), {comp[b] for b in bl} == {fc}, fwd, back))
    return a, len(succ), len(nodes), lo, hi, binaries


def q3():
    out, ivs, sizes = {}, {}, {}
    for V in NAMED4:
        a, n_all, n_flip, lo, hi, binaries = flip_cell(V)
        require(a == 1 and lo <= Fr(1, 2) <= hi, "flip cell or rotation interval")
        out[tuple(V)] = binaries
        ivs[tuple(V)] = (lo, hi)
        sizes[tuple(V)] = (n_flip, n_all)
        desc = "; ".join(f"binary {w} t={t}: same component={same}, flip->binary path={fwd}, binary->flip path={back}"
                         for w, t, same, fwd, back in binaries) or "no binary word in this cell"
        print(f"       V={V} L={exact_L(V)[0]}: flip component {n_flip}/{n_all} states, rot t in [{lo},{hi}]; {desc}")
        require(all(lo <= t <= hi for _, t, same, _, _ in binaries if same), "shared component but time outside interval")
    table = {(1, 3, 4, 7): (77, 85, Fr(16, 45), Fr(23, 45)), (1, 3, 4, 5): (26, 31, Fr(9, 25), Fr(14, 25)),
             (1, 4, 5, 7): (202, 202, Fr(7, 25), Fr(23, 45)), (3, 4, 5, 7): (48, 48, Fr(9, 25), Fr(23, 45))}
    require(sizes == {V: row[:2] for V, row in table.items()}, "Step 5 table: component sizes")
    require(ivs == {V: row[2:] for V, row in table.items()}, "Step 5 table: rotation intervals")
    b = out[(1, 3, 4, 7)]
    require(len(b) == 2 and all(not same and not fwd and not back for _, _, same, fwd, back in b),
            "{1,3,4,7}: binary points should be dynamically isolated from the flip component")
    require([x[1] for x in b] == [Fr(1, 5), Fr(2, 5)], "{1,3,4,7}: binary times")
    require(ivs[(1, 3, 4, 7)][0] < Fr(2, 5) < ivs[(1, 3, 4, 7)][1], "{1,3,4,7}: 2/5 should lie inside the flip interval")
    c = out[(1, 3, 4, 5)]
    require(len(c) == 1 and not c[0][2] and not c[0][3] and not c[0][4], "{1,3,4,5}: binary component should be cut off")
    require(ivs[(1, 3, 4, 5)][0] < c[0][1] < ivs[(1, 3, 4, 5)][1], "{1,3,4,5}: binary time should lie inside the flip interval")
    require(len(out[(1, 4, 5, 7)]) >= 1 and out[(1, 4, 5, 7)][0][2], "{1,4,5,7}: binary word should share the flip component")
    require(c[0][1] == Fr(11, 25) and out[(1, 4, 5, 7)][0][1] == Fr(11, 35), "binary times of {1,3,4,5}, {1,4,5,7}")
    require(not out[(3, 4, 5, 7)], "{3,4,5,7}: the flip cell should hold no binary word")
    require(bool(essential_graph([3, 4, 5, 7], 5, 1, 0, 2)), "{3,4,5,7}: binary word should exist in cell a=0")
    # flip corollary F4 on the homogeneous class: t = 1/2, mean index v/2 - 1/2 on even speeds, jump set = evens
    n = 0
    for k in (3, 4, 5):
        for c in combinations(range(1, 11), k):
            V = list(c)
            ev = even_valuations(V)
            if len(ev) != 1:
                continue
            q = k + 1
            t, prof = profile(flip_word(V, q), V, q, 1)
            require(t == Fr(1, 2), "flip rotation time")
            for v in V:
                jbar, _, js, _ = prof[v]
                if v % 2 == 0:
                    require(jbar == Fr(v - 1, 2) and len(set(js)) == 2, "even speed: mean index v/2 - 1/2 with jumps")
                else:
                    require(jbar == (v - 1) // 2 and len(set(js)) == 1, "odd speed: constant index")
            n += 1
    print(f"[PASS] Q3 ternary flip cell at q=5 (4 sets above) and F4 on {n} homogeneous sets (k=3,4,5, speeds <= 10): "
          f"flip word has t=1/2, jump set = even speeds, mean index v/2-1/2")


# ---------- Q4: base-b linear deformation (Lemma H) ----------
def deformation_time(V, b):
    k = len(V)
    B = [v for v in V if v % b == 0]
    rest = [v for v in V if v % b]
    if not B:
        return Fr(1, b) if b <= k + 1 else None
    if b <= k and max(B) <= k * min(B) and (not rest or b * max(rest) <= (k + 1 - b) * min(B)):
        return Fr(1, b) + Fr(1, (k + 1) * min(B))
    return None


def q4():
    n_sets = n_times = n_empty = n_single = n_multi = 0
    for k, N in ((3, 16), (4, 14), (5, 13), (6, 12)):
        d = Fr(1, k + 1)
        for V in combinations(range(1, N + 1), k):
            if reduce(gcd, V) != 1:
                continue
            n_sets += 1
            best = 0  # 3: a base with no multiples (t = 1/b), 2: Lemma H with |B| = 1, 1: only with |B| >= 2
            for b in range(2, k + 2):
                t = deformation_time(V, b)
                if t is not None:
                    require(all(dist_z(v * t) >= d for v in V), f"Lemma H time not lonely V={V} b={b}")
                    nb = sum(1 for v in V if v % b == 0)
                    n_times += nb > 0
                    best = max(best, 3 if nb == 0 else 2 if nb == 1 else 1)
            n_empty += best == 3
            n_single += best == 2
            n_multi += best == 1
    print(f"[PASS] Q4 Lemma H: {n_times} deformation times t = 1/b + 1/((k+1) min B) all 1/(k+1)-lonely. Of {n_sets} "
          f"primitive k-sets (k=3..6): {n_empty} have a base b <= k+1 with no multiples (t = 1/b), {n_single} more are "
          f"reached with a singleton B, {n_multi} more only with |B| >= 2, {n_sets - n_empty - n_single - n_multi} by none")


# ---------- Q5: evasion theorem (Theorem I) ----------
def palette_bases(V):
    q = len(V) + 1
    return [b for b in range(2, q + 1) if b * (1 + sum(1 for v in V if v % b == 0)) <= q]


def flip_times(V, layered=False):
    """t0 = a/b meeting the flip hypothesis at clearance 1/q: B = multiples of b nonempty with one 2-adic valuation and
    every other speed at distance >= 2/q from Z. layered=True tests the (unclaimed) r_B-layer analogue instead."""
    q, out = len(V) + 1, []
    for b in range(1, max(V) + 1):
        B = [v for v in V if v % b == 0]
        if not B:
            continue
        r = len({val2(v) for v in B})
        if (r != 1 and not layered) or (layered and 2 ** r > q):
            continue
        rest = [v % b for v in V if v % b]
        for a in range(b):
            if gcd(a, b) == 1 and all(min(x * a % b, b - x * a % b) * q >= (2 ** r) * b for x in rest):
                out.append(Fr(a, b))
                break
    return out


def evades(V):
    q = len(V) + 1
    return (1 not in V and not palette_bases(V) and not flip_times(V)
            and 2 ** (len(even_valuations(V)) + 1) > q)


def q5():
    for k in range(3, 41):
        q = k + 1
        for name, V, t in (("U", list(range(2, k + 2)), Fr(1, k + 3)),
                           ("V*", list(range(2, k + 1)) + [2 * k + 2], Fr(3, 4 * q))):
            require(len(set(V)) == k and reduce(gcd, V) == 1 and 1 not in V, f"{name}_{k} shape")
            for b in range(2, q + 1):
                nb = sum(1 for v in V if v % b == 0)
                require(nb >= q // b and b * (1 + nb) > q, f"{name}_{k}: palette base {b} applies")
            require(not palette_bases(V), f"{name}_{k} palette")
            require(not flip_times(V), f"{name}_{k}: flip hypothesis holds somewhere")
            require(not flip_times(V, layered=True), f"{name}_{k}: layered analogue holds somewhere")
            require(2 ** (len(even_valuations(V)) + 1) > q, f"{name}_{k}: layered flip at 1/2 applies")
            require(evades(V), f"{name}_{k} should evade")
            require(min(dist_z(v * t) for v in V) > Fr(1, q), f"{name}_{k}: linear witness fails")
        require(all(sum(1 for v in range(2, k + 2) if v % b == 0) == q // b for b in range(2, q + 1)), "N_b(U_k)")
        require(min(dist_z(v * Fr(1, k + 3)) for v in range(2, k + 2)) == Fr(2, k + 3), "U_k clearance at 1/(k+3)")
        if k <= 12:
            require(exact_L(list(range(2, k + 2)))[0] == Fr(2, k + 3), "L(U_k) = 2/(k+3)")
    print("[PASS] Q5 U_k = {2..k+1} and V*_k = {2..k} u {2k+2}, 3 <= k <= 40: 1 absent, no palette base, no flip time a/b "
          "(plain or layered analogue), 2^(r+1) > k+1; yet both are strictly lonely (U_k at 1/(k+3) with clearance "
          "2/(k+3) = L(U_k) for k <= 12)")
    for k in range(3, 10):
        ev = [c for c in combinations(range(1, k + 2), k) if not palette_bases(c)]
        require(ev == [tuple(range(2, k + 2))], "palette evaders inside [k+1]")
    n_ev = n_all = 0
    firsts = {}
    for k, N in ((3, 16), (4, 14), (5, 13), (6, 14)):
        q = k + 1
        for V in combinations(range(1, N + 1), k):
            if reduce(gcd, V) != 1:
                continue
            n_all += 1
            if not evades(V):
                continue
            n_ev += 1
            firsts.setdefault(k, V)
            require(all(sum(1 for v in V if v % b == 0) >= q // b for b in range(2, q + 1)), "(ii) divisor profile")
            for b in range(2, q // 2 + 1):
                require(len({val2(v) for v in V if v % b == 0}) >= 2, "(iii) two valuations on multiples of b")
            require(sum(1 for v in V if v % 2 == 0) >= q // 2, "at least floor((k+1)/2) even speeds")
            require(exact_L(list(V))[0] >= Fr(1, q), "an evader in the census fails LRC")
    print(f"[PASS] Q5 census: U_k is the only palette-evading k-subset of [k+1] (k=3..9); "
          f"{n_ev} of {n_all} primitive k-sets (k=3..6) evade greedy, palette and both flips, first ones {firsts}; "
          f"each satisfies (ii),(iii) and still has L >= 1/(k+1)")


def main():
    q1()
    q2()
    q3()
    q4()
    q5()
    print("ALL PHASE 3 CHECKS PASSED")


if __name__ == "__main__":
    main()
