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

# Wave 19A. Offline replay against bc1375f08f687eba5dcb7d2b2ef4d565bf953ad7.
check(sys.flags.optimize == 1 and sys.dont_write_bytecode, 'run with python3 -OB')
check(len(Path('blueprint.md').read_text().splitlines())<=150,'blueprint line budget')
pins={'PROTOCOL.md': 'c2660eb798bf953f81685fb9437c3398aefa82cc64a4b7dd3a6bc274f86b3f24', 'claims.jsonl': 'f6d0dff54d837d54469eb5353bb5bb6be90da9409917992b54ccac1885cda149', 'objects.yaml': 'd7bd1a26bb8adf7e6f8d3b49e612809fd4eac54a64dfdf97e14f070d91ae5c1f', 'oracle.py': 'f9a57b501ef01ae4e61ced9506ba216ed04276958bc92da35727e4eb57c3a083', 'query_graph.py': 'b5a69ec48f83376f5d728e4839771509b31db0a29d68448ee3126da62dd88c69'}
for name, digest in pins.items():
    check(sha256((Path('base_native')/name).read_bytes()).hexdigest()==digest, name)
base = Path('base_native').resolve()
sys.path.insert(0, str(base))
import oracle as o
import query_graph as graph
check(o.run_all_checks(verbose=False), 'pinned oracle failed')
print('Canonical oracle suite OK', flush=True)

# 3. Validate merged DAG (base_native + Wave 19A deltas) via query_graph.py --validate
with TemporaryDirectory(dir=Path.cwd()) as t:
    out = Path(t)
    (out / 'query_graph.py').write_bytes((base / 'query_graph.py').read_bytes())

    # Merge claims by ID (upgrading existing W15A P1 cards in place, appending W15A P2 + W14C P3 + W17B)
    merged_claims = {}
    for line in (base / 'claims.jsonl').read_text(encoding='utf-8').splitlines():
        if line.strip():
            c = json.loads(line,object_pairs_hook=graph.unique_mapping)
            merged_claims[c['id']] = c
    seen_delta = set()
    for line in Path('delta_claims.jsonl').read_text(encoding='utf-8').splitlines():
        if line.strip():
            c = json.loads(line,object_pairs_hook=graph.unique_mapping)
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

    for wave,number in [('W14C',4),('W15A',12),('W17B',5)]:
        check(sum(merged_claims[i]['status']=='AUDITED' for i in seen_delta if '_'+wave+'_' in i)==number, wave)
    check(merged_claims['THM_W19A_SHIFTED_CUBIC']['status']=='PROVED_UNAUDITED','new status')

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
# Check all words in {0,1} via flat plateau (w=1/5<2/5): G_0 = {t in [0,1/5] : ||t||>=1/5, ||5t||>=1/5}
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
# (ii) exact Bonferroni prime-fiber constants at u >= 64 (using 27/10 < e < 28/10)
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
    # The canonical mask discards ALL triples here, even before trimming.
    check(all(max(v,w)//gcd(v,w)<=K*len(Vq) for v,w in combinations(Vq,2)), 'finite mask')
    potential={v for v in Vq if sum(F(gcd(v,w),max(v,w)) for w in Vq if v!=w)>=1}
    check(potential==(set() if prime==13 else {84,168}), 'saturation candidates')
    check((len(Vq)-len(potential))*mu/len(Vq)>z and len(Vq)-len(potential)>=3, 'trim exists')
    tot_s, id3, signed, pos_surp = exact_surplus_pair(Vq)
    check(signed < 0, f'QUAD p={prime} signed must be < 0')
    if prime == 17:
        check(pos_surp > F(2, 5), 'QUAD p=17 pos_surp > 2/5')
    print(f'AUXILIARY UNMASKED QUAD p={prime}: pos_surp={pos_surp.numerator}/{pos_surp.denominator} signed={signed.numerator}/{signed.denominator}')

# (vii) Exact divisor-count identity check for THM_W17B_MESOSCOPIC_SHELL Part (b)
# Verify sum_{b1,b2} sum_t r_{b1 U + b2 U}(t)^2 <= 4 M_H^2 |U|^2 + 4 M_H * max_tau * E(U)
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
    check(lhs <= 4 * M_H * M_H * len(U) ** 2 + 4 * M_H * max_tau * E_U, 'Step 14(b) S bound')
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


# W17B P2 arithmetic regressions, embedded for offline replay.
"""Wave 17B Phase 2: Exact int/Fraction verification for BARRIER_W17B_MOMENT_LP & THM_W17B_SHIFTED_ENERGY.
Safe under `python3 -OB`. Zero binary floats. All failures raise ValueError."""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd, isqrt
from fractions import Fraction as F


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def c5(k):
    return k * (k - 1) * min(5, max(0, k - 2))


def det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def solve_3pt(supp, e0, e1, e2):
    a, b, d = supp
    A = [[F(1), F(1), F(1)], [F(a), F(b), F(d)], [F(a * (a - 1)), F(b * (b - 1)), F(d * (d - 1))]]
    D = det3(A)
    check(D != 0, 'singular moment matrix')
    rhs = [e0, e1, e2]
    probs = []
    for col in range(3):
        M = [row[:] for row in A]
        for r in range(3):
            M[r][col] = rhs[r]
        probs.append(det3(M) / D)
    return probs


def tau(m):
    s = isqrt(m)
    return 2 * sum(1 for d in range(1, s + 1) if m % d == 0) - (1 if s * s == m else 0)


# 1. Exact verification of BARRIER_W17B_MOMENT_LP
c = F(1003, 1000)
mu = 2 * c
z = F(1, 3)
x = mu - z
check(x == F(2509, 1500), 'exact x')
check(x * x == F(6295081, 2250000), 'exact x^2')
check(x ** 3 == F(15794358229, 3375000000), 'exact x^3')

p_127 = solve_3pt((1, 2, 7), F(1), x, x * x)
check(all(q > 0 for q in p_127), '{1,2,7} probabilities must be positive')
check(sum(p_127) == 1, '{1,2,7} mass')
check(sum(q * k for q, k in zip(p_127, (1, 2, 7))) == x, '{1,2,7} mean')
check(sum(q * k * (k - 1) for q, k in zip(p_127, (1, 2, 7))) == x * x, '{1,2,7} second factorial')
ec5_127 = sum(q * c5(k) for q, k in zip(p_127, (1, 2, 7)))
check(ec5_127 > 10 and ec5_127 > x ** 3 + F(2, 5), '{1,2,7} E[C5] > 10 > x^3 + 2/5')

p_014 = solve_3pt((0, 1, 4), F(1), x, x * x)
check(all(q > 0 for q in p_014), '{0,1,4} probabilities must be positive')
check(sum(p_014) == 1 and p_014[2] == x * x / 12, '{0,1,4} exact p_4')
ec5_014 = sum(q * c5(k) for q, k in zip(p_014, (0, 1, 4)))
check(ec5_014 == 2 * x * x and ec5_014 > F(559, 100) and ec5_014 > x ** 3 + F(2, 5), '{0,1,4} E[C5] = 2x^2 > 559/100')
print(f'BARRIER_W17B_MOMENT_LP exact OK: E[C5]={{1,2,7}}={ec5_127.numerator}/{ec5_127.denominator}, {{0,1,4}}=2x^2')

# 2. Exact verification of THM_W17B_SHIFTED_ENERGY steps (Steps 07-15)
# (a) Reduction step: 1003/(1000n) <= 1003/(1000n0) for n0 <= n
for n in (100, 1000):
    for delta in (1, 5, 10):
        n0 = n - delta
        check(F(1003, 1000 * n) <= F(1003, 1000 * n0), 'radius monotonicity')

# (b) Automatic Pi_2=0 and b1+b2+b3=0 on short interval [M, M+M/(4Kn)]
for K, n in ((10, 5), (100, 7)):
    M = 40 * K * n * 100
    A = [1, 4, 17, 29, 53][:n]
    V0 = [M + a for a in A]
    check(max(V0) - min(V0) <= F(M, 4 * K * n), 'short interval')
    for v, u in combinations(V0, 2):
        check(max(v, u) // gcd(v, u) >= 4 * K * n > K * n, 'Pi_2=0')
    # Exhaustive check that small relations satisfy b1+b2+b3=0 and b1*a1+b2*a2+b3*a3=0
    for v1, v2, v3 in combinations(V0, 3):
        a1, a2, a3 = v1 - M, v2 - M, v3 - M
        for b1 in range(-4, 5):
            for b2 in range(-4, 5):
                for b3 in range(-4, 5):
                    if (b1 or b2 or b3) and b1 * v1 + b2 * v2 + b3 * v3 == 0:
                        check(b1 + b2 + b3 == 0 and b1 * a1 + b2 * a2 + b3 * a3 == 0, 'zero sum forced')

# (c) Ratio-height equivalence & bucket moment bounds S2, S3, S4, CS, Step 13
def check_buckets(A, H1):
    n = len(A)
    diam = max(A) - min(A)
    tau_max = max(tau(m) for m in range(1, diam + 1))
    E_A = sum(c * c for c in Counter(x + y for x in A for y in A).values())
    # Count T(A, 2*H1) = distinct ordered triples with H(a1-a3, a2-a3) < 2*H1
    triples = []
    pq_counts = Counter()
    for i in range(n):
        for j in range(n):
            if j == i:
                continue
            for k in range(n):
                if k == i or k == j:
                    continue
                d1 = A[i] - A[k]
                d2 = A[j] - A[k]
                g = gcd(abs(d1), abs(d2))
                h = max(abs(d1), abs(d2)) // g
                if h < 2 * H1:
                    triples.append((A[i], A[j], A[k], g))
                    pq_counts[(d1 // g, d2 // g)] += 1
                    # Verify lambda <= 2*h and h <= lambda via exact bound
                    u1, u2 = d1 // g, d2 // g
                    check(max(abs(u2), abs(-u1), abs(u1 - u2)) <= 2 * h, 'lambda <= 2H')
                    check(u2 * A[i] - u1 * A[j] + (u1 - u2) * A[k] == 0, 'orthogonal vector')
    T = len(triples)
    # Step 13 bound per (p,q)
    check(len(pq_counts) < 16 * H1 * H1, '(p,q) count < 16 H1^2')
    for (p, q), cnt in pq_counts.items():
        check(1 <= abs(p) < 2 * H1 and 1 <= abs(q) < 2 * H1 and p != q, '(p,q) range')
        check(cnt * cnt <= n * E_A, 'Step 13 CS per (p,q)')
    check(T * T <= (16 * H1 * H1) ** 2 * n * E_A, 'Step 13 total bound')

    # Build buckets B_{g, r, j} with |B| >= 3 covering all triples
    buckets = defaultdict(list)
    gs_seen = set()
    for a1, a2, a3, g in triples:
        gs_seen.add(g)
        r = a1 % g
        check(a2 % g == r and a3 % g == r, 'mod g match')
        j = min(a1, a2, a3) // (4 * H1 * g)
        check(4 * H1 * g * j <= max(a1, a2, a3) < 4 * H1 * g * (j + 2), 'window covers triple')
    # Construct FULL bucket collection for all g in gs_seen (conservative superset of all relevant g)
    B_list = []
    for g in sorted(gs_seen):
        by_rj = defaultdict(list)
        for a in A:
            r = a % g
            q = a // (4 * H1 * g)
            by_rj[(r, q)].append(a)
            by_rj[(r, q - 1)].append(a)
        for B in by_rj.values():
            if len(B) >= 3:
                B_list.append((g, B))
    S2 = sum(len(B) ** 2 for _, B in B_list)
    S3 = sum(len(B) ** 3 for _, B in B_list)
    S4 = sum(len(B) ** 4 for _, B in B_list)
    check(S3 >= T, 'S3 >= T(A, 2H1)')
    check(S2 <= 3 * tau_max * n * n, 'S2 <= 3 * tau_max * n^2')
    for g, B in B_list:
        sums = {x + y for x in B for y in B}
        check(len(sums) < 16 * H1, '|B+B| < 16 H1')
        EB = sum(c * c for c in Counter(x + y for x in B for y in B).values())
        check(len(B) ** 4 <= 16 * H1 * EB, '|B|^4 <= 16 H1 E(B)')
    check(S4 <= 32 * H1 * tau_max * (E_A + 3 * n * n), 'S4 <= 32 H1 tau_max (E + 3n^2)')
    check(S3 * S3 <= S2 * S4, 'CS S3^2 <= S2 S4')
    check(T * T <= 96 * tau_max * tau_max * n * n * H1 * (E_A + 3 * n * n), 'combined bucket inequality')
    # Also check the exact elimination exponent using q = T / H1:
    # Step 11: H1 >= q / (16 sqrt(n E)); Step 14: E + 3n^2 >= q^2 H1 / (96 tau^2 n^2)
    # => (E + 3n^2) * sqrt(E) >= q^3 / (1536 tau^2 n^(5/2))
    if T > 0:
        q = F(T, H1)
        lhs_sq = ((E_A + 3 * n * n) ** 2) * E_A
        rhs_sq = (q ** 6) / ((1536 * tau_max * tau_max) ** 2 * (n ** 5))
        check(lhs_sq >= rhs_sq, 'exact elimination inequality')
    return T, S2, S3, S4, E_A

tests = [
    (list(range(1, 13)), 2),
    (list(range(1, 13)), 4),
    ([i * i for i in range(1, 11)], 4),
    ([i * (i + 13) for i in range(1, 13)], 3),
    ([0, 1, 3, 4, 9, 10, 12, 13], 2),
    ([0, 1, 3, 4, 9, 10, 12, 13], 4),
]
for A, H1 in tests:
    A_pos = [a + 1 for a in A] if min(A) == 0 else A
    res = check_buckets(A_pos, H1)
    print(f'Bucket check OK (n={len(A_pos)}, H1={H1}): T={res[0]}, S2={res[1]}, S3={res[2]}, S4={res[3]}, E={res[4]}')

# (d) Exact exponent arithmetic: (7/2) / (3/2) = 7/3 and shell sandwich
check(F(7, 2) / F(3, 2) == F(7, 3), '7/3 exponent')
for gamma in (F(1, 6), F(1, 3), F(1, 2), F(2, 3)):
    check(gamma / 2 <= 1 - gamma, 'shell nonempty for gamma <= 2/3')
for gamma in (F(7, 10), F(4, 5), F(1, 1)):
    check(gamma / 2 > 1 - gamma, 'shell empty for gamma > 2/3')
# Check E <= 3n^2 contradiction: (7/2) - 1 = 5/2 > 2
check(F(7, 2) - 1 == F(5, 2) > 2, 'E <= 3n^2 eliminated')

# (e) Multi-block Vandermonde extension check: S2 <= 3*tau_max*n^2 still holds with block index j
blocks = [[10000 + i for i in range(1, 7)], [50000 + i for i in range(1, 7)]]
n_tot = sum(len(b) for b in blocks)
check(sum(len(b) ** 2 for b in blocks) <= n_tot ** 2, 'multi-block pair count <= n^2')

print('ALL WAVE 17B PHASE 2 EXACT CHECKS PASSED')
check(ec5_127==F(22876567,2250000) and p_127[2]==(x*x-2*x+2)/30,'LP identity')
check(low_s>F(11,10) and 2*z<c,'trim and support constants')
check(12*(1-main-err)-F(2,5)==F(189556666988334238349,3364885121625000000000),'signed slack')
check(F(10,21)-F(3,32)>F(3,8) and F(1,4)-F(1,5)==F(1,20),'fiber estimates')
print('Wave 17B repaired scorecard OK')

# Steps 26-30. All comparisons and determinant orderings are exact.
from itertools import product
from math import prod
for L in (5,12,29,47):
    for U,V in ((1,1),(12,35),(840,143),(2310,30030),(2**14*3**4,2**11*5**7)):
        classes=defaultdict(list)
        for i,j in product(range(1,L+1),repeat=2):
            if gcd(i,j)!=1:
                continue
            for sign in (-1,1):
                k=abs(i+sign*j)
                if not 1<=k<=L:
                    continue
                R,S,T=gcd(i,U),gcd(j,V),gcd(k,V)
                check(gcd(i,k)==gcd(j,k)==1 and gcd(R*S,T)==gcd(R,S)==1,'primitive')
                classes[sign,R,S,T].append((i,j))
                a=j if S<=T else k
                factor=F(gcd(U*a,V*i),gcd(U,V))
                check(factor<=R*min(S,T) and factor**2<=R*R*S*T,'walk cancellation')
        for (_,R,S,T),pts in classes.items():
            pts.sort(key=lambda p:F(p[1],p[0]))
            det=[a*d-b*c for (a,b),(c,d) in zip(pts,pts[1:])]
            check(all(v>0 and v%(R*S*T)==0 for v in det),'determinant modulus')
            check(sum(det)<=2*L*L and (len(pts)-1)*R*S*T<=2*L*L,'triangle area')

# Verify the endpoint reconstruction on every length-three walk of a finite family.
def walk_test(A,L):
    start=tuple(sorted(A[:2]))
    D=start[1]-start[0]
    codes=set()
    raw=defaultdict(set)
    def visit(pair,U,V,seq,directions):
        a,b=pair
        check((b-a)*V==D*U,'walk telescope')
        if len(seq)==3:
            common=gcd(U,V)
            code=(b-a,common,seq,directions)
            check(code not in codes,'injective code')
            codes.add(code)
            raw[b-a,common].add((U,V))
            return
        for z1 in A:
            if z1 in pair:
                continue
            g=gcd(b-a,z1-a)
            i,j,k=(b-a)//g,abs(z1-a)//g,abs(z1-b)//g
            if max(i,j,k)>L:
                continue
            S,T=gcd(j,V),gcd(k,V)
            w,h=(a,j) if S<=T else (b,k)
            check(gcd(U*h,V*i)<=gcd(U,V)*gcd(i,U)*min(S,T),'actual walk cancellation')
            visit(tuple(sorted((w,z1))),U*h,V*i,seq+((i,h),),directions+((w==a,z1>w),))
    visit(start,1,1,(),())
    check(len(codes)>10 and all(len(s)==1 for s in raw.values()),'endpoint and gcd recover products')

walk_test(list(range(-4,5)),8)
walk_test([10**150*lcm(*range(1,10))//j for j in range(1,10)],20)

def trace_test(G,W,r):
    # Sum of powers of the Gram matrix and independent product-decomposition count.
    G=tuple(sorted(G))
    M=[[W//(max(a,b)//gcd(a,b)) for b in G] for a in G]
    f=Counter(a*i for a in G for i in range(1,W+1))
    check(sum(map(sum,M))==sum(v*v for v in f.values()),'Gram sum')
    A=M
    for _ in range(1,r):
        A=[[sum(x*y for x,y in zip(row,col)) for col in zip(*M)] for row in A]
    tr=sum(A[i][i] for i in range(len(G)))
    fact=Counter(prod(w) for w in product(range(1,W+1),repeat=r))
    check(tr<=len(G)*sum(v*v for v in fact.values())<=len(G)*W**r*max(fact.values()),'closed products')
    check(sum(map(sum,M))**r<=len(G)**r*tr,'Gram trace')
for G in ([1,2,3,5,6,10,30],[10**120*j for j in (2,3,7,9,21,63)]):
    for r in (2,3,4):
        trace_test(G,9,r)

def energy(A):
    return sum(v*v for v in Counter(a-b for a in A for b in A).values())

def reduced(a,b,c):
    g=gcd(b-a,c-a)
    return g,(max(a,b,c)-min(a,b,c))//g

def windows(A,L,Q,minimum):
    A=sorted(A)
    W=8*L
    # Only steps witnessed by a distinct pair within W positions can matter.
    steps={d//i for x,y in combinations(A,2) for d in (y-x,) for i in range(1,W) if d%i==0}
    buckets=defaultdict(list)
    for g in steps:
        for x in A:
            j=x//(4*L*g)
            for t in (j,j-1):
                buckets[g,x%g,t].append(x)
    buckets={key:vals for key,vals in buckets.items() if len(vals)>=minimum}
    counts=Counter()
    pair_mult=Counter()
    through=defaultdict(set)
    total=0
    for (g,r,j),vals in buckets.items():
        k=len(vals)
        for x in vals:
            through[x].add(g)
        pair_mult.update(permutations(vals,2))
        positions=[(v-r)//g-4*L*j for v in vals]
        check(0<=min(positions)<=max(positions)<W,'window')
        subtotal=0
        for u in range(1,W//Q+1):
            cells=defaultdict(list)
            for pos,v in zip(positions,vals):
                cells[pos%u,pos//(u*Q)].append(v)
            check(len(cells)*Q<=2*W,'cell count')
            m=sum(len(b)*(len(b)-1)*(len(b)-2) for b in cells.values())
            check(m*Q*(2*W)**2>=max(0,k*Q-4*W)**3,'cell convexity')
            subtotal+=m
            for b in cells.values():
                for tri in combinations(b,3):
                    check(reduced(*tri)[1]<Q,'small affine height')
                    counts[tri]+=1
        if k*Q>=8*W:
            check(subtotal*64*W>=k**3*Q,'subdivision gain')
        total+=subtotal
    check(6*sum(counts.values())==total,'ordered count')
    for x in A:
        G=through[x]
        f=Counter(g*i for g in G for i in range(1,W+1))
        check(len(G)*(minimum-1)<=sum(f[abs(x-y)] for y in A if y!=x),'step incidence')
        check(all(pair_mult[x,y]<=2*f[abs(x-y)] for y in A if y!=x),'pair multiplicity')
    # When the diameter is small include every light and heavy window.
    if minimum==3 and A[-1]-A[0]<=500:
        bound=max(tau(t) for t in range(1,A[-1]-A[0]+1))
        orders=Counter(reduced(*tri)[1] for tri in combinations(A,3))
        TL=sum(v for h,v in orders.items() if h<=L)
        TQ=sum(v for h,v in orders.items() if h<=Q)
        light=sum(len(b)**3 for b in buckets.values() if len(b)*Q<8*W)
        heavy=sum(len(b)**3 for b in buckets.values() if len(b)*Q>=8*W)
        n=len(A)
        check(6*TL<=light+heavy and sum(len(b)**2 for b in buckets.values())<=3*bound*n*n,'window cover')
        check(light*Q<=24*W*bound*n*n and heavy*Q<=768*W*bound**2*TQ,'light and heavy transfer')
        check(all(v<=2*bound**2 for v in counts.values()),'g and gu multiplicity')
        check(TL*Q<=L*(32*bound*n*n+1024*bound**2*TQ),'scale transfer')
        check(TL**4<=(8224*L*bound**2)**4*n**5*energy(A),'interpolation')
    T=0
    mult=0
    tauW=max(map(tau,range(1,W+1)))
    for a,b,c in combinations(A,3):
        g,h=reduced(a,b,c)
        if h<=L:
            j=a//(4*L*g)
            if minimum<=3:
                check({a,b,c}<=set(buckets[g,a%g,j]),'cover')
        if h<=Q:
            T+=1
            for x,y,z1 in permutations((a,b,c)):
                check(counts[a,b,c]<=tauW*pair_mult[x,y],'repetition bound')
                mult+=pair_mult[x,y]
    check(T*T<=(4*Q*Q)**2*len(A)*energy(A),'ternary bound')
    check(total<=tauW*mult and mult**2<=6*T*4*Q*Q*sum(v*v for v in pair_mult.values()),'multiplicity CS')

for A,_ in o.CANONICAL_SETS.values():
    windows(A,4,4,3)
windows([10**140*i-10**180 for i in range(16)],4,4,3)
windows([lcm(*range(1,22))//i for i in range(1,22)],5,5,3)
windows(range(80),10,10,3)
windows(range(80),10,10,64)
check(24*8==6*32 and 64*12*8==6*1024 and 32+1024*4*2==8224,'transfer constants')
check(4*F(5,4)==5 and 8-5==3,'interpolation exponent')

# In units of δ. The input exponent is γ=100δ.
check(50-1>9>8 and F(2-6,2)==-2 and -8+6<-1,'pruning exponents')
check(F(16+4*9-50,2)<9-1,'small triple CS contradiction')
check(F(1,4)>F(18,100) and 8*128==1024,'fixed slack')

# Steps 39 and 41. Weighted examples with mixed signs and collisions.
for weights in ((1,2,3,1,2,3),(-2,2,1,3,-1,2)):
    A=[7,14,23,38,50,63]
    Y=[F(v,d) for v,d in zip(A,weights)]
    scale=lcm(*(y.denominator for y in Y))
    B=[int(y*scale) for y in Y]
    check(energy(set(B))<=len(set(weights))**4*energy(A),'projected energy')
    for I in combinations(range(len(A)),3):
        if len({B[i] for i in I})<3:
            continue
        vals=[A[i] for i in I]
        ds=[weights[i] for i in I]
        b=[vals[(i+1)%3]*ds[(i+2)%3]-vals[(i+2)%3]*ds[(i+1)%3] for i in range(3)]
        h=gcd(*b)
        check(h>0 and all(sum(x*y for x,y in zip(v,b))==0 for v in (vals,ds)),'projection kernel')
        check(reduced(*(B[i] for i in I))[1]<=max(map(abs,b))//h*max(map(abs,ds)),'projected height')
for m in range(2,10):
    for positives in range(1,m):
        check(min(positives,m-positives)<=4,'minority sign bound')
for n in (27,100,10**6):
    L=10**9*n
    M=(5*L-1)*n-25*L
    offsets=list(range(1,6))+list(range(n-4,n+1))
    coeff=[L]*5+[-L]*4+[1-L]
    check(M>4*L*n and len(set(offsets))==10,'short shift')
    check(gcd(*coeff)==1 and sum(coeff)==1 and max(map(abs,coeff))==L,'arity ten')
    check(sum((M+i)*b for i,b in zip(offsets,coeff))==0,'non-affine relation')
print('Wave 19A exact finite regressions passed. Asymptotic deductions are in blueprint.md.')
PY
python3 -OB verify_phase2.py
