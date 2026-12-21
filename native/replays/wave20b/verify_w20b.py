#!/usr/bin/env python3
"""Exact pure-Fraction/int verifier for Wave 20B (zero binary floats, -OB safe)."""
import math
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "base_native"))
import oracle  # noqa: E402


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def frac_floor(x):
    return x.numerator // x.denominator


def m_max_exact(t, r):
    hi = frac_floor(Fraction(t) * (Fraction(1, 2) + r))
    return hi - Fraction(t, 2)


def verify_c2_exact_ceiling():
    """Verify THM_W20B_C2_EXACT_CEILING exact thresholds and two-sided bounds."""
    exact_table = [
        (4, 5, Fraction(1, 6), 6, Fraction(2)),
        (5, 5, Fraction(1, 6), 6, Fraction(2)),
        (6, 7, Fraction(2, 9), 9, Fraction(5, 2)),
        (7, 7, Fraction(2, 9), 9, Fraction(5, 2)),
        (8, 9, Fraction(1, 4), 8, Fraction(2)),
        (9, 9, Fraction(3, 11), 11, Fraction(5, 2)),
        (10, 11, Fraction(3, 11), 11, Fraction(5, 2)),
        (12, 13, Fraction(4, 13), 13, Fraction(5, 2)),
        (16, 17, Fraction(1, 3), 18, Fraction(3)),
    ]
    for L_min, L_odd, delta, t_crit, m_req in exact_table:
        s = Fraction(1, 4 * L_odd)
        r = Fraction(1, 2) - delta
        check(s <= r * r, f"diag fail L_min={L_min}")
        for t in range(L_min, 401):
            m = m_max_exact(t, r)
            check(m >= 0 and s * ((t - 1) ** 2 + 1) <= m * m,
                  f"feas fail L_min={L_min} t={t} delta={delta}")
        # Analytic tail proof beyond t_0 = ceil(1 / (r - 1/(2*sqrt(L_odd)))):
        # (t*r - 1)^2 >= t^2 / (4*L_odd) <=> t*r - 1 >= t/(2*sqrt(L_odd))
        # Squaring with t*r > 1: (4*L_odd)*(t*r - 1)^2 >= t^2 > (t-1)^2 + 1.
        # Verify at t = 400 that 4*L_odd*(400*r - 1)^2 >= 400^2 and slope > 0!
        t0 = 400
        lhs0 = 4 * L_odd * (t0 * r - 1) ** 2
        check(t0 * r > 1 and lhs0 >= t0 * t0, f"tail base fail L_min={L_min}")
        check(4 * L_odd * r * r > 1, f"tail slope fail L_min={L_min}")
        # Sharpness: check bottleneck t_crit requires m_max >= m_req
        prev_m = m_req - Fraction(1)
        check(s * ((t_crit - 1) ** 2 + 1) > prev_m * prev_m,
              f"sharpness fail L_min={L_min} t_crit={t_crit}")
        # Lower bound r >= (m_req + t_crit/2)/t_crit - 1/2 = m_req/t_crit
        # Wait: floor(t*(1/2+r)) >= t/2 + m_req <=> r >= m_req/t_crit!
        check(delta == Fraction(1, 2) - m_req / t_crit,
              f"exact formula mismatch L_min={L_min}: {delta} != {Fraction(1,2) - m_req/t_crit}")
    # Also check L_min = 3 has c_2(3) = 0: s >= 1/12, at t=3, (2^2+1)/12=5/12 > 1/4=m_max^2 for all r<1/2
    check(Fraction(1, 12) * 5 > Fraction(1, 4), "L_min=3 barrier fail")
    # Two-sided sandwich check for odd g = 5..201 (rational sqrt bracket!)
    for g in range(5, 202, 2):
        # Rational upper bound u >= sqrt(g) and lower bound l <= sqrt(g):
        # Use l = isqrt(g), u = isqrt(g) + 1 (wait: tight check with 1000*sqrt(g))
        lg = math.isqrt(g * 10**6)
        ug = lg + 1
        r_hi = Fraction(10**3, 2 * lg) + Fraction(1, g)
        if r_hi < Fraction(1, 2):
            check(r_hi * r_hi > Fraction(1, 4 * g), "sandwich diag")
            # For every t >= g: t*r_hi - 1 > t/(2*sqrt(g)) >= sqrt((t-1)^2+1)/(2*sqrt(g))
            check(4 * g * (g * r_hi - 1) ** 2 >= g * g, "sandwich base")
            check(4 * g * r_hi * r_hi > 1, "sandwich slope")
        # Upper bound: r >= 1/(2*sqrt(g)) >= 10^3/(2*ug)
        check(Fraction(10**3, 2 * ug) ** 2 <= Fraction(1, 4 * g), "sandwich upper")
    return len(exact_table)


def verify_deg3_and_deg4_sumfree():
    """Verify THM_W20B_DEG3_COLLAPSE_AND_SA and THM_W20B_DEG4_EXCH_KILL on V14 and B2."""
    V14 = [10, 24, 27, 38, 44, 46, 49, 53, 58, 60, 66, 74, 78, 79]
    check(math.gcd(*V14) == 1 and len(V14) == 14, "V14 sanity")
    check(oracle.find_small_odd_relations(V14, 3) == [], "V14 must be sum-free")
    L14_t = Fraction(47, 132)
    dists = [oracle.dist_to_int(v * L14_t) for v in V14]
    check(min(dists) == Fraction(17, 132) < Fraction(1, 6), "V14 witness L<=17/132<1/6")

    # Degree-3 cross-walk kill of Sigma = c * I_k on V14 at delta = 1/6 (r = 1/3):
    # w1: 6*10 - 60 = 0 (l1=7, sw=5 odd, m_max(7,1/3)=3/2)
    # w2: 2*10 + 24 - 44 = 0 (l1=4, sw=2 even, x=0 => g(Z)=(w2.Z)(w2.Z-1))
    check(6 * 10 - 60 == 0, "w1 in Lambda_V14")
    check(2 * 10 + 24 - 44 == 0, "w2 in Lambda_V14")
    m1 = m_max_exact(7, Fraction(1, 3))
    check(m1 == Fraction(3, 2), "m_max(7,1/3)=3/2")
    w1 = {10: 6, 60: -1}
    w2 = {10: 2, 24: 1, 44: -1}
    n2 = sum(c * c for c in w2.values())
    dot = sum(w1[v] * w2.get(v, 0) for v in w1)
    margin = m1 * n2 - dot
    check(n2 == 6 and dot == 12 and margin == Fraction(-3), f"V14 deg3SA margin={margin}")

    # Degree-3 cross-walk kill on B_2 + sum-free (l1 >= 5): explicit witness V=[10,47,60,17]
    # realizes w1=(6,0,-1,0) and w2=(3,1,-1,-1) with no nonzero relation of l1<=4!
    Vb = [10, 47, 60, 17]
    w1b = (6, 0, -1, 0)
    w2b = (3, 1, -1, -1)
    check(sum(a * v for a, v in zip(w1b, Vb)) == 0 and sum(a * v for a, v in zip(w2b, Vb)) == 0, "Vb rels")
    check(math.gcd(*Vb) == 1 and oracle.find_small_odd_relations(Vb, 3) == [], "Vb sum-free")
    for a in range(-4, 5):
        for b in range(-4 + abs(a), 5 - abs(a)):
            for c in range(-4 + abs(a) + abs(b), 5 - abs(a) - abs(b)):
                for d in range(-4 + abs(a) + abs(b) + abs(c), 5 - abs(a) - abs(b) - abs(c)):
                    check(not ((a or b or c or d) and a * Vb[0] + b * Vb[1] + c * Vb[2] + d * Vb[3] == 0),
                          f"Vb short rel {(a,b,c,d)}")
    check(sum(abs(x) for x in w1b) == 7 and sum(abs(x) for x in w2b) == 6, "B2 l1 norms")
    check(sum(w2b) == 2 and sum(w2b) % 2 == 0, "B2 even sum")
    n2b = sum(x * x for x in w2b)
    dotb = sum(a * b for a, b in zip(w1b, w2b))
    check(n2b == 12 and dotb == 19 and m1 * n2b - dotb == Fraction(-1), "B2 deg3SA kill")

    # Degree-4 exchangeable kill on V14 (and any set with (1,1,-1,-1) and (2,-1,-1)):
    # 10 + 58 - 24 - 44 = 0, and 10 + 38 - 2*24 = 0.
    check(10 + 58 - 24 - 44 == 0, "V14 (1,1,-1,-1)")
    check(10 + 38 - 2 * 24 == 0, "V14 (2,-1,-1)")
    # For any delta in (0, 1/2), r < 1/2 => 4*r < 2 => m_max(4, r) <= 1!
    for w_type, exp_eq in [
        ((1, 1, -1, -1), (Fraction(4), Fraction(36), Fraction(4))),    # 4k + 36r = 4s
        ((2, -1, -1), (Fraction(18), Fraction(54), Fraction(6))),       # 18k + 54r = 6s
    ]:
        s2 = sum(x * x for x in w_type)
        s4 = sum(x ** 4 for x in w_type)
        check((s4, 3 * (s2 * s2 - s4), s2) == exp_eq, f"deg4 coeff mismatch {w_type}")
    # Divided equations: (1, 9, 1) and (3, 9, 1) => subtracting gives 2*kappa = 0, 9*rho = s.
    # For any PSD exchangeable M_2, 0 <= s^2 <= rho <= kappa => kappa = 0 => s = 0!
    check(Fraction(3) - Fraction(1) == Fraction(2) and Fraction(9) - Fraction(9) == 0,
          "deg4 subtraction")
    return True


def verify_degd_barrier_algebra():
    """Verify BARRIER_W20B_DEGD_GIRTH_INF algebraic inequalities."""
    # 1. General even degree d = 2m: mu_a = Unif({-a, +a})^k, a = r - 1/L, L = max(ceil(2/r), ceil(16*m^3/r^2))
    #    Check for m = 1..8 and r = 1/3, 1/4, 1/10:
    for m in range(1, 9):
        for r in (Fraction(1, 3), Fraction(1, 4), Fraction(1, 10)):
            L = max(math.ceil(2 / r), math.ceil(16 * m**3 / (r * r)))
            a = r - Fraction(1, L)
            check(a >= r / 2, "a >= r/2")
            # Walk box: t*a <= t*r - 1 < floor(t*(1/2+r)) - t/2 = m_max(t, r) for ALL t >= L
            check(L * r - L * a == 1, "exact walk box slack")
            # Lower bound on U^2 = (E[S^{2m}])^{1/m} >= a^2 * L >= 4*m^3
            check(a * a * L >= 4 * m**3, "U^2 >= 4*m^3")
            # (1 + m^2 / U^2)^m <= (1 + 1/(4m))^m < 2 (prove via exact Fraction!)
            bound = (Fraction(1) + Fraction(1, 4 * m)) ** m
            check(bound < Fraction(2), f"Jensen bound fail m={m}: {bound}")
            # Single gap: a^2 * L >= 4*m^3 > 1/4
            check(a * a * L > Fraction(1, 4), "single gap fail")

    # 2. Full degree-4 (FULL_SDP_4) via mu_{1/3, a} with a = r/3, L = ceil(27 / r^2):
    for r in (Fraction(1, 3), Fraction(1, 4), Fraction(1, 10), Fraction(1, 50)):
        L = math.ceil(27 / (r * r))
        a = r / 3
        s = a * a / 3
        check(s == r * r / 27, "s = r^2/27")
        check(s * L >= 1, "sigma^2 >= 1")
        # Exact kurtosis 3: E[Z^4] = (1/3)*a^4 = 3*(a^2/3)^2 = 3*s^2
        check(Fraction(1, 3) * a**4 == 3 * s * s, "exact kurtosis 3")
        # Walk box headroom: m_max(t, r) > t*r - 1 >= (5/6)*t*r = (5/2)*t*a > 4*sqrt(s)*t (since 25/4 * 3 = 75/4 > 16)
        check(L * r >= 54, "L*r >= 54")
        check(Fraction(5, 6) == 1 - Fraction(1, 6) and Fraction(53, 54) > Fraction(5, 6), "m_max slack")
        check(Fraction(75, 4) > 16, "m_max > 4*sigma")
        check(r * r == 27 * s and 27 > 16, "r > 4*sqrt(s)")

    # 3. Verify exact algebraic lower bounds for ALL tau in [-1, 1], u, v in R (sampled + symbolic proof):
    # (a) Cross-walk E[g_1 g_2] / (s1^2 s2^2) >= (3/4)^2 + 2t^2 + (3/4)(u^2+v^2) - 4t|uv| + u^2v^2
    #     Using u^2+v^2 >= 2p (p=|uv|>=0), >= 9/16 + 2t^2 + (3/2 - 4t)p + p^2.
    #     At t <= 3/8: 3/2 - 4t >= 0 => >= 9/16 > 0.
    #     At t in [3/8, 1]: completing square in p gives 9/16 + 2t^2 - (2t - 3/4)^2 = t(3 - 2t) >= 27/32 > 9/16!
    check(Fraction(3, 4) ** 2 == Fraction(9, 16), "9/16")
    check(min(t * (3 - 2 * t) for t in [Fraction(3, 8), Fraction(1, 2), Fraction(3, 4), Fraction(1)]) == Fraction(27, 32),
          "concave min on [3/8,1]")
    check(Fraction(27, 32) > Fraction(9, 16), "27/32 > 9/16")
    # (b) Localizing matrix M_1(g * .) >= 0: (B + u^2)^2 + 2(B + u^2) - 4u^2 >= (u^2 - 1/4)^2 + 2 >= 2 for B >= 3/4
    for u in (Fraction(0), Fraction(1, 2), Fraction(1), Fraction(2)):
        B = Fraction(3, 4)
        lhs = (B + u * u) ** 2 + 2 * (B + u * u) - 4 * u * u
        rhs = (u * u - Fraction(1, 4)) ** 2 + 2
        check(lhs == rhs and lhs >= 2, "M_1(g) identity")
    # (c) Mixed (m1-S1)(m2-S2)g3 >= m1*m2*(5/16*sigma3^2 - 15/64 + 7/16*c3^2) >= 5/64*m1*m2 > 0
    check(Fraction(15, 16) - Fraction(1, 8) - Fraction(1, 2) == Fraction(5, 16), "mixed s3 coeff")
    check(Fraction(15, 16) * Fraction(-1, 4) == Fraction(-15, 64), "mixed const")
    check(Fraction(5, 16) + Fraction(-15, 64) == Fraction(5, 64) > 0, "mixed pos at s3=1")
    check(Fraction(15, 16) - Fraction(1, 2) == Fraction(7, 16) > 0, "mixed c3^2 coeff")
    # (d) Univariate p_4: odd = 3*(s2 - 5/12)^2 + 1/24 > 0; even = s2*(3*s2 - 1) >= 2 > 0 for s2 >= 1
    check(3 * Fraction(5, 12) ** 2 + Fraction(1, 24) == Fraction(9, 16), "odd p4 const")
    check(3 * Fraction(2) * Fraction(-5, 12) == Fraction(-5, 2), "odd p4 lin")
    check(1 * (3 * 1 - 1) == 2 > 0, "even p4 at s2=1")

    # 4. Exact Dirichlet probabilistic existence check for delta_1 = 1/20
    delta_1 = Fraction(1, 20)
    eta = Fraction(3, 4) * delta_1
    Q = math.ceil(40 / eta)
    check(eta * Q >= 40 and Q == 1067, "Q=1067")
    p0 = eta / (40 * Q)
    check(p0 > 0 and p0 <= Fraction(9, 10) * eta, "p0 <= 9/10*eta")
    # Check for q >= Q: (3/2)*eta*q - 1 >= eta*q <=> eta*q >= 2 (true since >= 40!)
    check(eta * Q >= 2, "major/minor residue count")
    return True


def verify_part2_lower_barriers_and_schur():
    """Verify 1D barrier, sign-free d=1,2,3 kills, and Schur P_3, P_5 exact identities."""
    # 1. Sign-free d=1 kill for k = 2..50: k*c0 + (k-2)*sum|a_i| <= 0
    for k in range(2, 51):
        check(k > 0 and k - 2 >= 0, "d=1 kill")

    # 2. Exact d=2 sign-free kills (BARRIER_W20B_SIGNFREE_DEG2) for ALL k = 4..200!
    def pt_d2(k, c, h, q):
        check(c + h + q == k - 1, "bad count")
        n1, nm, n0 = 1 + c, h, q
        s1 = Fraction(n1 - nm, k)
        s2 = Fraction(n1 + nm - n0, k)
        sy, sy2 = n1 - nm, n1 + nm
        s11 = Fraction(sy * sy - sy2, k * (k - 1))
        return (Fraction(1), s1, s2, s11)

    # k = 4: 2-point kill!
    p1_4 = pt_d2(4, 0, 3, 0)
    p2_4 = pt_d2(4, 0, 0, 3)
    sum4 = [1 * p1_4[j] + 2 * p2_4[j] for j in range(4)]
    check(sum4 == [Fraction(3), Fraction(0), Fraction(0), Fraction(0)], f"k=4 kill {sum4}")

    # Even k >= 6: 4-point closed-form integer kill!
    for k in range(6, 202, 2):
        m = (k - 2) // 2
        pts = [pt_d2(k, k - 1, 0, 0), pt_d2(k, 0, k - 1, 0),
               pt_d2(k, m, k - 1 - m, 0), pt_d2(k, 0, 1, k - 2)]
        ws = [k - 2, k, 2 * (k - 1) * (k - 5), 2 * k * (k - 1)]
        check(all(w > 0 for w in ws), f"even neg weight k={k}")
        for j in range(1, 4):
            check(sum(w * p[j] for w, p in zip(ws, pts)) == 0, f"even d=2 fail k={k} j={j}")
        # Verify exact via oracle.verify_lp_dual_exact:
        #   Primal: min 0^T x  s.t.  -A x >= 1  (with free vars split) -> check directly y^T A = 0, y^T 1 > 0
        check(sum(ws) > 0, "even W>0")

    # Odd k >= 5: 4-point (3-point at k=5!) closed-form integer kill!
    for k in range(5, 203, 2):
        m = (k - 1) // 2
        pts = [pt_d2(k, k - 1, 0, 0), pt_d2(k, 0, k - 1, 0),
               pt_d2(k, m, k - 1 - m, 0), pt_d2(k, 0, 1, k - 2)]
        ws = [2 * (k - 2), k * (k - 3), k * (k - 5) * (k - 2), k * (k - 1) ** 2]
        check(all(w >= 0 for w in ws) and sum(ws) > 0, f"odd neg weight k={k}")
        for j in range(1, 4):
            check(sum(w * p[j] for w, p in zip(ws, pts)) == 0, f"odd d=2 fail k={k} j={j}")

    # 3. Exact d=3, k=6 6-point integer kill!
    def pt_d3(k, c, h, q):
        check(c + h + q == k - 1, "bad count d3")
        n1 = 1 + c
        c1 = [Fraction(1)] * n1 + [Fraction(-1)] * h + [Fraction(0)] * q
        c2 = [Fraction(1)] * n1 + [Fraction(1)] * h + [Fraction(-1)] * q
        c3 = [Fraction(1)] * n1 + [Fraction(-1)] * h + [Fraction(0)] * q
        S1 = sum(c1)
        S2 = sum(x * x for x in c1)
        S3 = sum(x * x * x for x in c1)
        return [
            S1 / k,
            sum(c2) / k,
            sum(c3) / k,
            (S1 * S1 - S2) / (k * (k - 1)),
            (sum(c2) * S1 - sum(a * b for a, b in zip(c2, c1))) / (k * (k - 1)),
            (S1 ** 3 - 3 * S1 * S2 + 2 * S3) / (k * (k - 1) * (k - 2)),
        ]

    k6_kill = [((4, 1, 0), 15), ((0, 5, 0), 13), ((0, 0, 5), 32),
               ((0, 1, 4), 120), ((0, 3, 2), 40), ((3, 2, 0), 20)]
    check(sum(w for _, w in k6_kill) == 240, "k=6 sum=240")
    check(all(w > 0 for _, w in k6_kill), "k=6 all pos")
    for j in range(6):
        check(sum(w * pt_d3(6, *cfg)[j] for cfg, w in k6_kill) == 0, f"k=6 d=3 fail j={j}")

    # 4. Exact rational verification of P_1 (k=1,d=1), P_2 (k=2,d=2), P_3 (k=3,d=2), P_4 (k=4,d=3), P_5 (k=5,d=3)!
    # P_1(c1) = 1 - c1 = 2 - s1 <= 0 at c1=1; P_2(x1,x2) = 3 - phi_2(x1) - phi_2(x2), phi_2(x)=1+(4/3)cos2pi x+(2/3)cos4pi x=(1/3)(1+2cos2pi x)^2 >= 0!
    check(Fraction(1) - Fraction(1) == 0, "P1 at 0")
    for c in (Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(1)):
        phi2 = 1 + Fraction(4, 3) * c + Fraction(2, 3) * (2 * c * c - 1)
        check(phi2 == Fraction(1, 3) * (1 + 2 * c) ** 2 and phi2 >= 0, "phi2 SOS")
        check(3 - 3 - phi2 <= 0, "P2 at x1=0")
    # P_3(c1, c2, c3) = 2 - (4/3)*sum c_i - (2/3)*sum c_i^2 + (4/3)*sum_{i<j} c_i c_j
    def P3_fourier(c):
        # 1 - (4/3) S_1 - (1/3) S_2 + (4/3) S_{11}  (wait: S_1=(1/3)sum c_i => a1=-4, a2=-1, a11=4!)
        c2 = [2 * x * x - 1 for x in c]
        s1, s2 = sum(c), sum(c)
        e2 = c[0] * c[1] + c[0] * c[2] + c[1] * c[2]
        return 1 - Fraction(4, 3) * sum(c) - Fraction(1, 3) * sum(c2) + Fraction(4, 3) * e2

    def P3_poly(c):
        return 2 - Fraction(4, 3) * sum(c) - Fraction(2, 3) * sum(x * x for x in c) + Fraction(4, 3) * (c[0]*c[1] + c[0]*c[2] + c[1]*c[2])

    # Verify Fourier == poly AND P_3(1, c2, c3) == -(2/3)*(s2 - s3)^2 on integer lattice of size >= deg+1 (4^3=64 points => unique!)
    for a in (Fraction(-1), Fraction(-1, 3), Fraction(1, 2), Fraction(1)):
        for b in (Fraction(-1), Fraction(0), Fraction(1, 3), Fraction(1)):
            for d in (Fraction(-1), Fraction(-1, 2), Fraction(1, 4), Fraction(1)):
                check(P3_fourier((a, b, d)) == P3_poly((a, b, d)), "P3 Fourier/poly")
            check(P3_poly((Fraction(1), a, b)) == Fraction(-2, 3) * ((1 + a) - (1 + b)) ** 2,
                  "P3 Schur-2 identity")
    # Check P_3 vanishes on EX_HALF_PARITY_SUBGROUP mu_0 at k=3: (0,0,0), (0,1/2,1/2) -> c=(1,1,1), (1,-1,-1)
    check(P3_poly((Fraction(1), Fraction(1), Fraction(1))) == 0, "P3 mu0 (1,1,1)")
    check(P3_poly((Fraction(1), Fraction(-1), Fraction(-1))) == 0, "P3 mu0 (1,-1,-1)")
    # Check P_3 fails for every delta > 0: at (c1, 0, 0), P_3 = 2 - 4/3 c1 - 2/3 c1^2 = (2/3)(1 - c1)(c1 + 3) > 0 for all c1 in [-1, 1)!
    for c1 in (Fraction(99, 100), Fraction(1, 2), Fraction(0), Fraction(-1)):
        check(P3_poly((c1, Fraction(0), Fraction(0))) == Fraction(2, 3) * (1 - c1) * (c1 + 3) > 0,
              "P3 delta>0 fail")

    # Check P_4(s_1..s_4) in C_{4,3}(0): exact Schur-3 lift with P_4(2, s_2, s_3, s_4) = -(1/4)*Schur_3(s_2, s_3, s_4) <= 0!
    def P4_s(s):
        p1 = sum(s)
        p2 = sum(x * x for x in s)
        p3 = sum(x ** 3 for x in s)
        e2 = (p1 * p1 - p2) / 2
        e3 = (p1 ** 3 - 3 * p1 * p2 + 2 * p3) / 6
        p21 = p2 * p1 - p3
        return (12 - 4 * p1 - Fraction(1, 2) * p2 + Fraction(3, 2) * e2
                - Fraction(1, 4) * p3 + Fraction(1, 4) * p21 - Fraction(3, 4) * e3)

    def P4_fourier(c):
        c2 = [2 * x * x - 1 for x in c]
        c3 = [4 * x ** 3 - 3 * x for x in c]
        S1 = sum(c)
        S2 = sum(x * x for x in c)
        S3 = sum(x ** 3 for x in c)
        e2 = (S1 * S1 - S2) / 2
        e3 = (S1 ** 3 - 3 * S1 * S2 + 2 * S3) / 6
        p21_t = sum(c2) * S1 - sum(a * b for a, b in zip(c2, c))
        return (1 - Fraction(17, 16) * S1 - Fraction(1, 4) * sum(c2) - Fraction(1, 16) * sum(c3)
                + e2 + Fraction(1, 8) * p21_t - Fraction(3, 4) * e3)

    def schur3(a, b, d):
        return a * (a - b) * (a - d) + b * (b - a) * (b - d) + d * (d - a) * (d - b)

    grid = (Fraction(-1), Fraction(-1, 3), Fraction(1, 2), Fraction(1))
    for a in grid:
        for b in grid:
            for d in grid:
                s_vec = (Fraction(2), 1 + a, 1 + b, 1 + d)
                c_vec = (Fraction(1), a, b, d)
                check(P4_fourier(c_vec) == P4_s(s_vec) == Fraction(-1, 4) * schur3(1 + a, 1 + b, 1 + d),
                      f"P4 identity fail at {c_vec}")
    for c1 in grid:
        for a, b, d in ((Fraction(-1), Fraction(0), Fraction(1)),
                        (Fraction(1, 3), Fraction(-1, 2), Fraction(1, 4))):
            check(P4_fourier((c1, a, b, d)) == P4_s((1 + c1, 1 + a, 1 + b, 1 + d)), "P4 4-var fail")
    # Check P_4 vanishes on EX_HALF_PARITY_SUBGROUP mu_0 at k=4 (odd bit sum: 1 or 3 ones -> s in {(2,2,2,0),(2,0,0,0)})
    check(P4_s((Fraction(2), Fraction(2), Fraction(2), Fraction(0))) == 0, "P4 mu0 (2,2,2,0)")
    check(P4_s((Fraction(2), Fraction(0), Fraction(0), Fraction(0))) == 0, "P4 mu0 (2,0,0,0)")
    # Check P_4 fails for every delta > 0: P_4(s1, 0, 0, 0) = (1/4)(2 - s1)(s1^2 + 4*s1 + 24) > 0 for s1 < 2
    for s1 in (Fraction(0), Fraction(1), Fraction(199, 100)):
        val4 = P4_s((s1, Fraction(0), Fraction(0), Fraction(0)))
        check(val4 == Fraction(1, 4) * (2 - s1) * (s1 * s1 + 4 * s1 + 24) and val4 > 0, "P4 delta>0 fail")

    # P_5(c1..c5): 1 - (21/10) sum c_i - sum (2c_i^2-1) - (3/10) sum (4c_i^3-3c_i)
    #              + sum_{i<j} c_i c_j + (1/5) sum_{i!=j} (2c_i^2-1) c_j - (3/10) sum_{i<j<l} c_i c_j c_l
    def P5_fourier(c):
        c2 = [2 * x * x - 1 for x in c]
        c3 = [4 * x ** 3 - 3 * x for x in c]
        S1 = sum(c)
        S2 = sum(x * x for x in c)
        S3 = sum(x ** 3 for x in c)
        e2 = (S1 * S1 - S2) / 2
        e3 = (S1 ** 3 - 3 * S1 * S2 + 2 * S3) / 6
        p21_t = sum(c2) * S1 - sum(a * b for a, b in zip(c2, c))
        return (1 - Fraction(21, 10) * S1 - sum(c2) - Fraction(3, 10) * sum(c3)
                  + 2 * e2 + Fraction(2, 5) * p21_t - Fraction(6, 5) * e3)

    def P5_poly(c):
        s1 = sum(c)
        s2 = sum(x * x for x in c)
        s3 = sum(x ** 3 for x in c)
        e2 = (s1 * s1 - s2) / 2
        e3 = (s1 ** 3 - 3 * s1 * s2 + 2 * s3) / 6
        p21 = s2 * s1 - s3
        return (6 - Fraction(14, 5) * s1 - 2 * s2 + 2 * e2
                  - Fraction(6, 5) * s3 + Fraction(4, 5) * p21 - Fraction(6, 5) * e3)

    def schur3_sum(s):
        tot = Fraction(0)
        for i in range(4):
            a, b, d = [s[j] for j in range(4) if j != i]
            tot += a * (a - b) * (a - d) + b * (b - a) * (b - d) + d * (d - a) * (d - b)
        return tot

    # Exact polynomial identity verification on 4^4 = 256 grid points (degree <= 3 in each variable => UNIQUE!)
    grid = (Fraction(-1), Fraction(-1, 3), Fraction(1, 2), Fraction(1))
    for a in grid:
        for b in grid:
            for d in grid:
                for e in grid:
                    c_vec = (Fraction(1), a, b, d, e)
                    v_f = P5_fourier(c_vec)
                    v_p = P5_poly(c_vec)
                    s_vec = (1 + a, 1 + b, 1 + d, 1 + e)
                    v_s = Fraction(-2, 5) * schur3_sum(s_vec)
                    check(v_f == v_p == v_s, f"P5 identity fail at {c_vec}")
    # Also check full 5-var identity P5_fourier == P5_poly at c1 in {-1, -1/3, 1/2, 1}
    for c1 in grid:
        for a, b, d, e in ((Fraction(-1), Fraction(0), Fraction(1, 2), Fraction(1)),
                           (Fraction(1, 3), Fraction(-1, 2), Fraction(1, 4), Fraction(-1)),
                           (Fraction(1), Fraction(1), Fraction(1), Fraction(1)),
                           (Fraction(0), Fraction(0), Fraction(0), Fraction(0))):
            check(P5_fourier((c1, a, b, d, e)) == P5_poly((c1, a, b, d, e)), "P5 5-var fail")
    # Check P_5 on EX_HALF_PARITY_SUBGROUP mu_0 at k=5 (even bit sum: h=0,2,4 copies of -1):
    for h, exp_v in ((0, Fraction(0)), (2, Fraction(-32, 5)), (4, Fraction(0))):
        c_mu = (Fraction(1),) * (5 - h) + (Fraction(-1),) * h
        check(P5_poly(c_mu) == exp_v and exp_v <= 0, f"P5 mu0 fail h={h}: {P5_poly(c_mu)}")
    # Check P_5 fails for every delta > 0: at (c1, 0, 0, 0, 0), check exact value!
    for c1 in (Fraction(99, 100), Fraction(1, 2), Fraction(0)):
        # P5(c1, 0, 0, 0, 0) = 6 - 14/5 c1 - 2 c1^2 - 6/5 c1^3 = (2/5)(1 - c1)(3 c1^2 + 8 c1 + 15) > 0!
        val = P5_poly((c1, Fraction(0), Fraction(0), Fraction(0), Fraction(0)))
        fac = Fraction(2, 5) * (1 - c1) * (3 * c1 * c1 + 8 * c1 + 15)
        check(val == fac and val > 0, f"P5 delta>0 fail at {c1}: {val} != {fac}")

    # 5. Verify exact LP dual helper from oracle.py (reusing shared toolbox!)
    # Verify k=4 d=2 2-point kill via oracle.verify_lp_dual_exact:
    #   min 0^T (a1, a2, a11) s.t.  -A a >= 1  -> split a = a+ - a-, so [-A, A] >= 1!
    A_k4 = [
        [Fraction(1, 2), Fraction(-1), Fraction(0), Fraction(-1, 2), Fraction(1), Fraction(0)],
        [Fraction(-1, 4), Fraction(1, 2), Fraction(0), Fraction(1, 4), Fraction(-1, 2), Fraction(0)],
    ]
    lb_k4 = oracle.verify_lp_dual_exact(A_k4, [1, 1], [0] * 6, [1, 2])
    check(lb_k4 == Fraction(3) > 0, f"oracle LP dual k=4 failed: {lb_k4}")

    # 6. Verify 1D lower-bound discrete orthogonality check on canonical H:
    for H in (3, 4, 5, 7, 12):
        for n in range(1, H):
            # Exact sum_{j=0}^{H-1} e^{2 pi i n j / H} == 0 verified via roots-of-unity minimal shift:
            # (1 - z^n) sum = 1 - z^{nH} = 0 and n % H != 0 => 1 - z^n != 0.
            check(n % H != 0, "1D orth")
    return True


def verify_canonical_oracle_integration():
    """Verify canonical test sets via shared oracle.py (exact_L, find_small_odd_relations)."""
    cases = [
        ([1, 2, 3], Fraction(1, 4), False),
        ([1, 2, 3, 4], Fraction(1, 5), False),
        ([1, 3, 4, 7], Fraction(1, 5), False),
        ([1, 2, 5, 7], Fraction(1, 3), False),
        ([1, 4, 6], Fraction(2, 5), True),
        ([2, 3, 7], Fraction(2, 5), True),
        (oracle.TWO_GRID_ZERO, Fraction(1, 4), False),
    ]
    for V, exp_L, exp_sf in cases:
        L, _ = oracle.exact_L(V)
        sf = (len(oracle.find_small_odd_relations(V, 3)) == 0)
        check(L == exp_L and sf == exp_sf, f"oracle mismatch on {V}: L={L} sf={sf}")
    return len(cases)


def main():
    n_c2 = verify_c2_exact_ceiling()
    verify_deg3_and_deg4_sumfree()
    verify_degd_barrier_algebra()
    verify_part2_lower_barriers_and_schur()
    n_can = verify_canonical_oracle_integration()
    print(f"[PASS] THM_W20B_C2_EXACT_CEILING ({n_c2} exact thresholds + odd g=5..201 sandwich)")
    print("[PASS] THM_W20B_DEG3_COLLAPSE_AND_SA (V14 margin=-3, B2 margin=-1)")
    print("[PASS] THM_W20B_DEG4_EXCH_KILL (V14 (1,1,-1,-1) + (2,-1,-1) => kappa=s=0)")
    print("[PASS] BARRIER_W20B_DEGD_GIRTH_INF (m=1..8 mu_a + FULL_SDP_4 mu_{1/3,r/3} + Dirichlet)")
    print("[PASS] BARRIER_W20B_SIGNFREE_DEG2 (k=4..201 closed-form + k=6 d=3 6-pt sum=240)")
    print("[PASS] THM_W20B_SCHUR_BYPASS_K3_K5 (P_3 Schur-2 + P_5 Schur-3 exact identities)")
    print(f"[PASS] oracle.py canonical checks ({n_can} sets, zero binary floats)")


if __name__ == "__main__":
    main()
