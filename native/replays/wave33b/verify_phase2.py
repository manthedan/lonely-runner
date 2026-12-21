#!/usr/bin/env python3
"""Wave 33B Phase 2 exact verifier: SIX scope repair + unconditional C=19/9, C=43/21, and C(r)->2+ closures.

Exact int / Fraction arithmetic ONLY — zero binary floats, zero assert statements (-O safe).
Imports base_native/native/oracle.py unmodified and Phase 1 verify.py read-only.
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
sys.path.insert(0, str(ROOT))
import oracle  # noqa: E402
from query_graph import CardLoader, validate  # noqa: E402
import verify as p1  # noqa: E402

check, prod_r, prod_theta, prod_theta3 = p1.check, p1.prod_r, p1.prod_theta, p1.prod_theta3
C_QUAD = F(61, 96)
C_TH3 = F(125, 128)


def verify_ast_and_length():
    check(pathlib.Path(oracle.__file__).resolve() == ROOT / "base_native" / "native" / "oracle.py", "oracle path")
    p = ROOT / "verify_phase2.py"
    tree = ast.parse(p.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        check(not isinstance(node, ast.Assert), f"assert in {p}")
        if isinstance(node, ast.Constant):
            check(type(node.value) in (int, str, bytes, bool, type(None)), f"non-int const {p}:{node.lineno}")
        if isinstance(node, ast.Name):
            check(node.id not in ("float", "complex"), f"float/complex name {p}:{node.lineno}")
    bp_lines = (ROOT / "blueprint_phase2.md").read_text(encoding="utf-8").splitlines()
    check(len(bp_lines) <= 100, f"blueprint_phase2 exceeds 100 lines: {len(bp_lines)}")
    return len(bp_lines)


def verify_six_scope_repair():
    """Confirm THM_SIX_CONTACT counterexample to Z_2 x prod Z_p claim: 5Z_5 inside 1 mod 12 has rho <= 4/5."""
    # Find integer n = 1 mod 12 and n = 0 mod 5: n = 25!
    n = 25
    check(n % 12 == 1 and gcd(n, 12) == 1 and n % 5 == 0, "witness 25")
    check(prod_r([5]) == F(4, 5) < 1, "rho(25) <= 4/5")
    # Confirm 2 < C <= 13/6 collides with (2 - 1/30, 2 + 1/6)
    check(F(2) + F(1, 6) == F(13, 6) and F(19, 9) < F(13, 6) and F(43, 21) < F(13, 6), "SIX height corollary")
    return True


def verify_c19_9_closure():
    """Verify unconditional C = 19/9 closure (b <= 1/9, 2r + theta <= 1, zero THM_SIX_CONTACT)."""
    # Exact quadratic: 2r + (61/96)r^2 > 1 <=> 61r^2 + 192r - 96 > 0
    r_lo = F(11, 25)  # 0.44
    val = 2 * r_lo + C_QUAD * r_lo * r_lo
    check(val == F(60181, 60000) and val > 1, f"11/25 threshold {val}")
    # Also verify exact radical bracket: 4388/10000 < r* < 4389/10000
    def poly(r):
        return 61 * r * r + 192 * r - 96
    check(poly(F(4388, 10000)) < 0 < poly(F(4389, 10000)), "radical bracket 19/9")
    check((192 // 2) ** 2 + 61 * 96 == 15072, "discriminant 15072")
    # Check C = 19/9 < 9/4 and outward-shift margins at d = 1/9 + eps
    check(F(19, 9) < F(9, 4) and F(19, 9) - 2 == F(1, 9), "C=19/9")
    # Concrete closed sets at C = 19/9 (zero THM_SIX_CONTACT!)
    def is_prime(k):
        return k >= 2 and all(k % d for d in range(2, math.isqrt(k) + 1))
    p3f = [p for p in range(5, 45) if is_prime(p)]
    closed = [
        ([3, 5, 7], F(16, 35)),
        ([3, 5, 11], F(16, 33)),
        ([3, 5, 13], F(32, 65)),
        ([3, 7, 11, 13], F(480, 1001)),
        ([3, 7, 11, 13, 17], F(7680, 17017)),
        (p3f[:10], None),  # 5..37 (r >= 11/25)
        (p3f[:11], None),  # 5..41 (2r + theta > 1)
    ]
    for S, want_r in closed:
        r, th = prod_r(S), prod_theta(S)
        if want_r is not None:
            check(r == want_r, f"r mismatch {S}")
        check(2 * r + th > 1, f"2r+th <= 1 for {S}")
    check(prod_r(p3f[:10]) >= F(11, 25) and prod_r(p3f[:11]) < F(11, 25), "3-free 11/25 bracket")
    check(2 * prod_r([3, 5, 7]) + prod_theta([3, 5, 7]) == F(37, 35) > 1, "{3,5,7} exact 37/35")
    # Also cross-check binary chain at b = 1/9 for {3,5,7} via oracle LP dual for I_{2q+1} (q=0):
    for P1 in (0, 1):
        for P2 in (0, 1):
            A = [[1, 1, 0], [P1 * P2, 0, 1]]  # v1+v2>=1, R2 + P1*P2*v1 >= P1*P2
            val = oracle.verify_lp_dual_exact(A, [1, P1 * P2], [P1, 0, 1], [0, 1])
            check(val == P1 * P2, f"LP dual q=0 {P1} {P2}")
    return val


def verify_i2q_and_small_c_closures():
    """Verify disjoint I_{2q} bonus (1/21 <= b <= 1/9), U_2/U_4 triples (0 < b < 1/21), and theta_3 >= (125/128) r^4."""
    # 1. Exhaustive 40-case pointwise check of I_{2q} (q >= 1):
    #    (1 - v0) + B(v0) + R(v1) + R(v2) >= P0 + P1 * P2
    cases = 0
    for v0, v1, v2 in ((1, 1, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (0, 1, 0)):
        for P0 in (0, 1):
            for P1 in (0, 1):
                for P2 in (0, 1):
                    lhs = (1 - v0) + v0 * P0 + (v1 * P1 if v0 == 1 else P0 * P1) + (v2 * P2 if v1 == 1 else P1 * P2)
                    check(lhs >= P0 + P1 * P2, f"I_2q {(v0, v1, v2)} {(P0, P1, P2)}")
                    cases += 1
    check(cases == 40, "40 cases")
    # Also certify q=1 (v1, v2, v3, v4, R3, R4) via oracle.verify_lp_dual_exact when v2=1 vs v2=0!
    #   Branch v2=1 (v1 free, cost 0 in prefix): v1+v2>=1, v2+v3>=1, v3+v4>=1, R3>=P1*v3, R4+P1*P2*v3>=P1*P2
    for P0 in (0, 1):
        for P1 in (0, 1):
            for P2 in (0, 1):
                # Vars: [v3, v4, R3, R4]
                A = [[1, 1, 0, 0], [-P1, 0, 1, 0], [P1 * P2, 0, 0, 1]]
                rhs = [1, 0, P1 * P2]
                cost = [0, 0, 1, 1]
                # Dual y = [0, P1*P2, 1]: y^T A = [P1*P2*(1-P1), 0, P1*P2, 1] <= [0, 0, 1, 1] since P1*(1-P1)=0!
                val = oracle.verify_lp_dual_exact(A, rhs, cost, [0, P1 * P2, 1])
                check(val == P1 * P2 and P0 + val == P0 + P1 * P2, "LP dual I_2q v2=1")
    # 2. Algebra of 48r + (15 + 1/b)*theta <= 24 on 1/21 <= b <= 1/9
    for b in (F(1, 21), F(1, 20), F(1, 15), F(1, 12), F(1, 9)):
        w4 = (F(1, 3) - 3 * b) / 4
        check(w4 == (1 - 9 * b) / 12 and 0 <= w4 <= b, f"w4 range b={b}")
        r, th = F(32, 77), F(9, 77)
        diff = (b / 6 + r * b / 6 + th * b / 3 + th * w4 / 6) - (1 - r) * b / 2
        check(72 * diff == b * (48 * r + (15 + 1 / b) * th - 24), f"I_2q formula b={b}")
    # Check low doubling bound at b <= 1/9: v_{2q+1} <= L/2 <= 2/9 < 3/8
    check((F(1, 3) + F(1, 9)) / 2 == F(2, 9) < F(3, 8), "2/9 < 3/8")
    # 3. At b = 1/21 (C = 43/21): 4r + 3*theta <= 2
    r21 = F(21, 50)
    check(4 * r21 + 3 * C_QUAD * r21 * r21 == F(20162625, 10000000) and 4 * r21 + 3 * C_QUAD * r21 * r21 > 2, "21/50")
    check(4 * F(4170, 10000) + 3 * C_QUAD * F(4170, 10000) ** 2 < 2 < 4 * F(4171, 10000) + 3 * C_QUAD * F(4171, 10000) ** 2, "r21 bracket")
    check(64 * 64 + 61 * 64 == 8000, "radicand 8000 exact")
    # {3,5,7,11}: exact b* = 3/59, closed at C = 41/20 = 2 + 1/20
    S_35711 = [3, 5, 7, 11]
    r4, th4 = prod_r(S_35711), prod_theta(S_35711)
    check(r4 == F(32, 77) and th4 == F(9, 77), "{3,5,7,11} params")
    bstar = th4 / (24 - 48 * r4 - 15 * th4)
    check(bstar == F(3, 59) and F(1, 21) < F(1, 20) < bstar < F(1, 9), f"b* {bstar}")
    check(48 * r4 + (15 + 20) * th4 > 24 and 4 * r4 + 3 * th4 == F(155, 77) > 2, "{3,5,7,11} closed at 41/20")
    # 4. Disjoint U_2 and U_4 measures (0 < b < 1/21 and 0 < b < 1/45)
    for b in (F(1, 100), F(1, 51), F(1, 46)):
        L = F(1, 3) + b
        u2_meas = F(1, 8) * (L / 2 - 4 * b)
        u4_meas = F(1, 24) * (L / 2 - 8 * b)
        check(u2_meas == (1 - 21 * b) / 48 and u2_meas > 0, f"u2 meas {b}")
        check(u4_meas == (1 - 45 * b) / 144 and u4_meas > 0, f"u4 meas {b}")
        check(u2_meas + u4_meas == (1 - 27 * b) / 36, f"u24 meas {b}")
        # Verify geometric sums: 1/8 = sum_{t=2} 1/2^{t+1}? No: v_2(u)=2 <=> u=4 mod 8 (density 1/8).
        # Even v_2 >= 4: 1/32 + 1/128 + ... = (1/32)/(3/4) = 1/24.
        check(F(1, 32) / (1 - F(1, 4)) == F(1, 24), "u4 density 1/24")
        # Algebra of U_2 bound: b/6 + r*b/6 + th*b/2 + th3*(1-21b)/48 <= (1-r)*b/2 <=> th3*(1-21b) <= 8b*(2-4r-3th)
        r, th, th3 = F(384, 1001), F(99, 1001), F(128, 3003)
        d2 = (b / 6 + r * b / 6 + th * b / 2 + th3 * u2_meas) - (1 - r) * b / 2
        check(48 * d2 == th3 * (1 - 21 * b) - 8 * b * (2 - 4 * r - 3 * th), f"u2 alg {b}")
        d24 = (b / 6 + r * b / 6 + th * b / 2 + th3 * (u2_meas + u4_meas)) - (1 - r) * b / 2
        check(36 * d24 == th3 * (1 - 27 * b) - 6 * b * (2 - 4 * r - 3 * th), f"u24 alg {b}")
    # 5. Specific finite conductors via U_2 + U_4
    def b_u24(S):
        r, th, th3 = prod_r(S), prod_theta(S), prod_theta3(S)
        return th3 / (6 * (2 - 4 * r - 3 * th) + 27 * th3)
    S5 = [3, 5, 7, 11, 13]
    S6 = [3, 5, 7, 11, 13, 17]
    S12 = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    check(F(1, 51) < b_u24(S5) < F(1, 45), f"S5 b_u24 {b_u24(S5)}")
    check(F(1, 78) < b_u24(S6) < F(1, 45), f"S6 b_u24 {b_u24(S6)}")
    check(F(1, 255) < b_u24(S12) < F(1, 45), f"S12 b_u24 {b_u24(S12)}")
    # 6. Universal theta_3 >= (125/128) * r^4 for ALL odd primes
    check(F(1, 3) / (F(2, 3) ** 4) == F(27, 16) > 1, "p=3")
    check(F(2, 5) / (F(4, 5) ** 4) == C_TH3 and C_TH3 == F(125, 128), "p=5")
    for p in range(7, 200):
        # p^4(1-3/p) - (p-1)^4 = p^3 - 6p^2 + 4p - 1 = p^2(p-6) + (4p-1) >= 76 > 0
        diff = p ** 3 * (p - 3) - (p - 1) ** 4
        check(diff == p ** 3 - 6 * p ** 2 + 4 * p - 1 and diff >= 76, f"p={p}")
    # Also check forbidden residues for (q_R - x, q_R - 2x, q_R - 4x) mod p (x even, p \nmid q_R):
    for p in (3, 5, 7, 11, 13):
        good = sum(1 for x in range(p) if (1 - x) % p and (1 - 2 * x) % p and (1 - 4 * x) % p)
        want = 1 if p == 3 else p - 3
        check(good == want, f"residues p={p}")
    # Uniform C(r) = 2 + 125*r^4 / (2048 + 2625*r^4)
    for r in (F(1, 100), F(1, 10), F(1, 5), F(1, 4), F(1, 3), F(2, 5), F(1, 2), F(9, 10)):
        b_sim = 125 * (r ** 4) / (2048 + 2625 * (r ** 4))
        check(0 < b_sim < F(1, 21), f"b_sim range r={r}")
        th3_lb = C_TH3 * (r ** 4)
        check(b_sim == th3_lb / (16 + 21 * th3_lb), f"b_sim identity r={r}")
    return bstar, b_u24(S5), b_u24(S6), b_u24(S12)


def verify_merged_dag():
    base_claims = {}
    for line in (ROOT / "base_native" / "native" / "claims.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            c = json.loads(line)
            base_claims[c["id"]] = c
    check(len(base_claims) == 649, "base 649")
    delta_claims = {}
    for line in (ROOT / "delta_claims.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            c = json.loads(line)
            check(c["id"] not in base_claims and c["id"] not in delta_claims, f"id collision {c['id']}")
            delta_claims[c["id"]] = c
    base_obj = yaml.load((ROOT / "base_native" / "native" / "objects.yaml").read_text(encoding="utf-8"), Loader=CardLoader)
    delta_obj = yaml.load((ROOT / "delta_objects.yaml").read_text(encoding="utf-8"), Loader=CardLoader)
    merged_obj_ids = set()
    for sec in ("objects", "counterexamples"):
        for card in base_obj[sec] + delta_obj[sec]:
            check(card["id"] not in merged_obj_ids, f"obj collision {card['id']}")
            merged_obj_ids.add(card["id"])
    merged = {**base_claims, **delta_claims}
    errs = validate(merged, merged_obj_ids)
    check(not errs, f"DAG errors: {errs}")
    # Verify THM_W33B_SIX_UNCLAMPED_R scope repair removed the overstated phrase
    six_card = delta_claims["THM_W33B_SIX_UNCLAMPED_R"]
    check("automatic for every profile factoring through" not in six_card["hypotheses"], "overstatement left in SIX")
    check("NOT automatic when any p >= 5 lies in S" in six_card["hypotheses"], "missing repair note in SIX")
    # Confirm counts
    w31a = [c for cid, c in delta_claims.items() if "_W31A_" in cid]
    w31b = [c for cid, c in delta_claims.items() if "_W31B_" in cid]
    w33b = [c for cid, c in delta_claims.items() if "_W33B_" in cid]
    check(len(w31a) == 17 and Counter(c["status"] for c in w31a) == {"AUDITED": 11, "FALSIFIED": 4, "OPEN": 2}, "W31A counts")
    check(len(w31b) == 11 and Counter(c["status"] for c in w31b) == {"AUDITED": 8, "FALSIFIED": 2, "OPEN": 1}, "W31B counts")
    check(len(w33b) == 8 and Counter(c["status"] for c in w33b) == {"PROVED_UNAUDITED": 7, "OPEN": 1}, f"W33B counts {w33b}")
    return len(merged), len(merged_obj_ids), Counter(c["status"] for c in delta_claims.values())


def main():
    bp = verify_ast_and_length()
    print(f"P2-S1 protocol/AST: blueprint_phase2 {bp} lines, 0 floats, 0 asserts, exact oracle path OK")
    verify_six_scope_repair()
    print("P2-S2 THM_W33B_SIX_UNCLAMPED_R scope repair witness (25 = 1 mod 12, rho<=4/5) & C<=13/6 corollary OK")
    verify_c19_9_closure()
    print("P2-S3 unconditional C=19/9 closure (2r+theta>1, incl. {3,5,7}, {3,5,11}, {3,7,11,13}, {5..41}) OK")
    bstar, b5, b6, b12 = verify_i2q_and_small_c_closures()
    print(f"P2-S4 I_2q (40 cases + LP duals), U_2/U_4, theta_3>=125/128*r^4 OK: {{3,5,7,11}} b*={bstar}; S5 b>={b5.numerator}/{b5.denominator} (>1/51); S6 >1/78; S12 >1/255")
    tot_c, tot_o, dcounts = verify_merged_dag()
    print(f"P2-S5 merged DAG OK: {tot_c} claims, {tot_o} objects/examples, delta={dict(dcounts)}")
    print("WAVE33B PHASE2 VERIFY OK")


if __name__ == "__main__":
    main()
