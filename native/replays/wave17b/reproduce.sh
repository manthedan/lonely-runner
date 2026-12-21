#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0

python3 -OB - <<'PY'
from pathlib import Path
from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import gcd, lcm, comb, isqrt
from hashlib import sha256
from tempfile import TemporaryDirectory
import json, subprocess, sys, yaml

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

# 1. Enforce PROTOCOL v2.0 line caps on blueprint.md and blueprint_phase2.md
bp_lines = Path('blueprint.md').read_text(encoding='utf-8').splitlines()
check(len(bp_lines) <= 150, f'blueprint.md exceeds 150 lines: {len(bp_lines)}')
bp2_lines = Path('blueprint_phase2.md').read_text(encoding='utf-8').splitlines()
check(len(bp2_lines) <= 100, f'blueprint_phase2.md exceeds 100 lines: {len(bp2_lines)}')
print(f'blueprint line counts OK: P1={len(bp_lines)}/150, P2={len(bp2_lines)}/100', flush=True)

# 2. Import native oracle.py & query_graph.py from base_native/ (39f79ede)
base = Path('base_native').resolve()
sys.path.insert(0, str(base))
import oracle as o
import query_graph as graph
check(o.run_all_checks(verbose=False), 'pinned oracle failed')
print('Canonical oracle suite OK', flush=True)

# 3. Validate merged DAG (base_native + Wave 17B upgraded/new deltas) via query_graph.py --validate
with TemporaryDirectory(dir=Path.cwd()) as t:
    out = Path(t)
    (out / 'query_graph.py').write_bytes((base / 'query_graph.py').read_bytes())

    # Merge claims by ID (upgrading existing W15A P1 cards in place, appending W15A P2 + W14C P3 + W17B)
    merged_claims = {}
    for line in (base / 'claims.jsonl').read_text(encoding='utf-8').splitlines():
        if line.strip():
            c = json.loads(line)
            merged_claims[c['id']] = c
    seen_delta = set()
    for line in Path('delta_claims.jsonl').read_text(encoding='utf-8').splitlines():
        if line.strip():
            c = json.loads(line)
            check(c['id'] not in seen_delta, f"duplicate delta claim {c['id']}")
            seen_delta.add(c['id'])
            merged_claims[c['id']] = c
    (out / 'claims.jsonl').write_text(
        '\n'.join(json.dumps(c, ensure_ascii=False) for c in merged_claims.values()) + '\n',
        encoding='utf-8',
    )

    # Merge objects/counterexamples by ID (upgrading OBJ_W15A_QUOTIENT_WINDOW, OBJ_W15A_OFFSET_MIXTURE)
    old_obj = yaml.load((base / 'objects.yaml').read_text(encoding='utf-8'), Loader=graph.CardLoader)
    add_obj = yaml.load(Path('delta_objects.yaml').read_text(encoding='utf-8'), Loader=graph.CardLoader)
    check(old_obj.keys() == add_obj.keys(), 'object sections mismatch')
    for sec in old_obj:
        by_id = {c['id']: c for c in old_obj[sec]}
        seen_o = set()
        for c in add_obj[sec]:
            check(c['id'] not in seen_o, f"duplicate delta object {c['id']}")
            seen_o.add(c['id'])
            by_id[c['id']] = c
        old_obj[sec] = list(by_id.values())
    (out / 'objects.yaml').write_text(yaml.safe_dump(old_obj, allow_unicode=True), encoding='utf-8')
    subprocess.run([sys.executable, '-OB', 'query_graph.py', '--validate'], cwd=out, check=True)
    # Also validate raw w14c delta YAML schema cleanly
    w14c_add = yaml.load(Path('w14c/delta_phase3_objects.yaml').read_text(encoding='utf-8'), Loader=graph.CardLoader)
    check(w14c_add.keys() == {'objects', 'counterexamples'}, 'w14c yaml sections')

# 4. Verify Wave 14C surgical repairs & exact arithmetic
# (a) BARRIER_W14C_BRIDGE_SPLIT fixed-a endpoint box counterexample: V={1,5}, q=5, p=1, a=0
def carry_ok(word, V, q, p):
    P = len(word)
    for v in V:
        for n in range(P):
            r = sum(word[(n + i) % P] for i in range(v)) % q
            if not (p <= r <= q - p):
                return False
    return True

# m=2, a=0 (letters {0,1}): window t in [0,1/5] has 1*t >= 1/5 => t=1/5, where 5*t=1 fails [1/5,4/5]
check(not any(carry_ok([e], [1, 5], 5, 1) for e in (0, 1)), 'V={1,5} a=0 m=2 P=1 empty')
# Wait: check ALL words in {0,1} via flat plateau (w=1/5<2/5): G_0 = {t in [0,1/5] : ||t||>=1/5, ||5t||>=1/5}
# Only t=1/5 has ||t||>=1/5 in [0,1/5], and ||5*(1/5)|| = 0 < 1/5!
check(o.dist_to_int(F(1, 5)) == F(1, 5) and o.dist_to_int(5 * F(1, 5)) == 0, 'V={1,5} a=0 m=2 empty')
# m=3, a=0 (letters {0,1,2}): t=6/25 in [0,2/5] is lonely for {1,5} at 1/5 and has constant j_v (flat!)
check(F(6, 25) <= F(2, 5) and min(o.dist_to_int(v * F(6, 25)) for v in (1, 5)) >= F(1, 5), 'V={1,5} a=0 m=3 holds 6/25')
# Periodic word e_n = floor(5*(n+1)*6/25) - floor(5*n*6/25) has letters in {1,2} subset {0,1,2}
w625 = [(5 * (n + 1) * 6) // 25 - (5 * n * 6) // 25 for n in range(25)]
check(set(w625) <= {0, 1, 2} and carry_ok(w625, [1, 5], 5, 1), 'V={1,5} a=0 m=3 flat word')
for v in (1, 5):
    check(len({(sum(w625[(n + i) % 25] for i in range(v)) - 1) // 5 for n in range(25)}) == 1, 'flat word jumps')
# (b) THM_W14C_EVASION all-k>=3 uniqueness in [k+1]: omitting x>=2 triggers P_x
for k in range(3, 30):
    q = k + 1
    for x in range(2, q + 1):
        nb = sum(1 for v in range(1, q + 1) if v != x and v % x == 0)
        check(x * (1 + nb) <= q, f'palette P_{x} must fire when omitting {x} at k={k}')
# (c) THM_W14C_BASE_DEFORMATION composite-b singleton dominance check
for k in range(3, 25):
    for b in range(4, k + 1):
        for p in range(2, b):
            if b % p == 0 and p * p <= b:
                check(F(k + 1 - p, p) > F(k + 1 - b, b), 'prime factor dominates composite singleton b')
print('Wave 14C surgical repairs verified OK', flush=True)

# 5. Wave 15A P1/P2 exact key checks (without modifying W15A directory)
c = F(1003, 1000)
mu = 2 * c
z = F(1, 3)
p_in = F(1, 8)
x = mu - z
K = 10**9
rho = F(1, 1000)
T_cut = 10**10

# Phase 1 finite witness + exact slack
V16 = [*range(51, 64), 64, 128, 256]
check(o.exact_L(V16)[0] == F(1, 3) and o.exact_B_T(V16, 16) == F(7, 64), 'EX_W15A_FINITE_16 L,B_16')
check(o.exact_p_N(V16, 16) == F(17215046792153139, 141936461211184640), 'EX_W15A_FINITE_16 p_16')
check(mu * mu * o.exact_B_T(V16, T_cut * 16 / mu) == F(3018027, 800000), 'EX_W15A_FINITE_16 B_T')
check(F(1, 2 * K * rho) <= rho, 'Fejer tail')
check(1 - F(98, 100) * F(201, 200) / ((1 - rho) * F(199, 200)) > F(1, 200), 'W15A Step 21 slack')
check(F(98, 100) * F(201, 200) * F(501, 500) / (1 - rho) + rho < 1, 'W15A Step 25 slack')

# Phase 1 joint uniformity check of (kq + l) mod b_i when gcd(q, b_i) > 1 (Step 33)
for q, bi in ((6, 4), (6, 6), (12, 8), (10, 15), (9, 6)):
    cnt = Counter((k * q + l) % bi for k in range(bi) for l in range(q))
    check(set(cnt.keys()) == set(range(bi)) and set(cnt.values()) == {q}, 'joint uniformity mod b_i')
# Phase 1 joint uniformity check of a*(kq + l)/(bq) mod 1 when gcd(b, Q) > 1 (Step 18)
for b, a, q in ((2, 1, 2), (4, 1, 2), (2, 1, 4), (6, 5, 12), (4, 3, 6)):
    check(gcd(a, b) == 1, 'coprime a,b')
    Q = q // gcd(q, a)
    N = b * Q
    cnt = Counter((a * (k * q + l) // gcd(q, a)) % N for k in range(b) for l in range(q) if gcd(l, q) == 1)
    expected = {j for j in range(N) if gcd(j, Q) == 1}
    check(set(cnt.keys()) == expected and len(set(cnt.values())) == 1, 'shifted grid uniformity gcd(b,Q)>1')

# Phase 2 cubic & margin check
for r in range(501):
    triple = r * (r - 1) * min(5, max(0, r - 2))
    rhs = 12 * r - 5 * r * (r - 1) + triple
    check(rhs >= 12 * int(r > 0), 'C5 cubic majorant')
    check(r * (r - 1) - r <= triple <= 5 * r * (r - 1), 'C5 load and Step 42a lower bound')
main = (1 + p_in) * z * z / 2 + x - 5 * x * x / 12 + ((x + 2 * rho) / (1 - rho)) ** 3 / 12
err = mu / (p_in * K) + 5 * mu / (12 * K) + 15 * mu / (12 * K)
check(main + err < F(29, 30), 'W15A P2 Step 32 margin < 29/30')

# 6. Wave 17B exact proofs arithmetic & finite witnesses
# THM_W17B_SIGNED_SURPLUS: exact margin above 1 - (2/5)/12
check(main + err + F(2, 5) / 12 < 1, 'THM_W17B_SIGNED_SURPLUS slack')
# BARRIER_W17B_POSITIVE_SURPLUS (EX_W17B_RAND_QUAD):
# (i) exact rational Taylor upper bound e^{mu} < 10 (so e^{-mu} > 1/10)
# Using e^u = sum_{j=0}^{20} u^j/j! + R_21, with R_21 <= u^21/21! * (1/(1 - u/22))
e_hi = sum(mu ** j / __import__('math').factorial(j) for j in range(21))
rem_hi = (mu ** 21 / __import__('math').factorial(21)) / (1 - mu / 22)
check(e_hi + rem_hi < 10, 'e^mu < 10')
# (ii) exact Bonferroni prime-fiber constants at u >= 64 (using 2.7 < e < 2.8)
e_lo = F(27, 10)
check(e_lo ** 3 > 4 and e_lo ** 4 > 16, 'Bonferroni exponent margin: log(4e)<4 and e^4>16')
check(F(10, 21) - F(3, 32) > F(3, 8), 'Bonferroni inclusion-exclusion overlap >= 3/8')
# (iii) exact shot-noise surplus constants at alpha = 10^-7
alpha = F(1, 10**7)
comp_coeff = 6144 * (mu ** 5) * alpha
low_s = x * x - x - 16 * mu / K
check(comp_coeff < F(1, 50), '6144 * mu^5 * alpha < 1/50')
check(low_s - F(1, 2) > F(3, 5) > F(2, 5), 'positive surplus > 3/5 > 2/5')
# (iv) exact pointwise [s-A]_+ >= s - A * 1_{s>0}
for s in (F(0), F(1, 100), F(1), F(5)):
    for A in (F(0), F(1, 10), F(1), F(4)):
        check(max(F(0), s - A) >= s - (A if s > 0 else F(0)), 'positive-part indicator bound')
# (v) exact EX_W17B_RAND_QUAD pigeonhole λ <= n check for M <= alpha * n^2
for n in (1000, 10000):
    M = int(alpha * n * n)
    check(3 * M * n + 1 < (n + 1) ** 3, 'all triples have lambda <= n')
# (vi) exact Fraction checks of positive-part vs signed surplus on EX_W15A_QUADRATIC (p=13, 17)
def exact_surplus_pair(V):
    n = len(V)
    D = mu / n
    sd = sorted(V, reverse=True)
    ell = None
    for k in range(n + 1):
        ss = sum(sd[k:])
        if ss == 0:
            break
        cand = (z - k * D) / ss
        if cand >= 0 and (k == 0 or sd[k - 1] * cand >= D) and sd[k] * cand <= D:
            ell = cand
            break
    check(ell is not None and ell * max(V) < D, 'ell exists and unclipped')
    a = {v: D - v * ell for v in V}
    events = defaultdict(list)
    for v in V:
        for i in range(v + 1):
            l = max(F(0), (i - D / 2) / v)
            r = min(F(1), (i + D / 2) / v - ell)
            if l < r:
                events[l].append((v, i, 1))
                events[r].append((v, i, -1))
    active = {}
    s_trip = defaultdict(F)
    last = F(0)
    for t in sorted(events):
        dt = t - last
        k = len(active)
        if k >= 3 and dt > 0:
            w = dt * min(F(1), F(5, k - 2))
            items = sorted(active.items())
            for a1 in range(k):
                v1, i1 = items[a1]
                for a2 in range(a1 + 1, k):
                    v2, i2 = items[a2]
                    if i1 * v2 == i2 * v1:
                        continue
                    for a3 in range(a2 + 1, k):
                        v3, i3 = items[a3]
                        if i1 * v3 == i3 * v1 or i2 * v3 == i3 * v2:
                            continue
                        s_trip[(v1, v2, v3)] += w
        for v, i, sign in events[t]:
            if sign == 1:
                active[v] = i
            else:
                del active[v]
        last = t
    check(not active, 'sweep balanced')
    pos_surp = tot_s = F(0)
    for (v1, v2, v3), val in s_trip.items():
        tot_s += 6 * val
        ideal = a[v1] * a[v2] * a[v3]
        if val > ideal:
            pos_surp += 6 * (val - ideal)
    s1 = sum(a.values(), F(0))
    s2 = sum((u * u for u in a.values()), F(0))
    s3 = sum((u ** 3 for u in a.values()), F(0))
    id3 = s1 ** 3 - 3 * s1 * s2 + 2 * s3
    return tot_s, id3, tot_s - id3, pos_surp

for prime in (13, 17):
    Vq = [i * (i + prime) for i in range(1, prime)]
    check(o.exact_L(Vq)[0] >= F(2, prime) > c / (prime - 1), f'QUAD p={prime} L')
    tot_s, id3, signed, pos_surp = exact_surplus_pair(Vq)
    check(signed < 0, f'QUAD p={prime} signed must be < 0')
    if prime == 17:
        check(pos_surp > F(2, 5), 'QUAD p=17 pos_surp > 2/5')
    print(f'EXACT QUAD p={prime}: pos_surp={pos_surp.numerator}/{pos_surp.denominator} signed={signed.numerator}/{signed.denominator}')

# (vii) Exact divisor-count identity check for THM_W17B_MESOSCOPIC_SHELL Part (b)
# Verify sum_{b1,b2} sum_t r_{b1 U + b2 U}(t)^2 <= 4 M_H^2 |U|^2 + 2 M_H * max_tau * E(U)
# and sum_{0<|b_i|<=M_H} #{b·v=0} = sum_{b1,b2,t} r_{b1 U + b2 U}(t) r_P(-t)
for U, M_H in (([2, 5, 9, 14, 23], 3), ([3, 7, 11, 18, 29, 41], 2)):
    def tau(m):
        return sum(1 for d in range(1, isqrt(m) + 1) if m % d == 0) * 2 - (1 if isqrt(m) ** 2 == m else 0)
    bs = [b for b in range(-M_H, M_H + 1) if b != 0]
    rP = Counter(b * v for b in bs for v in U)
    check(0 not in rP, '0 not in P')
    max_t = max(abs(t) for t in rP)
    check(all(rP[t] <= tau(abs(t)) for t in rP), 'rP <= tau(|t|)')
    E_U = sum(v * v for v in Counter(x - y for x in U for y in U).values())
    rUm = Counter(x - y for x in U for y in U if x != y)
    lhs = sum(
        sum(c * c for c in Counter(b1 * x + b2 * y for x in U for y in U).values())
        for b1 in bs for b2 in bs
    )
    max_s = M_H * (max(U) - min(U))
    max_tau = max(tau(s) for s in range(1, max_s + 1))
    check(lhs <= 4 * M_H * M_H * len(U) ** 2 + 2 * M_H * max_tau * E_U, 'Step 14(b) S bound')
    # Exact identity for triple count
    direct = sum(1 for b1 in bs for b2 in bs for b3 in bs for v1 in U for v2 in U for v3 in U if b1 * v1 + b2 * v2 + b3 * v3 == 0)
    via_r = sum(
        sum(cnt * rP.get(-t, 0) for t, cnt in Counter(b1 * x + b2 * y for x in U for y in U).items())
        for b1 in bs for b2 in bs
    )
    check(direct == via_r, 'Step 14(b) convolution identity')
    # Exact Cauchy-Schwarz bound
    cs_rhs_sq = lhs * (4 * M_H * M_H * sum(c * c for c in rP.values()))
    check(direct * direct <= cs_rhs_sq, 'Step 14(b) CS inequality')

print('ALL WAVE 17B CHECKS PASSED', flush=True)
PY

# 7. Run Wave 17B Phase 2 exact checks
python3 -OB verify_phase2.py
# 8. Replay Wave 14C verify_phase3.py (from our isolated w14c_run/ copy)
python3 -OB w14c_run/wave11b_fable/verify_phase3.py | tail -n 3
# 9. Replay Wave 15A reproduce.sh (from our isolated w15a_run/ copy)
sh w15a_run/reproduce.sh | tail -n 5
