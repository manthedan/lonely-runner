#!/usr/bin/env python3
"""Wave 26A exact replay: Motzkin density mu_ind(V)=1/chi_f(G(Z,V)) vs 1/chi_c vs L(V), and B-balanced V-free words.

Exact int/Fraction only. Run: python3 -OB verify.py   (imports ../native/oracle.py unmodified)
"""
import json
import pathlib
import re
import sys
from fractions import Fraction as Fr
from functools import reduce
from itertools import combinations
from math import gcd

HERE = pathlib.Path(__file__).resolve().parent
NATIVE = HERE.parent / "native"
sys.path.insert(0, str(NATIVE))
import oracle  # noqa: E402

HALF, QUARTER, THIRD = Fr(1, 2), Fr(1, 4), Fr(1, 3)


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def L(V):
    return oracle.exact_L(V)[0]


def dist(x):
    return oracle.dist_to_int(Fr(x))


# ---------- N1: V-free de Bruijn graph, exact mu_ind ----------

def graph(V):
    """States = V-free words of the last H=max V positions; edge weight = appended bit."""
    V = sorted(V)
    H = V[-1]
    mask = (1 << H) - 1
    vm = 0
    for v in V:
        vm |= 1 << (v - 1)
    idx, order, edges, i = {0: 0}, [0], [], 0
    while i < len(order):
        s = order[i]
        i += 1
        for x in (0, 1):
            if x and (s & vm):
                continue
            t = ((s << 1) | x) & mask
            if t not in idx:
                idx[t] = len(order)
                order.append(t)
            edges.append((idx[s], idx[t], x))
    return len(order), edges


def mu_ind(V):
    """Max cycle mean by max-plus power iteration: x_k - x_{k-c} = const  =>  mu = const/c exactly."""
    n, edges = graph(V)
    H = max(V)
    hist = [[0] * n]
    for k in range(1, 100000):
        x = hist[-1]
        y = [-1] * n
        for a, b, w in edges:
            c = x[a] + w
            if c > y[b]:
                y[b] = c
        hist.append(y)
        for c in range(1, min(k, 4 * H + 40) + 1):
            z = hist[k - c]
            d0 = y[0] - z[0]
            if all(y[i] - z[i] == d0 for i in range(n)):
                return Fr(d0, c)
    raise ValueError("no periodic regime")


def certify_upper(V, lam):
    """Independent certificate: potential h with h[a] + q*w - p <= h[b] on every edge => every cycle mean <= p/q."""
    n, edges = graph(V)
    p, q = lam.numerator, lam.denominator
    h = [0] * n
    for _ in range(n + 2):
        changed = False
        for a, b, w in edges:
            c = h[a] + q * w - p
            if c > h[b]:
                h[b] = c
                changed = True
        if not changed:
            break
    return all(h[a] + q * w - p <= h[b] for a, b, w in edges)


def bad_residues(V, n):
    return {v % n for v in V} | {(-v) % n for v in V}


def is_free(S, n, V):
    """S + nZ is V-free."""
    bad = bad_residues(V, n)
    return 0 not in bad and all((a - b) % n not in bad for a in S for b in S if a != b)


def imbalance(S, n):
    """Balance defect of the n-periodic word 1_S: max over lengths of (max window sum - min window sum)."""
    w = [1 if i in S else 0 for i in range(n)] * 2
    pre = [0]
    for b in w:
        pre.append(pre[-1] + b)
    worst = 0
    for ell in range(1, n):
        sums = [pre[i + ell] - pre[i] for i in range(n)]
        worst = max(worst, max(sums) - min(sums))
    return worst


def free_sets(n, V):
    """All nonempty S subset Z_n with S + nZ V-free."""
    bad = bad_residues(V, n)
    if 0 in bad:
        return
    stack = [((), 0)]
    while stack:
        S, start = stack.pop()
        if S:
            yield S
        for x in range(start, n):
            if all((x - s) % n not in bad for s in S):
                stack.append((S + (x,), x + 1))


def exact_gap(V, S, n, mu, Lval):
    """mu_ind(V) = mu by explicit periodic set + potential certificate + engine; L(V) = Lval by the oracle."""
    check(is_free(S, n, V) and Fr(len(set(S)), n) == mu, f"witness {V}")
    check(certify_upper(V, mu), f"upper certificate {V}")
    check(mu_ind(V) == mu, f"engine {V}")
    check(L(V) == Lval, f"L {V}")


# ---------- Q1: exhaustive boxes ----------

def box(N, sizes):
    for k in sizes:
        for V in combinations(range(1, N + 1), k):
            if reduce(gcd, V) == 1:
                yield V


def q1_boxes():
    gaps = {}
    for V in list(box(10, (1, 2, 3, 4, 5))) + list(box(13, (3,))) + list(box(12, (4,))):
        if V in gaps:
            continue
        m, l = mu_ind(V), L(V)
        check(l <= m <= HALF, f"sandwich {V}")
        gaps[V] = (m, l)
    strict = {V: ml for V, ml in gaps.items() if ml[0] > ml[1]}
    check(all(len(V) >= 4 for V in strict), "no gap with |V|<=3 in the boxes")
    above = sorted(V for V, (m, l) in strict.items() if m > QUARTER)
    check(all(max(V) >= 9 for V in above), "no gap above 1/4 with max V <= 8")
    check([V for V in above if max(V) == 9] == [(2, 6, 7, 8, 9), (2, 6, 7, 9), (3, 5, 8, 9)], "max V = 9 gaps")
    four = sorted(V for V in above if len(V) == 4)
    check(four == [(1, 3, 4, 12), (1, 3, 11, 12), (2, 6, 7, 9), (2, 6, 9, 11), (3, 5, 8, 9)], f"4-set gaps {four}")
    check([V for V in four if strict[V][1] > QUARTER] == [(1, 3, 11, 12)], "gap with L>1/4")
    check(max(m for m, _ in strict.values()) == Fr(4, 15), "largest gap density in the boxes")
    return len(gaps), len(strict)


def q1_headlines():
    # chi_f = 15/4 < 4 = chi_c = 1/L : separation right across 1/4 (L = 1/4 forces chi_c = 4 by THM_W15B).
    exact_gap((2, 6, 7, 9), (0, 1, 4, 5), 15, Fr(4, 15), QUARTER)
    exact_gap((1, 3, 4, 12), (0, 2, 7, 9), 15, Fr(4, 15), QUARTER)
    # L > 1/4, so 1/chi_c = L by THM_W15B, and still mu_ind > L.
    exact_gap((1, 3, 11, 12), (0, 2, 7, 9), 15, Fr(4, 15), Fr(6, 23))
    exact_gap((3, 5, 15, 16), (0, 1, 2, 8, 10, 12, 14, 20, 21, 22), 31, Fr(10, 31), Fr(6, 19))
    # gap AT density 1/3: chi_f = 3 < 24/7 = chi_c.
    V = (7, 11, 12, 13, 17)
    exact_gap(V, (0, 1, 2, 4, 5, 6, 10, 20), 24, THIRD, Fr(7, 24))
    S = set(V)
    check(all(2 * a not in S and a + b not in S for a in V for b in V), "triangle-free")
    check(not certify_upper(V, THIRD - Fr(1, 1000)), "certificate is tight")
    exact_gap((1, 5, 12, 19), (3, 6, 10, 13, 17, 19, 21, 23), 24, THIRD, Fr(3, 10))
    # gap strictly ABOVE 1/3: chi_f = 41/14 < 3 < 25/8 = chi_c.
    V = (4, 7, 20, 21)
    exact_gap(V, (0, 1, 2, 3, 11, 14, 16, 17, 19, 25, 27, 28, 30, 33), 41, Fr(14, 41), Fr(8, 25))
    check(Fr(8, 25) < THIRD < Fr(14, 41), "straddles 1/3")


def q1_table():
    """Requested sets: (L, mu_ind). 1/chi_c = L when L > 1/4; chi_c = 4 when L = 1/4 or omega = chi = 4."""
    table = {
        (1, 3, 4, 7): (Fr(1, 5), QUARTER), (1, 2, 4, 7): (THIRD, THIRD), (1, 2, 5, 7): (THIRD, THIRD),
        (2, 3, 6, 8, 10): (Fr(2, 9), QUARTER), (1, 2, 3, 4): (Fr(1, 5), Fr(1, 5)),
        (1, 3, 4, 5): (Fr(2, 9), QUARTER), (2, 3, 4, 6): (QUARTER, QUARTER),
    }
    for V, (l, m) in table.items():
        check(L(V) == l and mu_ind(V) == m and certify_upper(V, m), f"table {V}")
    # chi = 4 by an explicit periodic 4-colouring, so chi_c = 4 = 1/mu_ind although L < 1/4.
    for V, n, col in [((1, 3, 4, 7), 8, [0, 1, 0, 1, 2, 3, 2, 3]), ((1, 3, 4, 5), 8, [0, 1, 0, 1, 2, 3, 2, 3]),
                      ((2, 3, 6, 8, 10), 16, [0, 0, 1, 1, 2, 0, 3, 1, 2, 2, 3, 3, 0, 2, 1, 3])]:
        for c in range(4):
            check(is_free([i for i in range(n) if col[i] == c], n, V), f"colouring {V}")
    W3 = [v for v in range(1, 65) if v % 2 or v % 8 == 4]
    check(L(W3) == Fr(1, 8), "L(W_3)")
    check(all(abs(a - b) in W3 for a in (0, 1, 4, 5) for b in (0, 1, 4, 5) if a != b), "K4 in W_3")
    for c in range(4):
        check(is_free([i for i in range(8) if 2 * (i // 4) + i % 2 == c], 8, W3), "W_3 colouring")


# ---------- Q2: balanced words ----------

def diag(V):
    """D(V) = max{d in (0,1/2] : ||v d|| >= d for all v in V}; maximum is a right endpoint (j+1)/(v+1) or 1/2."""
    cands = {HALF} | {Fr(j + 1, v + 1) for v in V for j in range(v)}
    return max(d for d in cands if d <= HALF and all(dist(v * d) >= d for v in V))


def q2_diagonal():
    for V in [(2, 3), (1, 3, 4), (1, 3, 4, 7), (2, 3, 4, 6), (3, 4, 5, 6, 7), (2, 6, 7, 9), (1, 5), (3, 7)]:
        best = Fr(0)
        for n in range(1, 15):
            for S in free_sets(n, V):
                if imbalance(set(S), n) <= 1:
                    d = Fr(len(S), n)
                    check(all(dist(v * d) >= d for v in V), f"balanced => diagonal {V} {S} {n}")
                    best = max(best, d)
            for p in range(1, n // 2 + 1):
                d = Fr(p, n)
                if all(dist(v * d) >= d for v in V):
                    M = {i for i in range(n) if (i * p) % n < p}
                    check(is_free(M, n, V) and imbalance(M, n) <= 1, f"diagonal => balanced {V} {p}/{n}")
        D = diag(V)
        check(D.denominator > 14 or best == D, f"periodic brute force {V}")
        check(D <= L(V), "D <= L")
    vals = {(2, 3): (QUARTER, Fr(2, 5)), (1, 3, 4): (Fr(1, 5), Fr(2, 7)), (3, 4, 5, 6, 7): (Fr(1, 8), Fr(3, 10)),
            (1, 3, 4, 5): (Fr(1, 6), Fr(2, 9)), (3, 5, 15, 16): (Fr(1, 6), Fr(6, 19))}
    for V, (D, l) in vals.items():
        check(diag(V) == D and L(V) == l and D < l, f"strict D<L {V}")
    # L(V) = sup_u D(uV): attained by an explicit dilation here ...
    for V, u in [((2, 3), 2), ((1, 3, 4), 2), ((3, 4, 5, 6, 7), 3), ((1, 3, 4, 5), 2), ((3, 5, 15, 16), 6)]:
        check(diag([u * v for v in V]) == L(V), f"dilated diagonal {V}")
    # ... but not attained on EX_TWOGRID_ZERO: the only times with min ||vt|| >= 1/4 are 1/8 and 7/8.
    V = (2, 3, 4, 6)
    ok = lambda t: all(dist(v * t) >= QUARTER for v in V)  # noqa: E731
    check([Fr(j, 48) for j in range(48) if ok(Fr(j, 48))] == [Fr(1, 8), Fr(7, 8)], "grid maximisers")
    check(not any(ok(Fr(2 * j + 1, 96)) for j in range(48)), "no interval of maximisers")
    ds = [diag([u * v for v in V]) for u in range(1, 81)]
    check(all(d < QUARTER for d in ds), "sup not attained")
    check(all(ds[4 * m - 1] == Fr(2 * m, 8 * m + 1) for m in range(3, 21)), "D(4mV) = 2m/(8m+1) -> 1/4")


def q2_staircase():
    # B = 2 already exceeds L on EX_COPRIME_1347.
    V = (1, 3, 4, 7)
    check(is_free({0, 2}, 8, V) and imbalance({0, 2}, 8) == 2 and L(V) == Fr(1, 5), "2-balanced beats L")
    # V_{p,q} = [p, q-p]: mu^(B) = B/(B+q-p) for 1 <= B <= p, and L = mu_ind = p/q.
    for p, q, N in [(2, 5, 14), (2, 6, 14), (3, 10, 20), (3, 7, 16), (1, 4, 12)]:
        V = tuple(range(p, q - p + 1))
        check(q >= max(2 * p, 3 * p - 2), "range")
        check(L(V) == Fr(p, q) == mu_ind(V) and certify_upper(V, Fr(p, q)), f"L=mu {V}")
        best = {}
        for n in range(1, N + 1):
            for S in free_sets(n, V):
                B = imbalance(set(S), n)
                best[B] = max(best.get(B, Fr(0)), Fr(len(S), n))
        for B in range(1, p + 1):
            got = max(d for b, d in best.items() if b <= B)
            check(got == Fr(B, B + q - p), f"staircase {V} B={B} {got}")
            block = set(range(B))
            check(is_free(block, B + q - p, V) and imbalance(block, B + q - p) <= B, "block word")
        check(diag(V) == Fr(1, 1 + q - p), "B=1 is the diagonal")
        check(imbalance(set(range(p)), q) == p, "Bohr set at the lonely time has defect p")


# ---------- delta schema ----------

def schema():
    statuses = {"theorem": {"PROVED_UNAUDITED"}, "barrier": {"PROVED_UNAUDITED"},
                "falsified": {"FALSIFIED"}, "open_bridge": {"OPEN"}}
    native = {json.loads(x)["id"] for x in (NATIVE / "claims.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()}
    pat = re.compile(r"^\s*- id:\s*(\S+)\s*$", re.M)
    native_obj = set(pat.findall((NATIVE / "objects.yaml").read_text(encoding="utf-8")))
    delta_obj = pat.findall((HERE / "delta_objects.yaml").read_text(encoding="utf-8"))
    check(len(delta_obj) == len(set(delta_obj)) and not set(delta_obj) & (native_obj | native), "object id collision")
    cards = [json.loads(x) for x in (HERE / "delta_claims.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    ids = [c["id"] for c in cards]
    check(len(ids) == len(set(ids)) and not set(ids) & (native | native_obj | set(delta_obj)), "claim id collision")
    for c in cards:
        check(set(c) == {"id", "kind", "status", "hypotheses", "conclusion", "depends_on", "killed_by", "source"}, c["id"])
        check(c["status"] in statuses[c["kind"]], c["id"])
        check(all(isinstance(c[f], str) and c[f].strip() for f in ("hypotheses", "conclusion", "source")), c["id"])
        check(all(d in native or d in ids for d in c["depends_on"]), f"dangling dep {c['id']}")
        check(all(k in native_obj or k in delta_obj or k in native or k in ids for k in c["killed_by"]), c["id"])
    return len(cards), len(delta_obj)


def main():
    nsets, ngaps = q1_boxes()
    q1_headlines()
    q1_table()
    q2_diagonal()
    q2_staircase()
    ncards, nobj = schema()
    print(f"Wave 26A OK: {nsets} box sets ({ngaps} with mu_ind > L), 7 headline gaps, "
          f"diagonal + staircase checks, {ncards} claim cards, {nobj} object cards")


if __name__ == "__main__":
    main()
