#!/usr/bin/env python3
"""Wave 33B exact verifier: audits of W31A/W31B + unclamped A = a_full/b > 1 breakthrough below r = 1/2.

Exact int / Fraction arithmetic ONLY — zero binary floats, zero assert statements (-O safe).
Imports base_native/native/oracle.py unmodified.
"""
import ast
import json
import math
import pathlib
import sys
from collections import Counter
from fractions import Fraction as F
from math import gcd

import yaml

sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "base_native" / "native"))
import oracle  # noqa: E402
from query_graph import CardLoader, validate  # noqa: E402


def check(cond, msg):
    if not cond:
        raise ValueError(str(msg))


def prod_r(S):
    out = F(1)
    for p in S:
        check(p >= 3 and p % 2 == 1, f"odd prime expected: {p}")
        out *= F(p - 1, p)
    return out


def prod_theta(S):
    out = F(1)
    for p in S:
        check(p >= 3 and p % 2 == 1, f"odd prime expected: {p}")
        out *= F(p - 2, p)
    return out


def prod_theta3(S):
    out = F(1)
    for p in S:
        out *= F(1, 3) if p == 3 else F(p - 3, p)
    return out


def verify_ast_and_protocol():
    """Confirm 0 binary floats, 0 assert statements, and exact oracle path."""
    check(pathlib.Path(oracle.__file__).resolve() == ROOT / "base_native" / "native" / "oracle.py", "oracle path")
    for p in (ROOT / "verify.py",):
        tree = ast.parse(p.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            check(not isinstance(node, ast.Assert), f"assert in {p}")
            if isinstance(node, ast.Constant):
                check(type(node.value) in (int, str, bytes, bool, type(None)), f"non-int constant {p}:{node.lineno}")
            if isinstance(node, ast.Name):
                check(node.id not in ("float", "complex"), f"float/complex name {p}:{node.lineno}")
    bp_lines = (ROOT / "blueprint.md").read_text(encoding="utf-8").splitlines()
    check(len(bp_lines) <= 150, f"blueprint exceeds 150 lines: {len(bp_lines)}")
    # Verify Wave 31A & Wave 31B core mathematical spot-checks via oracle
    check(oracle.exact_L([1, 2, 3, 4, 5])[0] == F(1, 6), "oracle [5]")
    check(oracle.exact_L([1, 2, 3, 4, 6, 9])[0] == F(1, 5), "oracle {1,2,3,4,6,9}")
    return len(bp_lines)


def verify_outward_shift_margins():
    """Verify exact outward-shift clearance margins for R(2h) >= 0 on 2D < 2h <= Ln, b <= 1/4, C = 9/4."""
    # For any delta in (0, 1/10], mesh eta_s = delta/10, and eps <= min(1/100, delta/20):
    # w' <= 9/4, q_R/n = 2 + d (d = D/n <= 1/4 + eps), h >= (1 + delta) * d, 2h <= 1/3 + d.
    # 1. w = q_R - 2h >= 5/3 - eps => |s| = d/w <= (1/4 + eps)/(5/3 - eps); |s_0| <= |s| + eta_s
    #    Check 3 - |s_0| * (9/4) > 2 + d + 1/4
    for delta in (F(1, 10), F(1, 20), F(1, 100)):
        eta_s = delta / 10
        eps = min(F(1, 100), delta / 20)
        for d in (F(1, 100), F(1, 10), F(1, 6), F(1, 4), F(1, 4) + eps):
            qR = 2 + d
            # w = q_R - 2h >= 2 - 1/3 = 5/3 (since 2h <= 1/3 + d)
            s_max = d / F(5, 3) + eta_s
            check(3 - s_max * F(9, 4) > qR + F(1, 4), f"q_R-2h e=3 margin d={d}")
            # w = q_R + 2h >= 2
            s_max2 = d / 2 + eta_s
            check(3 - s_max2 * F(9, 4) > qR + F(1, 4), f"q_R+2h e=3 margin d={d}")
            # w = 2h, h >= (1+delta)*d => s = d/(2h) <= 1/(2*(1+delta)), s_0 <= s + eta_s < 1/2
            s_w = F(1, 2) / (1 + delta)
            s0_hi = s_w + eta_s
            check(s0_hi < F(1, 2), f"s0 < 1/2 delta={delta}")
            # e' = -3, w' = q_R - 3h <= 2 + d - 3*(1+delta)*d = 2 - 2*d - 3*delta*d
            w3_max = 2 - 2 * d - 3 * delta * d
            # Check exact margin: 3 - s0_hi * w3_max > qR + delta / 4
            check(3 - s0_hi * w3_max > qR + delta / 4, f"2h e=-3 margin delta={delta} d={d}")
            # e' = -3, w' = 2*q_R - 3h: since 2h <= 1/3 + d, 3h <= 1/2 + 3d/2, so 2*q_R - 3h >= 7/2 + d/2 > 9/4
            check(2 * qR - (F(1, 2) + F(3, 2) * d) > F(9, 4), "2q_R-3h > 9/4")
            # |e'| >= 4: 4 - s0_hi * (9/4) > qR + 1/2
            check(4 - s0_hi * F(9, 4) > qR + F(1, 2), "e=4 margin")
            # z(2h) = 0 (s_0 = 0): 3 / qR > 1 + 1/4
            check(F(3) / qR > F(5, 4), "z=0 margin")
            # h <= (1/3 + d)/2 < 3/8 (low doubling test range!)
            check((F(1, 3) + d) / 2 < F(3, 8), "low doubling range")
            # 2h <= 1/3 + d < q_R / 2
            check(F(1, 3) + d < qR / 2, "2h < q_R/2")
    # Also check b in (1/6, 1/4]: b + 1/30 < (1/3 + b)/2 = L/2 (for THM_SIX_CONTACT)
    check(F(1, 4) + F(1, 30) < (F(1, 3) + F(1, 4)) / 2, "17/60 < 7/24")
    # Check 4/15 > 1/4
    check(F(4, 15) > F(1, 4), "4/15 > 1/4")
    return True


def verify_quadratic_theta_floor():
    """Verify theta >= (61/96) * r^2 for every set S of odd primes."""
    p3_ratio = F(1, 3) / (F(2, 3) ** 2)
    check(p3_ratio == F(3, 4), "p=3 ratio")
    # For p >= 5: (1 - 2/p)/(1 - 1/p)^2 = 1 - 1/(p-1)^2
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        check(F(p - 2, p) / (F(p - 1, p) ** 2) == 1 - F(1, (p - 1) ** 2), f"identity p={p}")
    # Sum_{p>=5} 1/(p-1)^2 <= 1/16 + 1/36 + sum_{m>=5} 1/(2m)^2 <= 1/16 + 1/36 + sum_{m>=5} 1/(4m(m-1)) = 1/16 + 1/36 + 1/16 = 11/72
    check(F(1, 16) + F(1, 36) + F(1, 16) == F(11, 72), "tail bound")
    for m in range(5, 50):
        check(F(1, 4 * m * m) < F(1, 4 * m * (m - 1)), "telescoping term")
    c_quad = F(3, 4) * (1 - F(11, 72))
    check(c_quad == F(61, 96), "61/96")
    # Verify exact threshold values:
    # 1. Pure THM_THIRD_PAYMENT (no THM_SIX_CONTACT): r >= 39/80
    r1 = F(39, 80)
    v1_hi = 12 * r1 + c_quad * r1 * r1
    v1_lo = 2 * r1 + c_quad * r1 * r1
    check(v1_hi == F(1229007, 204800) and v1_hi > 6, f"r1 hi {v1_hi}")
    check(v1_lo == F(230607, 204800) and v1_lo > 1, f"r1 lo {v1_lo}")
    # 2. With THM_SIX_CONTACT: r >= 36/125
    r2 = F(36, 125)
    v2 = 90 * r2 + 3 * c_quad * r2 * r2
    check(v2 == F(814941, 31250) and v2 > 26, f"r2 {v2}")
    return c_quad, v1_hi, v2


def verify_exact_algebra_and_lp_duals():
    """Verify closed-form geometric series and LP dual certificates via oracle.verify_lp_dual_exact."""
    # Check geometric series identities (exact rationals):
    # sum_{q>=1} (q-1)/2^{2q+2} + sum_{q>=0} q/2^{2q+3}
    #   = (1/4) * sum_{k>=1} k/4^{k+1} + (1/8) * sum_{q>=1} q/4^q
    #   Wait: sum_{q>=1} (q-1) * b/2^{2q+1} + sum_{q>=0} q * b/2^{2q+2}
    #   Check exact finite partial sum + tail:
    #   sum_{q>=1} (q-1)/4^q = (1/4) * sum_{m>=0} m/4^m = (1/4)*(4/9) = 1/9 -> * (1/2) = 1/18
    #   sum_{q>=0} q/4^q = 4/9 -> * (1/4) = 1/9
    #   Total = 1/18 + 1/9 = 1/6!
    sum_m = F(4, 9)  # sum_{m>=1} m/4^m = (1/4)/(3/4)^2 = 4/9
    base_coeff = F(1, 2) * (sum_m / 4) + F(1, 4) * sum_m
    check(base_coeff == F(1, 6), f"base_coeff {base_coeff}")
    # sum_{q>=1} 1/2^{2q+1} = (1/8)*(4/3) = 1/6
    even_r_coeff = F(1, 2) * (F(1, 4) / (1 - F(1, 4)))
    check(even_r_coeff == F(1, 6), "even_r_coeff")
    # sum_{q>=0} 1/2^{2q+2} = (1/4)*(4/3) = 1/3
    odd_th_coeff = F(1, 4) / (1 - F(1, 4))
    check(odd_th_coeff == F(1, 3), "odd_th_coeff")
    # Check THM_W33B_UNCLAMPED_R_CONTACT inequality:
    # For 1/9 < b <= 1/4: w2 = (1/3 - b)/2 < b.
    # b/6 + r*b/6 + theta*(w2/3) <= (1-r)*b/2  <=>  4r + (1/(3b)-1)*theta <= 2
    for b in (F(1, 8), F(1, 6), F(1, 5), F(1, 4)):
        w2 = (F(1, 3) - b) / 2
        check(0 < w2 < b, f"w2 range b={b}")
        r, th = F(32, 65), F(11, 65)
        lhs = (F(1, 6) + r / 6 + th * w2 / (3 * b)) - (1 - r) / 2
        check(lhs == (4 * r + (F(1, 3) / b - 1) * th - 2) / 6, f"R* formula b={b}")
    # Check THM_W33B_SIX_UNCLAMPED_R exact algebra & cancellation:
    # I_{2q} in (b, b+1/30]: sum_{q>=1} (1/30)/2^{2q+1} = (1/30)/6 = 1/180
    # I_{2q+1} in (b, b+1/30]: sum_{q>=0} (1/30)/2^{2q+2} = (1/30)/3 = 1/90
    check(even_r_coeff * F(1, 30) == F(1, 180) and odd_th_coeff * F(1, 30) == F(1, 90), "six measures")
    for b in (F(1, 6) + F(1, 1000), F(1, 5), F(1, 4)):
        w_six = F(1, 30)
        w_th = (F(1, 3) + b) / 2 - b - F(1, 30)
        check(w_th == F(2, 15) - b / 2 and w_th > 0, f"w_th b={b}")
        r, th = F(36, 125), F(1, 10)
        lhs = b / 6 + F(1, 180) * F(2, 3) + (b / 6 - F(1, 180)) * r + F(1, 90) * (r / 2) + (w_th / 3) * th
        rhs = F(1, 2) * ((b - F(1, 6)) * (1 - r) + F(1, 6) * F(1, 3))
        diff = lhs - rhs
        want = r * (2 * b / 3 - F(1, 12)) + th * (F(2, 45) - b / 6) - (b / 3 - F(8, 135))
        check(diff == want, f"six diff b={b}")
        # Without theta:
        lhs0 = b / 6 + F(1, 180) * F(2, 3) + (b / 6 - F(1, 180)) * r
        want0 = r * (2 * b / 3 - F(4, 45)) - (b / 3 - F(8, 135))
        check(lhs0 - rhs == want0, f"six no-theta diff b={b}")
    # Check at b = 1/4: 1080 * diff = 90r + 3*theta - 26; no-theta: 540 * diff0 = 42r - 13
    r, th = F(36, 125), F(1, 10)
    check(1080 * (r * (F(1, 6) - F(1, 12)) + th * (F(2, 45) - F(1, 24)) - (F(1, 12) - F(8, 135))) == 90 * r + 3 * th - 26, "90r+3th-26")
    check(540 * (r * (F(1, 6) - F(4, 45)) - (F(1, 12) - F(8, 135))) == 42 * r - 13, "42r-13")
    # Also certify the local chain minimum for j=2q+1 (q=1) via oracle.verify_lp_dual_exact:
    # Variables x = (v1, v2, v3, v4, R4_extra) in {0,1}^4 x R_>=0? Simple 4-state binary check + LP dual on
    # min (v1 + v2 + v3*P + R4) s.t. v1+v2>=1, v2+v3>=1, v3+v4>=1, R4>=0, R4>=P*Q*(1-v3) (exact relaxation!)
    for P in (0, 1):
        for Q in (0, 1):
            A = [
                [1, 1, 0, 0, 0],     # v1 + v2 >= 1
                [0, 1, 1, 0, 0],     # v2 + v3 >= 1
                [0, 0, 1, 1, 0],     # v3 + v4 >= 1
                [0, 0, P * Q, 0, 1], # R4 + PQ*v3 >= PQ
            ]
            rhs = [1, 1, 1, P * Q]
            cost = [1, 1, P, 0, 1]
            # Dual weights: y = [1, 0, 0, 1] gives 1 + PQ, cost check: [1, 1, PQ, 0, 1] <= [1, 1, P, 0, 1] since PQ <= P!
            y = [1, 0, 0, 1]
            val = oracle.verify_lp_dual_exact(A, rhs, cost, y)
            check(val == 1 + P * Q, f"oracle LP dual j=3 P={P} Q={Q}: {val}")
    # Also certify small-b triple chain R(4m)+R(8m) >= P1*P2*P3 on all 5 valid triples:
    for v1, v2, v3 in ((1, 1, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (0, 1, 0)):
        for P1, P2, P3 in ((p1, p2, p3) for p1 in (0, 1) for p2 in (0, 1) for p3 in (0, 1)):
            r2 = v2 * P2 if v1 == 1 else P1 * P2
            r3 = v3 * P3 if v2 == 1 else P2 * P3
            check(r2 + r3 >= P1 * P2 * P3, f"triple {(v1,v2,v3)} {(P1,P2,P3)}")
    return True


def exact_binary_R_star_b14(S):
    """Exact binary infimum of (R*) at b=1/4, a_full=1/3, verified directly on mod prod(S) chains."""
    M = math.prod(S)
    r = prod_r(S)
    th = prod_theta(S)
    L = F(7, 12)
    b = F(1, 4)
    # Breakpoints for odd m in (0, 7/12]: exact on every dyadic interval since L/2 = 7/24 in (1/4, 1/2), L/4 = 7/48 < 1/4!
    # Check closed-form on I_j (j >= 1, up to truncation j <= 10 + exact tail)
    pts = {F(0), L}
    for val in (b, F(1, 2), L, L / 2, L / 4):
        cur = val
        for _ in range(12):
            if cur <= L:
                pts.add(cur)
            cur /= 2
    pts = sorted(pts)
    cop = [1 if gcd(1 - x, M) == 1 else 0 for x in range(M)]
    tot = F(0)
    tail_lo = pts[1]
    for lo, hi in zip(pts[1:-1], pts[2:]):
        x = (lo + hi) / 2
        meas = (hi - lo) / 2
        vs = []
        j = 0
        while x * (2 ** j) <= L:
            vs.append(x * (2 ** j))
            j += 1
        K = len(vs)
        if K <= 1:
            continue
        sm = 0
        for m in range(M):
            d0 = d1 = 0
            p_prev = 0
            pow2 = 1
            for j in range(1, K):
                pow2 *= 2
                vj, vp = vs[j], vs[j - 1]
                p = cop[(pow2 * m) % M]
                allow00 = (vp >= F(3, 8))
                if vj <= b:
                    nd0 = d1 if not allow00 else min(d0, d1)
                    nd1 = min(d0, d1) + 1
                elif vj <= 2 * b:
                    nd0 = d1 if not allow00 else min(d0, d1)
                    nd1 = min(d0, d1) + p
                else:
                    nd0 = d1 if not allow00 else min(d0, d1)
                    nd1 = min(d0 + (p_prev * p if j >= 2 else 0), d1 + p)
                d0, d1 = nd0, nd1
                p_prev = p
            sm += min(d0, d1)
        tot += meas * F(sm, M)
    # Exact analytical value on (0, 7/12] is (b/6 + r*b/6 + (1/3 - b)*th/6)
    exact_lhs = b / 6 + r * b / 6 + (F(1, 3) - b) * th / 6
    exact_gap = (exact_lhs - (1 - r) * b / 2) / b
    check(exact_gap == (12 * r - 6 + th) / 18, "formula mismatch")
    num_gap = (tot - (1 - r) * b / 2) / b
    # Truncation error on (0, tail_lo] is positive and bounded by 14/2^{12} / b
    check(tail_lo <= F(1, 2048) and num_gap <= exact_gap and exact_gap - num_gap < F(1, 500), f"bin vs exact {S}: {num_gap} vs {exact_gap}")
    return exact_gap, num_gap


def verify_prime_sets():
    """Verify exact closures and survivors for prime sets below r = 1/2."""
    def is_prime(n):
        return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))

    odd_primes = [p for p in range(3, 340) if is_prime(p)]
    # 1. Pure THM_THIRD_PAYMENT (no THM_SIX_CONTACT): closes r >= 39/80
    S_3513 = [3, 5, 13]
    S_5_23 = [5, 7, 11, 13, 17, 19, 23]
    for S, want_r in ((S_3513, F(32, 65)), (S_5_23, F(331776, 676039))):
        r, th = prod_r(S), prod_theta(S)
        check(r == want_r and r < F(1, 2) and r >= F(39, 80), f"closed no-six {S}")
        check(12 * r + th > 6 and 2 * r + th > 1, f"12r+th {S}")
    check(12 * prod_r(S_3513) + prod_theta(S_3513) == F(79, 13), "{3,5,13} exact 79/13")
    # Verify exact binary survivors of (R*) alone at b = 1/4 for {3,5,11} and {3,5,7}
    g3511, _ = exact_binary_R_star_b14([3, 5, 11])
    g357, _ = exact_binary_R_star_b14([3, 5, 7])
    check(g3511 == F(-1, 990) and g357 == F(-13, 630), f"survivors {g3511} {g357}")
    # Verify b* cutoffs where 4r + (1/(3b)-1)theta = 2
    for S, want_b in (([3, 5, 11], F(9, 37)), ([3, 7, 11, 13], F(55, 247)), ([3, 5, 7], F(5, 33))):
        r, th = prod_r(S), prod_theta(S)
        bs = F(1, 3) / (1 + (2 - 4 * r) / th)
        check(bs == want_b and 4 * r + (F(1, 3) / bs - 1) * th == 2, f"b* {S}: {bs}")
    # Small-b floor witness on {3,5,7,11,13}:
    S5 = [3, 5, 7, 11, 13]
    r5, th3_5 = prod_r(S5), prod_theta3(S5)
    b_floor_5 = th3_5 / (24 * (1 - r5) + 21 * th3_5)
    check(b_floor_5 > 0 and b_floor_5 < F(1, 21), f"small-b floor {b_floor_5}")
    # 2. With THM_SIX_CONTACT: closes r >= 36/125 (and r > 13/42 without theta)
    S12 = odd_primes[:12]  # 3..41
    S13 = odd_primes[:13]  # 3..43
    check(S12 == [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41] and S13[-1] == 43, "prime prefixes")
    r12, th12 = prod_r(S12), prod_theta(S12)
    r13, th13 = prod_r(S13), prod_theta(S13)
    check(r12 >= F(36, 125) and 90 * r12 + 3 * th12 > 26, f"S12 closed {r12}")
    check(r13 < F(36, 125) and 90 * r13 + 3 * th13 < 26, f"S13 open {r13}")
    # Without theta: first 9 odd primes (3..29) > 13/42; 10th (3..31) < 13/42
    check(prod_r(odd_primes[:9]) == F(884736, 2800733) > F(13, 42), "S9 > 13/42")
    check(prod_r(odd_primes[:10]) < F(13, 42), "S10 < 13/42")
    # 3-free prefixes: 5..317 (64 primes) >= 36/125; 5..331 (65 primes) < 36/125
    p3free = [p for p in odd_primes if p >= 5]
    check(len(p3free[:64]) == 64 and p3free[63] == 317 and p3free[64] == 331, "3-free indices")
    check(prod_r(p3free[:64]) >= F(36, 125) and prod_r(p3free[:65]) < F(36, 125), "3-free threshold")
    return g3511, g357, r12, r13


def exact_binary_LR_survivor(S, w_R, s):
    """Exact binary evaluation of (L) + w_R*(R*) at b=1/4, a_full=1/3, q_L=1, q_R=s mod prod(S)."""
    M = math.prod(S)
    r = prod_r(S)
    b, a_full, L = F(1, 4), F(1, 3), F(7, 12)
    pts = {F(0), L}
    for val in (a_full, b, 2 * b, L, F(3, 8)):
        cur = val
        for _ in range(10):
            if cur <= L:
                pts.add(cur)
            cur /= 2
    pts = sorted(pts)
    cop = [1 if gcd(x, M) == 1 else 0 for x in range(M)]
    tot = F(0)
    for lo, hi in zip(pts[1:-1], pts[2:]):
        x = (lo + hi) / 2
        meas = (hi - lo) / 2
        vs = []
        j = 0
        while x * (2 ** j) <= L:
            vs.append(x * (2 ** j))
            j += 1
        K = len(vs)
        in_a = vs[0] < a_full
        sm = 0
        for m in range(M):
            d0 = 0
            d1 = 1 if in_a else 0
            p_prev = 0
            pow2 = 1
            for j in range(1, K):
                pow2 *= 2
                vj, vp = vs[j], vs[j - 1]
                h = cop[(1 + pow2 * m) % M]
                p = cop[(s - pow2 * m) % M]
                allow00 = vp >= F(3, 8)
                if vj <= b:
                    cR0 = cR1 = 1
                elif vj <= 2 * b:
                    cR0 = cR1 = p
                else:
                    cR0 = p_prev * p if j >= 2 else 0
                    cR1 = p
                nd0 = d1 if not allow00 else min(d0, d1)
                nd1 = min(d0 + h + w_R * cR0, d1 + h + w_R * cR1)
                d0, d1 = nd0, nd1
                p_prev = p
            sm += min(d0, d1)
        tot += meas * F(sm, M)
    # Tail upper bound on (0, pts[1]] (pts[1] = 1/2048): filling all v_j = 1 costs at most (1+w_R)*(k+1) on m in (L/2^{k+1}, L/2^k]
    # For k >= 10, sum_{k>=10} (k+1) * L / 2^{k+2} = L * 12 / 2^{11} = 7/2048.
    tail_hi = pts[1]
    check(tail_hi <= L / 1024, f"tail_hi {tail_hi}")
    tail_upper = (1 + w_R) * F(12, 2048) * L
    rhs = a_full / 2 + w_R * (1 - r) * b / 2
    return tot + tail_upper - rhs


def verify_merged_dag():
    """Validate base_native (649) + delta_claims.jsonl + delta_objects.yaml via query_graph.validate."""
    base_claims = {}
    for line in (ROOT / "base_native" / "native" / "claims.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            c = json.loads(line)
            base_claims[c["id"]] = c
    check(len(base_claims) == 649, "base claims 649")
    delta_claims = {}
    for line in (ROOT / "delta_claims.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            c = json.loads(line)
            check(c["id"] not in base_claims, f"collision with base: {c['id']}")
            check(c["id"] not in delta_claims, f"duplicate delta id: {c['id']}")
            delta_claims[c["id"]] = c
    base_obj = yaml.load((ROOT / "base_native" / "native" / "objects.yaml").read_text(encoding="utf-8"), Loader=CardLoader)
    delta_obj = yaml.load((ROOT / "delta_objects.yaml").read_text(encoding="utf-8"), Loader=CardLoader)
    check(set(base_obj) == {"objects", "counterexamples"} and set(delta_obj) == {"objects", "counterexamples"}, "sections")
    merged_obj_ids = set()
    for sec in ("objects", "counterexamples"):
        for card in base_obj[sec] + delta_obj[sec]:
            check(card["id"] not in merged_obj_ids, f"duplicate obj id: {card['id']}")
            merged_obj_ids.add(card["id"])
    merged = {**base_claims, **delta_claims}
    errs = validate(merged, merged_obj_ids)
    check(not errs, f"DAG errors: {errs}")
    # Confirm W31A (17) and W31B new (11) audits upgraded properly
    w31a = [c for cid, c in delta_claims.items() if "_W31A_" in cid]
    w31b = [c for cid, c in delta_claims.items() if "_W31B_" in cid]
    w33b = [c for cid, c in delta_claims.items() if "_W33B_" in cid]
    check(len(w31a) == 17 and Counter(c["status"] for c in w31a) == {"AUDITED": 11, "FALSIFIED": 4, "OPEN": 2}, "W31A counts")
    check(len(w31b) == 11 and Counter(c["status"] for c in w31b) == {"AUDITED": 8, "FALSIFIED": 2, "OPEN": 1}, "W31B counts")
    check(len(w33b) == 5 and Counter(c["status"] for c in w33b) == {"PROVED_UNAUDITED": 4, "OPEN": 1}, "W33B counts")
    check(len(delta_claims) == 17 + 35 + 5, f"delta total {len(delta_claims)}")
    return len(merged), len(merged_obj_ids), Counter(c["status"] for c in delta_claims.values())


def main():
    lines = verify_ast_and_protocol()
    print(f"S1 protocol/AST: blueprint {lines} lines, 0 floats, 0 asserts, exact oracle path OK")
    verify_outward_shift_margins()
    print("S2 outward-shift margins on (2D, Ln] (b <= 1/4, C = 9/4) OK")
    c_quad, v1, v2 = verify_quadratic_theta_floor()
    print(f"S3 theta >= {c_quad} r^2: 12r+theta>6 at r=39/80 ({v1}), 90r+3theta>26 at r=36/125 ({v2}) OK")
    verify_exact_algebra_and_lp_duals()
    print("S4 geometric sums, exact cancellation, oracle LP duals, and triple chain OK")
    g3511, g357, r12, r13 = verify_prime_sets()
    print(f"S5 prime sets OK: (R*) survivors {{3,5,11}}={g3511}, {{3,5,7}}={g357}; SIX closes 3..41 ({r12.numerator}/{r12.denominator}) not 3..43 ({r13.numerator}/{r13.denominator})")
    g_lr_3511 = exact_binary_LR_survivor([3, 5, 11], 2, 164)
    g_lr_357 = exact_binary_LR_survivor([3, 5, 7], 1, 59)
    check(g_lr_3511 < F(-1, 20) and g_lr_357 < F(-1, 20), f"LR survivors {g_lr_3511} {g_lr_357}")
    tot_c, tot_o, dcounts = verify_merged_dag()
    print(f"S5b joint (L)+w(R*) exact binary survivors (incl. tail upper): {{3,5,11}} s=164 w=2 gap<={g_lr_3511}; {{3,5,7}} s=59 w=1 gap<={g_lr_357}")
    print(f"S6 merged DAG OK: {tot_c} claims, {tot_o} objects/examples, delta={dict(dcounts)}")
    print("WAVE33B VERIFY OK")


if __name__ == "__main__":
    main()
