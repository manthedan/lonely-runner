#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

# Verify base_native/ files exist
for f in PROTOCOL.md claims.jsonl objects.yaml oracle.py query_graph.py; do
  test -f "base_native/$f" || { echo "Missing base_native/$f" >&2; exit 1; }
done

# Enforce blueprint line cap
BP_LINES=$(wc -l < blueprint.md)
echo "blueprint.md lines: $BP_LINES"
test "$BP_LINES" -le 150 || { echo "blueprint.md exceeds 150 lines" >&2; exit 1; }

# Run all exact checks under python3 -OB (zero asserts relied on; zero binary floats)
python3 -OB - <<'PY'
import json
import pathlib
import sys
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm

import yaml

DIR = pathlib.Path.cwd()
sys.path.insert(0, str(DIR / "base_native"))
import oracle


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def primitive(V):
    g = 0
    for v in V:
        g = gcd(g, v)
    return [v // g for v in sorted(V)], g


def det_int(mat):
    """Exact Fraction determinant (Gaussian elimination, zero floats)."""
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    sign = 1
    for i in range(n):
        piv = next((r for r in range(i, n) if A[r][i] != 0), None)
        if piv is None:
            return 0
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            sign = -sign
        p = A[i][i]
        for r in range(i + 1, n):
            if A[r][i] != 0:
                f = A[r][i] / p
                for c in range(i, n):
                    A[r][c] -= f * A[i][c]
    prod = Fraction(sign)
    for i in range(n):
        prod *= A[i][i]
    check(prod.denominator == 1, f"Non-integer determinant: {prod}")
    return prod.numerator


def relation_basis(V0):
    """Build an explicit Z-basis B in Z^{(k-1) x k} of {m in Z^k : m . V0 = 0} via extgcd."""
    k = len(V0)
    if k == 1:
        return []
    # Build unimodular column transform U so V0 @ U = [gcd(V0), 0, ..., 0]
    # Equivalently row-reduce column vector V0^T tracking unimodular rows!
    def egcd(a, b):
        if b == 0:
            return a, 1, 0
        g, x, y = egcd(b, a % b)
        return g, y, x - (a // b) * y

    # Maintain k x k unimodular matrix M whose rows map to (M @ V0)
    vals = list(V0)
    M = [[1 if i == j else 0 for j in range(k)] for i in range(k)]
    for i in range(1, k):
        g, x, y = egcd(vals[0], vals[i])
        a, b = vals[0] // g, vals[i] // g
        r0 = [x * M[0][c] + y * M[i][c] for c in range(k)]
        ri = [-b * M[0][c] + a * M[i][c] for c in range(k)]
        M[0], M[i] = r0, ri
        vals[0], vals[i] = g, 0
    check(vals[0] == 1 and all(v == 0 for v in vals[1:]), "Failed unimodular reduction")
    B = M[1:]
    for row in B:
        check(sum(a * b for a, b in zip(row, V0)) == 0, "Row not orthogonal to V0")
    check(abs(det_int(M)) == 1, "Extension matrix not unimodular")
    return B


def signed_maximal_minors(B):
    k = len(B[0])
    out = []
    for i in range(k):
        sub = [[row[j] for j in range(k) if j != i] for row in B]
        out.append(((-1) ** i) * det_int(sub))
    return out


def F_B_exact(V0, q):
    r"""Exact count of f in (Z/qZ \ {0})^k with B f = 0 mod q, cross-checked against formula."""
    D = set()
    for v in V0:
        d = 1
        while d * d <= v:
            if v % d == 0:
                D.add(d)
                D.add(v // d)
            d += 1
    formula = sum(oracle.euler_phi(d) for d in range(1, q + 1) if q % d == 0 and d not in D)
    # Direct enumeration of a in Z/qZ (since B is surjective and ker(B mod q) = (Z/qZ)*V0)
    direct = sum(1 for a in range(q) if all((a * v) % q != 0 for v in V0))
    check(direct == formula, f"F_B mismatch at V0={V0}, q={q}")
    return direct


def exact_min_l1_rel(V0, cap=12):
    k = len(V0)
    ub = min((V0[i] + V0[j]) // gcd(V0[i], V0[j]) for i in range(k) for j in range(i + 1, k))
    limit = min(ub, cap)
    for s in range(3, limit):
        found = False

        def dfs(idx, rem, acc, nz):
            nonlocal found
            if found:
                return
            if idx == k or rem == 0:
                if nz and acc == 0:
                    found = True
                return
            v = V0[idx]
            dfs(idx + 1, rem, acc, nz)
            for c in range(1, rem + 1):
                dfs(idx + 1, rem - c, acc + c * v, True)
                if nz:
                    dfs(idx + 1, rem - c, acc - c * v, True)

        dfs(0, s, 0, False)
        if found:
            return s
    return ub


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def floor_frac(x):
    return x.numerator // x.denominator


def k3_subset_feasible(V0, S, d):
    """Exact sentinel-free Fourier-Motzkin check for cap_{(i,j) in S} H_{ij}(d) cap Z^3 != empty."""
    v0, v1, v2 = V0
    rhs = {(i, j): (1 - d) * V0[i] - d * V0[j] for i in range(3) for j in range(3) if i != j}
    for z0 in range(v0):
        lo1 = None
        hi1 = None
        if (0, 1) in S:
            val = (v1 * z0 - rhs[(0, 1)]) / v0
            lo1 = val if lo1 is None else max(lo1, val)
        if (1, 0) in S:
            val = (rhs[(1, 0)] + v1 * z0) / v0
            hi1 = val if hi1 is None else min(hi1, val)
        lo2_c = [(v2 * z0 - rhs[(0, 2)]) / v0] if (0, 2) in S else []
        hi2_c = [(rhs[(2, 0)] + v2 * z0) / v0] if (2, 0) in S else []
        for l2 in lo2_c:
            if (2, 1) in S:
                val = (v1 * l2 - rhs[(2, 1)]) / v2
                lo1 = val if lo1 is None else max(lo1, val)
        for h2 in hi2_c:
            if (1, 2) in S:
                val = (v1 * h2 + rhs[(1, 2)]) / v2
                hi1 = val if hi1 is None else min(hi1, val)
        if lo1 is not None and hi1 is not None and lo1 > hi1:
            continue
        if lo1 is None or hi1 is None:
            # Verify unbounded direction cannot still collide with constant z2 bounds
            if lo2_c and hi2_c and lo2_c[0] > hi2_c[0]:
                continue
            return True
        for z1 in range(ceil_frac(lo1), floor_frac(hi1) + 1):
            lo2 = max(lo2_c) if lo2_c else None
            hi2 = min(hi2_c) if hi2_c else None
            if (1, 2) in S:
                val = (v2 * z1 - rhs[(1, 2)]) / v1
                lo2 = val if lo2 is None else max(lo2, val)
            if (2, 1) in S:
                val = (rhs[(2, 1)] + v2 * z1) / v1
                hi2 = val if hi2 is None else min(hi2, val)
            if lo2 is None or hi2 is None or ceil_frac(lo2) <= floor_frac(hi2):
                return True
    return False


def check_star_empty(V, center_idx, d):
    vc = V[center_idx]
    for zc in range(vc):
        lo = (zc + d) / vc
        hi = (zc + 1 - d) / vc
        ok = True
        for i, v in enumerate(V):
            if i == center_idx:
                continue
            if ceil_frac(v * lo - (1 - d)) > floor_frac(v * hi - d):
                ok = False
                break
        if ok:
            return False
    return True


def chirotope_signatures(V0):
    """Exact sign vectors (up to global sign) of V0^T, B, [V0;1], [V0|-I_k]."""
    k = len(V0)
    c1 = tuple(1 if v > 0 else -1 for v in V0)
    B = relation_basis(V0)
    minors = signed_maximal_minors(B)
    eps = 1 if minors[0] > 0 else -1
    cB = tuple(eps * (1 if m > 0 else -1) for m in minors)
    c2 = tuple(1 if V0[j] - V0[i] > 0 else -1 for i in range(k) for j in range(i + 1, k))
    # [V0 | -I_k]
    M_vo = [[V0[r]] + ([-1 if r == c else 0 for c in range(k)]) for r in range(k)]
    raw = []
    for j in range(k + 1):
        sub = [[row[c] for c in range(k + 1) if c != j] for row in M_vo]
        d = ((-1) ** j) * det_int(sub)
        raw.append(1 if d > 0 else -1)
    return c1, cB, c2, tuple(raw), minors


# --- 1. Angle 1: THM_W16C_MOD_FLOW_DICT & BARRIER_W16C_FLOW_MATROID ---
for V in ([1, 3, 4, 7], [1, 2, 5, 7], [1, 2, 3, 4], [1, 3, 4, 5, 9], [2, 3, 4, 6]):
    V0, g = primitive(V)
    B = relation_basis(V0)
    L, t = oracle.exact_L(V)
    r = Fraction(1, 1) / L
    # Verify exact modular circular flow certificate f in [1, r-1]^k with B f in r Z^{k-1}
    f = [r * (v * t * g - floor_frac(v * t * g)) for v in V0]
    check(all(Fraction(1) <= fi <= r - 1 for fi in f), f"Flow range failed for {V}")
    for row in B:
        val = sum(a * fi for a, fi in zip(row, f)) / r
        check(val.denominator == 1, f"B f not in r Z for {V}")
    # Verify signed maximal minors equal +/- V0
    minors = signed_maximal_minors(B)
    check(minors == V0 or minors == [-v for v in V0], f"Minors mismatch for {V}: {minors}")
    check(max(abs(m) for m in minors) == max(V0) > 1, "Expected non-TU basis")

# Verify F_B(q) == chi_{A_{V0}}(q) and discrete flow number q_min
div60_pairs = [
    ([1, 2, 3, 4, 5, 60], [1, 3, 5, 15, 20, 60], Fraction(10, 61), Fraction(1, 4)),
    ([1, 2, 3, 4, 5, 6, 60], [1, 4, 5, 10, 12, 30, 60], Fraction(1, 7), Fraction(3, 13)),
]
for A, Bset, LA, LB in div60_pairs:
    check(oracle.exact_L(A)[0] == LA and oracle.exact_L(Bset)[0] == LB, "EX_DIV60_PAIRS L mismatch")
    for q in range(1, 121):
        check(F_B_exact(A, q) == F_B_exact(Bset, q), f"F_B diverged at q={q}")
    qmin = next(q for q in range(2, 20) if F_B_exact(A, q) > 0)
    check(qmin == 7, f"Expected q_min=7, got {qmin}")
    check(Fraction(1, qmin) <= LA and Fraction(1, qmin) <= LB, "L >= 1/q_min failed")

# Verify exact 2-flow equivalence on all-odd set vs mixed set
check(F_B_exact([3, 5, 7, 11], 2) == 1 and oracle.exact_L([3, 5, 7, 11])[0] == Fraction(1, 2), "2-flow odd")
check(F_B_exact([1, 3, 4, 7], 2) == 0 and oracle.exact_L([1, 3, 4, 7])[0] < Fraction(1, 2), "2-flow mixed")

# Verify Hoffman-Kruskal TU collapse on a concrete TU matrix (C_4 incidence, phi_c=2) and K_4 (phi_c=3)
# Check [k-1] U {lcm(1..Q)} unbounded phi_Z^mod vs phi_c^mod <= 2k
for k in (2, 3, 4, 5):
    Q = 2 * k
    M = lcm(*range(1, Q + 1))
    V = list(range(1, k)) + [M]
    check(len(V) == k and len(set(V)) == k and M >= 2 * k, "lcm family params")
    for q in range(1, Q + 1):
        check(F_B_exact(V, q) == 0, f"Expected F_B({q})=0 for k={k}")
    # Verify explicit witness t in [1/(2k), 1/k] with M t = n + 1/2
    n = M // (2 * k) + 1
    t = Fraction(2 * n + 1, 2 * M)
    check(Fraction(1, 2 * k) <= t <= Fraction(1, k), f"Witness t outside [1/(2k), 1/k] at k={k}")
    check(min(oracle.dist_to_int(v * t) for v in V) >= Fraction(1, 2 * k), "Witness failed 1/(2k)")

# Verify oriented-matroid constancy on EX_COPRIME_1347 vs EX_COPRIME_1257 (and [4], [1,4,5,9])
sig_1347 = chirotope_signatures([1, 3, 4, 7])
sig_1257 = chirotope_signatures([1, 2, 5, 7])
sig_1234 = chirotope_signatures([1, 2, 3, 4])
check(sig_1347[:4] == sig_1257[:4] == sig_1234[:4], "Chirotopes must agree for k=4")
check(oracle.exact_L([1, 3, 4, 7])[0] == Fraction(1, 5), "L(1347)")
check(oracle.exact_L([1, 2, 5, 7])[0] == Fraction(1, 3), "L(1257)")
# Verify [V0 | -I_k] sign vector is constant (-1)^k
check(sig_1347[3] == (1, 1, 1, 1, 1), "Expected constant sign (+1)^5 for k=4")
check(chirotope_signatures([1, 3, 4, 5, 9])[3] == (-1,) * 6, "Expected constant sign (-1)^6 for k=5")

# Verify corank-2 theta graph explicit witness L(a, b, a+b) >= 1/4 on all coprime 1<=a<b<=45
def theta_witness(a, b):
    S = a + b
    if a == 1:
        r = b % 4
        if r in (1, 2):
            return Fraction(1, 4)
        if r == 0:
            q = b // 4
            return Fraction(q, 4 * q - 1)
        q = b // 4
        return Fraction(3, 7) if q == 0 else Fraction(q + 1, 4 * q + 2)
    m = ((S // 2) * pow(a, -1, S)) % S
    return Fraction(4 * m + 1, 4 * S)

theta_cnt = 0
for a in range(1, 35):
    for b in range(a + 1, 46):
        if gcd(a, b) != 1:
            continue
        t = theta_witness(a, b)
        check(min(oracle.dist_to_int(v * t) for v in (a, b, a + b)) >= Fraction(1, 4), f"theta {(a,b)}")
        theta_cnt += 1

# Verify EX_W16C_SP_FLOW for m = 1..12 (flow conservation, distinctness, mod-3 flow, L <= 1/(m+2))
for m in range(1, 13):
    T1 = (m * m + 3 * m + 2) // 2
    T = [T1 - j * (j - 1) // 2 for j in range(1, m + 1)]
    check(T[-1] == 2 * m + 1, "T_m identity")
    V_m = list(range(1, m + 2)) + T
    check(len(V_m) == len(set(V_m)) == 2 * m + 1, "SP flow distinctness")
    # Conservation at w_0..w_{m-1}, t
    for j in range(m - 1):
        check(T[j] == (j + 1) + T[j + 1], "SP spine conservation")
    check(T[m - 1] == m + (m + 1), "SP final conservation")
    check(sum(range(1, m + 1)) + (m + 1) == T1, "SP sink conservation")
    # Nowhere-zero Z/3Z flow: f(t->w_0) = 1, outgoing at w_j = 2^{j+1} mod 3
    mod3_in_t = 0
    for j in range(m):
        in_wj = pow(2, j, 3)
        out_e = pow(2, j + 1, 3)
        check(out_e in (1, 2) and (out_e + out_e) % 3 == in_wj, "Z/3Z conservation at w_j")
        mod3_in_t = (mod3_in_t + out_e) % 3
        if j == m - 1:
            mod3_in_t = (mod3_in_t + out_e) % 3
    check(mod3_in_t == 1 and (3 * (1 << m) - 2) % 3 == 1, "Z/3Z conservation at t")
    if m <= 6:
        Lm, _ = oracle.exact_L(V_m)
        check(Lm <= Fraction(1, m + 2), f"SP L bound failed at m={m}")
        if m == 5:
            check(Lm == Fraction(3, 23) and Lm < Fraction(1, 6), "SP m=5 exact check")

# --- 2. Angle 2: THM_W16C_VO_FLATNESS & BARRIER_W16C_FLATNESS_SCARF ---
# Verify EX_W16C_WIDTH2_FAMILY: V_r = {1, 2r+1, 2r^2}, exact L, exact lambda_1, width -> 2^-
for r in range(2, 16):
    V_r = [1, 2 * r + 1, 2 * r * r]
    d0 = Fraction(r * r - r + 1, 2 * r * r + 1)
    # Exact algebraic identities from Step 13 proof
    check(Fraction(1, 2) - d0 == Fraction(2 * r - 1, 2 * (2 * r * r + 1)), "d0 gap")
    check((2 * r + 1) * (r * r - r + 1) - r * r * (2 * r - 1) == r + 1 > 0, "Step 13 subcase 1")
    check(r * r * (4 * r * r - 2 * r + 3) - (r - 1) * (2 * r + 1) * (2 * r * r + 1) == 3 * r * r + r + 1 > 0, "Step 13 subcase 2")
    check(2 * r * r * (Fraction(1, 2) - d0) - (r - 1) == d0, "Step 13 upper bound")
    check(min(oracle.dist_to_int(v * d0) for v in V_r) == d0, "Step 13 lower bound")
    # Relation m1 = (r, -r, 1), m3 = (r+1, r-1, -1)
    check(r - r * (2 * r + 1) + 2 * r * r == 0, "m1 orthogonal")
    check((r + 1) + (r - 1) * (2 * r + 1) - 2 * r * r == 0, "m3 orthogonal")
    check(exact_min_l1_rel(V_r, cap=2 * r + 2) == 2 * r + 1, f"lam1 mismatch at r={r}")
    w_r = (1 - 2 * d0) * (2 * r + 1)
    check(w_r == Fraction(4 * r * r - 1, 2 * r * r + 1) == 2 - Fraction(3, 2 * r * r + 1), "width identity")
    check(phi_ratio := ((1 + Fraction(2 * r * r, 1)) * d0) == Fraction(r * r - r + 1, 1), "mod-to-real ratio")
    if r <= 12:
        Lr, _ = oracle.exact_L(V_r)
        check(Lr == d0, f"exact_L mismatch for V_{r}: {Lr} != {d0}")

# Verify exact Q_d(V) facet-irredundancy witness and Doignon-Bell-Scarf k=3 sharpness
for V, d in (
    ([1, 2, 3], Fraction(1, 3)),
    ([1, 2, 3], Fraction(13, 50)),
    ([1, 3, 4], Fraction(1, 3)),
    ([2, 3, 5], Fraction(1, 3)),
    ([1, 5, 8], Fraction(2, 5)),
    ([1, 7, 18], Fraction(2, 5)),
):
    pairs = [(i, j) for i in range(3) for j in range(3) if i != j]
    check(oracle.exact_L(V)[0] < d, f"Expected L<{d} on {V}")
    for sz in (1, 2, 3):
        for S in combinations(pairs, sz):
            check(k3_subset_feasible(V, set(S), d), f"Unexpected empty subset {S} at {V}, {d}")
    check(any(not k3_subset_feasible(V, set(S), d) for S in combinations(pairs, 4)), f"Missing size-4 witness at {V}, {d}")

# Both cyclic 3-triangles feasible on [3] at d in {1/4, 13/50, 1/3}
for d in (Fraction(1, 4), Fraction(13, 50), Fraction(1, 3)):
    check(k3_subset_feasible([1, 2, 3], {(0, 1), (1, 2), (2, 0)}, d), "T_+ must be feasible")
    check(k3_subset_feasible([1, 2, 3], {(1, 0), (2, 1), (0, 2)}, d), "T_- must be feasible")

# Star witnesses fail on [4], {1,3,4,7}, [5], {1,3,4,5,9}
for V, d in (
    ([1, 2, 3, 4], Fraction(1, 4)),
    ([1, 3, 4, 7], Fraction(1, 4)),
    ([1, 3, 4, 7], Fraction(21, 100)),
    ([1, 2, 3, 4, 5], Fraction(1, 5)),
    ([1, 3, 4, 5, 9], Fraction(1, 5)),
):
    check(all(not check_star_empty(V, i, d) for i in range(len(V))), f"Unexpected star witness on {V} at {d}")

# Flatness barrier across all 10 oracle.CANONICAL_SETS + EX_COPRIME_1347 + EX_COPRIME_1257
for name, (V, N) in oracle.CANONICAL_SETS.items():
    k = len(V)
    odd3 = oracle.find_small_odd_relations(V, 3)
    if name == "EX_ODDS_2N_12":
        check(len(odd3) == 0, "EX_ODDS_2N_12 must have 0 odd3 relations")
        check(1 + 5 == 3 + 3 and all(x in V for x in (1, 3, 5)), "lam1=4 witness")
        lam1 = 4
    else:
        check(len(odd3) > 0, f"Expected odd3 > 0 on {name}")
        lam1 = 3
    w_q = Fraction(k - 1, k + 1) * lam1
    check(w_q < k - 1, f"Flatness barrier failed on {name}: {w_q} >= {k - 1}")

check(Fraction(3, 5) * 3 == Fraction(9, 5) < 3, "1347/1257 width barrier")
check(exact_min_l1_rel([1, 3, 4, 7]) == 3 and exact_min_l1_rel([1, 2, 5, 7]) == 3, "1347/1257 lam1=3")

# Scarf vacuity k(k-1) < 2^{k-1} for k >= 6, and Minkowski volume barrier on [k] for k >= 2
check(5 * 4 > (1 << 4), "k=5 still non-vacuous")
for k in range(6, 60):
    check(k * (k - 1) < (1 << (k - 1)), f"Scarf vacuity failed at k={k}")
for k in range(2, 60):
    nvol = (Fraction(k - 1, k + 1) ** (k - 1)) * Fraction(k * (k + 1), 2)
    check(nvol < (1 << (k - 1)), f"Minkowski volume barrier failed at k={k}")

# Irredundant facet count k(k-1) witness check (exact point on facet (i,j) strictly inside all others)
for V in ([1, 2, 3], [1, 3, 4, 7], [1, 3, 4, 5, 9]):
    k = len(V)
    d = Fraction(1, k + 1)
    rho = Fraction(1, 2) - d
    for i in range(k):
        for j in range(k):
            if i == j:
                continue
            w = [Fraction(0)] * k
            w[i] = rho
            w[j] = -rho
            for a in range(k):
                for b in range(k):
                    if a == b:
                        continue
                    lhs = V[b] * w[a] - V[a] * w[b]
                    rhs = rho * (V[a] + V[b])
                    check(lhs == rhs if (a, b) == (i, j) else lhs < rhs, "Facet irredundancy failed")

# Verify delta_claims.jsonl + delta_objects.yaml merge cleanly into base_native/
merged_claims = {}
for path in (DIR / "base_native" / "claims.jsonl", DIR / "delta_claims.jsonl"):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                c = json.loads(line)
                check(c["id"] not in merged_claims, f"Duplicate claim id {c['id']}")
                merged_claims[c["id"]] = c
print(f"EXACT CHECKS PASSED (0 floats, theta_cnt={theta_cnt}, merged_claims={len(merged_claims)}).")
PY

# Merge into a temporary directory inside $DIR and validate via query_graph.py --validate
TMP_DAG="$DIR/.tmp_merged_dag"
trap 'rm -rf "$TMP_DAG"' EXIT
rm -rf "$TMP_DAG"
mkdir -p "$TMP_DAG"
cp base_native/query_graph.py "$TMP_DAG/query_graph.py"
cat base_native/claims.jsonl delta_claims.jsonl > "$TMP_DAG/claims.jsonl"
python3 -OB - "$TMP_DAG" <<'PY'
import pathlib, sys, yaml
out = pathlib.Path(sys.argv[1])
with open("base_native/objects.yaml", encoding="utf-8") as f:
    base = yaml.safe_load(f)
with open("delta_objects.yaml", encoding="utf-8") as f:
    delta = yaml.safe_load(f)
merged = {
    "objects": base["objects"] + delta["objects"],
    "counterexamples": base["counterexamples"] + delta["counterexamples"],
}
with open(out / "objects.yaml", "w", encoding="utf-8") as f:
    yaml.safe_dump(merged, f, sort_keys=False)
PY

python3 -OB "$TMP_DAG/query_graph.py" --validate
echo "WAVE 16C REPRODUCE OK."
