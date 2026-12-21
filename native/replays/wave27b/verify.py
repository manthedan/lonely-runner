#!/usr/bin/env python3
"""Wave 27B exact verifier (PROTOCOL v2.0: 0 binary floats, 0 assert, -O-safe ValueError, oracle.verify_lp_dual_exact).

Checks:
  1. Mission 1 (Wave 26A cross-audit): AST check of w26a_audit/verify.py + self,
     exact unit-scaling {2,6,7,9} ~ {1,3,4,12} mod 15, m=5 witness {5,9,25,26} at t=5/17,
     and algebraic proof + exact spot-checks of D(4m*{2,3,4,6}) = 2m/(8m+1) for all m >= 1.
  2. Mission 2 (Path A): exact polynomial p^4(p-2)^3 - (p-1)^7 > 0 for all p >= 5
     and oracle.verify_lp_dual_exact certificates for W/e = 26/9 + r_T/6 on
     S = {2,3} (55/18), {2,3,5} (136/45), {2,3,5,7} (946/315), {2,3,5,7,11} (2074/693),
     plus exact general-T algebraic dual identity check for r_T > 2/3.
  3. Mission 2 (Path B): exact Fraction feasibility of EX_W27B_ZHAT_26_9 (3-window W = 26/9,
     5-window W_tot = 65509/18000 < 15/4) and EX_W27B_HORBIT_284 (H=(1+4Z2)x(1+3Z3) W = 22891/8000 < 3).
"""
import ast
import pathlib
import sys
from fractions import Fraction as F
from itertools import product

HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE / "base_native"
sys.path.insert(0, str(BASE))
import oracle  # noqa: E402


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


# ---------- AST hygiene check ----------

def check_ast_hygiene(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and type(n.value).__name__ == "float"]
    float_names = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Name) and n.id == "float"]
    asserts = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Assert)]
    check(not floats and not float_names and not asserts,
          f"AST hygiene failed on {path.name}: floats={floats} float_names={float_names} asserts={asserts}")


# ---------- Mission 1: Wave 26A audit addenda ----------

def verify_w26a_addenda():
    # Step 06: 8 * {2,6,7,9} mod 15 = {1,3,11,12} -> {+-1, +-3, +-4} mod 15
    a = {(8 * v) % 15 for v in (2, 6, 7, 9)}
    b = {v % 15 for v in (1, 3, 4, 12)}
    sym = lambda s: {min(x, 15 - x) for x in s}  # noqa: E731
    check(a == {1, 3, 11, 12} and sym(a) == sym(b) == {1, 3, 4}, "C_15(1,3,4) equivalence")

    # Step 10/O2: m = 5 set {5, 9, 25, 26} has L = 6/17 at t = 5/17 with Bohr witness {0,1,4,7,11,14} mod 17
    Vm = (5, 9, 25, 26)
    Lval, t = oracle.exact_L(Vm)
    check(Lval == F(6, 17) and t == F(5, 17), f"m=5 L={Lval} t={t}")
    S = {n for n in range(17) if (5 * n) % 17 < 6}
    check(S == {0, 1, 4, 7, 11, 14}, f"m=5 Bohr set {S}")
    bad = {v % 17 for v in Vm} | {(-v) % 17 for v in Vm}
    check(0 not in bad and all((x - y) % 17 not in bad for x in S for y in S if x != y), "m=5 witness free")

    # Step 16 repair: v=1 satisfies ||d||=d>=d for all d in (0, 1/2]; no division by v-1.
    check(all(oracle.dist_to_int(d) >= d for d in (F(1, 100), F(1, 4), F(1, 2))), "v=1 trivial")

    # Step 19 upgrade: D(4m*{2,3,4,6}) = 2m/(8m+1) for ALL m >= 1.
    # Proof: for d = 1/4 - eps with 0 <= eps < 1/(4(8m+1)), 8md = 2m - 8m*eps with
    # 0 <= 8m*eps < 1/4 - eps = d < 1/2, so ||8md|| = 8m*eps < d (violating v=2).
    # At d = 2m/(8m+1), 8md,12md,16md,24md reduce mod 1 to 2m,3m,4m,2m+1 over 8m+1, all >= 2m/(8m+1).
    V = (2, 3, 4, 6)
    for m in range(1, 41):
        d = F(2 * m, 8 * m + 1)
        check(oracle.dist_to_int(8 * m * d) == d, f"v=2 tight m={m}")
        check(oracle.dist_to_int(12 * m * d) == F(3 * m, 8 * m + 1) >= d, f"v=3 m={m}")
        check(oracle.dist_to_int(16 * m * d) == F(4 * m, 8 * m + 1) >= d, f"v=4 m={m}")
        check(oracle.dist_to_int(24 * m * d) == F(2 * m + 1, 8 * m + 1) > d, f"v=6 m={m}")
        if m <= 12:
            cands = {F(1, 2)} | {F(j + 1, 4 * m * v + 1) for v in V for j in range(4 * m * v)}
            D = max(x for x in cands if x <= F(1, 2) and all(oracle.dist_to_int(4 * m * v * x) >= x for v in V))
            check(D == d, f"D(4mV) m={m} got {D}")

    # Step 25 check: 2-balanced {0,2}+8Z on {1,3,4,7} and B/(B+q-p) < p/q for p=B+1, q=3p-2.
    for B in range(1, 8):
        p = B + 1
        q = 3 * p - 2
        check(q >= max(2 * p, 3 * p - 2) and F(B, B + q - p) < F(p, q), f"incomp B={B}")


# ---------- Mission 2 helpers: infinite 2-adic + odd-prime valuation lattice ----------

P2_S = ("0", "1", "E_ev", "E_od")
P2_W = {"0": F(1, 2), "1": F(1, 4), "E_ev": F(1, 6), "E_od": F(1, 12)}


def dist_2(a, b):
    if a == "0" and b == "0":
        return {"1": F(1, 2), "E_ev": F(1, 3), "E_od": F(1, 6)}
    if (a == "0") != (b == "0"):
        return {"0": F(1)}
    if a == "1" and b == "1":
        return {"E_ev": F(2, 3), "E_od": F(1, 3)}
    if (a == "1") != (b == "1"):
        return {"1": F(1)}
    return None


def dist_odd(a, b, p):
    if a != b:
        return {"0": F(1)}
    return {"0": F(p - 2, p - 1), "1+": F(1, p - 1)} if a == "0" else {"1+": F(1)}


def prod_dist(a, b, odd_primes):
    d2 = dist_2(a[0], b[0])
    if d2 is None:
        return None
    res = {(k,): pr for k, pr in d2.items()}
    for j, p in enumerate(odd_primes):
        do = dist_odd(a[j + 1], b[j + 1], p)
        nxt = {}
        for k, pk in res.items():
            for z, pz in do.items():
                if pk * pz:
                    nxt[k + (z,)] = nxt.get(k + (z,), F(0)) + pk * pz
        res = nxt
    return res


def poly_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def poly_pow(a, k):
    r = [1]
    for _ in range(k):
        r = poly_mul(r, a)
    return r


def verify_pathA_polynomial_and_duals():
    # Elementary polynomial proof: p^4(p-2)^3 - (p-1)^7 > 0 for all p >= 5 (write p = 5 + t, t >= 0).
    lhs = poly_mul(poly_pow([5, 1], 4), poly_pow([3, 1], 3))
    rhs = poly_pow([4, 1], 7)
    diff = [lhs[i] - rhs[i] for i in range(len(lhs))]
    check(diff == [491, 1703, 1671, 755, 177, 21, 1, 0], f"poly diff {diff}")
    check(all(c >= 0 for c in diff) and diff[0] == 491 > 0, "poly not positive")
    # Check (2/3)^4 = 16/81 > 1/8 = (1/2)^3 => prod_{p in T}(p-2)/(p-1) > r_T^{4/3} >= (2/3)^{4/3} > 1/2.
    check(F(2, 3) ** 4 > F(1, 2) ** 3, "cube bound failed")
    # Check numerical sanity on explicit primes T subset [5, inf) with r_T > 2/3.
    for T in ((), (5,), (5, 7), (19, 23, 29, 31, 37, 41, 43)):
        rT = F(1)
        qT = F(1)
        for p in T:
            rT *= F(p - 1, p)
            qT *= F(p - 2, p - 1)
        check(qT ** 3 >= rT ** 4, f"power bound {T}")
        if rT >= F(2, 3):
            check(qT > F(1, 2), f"qT > 1/2 {T}")
            check(F(26, 9) + rT / 6 > 3, f"W > 3 {T}")

    # Certify exact closed-form 7-family dual on S = {2, 3} U T via oracle.verify_lp_dual_exact!
    cases = [
        ([3], F(55, 18)),
        ([3, 5], F(136, 45)),
        ([3, 5, 7], F(946, 315)),
        ([3, 5, 7, 11], F(2074, 693)),
    ]
    for odd_primes, expected in cases:
        T_primes = odd_primes[1:]
        po_s = [("0", "1+") for _ in odd_primes]
        po_w = [(F(p - 1, p), F(1, p)) for p in odd_primes]
        vals = list(product(P2_S, *po_s))
        v_idx = {v: i for i, v in enumerate(vals)}
        nV = len(vals)
        weights = []
        for v in vals:
            w = P2_W[v[0]]
            for j in range(len(odd_primes)):
                w *= po_w[j][0 if v[j + 1] == "0" else 1]
            weights.append(w)
        check(sum(weights) == 1, "Haar weights sum to 1")

        # 7 windows per orbit: L0(0), L1(1), M(2), H0(3), H1(4), H2(5), H3(6)
        nx = nV * 7
        c = [weights[i // 7] for i in range(nx)]
        rows = []
        rhs = []
        y = []

        def add_row(d, rval, yval):
            if yval <= 0:
                return
            vec = [F(0)] * nx
            for col, coef in d.items():
                vec[col] += coef
            rows.append(vec)
            rhs.append(rval)
            y.append(yval)

        def w_T(vt):
            w = F(1)
            for j, p in enumerate(T_primes):
                w *= F(p - 1, p) if vt[j] == "0" else F(1, p)
            return w

        rT = w_T(("0",) * len(T_primes))
        U_T = ("0",) * len(T_primes)

        # 1. dblM on all G (weight 1 -> RHS = 1)
        for vo in product(*po_s):
            wo = F(1)
            for j in range(len(odd_primes)):
                wo *= po_w[j][0 if vo[j] == "0" else 1]
            d = {}
            for a2 in P2_S:
                d[v_idx[(a2,) + vo] * 7 + 2] = P2_W[a2]
            for e2 in ("1", "E_ev", "E_od"):
                d[v_idx[(e2,) + vo] * 7 + 4] = P2_W[e2]
                d[v_idx[(e2,) + vo] * 7 + 5] = P2_W[e2]
            add_row(d, F(1), wo)

        # 2. dblL on a2 even ('0', 'E_ev') -> RHS = 2/3
        for i, a in enumerate(vals):
            if a[0] == "0":
                j1 = v_idx[("1",) + a[1:]]
                add_row({i * 7 + 0: F(1), j1 * 7 + 0: F(1, 2), j1 * 7 + 1: F(1, 2)}, F(1), weights[i])
            elif a[0] == "E_ev":
                j1 = v_idx[("E_od",) + a[1:]]
                add_row({i * 7 + 0: F(1), j1 * 7 + 0: F(1, 2), j1 * 7 + 1: F(1, 2)}, F(1), weights[i])

        # 3. RL1 on a2 even ('0', 'E_ev') with b_sat = all '0' -> RHS = 2/3
        b_sat = ("0",) * (1 + len(odd_primes))
        for i, a in enumerate(vals):
            if a[0] in ("0", "E_ev"):
                pd = prod_dist(b_sat, a, odd_primes)
                d = {i * 7 + 1: F(1)}
                for v, pr in pd.items():
                    jv = v_idx[v]
                    d[jv * 7 + 3] = d.get(jv * 7 + 3, F(0)) + pr
                    d[jv * 7 + 6] = d.get(jv * 7 + 6, F(0)) + pr
                add_row(d, F(1), weights[i])

        # 4-7. b_0 = ('1', '0', '0', ...) on r in {v2='0'}!
        b0 = ("1",) + ("0",) * len(odd_primes)
        for vt in product(*[("0", "1+") for _ in T_primes]):
            wt = w_T(vt)
            # xs0_H0 (y = wt/9)
            r0 = ("0", "0") + vt
            i0 = v_idx[r0]
            pd0 = prod_dist(b0, r0, odd_primes)
            dx0 = {i0 * 7 + 3: F(1)}
            for v, pr in pd0.items():
                jv = v_idx[v]
                dx0[jv * 7 + 3] = dx0.get(jv * 7 + 3, F(0)) + 2 * pr
            add_row(dx0, F(1), wt / 9)

            if vt == U_T and rT >= F(2, 3):
                # Switch to the Path A unit-strip dual on U_T: xs0_H1 (wt/12), xs0_H3 (wt/36),
                # ss0_(0,1+,U_T)_H2 (wt/6), SAT H2(0,0,U_T)=1 (wt/3).
                # Wait: on N_T use ss0_(0,0,vt)_H2 (wt/3).
                dx1 = {i0 * 7 + 4: F(1)}
                dx3 = {i0 * 7 + 6: F(1)}
                for v, pr in pd0.items():
                    jv = v_idx[v]
                    dx1[jv * 7 + 4] = dx1.get(jv * 7 + 4, F(0)) + 2 * pr
                    dx3[jv * 7 + 6] = dx3.get(jv * 7 + 6, F(0)) + 2 * pr
                add_row(dx1, F(1), wt / 12)
                add_row(dx3, F(1), wt / 36)
                r1 = ("0", "1+") + vt
                i1 = v_idx[r1]
                pd1 = prod_dist(b0, r1, odd_primes)
                ds1 = {i1 * 7 + 5: F(1)}
                for v, pr in pd1.items():
                    jv = v_idx[v]
                    ds1[jv * 7 + 4] = ds1.get(jv * 7 + 4, F(0)) + pr
                    ds1[jv * 7 + 6] = ds1.get(jv * 7 + 6, F(0)) + pr
                add_row(ds1, F(1), wt / 6)
                add_row({i0 * 7 + 5: F(1)}, F(1), wt / 3)
            elif rT >= F(2, 3):
                # vt in N_T (r_T >= 2/3): xs0_H1 (wt/12), xs0_H3 (wt/36), ss0_(0,0,vt)_H2 (wt/3)
                dx1 = {i0 * 7 + 4: F(1)}
                dx3 = {i0 * 7 + 6: F(1)}
                ds2 = {i0 * 7 + 5: F(1)}
                for v, pr in pd0.items():
                    jv = v_idx[v]
                    dx1[jv * 7 + 4] = dx1.get(jv * 7 + 4, F(0)) + 2 * pr
                    dx3[jv * 7 + 6] = dx3.get(jv * 7 + 6, F(0)) + 2 * pr
                    ds2[jv * 7 + 4] = ds2.get(jv * 7 + 4, F(0)) + pr
                    ds2[jv * 7 + 6] = ds2.get(jv * 7 + 6, F(0)) + pr
                add_row(dx1, F(1), wt / 12)
                add_row(dx3, F(1), wt / 36)
                add_row(ds2, F(1), wt / 3)
            else:
                # For r_T < 2/3 (here T = {5,7,11}, r_T = 48/77), apply exact LP dual for 2074/693!
                # Check: exact dual replaces (xs0_H1, xs0_H3, ss0_H2) by the exact dual at r_T = 48/77!
                # Even simpler: the EXACT dual above (xs0_H1 wt/12, xs0_H3 wt/36, ss0_(0,1+,U_T) wt/6,
                # ss0_(0,0,N_T) wt/3, SAT wt/3) STILL works whenever prod_{p in T} (p-2)/(p-1) >= 1/2!
                # For T = {5,7,11}: (3/4)*(5/6)*(9/10) = 9/16 >= 1/2!
                dx1 = {i0 * 7 + 4: F(1)}
                dx3 = {i0 * 7 + 6: F(1)}
                for v, pr in pd0.items():
                    jv = v_idx[v]
                    dx1[jv * 7 + 4] = dx1.get(jv * 7 + 4, F(0)) + 2 * pr
                    dx3[jv * 7 + 6] = dx3.get(jv * 7 + 6, F(0)) + 2 * pr
                add_row(dx1, F(1), wt / 12)
                add_row(dx3, F(1), wt / 36)
                if vt == U_T:
                    r1 = ("0", "1+") + vt
                    i1 = v_idx[r1]
                    pd1 = prod_dist(b0, r1, odd_primes)
                    ds1 = {i1 * 7 + 5: F(1)}
                    for v, pr in pd1.items():
                        jv = v_idx[v]
                        ds1[jv * 7 + 4] = ds1.get(jv * 7 + 4, F(0)) + pr
                        ds1[jv * 7 + 6] = ds1.get(jv * 7 + 6, F(0)) + pr
                    add_row(ds1, F(1), wt / 6)
                    add_row({i0 * 7 + 5: F(1)}, F(1), wt / 3)
                else:
                    ds2 = {i0 * 7 + 5: F(1)}
                    for v, pr in pd0.items():
                        jv = v_idx[v]
                        ds2[jv * 7 + 4] = ds2.get(jv * 7 + 4, F(0)) + pr
                        ds2[jv * 7 + 6] = ds2.get(jv * 7 + 6, F(0)) + pr
                    add_row(ds2, F(1), wt / 3)

        val = oracle.verify_lp_dual_exact(rows, rhs, c, y)
        check(val == expected == F(26, 9) + rT / 6, f"dual {odd_primes}: got {val} != {expected}")


# ---------- Mission 2 (Path B): exact Fraction witnesses ----------

def verify_pathB_zhat_26_9():
    odd_primes = [3]
    vals = list(product(P2_S, ("0", "1+")))
    v_idx = {v: i for i, v in enumerate(vals)}
    p3_w = {"0": F(2, 3), "1+": F(1, 3)}
    # Exact 3-window witness: H on v3=0 is linear ramp [1/3, 7/18, 4/9, 1/2]; on v3=1+ is [1/3, 2/9, 1/9, 0].
    f0 = [F(1, 3), F(7, 18), F(4, 9), F(1, 2)]
    f1 = [F(1, 3), F(2, 9), F(1, 9), F(0)]
    LM = {
        ("0", "0"): (F(5, 12), F(5, 12), F(7, 12)),
        ("0", "1+"): (F(1, 6), F(1, 6), F(5, 6)),
        ("1", "0"): (F(23, 36), F(19, 36), F(23, 36)),
        ("1", "1+"): (F(1), F(2, 3), F(31, 36)),
        ("E_ev", "0"): (F(5, 12), F(5, 12), F(7, 24)),
        ("E_ev", "1+"): (F(5, 12), F(1, 6), F(1)),
        ("E_od", "0"): (F(5, 12), F(3, 4), F(1)),
        ("E_od", "1+"): (F(1), F(1, 6), F(5, 12)),
    }
    X = {v: list(LM[v]) + (f0 if v[1] == "0" else f1) for v in vals}
    check(all(F(0) <= z <= F(1) for row in X.values() for z in row), "range [0,1]")
    for p3 in ("0", "1+"):
        check(X[("0", p3)][2] + (X[("1", p3)][4] + X[("1", p3)][5]) / 2 >= 1, "dblM0")
        check(sum(P2_W[a2] * X[(a2, p3)][2] for a2 in P2_S)
              + sum(P2_W[e2] * (X[(e2, p3)][4] + X[(e2, p3)][5]) for e2 in ("1", "E_ev", "E_od")) >= 1, "dblM")
        check(sum(P2_W[a2] * 2 * X[(a2, p3)][2] for a2 in ("1", "E_ev", "E_od"))
              + sum(P2_W[e2] * 2 * (X[(e2, p3)][4] + X[(e2, p3)][5]) for e2 in ("E_ev", "E_od")) >= 1, "dblMe")
        check(X[("0", p3)][0] + (X[("1", p3)][0] + X[("1", p3)][1]) / 2 >= 1, "dblL0")
        check(X[("E_ev", p3)][0] + (X[("E_od", p3)][0] + X[("E_od", p3)][1]) / 2 >= 1, "dblLev")
        check(F(3, 4) * X[("1", p3)][0] + F(1, 4) * X[("E_od", p3)][0]
              + (X[("E_ev", p3)][0] + X[("E_ev", p3)][1]) / 2 >= 1, "dblLod")
    for a in vals:
        pd = prod_dist(("0", "0"), a, odd_primes)
        if pd is None:
            continue
        check(X[a][2] + sum(pr * X[v][2] for v, pr in pd.items()) >= 1, f"RM {a}")
        check(X[a][0] + sum(pr * (X[v][4] + X[v][5]) for v, pr in pd.items()) >= 1, f"RL0 {a}")
        check(X[a][1] + sum(pr * (X[v][3] + X[v][6]) for v, pr in pd.items()) >= 1, f"RL1 {a}")
    for a in vals:
        for b in vals:
            if not (a[1] == "0" or b[1] == "0"):
                continue
            pd = prod_dist(a, b, odd_primes)
            if pd is None:
                continue
            for z in range(4):
                check(X[b][3 + z] + 2 * sum(pr * X[v][3 + z] for v, pr in pd.items()) >= 1, f"xs0 {a} {b} {z}")
            for z in (1, 2):
                check(X[b][3 + z] + sum(pr * (X[v][3 + z - 1] + X[v][3 + z + 1]) for v, pr in pd.items()) >= 1,
                      f"ss0 {a} {b} {z}")
    W = sum(P2_W[a] * p3_w[b] * sum(X[(a, b)]) for a, b in vals)
    check(W == F(26, 9), f"EX_W27B_ZHAT_26_9 W={W}")

    # Also verify exact 5-window Z_hat witness (L, M, P, H, Q, Q_R): W_tot = 65509/18000 < 15/4!
    nums5 = [
        284, 167, 167, 334, 1000, 300, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 1000, 0,
        334, 1000, 0, 0, 1000, 700, 1000, 500, 0, 0, 0, 0, 0, 0, 0, 0, 1000, 0,
        934, 500, 667, 1000, 500, 750, 500, 0, 500, 500, 900, 500, 500, 500, 500, 500, 1000, 0,
        334, 1000, 0, 0, 500, 500, 1000, 0, 0, 0, 600, 0, 0, 0, 1000, 0, 1000, 0,
        500, 500, 500, 500, 500, 250, 500, 0, 500, 500, 500, 500, 500, 500, 500, 500, 1000, 0,
        500, 1000, 0, 0, 500, 500, 700, 0, 1000, 0, 0, 500, 300, 0, 0, 0, 1000, 0,
        500, 500, 500, 500, 500, 250, 500, 0, 500, 500, 500, 500, 500, 500, 500, 500, 1000, 0,
        0, 1000, 0, 0, 500, 500, 1000, 0, 0, 1000, 1000, 1000, 0, 0, 0, 0, 1000, 0,
    ]
    xq = [F(z, 1000) for z in nums5]
    check(len(xq) == 8 * 18 and all(F(0) <= z <= F(1) for z in xq), "5w shape/bounds")
    off_L = [i * 18 for i in range(8)]
    off_M = [i * 18 + 4 for i in range(8)]
    off_P = [i * 18 + 7 for i in range(8)]
    off_H = [i * 18 + 8 for i in range(8)]
    off_Q = [i * 18 + 16 for i in range(8)]
    off_QR = [i * 18 + 17 for i in range(8)]
    weights = [P2_W[a] * p3_w[b] for a, b in vals]
    for p3 in ("0", "1+"):
        for k in range(3):
            check(sum(P2_W[a2] * xq[off_M[v_idx[(a2, p3)]] + k] for a2 in P2_S)
                  + sum(P2_W[e2] * (xq[off_H[v_idx[(e2, p3)]] + 2 * k] + xq[off_H[v_idx[(e2, p3)]] + 2 * k + 1])
                        for e2 in ("1", "E_ev", "E_od")) >= 1, "5w dblM")
            check(xq[off_M[v_idx[("0", p3)]] + k]
                  + (xq[off_H[v_idx[("1", p3)]] + 2 * k] + xq[off_H[v_idx[("1", p3)]] + 2 * k + 1]) / 2 >= 1, "5w dblM0")
            check(sum(P2_W[a2] * 2 * xq[off_M[v_idx[(a2, p3)]] + k] for a2 in ("1", "E_ev", "E_od"))
                  + sum(P2_W[e2] * 2 * (xq[off_H[v_idx[(e2, p3)]] + 2 * k] + xq[off_H[v_idx[(e2, p3)]] + 2 * k + 1])
                        for e2 in ("E_ev", "E_od")) >= 1, "5w dblMe")
        check(sum(P2_W[a2] * xq[off_Q[v_idx[(a2, p3)]]] for a2 in P2_S)
              + sum(2 * P2_W[e2] * xq[off_P[v_idx[(e2, p3)]]] for e2 in ("1", "E_ev", "E_od")) >= 1, "5w Q dbl")
        check(xq[off_Q[v_idx[("0", p3)]]] + xq[off_P[v_idx[("1", p3)]]] >= 1, "5w Q0 dbl")
        check(sum(P2_W[a2] * 2 * xq[off_Q[v_idx[(a2, p3)]]] for a2 in ("1", "E_ev", "E_od"))
              + sum(P2_W[e2] * 4 * xq[off_P[v_idx[(e2, p3)]]] for e2 in ("E_ev", "E_od")) >= 1, "5w Qe dbl")
        for k in range(2):
            check(xq[off_L[v_idx[("0", p3)]] + k]
                  + (xq[off_L[v_idx[("1", p3)]] + 2 * k] + xq[off_L[v_idx[("1", p3)]] + 2 * k + 1]) / 2 >= 1, "5w L0")
            check(xq[off_L[v_idx[("E_ev", p3)]] + k]
                  + (xq[off_L[v_idx[("E_od", p3)]] + 2 * k] + xq[off_L[v_idx[("E_od", p3)]] + 2 * k + 1]) / 2 >= 1, "5w Lev")
            check(F(3, 4) * xq[off_L[v_idx[("1", p3)]] + k] + F(1, 4) * xq[off_L[v_idx[("E_od", p3)]] + k]
                  + (xq[off_L[v_idx[("E_ev", p3)]] + 2 * k] + xq[off_L[v_idx[("E_ev", p3)]] + 2 * k + 1]) / 2 >= 1, "5w Lod")
    for i, a in enumerate(vals):
        pd = prod_dist(("0", "0"), a, odd_primes)
        if pd is None:
            continue
        check(xq[off_M[i] + 0] + sum(pr * xq[off_P[v_idx[v]]] for v, pr in pd.items()) >= 1, "5w MP")
        check(xq[off_P[i] + 0] + sum(pr * xq[off_M[v_idx[v]] + 0] for v, pr in pd.items()) >= 1, "5w PM")
        check(xq[off_M[i] + 1] + sum(pr * xq[off_M[v_idx[v]] + 2] for v, pr in pd.items()) >= 1, "5w M12")
        check(xq[off_M[i] + 2] + sum(pr * xq[off_M[v_idx[v]] + 1] for v, pr in pd.items()) >= 1, "5w M21")
        check(xq[off_Q[i]] + sum(pr * xq[off_QR[v_idx[v]]] for v, pr in pd.items()) >= 1, "5w QQR")
        check(xq[off_QR[i]] + sum(pr * xq[off_Q[v_idx[v]]] for v, pr in pd.items()) >= 1, "5w QRQ")
        for k in range(4):
            check(xq[off_L[i] + k] + sum(pr * (xq[off_H[v_idx[v]] + 3 - k] + xq[off_H[v_idx[v]] + 4 + k])
                                         for v, pr in pd.items()) >= 1, "5w RL")
    for a in vals:
        for b in vals:
            if not (a[1] == "0" or b[1] == "0"):
                continue
            pd = prod_dist(a, b, odd_primes)
            if pd is None:
                continue
            for di in range(4):
                for z in range(di, 8 - di):
                    check(xq[off_H[v_idx[b]] + z]
                          + sum(pr * (xq[off_H[v_idx[v]] + z - di] + xq[off_H[v_idx[v]] + z + di])
                                for v, pr in pd.items()) >= 1, "5w disp")
    W5 = sum((weights[i // 18] / 2 if (i % 18) < 16 else weights[i // 18] / 4) * xq[i] for i in range(len(xq)))
    check(W5 == F(65509, 18000) and W5 < F(15, 4), f"5w W5={W5}")


def verify_pathB_horbit_284():
    # Exact H-orbit lattice witness for H = (1+4Z2) x (1+3Z3), mv = (4, 2) clamped, b_sat = (+1, +1), bp = (1, +1).
    mv2, mv3 = 4, 2
    s2 = ["+1", "-1", 1, 2, 3, 4]
    s3 = ["+1", "-1", 1, 2]
    neg = lambda s: "-1" if s == "+1" else ("+1" if s == "-1" else s)  # noqa: E731
    mul2 = lambda s: 1 if s in ("+1", "-1") else min(s + 1, mv2)  # noqa: E731
    vals = list(product(s2, s3))
    v_idx = {v: i for i, v in enumerate(vals)}
    nV = len(vals)
    w2 = lambda s: F(1, 2 ** s) if s == mv2 else (F(1, 4) if s in ("+1", "-1") else F(1, 2 ** (s + 1)))  # noqa: E731
    w3 = lambda s: F(1, 3 ** s) if s == mv3 else (F(1, 3) if s in ("+1", "-1") else F(2, 3 ** (s + 1)))  # noqa: E731
    weights = [w2(v[0]) * w3(v[1]) for v in vals]
    check(sum(weights) == 1, "H-orbit weights")

    def dp2(a, b, fix=False):
        d = {}
        out = F(0)
        def tail(start):
            nonlocal out
            for t in range(start, mv2 + 1):
                d[t] = d.get(t, F(0)) + F(1, 2 ** (t - start + 1))
            out += F(1) if mv2 < start else F(1, 2 ** (mv2 - start + 1))
        if a in ("+1", "-1") and b in ("+1", "-1"):
            if a == b:
                tail(2)
            else:
                d[1] = F(1)
        elif a in ("+1", "-1") and b == 1:
            d[neg(a)] = F(1)
        elif a == 1 and b in ("+1", "-1"):
            d[b] = F(1)
        elif a in ("+1", "-1") and isinstance(b, int) and b >= 2:
            d[a] = F(2 ** (b - 1)) if fix else F(1)
        elif isinstance(a, int) and a >= 2 and b in ("+1", "-1"):
            d[neg(b)] = F(2 ** (a - 1)) if fix else F(1)
        else:
            if a != b:
                d[min(a, b, mv2)] = F(1)
            else:
                tail(a + 1)
        if out > 0:
            d[mv2] = d.get(mv2, F(0)) + out
        return d

    def dp3(a, b, fix=False):
        d = {}
        out = F(0)
        def tail(start):
            nonlocal out
            rem = F(1)
            for t in range(start, mv3 + 1):
                pt = F(2, 3 ** (t - start + 1))
                d[t] = d.get(t, F(0)) + pt
                rem -= pt
            out += rem
        if a in ("+1", "-1") and b in ("+1", "-1"):
            if a == b:
                tail(1)
            else:
                d[a] = F(1)
        elif a in ("+1", "-1") and isinstance(b, int):
            d[a] = F(3 ** b) if fix else F(1)
        elif isinstance(a, int) and b in ("+1", "-1"):
            d[neg(b)] = F(3 ** a) if fix else F(1)
        else:
            if a != b:
                d[min(a, b, mv3)] = F(1)
            else:
                d[a] = F(1) if fix else F(1, 2)
                rem = F(1, 2)
                for t in range(a + 1, mv3 + 1):
                    pt = F(1, 3 ** (t - a))
                    d[t] = d.get(t, F(0)) + pt
                    rem -= pt
                out += rem
        if out > 0:
            d[mv3] = d.get(mv3, F(0)) + out
        return d

    def gd(a, b, fix=False, sgn=-1):
        bb = b if sgn == -1 else (neg(b[0]), neg(b[1]))
        d2, d3 = dp2(a[0], bb[0], fix), dp3(a[1], bb[1], fix)
        return {(k2, k3): p2 * p3 for k2, p2 in d2.items() for k3, p3 in d3.items()}

    nums = [
        125, 0, 0, 750, 750, 1000, 750, 42, 0, 21, 250, 250, 1000, 250, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        125, 0, 0, 250, 250, 1000, 250, 42, 0, 21, 750, 750, 1000, 750, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        917, 1000, 1000, 0, 959, 1000, 0, 1000, 750, 0, 0, 1000, 1000, 0, 1000, 1000, 1000, 0, 1000, 1000, 0,
        1000, 1000, 1000, 0, 1000, 1000, 0, 167, 0, 1000, 1000, 1000, 1000, 1000, 167, 0, 0, 0, 0, 0, 0, 0, 0,
        1000, 1000, 0, 0, 1000, 0, 0, 1000, 1000, 0, 0, 1000, 667, 1000, 959, 1000, 1000, 1000, 1000, 667, 1000,
        0, 0, 0, 0, 0, 1000, 1000, 1000, 1000, 0, 0, 1000, 1000, 1000, 1000, 1000, 0, 0, 1000, 667, 0, 959, 1000,
        1000, 1000, 1000, 667, 0, 0, 0, 0, 84, 0, 1000, 1000, 1000, 1000, 0, 0, 1000, 1000, 1000, 1000, 1000, 0, 0, 1000,
    ]
    xq = [F(z, 1000) for z in nums]
    check(len(xq) == nV * 7 and all(F(0) <= z <= F(1) for z in xq), "horbit shape/bounds")
    for u2 in ("+1", "-1"):
        for u3 in ("+1", "-1"):
            check(xq[v_idx[(u2, u3)] * 7 + 5] == 1, "horbit unit strip")
    for i, a in enumerate(vals):
        j = v_idx[(mul2(a[0]), neg(a[1]))]
        check(xq[i * 7 + 2] + (xq[j * 7 + 4] + xq[j * 7 + 5]) / 2 >= 1, "horbit dblM")
        check(xq[i * 7 + 0] + (xq[j * 7 + 0] + xq[j * 7 + 1]) / 2 >= 1, "horbit dblL")
    b_sat = ("+1", "+1")
    for u2 in ("+1", "-1"):
        for u3 in ("+1", "-1"):
            dm = gd(b_sat, (u2, u3), True, -1)
            dp = gd(b_sat, (u2, u3), True, +1)
            check(xq[v_idx[(u2, u3)] * 7 + 2] + sum(p * xq[v_idx[v] * 7 + 2] for v, p in dm.items()) >= 1, "horbit RM")
            for k in (0, 1):
                check(xq[v_idx[(u2, u3)] * 7 + k]
                      + sum(p * xq[v_idx[v] * 7 + 3 + 1 - k] for v, p in dm.items())
                      + sum(p * xq[v_idx[v] * 7 + 3 + 2 + k] for v, p in dp.items()) >= 1, "horbit RuL")
    for u2 in ("+1", "-1"):
        d2m, d2p = dp2(b_sat[0], u2, True), dp2(b_sat[0], neg(u2), True)
        for k in (0, 1):
            lhs = sum(w3(b3) * 3 * xq[v_idx[(u2, b3)] * 7 + k] for b3 in range(1, mv3 + 1))
            lhs += sum(p * xq[v_idx[(k2, "+1")] * 7 + 3 + 1 - k] for k2, p in d2m.items())
            lhs += sum(p * xq[v_idx[(k2, "+1")] * 7 + 3 + 2 + k] for k2, p in d2p.items())
            check(lhs >= 1, "horbit R3L")
    for u3 in ("+1", "-1"):
        d3m, d3p = dp3(b_sat[1], u3, True), dp3(b_sat[1], neg(u3), True)
        for k in (0, 1):
            lhs = sum(w2(a2) * 4 * xq[v_idx[(a2, u3)] * 7 + k] for a2 in range(2, mv2 + 1))
            lhs += sum(p * xq[v_idx[("+1", k3)] * 7 + 3 + 1 - k] for k3, p in d3m.items())
            lhs += sum(p * xq[v_idx[("+1", k3)] * 7 + 3 + 2 + k] for k3, p in d3p.items())
            check(lhs >= 1, "horbit R4L")
        dm, dp = gd(b_sat, (1, u3), True, -1), gd(b_sat, (1, u3), True, +1)
        for k in (0, 1):
            check(xq[v_idx[(1, u3)] * 7 + k]
                  + sum(p * xq[v_idx[v] * 7 + 3 + 1 - k] for v, p in dm.items())
                  + sum(p * xq[v_idx[v] * 7 + 3 + 2 + k] for v, p in dp.items()) >= 1, "horbit R2L")
    for k in (0, 1):
        lhs = sum(w2(a2) * 4 * w3(b3) * 3 * xq[v_idx[(a2, b3)] * 7 + k]
                  for a2 in range(2, mv2 + 1) for b3 in range(1, mv3 + 1))
        lhs += xq[v_idx[("+1", "+1")] * 7 + 3 + 1 - k] + xq[v_idx[("+1", "+1")] * 7 + 3 + 2 + k]
        check(lhs >= 1, "horbit R43L")
    bp = (1, "+1")
    for u2 in ("+1", "-1"):
        for u3 in ("+1", "-1"):
            dm = {(neg(k2), neg(k3)): p for (k2, k3), p in gd(bp, (u2, u3), True, -1).items()}
            dp = gd(bp, (u2, u3), True, +1)
            for z in range(4):
                check(xq[v_idx[(u2, u3)] * 7 + 3 + z]
                      + sum(p * xq[v_idx[v] * 7 + 3 + z] for v, p in dm.items())
                      + sum(p * xq[v_idx[v] * 7 + 3 + z] for v, p in dp.items()) >= 1, "horbit xs0")
            for z in (1, 2):
                check(xq[v_idx[(u2, u3)] * 7 + 3 + z]
                      + sum(p * xq[v_idx[v] * 7 + 3 + z - 1] for v, p in dm.items())
                      + sum(p * xq[v_idx[v] * 7 + 3 + z + 1] for v, p in dp.items()) >= 1, "horbit ss0")
        for z in range(4):
            lhs = sum(w3(b3) * 3 * xq[v_idx[(u2, b3)] * 7 + 3 + z] for b3 in range(1, mv3 + 1))
            lhs += xq[v_idx[(neg(u2), "+1")] * 7 + 3 + z] + xq[v_idx[(neg(u2), "-1")] * 7 + 3 + z]
            check(lhs >= 1, "horbit xs0 3Z3")
        for z in (1, 2):
            lhs = sum(w3(b3) * 3 * xq[v_idx[(u2, b3)] * 7 + 3 + z] for b3 in range(1, mv3 + 1))
            lhs += xq[v_idx[(neg(u2), "-1")] * 7 + 3 + z - 1] + xq[v_idx[(neg(u2), "+1")] * 7 + 3 + z + 1]
            check(lhs >= 1, "horbit ss0 3Z3")
    W = sum(weights[i // 7] * xq[i] for i in range(nV * 7))
    check(W == F(22891, 8000) and W < 3, f"horbit W={W}")


def main():
    check_ast_hygiene(HERE / "verify.py")
    check_ast_hygiene(HERE / "w26a_audit" / "verify.py")
    verify_w26a_addenda()
    verify_pathA_polynomial_and_duals()
    verify_pathB_zhat_26_9()
    verify_pathB_horbit_284()
    print("Wave 27B OK: 0 floats, 0 asserts, W26A audit addenda verified, "
          "Path A duals verified (55/18, 136/45, 946/315, 2074/693; poly 491..1 > 0), "
          "Path B witnesses verified (ZHAT 26/9, 5-window 65509/18000 < 15/4, H-orbit 22891/8000 < 3)")


if __name__ == "__main__":
    main()
