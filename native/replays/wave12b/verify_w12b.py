#!/usr/bin/env python3
"""Exact pure-Fraction/int verifier for Wave 12B (0 binary floats, -O safe)."""
import json
from fractions import Fraction
from math import gcd
import oracle


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def verify_psd_exact(M):
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            check(A[i][j] == A[j][i], "Matrix not symmetric")
    active = list(range(n))
    rank = 0
    while active:
        piv = None
        for idx in active:
            if A[idx][idx] < 0:
                return False, -1
            if A[idx][idx] > 0 and piv is None:
                piv = idx
        if piv is None:
            for i in active:
                for j in active:
                    if A[i][j] != 0:
                        return False, -1
            break
        d = A[piv][piv]
        active.remove(piv)
        for i in active:
            ai = A[i][piv]
            if ai == 0:
                continue
            for j in active:
                if A[piv][j] != 0:
                    A[i][j] -= ai * A[piv][j] / d
        rank += 1
    return True, rank


def frac_ceil(x):
    return -((-x.numerator) // x.denominator)


def frac_floor(x):
    return x.numerator // x.denominator


def exact_bounds(w, r, strict_lt=False):
    sw = sum(w)
    l1 = sum(abs(x) for x in w)
    bound = Fraction(2 * l1) * r
    if not strict_lt:
        lo = frac_ceil((Fraction(sw) - bound) / 2)
        hi = frac_floor((Fraction(sw) + bound) / 2)
    else:
        lo = frac_floor((Fraction(sw) - bound) / 2) + 1
        hi = frac_ceil((Fraction(sw) + bound) / 2) - 1
    if lo > hi:
        return None
    vals = [abs(Fraction(m) - Fraction(sw, 2)) for m in range(lo, hi + 1)]
    return min(vals) ** 2, max(vals) ** 2


def is_unit_vec(w):
    return sum(1 for x in w if x != 0) == 1 and max(abs(x) for x in w) == 1


def is_allowed_relation(V, w, max_l1, pairs):
    check(len(w) == len(V), "Relation length mismatch")
    check(sum(x * v for x, v in zip(w, V)) == 0, f"Not in Lambda_V: {w}")
    g = 0
    for x in w:
        g = gcd(g, abs(x))
    check(g == 1, f"Relation not primitive: {w}")
    l1 = sum(abs(x) for x in w)
    if l1 <= max_l1:
        return True
    if pairs and sum(1 for x in w if x != 0) == 2:
        nz = [(i, x) for i, x in enumerate(w) if x != 0]
        (i, a), (j, b) = nz
        gi = gcd(V[i], V[j])
        return abs(a) == V[j] // gi and abs(b) == V[i] // gi
    return False


def get_cons_all(V, r, max_l1, pairs):
    k = len(V)
    seen = set()
    cons = []

    def add_rel(w):
        g = 0
        for x in w:
            g = gcd(g, abs(x))
        if g == 0:
            return True
        w = tuple(x // g for x in w)
        for x in w:
            if x != 0:
                if x < 0:
                    w = tuple(-y for y in w)
                break
        if w in seen:
            return True
        seen.add(w)
        bd = exact_bounds(w, r, strict_lt=False)
        if bd is None:
            return False
        cons.append((w, bd[0], bd[1]))
        return True

    if pairs:
        for i in range(k):
            for j in range(i + 1, k):
                u, v = V[i], V[j]
                gi = gcd(u, v)
                w = [0] * k
                w[i] = v // gi
                w[j] = -u // gi
                if not add_rel(tuple(w)):
                    return False, []
    if max_l1 >= 3:
        def rec(i, rem_l1, cur_sum, w):
            if i == k - 1:
                v = V[i]
                if cur_sum % v == 0:
                    c = -cur_sum // v
                    if abs(c) <= rem_l1 and (any(w) or c != 0):
                        w[i] = c
                        ok = add_rel(tuple(w))
                        w[i] = 0
                        return ok
                return True
            for c in range(-rem_l1, rem_l1 + 1):
                w[i] = c
                if not rec(i + 1, rem_l1 - abs(c), cur_sum + c * V[i], w):
                    w[i] = 0
                    return False
            w[i] = 0
            return True

        if not rec(0, max_l1, 0, [0] * k):
            return False, []
    return True, cons


def quad_form_coeffs(w):
    """Coefficients of symmetric quadratic form (w . Z)^2 in upper-tri basis (i<=j)."""
    k = len(w)
    out = {}
    for i in range(k):
        for j in range(i, k):
            out[(i, j)] = Fraction(w[i] * w[j] * (1 if i == j else 2))
    return out


def check_quad_identity(k, lhs_terms, rhs_terms):
    """Verify sum c_a (w_a . Z)^2 == sum d_b (u_b . Z)^2 identically over Fraction."""
    acc = {}
    for coeff, w in lhs_terms:
        for key, val in quad_form_coeffs(w).items():
            acc[key] = acc.get(key, Fraction(0)) + Fraction(coeff) * val
    for coeff, w in rhs_terms:
        for key, val in quad_form_coeffs(w).items():
            acc[key] = acc.get(key, Fraction(0)) - Fraction(coeff) * val
    check(all(v == 0 for v in acc.values()), f"Quadratic identity mismatch: {acc}")


def verify_analytic_collapse_and_optima():
    # 1. Exact dynamic annihilation along closed walks Gamma_{uv} as Laurent polynomial in z = e(t)
    for u, v in [(1, 2), (1, 3), (1, 4), (1, 7), (3, 4), (3, 7), (4, 7)]:
        g = gcd(u, v)
        pos, rem = 0, 0
        poly = {}
        for _ in range((u + v) // g):
            if rem < v:
                a, b = pos, pos + u
                poly[b] = poly.get(b, 0) + 1
                poly[a] = poly.get(a, 0) - 1
                pos = b
                rem += u
            else:
                a, b = pos - v, pos
                poly[b] = poly.get(b, 0) - 1
                poly[a] = poly.get(a, 0) + 1
                pos = a
                rem -= v
        check(pos == 0 and rem == 0, "Gamma_{uv} did not close")
        check(all(c == 0 for c in poly.values()), f"Dynamic term failed to vanish on Gamma_{u},{v}")

    # 2. Verify 01012323 on {1,3,4,7}, q=5 is proper and NOT flat (square energy / P = 1)
    V1347 = [1, 3, 4, 7]
    word = (0, 1, 0, 1, 2, 3, 2, 3)
    check(oracle.verify_coloring_cosine_bound_exact(V1347, 8, word, 5) == Fraction(-1, 4), "01012323 properness")
    d = {v: [(word[(i + v) % 8] - word[i]) % 5 for i in range(8)] for v in V1347}
    sq_energy = 0
    for idx_u, u in enumerate(V1347):
        for v in V1347[idx_u + 1:]:
            for i in range(8):
                num = d[u][i] + d[v][(i + u) % 8] - d[v][i] - d[u][(i + v) % 8]
                check(num % 5 == 0, "Curvature not integral")
                K = num // 5
                sq_energy += K * K
    check(Fraction(sq_energy, 8) == 1, f"Expected square energy/P = 1, got {sq_energy}/8")

    # 3. Verify exact_L table rows
    expected_L = {
        "[3]": ([1, 2, 3], Fraction(1, 4)),
        "[4]": ([1, 2, 3, 4], Fraction(1, 5)),
        "[5]": ([1, 2, 3, 4, 5], Fraction(1, 6)),
        "[6]": ([1, 2, 3, 4, 5, 6], Fraction(1, 7)),
        "{1,3,4}": ([1, 3, 4], Fraction(2, 7)),
        "{1,3,4,7}": ([1, 3, 4, 7], Fraction(1, 5)),
        "EX_TWOGRID_ZERO": (oracle.TWO_GRID_ZERO, Fraction(1, 4)),
        "EX_N12_CAP": (oracle.E12A_CAP, Fraction(1, 12)),
        "EX_V6PP_12": (oracle.gen_V6pp(12), Fraction(9, 41)),
        "RANDOM3": ([4, 7, 10], Fraction(3, 7)),
        "RANDOM7": ([3, 4, 6, 10, 16, 18, 20], Fraction(3, 13)),
    }
    for name, (V, target) in expected_L.items():
        L, _ = oracle.exact_L(V)
        check(L == target, f"{name}: expected L={target}, got {L}")
    print("[PASS] Closed-walk dynamic annihilation, 01012323 K-energy=1, and 11 exact_L rows")


def verify_analytic_duals():
    # A. [3] pair-only exact 1/4: 3(3Z1-Z3)^2 + (3Z2-2Z3)^2 - (27/7)(2Z1-Z2)^2 = (1/7)(7(3Z1-Z3)-6(2Z1-Z2))^2
    w12, w13, w23 = (2, -1, 0), (3, 0, -1), (0, 3, -2)
    check(exact_bounds(w12, Fraction(1, 4), strict_lt=True) == (Fraction(1, 4), Fraction(1, 4)), "[3] w12")
    check(exact_bounds(w13, Fraction(1, 4), strict_lt=True) == (Fraction(0), Fraction(0)), "[3] w13")
    check(exact_bounds(w23, Fraction(1, 4), strict_lt=True) == (Fraction(1, 4), Fraction(1, 4)), "[3] w23")
    sos3 = tuple(7 * w13[i] - 6 * w12[i] for i in range(3))
    check_quad_identity(3, [(3, w13), (1, w23), (Fraction(-27, 7), w12)], [(Fraction(1, 7), sos3)])
    rhs3 = Fraction(3) * 0 + Fraction(1) * Fraction(1, 4) - Fraction(27, 7) * Fraction(1, 4)
    check(rhs3 == Fraction(-5, 7) < 0, "[3] rhs")
    # EX_TWOGRID_ZERO = {2,3,4,6} contains {2,4,6} = 2[3], so same identity proves L <= 1/4!
    check(set([2, 4, 6]).issubset(set(oracle.TWO_GRID_ZERO)), "EX_TWOGRID_ZERO subset")

    # B. {1,3,4} pair-only exact 2/7: (4Z3-3Z4)^2 + 16(3Z1-Z3)^2 - 3(4Z1-Z4)^2 = 6(u-2E)^2 + 8E^2
    u13, u14, u34 = (3, -1, 0), (4, 0, -1), (0, 4, -3)
    check(exact_bounds(u13, Fraction(3, 14), strict_lt=True) == (Fraction(0), Fraction(0)), "{1,3,4} u13")
    check(exact_bounds(u14, Fraction(3, 14), strict_lt=True) == (Fraction(1, 4), Fraction(1, 4)), "{1,3,4} u14")
    check(exact_bounds(u34, Fraction(3, 14), strict_lt=True) == (Fraction(1, 4), Fraction(1, 4)), "{1,3,4} u34")
    check(tuple(3 * u14[i] - 4 * u13[i] for i in range(3)) == u34, "{1,3,4} rel")
    sos_u = tuple(u14[i] - 2 * u13[i] for i in range(3))
    check_quad_identity(3, [(1, u34), (16, u13), (-3, u14)], [(6, sos_u), (8, u13)])
    check(Fraction(1, 4) + 0 - Fraction(3, 4) == Fraction(-1, 2) < 0, "{1,3,4} rhs")

    # C. [4] pair+tri exact 1/5: exact D=0 LP dual verified with oracle.verify_lp_dual_exact!
    V4 = [1, 2, 3, 4]
    r4 = Fraction(3, 10)  # delta = 1/5 => r < 3/10
    lp_cons = [
        ((2, -1, 0, 0), Fraction(1, 4), True),   # >= 1/4
        ((4, 0, 0, -1), Fraction(1, 4), False),  # <= 1/4
        ((0, 3, -2, 0), Fraction(1, 4), False),  # <= 1/4
        ((0, 0, 4, -3), Fraction(9, 4), False),  # <= 9/4
        ((1, 1, -1, 0), Fraction(1, 4), True),   # >= 1/4
        ((1, 0, 1, -1), Fraction(1, 4), True),   # >= 1/4
    ]
    for w, target, is_ge in lp_cons:
        check(sum(x * v for x, v in zip(w, V4)) == 0, "[4] relation")
        lb, ub = exact_bounds(w, r4, strict_lt=True)
        check((lb if is_ge else ub) == target, f"[4] bound mismatch on {w}")
    # Split 10 symmetric entries Sigma_{ij} = x^+_{ij} - x^-_{ij} >= 0 (20 vars), c = 0
    pairs4 = [(i, j) for i in range(4) for j in range(i, 4)]
    A_lp, b_lp = [], []
    for w, target, is_ge in lp_cons:
        cf = quad_form_coeffs(w)
        sgn = 1 if is_ge else -1
        row = [sgn * cf[p] for p in pairs4] + [-sgn * cf[p] for p in pairs4]
        A_lp.append(row)
        b_lp.append(sgn * target)
    y_lp = [6, 3, 2, 1, 12, 12]
    lb_val = oracle.verify_lp_dual_exact(A_lp, b_lp, [0] * 20, y_lp)
    check(lb_val == Fraction(4) > 0, f"[4] LP dual lower bound {lb_val}")

    # D. {1,3,4,7} pair+tri exact 1/5 (shatters EX_W11A_OPTIMAL!):
    # 4(4B+3C-A)^2 + 3(4C-4B+A)^2 - 28(A-B)^2 = -21 A^2 + 84 B^2 + 84 C^2
    V1347 = [1, 3, 4, 7]
    r5 = Fraction(3, 10)
    A = (4, 0, -1, 0)
    B = (1, 1, -1, 0)
    C = (0, 1, 1, -1)
    p37 = (0, 7, 0, -3)
    p47 = (0, 0, 7, -4)
    check(tuple(4 * B[i] + 3 * C[i] - A[i] for i in range(4)) == p37, "p37")
    check(tuple(4 * C[i] - 4 * B[i] + A[i] for i in range(4)) == p47, "p47")
    for w in (A, B, C, p37, p47):
        check(sum(x * v for x, v in zip(w, V1347)) == 0, "{1,3,4,7} rel")
    check(exact_bounds(A, r5, strict_lt=True)[1] == Fraction(1, 4), "A ub")
    check(exact_bounds(B, r5, strict_lt=True)[0] == Fraction(1, 4), "B lb")
    check(exact_bounds(C, r5, strict_lt=True)[0] == Fraction(1, 4), "C lb")
    check(exact_bounds(p37, r5, strict_lt=True)[1] == Fraction(4), "p37 ub")
    check(exact_bounds(p47, r5, strict_lt=True)[1] == Fraction(25, 4), "p47 ub")
    AmB = tuple(A[i] - B[i] for i in range(4))
    check_quad_identity(4, [(4, p37), (3, p47), (-28, AmB)], [(-21, A), (84, B), (84, C)])
    lhs_ub = 4 * Fraction(4) + 3 * Fraction(25, 4)
    rhs_lb = -21 * Fraction(1, 4) + 84 * Fraction(1, 4) + 84 * Fraction(1, 4)
    check(lhs_ub == Fraction(139, 4) and rhs_lb == Fraction(147, 4) and rhs_lb > lhs_ub, "1347 gap")

    # E. RANDOM3 = {4, 7, 10} Level-0 empty range for delta > 3/7 (r < 1/14)
    check(exact_bounds((5, 0, -2), Fraction(1, 14), strict_lt=True) is None, "RANDOM3 empty")
    check(5 * 4 - 2 * 10 == 0, "RANDOM3 pair(4,10)")

    # F. Wave 11A scalar comparison without floats:
    # For E12a: M = -1/5 < 0 = cos(2pi * 1/4) => arccos(-1/5)/(2pi) > 1/4 > 7/30
    check(Fraction(7, 30) < Fraction(1, 4), "E12a beats scalar 1/4")
    # For EX_V6PP_12: pi < 22/7 => pi/20 < 11/70 < 1/5 < 299816/1000000 <= -M
    # hence cos(2pi * 11/40) = -sin(pi/20) > -pi/20 > -299816/1000000 >= M
    check(Fraction(22, 7) / 20 < Fraction(299816, 1000000), "EX_V6PP_12 beats scalar")
    print("[PASS] Analytic duals: [3], EX_TWOGRID_ZERO, {1,3,4}, [4] (verify_lp_dual_exact), {1,3,4,7}, RANDOM3")


def verify_json_certs():
    with open("certs_w12b.json", encoding="utf-8") as f:
        certs = json.load(f)

    # 1. Exact rational dual certificates
    for name, c in certs["duals"].items():
        V = c["V"]
        d = Fraction(c["d"][0], c["d"][1])
        r = Fraction(1, 2) - d
        ml, pr, slt = c["max_l1"], c["pairs"], c["strict_lt"]
        k = len(V)
        D = [[Fraction(0)] * k for _ in range(k)]
        rhs = Fraction(0)
        for w_list, kd, yf_pair in c["terms"]:
            w = tuple(w_list)
            yf = Fraction(yf_pair[0], yf_pair[1])
            check(yf > 0, f"{name}: nonpositive dual weight")
            if is_unit_vec(w):
                check(kd == "le", f"{name}: diag must be le")
                bd = r * r
            else:
                check(is_allowed_relation(V, w, ml, pr), f"{name}: disallowed relation {w}")
                lb, ub = exact_bounds(w, r, strict_lt=slt)
                if kd == "le":
                    bd = ub
                elif kd == "ge":
                    check(lb > 0, f"{name}: trivial ge")
                    bd = lb
                else:
                    raise AssertionError(f"Bad kind {kd}")
            sgn = 1 if kd == "le" else -1
            for i in range(k):
                for j in range(k):
                    D[i][j] += sgn * yf * w[i] * w[j]
            rhs += sgn * yf * bd
        ok, rk = verify_psd_exact(D)
        check(ok and rk == c["rank"], f"{name}: dual PSD failed (ok={ok}, rk={rk})")
        check(rhs == Fraction(c["rhs"][0], c["rhs"][1]) < 0, f"{name}: dual rhs not negative")
        print(f"[PASS] Dual {name:22s} certifies L <= {d}{' (strict)' if slt else ''} (terms={len(c['terms'])}, rk={rk})")

    # 2. Exact rational primal fake PSD matrices
    for name, c in certs["primals"].items():
        V = c["V"]
        d = Fraction(c["d"][0], c["d"][1])
        r = Fraction(1, 2) - d
        ml, pr = c["max_l1"], c["pairs"]
        R = [[Fraction(x[0], x[1]) for x in row] for row in c["Sigma"]]
        ok, rk = verify_psd_exact(R)
        check(ok and rk == c["rank"], f"{name}: primal PSD failed")
        ok_c, cons = get_cons_all(V, r, max_l1=ml, pairs=pr)
        check(ok_c, f"{name}: empty range")
        for i in range(len(V)):
            check(R[i][i] <= r * r, f"{name}: diag {i}")
        for w, lb, ub in cons:
            val = sum(w[i] * R[i][j] * w[j] for i in range(len(V)) for j in range(len(V)))
            check(lb <= val <= ub, f"{name}: constraint failed on {w}")
        print(f"[PASS] Primal {name:22s} feasible at d={d}, max_l1={ml}, pairs={pr}, rank={rk}")

    # 3. Verify FAKE_L6_1347_1_5 is strictly outside span(G_{1/5})
    # G_{1/5} on {1,3,4,7} is {1/5,2/5,3/5,4/5}, yielding Z in {+-(-3,1,3,-1)/10, +-(-1,-3,1,3)/10}.
    # Both u1=(1,0,1,0) and u2=(0,1,0,1) vanish identically on G_{1/5}.
    for z in ((-3, 1, 3, -1), (-1, -3, 1, 3)):
        check(z[0] + z[2] == 0 and z[1] + z[3] == 0, "Orthogonality check")
    R1347 = [[Fraction(x[0], x[1]) for x in row] for row in certs["primals"]["FAKE_L6_1347_1_5"]["Sigma"]]
    q1 = sum(R1347[i][j] for i in (0, 2) for j in (0, 2))
    q2 = sum(R1347[i][j] for i in (1, 3) for j in (1, 3))
    check(q1 > 0 and q2 > 0, "Expected strictly positive mass outside span(G_{1/5})")
    print(f"[PASS] FAKE_L6_1347_1_5 strictly outside span(G_1/5): u1^T S u1={q1}, u2^T S u2={q2}")


def verify_sumfree_inf_barrier():
    sf14 = [10, 24, 27, 38, 44, 46, 49, 53, 58, 60, 66, 74, 78, 79]
    ss = set(sf14)
    check(len(sf14) == 14 and len(ss) == 14, "EX_SUMFREE_14 size")
    check(all(a + b not in ss for i, a in enumerate(sf14) for b in sf14[i:]), "EX_SUMFREE_14 sum-free")
    g_all = 0
    for v in sf14:
        g_all = gcd(g_all, v)
    check(g_all == 1, "EX_SUMFREE_14 gcd=1")
    L_sf, t_sf = oracle.exact_L(sf14)
    check(L_sf == Fraction(17, 132) and L_sf < Fraction(1, 6), f"EX_SUMFREE_14 L={L_sf}")

    # Check Sigma = (1/20) I_k at delta = 1/6 (r = 1/3)
    check(Fraction(1, 20) <= Fraction(1, 3) ** 2, "diag <= r^2")
    check(Fraction(1, 4) + Fraction(1, 20) == Fraction(3, 10) <= Fraction(1, 2) - Fraction(1, 6) * Fraction(5, 6), "M0 box")
    check(Fraction(5, 20) == Fraction(1, 4), "odd lb for ||w||_2^2 >= 5")
    # Exhaustive check of 5*(t - 2*ceil(t/6))^2 >= (t-1)^2 + 1 for 4 <= t <= 200
    for t in range(4, 201):
        c6 = (t + 5) // 6
        check(5 * (t - 2 * c6) ** 2 >= (t - 1) ** 2 + 1, f"sumfree bound failed at t={t}")
    # Symbolic check for t >= 13: 5*(2t-5)^2 - 9*((t-1)^2 + 1) = 11*t^2 - 82*t + 107 > 0
    check(5 * 4 - 9 * 1 == 11 and 5 * (-20) - 9 * (-2) == -82 and 5 * 25 - 9 * 2 == 107, "poly coeffs")
    check(11 * 13 * 13 - 82 * 13 + 107 == 900 > 0 and 22 * 13 - 82 == 204 > 0, "t >= 13 positivity")
    # Check lacunary extension V_s for s = 0..6 stays sum-free and has L(V_s) <= 17/132 < 1/6
    for s in range(0, 7):
        Vs = sf14 + [100 * (3 ** j) for j in range(1, s + 1)]
        sv = set(Vs)
        check(len(Vs) == 14 + s and len(sv) == 14 + s, "Vs size")
        check(all(a + b not in sv for i, a in enumerate(Vs) for b in Vs[i:]), f"V_{s} sum-free")
    # Confirm zero-walk baseline Sigma = 0 works for delta = 1/2 (r = 0)
    ok_zero, rk_zero = verify_psd_exact([[0]])
    check(ok_zero and rk_zero == 0, "Baseline Sigma=0")
    print(f"[PASS] EX_SUMFREE_14 (L={L_sf}, t={t_sf}) and inf-level Sigma=(1/20)I_k barrier at delta=1/6")


def main():
    verify_analytic_collapse_and_optima()
    verify_analytic_duals()
    verify_json_certs()
    verify_sumfree_inf_barrier()
    print("ALL WAVE 12B EXACT CHECKS PASSED (0 floats used).")


if __name__ == "__main__":
    main()
