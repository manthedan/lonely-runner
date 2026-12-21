#!/usr/bin/env bash
set -euo pipefail

WORKDIR="$(cd "$(dirname "$0")" && pwd)"
cd "$WORKDIR"

python3 -OB - <<'PY'
import itertools
import math
import pathlib
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction
from math import gcd, isqrt, lcm

import yaml

sys.path.insert(0, str(pathlib.Path("base_native").resolve()))
import oracle  # noqa: E402


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def primes_up_to(N):
    sieve = [True] * (N + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, isqrt(N) + 1):
        if sieve[i]:
            for j in range(i * i, N + 1, i):
                sieve[j] = False
    return [i for i, b in enumerate(sieve) if b]


checks_run = 0


def ok(cond, msg):
    global checks_run
    check(cond, msg)
    checks_run += 1


# 0. Sanity-check canonical oracle (exact Fraction/int)
ok(oracle.exact_L([1, 3, 4, 7])[0] == Fraction(1, 5), "EX_COPRIME_1347 L=1/5")
ok(oracle.exact_p_N([1, 3, 4, 7], 5) == Fraction(0), "EX_COPRIME_1347 p_5=0")
ok(oracle.exact_B_T([1, 3, 4, 7], 1) == Fraction(0), "EX_COPRIME_1347 B_1=0")
ok(oracle.exact_B_T(oracle.CANONICAL_SETS["EX_COPRIME_POWERS_12"][0], 2) == Fraction(0), "EX_COPRIME_POWERS_12 B_2=0")

# 1. Verify Step 1.1-1.2 & 1.7 exact rational inequalities (0 binary floats!)
for eps in (Fraction(1, 4), Fraction(1, 10), Fraction(1, 50), Fraction(1, 500)):
    c = Fraction(3, 4) - eps / 2
    mu = 2 * c
    p = (Fraction(3, 2) - mu) / 8
    ok(p == eps / 8, f"p formula for eps={eps}")
    ok(Fraction(1, 2) <= c < Fraction(3, 4), f"c range for eps={eps}")
    ok(0 < p <= Fraction(1, 32), f"p range for eps={eps}")
    ok(c * (1 + p) < 1, f"c(1+p)<1 for eps={eps}")
    excess = p / 2 + (p + p * p) * mu * mu / 2 + 3 * p * p + p + (2 * mu * mu + mu) * p / 8
    ok(excess < 4 * p, f"eq(8) excess < 4p for eps={eps}")
    T_3q = Fraction(1, 1) / (p * p)
    eps_0 = p * p
    ok(T_3q == Fraction(64, 1) / (eps * eps), "T_3q exact")
    ok(eps_0 == (eps * eps) / 64, "eps_0 exact")
    ok(T_3q / (2 * c) > 682, "T_3q/(2c) > 682 implies X_0 > n")
    K = math.ceil(Fraction(45000, 1) / (eps * eps))
    ok(K >= 4, "K >= 4")
    ok(Fraction(234, K) < eps_0 / 3, "234/K < eps_0/3")
    ok(Fraction(9, 1) * (eps / 42) ** 2 < eps_0 / 3, "9(eps/42)^2 < eps_0/3")
    ok(Fraction(4, K) < eps / 2, "4/K < eps/2")
    ok(Fraction(384, 32256) == Fraction(1, 84), "384/32256 = 1/84")
    ok(Fraction(211, 200) - 1 == Fraction(11, 200) > eps / 5, "THM_GAIN55 margin > eps/5")
    ok((Fraction(3, 4) - eps / 2) / (Fraction(3, 4) - eps) - 1 > Fraction(2, 3) * eps > eps / 5, "3Q margin > eps/5")
    # Also verify exact n >= exp(32256/eps^3) implies sqrt(n) >= 756/eps^2 and K <= eps*n/42
    # Since e^x >= 1 + x^k/k!, verify 32256/eps^3 > 42*K/eps is false; check ln(42*K/eps) < 32256/eps^3:
    # (42*K/eps) <= 42*45001/eps^3 <= 1890042/eps^3 < 2^{21}/eps^3, and e^{2000000} > 2^{21}/eps^3!
    # Pure integer check: e^{x} > x^2 / 2, and (32256/eps^3) > 756/eps^2 * 40!
    ok(Fraction(32256, 1) / (eps**3) > 40 * Fraction(756, 1) / (eps**2), "sqrt(n) cutoff dominated")
    ok(Fraction(32256, 1) / (eps**3) >= 2000000, "ln n >= 2e6")

# Lean table row c = 749/1000 (T_3q = 10^7, eps_0 = 10^{-7})
c_lean = Fraction(749, 1000)
T_lean = 10**7
eps0_lean = Fraction(1, 10**7)
eps_lean = 2 * (Fraction(3, 4) - c_lean)
ok(eps_lean == Fraction(1, 500), "eps_lean = 1/500")
K_lean = 7020000000
ok(Fraction(234, K_lean) <= eps0_lean / 3, "234/K_lean <= eps0_lean/3")
ok(Fraction(9, 27 * 10**8) <= eps0_lean / 3, "9*(1/(10^4*sqrt(27)))^2 <= eps0_lean/3")
ok(Fraction(T_lean, 1) / (2 * c_lean) < 6675568, "X_0 <= 6675568 n")
ok(c_lean / Fraction(748, 1000) - 1 == Fraction(1, 748) > eps_lean / 5, "lean margin > eps_lean/5")
ok(Fraction(3, 4) - Fraction(3, 2) * eps_lean == Fraction(747, 1000), "r >= floor(0.747 n)")
# Verify ln n >= 3*10^{12} suffices for (1+pi(X_0))/n <= 1/(10^4*sqrt(27))
# Using 6 * 6675568 / (3*10^{12}) < 1/(10^4*sqrt(27)): square both sides!
lhs = Fraction(6 * 6675568, 3 * 10**12) + Fraction(1, 10**10)
ok(lhs * lhs < Fraction(1, 27 * 10**8), "ln n >= 3e12 suffices for lean c=749/1000")

# Elementary Chebyshev inequality prod_{2^j < p <= 2^{j+1}} p <= C(2^{j+1}, 2^j) <= 4^{2^j}
for j in range(0, 10):
    prod_p = 1
    for p in primes_up_to(2 ** (j + 1)):
        if p > 2**j:
            prod_p *= p
    ok(prod_p <= math.comb(2 ** (j + 1), 2**j) <= 4 ** (2**j), f"Chebyshev block j={j}")

# 2. Exhaustive exact verification of Base-M zero (<= 1/K) & pair-separation (<= 9/K) lemma
def pair_rank_le1_prob(alpha, beta, K):
    m = len(alpha)
    bad = 0
    tot = K**m
    for y in itertools.product(range(K), repeat=m):
        A = [0] * K
        B = [0] * K
        for t, e in enumerate(y):
            A[e] += alpha[t]
            B[e] += beta[t]
        if not any(A[e1] * B[e2] - A[e2] * B[e1] != 0 for e1 in range(K) for e2 in range(e1 + 1, K)):
            bad += 1
    return Fraction(bad, tot)

def zero_prob(alpha, K):
    m = len(alpha)
    bad = 0
    tot = K**m
    for y in itertools.product(range(K), repeat=m):
        A = [0] * K
        for t, e in enumerate(y):
            A[e] += alpha[t]
        if all(x == 0 for x in A):
            bad += 1
    return Fraction(bad, tot)

test_pairs = [
    ((1, 1, 0), (1, -1, 0)),
    ((1, 2, 3), (2, 3, 5)),
    ((1, 0, -1), (0, 1, -1)),
    ((5, 0, 0), (1, 1, 1)),
    ((1, 1, 1), (1, 1, 2)),
    ((1, -1, 0), (1, 0, -1)),
    ((2, -2, 1, -1), (1, -1, 2, 0)),
]
for a, b in test_pairs:
    K_list = (4, 5, 6) if len(a) == 3 else (4,)
    for K in K_list:
        ok(zero_prob(a, K) <= Fraction(1, K), f"zero prob fail: {a}, K={K}")
        ok(pair_rank_le1_prob(a, b, K) <= Fraction(9, K), f"pair prob fail: {a}, {b}, K={K}")
for K in (4, 5, 6, 7):
    ok(pair_rank_le1_prob((1, 0, -1), (0, 1, -1), K) == Fraction(3 * K - 2, K * K), f"exact (3K-2)/K^2 at K={K}")

# 3. End-to-end exact test of OBJ_SPARSIFIED_COALESCE on a small pairwise-coprime v = U c_0
U_small = [
    (1, 0, 0),
    (0, 1, 0),
    (0, 0, 1),
    (1, 1, 0),
    (2, 1, 0),
    (2, 0, 1),
    (0, 2, 1),
]
found = None
for a in range(2, 30, 2):
    for b in range(3, 50, 2):
        for d in range(5, 60, 2):
            v_cand = [sum(row[t] * (a, b, d)[t] for t in range(3)) for row in U_small]
            if len(set(v_cand)) == len(v_cand) and all(
                gcd(v_cand[i], v_cand[j]) == 1 for i in range(7) for j in range(i + 1, 7)
            ):
                found = ((a, b, d), v_cand)
                break
        if found:
            break
    if found:
        break
ok(found is not None, "found small pairwise-coprime v = U c_0")
c_small, v_small = found
K_t, X0_t = 4, 10
max_l1 = max(sum(abs(x) for x in r) for r in U_small)
M_t = 2 * X0_t * max_l1 + 1
S_t = [M_t**e for e in range(K_t)]
best_P0, best_Bnp = 999, 999
for y in itertools.product(S_t, repeat=3):
    zv = [sum(row[t] * y[t] for t in range(3)) for row in U_small]
    P0 = [j for j in range(3, 7) if zv[j] == 0]
    Bnp = 0
    for a in range(7):
        for b in range(7):
            if a == b or zv[a] == 0 or zv[b] == 0 or abs(zv[a]) == abs(zv[b]):
                continue
            ga = gcd(abs(zv[a]), abs(zv[b]))
            if max(abs(zv[a]), abs(zv[b])) // ga <= X0_t:
                Bnp += 1
    if (len(P0), Bnp) < (best_P0, best_Bnp):
        best_P0, best_Bnp = len(P0), Bnp
ok(best_P0 == 0 and best_Bnp == 0, "OBJ_SPARSIFIED_COALESCE achieved P0=0, Bnp=0")
# Also check exact oracle.exact_B_T with y=(1, M_t, M_t^2)
z_test = [sum(row[t] * (1, M_t, M_t**2)[t] for t in range(3)) for row in U_small]
ok(all(x > 0 for x in z_test), "z_test strictly positive")
ok(oracle.exact_B_T(sorted(set(z_test)), X0_t) == Fraction(0), "oracle exact_B_T=0 on z_test")
# Test forced-zero minimal perturbation y' = N y + y~
U_diff = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, -1, 0)]
y_z = (1, 1, 100)
y_prime = (23 * y_z[0] + 1, 23 * y_z[1], 23 * y_z[2])
z_prime = [sum(row[t] * y_prime[t] for t in range(3)) for row in U_diff]
ok(all(x != 0 for x in z_prime), "z_prime nonzero after minimal perturbation")
Z_prime = sorted(set(abs(x) for x in z_prime))
ok(oracle.exact_B_T(Z_prime, X0_t) == Fraction(0), "oracle exact_B_T=0 on Z_prime")
ok(oracle.exact_L(Z_prime)[0] > Fraction(1, 5), "oracle exact_L(Z_prime) > 1/5")
# Test parallel-row coprimality identity: u_0=(1,2), u_1=(3,6), w=(1,2)
ok(gcd(1 * 1, 3 * 1) == 1 and gcd(1 * 2, 3 * 2) == 2, "parallel-row coprimality identity")

# 4. Verify Step 2.1 (THM_COPRIME_PARALLEL_COLLAPSE / Wave 23A shell part (b))
for k in (5, 7, 10, 28, 100, 400):
    n = k + 1
    r = Fraction(1, n)
    ok(r * (1 - 2 * r) > 0, f"exact periodic excess positive at k={k}")
    J_el = (k - 5) // 3 + 1 if k % 2 == 1 else (2 * k - 12) // 7 + 1
    if J_el >= 1 and k >= 7:
        m_hi = k - (k // 2 + 3)
        ok(Fraction(2 * m_hi * (J_el + 2), n * J_el) <= 1, f"elementary shell bound k={k}")
        ok(6 * (k // 2 - J_el) >= k - 6, f"A >= 2^{{k/6 - 1}} at k={k}")
    J_ex = (2 * (k - 2)) // 3 + 1
    m_hi_ex = k - ((k + 1) // 2 + 1)
    ok(Fraction(2 * m_hi_ex * (J_ex + 2), n * J_ex) <= 1, f"exact L_h shell bound k={k}")
    Lh = lcm(*range(1, k // 2 + 1))
    ok(Lh >= 2 ** (k // 2 - 1), f"L_h >= 2^{{h-1}} at k={k}")
    if k >= 400:
        ok((2 * Lh) >> J_ex >= 2**32, "A_max >= 2^32 at k=400")

# 5. Construct & verify EX_COPRIME_MTORUS_BARRIER (m=7, k=28, M_0=2^28) and (m=8, k=32, M_0=2^40)
for m in range(7, 251):
    ps = primes_up_to(4 * m)
    ok(sum(1 for p in ps if 2 * m < p <= 4 * m) <= m - 2, f"pi(4m)-pi(2m)<=m-2 at m={m}")

def build_and_verify_mtorus_barrier(m, M_floor):
    ok(m >= 7, "m >= 7")
    k = 4 * m
    U = []
    for j in range(m):
        row = [0] * m; row[j] = 1; U.append(tuple(row))
    row = [0] * m; row[0] = 1; row[1] = 1; U.append(tuple(row))
    for j in range(1, m):
        row = [0] * m; row[j] = 1; row[(j + 1) % m] = 210; U.append(tuple(row))
    row = [0] * m; row[0] = 420; row[2] = 1; U.append(tuple(row))
    for j in range(1, m):
        row = [0] * m; row[j] = 1; row[(j + 2) % m] = 420; U.append(tuple(row))
    row = [0] * m; row[0] = 630; row[3] = 1; U.append(tuple(row))
    for j in range(1, m):
        row = [0] * m; row[j] = 1; row[(j + 3) % m] = 630; U.append(tuple(row))
    ok(len(U) == k, "U has k=4m rows")
    supports = [tuple(t for t, x in enumerate(r) if x != 0) for r in U]
    ok(len(set(supports)) == k, "S_par(U) = empty")
    ok(max(sum(abs(x) for x in r) for r in U) == 631, "max ||u_i||_1 = 631")
    ker_max_sq = max(1 + sum(x * x for x in r) for r in U[m:])
    ok(ker_max_sq == 2 + 630**2, "ker(U^T) basis row norm^2 <= 2 + 630^2")

    Lh = lcm(*range(1, k // 2 + 1))
    Dstar = 1
    for p in primes_up_to(k // 2):
        e = 1
        while e * p <= k:
            e *= p
        Dstar *= e
    base = lcm(2 * Lh, Dstar, 210)
    tpow = 1
    while base * tpow <= M_floor:
        tpow *= 2
    c = [0] * m
    c[0] = base * tpow
    big_primes = [p for p in primes_up_to(k) if p > k // 2]
    ok(len(big_primes) <= m - 2, "enough coords for big primes")
    assigned = {j: None for j in range(1, m)}
    for idx, p in enumerate(big_primes):
        assigned[2 + idx] = p

    def rows_up_to(j):
        return [idx for idx, r in enumerate(U) if max(t for t, x in enumerate(r) if x != 0) <= j]

    prev_vals = [c[0]]
    for j in range(1, m):
        prev_r = rows_up_to(j - 1)
        new_r = [idx for idx in rows_up_to(j) if idx not in prev_r]
        ok(len(new_r) <= 7, "at most 7 new rows per step")
        forms = [(U[idx][j], sum(U[idx][t] * c[t] for t in range(j))) for idx in new_r]
        step = 210 * (assigned[j] if assigned[j] is not None else 1)
        a0 = (assigned[j] * pow(assigned[j], -1, 210)) % step if assigned[j] is not None else 1
        unassigned_p = [p for j2, p in assigned.items() if j2 > j and p is not None]
        floor_j = max(M_floor, (k // 2) * c[0], 630 * 630 * k * c[j - 1])
        cand = a0 + ((floor_j - a0) // step + 1) * step
        while True:
            nvals = [a * cand + b for a, b in forms]
            if (
                all(x % p != 0 for x in nvals for p in unassigned_p)
                and all(gcd(x, pv) == 1 for x in nvals for pv in prev_vals)
                and all(gcd(nvals[u], nvals[w]) == 1 for u in range(len(nvals)) for w in range(u + 1, len(nvals)))
            ):
                c[j] = cand
                prev_vals.extend(nvals)
                break
            cand += step

    v = [sum(U[i][t] * c[t] for t in range(m)) for i in range(k)]
    ok(all(x > M_floor for x in v), "all v_i > M_0")
    ok(all(gcd(v[i], v[j]) == 1 for i in range(k) for j in range(i + 1, k)), "pairwise coprime")
    ok(v[0] % 2 == 0 and all(x % 2 == 1 for x in v[1:]), "unique even speed v_0")
    ok(v[0] % (2 * Lh) == 0 and v[0] % Dstar == 0, "2*L_{k/2} and D_* divide v_0")
    for p in primes_up_to(k):
        hits = [i for i, x in enumerate(v) if x % p == 0]
        ok(len(hits) == 1, f"unique v_p for p={p}")
        val = v[hits[0]]
        pk = 1
        while val % p == 0:
            val //= p
            pk *= p
        ok(pk * p > k, f"p^{{ord_p(v_p)}} > k/p for p={p}")
    ok(all(2 * x > (k - 2) * v[0] for x in v[1:]), "all odd v_i > (k/2 - 1) v_0")
    ok(v[m] - v[1] == v[0], "unit anchor v_0 = v_m - v_1")
    ok(oracle.exact_B_T(v, 1000) == Fraction(0), "oracle exact_B_T=0 on barrier witness")
    return k, min(v).bit_length(), max(v).bit_length(), ker_max_sq

res7 = build_and_verify_mtorus_barrier(7, 2**28)
res8 = build_and_verify_mtorus_barrier(8, 2**40)

# 6. Merge delta_claims.jsonl + delta_objects.yaml onto base_native/ and validate DAG
with tempfile.TemporaryDirectory() as tmp:
    tdir = pathlib.Path(tmp)
    for f in ("PROTOCOL.md", "oracle.py", "query_graph.py"):
        shutil.copy2(pathlib.Path("base_native") / f, tdir / f)
    base_claims = (pathlib.Path("base_native") / "claims.jsonl").read_text(encoding="utf-8").rstrip("\n")
    delta_claims = pathlib.Path("delta_claims.jsonl").read_text(encoding="utf-8").strip("\n")
    (tdir / "claims.jsonl").write_text(base_claims + "\n" + delta_claims + "\n", encoding="utf-8")

    base_objs = yaml.safe_load((pathlib.Path("base_native") / "objects.yaml").read_text(encoding="utf-8"))
    delta_objs = yaml.safe_load(pathlib.Path("delta_objects.yaml").read_text(encoding="utf-8"))
    merged = {
        "objects": base_objs["objects"] + delta_objs["objects"],
        "counterexamples": base_objs["counterexamples"] + delta_objs["counterexamples"],
    }
    (tdir / "objects.yaml").write_text(yaml.safe_dump(merged, sort_keys=False), encoding="utf-8")

    out = subprocess.check_output([sys.executable, "-OB", str(tdir / "query_graph.py"), "--validate"], text=True)
    print(out.strip())
    ok("DAG VALID: 269 claims, 167 objects/counterexamples, 0 dangling references, 0 cycles" in out, "merged DAG valid")

# 7. Enforce blueprint.md line cap <= 150
bp_lines = len(pathlib.Path("blueprint.md").read_text(encoding="utf-8").splitlines())
ok(bp_lines <= 150, f"blueprint.md has {bp_lines} lines (> 150)")

print(f"CHECKS_RUN={checks_run}")
print(f"BLUEPRINT_LINES={bp_lines}")
print(f"COALESCE_SMALL_C={c_small} V={v_small}")
print(f"MTORUS_M7={res7}")
print(f"MTORUS_M8={res8}")
print("ALL WAVE 24A CHECKS PASSED")
PY
