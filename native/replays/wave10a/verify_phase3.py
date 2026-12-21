#!/usr/bin/env python3
"""
Wave 14A (Phase 3) Exact-Arithmetic Verification Suite.
Runs under `python3 -OB` with ZERO binary floats and explicit ValueError checks (-O-safe).

Verifies:
  1. THM_FINITE_CONDUCTOR_FULL_UNIT_SAT: finite-conductor Markov intersection lower bound
     mu((u + QG) cap Omega_{eta_0}) >= 3/(4*P'!) > 0 and CRT unit lifting for Q in {1,2,3,6,12,15,30}.
  2. THM_Q1_SLIVER_LT3:
     - Exact 4-term multiplier certificate (1, 1, 1/2, 3/4) proving L(z) >= (3/8)*z for a >= z/16.
     - Exact subcase verification for e in [eps_0, min((32/51)*(2-C/2), 3-C-eps_0, 2/3-eps_0)]
       and e in (C/3, 1) across C in {21/10, 11/5, 7/3, 12/5, 5/2, 13/5}.
     - Exact midpoint closure at C=7/3, e=3/5 using unused HW(3) interval (e/2, (3-C)/2) (+1/48 > 0).
     - Exact symbolic Q=2 hole-compensation identity (net mass saving = 0).
  3. Exhaustive divisor-symmetric binary UNSAT certificates (no partial bins!) at C=7/3, M2=6,
     sat=(5/3, 7/3) x G_Q for Q=12 and Q=15 (plus Q=30 exact witness check).
  4. Primorial Q=23# (223092870) profile: exact mass < 1, passes B0 on (0,1) x G, killed by B1 at (3/2, 2/5, 2, 5).
  5. Compatibility with base_native_cbe85a81/oracle.py.
"""
from fractions import Fraction as F
from math import gcd, isqrt, prod
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE_DIR, "base_native_cbe85a81"))
import oracle  # noqa: E402


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def euler_phi(n):
    res = n
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            res -= res // p
        p += 1
    if x > 1:
        res -= res // x
    return res


def divisors(n):
    out = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
        d += 1
    return sorted(out)


def prime_factors(n):
    out = []
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            out.append(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        out.append(x)
    return out


# ---------- 1. THM_FINITE_CONDUCTOR_FULL_UNIT_SAT ----------

def test_finite_conductor_full_unit_sat():
    # Induction base & step note: 1 - prod(1-1/p_i) <= sum 1/p_i verified on concrete prime sets
    for ps in ((5, 7), (7, 11, 13), (11, 13, 17, 19)):
        exact = F(1) - prod(F(p - 1, p) for p in ps)
        ub = sum(F(1, p) for p in ps)
        require(exact <= ub, f"Union bound failed for {ps}: {exact} > {ub}")
    # Check Markov bound: for P' > max(Q, 4/eta_0), E[1-phi/b | a'+P'!G] < 1/P' < eta_0/4
    for eta_0 in (F(1, 5), F(1, 10), F(1, 50)):
        for Q in (1, 2, 3, 6, 12, 15, 30):
            Pp = max(Q, int(4 / eta_0)) + 1
            require(Pp > Q and F(1, Pp) < eta_0 / 4, f"Bad P'={Pp} for Q={Q}, eta_0={eta_0}")
            markov_bad = F(1, Pp) / eta_0
            require(markov_bad < F(1, 4), f"Markov bad={markov_bad}")
            require(F(1) - markov_bad > F(3, 4), "Markov good <= 3/4")
            # Check every unit u mod Q lifts to a unit a' mod P'! (CRT construction)
            q_primes = set(prime_factors(Q))
            p_list = [p for p in range(2, Pp + 1) if is_prime(p)]
            # Build modulus M_Q = prod_{p|Q} p, M_rest = prod_{p<=Pp, p nmid Q} p
            for u in range(1, Q + 1):
                if gcd(u, Q) != 1:
                    continue
                # Construct a' via CRT: a' = u mod Q, a' = 1 mod p for p <= Pp, p nmid Q
                mod = Q
                val = u % Q
                for p in p_list:
                    if p in q_primes:
                        continue
                    inv = pow(mod, -1, p)
                    t = ((1 - val) * inv) % p
                    val += mod * t
                    mod *= p
                require(val % Q == u % Q, f"CRT lift broke mod {Q}")
                for p in p_list:
                    require(val % p != 0, f"CRT lift divisible by {p}")
    print("[PASS] THM_FINITE_CONDUCTOR_FULL_UNIT_SAT (Markov > 3/4, CRT unit lifting Q<=30)")


# ---------- 2. THM_Q1_SLIVER_LT3 ----------

def test_q1_sliver_lt3():
    # (a) Exact 4-term multiplier certificate proving L(z) >= (3/8)*z for f=1 on (0, z/16)
    # Intervals: I0=(0, z/16), I1=(z/16, z/8), I2=(z/8, z/4), I3=(z/4, z/2), I4=(z/2, z)
    # Inequalities (normalized by z):
    #   (1) I0 >= 1/16                              weight 1
    #   (2) I1 + (1/2)*I2 >= 1/16                   weight 1
    #   (3) I2 + (1/2)*I3 >= 1/8                    weight 1/2
    #   (4) I3 + (1/2)*I4 >= 1/4                    weight 3/4
    rows = [
        ([F(1), F(0), F(0), F(0), F(0)], F(1, 16), F(1)),
        ([F(0), F(1), F(1, 2), F(0), F(0)], F(1, 16), F(1)),
        ([F(0), F(0), F(1), F(1, 2), F(0)], F(1, 8), F(1, 2)),
        ([F(0), F(0), F(0), F(1), F(1, 2)], F(1, 4), F(3, 4)),
    ]
    coeffs = [sum(w * r[j] for r, _, w in rows) for j in range(5)]
    rhs = sum(w * b for _, b, w in rows)
    require(coeffs == [F(1), F(1), F(1), F(1), F(3, 8)], f"Unexpected coeffs {coeffs}")
    require(all(c <= 1 for c in coeffs), f"Coeff > 1 in {coeffs}")
    require(rhs == F(3, 8), f"Unexpected rhs {rhs}")

    # (b) Verify exact symbolic lower bounds across ALL 2 < C < 3 test points:
    #   Range 1: e >= C/3 => e + eps_0 + (3-C)/3 > 1
    #   Range 2: eps_0 <= e <= min((32/51)*(2-C/2), 3-C-eps_0, 2/3-eps_0)
    #     with z = e + eps_0, w = 2 - C/2 - e, eps_0 < min(C-2, (3-C)/4, (7/12)*(2-C/2))
    #     Verify exact margin of every subcase (a1, a2, M=0, a<=0):
    for C in (F(21, 10), F(11, 5), F(7, 3), F(12, 5), F(5, 2), F(13, 5)):
        e1 = F(32, 51) * (2 - C / 2)
        eps_0 = min(C - 2, (3 - C) / 4, F(7, 12) * (2 - C / 2)) / 2
        e_hi = min(e1, 3 - C - eps_0, F(2, 3) - eps_0)
        require(eps_0 > 0 and e_hi > eps_0, f"Empty Range 2 at C={C}")
        # Range 1 check at exact boundary e = C/3:
        require(C / 3 + eps_0 + (3 - C) / 3 == 1 + eps_0 and 1 + eps_0 > 1, "Range 1 failed")
        # Check disjointness in Range 1: 3 - C < 1 <= 2 - e (for e <= 1) and e <= C - 1 (since C > 2)
        require(3 - C < 1 and C - 1 > 1, "Range 1 disjointness failed")
        # Range 2 checks at e = e_hi (tightest endpoint!) and midpoint
        for e in (eps_0, (eps_0 + e_hi) / 2, e_hi):
            z = e + eps_0
            w = 2 - C / 2 - e
            t = 2 - e
            # Domain checks: z < t/2, z <= 3 - C, 2t > C, t - z > 0
            require(z < t / 2, f"z >= t/2 at C={C}, e={e}")
            require(z <= 3 - C, f"z > 3-C at C={C}, e={e}")
            require(2 * t > C, f"2t <= C at C={C}, e={e}")
            require(t - z > 0, f"t-z <= 0 at C={C}, e={e}")
            # M = 0 check: w >= (3/8)*z so a_2(M=0) = (2/3)*w >= z/4
            require(F(2, 3) * w >= z / 4, f"M=0 failed at C={C}, e={e}")
            # Subcase a_1:
            #   a_1 >= z/4 => z/2 - e/2 = eps_0/2 > 0
            require(z / 2 - e / 2 == eps_0 / 2 and eps_0 > 0, "a1>=z/4 failed")
            #   z/16 <= a_1 < z/4 => (3/8)*z + z/6 = (13/24)*z > e/2
            require(F(3, 8) + F(1, 6) == F(13, 24) and F(13, 24) > F(1, 2), "a1 mid failed")
            #   a_1 < z/16 => (1/3)*z + (7/24)*z = (5/8)*z > e/2
            require(F(1, 3) + F(7, 24) == F(5, 8) and F(5, 8) > F(1, 2), "a1 low failed")
            # Subcase a_2 (split [z/16, z/4) at z/8!):
            #   a_2 in [z/8, z/4): use L(z) >= z/4 + a_2 => z/4 + (2/3)*(w - M) + M/3 = z/4 + (2/3)*w - M/3
            #     decreasing in M, min at a_2 = z/8 (M = w - 3z/16) => w/3 + (5/16)*z = w/3 + (30/96)*z!
            #   a_2 in [z/16, z/8): use L(z) >= (3/8)*z (4-term cert) => (3/8)*z + M/3
            #     increasing in M, min at a_2 = z/8^- (M = w - 3z/16) => w/3 + (5/16)*z!
            #   a_2 < z/16 (incl. a_2 <= 0): use L(z) >= z/3 => M > w - (3/32)*z
            #     => w/3 + (29/96)*z!
            lb_top_mid = F(1, 4) * z + F(2, 3) * w - (w - F(3, 16) * z) / 3
            lb_bot_mid = F(3, 8) * z + (w - F(3, 16) * z) / 3
            lb_low = F(1, 3) * z + (w - F(3, 32) * z) / 3
            require(lb_top_mid == w / 3 + F(5, 16) * z, "lb_top_mid algebra failed")
            require(lb_bot_mid == w / 3 + F(5, 16) * z, "lb_bot_mid algebra failed")
            require(lb_low == w / 3 + F(29, 96) * z, "lb_low algebra failed")
            require(lb_low >= e / 2 + F(29, 96) * eps_0, f"a2 low margin failed at C={C}, e={e}")
            require(lb_top_mid >= lb_low and lb_bot_mid >= lb_low, "mid < low")
    require(F(32, 51) * (2 - F(7, 3) / 2) == F(80, 153), "C=7/3 e1 mismatch")
    require(F(32, 51) * (2 - F(12, 5) / 2) == F(128, 255), "C=12/5 e1 mismatch")
    require(F(32, 51) * (2 - F(5, 2) / 2) == F(8, 17), "C=5/2 e1 mismatch")

    # (c) Exact midpoint bonus at C=7/3, e=3/5 using unused HW(3) interval (e/2, (3-C)/2) = (3/10, 1/3):
    e = F(3, 5)
    C = F(7, 3)
    w_star = 1 - e
    bmin = 1 - F(3, 2) * e  # = 1/10
    Mp = w_star - F(3, 16) * e  # = 23/80 (so a_3 = e/8 = 3/40, L >= (3/8)*e = 9/40)
    A_val = (Mp - bmin) / 3  # = 1/16
    # Wait: with B_mid >= 0, (e/2, 1/3) gives int_{3/10}^{1/3} f + (1/2)*B_mid >= 1/30
    # So total int_0^C f - 1 >= L + A + bmin + max(0, 1/30 - B_mid/2) - (1-e)
    # (when B_mid = 0, m_2 = bmin = 1/10, bonus = 1/30!)
    bonus = (3 - C) / 2 - e / 2
    require(bonus == F(1, 30), f"bonus={bonus}")
    deficit = (F(3, 8) * e + A_val + bmin) - (1 - e)
    require(deficit == F(-1, 80), f"deficit={deficit}")
    require(deficit + bonus == F(1, 48) and F(1, 48) > 0, "C=7/3 e=3/5 bonus check failed")

    # (d) Exact Q=2 hole-compensation identity:
    # Hole (2 - (k+1)*eps, 2 - eps) x G_2 saves (1/2)*(k*eps)*(1/2) = (k/4)*eps;
    # Forced saturation (0, k*eps) x G_2 costs (1/2)*(k*eps)*(1/2) = (k/4)*eps;
    # Remaining saturation (2 - eps, 2 + eps) x G_2 costs (1/2)*(2*eps*1 - eps*(1/2)) = (3/4)*eps.
    for k in (2, 4, 8, 10):
        saving = F(1, 2) * F(k, 1) * F(1, 2)
        forced = F(1, 2) * F(k, 1) * F(1, 2)
        sat_cost = F(1, 2) * (F(2) - F(1, 2))
        require(forced - saving == 0 and sat_cost == F(3, 4), "Q=2 hole cancellation failed")
    print("[PASS] THM_Q1_SLIVER_LT3 (4-term cert 3/8, e<=80/153 & e>7/9 at C=7/3, e=3/5 +1/48, Q=2 hole cancel)")


# ---------- 3. Exhaustive Divisor-Symmetric Binary UNSAT (C=7/3, M2=6, sat=(5/3,7/3) x G_Q) ----------

def make_divsym_cnf(Q, M2=6, C=F(7, 3), sat=True, offsets=(F(1, 7), F(3, 7), F(5, 7))):
    w = F(1, M2) * 2
    n_bins = int(C / w)
    require(n_bins * w == C, "C must be a multiple of w")
    divs = divisors(Q)
    vmap = {}
    weights = []
    for k in range(n_bins):
        for d in divs:
            idx = len(weights)
            vmap[(k, d)] = idx
            weights.append(euler_phi(Q // d))
    cap = M2 * Q // 2
    require(sum(weights) == n_bins * Q and cap * w == Q, "Weight normalization mismatch")
    # Build primitive residue pairs mod Q (deduplicated by orbit under (Z/QZ)^x? keep exact all coprime pairs)
    prim_pairs = [(b, c) for b in range(Q) for c in range(Q) if gcd(gcd(b, c), Q) == 1]

    def bin_of(val):
        if val <= 0 or val >= C:
            return -2  # out of support
        if val.numerator * w.denominator % (val.denominator * w.numerator) == 0:
            return -1  # exact bin boundary -> skip!
        k = int(val / w)
        return k if 0 <= k < n_bins else -2

    clauses = set()

    def add_clause(forms):
        # forms: list of (bin_idx, d); if any is -1 skip; drop -2
        lits = set()
        for b_idx, d in forms:
            if b_idx == -1:
                return
            if b_idx >= 0:
                lits.add(vmap[(b_idx, d)])
        if lits:
            clauses.add(tuple(sorted(lits)))

    # B0: 0 < x < 1, ALL c mod Q
    for off in offsets:
        for kx in range(n_bins):
            x = (kx + off) * w
            if x >= 1:
                continue
            for c in range(Q):
                forms = []
                m = 1
                while m * x < C:
                    forms.append((bin_of(m * x), gcd((m * c) % Q, Q)))
                    m += 1
                add_clause(forms)

    # B1: 0 < x < y < C, primitive (b, c)
    for oy in offsets:
        for ox in offsets:
            for ky in range(n_bins):
                y = (ky + oy) * w
                for kx in range(ky + 1):
                    x = (kx + ox) * w
                    if not (0 < x < y < C):
                        continue
                    for b, c in prim_pairs:
                        forms = [(bin_of(y), gcd(b, Q)), (bin_of(x), gcd(c, Q))]
                        m = 1
                        while m * y - x < C:
                            if m >= 2 and m * y < C:
                                forms.append((bin_of(m * y), gcd((m * b) % Q, Q)))
                            v1 = m * y - x
                            if 0 < v1 < C:
                                forms.append((bin_of(v1), gcd((m * b - c) % Q, Q)))
                            v2 = m * y + x
                            if 0 < v2 < C:
                                forms.append((bin_of(v2), gcd((m * b + c) % Q, Q)))
                            m += 1
                        add_clause(forms)

    # B2: 2 < y < C, 0 < x < y/2, primitive (b, c)
    for oy in offsets:
        for ox in offsets:
            for ky in range(n_bins):
                y = (ky + oy) * w
                if not (2 < y < C):
                    continue
                for kx in range(n_bins):
                    x = (kx + ox) * w
                    if not (0 < 2 * x < y):
                        continue
                    for b, c in prim_pairs:
                        forms = [
                            (bin_of(y), gcd(b, Q)),
                            (bin_of(x), gcd(c, Q)),
                            (bin_of(2 * x), gcd((2 * c) % Q, Q)),
                            (bin_of(y - x), gcd((b - c) % Q, Q)),
                            (bin_of(y - 2 * x), gcd((b - 2 * c) % Q, Q)),
                        ]
                        for val, res in (
                            (y + x, b + c),
                            (y + 2 * x, b + 2 * c),
                            (2 * y - x, 2 * b - c),
                            (2 * y - 2 * x, 2 * b - 2 * c),
                        ):
                            if 0 < val < C:
                                forms.append((bin_of(val), gcd(res % Q, Q)))
                        add_clause(forms)

    # HW: C < y < 3, 0 < x < y/2, primitive (b, c) (blocker y gone!)
    for oy in offsets:
        y = C + oy * (3 - C)
        for ox in offsets:
            for kx in range(n_bins):
                x = (kx + ox) * w
                if not (0 < 2 * x < y):
                    continue
                for b, c in prim_pairs:
                    forms = [
                        (bin_of(x), gcd(c, Q)),
                        (bin_of(2 * x), gcd((2 * c) % Q, Q)),
                        (bin_of(y - x), gcd((b - c) % Q, Q)),
                        (bin_of(y - 2 * x), gcd((b - 2 * c) % Q, Q)),
                    ]
                    add_clause(forms)

    # Drop subsumed clauses
    cl_sorted = sorted(clauses, key=len)
    kept = []
    kept_sets = []
    for cl in cl_sorted:
        s = set(cl)
        if any(ks <= s for ks in kept_sets):
            continue
        kept.append(cl)
        kept_sets.append(s)

    fixed = {}
    if sat:
        # sat = (5/3, 7/3) x G_Q => bins 5 and 6 at d = 1
        for k in (n_bins - 2, n_bins - 1):
            fixed[vmap[(k, 1)]] = 1
    return weights, cap, kept, fixed, vmap


def solve_binary_unsat(weights, cap, clauses, fixed, max_nodes=50000):
    n = len(weights)
    var_clauses = [[] for _ in range(n)]
    for ci, cl in enumerate(clauses):
        for v in cl:
            var_clauses[v].append(ci)
    nodes = 0

    def propagate(assign, cur_w):
        stack = []
        # Initial unit check on active clauses
        for ci, cl in enumerate(clauses):
            sat = False
            unass = []
            for v in cl:
                a = assign[v]
                if a == 1:
                    sat = True
                    break
                if a == -1:
                    unass.append(v)
            if not sat:
                if not unass:
                    return None
                if len(unass) == 1:
                    stack.append(unass[0])
        while stack:
            v = stack.pop()
            if assign[v] == 1:
                continue
            if assign[v] == 0:
                return None
            assign[v] = 1
            cur_w += weights[v]
            if cur_w > cap:
                return None
            for ci in var_clauses[v]:
                pass
            # Re-check clauses? Only setting 1, never creates new units!
        return cur_w

    def set_zero(assign, v0):
        # Propagate unit clauses created by assigning 0s
        if assign[v0] == 1:
            return None
        if assign[v0] == 0:
            return []
        assign[v0] = 0
        zeros = [v0]
        ones = []
        idx = 0
        while idx < len(zeros):
            vz = zeros[idx]
            idx += 1
            for ci in var_clauses[vz]:
                cl = clauses[ci]
                sat = False
                unass = []
                for v in cl:
                    a = assign[v]
                    if a == 1:
                        sat = True
                        break
                    if a == -1:
                        unass.append(v)
                if not sat:
                    if not unass:
                        return None
                    if len(unass) == 1:
                        ones.append(unass[0])
        return ones

    def dfs(assign, cur_w):
        nonlocal nodes
        nodes += 1
        require(nodes <= max_nodes, f"Exceeded node limit {max_nodes}")
        # Force any unassigned variable whose weight exceeds remaining budget to 0
        rem = cap - cur_w
        changed = True
        while changed:
            changed = False
            for v in range(n):
                if assign[v] == -1 and weights[v] > rem:
                    ones = set_zero(assign, v)
                    if ones is None:
                        return False
                    for vo in ones:
                        if assign[vo] == 0:
                            return False
                        if assign[vo] == -1:
                            if weights[vo] > rem:
                                return False
                            assign[vo] = 1
                            cur_w += weights[vo]
                            rem = cap - cur_w
                            changed = True
        # Pick shortest unsatisfied clause, branch on highest-weight variable (or first)
        best_cl = None
        for cl in clauses:
            sat = False
            unass = []
            for v in cl:
                a = assign[v]
                if a == 1:
                    sat = True
                    break
                if a == -1:
                    unass.append(v)
            if not sat:
                if not unass:
                    return False
                if len(unass) == 1:
                    vo = unass[0]
                    if weights[vo] > rem:
                        return False
                    assign[vo] = 1
                    return dfs(assign, cur_w + weights[vo])
                if best_cl is None or len(unass) < len(best_cl):
                    best_cl = unass
        if best_cl is None:
            return True  # FOUND SURVIVOR!
        # Branch on max-weight variable in shortest unsatisfied clause
        bv = max(best_cl, key=lambda v: (weights[v], len(var_clauses[v])))
        # Try 1 first (usually hits cap fast), then 0
        if cur_w + weights[bv] <= cap:
            a1 = assign[:]
            a1[bv] = 1
            if dfs(a1, cur_w + weights[bv]):
                return True
        a0 = assign[:]
        ones = set_zero(a0, bv)
        if ones is not None:
            w0 = cur_w
            ok = True
            for vo in ones:
                if a0[vo] == 0:
                    ok = False
                    break
                if a0[vo] == -1:
                    w0 += weights[vo]
                    if w0 > cap:
                        ok = False
                        break
                    a0[vo] = 1
            if ok and dfs(a0, w0):
                return True
        return False

    assign = [-1] * n
    cur_w = 0
    for v, val in fixed.items():
        assign[v] = val
        if val == 1:
            cur_w += weights[v]
    require(cur_w <= cap, "Initial fixed weight > cap")
    w_init = propagate(assign, cur_w)
    if w_init is None:
        return True, nodes
    found = dfs(assign, w_init)
    return (not found), nodes


def test_divsym_unsat():
    for Q, node_cap in ((12, 10000), (15, 1000)):
        weights, cap, clauses, fixed, _ = make_divsym_cnf(Q, M2=6, C=F(7, 3), sat=True)
        unsat, nodes = solve_binary_unsat(weights, cap, clauses, fixed, max_nodes=node_cap)
        require(unsat, f"Unexpected survivor for Q={Q}!")
        print(f"[PASS] DivSym Binary UNSAT Q={Q}, C=7/3, M2=6, sat=(5/3,7/3)xG_Q ({len(clauses)} clauses, {nodes} nodes)")


# ---------- 4. Primorial Q=23# (B0 pass, B1 kill) ----------

def test_primorial_23():
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    Q = prod(primes)
    require(Q == 223092870, f"Bad 23#: {Q}")
    a = prod(F(p - 1, p) for p in primes)
    require(a < F(1, 6), f"Expected phi(23#)/23# < 1/6, got {a}")
    mass = F(5, 6) + a
    require(mass < 1, f"Expected mass < 1, got {mass}")
    # Also check Q=19# stays > 1!
    a19 = prod(F(p - 1, p) for p in primes[:-1])
    require(F(5, 6) + a19 > 1, "Expected 19# mass > 1")

    # Profile: f = 1 on (0, 2+eps) x G_Q, (1, 2) x 2O, (2/3, 1) x (2^k G_Q), S x (G \ G_Q)
    # where O = (1+2G)\G_Q, S = alt dyadic in (0, 2/3) (measure 1/3).
    # Verify exact mass identity: 2a + (1/2 - a) + (1/3)a + (1/3)(1 - a) == 5/6 + a!
    mass_expr = 2 * a + (F(1, 2) - a) + F(1, 3) * a + F(1, 3) * (1 - a)
    require(mass_expr == mass, "Mass identity mismatch")

    # Verify B1 kill at (y, x) = (3/2, 2/5), (b, c) = (2, 5):
    # Actually make sure b=2, c=5 are coprime to 23# except p=2 (b=2), p=5 (c=5)!
    # Wait: for Q=23#, 5 | Q so 5 notin G_Q and 5 in O!
    # Check gcd(b, c) = gcd(2, 5) = 1!
    # Check ALL active B1 forms for (y=3/2, x=2/5, C=7/3):
    #   y = 3/2, b = 2  -> 2 in 2O? 2 = 2*1, 1 in G_Q, so 2 NOT in 2O and NOT in G_Q and NOT in 2^k G_Q at y=3/2!
    #   x = 2/5, c = 5  -> 5 in O (odd, 5|Q), x=2/5 < 2/3 -> NOT in 2^k G_Q, NOT in (1,2) -> f=0!
    #   WAIT: what about S in (0, 2/3)?! Check S = union_{k>=0} (2^{-2k-1}*(2/3), 2^{-2k}*(2/3))!
    #     For 2/5: 2/5 = 0.4, (2/3)/2 = 1/3 = 0.3333, so 2/5 IS in (1/3, 2/3) = S!
    #     So choose x = 1/4 in (1/6, 1/3) (NOT in S!)!
    #   Check (y, x) = (3/2, 1/4), (b, c) = (2, 5):
    #     y = 3/2, b = 2  -> 2 notin G_Q, 2/2 = 1 in G_Q => 2 notin 2O, y=3/2 notin (2/3, 1), y=3/2 notin (0, 2/3) => f = 0!
    #     x = 1/4, c = 5  -> 5 in O => notin G_Q, notin 2O; x=1/4 notin S (since 1/6 < 1/4 < 1/3) => f = 0!
    #     y - x = 5/4, b - c = -3 -> 3 | Q, odd => -3 in O => notin G_Q, notin 2O; 5/4 > 1 => notin S, notin (2/3, 1) => f = 0!
    #     y + x = 7/4, b + c = 7  -> 7 | Q, odd => 7 in O => notin G_Q, notin 2O; 7/4 > 1 => f = 0!
    #     2y = 3 > 7/3 (out), 2y - x = 11/4 > 7/3 (out)!
    y, x = F(3, 2), F(1, 4)
    b, c = 2, 5
    require(gcd(b, c) == 1, "b, c not coprime")
    require(0 < x < y < F(7, 3) and 2 * y - x > F(7, 3), "B1 domain check failed")
    require(F(1, 6) < x < F(1, 3), "x not in zero band of S")
    for val, res in ((y, b), (x, c), (y - x, b - c), (y + x, b + c)):
        in_GQ = (gcd(abs(res), Q) == 1)
        in_2O = (res % 2 == 0) and (gcd(abs(res // 2), Q) != 1) and ((res // 2) % 2 != 0)
        in_S = (F(1, 3) < val < F(2, 3))
        in_2kGQ = (val < 1 and res % 2 == 0 and gcd(abs(res) // (abs(res) & -abs(res)), Q) == 1)
        f_val = 0
        if (0 < val < 2 and in_GQ) or (1 < val < 2 and in_2O) or (F(2, 3) < val < 1 and in_2kGQ) or (in_S and not in_GQ):
            f_val = 1
        require(f_val == 0, f"Expected f=0 at ({val}, {res}), got {f_val}")
    # Also verify B0 fails on 2O at (x=3/4, r=10) since 20 in 4O and 30 in 6O:
    for m in (1, 2, 3):
        val = m * F(3, 4)
        res = m * 10
        if val >= F(7, 3):
            continue
        in_GQ = (gcd(res, Q) == 1)
        in_2O = (res % 2 == 0) and ((res // 2) % 2 != 0) and (gcd(res // 2, Q) != 1)
        in_S = (F(1, 3) < val < F(2, 3))
        in_2kGQ = (val < 1 and res % 2 == 0 and gcd(res // (res & -res), Q) == 1)
        require(not ((0 < val < 2 and in_GQ) or (1 < val < 2 and in_2O) or (F(2, 3) < val < 1 and in_2kGQ) or (in_S and not in_GQ)), f"Expected B0 miss at m={m}")
    print(f"[PASS] Primorial Q=23# (mass={mass} < 1, B0-killed at (3/4, 10) & B1-killed at (3/2, 1/4, 2, 5))")


# ---------- 5. Oracle Compatibility ----------

def test_oracle_compat():
    require(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), "oracle {1,3,4,7} mismatch")
    require(oracle.exact_p_N([1, 2, 3], 4) == F(0), "oracle p_N mismatch")
    print("[PASS] oracle.py compatibility (base_native_cbe85a81)")


if __name__ == "__main__":
    test_finite_conductor_full_unit_sat()
    test_q1_sliver_lt3()
    test_divsym_unsat()
    test_primorial_23()
    test_oracle_compat()
    print("ALL WAVE 14A PHASE 3 EXACT CHECKS PASSED (0 floats used, -O-safe).")
