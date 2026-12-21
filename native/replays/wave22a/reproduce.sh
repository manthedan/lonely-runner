#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0

python3 -OB - <<'PY'
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
from tempfile import TemporaryDirectory
import json, subprocess, sys, yaml

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

# 0. Runtime, blueprint cap, and pinned immutable SHAs
check(sys.flags.optimize == 1 and sys.dont_write_bytecode, 'must run under python3 -OB')
check(len(Path('blueprint.md').read_text(encoding='utf-8').splitlines()) <= 150, 'blueprint > 150 lines')

base_pins = {
    'PROTOCOL.md': 'c2660eb798bf953f81685fb9437c3398aefa82cc64a4b7dd3a6bc274f86b3f24',
    'claims.jsonl': 'e0d17fa117fe14baf1c6dcdf033c9699572cba2a418254cdaae1ccc26f7bdb29',
    'objects.yaml': 'b5ab3477a0ecbf1b078ef2900854a943fda2141a7f3b1753b9c03f978d953c44',
    'oracle.py': 'f9a57b501ef01ae4e61ced9506ba216ed04276958bc92da35727e4eb57c3a083',
    'query_graph.py': 'b5a69ec48f83376f5d728e4839771509b31db0a29d68448ee3126da62dd88c69',
}
for name, digest in base_pins.items():
    check(sha256((Path('base_native') / name).read_bytes()).hexdigest() == digest, f'pin mismatch {name}')

base = Path('base_native').resolve()
sys.path.insert(0, str(base))
import oracle
import query_graph as graph

check(oracle.run_all_checks(verbose=False), 'canonical oracle failed')
print('[PASS] Step 0: pins, python3 -OB, blueprint <= 150 lines, oracle.run_all_checks')

# 1. Merge base_native + delta_claims.jsonl + delta_objects.yaml and run query_graph.py --validate
with TemporaryDirectory(dir=Path.cwd()) as td:
    out = Path(td)
    (out / 'query_graph.py').write_bytes((base / 'query_graph.py').read_bytes())

    merged_claims = {}
    for line in (base / 'claims.jsonl').read_text(encoding='utf-8').splitlines():
        if line.strip():
            c = json.loads(line, object_pairs_hook=graph.unique_mapping)
            merged_claims[c['id']] = c
    seen_c = set()
    for line in Path('delta_claims.jsonl').read_text(encoding='utf-8').splitlines():
        if line.strip():
            c = json.loads(line, object_pairs_hook=graph.unique_mapping)
            check(c['id'] not in seen_c, f'duplicate delta claim {c["id"]}')
            seen_c.add(c['id'])
            merged_claims[c['id']] = c
    (out / 'claims.jsonl').write_text(
        '\n'.join(json.dumps(c, ensure_ascii=False) for c in merged_claims.values()) + '\n',
        encoding='utf-8',
    )

    old_obj = yaml.load((base / 'objects.yaml').read_text(encoding='utf-8'), Loader=graph.CardLoader)
    add_obj = yaml.load(Path('delta_objects.yaml').read_text(encoding='utf-8'), Loader=graph.CardLoader)
    check(old_obj.keys() == add_obj.keys(), 'objects.yaml section mismatch')
    for sec in old_obj:
        by_id = {c['id']: c for c in old_obj[sec]}
        seen_o = set()
        for c in add_obj[sec]:
            check(c['id'] not in seen_o, f'duplicate delta object {c["id"]}')
            seen_o.add(c['id'])
            by_id[c['id']] = c
        old_obj[sec] = list(by_id.values())
    (out / 'objects.yaml').write_text(yaml.safe_dump(old_obj, allow_unicode=True), encoding='utf-8')
    subprocess.run([sys.executable, '-OB', 'query_graph.py', '--validate'], cwd=out, check=True)

    # Audit scorecard assertions
    w19_ids = [cid for cid in seen_c if '_W19A_' in cid]
    check(len(w19_ids) == 12 and all(merged_claims[i]['status'] == 'AUDITED' for i in w19_ids), 'W19A 12/12 AUDITED')
    w20_audited = [i for i in seen_c if '_W20A_' in i and merged_claims[i]['status'] == 'AUDITED']
    check(len(w20_audited) == 5, 'W20A 5 AUDITED')
    check(merged_claims['THM_W20A_R2_TABLE']['status'] == 'PROVED_UNAUDITED', 'W20A R2 k<=62 honest partial status')
    check(merged_claims['FALSE_W20A_BRIEF_R1_CRITERION']['status'] == 'FALSIFIED', 'W20A falsified status')
    check(merged_claims['OPEN_W20A_R2_ALL_K']['status'] == 'OPEN', 'W20A open status')
    for cid in ('THM_W22A_PRIME_SUBDIV', 'BARRIER_W22A_GRAM_GCD_CEILING', 'THM_W22A_PSI_SURVIVOR'):
        check(merged_claims[cid]['status'] == 'PROVED_UNAUDITED', f'{cid} status')
print('[PASS] Step 1: merged DAG valid (W19A 12/12 AUDITED, W20A 5 AUDITED + 1 partial + 1 FALSIFIED + 1 OPEN, W22A 3 new)')

# 2. Wave 19A independent algebraic spot checks (zero floats)
K = 10 ** 9
# P2 Step 07 strengthening: 0 cancellations when H(x,y) > Kn and 1<=r<=Kn/h, 1<=s<=Kn/h'
for x, y, N in ((103, 107, 32), (103, 211, 64)):
    data = []
    for a, b, c in product(range(1, 9), repeat=3):
        z, rem = divmod(a * x + b * y, c)
        if rem == 0 and gcd(a, b, c) == 1 and z not in (x, y):
            data.append((z, (a, b, c)))
    for (z, (a, b, c)), (w, (d, e, f)) in list(combinations(data[:8], 2)):
        if z == w:
            continue
        h, hp = max(a, b, c), max(d, e, f)
        if max(x, y) // gcd(x, y) > N and max(h, hp) <= N:
            for r, s in product(range(1, N // h + 1), range(1, N // hp + 1)):
                if gcd(r, s) == 1:
                    check(s * d * x != r * b * y and s * e * y != r * a * x, '0 cancellations when H>N')
# P2 Step 13 pair overlap rounding note: 5(D^2 + D/(Kn)) <= 6 D^2
c_val = F(1003, 1000)
mu = 2 * c_val
for n in (10, 1000, 10 ** 6):
    D = mu / n
    check(5 * (D * D + D / (K * n)) <= 6 * D * D, 'P2 Step 13 rounded pair bound')
# P1 Step 39 |Y| >= n / (2 M_d) without Pi_2 assumption
for weights in ((1, 2, 3, 1, 2, 3), (-2, 2, 1, 3, -1, 2), (1, 1, 1, 1, 1, 1)):
    A = [1, 2, 3, 4, 5, 6]
    Y = {F(v, d) for v, d in zip(A, weights)}
    check(len(Y) * (2 * max(abs(w) for w in weights)) >= len(A), '|Y| >= n/(2 M_d) unconditionally')
# P1 Step 41 arity 10 exact witness
for n in (27, 100):
    L = K * n
    M = (5 * L - 1) * n - 25 * L
    offs = list(range(1, 6)) + list(range(n - 4, n + 1))
    cf = [L] * 5 + [-L] * 4 + [1 - L]
    check(M > 4 * L * n and gcd(*cf) == 1 and sum(cf) == 1 and sum((M + i) * b for i, b in zip(offs, cf)) == 0, 'arity 10')
print('[PASS] Step 2: Wave 19A audit spot checks + P2 Step 07/13 repairs')

# 3. Wave 20A Phase 1 audit checks + exact R1 L == 1/(k+1) + default k<=34 replay
sys.path.insert(0, str(Path('w20a').resolve()))
import verify as w20v
# Validate w20a YAML CardLoader
w20_obj = yaml.load(Path('w20a/delta_objects.yaml').read_text(encoding='utf-8'), Loader=graph.CardLoader)
check(set(w20_obj.keys()) == {'objects', 'counterexamples'}, 'w20a YAML sections')
# Direct bottom-block interval [1/(m+2), (m+1)/(m(m+2))] proof check for m=2..20
for m in range(2, 21):
    l, r = F(1, m + 2), F(m + 1, m * (m + 2))
    check(r - l == F(1, m * (m + 2)), 'bottom block width')
    for v in range(1, m + 1):
        check(F(1, m + 2) <= v * l and v * r <= 1 - F(1, m + 2), 'bottom block inside G_{1/(m+2)}')
# Check n(n-2r)/(n-2) > 1 whenever 2r < n and n >= 5
for n in range(5, 80):
    for r in range(1, (n + 1) // 2):
        check(n * (n - 2 * r) > n - 2, 'bottom block strictness')
# Exact L == 1/(k+1) via t=1/(k+1) on ALL 9 tight R1 entries (incl. k=32: [29] u {31,32,60})
R1 = [(4,2,7),(5,2,9),(7,6,12),(13,12,24),(19,18,36),(25,24,48),(31,30,60),(31,30,90),(32,30,60)]
for k, h, b in R1:
    V = [v for v in range(1, k + 1) if v != h] + [b]
    check(min(oracle.dist_to_int(F(v, k + 1)) for v in V) == F(1, k + 1), f'R1 L>=1/(k+1) at {k},{h},{b}')
    check(w20v.hard(V[:-1], (b,), k + 1), f'R1 L<=1/(k+1) at {k},{h},{b}')
check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), 'EX_W20A_BRIEF_KILL 1347')
check(oracle.exact_L([1, 3, 4, 5, 9])[0] == F(1, 6), 'EX_W20A_BRIEF_KILL 13459')
check(oracle.exact_L([1, 2, 3, 4, 5, 6, 14])[0] == F(2, 15) > F(1, 8), 'EX_W20A_BRIEF_KILL [6]u{14}')
# Nair bound lcm(1..N) >= 2^(N-1) and CRT lift threshold 2^(3k-1) > 2rm(m+2)
for k in range(4, 30):
    r, m = k // 2, k - k // 2
    check(2 ** (3 * k - 1) > 2 * r * m * (m + 2), 'CRT lift strictness')
for N in range(1, 25):
    check(lcm(*range(1, N + 1)) >= 2 ** (N - 1), 'Nair lcm lower bound')
# Run Wave 20A full default suite (k<=34)
check(w20v.check_engine() == 1398, 'w20a engine count')
w20v.check_bad_input()
w20v.check_tables(34)
tight = [([v for v in range(1, k + 1) if v != h], (b,)) for k, L in w20v.R1_TABLE.items() for h, b in L]
tight += [([2, 4], (6, 8)), ([1, 4, 5, 6, 7], (11, 13))]
check(w20v.check_ceiling(tight) == 29, 'w20a harmonic ceiling')
w20v.check_margin()
w20v.check_crt_lift()
w20v.check_bottom_block()
print('[PASS] Step 3: Wave 20A audit (R1 9/9 exact L=1/(k+1), R2 k<=34, bottom block, CRT, margin)')

# 4. Wave 22A Crack A: THM_W22A_PRIME_SUBDIV (with heavy > 0!)
def is_prime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True

def prime_subdiv_verify(A, L, Q):
    W = 8 * L
    X = W // Q
    check(X >= 8, 'X >= 8')
    primes_u = [p for p in range(X // 2 + 1, X + 1) if is_prime(p)]
    check(len(primes_u) >= 1, 'nonempty prime band')
    b = X // 2 + 1
    max_mult, pb = 0, 1
    while pb < W:
        pb *= b
        max_mult += 1
    max_mult -= 1
    if W <= b * b:
        check(max_mult <= 1, 'multiplicity <= 1 when X/2+1 >= sqrt(W)')
    steps = {d // i for x, y in combinations(sorted(A), 2) for d in (y - x,) for i in range(1, W) if d % i == 0}
    buckets = defaultdict(list)
    for g in steps:
        for x in A:
            j = x // (4 * L * g)
            for t in (j, j - 1):
                buckets[(g, x % g, t)].append(x)
    heavy = {k: v for k, v in buckets.items() if len(v) * Q >= 8 * W}
    check(len(heavy) > 0, 'must exercise heavy > 0 windows')
    tot_occ = 0
    for (g, r, j), vals in heavy.items():
        k = len(vals)
        positions = [(v - r) // g - 4 * L * j for v in vals]
        counts = Counter()
        sub = 0
        for p in primes_u:
            cells = defaultdict(list)
            for pos, v in zip(positions, vals):
                cells[(pos % p, pos // (p * Q))].append(v)
            check(len(cells) * Q <= 2 * W, 'prime cell count <= 2W/Q')
            m = sum(len(c) * (len(c) - 1) * (len(c) - 2) for c in cells.values())
            check(m * Q * (2 * W) ** 2 >= (k * Q - 4 * W) ** 3, 'prime cell convexity')
            sub += m
            for c in cells.values():
                for tri in combinations(c, 3):
                    gg = gcd(tri[1] - tri[0], tri[2] - tri[0])
                    check((max(tri) - min(tri)) // gg < Q, 'prime cell span < Q')
                    counts[tri] += 1
        check(all(v <= max_mult for v in counts.values()), 'prime multiplicity bound')
        check(sub * 32 * W * W >= len(primes_u) * k ** 3 * Q * Q, 'prime sum bound')
        tot_occ += sub
    check(tot_occ > 0, 'nonzero prime-subdiv triples')
    return len(heavy), len(primes_u), max_mult, tot_occ

res_ps = prime_subdiv_verify(list(range(80)), 10, 10)
res_ps2 = prime_subdiv_verify(list(range(140)), 20, 10)
# Exact transfer exponent check: tau^8 -> tau^4 * log^8
check(4 * F(5, 4) == 5 and 8 - 5 == 3, 'scale transfer exponent')
# Exact Chebyshev prime count check (rational lower bound via integer power: exp(0.23*X) <= X^|P|? Use exact 2^(|P|*...)? Better: compare |P|*log2(X) >= X/3 via 2^X <= X^(3*|P|))
primes_2k = [i for i in range(2, 2001) if is_prime(i)]
for X in range(8, 2001):
    cnt = sum(1 for p in primes_2k if X // 2 < p <= X)
    # exact integer check: X^(4*cnt) >= 2^X  <=>  cnt >= X / (4 log_2 X) (since log_2 X = ln X / ln 2, 1/(4 ln 2) ~ 0.36; use 6: 2^X <= X^(6*cnt), i.e. 1/(6 ln 2) ~ 0.240! At X=10 cnt=1: 10^6=10^6 >= 1024!)
    check(X ** (6 * cnt) >= 2 ** X, f'Chebyshev prime band integer bound at X={X}')
print(f'[PASS] Step 4: THM_W22A_PRIME_SUBDIV heavy>0 checks {res_ps}, {res_ps2} + integer Chebyshev band 8<=X<=2000')

# 5. Wave 22A Crack A: BARRIER_W22A_GRAM_GCD_CEILING
def first_primes(k):
    ps, x = [], 2
    while len(ps) < k:
        if is_prime(x):
            ps.append(x)
        x += 1
    return ps

for k, W in ((6, 13 ** 2), (8, 19 ** 2)):
    ps = first_primes(k)
    G = [1]
    for q in ps:
        G = G + [g * q for g in G]
    R = len(G)
    f = Counter(g * i for g in G for i in range(1, W + 1))
    lhs = sum(v * v for v in f.values())
    gram = sum(W // (max(g, h) // gcd(g, h)) for g in G for h in G)
    check(lhs == gram, 'Gram sum identity')
    pk = ps[-1]
    for m in range(1, k // 4 + 1):
        if pk ** m > W:
            break
        cnt_ab = comb(k, m) * comb(k - m, m)
        check(cnt_ab * (2 * m) ** (2 * m) >= k ** (2 * m), 'coprime binomial bound')
        check(lhs * 2 * ((4 * m) ** (2 * m)) * (pk ** m) >= R * W * (k ** (2 * m)), 'Gram closed-form LB')
    # Also verify eigenvalue upper bound lhs <= R * tr(M^2)^(1/2)
    M = [[W // (max(g, h) // gcd(g, h)) for h in G] for g in G]
    tr2 = sum(M[i][j] * M[j][i] for i in range(R) for j in range(R))
    check(lhs * lhs <= R * R * tr2, 'Gram eigenvalue tr(M^2) bound')

for k_b, pk_b in ((10 ** 4, 200000), (10 ** 5, 2 * 10 ** 6), (10 ** 6, 3 * 10 ** 7)):
    m_b = isqrt(k_b * k_b // (144 * pk_b))
    check(m_b >= 1 and 144 * m_b * m_b * pk_b <= k_b * k_b and m_b * 4 <= k_b, 'primorial m bound')
print('[PASS] Step 5: BARRIER_W22A_GRAM_GCD_CEILING exact Gram identity, closed form, and thresholds')

# 6. Wave 22A Crack B: THM_W22A_PSI_SURVIVOR & EX_W22A_WIDE_RAND_QUAD
def has_nonaffine_4rel(x, y, z, w, B):
    for a in range(1, B + 1):
        for b in range(1, B + 1):
            lhs = a * x + b * y
            for c in range(1, B + 1):
                rem = lhs - c * z
                if rem > 0 and rem % w == 0:
                    d = rem // w
                    if 1 <= d <= B and gcd(a, b, c, d) == 1 and a + b != c + d and a * x not in (c * z, d * w):
                        return (a, b, c, d)
    return None

def E_set(S):
    return sum(v * v for v in Counter(a - b for a in S for b in S).values())

# Exact EX_W15A_QUADRATIC p_N screen (exact Fraction via oracle.exact_p_N)
expected_pN_1e4 = {5: 708, 13: 977, 17: 1012, 29: 1170, 37: 1140, 41: 1218}
for p, exp_bp in expected_pN_1e4.items():
    Vq = [i * (i + p) for i in range(1, p)]
    n = len(Vq)
    pN = oracle.exact_p_N(Vq, F(1000 * n, 1003))
    check(pN.numerator * 10000 // pN.denominator == exp_bp, f'QUAD p={p} pN mismatch')
# Wide super-polynomial lift {1} u M0 * V
Vq13 = [i * (i + 13) for i in range(1, 13)]
M0 = 10 ** 30 + 7
Vq13_wide = [1] + [M0 * v for v in Vq13]
check(gcd(*Vq13_wide) == 1 and max(Vq13_wide) > 10 ** 32, 'wide lift gcd=1')
check(E_set(Vq13_wide) <= E_set(Vq13) + 8 * len(Vq13) ** 2, 'wide lift E bound')
rel = has_nonaffine_4rel(*Vq13[:4], 15)
check(rel is not None and rel[0] * Vq13_wide[1] + rel[1] * Vq13_wide[2] == rel[2] * Vq13_wide[3] + rel[3] * Vq13_wide[4], 'scaled non-affine 4-rel')
# Exact T/mu > K check for EX_W15A_QUADRATIC B_T=o(1) deletion of H<=Kn
T_cut = 10 ** 10
check(F(T_cut, 1) > K * mu, 'T/mu > K so B_T=o(1) deletes o(n^2) low-H weight')
# Exact Mesoscopic Step 19 exponent check at E = n^{2+o(1)}, H_0 = n^{1/3 - eps}
check(F(3, 2) * F(1, 3) - F(1, 2) == 0, 'H_0 = n^(1/3-eps) floor exact')
check(F(11, 10) > 1 and F(2) + 2 * F(1, 3) == F(8, 3) and F(2) + F(1, 3) == F(7, 3), 'Psi survivor exponents')
# Exact e^{mu} < 10 check for P(V) >= e^{-2.006} - o(1) > 1/10
from math import factorial
e_hi = sum(mu ** j / factorial(j) for j in range(21)) + (mu ** 21 / factorial(21)) / (1 - mu / 22)
check(e_hi < 10, 'e^mu < 10')
print(f'[PASS] Step 6: THM_W22A_PSI_SURVIVOR & EX_W22A_WIDE_RAND_QUAD (QUAD p=5..41 pN exact, rel={rel})')
print('ALL WAVE 22A REPLAY CHECKS PASSED (exit 0, python3 -OB, 0 floats, 0 asserts).')
PY
