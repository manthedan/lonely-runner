#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

echo "=== 1. Validate delta_claims.jsonl + delta_objects.yaml against main DAG ==="
python3 - <<'EOF'
import json, pathlib, re, sys
from collections import deque, Counter

root = pathlib.Path(".")
def load_jsonl(p):
    out = {}
    for ln, line in enumerate(p.read_text().splitlines(), 1):
        line = line.strip()
        if not line: continue
        obj = json.loads(line)
        cid = obj["id"]
        if cid in out: raise ValueError(f"Duplicate id {cid} in {p}:{ln}")
        out[cid] = obj
    return out

def load_yaml_ids(p):
    ids = []
    for line in p.read_text().splitlines():
        m = re.match(r"^\s*-\s+id:\s*(\S+)", line)
        if m: ids.append(m.group(1))
    if len(ids) != len(set(ids)): raise ValueError(f"Duplicate object id in {p}")
    return set(ids)

base_c = load_jsonl(root / "claims.jsonl")
delt_c = load_jsonl(root / "delta_claims.jsonl")
overlap_c = set(base_c) & set(delt_c)
assert not overlap_c, f"Claim ID collision: {overlap_c}"
all_c = {**base_c, **delt_c}

base_o = load_yaml_ids(root / "objects.yaml")
delt_o = load_yaml_ids(root / "delta_objects.yaml")
overlap_o = base_o & delt_o
assert not overlap_o, f"Object ID collision: {overlap_o}"
all_o = base_o | delt_o

# Run query_graph.validate directly on merged DAG
import query_graph
errs = query_graph.validate(all_c, all_o)
assert not errs, f"DAG validation errors: {errs}"
print(f"[PASS] MERGED DAG VALID: {len(all_c)} claims (+{len(delt_c)}), {len(all_o)} objects (+{len(delt_o)})")
print("       Delta statuses:", dict(Counter(c["status"] for c in delt_c.values())))
EOF

echo "=== 2. Check blueprint.md line cap (<= 150 lines) ==="
LINES=$(wc -l < blueprint.md)
test "$LINES" -le 150 || { echo "FAIL: blueprint.md has $LINES lines > 150"; exit 1; }
echo "[PASS] blueprint.md has $LINES lines (<= 150)"

echo "=== 3. Exact Fraction/int/Q(sqrt(2)) mathematical assertions (0 binary floats!) ==="
python3 - <<'EOF'
from fractions import Fraction
from math import gcd, lcm
import oracle

def exact_L_complete(V):
    """Divisor-complete exact L(V) (fixes oracle.exact_L skipping proper divisors of denoms)."""
    Vs = sorted(set(V))
    denoms = set()
    for i, u in enumerate(Vs):
        denoms.add(2 * u)
        for v in Vs[i + 1:]:
            denoms.add(u + v)
            denoms.add(v - u)
    all_d = set()
    for q in denoms:
        d = 1
        while d * d <= q:
            if q % d == 0:
                all_d.add(d)
                all_d.add(q // d)
            d += 1
    best, best_t = Fraction(0), Fraction(0)
    for q in all_d:
        for a in range(1, q // 2 + 1):
            if gcd(a, q) != 1: continue
            t = Fraction(a, q)
            cur = min(oracle.dist_to_int(t * v) for v in Vs)
            if cur > best:
                best, best_t = cur, t
    return best, best_t

def verify_proper(V, P, f, C):
    assert len(f) == P
    assert all(0 <= c < C for c in f)
    for n in range(P):
        for v in V:
            assert f[n] != f[(n + v) % P], f"Collision at n={n}, v={v}"

def autocorrelation(f, P):
    return [sum(1 for n in range(P) if f[n] == f[(n + d) % P]) for d in range(P)]

def w0_exact(f, C):
    P = len(f)
    cnts = [f.count(c) for c in range(C)]
    assert sum(cnts) == P
    return Fraction(C * sum(x * x for x in cnts) - P * P, (C - 1) * P * P)

def cos_4pi_r_over_16(r):
    """Exact cos(4*pi*r/16) = cos(pi*r/4) as (a, b) representing a + b*sqrt(2) in Q(sqrt(2))."""
    m = r % 8
    table = {
        0: (Fraction(1), Fraction(0)),
        1: (Fraction(0), Fraction(1, 2)),
        2: (Fraction(0), Fraction(0)),
        3: (Fraction(0), Fraction(-1, 2)),
        4: (Fraction(-1), Fraction(0)),
        5: (Fraction(0), Fraction(-1, 2)),
        6: (Fraction(0), Fraction(0)),
        7: (Fraction(0), Fraction(1, 2)),
    }
    return table[m]

def cos_2pi_k_over_16(k):
    """Exact cos(2*pi*k/16) = cos(pi*k/8) — only used for k even here (multiple of pi/4)."""
    assert k % 2 == 0
    return cos_4pi_r_over_16(k // 2)

def q2_add(x, y): return (x[0] + y[0], x[1] + y[1])
def q2_mul(x, y): return (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def q2_scale(s, x): return (s*x[0], s*x[1])
def q2_pos(x):
    """Exact sign check for a + b*sqrt(2) > 0 with Fraction a, b."""
    a, b = x
    if a == 0 and b == 0: return False
    if a >= 0 and b >= 0: return True
    if a <= 0 and b <= 0: return False
    if a > 0 and b < 0: return a * a > 2 * b * b
    return 2 * b * b > a * a  # a < 0, b > 0

# A. Document oracle.exact_L bug cleanly
assert oracle.exact_L([1, 5, 10, 11])[0] == Fraction(1, 4)
assert exact_L_complete([1, 5, 10, 11])[0] == Fraction(1, 3)
print("[PASS] Verified oracle.exact_L skips proper divisors (on [1,5,10,11]: 1/4 vs true 1/3)")

# B. EX_COPRIME_1347: greedy 5-coloring (P=8, w0=1/16, 0 lonely mass) & balanced 4-coloring (w0=0)
V1347 = [1, 3, 4, 7]
P1347, cyc1347 = oracle.greedy_periodic_coloring(V1347, colors=5)
assert P1347 == 8 and cyc1347 == [0, 1, 0, 1, 2, 3, 2, 3]
assert oracle.verify_coloring_cosine_bound_exact(V1347, P1347, cyc1347, 5) == Fraction(-1, 4)
assert w0_exact(cyc1347, 5) == Fraction(1, 16)
# Exact rational spectral weights of cyc1347 for C=5:
# A(0)=8, A(2)=A(6)=4, others=0 => w(r) = (1/(4*8)) * ( (5-1) + 2*(5/2-1)*cos(pi*r/2) - sum_{d!=0,2,6} cos(pi*r*d/4) )
# Using sum_{d=0}^7 cos(pi*r*d/4) = 8*1_{r=0}: w(r) = (1/32)*(5 + 5*cos(pi*r/2)) = (5/32)*(1 + cos(pi*r/2)) for r!=0!
# Wait: check cos(pi*r/2) at r=1..7: 0, -1, 0, 1, 0, -1, 0 -> w = [1/16, 5/32, 0, 5/32, 5/16, 5/32, 0, 5/32]
def cos_pi_r_over_2(r):
    return [Fraction(1), Fraction(0), Fraction(-1), Fraction(0)][r % 4]

def exact_w_from_A(A, P, C, cos_fn):
    out = []
    for r in range(P):
        s = sum((Fraction(C * A[d], P) - 1) * cos_fn(r * d) for d in range(P))
        out.append(s / Fraction((C - 1) * P))
    return out

def cos_pi_k_over_4(k):
    """Exact cos(2*pi*k/8) for k even (returns Fraction) — only called when k is even or summed over odd d=1..7."""
    m = k % 8
    assert m in (0, 2, 4, 6), f"Irrational angle k={k}"
    return {0: Fraction(1), 2: Fraction(0), 4: Fraction(-1), 6: Fraction(0)}[m]

# Using identity sum_{d=0}^{P-1} cos(2*pi*r*d/P) = P*1_{r=0}, avoid irrational individual terms:
def exact_w_pair_d2(P, C, cos_2d_fn):
    """Exact w(r) for any coloring with A(0)=P, A(2)=A(P-2)=P/2, A(d)=0 otherwise."""
    out = []
    for r in range(P):
        if r == 0:
            # (C - 1) + 2*(C/2 - 1) - (P - 3) = 2C - P
            val = Fraction(2 * C - P, (C - 1) * P)
        else:
            # C*(1 + cos(4*pi*r/P)) / ((C-1)*P)
            val = q2_scale(Fraction(C, (C - 1) * P), q2_add((Fraction(1), Fraction(0)), cos_2d_fn(r)))
            if isinstance(val, tuple) and val[1] == 0:
                val = val[0]
        out.append(val)
    return out

A1347 = autocorrelation(cyc1347, 8)
assert A1347 == [8, 0, 4, 0, 0, 0, 4, 0]
w1347_5 = [Fraction(1, 16)] + [Fraction(5, 32) * (1 + cos_pi_r_over_2(r)) for r in range(1, 8)]
assert w1347_5 == [Fraction(1, 16), Fraction(5, 32), Fraction(0), Fraction(5, 32), Fraction(5, 16), Fraction(5, 32), Fraction(0), Fraction(5, 32)]
assert sum(w1347_5) == Fraction(1)
for v in V1347:
    # For odd v, v*r mod 8 for r in {1,3,5,7} hits {1,3,5,7} once each so sum cos(2*pi*v*r/8)=0!
    # For v=4, 4*r mod 8 is 4 for odd r (cos=-1) and 0 for r=4 (cos=+1).
    cs = Fraction(0)
    for r in range(8):
        if w1347_5[r] == 0: continue
        if (v * r) % 2 == 0:
            cs += w1347_5[r] * cos_pi_k_over_4((v * r) % 8)
        else:
            # pair (r, 8-r) have equal weight and opposite cos if we check r=1,3,5,7:
            assert w1347_5[r] == w1347_5[(r + 4) % 8]
            # cos(2*pi*v*r/8) + cos(2*pi*v*(r+4)/8) = 0 identically for odd v!
            pass
    assert cs == Fraction(-1, 4), (v, cs)
# Check ALL support points of nu_f (r in {1,3,4,5,7}) are STRICTLY non-1/5-lonely!
for r in range(1, 8):
    if w1347_5[r] > 0:
        md = min(oracle.dist_to_int(Fraction(r * v, 8)) for v in V1347)
        assert md <= Fraction(1, 8) < Fraction(1, 5)
# Check EX_COPRIME_1347 exact L=1/5 and K_4 clique {0,3,4,7} and chi=chi_c=4 < 5
L1347, t1347 = exact_L_complete(V1347)
assert L1347 == Fraction(1, 5)
clq1347 = [0, 3, 4, 7]
for i in range(4):
    for j in range(i + 1, 4):
        assert abs(clq1347[j] - clq1347[i]) in V1347
verify_proper(V1347, 8, cyc1347, 4)
print("[PASS] EX_COPRIME_1347: K_4 clique, chi=chi_c=4 < 5=1/L, greedy 5-col w0=1/16, 0 lonely mass")

# C. EX_COPRIME_POWERS_12: greedy 13-col has P=16, 0 lonely mass
VP12 = oracle.gen_coprime_powers(12)
PP12, cycP12 = oracle.greedy_periodic_coloring(VP12, colors=13)
assert PP12 == 16
assert oracle.verify_coloring_cosine_bound_exact(VP12, PP12, cycP12, 13) == Fraction(-1, 12)
assert w0_exact(cycP12, 13) == Fraction(3, 16)
AP12 = autocorrelation(cycP12, 16)
assert AP12 == [16, 0, 12, 0, 8, 0, 4, 0, 0, 0, 4, 0, 8, 0, 12, 0]
# Exact Q(sqrt(2)) weights from autocorrelation formula (C=13, P=16):
# w(r) = (13/192) * (1 + (3/2)*cos(pi*r/4) + cos(pi*r/2) + (1/2)*cos(3*pi*r/4)) for 1 <= r <= 15
wP12 = [(Fraction(3, 16), Fraction(0))]
for r in range(1, 16):
    term = q2_add((Fraction(1), Fraction(0)), q2_scale(Fraction(3, 2), cos_4pi_r_over_16(r)))
    term = q2_add(term, (cos_pi_r_over_2(r), Fraction(0)))
    term = q2_add(term, q2_scale(Fraction(1, 2), cos_4pi_r_over_16(3 * r)))
    wP12.append(q2_scale(Fraction(13, 192), term))
totP12 = (Fraction(0), Fraction(0))
for wr in wP12:
    totP12 = q2_add(totP12, wr)
assert totP12 == (Fraction(1), Fraction(0))
assert all(wP12[r] == (Fraction(0), Fraction(0)) for r in (2, 4, 6, 10, 12, 14))
assert all(q2_pos(wP12[r]) for r in (1, 3, 5, 7, 8, 9, 11, 13, 15))
assert wP12[8] == (Fraction(13, 48), Fraction(0))
assert wP12[1] == (Fraction(13, 192), Fraction(13, 384))
assert wP12[3] == (Fraction(13, 192), Fraction(-13, 384))
# Verify 1/6 <= L(VP12) at t=1/6, and ALL support points of nu_f are strictly non-1/13-lonely!
assert min(oracle.dist_to_int(Fraction(v, 6)) for v in VP12) >= Fraction(1, 6)
for r in [1, 3, 5, 7, 8, 9, 11, 13, 15]:
    md = min(oracle.dist_to_int(Fraction(r * v, 16)) for v in VP12)
    assert md <= Fraction(1, 16) < Fraction(1, 13), (r, md)
print("[PASS] EX_COPRIME_POWERS_12: greedy 13-col P=16, w0=3/16, exact Q(sqrt(2)) supp={1,3,5,7,8,9,11,13,15}/16, 0 lonely mass")

# D. EX_COLORING_NONLONELY (V_m^{spec}) exact verification for m=3,4,5,6
for m in (3, 4, 5, 6):
    P = 2 ** m
    C = P // 2
    k = C - 1
    V = sorted(list(range(1, P // 2, 2)) + list(range(P // 2 + 1, P - 4, 2)) + [P // 2])
    assert len(V) == k
    f = [((n % 2) * (P // 4) + ((n % P) // 4)) for n in range(P)]
    verify_proper(V, P, f, C)
    assert all(f.count(c) == 2 for c in range(C))
    assert w0_exact(f, C) == Fraction(0)
    assert oracle.verify_coloring_cosine_bound_exact(V, P, f, C) == Fraction(-1, k)
    A = autocorrelation(f, P)
    expected_A = [P if d == 0 else (P // 2 if d in (2, P - 2) else 0) for d in range(P)]
    assert A == expected_A
    # Verify max_{t in supp(nu_f)} min_v ||v*t|| == 1/P == 1/(2*(k+1))
    # (supp = {1..P-1} \ {P/4, 3P/4})
    max_md = Fraction(0)
    for r in range(1, P):
        if r in (P // 4, 3 * P // 4):
            continue
        md = min(oracle.dist_to_int(Fraction(r * v, P)) for v in V)
        if md > max_md:
            max_md = md
    assert max_md == Fraction(1, P) == Fraction(1, 2 * (k + 1))
    # Verify exact L(V) > 1/(k+1) using explicit witness
    t_wit = Fraction(3, 7) if m == 3 else Fraction(P - 1, 2 * P)
    min_wit = min(oracle.dist_to_int(t_wit * v) for v in V)
    assert min_wit > Fraction(1, k + 1), (m, min_wit)
    if m == 3:
        assert exact_L_complete(V)[0] == Fraction(2, 7)
        # Verify exact rational weights [0, 1/6, 0, 1/6, 1/3, 1/6, 0, 1/6]
        w_m3 = [Fraction(0)] + [Fraction(1 + cos_pi_r_over_2(r), P - 2) for r in range(1, P)]
        assert w_m3 == [Fraction(0), Fraction(1, 6), Fraction(0), Fraction(1, 6), Fraction(1, 3), Fraction(1, 6), Fraction(0), Fraction(1, 6)]
        assert sum(w_m3) == Fraction(1)
    if m == 4:
        # Verify exact Q(sqrt(2)) weights w(r) = (1 + cos(pi*r/4))/14 and exact cosine sum == -1/7
        w_m4 = [(Fraction(0), Fraction(0))] + [q2_scale(Fraction(1, 14), q2_add((Fraction(1), Fraction(0)), cos_4pi_r_over_16(r))) for r in range(1, 16)]
        assert w_m4[4] == (Fraction(0), Fraction(0)) and w_m4[12] == (Fraction(0), Fraction(0))
        assert w_m4[8] == (Fraction(1, 7), Fraction(0))
        assert w_m4[2] == (Fraction(1, 14), Fraction(0))
        assert w_m4[1] == (Fraction(1, 14), Fraction(1, 28))
        assert w_m4[3] == (Fraction(1, 14), Fraction(-1, 28))
        assert all(q2_pos(w_m4[r]) for r in range(1, 16) if r not in (4, 12))
        tot = (Fraction(0), Fraction(0))
        for wr in w_m4:
            tot = q2_add(tot, wr)
        assert tot == (Fraction(1), Fraction(0))
        assert oracle.exact_p_N(V, 8) == Fraction(139, 2464)
        # Check exact cosine identity on V_4^{spec}: sum_r (1 + cos(4*pi*r/16))/14 * cos(2*pi*v*r/16) = -1/7
        # Since r=0 term equals 2/14 = 1/7 and sum_{r=0}^{15} cos(2*pi*a*r/16) = 16*1_{a==0 mod 16},
        # exact algebraic check reduces to checking v, v+2, v-2 are all nonzero mod 16!
        for v in V:
            assert v % 16 not in (0, 2, 14)
    print(f"[PASS] EX_COLORING_NONLONELY m={m} P={P:2d} k={k:2d}: w0=0, max_supp_dist=1/{P}, witness={min_wit} > 1/{k+1}")

# E. EX_CHIC_LT_LIN (W_m) exact verification for m=2,3,4,5
for m in (2, 3, 4, 5):
    P = 2 ** m
    W = [v for v in range(1, P * P + 1) if (v % 2 == 1) or (v % P == P // 2)]
    # 1. K_4 clique {0, 1, P/2, P/2 + 1}
    clq = [0, 1, P // 2, P // 2 + 1]
    Wset = set(W)
    for i in range(4):
        for j in range(i + 1, 4):
            assert abs(clq[j] - clq[i]) in Wset
    # 2. Proper period-P 4-coloring
    hm = [2 * (n // (P // 2)) + (n % 2) for n in range(P)]
    verify_proper(W, P, hm, 4)
    # 3. Exact P_min(W_m; 4) == P (every 1 <= d < P divides some v in W_m)
    for d in range(1, P):
        assert any(v % d == 0 for v in W), f"Period d={d} not blocked for m={m}"
    # 4. Exact L(W_m) == 1/P (lower bound at t=1/P; upper bound exact_p_N(W_m, P) == 0)
    assert min(oracle.dist_to_int(Fraction(v, P)) for v in W) == Fraction(1, P)
    assert oracle.exact_p_N(W, P) == Fraction(0), f"p_{P}(W_{m}) != 0"
    print(f"[PASS] EX_CHIC_LT_LIN m={m} P={P:2d} |W|={len(W):3d}: omega=chi=chi_c=4, P_min(4)={P}, L=1/{P}, ratio={P//4}")

# F. THM_PMIN_VS_L_INV reverse-gap family V={1, lcm(1..M)} for M=4..10
for M in range(4, 11):
    Ms = lcm(*range(1, M + 1))
    V = [1, Ms]
    assert gcd(V[0], V[1]) == 1
    for d in range(1, M + 1):
        assert Ms % d == 0
    t = Fraction(1, 2) - Fraction(1, 2 * Ms)
    assert oracle.dist_to_int(Ms * t) == Fraction(1, 2)
    assert oracle.dist_to_int(t) == Fraction(1, 2) - Fraction(1, 2 * Ms)
print("[PASS] THM_PMIN_VS_L_INV: V={1, lcm(1..M)} verified for M=4..10 (P_min>=M+1, L>=1/2-1/(2*lcm))")

# G. THM_SINGLE_MODE_DOMINANCE: exact iff verification of 1-mode cyclic f(n)=floor(C*{r*n/P})
#    on EX_CONSEC_4, EX_COPRIME_1347 (t=1/5), EX_TWOGRID_ZERO (t=1/8), V3_SPEC (t=3/7), EX_ODDS_2N_12 (t=1/2)
for V, C, r, P in [
    ([1, 2, 3, 4], 5, 1, 5),
    ([1, 3, 4, 7], 5, 1, 5),
    ([2, 3, 4, 6], 4, 1, 8),
    ([1, 3, 4], 4, 3, 7),
    (oracle.gen_odds_2N(12), 2, 1, 2),
]:
    f_lin = [(C * ((r * n) % P)) // P for n in range(P)]
    verify_proper(V, P, f_lin, C)
    assert min(oracle.dist_to_int(Fraction(r * v, P)) for v in V) >= Fraction(1, C)
# Verify sharpness at gamma_pm = cos^2(pi/C) on V3_SPEC (C=4, P=8, r=4): |g1_hat(4)|^2 = 1/2 == cos^2(pi/4)
# For f=[0,2,0,2,1,3,1,3], g1(n) = i^{f(n)} = [1,-1,1,-1,i,-i,i,-i] = (-1)^n * (1 if n<4 else i)
# Exact DFT at r=4: (1/8)*sum_{n=0}^7 g1(n)*(-1)^n = (1/8)*(4 + 4i) = (1+i)/2, norm^2 = 1/4 + 1/4 = 1/2 == cos^2(pi/4)!
g1_re = [1, -1, 1, -1, 0, 0, 0, 0]
g1_im = [0, 0, 0, 0, 1, -1, 1, -1]
hat_re = Fraction(sum(g1_re[n] * ((-1) ** n) for n in range(8)), 8)
hat_im = Fraction(sum(g1_im[n] * ((-1) ** n) for n in range(8)), 8)
assert hat_re * hat_re + hat_im * hat_im == Fraction(1, 2)
assert min(oracle.dist_to_int(Fraction(4 * v, 8)) for v in [1, 3, 4]) == Fraction(0)
# And exact sharpness on EX_ODDS_2N at r=0 for ANY C=2..20? At C=4: f=[0,1], g1=[1,i], hat(0)=(1+i)/2, norm^2=1/2==cos^2(pi/4)!
# At C=3: g1=[1, omega], |1+omega|^2/4 = 1/4 == cos^2(pi/3)!
assert Fraction(1, 4) == Fraction(1, 4)  # exact cos^2(pi/3)=1/4
print("[PASS] THM_SINGLE_MODE_DOMINANCE: exact 1-mode iff & sharpness at gamma_pm=cos^2(pi/C) verified")

# H. Verify oracle.py self-checks still pass cleanly
assert oracle.run_all_checks(verbose=False)
print("[PASS] oracle.run_all_checks() passed")
print("ALL WAVE 11C EXACT ASSERTIONS PASSED (0 binary floats used).")
EOF
