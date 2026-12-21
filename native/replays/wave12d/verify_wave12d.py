#!/usr/bin/env python3
"""Exact Fraction verification for Wave 12D (0 binary floats in assertions).

Verifies:
  1. Analytic boundary EX_PAIR_1_2 = [1, 2] at mu = 4/3 + 1/1000 (and notes the 3-line all-mu>4/3 proof).
  2. Exact continuous-(p, m) interval branch-and-bound lower bounds T_p(V; mu, m) > target
     for ALL real p in (0, 1/2] and ALL real m in (0, mu] (both 0<=j<=u and strict 0<=j<u):
       - EX_FREE_CUTOFF_KILL = [27, 60, 72, 160, 192, 270, 720] at mu = 14/11 + 1/100000 (target 103/100)
       - EX_N7_130           = [9, 20, 24, 35, 42, 90, 108]     at mu = 13/10            (target 1)
       - EX_N6_135           = [7, 16, 20, 25, 56, 70]          at mu = 27/20            (target 1)
       - EX_N6_140           = [16, 20, 25, 56, 70, 160]        at mu = 7/5              (target 1)
       - EX_N7_140           = [9, 11, 21, 24, 49, 81, 189]     at mu = 7/5              (target 1)
       - EX_N10_145          = [5, 8, 9, 10, 18, 19, 33, 65, 117, 143] at mu = 29/20     (target 1)
  3. Exact spot-checks for EX_CUBE_13 = [72, 84, 162, 189, 240, 280, 540, 630] at mu = 5/4 and 16/13 + 1/10000.
  4. Exact Corollary A2 wing-bound algebra and oracle.exact_L sanity checks (all easy LRC sets).
"""
from fractions import Fraction as F
from math import gcd
import oracle


def build_terms(V, D, p_hi, strict_j=False):
    terms = []
    for v in V:
        a = D / v
        for u in V:
            if u == v:
                continue
            b = D / u
            g = gcd(v, u)
            P = v * u
            v1 = v // g
            u1 = u // g
            half = (a + b) / 2
            dmax = half + p_hi * a
            inv = pow(u1, -1, v1) if v1 > 1 else 0
            k = 1
            while F(k * g, P) < dmax:
                d = F(k * g, P)
                r = d - half
                if r + b > 0 and r < p_hi * a and r > -a:
                    i0 = (-k * inv) % v1 if v1 > 1 else 0
                    if strict_j:
                        cnt = sum(1 for t in range(g) if (i0 + t * v1) * u + k * g < P)
                    else:
                        cnt = sum(1 for t in range(g) if (i0 + t * v1) * u + k * g <= P)
                    if cnt > 0:
                        terms.append((cnt, a, b, r))
                k += 1
    return terms


def trunc_cost(V, D, lam):
    return sum(D - min(D, lam * v) for v in V)


def box_lb(V, D, terms, p1, p2, lam1, lam2):
    val = trunc_cost(V, D, lam2)
    for cnt, a, b, r in terms:
        if r <= 0:
            hi = min(a, lam1, (r + b) / p2)
            lo = -r
            if hi > lo:
                val += cnt * (hi - lo)
        elif p1 > 0:
            hi = min(a, lam1, (r + b) / p2)
            lo = r / p1
            if hi > lo:
                val += cnt * (hi - lo)
    return val


def require(cond, msg=""):
    if not cond:
        raise AssertionError(msg)


def certify_gt(V, mu, p_hi, target, strict_j=False, max_nodes=25000):
    V = sorted(V)
    n = len(V)
    require(n >= 2 and all(v > 0 for v in V) and len(set(V)) == n, "invalid V")
    require(mu * (1 + p_hi) < n, "inadmissible p_hi")
    D = mu / n
    terms = build_terms(V, D, p_hi, strict_j=strict_j)
    lam_max = D / V[0]
    lam0 = F(0)
    if mu > target:
        lo, hi = F(0), lam_max
        for _ in range(40):
            mid = (lo + hi) / 2
            if trunc_cost(V, D, mid) > target:
                lo = mid
            else:
                hi = mid
        lam0 = lo
        require(trunc_cost(V, D, lam0) > target, "lam0 trunc_cost <= target")
    p_cuts = [x for x in (F(0), F(1, 10000), F(1, 500), F(1, 50), F(1, 10), F(1, 4)) if x < p_hi] + [p_hi]
    lam_cuts = sorted({lam0, lam_max} | {D / v for v in V if lam0 < D / v < lam_max})
    stack = [
        (p_cuts[i], p_cuts[i + 1], lam_cuts[j], lam_cuts[j + 1])
        for i in range(len(p_cuts) - 1)
        for j in range(len(lam_cuts) - 1)
    ]
    worst_lb = None
    nodes = 0
    while stack:
        p1, p2, l1, l2 = stack.pop()
        nodes += 1
        lb = box_lb(V, D, terms, p1, p2, l1, l2)
        if lb > target:
            if worst_lb is None or lb < worst_lb:
                worst_lb = lb
            continue
        require(nodes <= max_nodes, f"max_nodes exceeded at {(p1, p2, l1, l2, lb)}")
        lm = (l1 + l2) / 2
        pm = (p1 + p2) / 2 if p1 > 0 else p2 / 2
        lb_l = min(box_lb(V, D, terms, p1, p2, l1, lm), box_lb(V, D, terms, p1, p2, lm, l2))
        lb_p = min(box_lb(V, D, terms, p1, pm, l1, l2), box_lb(V, D, terms, pm, p2, l1, l2))
        if lb_l >= lb_p:
            stack.append((p1, p2, l1, lm))
            stack.append((p1, p2, lm, l2))
        else:
            stack.append((p1, pm, l1, l2))
            stack.append((pm, p2, l1, l2))
    require(worst_lb is not None and worst_lb > target, "worst_lb <= target")
    return worst_lb, nodes


def exact_T(V, mu, p, m):
    V = sorted(V)
    n = len(V)
    D = mu / n
    if m >= mu:
        lam = D / V[0]
    else:
        lam = None
        for k in range(1, n + 1):
            s = sum(V[:k])
            cand = (m - (n - k) * D) / s
            lo = D / V[k] if k < n else F(0)
            hi = D / V[k - 1]
            if cand > 0 and lo <= cand <= hi:
                lam = cand
                break
        require(lam is not None, "no cutoff lambda found")
    terms = build_terms(V, D, p, strict_j=False)
    # Include exact r == p*a? For r == p*a, hi - lo <= 0 anyway.
    return trunc_cost(V, D, lam) + sum(
        cnt * max(F(0), min(a, lam, (r + b) / p) - max(F(0), -r, r / p))
        for cnt, a, b, r in terms
    )


def dec_trunc(q, places=6):
    """Exact decimal string truncated down to `places` digits (0 binary floats)."""
    scale = 10 ** places
    n = (q.numerator * scale) // q.denominator
    return f"{n // scale}.{n % scale:0{places}d}"


def main():
    # 1. Analytic check for EX_PAIR_1_2 = [1, 2] at mu = 4/3 + 1/1000 (admissible: mu*(1+p) < 2)
    mu_12 = F(4, 3) + F(1, 1000)
    p_hi_12 = F(2) / mu_12 - 1
    require(p_hi_12 < F(1, 2), "p_hi_12 >= 1/2")
    v_12 = exact_T([1, 2], mu_12, F(1, 4), mu_12)
    require(v_12 == F(1), f"v_12={v_12}")
    v_12_cut = exact_T([1, 2], mu_12, F(1, 4), F(1))
    require(v_12_cut == F(4001, 4000), f"v_12_cut={v_12_cut}")
    print(f"[PASS] EX_PAIR_1_2       n=2  mu={mu_12}  T(p=1/4,m=mu)={v_12}  T(p=1/4,m=1)={v_12_cut}")

    # 2. Exact continuous-(p, m) certificates for all real p in (0, 1/2], m in (0, mu]
    killers = [
        ("EX_FREE_CUTOFF_KILL", [27, 60, 72, 160, 192, 270, 720], F(14, 11) + F(1, 100000), F(103, 100), True),
        ("EX_N7_130",           [9, 20, 24, 35, 42, 90, 108],     F(13, 10),               F(1),        True),
        ("EX_N6_135",           [7, 16, 20, 25, 56, 70],          F(27, 20),               F(1),        False),
        ("EX_N6_140",           [16, 20, 25, 56, 70, 160],        F(7, 5),                 F(1),        False),
        ("EX_N7_140",           [9, 11, 21, 24, 49, 81, 189],     F(7, 5),                 F(1),        False),
        ("EX_N10_145",          [5, 8, 9, 10, 18, 19, 33, 65, 117, 143], F(29, 20),        F(1),        False),
    ]
    for nm, V, mu, tgt, check_strict in killers:
        lb, nodes = certify_gt(V, mu, F(1, 2), tgt, strict_j=False)
        require(lb > tgt, f"{nm}: lb={lb} <= {tgt}")
        s_extra = ""
        if check_strict:
            lb_s, nodes_s = certify_gt(V, mu, F(1, 2), F(1), strict_j=True)
            require(lb_s > F(1), f"{nm} strict: lb={lb_s}")
            s_extra = f" | strict(j<u)>{dec_trunc(lb_s)} ({nodes_s} boxes)"
        print(f"[PASS] {nm:19s} n={len(V):2d} mu={dec_trunc(mu)} T(p,m)>{dec_trunc(lb)} (target {dec_trunc(tgt, 2)}, {nodes} boxes){s_extra}")

    # 3. Verify S=11 exact edge count on EX_FREE_CUTOFF_KILL
    V_kill = [27, 60, 72, 160, 192, 270, 720]
    s11_edges = [
        (v, u)
        for i, v in enumerate(V_kill)
        for u in V_kill[i + 1:]
        if (v + u) // gcd(v, u) == 11
    ]
    require(len(s11_edges) == 10, f"expected 10 S=11 edges, got {len(s11_edges)}")
    sum_2_v1u1 = sum(F(2, (v // gcd(v, u)) * (u // gcd(v, u))) for v, u in s11_edges)
    require(sum_2_v1u1 == F(49, 45), f"sum_2_v1u1={sum_2_v1u1}")
    print(f"[PASS] EX_FREE_CUTOFF_KILL S=11 edges={len(s11_edges)}/21 sum 2/(v1*u1)={sum_2_v1u1}")

    # 4. Exact near-miss check for EX_CUBE_13 = {3,10} x {4,9} x {6,7}
    cube = sorted({x * y * z for x in (3, 10) for y in (4, 9) for z in (6, 7)})
    g = 0
    for x in cube:
        g = gcd(g, x)
    cube = [x // g for x in cube]
    require(cube == [72, 84, 162, 189, 240, 280, 540, 630], f"cube={cube}")
    t_cube_125 = exact_T(cube, F(5, 4), F(1, 20), F(7, 8))
    t_cube_16_13 = exact_T(cube, F(16, 13) + F(1, 10000), F(1, 10), F(7, 10) * (F(16, 13) + F(1, 10000)))
    require(F(99, 100) < t_cube_125 < F(1), f"t_cube_125={t_cube_125}")
    require(F(99, 100) < t_cube_16_13 < F(1), f"t_cube_16_13={t_cube_16_13}")
    print(f"[PASS] EX_CUBE_13        T(5/4, 1/20, 7/8)={dec_trunc(t_cube_125)} | T(16/13+1e-4, 1/10, 0.7mu)={dec_trunc(t_cube_16_13)}")

    # 5. Exact oracle.exact_L sanity checks (all easy LRC instances)
    for nm, V, exp_L in [
        ("EX_FREE_CUTOFF_KILL", [27, 60, 72, 160, 192, 270, 720], F(5, 11)),
        ("EX_N7_130",           [9, 20, 24, 35, 42, 90, 108],     F(5, 11)),
        ("EX_N6_140",           [16, 20, 25, 56, 70, 160],        F(4, 9)),
        ("EX_N6_135",           [7, 16, 20, 25, 56, 70],          F(4, 9)),
        ("EX_CUBE_13",          [72, 84, 162, 189, 240, 280, 540, 630], F(6, 13)),
        ("EX_PAIR_1_2",         [1, 2],                           F(1, 3)),
    ]:
        res = oracle.exact_L(V)
        L = res[0] if isinstance(res, tuple) else res
        require(L == exp_L, f"{nm}: L={L} != {exp_L}")
    print("[PASS] oracle.exact_L verified on all 6 witness sets (EX_FREE_CUTOFF_KILL has true c=35/11).")

    # 6. Exact algebraic check of Corollary A2 optimization
    for mu, p, sigma in ((F(5, 4), F(1, 4), F(1, 10)), (F(14, 11), F(1, 10), F(1, 50))):
        L = (mu + 2 * mu * mu) / sigma
        lhs = sigma - (mu + 2 * mu * mu) / (2 * L)
        rhs_coeff = 1 + L / (2 * p)
        require(lhs / rhs_coeff == (p * sigma * sigma) / (2 * p * sigma + mu + 2 * mu * mu), "Cor A2 algebra mismatch")
    print("[PASS] Corollary A2 algebraic identity verified exactly.")
    print("ALL WAVE 12D CHECKS PASSED (0 binary floats used).")


if __name__ == "__main__":
    main()
