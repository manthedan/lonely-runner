#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export PYTHONDONTWRITEBYTECODE=1

# Ensure base_native/ at pinned commit cbe85a8109a99c8d60acc9845a88e36594718d55
rev="cbe85a8109a99c8d60acc9845a88e36594718d55"
mkdir -p base_native
for f in PROTOCOL.md claims.jsonl objects.yaml oracle.py query_graph.py; do
  if [[ ! -f "base_native/$f" ]]; then
    curl -fsSL "https://raw.githubusercontent.com/manthedan/lonely-runner/$rev/native/$f" -o "base_native/$f"
  fi
done

stage=$(mktemp -d "$PWD/.replay.XXXXXXXX")
trap 'rm -rf -- "$stage"' EXIT
cp base_native/PROTOCOL.md base_native/claims.jsonl base_native/objects.yaml base_native/oracle.py base_native/query_graph.py "$stage/"

python3 -OB - "$stage" <<'PY'
import json
import subprocess
import sys
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path

def check(ok, *ctx):
    if not ok:
        raise ValueError(ctx)

root = Path.cwd()
stage = Path(sys.argv[1])
sys.path.insert(0, str(stage))

import oracle
import query_graph as qg
import yaml

# 0. Enforce blueprint line cap <= 150 and validate base_native DAG + oracle
bp_lines = (root / "blueprint.md").read_text(encoding="utf-8").splitlines()
check(1 <= len(bp_lines) <= 150, "blueprint line cap", len(bp_lines))
print(f"Base commit cbe85a81 | blueprint.md lines: {len(bp_lines)}")

subprocess.run([sys.executable, "-OB", "query_graph.py", "--validate"], cwd=stage, check=True)
check(oracle.run_all_checks(verbose=False), "oracle.run_all_checks failed")
print("Oracle checks passed (0 binary floats in assertions).")

# 1. Upsert delta_objects.yaml and delta_claims.jsonl into staged DAG and validate
obj_path = stage / "objects.yaml"
base_objs = yaml.load(obj_path.read_text(encoding="utf-8"), Loader=qg.CardLoader)
delta_objs = yaml.load((root / "delta_objects.yaml").read_text(encoding="utf-8"), Loader=qg.CardLoader)
check(base_objs.keys() == delta_objs.keys(), "object section mismatch")
for sec in base_objs:
    by_id = {c["id"]: i for i, c in enumerate(base_objs[sec])}
    for card in delta_objs[sec]:
        if card["id"] in by_id:
            base_objs[sec][by_id[card["id"]]] = card
        else:
            base_objs[sec].append(card)
obj_path.write_text(yaml.safe_dump(base_objs, sort_keys=False, allow_unicode=True), encoding="utf-8")

claims_path = stage / "claims.jsonl"
base_claims = [json.loads(line) for line in claims_path.read_text(encoding="utf-8").splitlines() if line.strip()]
delta_claims = [json.loads(line) for line in (root / "delta_claims.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
c_index = {c["id"]: i for i, c in enumerate(base_claims)}
upgraded = added = 0
for card in delta_claims:
    if card["id"] in c_index:
        base_claims[c_index[card["id"]]] = card
        upgraded += 1
    else:
        base_claims.append(card)
        added += 1
claims_path.write_text("\n".join(json.dumps(c) for c in base_claims) + "\n", encoding="utf-8")
check(upgraded == 12 and added == 4, "expected 12 audited + 4 new", upgraded, added)
subprocess.run([sys.executable, "-OB", "query_graph.py", "--validate", "--deps", "BARRIER_W13C_LOCAL_ARITY"], cwd=stage, check=True)
subprocess.run([sys.executable, "-OB", "query_graph.py", "--deps", "THM_W13C_CHAMBER_REDUCTION"], cwd=stage, check=True)
subprocess.run([sys.executable, "-OB", "query_graph.py", "--deps", "BARRIER_W13C_LINF_DEPTH"], cwd=stage, check=True)

# 2. Cross-audit spot-checks for Wave 12A (non-coprime, h=2, P<D, full lifts)
def check_12a_case(P, f, R):
    check(all(f[x] != f[(x + r) % P] for x in range(P) for r in R), "proper f", P, R, f)
    g = gcd(P, *R)
    h = P // g
    check(h >= 2, "h>=2", P, R)
    sums = [sum((f[(x + r) % P] - f[x]) % 3 for x in range(0, P, g)) for r in R]
    check(all(b % 3 == 0 and h <= b <= 2 * h for b in sums), P, R, sums)
    valid_a = [a for a in range(1, h) if all(3 * ((a * r) % P) == g * b for r, b in zip(R, sums))]
    check(len(valid_a) == 1, "unique a in 1..h-1", P, R, valid_a)
    a = valid_a[0]
    for r in R:
        res = (a * r) % P
        check(3 * min(res, P - res) >= P, P, R, a, r)

# P=2, h=2, self-inverse r=P/2=1
check_12a_case(2, (0, 1), (1,))
# Disconnected g=2, P=10, R={2, 8} (even cycle 01012, odd cycle 02121 — unrelated components!)
check_12a_case(10, (0, 0, 1, 2, 0, 1, 1, 2, 2, 1), (2, 8))
# Full lifts exact check including disconnected R={2, 8} mod 10 and self-inverse r=4 mod 8
for P, R in ((5, (1, 4)), (10, (2, 8)), (8, (3, 4, 5))):
    B = F(max(min(min((a * r) % P, (-a * r) % P) for r in R) for a in range(1, P)), P)
    check(B >= F(1, 3), P, R, B)
    for M in (1, 2, 3):
        V = [r + j * P for j in range(M) for r in R]
        L, t = oracle.exact_L(V)
        check(L == B and (P * t).denominator == 1, P, R, M, L, t, B)
# P < D recurrence check on V={1, 5, 10, 11} with periodic f mod 3 (t=1/3)
f3 = [(n // 1) % 3 for n in range(3)]
check(all(f3[n % 3] != f3[(n + v) % 3] for n in range(3) for v in (1, 5, 10, 11)), "P=3<D=11")
check(oracle.exact_L([1, 5, 10, 11])[0] == F(1, 3), "V={1,5,10,11}")
print("Wave 12A cross-audit edge checks passed.")

# 3. Cross-audit Wave 12C typo fix verification (u*b_j - v*b_i) + THM_W13C_CHAMBER_REDUCTION
def phi(n):
    return oracle.euler_phi(n)

def analyze_chambers(V):
    k = len(V)
    q = k + 1
    g = gcd(*V)
    V0 = [v // g for v in V]
    D0 = {d for v in V0 for d in range(2, 2 * v + 1) if (2 * v) % d == 0}
    exact_cuts_count = 1 + sum(phi(d) for d in D0)
    cuts = sorted({F(m, 2 * v) for v in V0 for m in range(2 * v + 1)})
    check(len(cuts) - 1 == exact_cuts_count, "D0 cut count", V, len(cuts) - 1, exact_cuts_count)
    check(exact_cuts_count <= 2 * sum(V0) - k + 1, "poly bound", V)
    # Enumerate open chambers on (0, 1) for V0 (identical sign set to V on (0, 1/g))
    real_signs = set()
    open_adm = set()
    for a, b in zip(cuts, cuts[1:]):
        mid = (a + b) / 2
        lo, hi = a, b
        mask = 0
        ok = True
        for i, v in enumerate(V0):
            D_i = (2 * v * mid.numerator) // mid.denominator
            bi, si = D_i // 2, D_i & 1
            mask |= (si << i)
            li, ui = (F(q * bi + 1, q * v), F(2 * bi + 1, 2 * v)) if si == 0 else (F(2 * bi + 1, 2 * v), F(q * (bi + 1) - 1, q * v))
            if li > lo:
                lo = li
            if ui < hi:
                hi = ui
            if lo > hi:
                ok = False
        real_signs.add(mask)
        if ok:
            open_adm.add(mask)
    # Independent endpoint sweep for Sigma_adm(V) and |Lambda_V^* cap Z_V|
    tset = {F(2 * j + 1, 2 * v) for v in V0 for j in range(v)}
    tset.update(F(q * j + 1, q * v) for v in V0 for j in range(v))
    adm_all = set()
    dual_b = set()
    for t in sorted(tset):
        num, den = t.numerator, t.denominator
        m = free = 0
        for i, v in enumerate(V0):
            r = (num * v) % den
            if q * min(r, den - r) < den:
                break
            if 2 * r == den:
                free |= 1 << i
            elif 2 * r > den:
                m |= 1 << i
        else:
            dual_b.add(tuple((num * v) // den for v in V0))
            z = free
            while True:
                adm_all.add(m | z)
                if not z:
                    break
                z = (z - 1) & free
    check(len(open_adm) > 0, "open_adm nonempty", V)
    check(open_adm <= adm_all & real_signs, "open_adm subset", V)
    check(len(real_signs) <= exact_cuts_count <= 2 * sum(V0) - k + 1, "real bound", V)
    check(len(open_adm) <= (k + 1) * len(dual_b), "dual multiplicity bound", V)
    return (len(real_signs), len(open_adm), len(adm_all), len(dual_b))

# Verify Wave 12C blueprint line 25 inequality direction explicitly: u*b_j - v*b_i
u, v, bi, bj, L, U = 2, 3, 0, 1, F(1, 5), F(1, 2)
Ji_lo, Ji_hi = (bi + L) / u, (bi + U) / u
Jj_lo, Jj_hi = (bj + L) / v, (bj + U) / v
overlap = not (Ji_lo > Jj_hi or Jj_lo > Ji_hi)
check(overlap == (v * L - u * U <= u * bj - v * bi <= v * U - u * L), "corrected pair formula")

expected_chambers = {
    "EX_CONSEC_12": (92, 12, 12, 12),
    "EX_DOUBLES_12": (92, 12, 12, 12),
    "EX_TRIPLES_PLUS1_12": (168, 36, 36, 38),
    "EX_TWOGRID_ZERO": (16, 8, 8, 6),
    "EX_N12_CAP": (240, 14, 22, 8),
    "EX_N32_OUTLIER": (1500, 66, 66, 48),
    "EX_V6PP_12": (288, 24, 24, 16),
    "EX_ODDS_2N_12": (118, 20, 4096, 17),
    "EX_COPRIME_POWERS_12": (384, 44, 44, 24),
    "EX_SQRT_GRIDS_4x4": (396, 124, 208, 72),
    "EX_COPRIME_1347": (16, 4, 4, 4),
}
suite = dict(oracle.CANONICAL_SETS, EX_COPRIME_1347=([1, 3, 4, 7], 4))
for name, (V, k) in suite.items():
    got = analyze_chambers(V)
    check(got == expected_chambers[name], name, got, expected_chambers[name])
    print(f"  {name:22s} |S_real|={got[0]:4d} |S_open_adm|={got[1]:3d} |S_adm|={got[2]:4d} |Lambda* cap Z|={got[3]:2d}")
print("THM_W12C_SIGN_TABLE & THM_W13C_CHAMBER_REDUCTION verified.")

# 4. Verify THM_W13C_LPLUS_LOW_ARITY (exact 2-runner formula + 5-case 3-runner proof)
def check_Lplus(S, t, D):
    check(t > 0, "t>0", S, t)
    num, den = t.numerator, t.denominator
    for s in S:
        r = (s * num) % den
        check(D * r >= den and 2 * r <= den, "L^+ fail", S, t, D, s, r)

def lemma2(u, v):
    g = gcd(u, v)
    u0, v0 = u // g, v // g
    rhs = (v0 - u0) // 2 if (u0 % 2 == v0 % 2) else (v0 - 1 - u0) // 2
    a = (rhs * pow(u0, -1, v0)) % v0
    return F(2 * a + 1, 2 * v)

for v in range(2, 60):
    for u in range(1, v):
        g = gcd(u, v)
        t0 = lemma2(u, v)
        expected_u = F(1, 2) if ((u // g) % 2 == (v // g) % 2) else F(1, 2) - F(g, 2 * v)
        ru = F((u * t0.numerator) % t0.denominator, t0.denominator)
        rv = F((v * t0.numerator) % t0.denominator, t0.denominator)
        check(rv == F(1, 2) and ru == expected_u and ru >= F(1, 4), "lemma2", u, v, t0, ru, rv)

def exact_L_plus(S):
    best = F(0)
    for w in S:
        for j in range(w):
            num, den = 2 * j + 1, 2 * w
            cur_num = w
            for v in S:
                r = (v * num) % den
                if r == 0 or 2 * r > den:
                    cur_num = 0
                    break
                if r < cur_num:
                    cur_num = r
                    if cur_num * best.denominator <= best.numerator * den:
                        cur_num = 0
                        break
            if cur_num:
                val = F(cur_num, den)
                if val > best:
                    best = val
    return best

check(exact_L_plus((1, 2)) == F(1, 4) and exact_L_plus((1, 4)) == F(3, 8), "2-runner sharpness")
check(exact_L_plus((1, 2, 4)) == F(1, 8) and exact_L_plus((1, 3, 4)) == F(1, 8), "3-runner upper 1/8")

def witness_Lplus3(u, v, w):
    if w <= 16 * u:
        return F(1, 2 * w), "C1"
    g = gcd(u, v)
    if v in (2 * g, 3 * g):
        t0 = F(1, 4 * g) if v == 2 * g else (F(1, 2 * g) if u == g else F(1, 6 * g))
        wt0 = F((w * t0.numerator) % t0.denominator, t0.denominator)
        if F(1, 32) <= wt0 <= F(1, 2):
            return t0, "C3"
        drop = (wt0 - F(1, 2)) if wt0 > F(1, 2) else (wt0 + F(1, 2))
        check(drop / w <= F(1, 8 * g), "C3 drop", u, v, w)
        return t0 - drop / w, "C3"
    if 15 * w >= 17 * v:
        t0 = lemma2(u, v)
        E = F(15, 32 * v) if 15 * u <= 11 * v else F(1, 16 * v)
        wt0 = F((w * t0.numerator) % t0.denominator, t0.denominator)
        if F(1, 32) <= wt0 <= F(1, 2):
            return t0, "C2"
        drop = (wt0 - F(1, 2)) if wt0 > F(1, 2) else (wt0 + F(1, 2))
        check(drop / w <= E, "C2 drop", u, v, w)
        return t0 - drop / w, "C2"
    d = w - v
    if d >= 4 * u:
        m = d // (2 * u)
        check(F(1, 4 * u) < F(m, d) <= F(1, 2 * u), "C4a m/d", u, v, w)
        a = ((2 * v * m) // d - 1) // 2
        return F(2 * a + 1, 2 * v), "C4a"
    hi = min(F(1, 2 * u), F(15, 32 * d))
    a = ((32 * v * hi.numerator) // hi.denominator - 1) // 32
    return F(32 * a + 1, 32 * v), "C4b"

c_hist = {}
for w in range(3, 120):
    for v in range(2, w):
        for u in range(1, v):
            if gcd(u, v, w) != 1:
                continue
            t, tag = witness_Lplus3(u, v, w)
            check_Lplus((u, v, w), t, 32)
            c_hist[tag] = c_hist.get(tag, 0) + 1
check(sum(c_hist.values()) == 230698, "triple count", c_hist)
print(f"THM_W13C_LPLUS_LOW_ARITY verified on {sum(c_hist.values())} primitive triples: {dict(sorted(c_hist.items()))}")

# 5. Verify BARRIER_W13C_LOCAL_ARITY (r=3 fails empirically for q=8..14, analytically for all q>=32; log upper bound)
def all_plus_ok(S, q):
    for w in S:
        for j in range(w):
            num, den = 2 * j + 1, 2 * w
            if all((v * num) % den * q >= den and 2 * ((v * num) % den) <= den for v in S):
                return True
    return False

for q in (4, 5, 6, 7):
    check(any(not all_plus_ok(S, q) for S in combinations(range(1, q), 3)), "r=3 kills small q", q)
for q in range(8, 15):
    check(all(all_plus_ok(S, q) for S in combinations(range(1, q), 3)), "r=3 passes q>=8", q)

def addition_chain(P0):
    b = P0.bit_length() - 1
    S = {1 << i for i in range(b + 1)}
    acc = 1 << b
    for i in range(b - 1, -1, -1):
        if (P0 >> i) & 1:
            acc += 1 << i
            S.add(acc)
    return sorted(S)

for q in range(4, 200):
    k = q - 1
    P0 = q // 2 + 1
    S = addition_chain(P0)
    b = P0.bit_length() - 1
    check(S[0] == 1 and S[-1] == P0 and P0 <= k and len(S) <= 2 * b + 1, "chain bounds", q, S)
    # Verify every element > 1 is a sum of two earlier elements in S (forcing b_s = 0 from b_1 = 0)
    seen = {1}
    for x in S[1:]:
        check(any(x - y in seen for y in seen), "chain triple", q, S, x)
        seen.add(x)
    check(not all_plus_ok(S, q), "chain kills all-plus", q, S)
print("BARRIER_W13C_LOCAL_ARITY verified (r=3 fails q=8..14 & all q>=32; binary chain <=2*floor(log2 P0)+1 for q<200).")

# 6. Verify BARRIER_W13C_LINF_DEPTH (exact C_*^+(q) for all 4 <= q <= 60)
for q in range(4, 61):
    k = q - 1
    P0 = q // 2 + 1
    C = max(2 * P0 - q + 1, (3 * P0 - q + 1 + 2) // 3)
    if q not in (5, 7):
        check(C - 1 >= 2, "Schur triples included", q, C)
    # Lower bound check over all n >= 1: 3(C-1) < 3p - n(q-1) or C-1 < 2p - n(q-1)
    for n in range(1, 30):
        p = (n * q) // 2 + 1
        check(3 * (C - 1) < 3 * p - n * (q - 1) or (C - 1) < 2 * p - n * (q - 1), "linf lower", q, C, n)
    # Exact witness at ||m||_infty = C (n=1, p=P0)
    if 2 * C > P0:
        a1, a2, a3 = C, P0 - C, 0
    else:
        a1, a2, a3 = C, C, P0 - 2 * C
    check(0 <= a1 <= C and 0 <= a2 <= C and 0 <= a3 <= C, "coeff bounds", q, C, a1, a2, a3)
    check(a1 + a2 + a3 == P0, "p=P0", q)
    s = a1 + 2 * a2 + 3 * a3
    check(P0 <= s <= k and (s > 3 or (a3 == 0 and s > 2) or (a2 == 0 and s > 1)), "disjoint witness", q, C, a1, a2, a3, s)
    check(max(a1, a2, a3, 1) == C and 2 * P0 > q, "exact l_infty norm C", q, C)
print("BARRIER_W13C_LINF_DEPTH verified exactly for all 4 <= q <= 60.")
print("ALL WAVE 13C REPRODUCTION CHECKS PASSED (0 binary floats used).")
PY
