#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
TMPDIR_MERGE="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_MERGE"' EXIT

python3 -OB - "$ROOT" "$TMPDIR_MERGE" <<'PY'
import json
import pathlib
import shutil
import sys
from fractions import Fraction
from itertools import combinations_with_replacement
from math import ceil, floor, gcd, isqrt, lcm

root = pathlib.Path(sys.argv[1])
merge_dir = pathlib.Path(sys.argv[2])
base_dir = root / "base_native"

# 0. Import shared oracle toolbox and run baseline exact checks.
sys.path.insert(0, str(base_dir))
import oracle  # noqa: E402
oracle.run_all_checks(verbose=False)

def check(cond, msg):
    if not cond:
        raise ValueError(msg)

# ---------- Strike 1 exact checks (OBJ_MULTISCALE_PRIME_PACK, EX_PRIME_FIBERS_PACK) ----------

def primes_up_to(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return [i for i, flag in enumerate(sieve) if flag]

def sqfree_zrough_in(Y, X, z):
    out = []
    for m in range(Y, X + 1):
        x = m
        ok = True
        d = 2
        while d * d <= x:
            if x % d == 0:
                if d <= z:
                    ok = False
                    break
                x //= d
                if x % d == 0:
                    ok = False
                    break
            d += 1
        if ok and x > 1 and x <= z:
            ok = False
        if ok:
            out.append(m)
    return out

# Exact integer comparison: t_k <= log(p) < t_k + 1/2 using rational bounds on e^{1/2}.
# 164/100 < e^{1/2} < 165/100 (since (1.64)^2 = 2.6896 < e < 2.7225 = (1.65)^2).
E_HALF_LO = Fraction(164, 100)
E_HALF_HI = Fraction(165, 100)

def exact_pack_cover(Y, X, z, eps_frac, log_n_frac, h):
    """Exact rational/int implementation of OBJ_MULTISCALE_PRIME_PACK bin-block LCM cover."""
    # Bins using geometric ratio r = 165/100 > e^{1/2}, t_k = log_z_lo + k/2
    # Start bin edges at e_0 = z (so p > z). Edge k is z * (3/2)^k? Use rational step r = Fraction(165, 100).
    # Exact log upper bound: log(r) <= 1/2 + 1/1000, wait: 1648/1000 < e^{1/2} < 1649/1000!
    # Check: (1648/1000)^2 = 2.715904 < 2.718281 < 2.719201 = (1649/1000)^2.
    # For finite coverage test we partition primes (z, e^{1/2}*X] using multiplicative step 1648/1000 (< e^{1/2})
    # and enforce exact product interval check.
    ps_all = [p for p in primes_up_to(ceil(X * E_HALF_HI)) if p > z]
    edges = [Fraction(z)]
    while edges[-1] < X * E_HALF_HI:
        edges.append(edges[-1] * Fraction(1648, 1000))
    bins = [[] for _ in range(len(edges) - 1)]
    for p in ps_all:
        for k in range(len(edges) - 1):
            if edges[k] < p <= edges[k + 1]:
                bins[k].append(p)
                break
    # Estimate log(z) lower bound as integer floor via (271/100)^a <= z
    # Wait: use exact e_hi = Fraction(272, 100) -> a*log(2.72) >= log(z) iff (2.72)^a >= z.
    # For any edge k, edges[k+1] is exact rational upper bound on every p in bins[k].
    def log_upper(q):
        # smallest m/2 with (271/100)^m >= q^2, i.e. 271^m * q.den^2 >= 100^m * q.num^2
        # Since 271/100 < e, Wait: need e_lo < e so (e_lo)^m >= q^2 implies m >= 2*log(q)? No, need e_hi > e:
        # e_lo^m >= q^2 => q^2 <= e_lo^m < e^m => 2 log(q) < m => log(q) < m/2!
        m = 0
        lhs = q.denominator * q.denominator
        rhs = q.numerator * q.numerator
        while lhs < rhs:
            lhs *= 271
            rhs *= 100
            m += 1
        return Fraction(m, 2)

    t_up = [log_upper(edges[k + 1]) for k in range(len(bins))]
    D = set()
    # max s: z^s <= X
    s_max = 0
    pw = 1
    while pw * z <= X:
        pw *= z
        s_max += 1
    for s in range(1, s_max + 1):
        # Block sizes b_{s,k} = max(1, floor(eps * log_n / (4 * s * t_up[k])))
        blocks = []
        for k, pk in enumerate(bins):
            if not pk:
                blocks.append([])
                continue
            val = (eps_frac * log_n_frac) / (4 * s * t_up[k])
            b = max(1, val.numerator // val.denominator)
            blocks.append([pk[i : i + b] for i in range(0, len(pk), b)])
        # Valid sorted bin tuples k_1 <= ... <= k_s: prod edges[k_i] < X and prod edges[k_i+1] >= Y
        active = [k for k in range(len(bins)) if blocks[k]]
        for ks in combinations_with_replacement(active, s):
            lo_prod = Fraction(1)
            hi_prod = Fraction(1)
            for k in ks:
                lo_prod *= edges[k]
                hi_prod *= edges[k + 1]
            if lo_prod < X and hi_prod >= Y:
                # Enumerate block index tuples (nondecreasing within equal bins)
                def gen(pos, cur_lcm, prev_k, prev_j):
                    if pos == s:
                        D.add(cur_lcm)
                        return
                    k = ks[pos]
                    start_j = prev_j if k == prev_k else 0
                    for j in range(start_j, len(blocks[k])):
                        nxt = cur_lcm
                        for p in blocks[k][j]:
                            nxt = lcm(nxt, p)
                        gen(pos + 1, nxt, k, j)
                gen(0, 1, -1, 0)
    return D

# Verify 100% coverage & height bound h*d <= n^{1+eps} on two exact finite instances.
for (n, h, W_ratio, z, eps_frac) in [
    (400, 2, 2, 5, Fraction(4, 1)),   # X=50, Y=25, eps=4 => h*d <= n^5
    (2000, 2, 2, 11, Fraction(4, 1)), # X=250, Y=125, eps=4 => h*d <= n^5
]:
    X = n // (4 * h)
    Y = max(2, X // W_ratio)
    # exact lower bound on log(n): largest m/2 with 272^m <= 100^m * n^2
    m = 0
    while (272 ** m) <= (100 ** m) * (n * n):
        m += 1
    log_n_lo = Fraction(m - 1, 2)
    D = exact_pack_cover(Y, X, z, eps_frac, log_n_lo, h)
    M_z = sqfree_zrough_in(Y, X, z)
    check(len(M_z) > 0, f"Empty M_z for n={n}")
    for m_val in M_z:
        check(any(d % m_val == 0 for d in D), f"Missed {m_val} for n={n}")
    H_cap = n ** (1 + int(eps_frac))
    for d in D:
        check(h * d <= H_cap, f"Height exceeded: {h*d} > {H_cap}")

# Verify exact inequality 1/max(1, floor(x)) <= 2/x on exact Fractions.
for num in range(1, 40):
    for den in [1, 2, 3, 5, 7]:
        x = Fraction(num, den)
        b = max(1, x.numerator // x.denominator)
        check(Fraction(1, b) <= Fraction(2, 1) / x, f"1/b <= 2/x failed at {x}")

# Verify exact convergence of sum_{s>=1} (W+s+c1)*2^{s-1}*e^{s/2}*(16s/eps)^s / (s!*(s-1)!)
# using rational bound e^{1/2} < 165/100 = 33/20.
def fact(k):
    res = 1
    for i in range(2, k + 1):
        res *= i
    return res

for eps_frac in [Fraction(1, 2), Fraction(1, 1), Fraction(4, 1)]:
    W, c1 = Fraction(10), Fraction(5)
    # Term ratio T_{s+1}/T_s = ((W+s+1+c1)/(W+s+c1)) * 2 * (33/20) * (16/eps) * ((s+1)/s)^s * (1/s)
    # Using ((s+1)/s)^s < 3 (exact: (1+1/s)^s < e < 3), ratio <= 2 * 2 * (33/20) * (16/eps) * 3 / s.
    s0 = ceil(2 * 2 * Fraction(33, 20) * (Fraction(16, 1) / eps_frac) * 3 * 2)  # forces ratio <= 1/2
    def term(s):
        return (W + s + c1) * (2 ** (s - 1)) * (Fraction(33, 20) ** s) * ((Fraction(16, 1) * s / eps_frac) ** s) / (fact(s) * fact(s - 1))
    # Verify exact ratio bound at s0:
    check(term(s0 + 1) * 2 <= term(s0), f"Tail ratio > 1/2 at s0={s0}, eps={eps_frac}")
    # Also verify exact ratio at s0+1:
    check(term(s0 + 2) * 2 <= term(s0 + 1), f"Tail ratio > 1/2 at s0+1={s0+1}, eps={eps_frac}")

# Verify exact Beta integral identity used in Abel-Stieltjes induction:
# (k - 1) * B(2, k - 1) = (k - 1) * 1! * (k - 2)! / k! = 1 / k for k = 2..30.
for k in range(2, 31):
    val = Fraction((k - 1) * fact(1) * fact(k - 2), fact(k))
    check(val == Fraction(1, k), f"Beta identity failed at k={k}")

# Verify exact z=2 dyadic smooth-part sum: sum_{j=0}^{J} (j+1) <= (J+1)(J+2)/2.
# For J = floor(sqrt(L) / (69/100)) (since ln 2 > 69/100): sum_{j=0}^J 8(j+1)*ln(2)/(eps*L) = O(1/eps).
for L in [100, 1000, 10000]:
    J = (isqrt(L) * 100) // 69
    # upper bound ln 2 < 70/100
    s_lin = Fraction(8 * (J + 1) * (J + 2), 2) * Fraction(70, 100) / L
    check(s_lin < Fraction(7, 1), f"Dyadic smooth sum bound failed at L={L}: {s_lin}")
    s_geo = sum(Fraction(1, 1 << j) for j in range(J + 1))
    check(s_geo < Fraction(2, 1), f"Geometric sum >= 2 at L={L}")

# ---------- Strike 2 exact checks (OBJ_EXP_SHELL_THRESH, THM_COPRIME_EXP_SHELL) ----------

def bad_mass_exact(alpha, T, r):
    """Exact integral_{alpha}^{alpha+T} 1_{||u|| <= r} du for 0 < r < 1/2."""
    def F(x):
        q = x.numerator // x.denominator
        frac = x - q
        return q * 2 * r + min(frac, r) + max(Fraction(0), frac - (1 - r))
    return F(alpha + T) - F(alpha)

# 1. Exact periodic excess bound E_alpha(T) <= r(1 - 2r) for alpha in {0, 1/2}, r in {1/n, 1/(n+1)}.
for n in [5, 6, 7, 10, 17, 50, 143]:
    for r in [Fraction(1, n), Fraction(1, n + 1)]:
        cap = r * (1 - 2 * r)
        for alpha in [Fraction(0), Fraction(1, 2)]:
            # Critical points mod 1 plus dense rational grid
            pts = [r, Fraction(1, 2) - r, Fraction(1, 2), Fraction(1, 2) + r, 1 - r, Fraction(1), 1 + r, Fraction(3, 2) + r]
            pts += [Fraction(k, 12) for k in range(1, 30)]
            for T in pts:
                excess = bad_mass_exact(alpha, T, r) - 2 * r * T
                check(excess <= cap, f"Excess bound failed: n={n}, r={r}, alpha={alpha}, T={T}")
            # Sharpness: attained exactly at T = r (alpha=0) and T = 1/2 + r (alpha=1/2)
            check(bad_mass_exact(Fraction(0), r, r) - 2 * r * r == cap, "Not sharp at alpha=0")
            check(bad_mass_exact(Fraction(1, 2), Fraction(1, 2) + r, r) - 2 * r * (Fraction(1, 2) + r) == cap, "Not sharp at alpha=1/2")

# 2. Exact shell average bound < 2r(1 + 2/J) on concrete (n, r, A, J, v) grids.
for (n, r, A, J) in [
    (10, Fraction(1, 10), 4, 5),
    (10, Fraction(1, 11), 4, 5),
    (15, Fraction(1, 15), 8, 6),
]:
    e_min = (1 << J) * A
    for v in list(range(1, A + 1, 2)) + list(range(A + 1, A + 40, 2)) + [e_min, e_min + 2, 7 * e_min]:
        is_even = (v % 2 == 0)
        if is_even and v < e_min:
            continue
        alpha = Fraction(0) if is_even else Fraction(1, 2)
        tot = Fraction(0)
        for j in range(J):
            a_j = Fraction(1, (1 << j) * 4 * A)
            T_j = v * a_j
            pj = bad_mass_exact(alpha, T_j, r) / T_j
            if v <= A or (not is_even and T_j < Fraction(1, 2) - r):
                check(pj == 0, f"Expected safe speed v={v}, j={j}, pj={pj}")
            tot += pj
        check(tot < 2 * r * (J + 2), f"Shell average bound failed: v={v}, tot={tot}")

# 3. Exact L_h >= 2^{h-1} and sharp J=99 threshold + exact n cutoffs.
L = 1
L_vals = {0: 1}
for h in range(1, 401):
    L = lcm(L, h)
    L_vals[h] = L
    check(L >= (1 << (h - 1)), f"L_{h} < 2^{h-1}")

check(Fraction(98, 100) * (1 + Fraction(2, 98)) == Fraction(1), "J=98 must equal 1")
check(Fraction(98, 100) * (1 + Fraction(2, 99)) < Fraction(1), "J=99 must be < 1")

for C, n0 in [(0, 143), (1, 147), (2, 159), (5, 203)]:
    # Verify n0 fails at n0-1 (or even parity n0-2) and passes for all n in [n0, 800]
    h_prev = (n0 - 2) // 2
    check(2 * L_vals[h_prev] < (1 << 99) * ((n0 - 1) ** C), f"n0={n0} not sharp for C={C}")
    for n in range(n0, 801):
        h = (n - 1) // 2
        check(2 * L_vals[h] >= (1 << 99) * (n ** C), f"Failed 2*L_h >= 2^99*n^{C} at n={n}")

# Verify exact minimal-majority cases (k=2 and k=3 for r=1/n; k=1 for r=1/(n+1)).
for n in range(100, 401, 50):
    h_n = (n - 1) // 2
    J_k3 = (n - 6) // 3 + 1
    m_hi_k3 = n // 2 - 3
    check(Fraction(2 * m_hi_k3, n) * (1 + Fraction(2, J_k3)) < 1, f"k=3 failed at n={n}")
    check((1 << h_n) >= (1 << J_k3), f"elem 2^h < 2^J at n={n}")

    h_n1 = n // 2
    J_k1 = (2 * (n - 2)) // 3 + 1
    m_hi_k1 = n // 2 - 1
    check(Fraction(2 * m_hi_k1, n + 1) * (1 + Fraction(2, J_k1)) < 1, f"k=1 (1/(n+1)) failed at n={n}")
    check(2 * L_vals[h_n1] >= (1 << J_k1), f"2*L_h < 2^J at k=1, n={n}")
    if n == 400:
        check(2 * L_vals[h_n1] >= (1 << (J_k1 + 32)), "Expected A_max >= 2^32 at n=400")

# Verify k=2 (L > 1/n) with exact L_h for n in [100, 400] (even n).
for n in range(100, 401, 50):
    h_n = (n - 1) // 2
    J_k2 = (n - 4) // 2 + 1
    m_hi_k2 = n // 2 - 2
    check(Fraction(2 * m_hi_k2, n) * (1 + Fraction(2, J_k2)) < 1, f"k=2 failed at n={n}")
    check(2 * L_vals[h_n] >= (1 << J_k2), f"2*L_h < 2^J at k=2, n={n}")

# Verify exact oracle baseline on EX_COPRIME_1347 and EX_COPRIME_POW2_SHIFT (k=4).
L_1347, _ = oracle.exact_L([1, 3, 4, 7])
check(L_1347 == Fraction(1, 5), f"EX_COPRIME_1347 L={L_1347}")
check(oracle.exact_p_N([1, 3, 4, 7], 5) == Fraction(0), "p_5([1,3,4,7]) != 0")

# EX_COPRIME_POW2_SHIFT at k=4: D=12, W=12, V={144, 13, 25, 49}
D4 = lcm(1, 2, 3, 4)
W4 = lcm(D4, 2 - 1, 4 - 1, 4 - 2)
V_p2 = [W4 * D4, 1 + W4, 1 + 2 * W4, 1 + 4 * W4]
for i in range(len(V_p2)):
    for j in range(i + 1, len(V_p2)):
        check(gcd(V_p2[i], V_p2[j]) == 1, f"Not coprime: {V_p2}")
check(2 * V_p2[1] - 3 * V_p2[2] + V_p2[3] == 0, "Expected exact relation 2v1 - 3v2 + v3 = 0")
check(oracle.exact_B_T(V_p2, 24) == Fraction(0), "Expected B_T == 0 for T < second-smallest V")

# Near-resonance demo for BARRIER_EFFECTIVE_COPRIME_SHELL:
# Pairwise-coprime odd pair (v1, v2) near M*(3, 5) with tiny a_j => |5*v1 - 3*v2| * a_j < 1/100
v1, v2 = 300001, 500003
check(gcd(v1, v2) == 1, "Demo pair not coprime")
a_j_demo = Fraction(1, 1000)
check(abs(5 * v1 - 3 * v2) * a_j_demo == Fraction(4, 1000) < Fraction(1, 100), "Near-resonance failed")

# ---------- Blueprint line cap & merged DAG validation ----------

bp_lines = (root / "blueprint.md").read_text(encoding="utf-8").splitlines()
check(len(bp_lines) <= 150, f"blueprint.md exceeds 150 lines: {len(bp_lines)}")

shutil.copyfile(base_dir / "query_graph.py", merge_dir / "query_graph.py")
base_claims = (base_dir / "claims.jsonl").read_text(encoding="utf-8").rstrip("\n")
delta_claims = (root / "delta_claims.jsonl").read_text(encoding="utf-8").strip("\n")
(merge_dir / "claims.jsonl").write_text(base_claims + "\n" + delta_claims + "\n", encoding="utf-8")

# Merge delta_objects.yaml into base_native/objects.yaml using PyYAML (same loader as query_graph.py)
import yaml  # noqa: E402
base_obj = yaml.safe_load((base_dir / "objects.yaml").read_text(encoding="utf-8"))
delta_obj = yaml.safe_load((root / "delta_objects.yaml").read_text(encoding="utf-8"))
check(set(base_obj.keys()) == {"objects", "counterexamples"}, "Bad base objects.yaml keys")
check(set(delta_obj.keys()) == {"objects", "counterexamples"}, "Bad delta objects.yaml keys")
merged_obj = {
    "objects": base_obj["objects"] + delta_obj["objects"],
    "counterexamples": base_obj["counterexamples"] + delta_obj["counterexamples"],
}
(merge_dir / "objects.yaml").write_text(yaml.safe_dump(merged_obj, sort_keys=False), encoding="utf-8")

print(
    f"WAVE 23A CHECKS PASSED: blueprint={len(bp_lines)} lines, "
    f"delta_claims={len(delta_claims.splitlines())}, "
    f"delta_objects={len(delta_obj['objects'])}, "
    f"delta_counterexamples={len(delta_obj['counterexamples'])}, "
    f"0 binary floats in assertions."
)
PY

python3 -OB "$TMPDIR_MERGE/query_graph.py" --validate
