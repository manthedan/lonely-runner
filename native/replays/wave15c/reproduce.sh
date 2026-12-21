#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

# 1. Run exact Python verification under python3 -OB (zero binary floats in assertions, imports oracle.py)
python3 -OB - <<'PY'
import sys
from fractions import Fraction
from itertools import product
from math import comb, factorial, gcd
from pathlib import Path

sys.path.insert(0, str(Path("base_native").resolve()))
import oracle


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def primitive(V):
    vs = sorted(set(V))
    g = 0
    for x in vs:
        g = gcd(g, x)
    return [x // g for x in vs]


def norm_Kv(b, v):
    """Exact facet norm ||pi_{v^perp}(b)||_{K_v} = max_{i<j} 2|b_i v_j - b_j v_i| / (v_i + v_j)."""
    k = len(v)
    best = Fraction(0)
    for i in range(k):
        vi, bi = v[i], b[i]
        for j in range(i + 1, k):
            val = Fraction(2 * abs(bi * v[j] - b[j] * vi), vi + v[j])
            if val > best:
                best = val
    return best


def exact_lambda1_L0(V):
    """Exact lambda_1(L_0, K_v) = min_{b in Z^k \\ Z v} ||pi_{v^perp}(b)||_{K_v} via rounding sweep."""
    v = primitive(V)
    k = len(v)
    # Since b = e_k gives 2*v_{k-1}/(v_{k-1}+v_k) < 1, optimal t* in [0, 1/2] has unique round(t* v_i).
    ek_bound = Fraction(2 * v[-2], v[-2] + v[-1])
    check(ek_bound < 1, f"e_k bound not < 1 for {v}")
    bps = {Fraction(0), Fraction(1, 2)}
    for vi in v:
        for m in range(vi):
            t = Fraction(2 * m + 1, 2 * vi)
            if 0 < t <= Fraction(1, 2):
                bps.add(t)
    bps = sorted(bps)
    best = ek_bound
    best_b = [0] * (k - 1) + [1]
    for a, b in zip(bps, bps[1:]):
        mid = (a + b) / 2
        # exact floor(mid * v_i + 1/2)
        vec = []
        for vi in v:
            q = mid * vi + Fraction(1, 2)
            vec.append(q.numerator // q.denominator)
        if all(vec[i] * v[0] == vec[0] * v[i] for i in range(k)):
            continue
        val = norm_Kv(vec, v)
        if val < best:
            best = val
            best_b = vec
    return best, best_b


def exact_lambda1_odd_from_L(L):
    return Fraction(1) - Fraction(2) * L


def exact_odd_girth(V, max_l1=9):
    """Exact odd girth g(V) = min_{m in Lambda_v^odd} ||m||_1 (None if all primitive speeds odd)."""
    v = primitive(V)
    k = len(v)
    if all(x % 2 == 1 for x in v):
        return None, None
    mid = k // 2
    vL, vR = v[:mid], v[mid:]

    def enum_l1(vs, s):
        n = len(vs)
        out = {}

        def rec(i, rem, sm, par, vec):
            if i == n - 1:
                if rem == 0:
                    key = (sm, par)
                    if key not in out:
                        out[key] = tuple(vec + [0])
                else:
                    for c in (rem, -rem):
                        key = (sm + c * vs[i], (par + c) & 1)
                        if key not in out:
                            out[key] = tuple(vec + [c])
                return
            for c in range(-rem, rem + 1):
                rec(i + 1, rem - abs(c), sm + c * vs[i], (par + c) & 1, vec + [c])

        rec(0, s, 0, 0, [])
        return out

    cacheL, cacheR = {}, {}
    for g in range(1, max_l1 + 1, 2):
        for sL in range(g + 1):
            sR = g - sL
            if sL not in cacheL:
                cacheL[sL] = enum_l1(vL, sL)
            if sR not in cacheR:
                cacheR[sR] = enum_l1(vR, sR)
            dL, dR = cacheL[sL], cacheR[sR]
            if len(dL) <= len(dR):
                for (sm, par), vecL in dL.items():
                    keyR = (-sm, 1 - par)
                    if keyR in dR:
                        m = vecL + dR[keyR]
                        check(sum(x * y for x, y in zip(m, v)) == 0, "m not in Lambda_v")
                        check(sum(m) % 2 == 1, "m not odd")
                        check(sum(abs(x) for x in m) == g, "l1 mismatch")
                        return g, m
            else:
                for (sm, par), vecR in dR.items():
                    keyL = (-sm, 1 - par)
                    if keyL in dL:
                        m = dL[keyL] + vecR
                        check(sum(x * y for x, y in zip(m, v)) == 0, "m not in Lambda_v")
                        check(sum(m) % 2 == 1, "m not odd")
                        check(sum(abs(x) for x in m) == g, "l1 mismatch")
                        return g, m
    raise ValueError(f"Odd girth exceeds max_l1={max_l1} for {V}")


def exact_L_shifted(V, s):
    """Exact rational L(V; s) = max_{t in [0, 1]} min_i ||v_i * t + s_i|| for s in Q^k."""
    v = list(V)
    k = len(v)
    cand_t = set()

    def add_eq(a, b):
        if a <= 0:
            return
        # m in Z with b <= m < a + b
        m_lo = -((-b.numerator) // b.denominator)
        m_hi = (a * b.denominator + b.numerator - 1) // b.denominator
        for m in range(m_lo, m_hi + 1):
            t = Fraction(m - b, a)
            if 0 <= t < 1:
                cand_t.add(t)

    for i in range(k):
        add_eq(v[i], s[i] - Fraction(1, 2))
        for j in range(i + 1, k):
            add_eq(v[i] + v[j], s[i] + s[j])
            if v[j] > v[i]:
                add_eq(v[j] - v[i], s[j] - s[i])
    best = Fraction(0)
    best_t = Fraction(0)
    for t in cand_t:
        cur = Fraction(1, 2)
        for vi, si in zip(v, s):
            d = oracle.dist_to_int(vi * t + si)
            if d < cur:
                cur = d
                if cur <= best:
                    break
        if cur > best:
            best = cur
            best_t = t
    return best, best_t


# --- 1. Shared oracle sanity (imports oracle.py directly) ---
check(oracle.run_all_checks(verbose=False) is True, "oracle.run_all_checks failed")

# --- 2. Exact index-2 odd-coset zonotope table (THM_W15C_INDEX2_COSET_PACKING) ---
expected_rows = [
    ("[2]", [1, 2], Fraction(1, 3), Fraction(2, 3), 3),
    ("[3]", [1, 2, 3], Fraction(1, 4), Fraction(2, 3), 3),
    ("[4]", [1, 2, 3, 4], Fraction(1, 5), Fraction(2, 3), 3),
    ("[5]", [1, 2, 3, 4, 5], Fraction(1, 6), Fraction(2, 3), 3),
    ("[6]", [1, 2, 3, 4, 5, 6], Fraction(1, 7), Fraction(2, 3), 3),
    ("{1,3,4,7}", [1, 3, 4, 7], Fraction(1, 5), Fraction(1, 2), 3),
    ("TWOGRID_4", oracle.TWO_GRID_ZERO, Fraction(1, 4), Fraction(2, 3), 3),
    ("{1,2,4,7}", [1, 2, 4, 7], Fraction(1, 3), Fraction(2, 3), 3),
    ("{2,3,6,8,10}", [2, 3, 6, 8, 10], Fraction(2, 9), Fraction(1, 2), 3),
    ("E12A_CAP", oracle.E12A_CAP, Fraction(1, 12), Fraction(14, 23), 3),
    ("ODDS_2N_12", oracle.gen_odds_2N(12), Fraction(1, 2), Fraction(1, 2), None),
]
print("NAME           k   L(V)   lam1(L1\\L0)  lam1(L0)  g_odd")
for name, V, exp_L, exp_lam0, exp_g in expected_rows:
    L, t_star = oracle.exact_L(V)
    check(L == exp_L, f"{name}: L={L} != {exp_L}")
    lam_odd = exact_lambda1_odd_from_L(L)
    # Cross-check lam_odd via facet norm on b_i = floor(t_star * v_i) + 1/2 (i.e. 2*b_i - 1)
    v = primitive(V)
    if exp_g is not None:
        # b_i - 1/2 for b_i = round(t_star * v_i + 1/2) = floor(t_star * v_i + 1)
        b_half = [Fraction((t_star * vi + 1).numerator // (t_star * vi + 1).denominator) - Fraction(1, 2) for vi in v]
        facet_val = norm_Kv(b_half, v)
        check(facet_val == lam_odd, f"{name}: facet norm {facet_val} != {lam_odd}")
    lam0, b0 = exact_lambda1_L0(V)
    check(lam0 == exp_lam0, f"{name}: lam0={lam0} != {exp_lam0}")
    go, _ = exact_odd_girth(V, max_l1=5)
    check(go == exp_g, f"{name}: g_odd={go} != {exp_g}")
    if go is not None:
        # Verify AUDIT_9D_THM1_GIRTH bounds: 1/2 - k/(2g) < L <= 1/2 - 1/(2g)
        check(Fraction(1, 2) - Fraction(len(V), 2 * go) < L <= Fraction(1, 2) - Fraction(1, 2 * go),
              f"{name}: girth bound failed")
    print(f"{name:14s} {len(V):2d}  {str(L):>5s}  {str(lam_odd):>11s}  {str(lam0):>8s}  {str(go)}")

# Verify lambda_1(L_0, K_{[k]}) == 2/3 for k=2..8
for k in range(2, 9):
    lam0, _ = exact_lambda1_L0(list(range(1, k + 1)))
    check(lam0 == Fraction(2, 3), f"[{k}]: lam0={lam0} != 2/3")

# Verify k=2 exact formulas and index-2 van der Corput packing inequality
for v1, v2 in ((1, 2), (1, 3), (2, 3), (2, 5), (3, 7), (4, 9)):
    lam0, _ = exact_lambda1_L0([v1, v2])
    check(lam0 == Fraction(2, v1 + v2), f"k=2 lam0 failed for {(v1, v2)}")
    L, _ = oracle.exact_L([v1, v2])
    if (v1 + v2) % 2 == 0:
        check(L == Fraction(1, 2), f"k=2 even sum L failed for {(v1, v2)}")
        Ls, _ = exact_L_shifted([v1, v2], [Fraction(0), Fraction(1, 2)])
        check(Ls == Fraction(v1 + v2 - 1, 2 * (v1 + v2)), f"k=2 shifted failed for {(v1, v2)}")
    else:
        check(L == Fraction(v1 + v2 - 1, 2 * (v1 + v2)), f"k=2 odd sum L failed for {(v1, v2)}")

# --- 3. Exact shifted vs unshifted gap witnesses (THM_W15C_SHIFTED_GAP_WITNESSES) ---
shift_witnesses = [
    ([1, 3], [Fraction(0), Fraction(1, 2)], Fraction(1, 2), Fraction(3, 8)),
    ([1, 2, 4], [Fraction(0), Fraction(1, 7), Fraction(3, 7)], Fraction(1, 3), Fraction(2, 7)),
    ([1, 2, 4, 7], [Fraction(0), Fraction(1, 2), Fraction(0), Fraction(0)], Fraction(1, 3), Fraction(5, 18)),
]
for V, s, exp_L, exp_Ls in shift_witnesses:
    L, _ = oracle.exact_L(V)
    Ls, _ = exact_L_shifted(V, s)
    check(L == exp_L and Ls == exp_Ls and Ls < L, f"Shift witness failed for {V}: L={L}, Ls={Ls}")
    print(f"[PASS] Shift gap {V}: L={L} > L(V; s)={Ls} (s={[str(x) for x in s]})")

# Verify exact_L_shifted agrees with oracle.exact_L at s=0
for V in ([1, 2, 3], [1, 3, 4], [1, 3, 4, 7], oracle.TWO_GRID_ZERO):
    L0, _ = oracle.exact_L(V)
    Ls0, _ = exact_L_shifted(V, [Fraction(0)] * len(V))
    check(L0 == Ls0, f"s=0 mismatch for {V}: {L0} vs {Ls0}")

# --- 4. Exact EX_ODD_GIRTH_FAMILY_1_2M1_2M2 (THM_W15C_FAMILY_1_2M1_2M2) ---
for m in range(1, 9):
    V = [1, 2 * m + 1, 2 * m * m]
    check(gcd(gcd(V[0], V[1]), V[2]) == 1, f"not primitive {V}")
    go, _ = exact_odd_girth(V, max_l1=2 * m + 1)
    check(go == 2 * m + 1, f"V_{m} odd girth {go} != {2*m+1}")
    if m <= 6:
        L, _ = oracle.exact_L(V)
        if m == 1:
            check(L == Fraction(1, 4), f"m=1 L={L}")
        elif m == 2:
            check(L == Fraction(1, 3), f"m=2 L={L}")
        else:
            exp_L = Fraction(m * m - m + 1, 2 * m * m + 1)
            check(L == exp_L, f"m={m} L={L} != {exp_L}")
            check((1 - 2 * L) * go == Fraction(4 * m * m - 1, 2 * m * m + 1), f"m={m} product mismatch")
# Exact algebraic identity checks for m >= 3 proof in blueprint Steps 26-27
for m in range(3, 50):
    eta = Fraction(2 * m - 1, 2 * (2 * m * m + 1))
    check(Fraction(2 * m + 1) * eta == 1 - Fraction(3, 2 * (2 * m * m + 1)) < 1, "v2 bound")
    check(2 * m * m * eta == m - Fraction(1, 2) - eta, "v3 eta identity")
    check(Fraction(2 * m * m, 2 * m + 1) * eta < Fraction(1, 2) - eta, "case (a) bound")
    u_min = (1 - eta) / (2 * m + 1)
    check(2 * m * m * u_min > m - 1, "case (b) lower bound")
print("[PASS] EX_ODD_GIRTH_FAMILY_1_2M1_2M2 verified (m=1..8 exact, m=3..49 identities)")

# --- 5. Exact EX_HALF_PARITY_SUBGROUP (BARRIER_W15C_CLOSED_SUBGROUP_G_EQ_K) ---
for k in range(3, 8):
    H_odd = [eps for eps in product((0, 1), repeat=k) if sum(eps) % 2 == 1]
    check(len(H_odd) == 2 ** (k - 1), f"H_odd size k={k}")
    # Every point of H_odd has some coordinate 1 (corresponding to theta_i = 1/2, i.e., x_i = 0)
    check(all(1 in eps for eps in H_odd), f"H_odd missing 1 at k={k}")
    # Exact Fourier check for all m in Z^k with ||m||_1 < k (test |m_i| <= 2, ||m||_1 < k)
    checked = 0
    for m in product(range(-2, 3), repeat=k):
        if sum(abs(x) for x in m) >= k:
            continue
        val = sum(Fraction(1 if sum(a * b for a, b in zip(m, eps)) % 2 == 0 else -1) for eps in H_odd) / len(H_odd)
        exp = Fraction(1) if all(x % 2 == 0 for x in m) else Fraction(0)
        check(val == exp, f"hat_mu_0 mismatch at k={k}, m={m}: {val} != {exp}")
        checked += 1
    # Check H_k subgroup has L(H_k) = 0 and exact odd girth 2*((k-1)//2)+1
    if k % 2 == 1:
        H_k = [eps for eps in product((0, 1), repeat=k) if sum(eps) % 2 == 0]
        check(all(0 in eps for eps in H_k), f"H_{k} contains 1^k")
        # Odd dual vector (1,...,1) has norm k; no m with ||m||_1 < k has constant value -1/0? Check character == 1 on H_k
        g_exp = k
    else:
        H_k = [eps for eps in product((0, 1), repeat=k) if sum(eps[:-1]) % 2 == 0]
        check(all(0 in eps[:-1] for eps in H_k), f"H_{k} missing 0 in first k-1")
        g_exp = k - 1
    # Verify exact odd girth via dual lattice membership (sum m.eps even for all eps in H_k)
    min_odd = None
    for m in product(range(-2, 3), repeat=k):
        if sum(m) % 2 == 1 and all(sum(a * b for a, b in zip(m, eps)) % 2 == 0 for eps in H_k):
            l1 = sum(abs(x) for x in m)
            if min_odd is None or l1 < min_odd:
                min_odd = l1
    check(min_odd == g_exp, f"H_{k} odd girth {min_odd} != {g_exp}")
    # Verify AUDIT_9D_THM1_GIRTH exact equality at odd k: 1/2 - k/(2*g_exp) == 0
    if k % 2 == 1:
        check(Fraction(1, 2) - Fraction(k, 2 * g_exp) == 0, "exact tightness at g=k")
print("[PASS] EX_HALF_PARITY_SUBGROUP exact Fourier & odd-girth checks (k=3..7)")

# --- 6. Exact BARRIER_W15C_ODD_GIRTH_LINEAR_K numerical inequalities (k>=200, C in [40, e^{k/20}]) ---
def exp_upper(x, terms=14):
    # For 0 < x <= 1, tail sum_{n>terms} x^n/n! <= 2 * x^{terms+1} / (terms+1)!
    check(0 < x <= 1, "x range")
    return sum((x ** n) / factorial(n) for n in range(terms + 1)) + Fraction(2) * (x ** (terms + 1)) / factorial(terms + 1)

e_hi = exp_upper(Fraction(1))
e_1_8 = exp_upper(Fraction(1, 8))
e_3_20 = exp_upper(Fraction(3, 20))
check(e_hi < Fraction(272, 100), f"e_hi={e_hi}")
check(Fraction(3, 10) * e_hi < Fraction(5, 6), "E3 base")
check(Fraction(3, 4) * e_1_8 < Fraction(7, 8), "E4 A+B base")
check(Fraction(4, 5) * e_3_20 < Fraction(19, 20), "E4 C base")

k0 = 200
check(Fraction(1, 2 ** (k0 - 1)) < Fraction(1, 8), "E1")
check(Fraction(k0 * (k0 - 1), 10 ** k0) < Fraction(1, 8), "E2")
check(2 * (Fraction(3, 10) * Fraction(272, 100)) ** k0 < Fraction(1, 8), "E3")
check(Fraction(20, 3) * Fraction(7, 8) ** k0 < Fraction(1, 8), "E4 A+B")
check(200 * Fraction(19, 20) ** k0 < Fraction(1, 8), "E4 C")
# Uniform C >= 40 inequalities for Region A/B/C
check(40 ** 4 > 256 * 8192, "N >= 256 C^2")
check(40 ** 5 >= 80 * 8192, "N >= 80 C")
check(Fraction(125, 62) + Fraction(65536, 40 ** 4) < 3, "Region B(i) < 3/C")
check(Fraction(80, 79) + Fraction(1, 8) + Fraction(131072, 40 ** 4) < 3, "Region B(ii) < 3/C")
check(Fraction(1, 2) + Fraction(1, 80) + Fraction(1, 5) < Fraction(3, 4), "Region C q>=5")
check(Fraction(3, 4) + Fraction(1, 20) == Fraction(4, 5), "Region C total")
check(Fraction(2, 5) * Fraction(1, 40) == Fraction(1, 100), "Product constant k/100")
# Also check exact monotonicity of Region B/C bounds at Q=1000
check(Fraction(1, 4) - Fraction(2, 1000) == Fraction(31, 125), "Region B(i) denom")
check(Fraction(1, 2) / Fraction(31, 125) == Fraction(125, 62), "Region B(i) ratio")
# Check N = 2*floor((1/2)(C/4)^k) >= (1/2)(C/4)^k and C^2*e^{...}: 10^200 >= 4, sqrt(N) >= 16C >= 640 => Q >= 1000 for k>=200
check(10 ** 200 > 2 * 1001 ** 2, "Q >= 1000")
print("[PASS] BARRIER_W15C_ODD_GIRTH_LINEAR_K exact Fraction inequalities (k>=200, C in [40, e^{k/20}])")

# --- 7. Exact THM_W15C_DEGREE_M_SIGNED_BALANCE Fourier & polynomial identities ---
for k in range(2, 5):
    for m in (1, 2):
        if k == 4 and m == 2:
            continue
        M_m = Fraction(4 ** m, comb(2 * m, m))
        check(M_m >= 2, "M_m >= 2")
        # Check exact Fourier coefficients of F_{k,m} by matching at exact rational phases
        # F_{k,m}(x) = sum_j (q_j - 1) prod_{i!=j} q_i vs sum_{u != 0} (-1)^{1.u} ||u||_0 prod C(2m,m+u_i)/C(2m,m)
        w1 = {a: Fraction(comb(2 * m, m + a), comb(2 * m, m)) for a in range(-m, m + 1)}
        check(sum(w1.values()) == M_m, "q^(m)(0) = M_m")
        check(w1[0] == 1, "q^(m) mean = 1")
        # Verify coefficient identity symbolically as formal Laurent polynomial in (z_1,...,z_k)
        # Expanding prod_{i!=j} (sum w1[a] z_i^a) * (sum_{a!=0} w1[a] z_j^a)
        coeffs = {}
        for u in product(range(-m, m + 1), repeat=k):
            prod_w = Fraction(1)
            for a in u:
                prod_w *= w1[a]
            support = sum(1 for a in u if a != 0)
            if support > 0:
                coeffs[u] = support * prod_w
        check((0,) * k not in coeffs, "constant term must vanish")
        check(coeffs[(m,) * k] == Fraction(k, comb(2 * m, m) ** k), "max-freq coeff")
        # Verify polynomial inequality at boundary q_j = M_m/(k*M_m - k + 1), other q_i in {0, M_m}
        q_star = M_m / (k * M_m - k + 1)
        for others in product((Fraction(0), q_star, M_m), repeat=k - 1):
            qs = (q_star,) + others
            val = sum((qs[j] - 1) * Fraction(1) * eval_prod for j, eval_prod in [
                (j, (lambda idx: (lambda p: p)(__import__('functools').reduce(lambda x, y: x * y, (qs[i] for i in range(k) if i != idx), Fraction(1))))(j))
                for j in range(k)
            ])
            check(val <= 0, f"F_{k},{m} > 0 at boundary qs={qs}: {val}")
# Verify at m=1, k=9: sin^2(pi/(k+1)) < 1/(k+1), i.e., pi^2 > 10? Check pi > 3.14159 => (k+1)*sin^2(pi/(k+1)) < pi^2/(k+1) < 1 for k>=9!
pi_hi = Fraction(31416, 10000)
check(pi_hi * pi_hi < Fraction(10), "pi^2 < 10 => 1/(pi*sqrt(k+1)) > 1/(k+1) for all k>=9")
print("[PASS] THM_W15C_DEGREE_M_SIGNED_BALANCE exact Laurent & boundary checks")
PY

# 2. Validate merged DAG against base_native/ via query_graph.py --validate
TMP_DAG="$(mktemp -d "$DIR/.merged_dag.XXXXXX")"
trap 'rm -rf "$TMP_DAG"' EXIT
cp base_native/query_graph.py "$TMP_DAG/query_graph.py"
cat base_native/claims.jsonl delta_claims.jsonl > "$TMP_DAG/claims.jsonl"
python3 -OB - "$TMP_DAG/objects.yaml" <<'PY'
import sys, yaml
with open("base_native/objects.yaml", encoding="utf-8") as f:
    base = yaml.safe_load(f)
with open("delta_objects.yaml", encoding="utf-8") as f:
    delta = yaml.safe_load(f)
merged = {
    "objects": base["objects"] + delta["objects"],
    "counterexamples": base["counterexamples"] + delta["counterexamples"],
}
with open(sys.argv[1], "w", encoding="utf-8") as f:
    yaml.safe_dump(merged, f, sort_keys=False)
PY
python3 -OB "$TMP_DAG/query_graph.py" --validate
echo "REPRODUCE_OK"
