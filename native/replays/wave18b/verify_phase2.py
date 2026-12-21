#!/usr/bin/env python3
"""Exact Fraction/int verification for Wave 18B Phase 2 (zero binary floats)."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import sys


def check(condition, why):
    if not condition:
        raise ValueError(why)


def run_phase2_checks(oracle):
    dual = oracle.verify_lp_dual_exact
    check(len(Path("blueprint_phase2.md").read_text().splitlines()) <= 100, "phase2 line cap")

    # 1. THM_W18B_Q2_ALL_E0_GE_E1_5_2: exact gap closure for e in (3/8, 1/2)
    # 1a. Subcase a_1 < a_0 and a_0 <= a_1 = e/2 (exact affine endpoints on [3/8, 1/2])
    for e in (F(3, 8), F(33, 76), F(11, 25), F(15, 32), F(1, 2)):
        check(F(2, 3) * e + F(1, 6) - e == (F(1, 2) - e) / 3, "a_1 < a_0 gap")
        check(F(5, 6) * e + F(1, 12) - e == (F(1, 2) - e) / 6, "a_0 <= a_1 = e/2 gap")
        if e < F(1, 2):
            check((F(1, 2) - e) / 3 > 0 and (F(1, 2) - e) / 6 > 0, "strict boundary gaps")

    # 1b. Subcase a_0 <= a_1 < e/2: exact Band-0 weighting (1, 4/9, 1/3) on (L1, I1, I2)
    # (1) L1 + (1/2)I2 >= e/2
    # (2) (3/2)I1 >= a1 - a0
    # (3) I1 + (3/2)I2 >= e/2 - a1
    w_b0 = [F(1), F(4, 9), F(1, 3)]
    A_b0 = [[1, 0, F(1, 2)], [0, F(3, 2), 0], [0, 1, F(3, 2)]]
    for e, a0, a1 in [(F(3, 8), F(0), F(1, 8)), (F(9, 20), F(1, 30), F(1, 8)), (F(1, 2), F(0), F(1, 8))]:
        check(0 <= a0 <= a1 <= e / 2, "a0, a1 ordering")
        b_b0 = [e / 2, a1 - a0, e / 2 - a1]
        lb_b0 = dual(A_b0, b_b0, [1, 1, 1], w_b0)
        check(lb_b0 + a0 == F(2, 3) * e + F(5, 9) * a0 + F(1, 9) * a1, "Band-0 I1/I2 exact dual")

    # 1c. Exact 6-row LP dual y_magic on ALL e in [3/8, 1/2]
    cols = ["a0", "a1", "X1", "X2", "X3", "H0a", "H0b", "H1a", "H1b", "A0", "A1", "U0lo", "U0hi", "U1lo", "U1hi"]
    ci = {k: i for i, k in enumerate(cols)}

    def mk(d):
        r = [F(0)] * len(cols)
        for k, v in d.items():
            r[ci[k]] = F(v)
        return r

    A_magic = [
        mk({"X2": 1, "H0a": 1, "H0b": 1, "A0": 1}),                        # (0) B0 on (1/2, t/2)
        mk({"X1": 1, "H0b": 1, "H1b": 1, "U0lo": 1, "U1lo": 1}),           # (1) Step 13 on (e, 1/2)
        mk({"X2": 1, "X3": 1, "H0a": 1, "H1a": 1, "U0hi": 1, "U1hi": 1}),  # (2) Step 13 on (1/2, t/2)
        mk({"a0": 1, "A1": 2}),                                            # (3) Diff (0,1)
        mk({"a1": 1, "A0": 1, "A1": 1}),                                   # (4) Diff (1,0)+(1,1)
        mk({"a0": 2, "A0": 1, "A1": 2, "U0lo": F(1, 2), "U0hi": F(1, 2)}), # (5) B1 (1,0)
    ]
    c_magic = [F(5, 9), F(1, 9)] + [F(1)] * 13
    y_magic = [F(1, 18), F(17, 18), F(17, 18), F(1, 3), F(1, 9), F(1, 9)]
    col_sums = [sum(A_magic[i][j] * y_magic[i] for i in range(6)) for j in range(len(cols))]
    check(col_sums == [F(5, 9), F(1, 9), F(17, 18), 1, F(17, 18), 1, 1, F(17, 18), F(17, 18),
                       F(5, 18), 1, 1, 1, F(17, 18), F(17, 18)], "y_magic exact column sums")
    for e in (F(3, 8), F(33, 76), F(11, 25), F(15, 32), F(99, 200), F(1, 2)):
        t = 2 - e
        # Exact partition ordering & reflection endpoint checks
        check(e <= F(1, 2) <= t / 2 < 1 <= F(3, 2) - e <= 2 - 2 * e <= t < 2 <= F(5, 2) - e < F(5, 2),
              "y_magic partition order")
        if e < F(1, 2):
            check(e < F(1, 2) < t / 2 and 1 < F(3, 2) - e < 2 - 2 * e, "y_magic strict partition order")
        if F(3, 8) < e < F(1, 2):
            check(3 - 3 * e / 2 < F(5, 2) and t - e < F(5, 4) and 4 - 4 * e > 2, "y_magic image ranges")
            check(t - F(1, 2) == F(3, 2) - e and t + F(1, 2) == F(5, 2) - e, "y_magic shift endpoints")
        b_magic = [1 - e, 1 - 2 * e, 1 - e, F(1, 4), F(1, 4), e]
        lb = dual(A_magic, b_magic, c_magic, y_magic)
        check(lb + F(2, 3) * e + 2 * e == F(37, 18) - e / 9 == 2 + (F(1, 2) - e) / 9, "y_magic exact affine bound")
        if e < F(1, 2):
            check(lb + F(2, 3) * e + 2 * e > 2, "y_magic strictly > 2")

    # 2. THM_W18B_Z2_TOWER_WIDE_STRIP_5_2: exact mod-4 HW duals (Case A & Case B)
    # Columns: (Lo, L24, L4, Mo, M24, M4, Ho, He, U14, U34, Ue)
    A_z2_A = [
        [1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0],  # (1) HW on (a,g0) x (1+2G)
        [0, 1, 2, 0, 0, 1, 0, 0, 1, 0, 0],  # (2) HW on (a,g0) x 2G
        [0, 0, 0, 0, 0, 0, 2, 2, 1, 1, 2],  # (4A) Diff star odd b
        [0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0],  # (3) Band 0 on (1/2,(1+g0)/2) x G
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],  # (5A) Lo >= a/2
    ]
    y_A = [F(1, 2), F(1, 2), F(1, 4), F(1, 2), F(1, 2)]
    c_z2_A = [1, 1, 1, 1, 1, 1, 1, 1, F(3, 4), F(3, 4), 1]
    check([sum(A_z2_A[i][j] * y_A[i] for i in range(5)) for j in range(11)] ==
          [1, 1, 1, F(1, 2), 1, 1, F(1, 2), 1, F(3, 4), F(3, 4), F(1, 2)], "Z2 Case A exact slacks")
    for a in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
        b_A = [F(1, 2) + a / 4, F(1, 2) + a / 4, 1 - a, F(1, 2), a / 2]
        check(dual(A_z2_A, b_A, c_z2_A, y_A) == 1 + a / 4, "Z2 Case A dual bound")

    A_z2_B = [
        [1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0],  # (1) HW on (a,g0) x (1+2G)
        [0, 1, 2, 0, 0, 1, 0, 0, 1, 0, 0],  # (2) HW on (a,g0) x 2G
        [0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 6],  # (4B) Diff star even b, c odd
        [0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0],  # (3) Band 0
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],  # (5B) Lo >= g0/2
    ]
    y_B = [F(1, 2), F(1, 2), F(1, 6), F(1, 2), F(1, 2)]
    c_z2_B = [1] * 11
    check([sum(A_z2_B[i][j] * y_B[i] for i in range(5)) for j in range(11)] ==
          [1, 1, 1, F(1, 2), 1, 1, F(2, 3), F(1, 2), F(1, 2), F(1, 2), 1], "Z2 Case B exact slacks")
    for a in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
        b_B = [F(1, 2) + a / 4, F(1, 2) + a / 4, 1 - a, F(1, 2), F(1, 2)]
        check(dual(A_z2_B, b_B, c_z2_B, y_B) == F(7, 6) + a / 12, "Z2 Case B dual bound")

    # Verify exact mod-4 HW map bijections (2r and 1-2r) and CRT even b pushforward for Q=2^k
    for q in (8, 16, 32):
        for src, img2, img1m2 in [(1, 2, 3), (0, 0, 1)]:
            xs = [r for r in range(q) if r % 2 == src]
            c2 = [0] * q
            c1 = [0] * q
            for r in xs:
                c2[(2 * r) % q] += 1
                c1[(1 - 2 * r) % q] += 1
            check(all(n == 2 * int(i % 4 == img2) for i, n in enumerate(c2)), "2r mod-4 pushforward")
            check(all(n == 2 * int(i % 4 == img1m2) for i, n in enumerate(c1)), "1-2r mod-4 pushforward")
        for b in range(0, q, 2):
            odd_c = [c for c in range(1, q, 2)]
            check(all((c + b) % 2 == 1 and (2 * c) % 4 == 2 and (2 * c + 2 * b) % 4 == 2 and (2 * c + b) % 2 == 0
                      for c in odd_c), "even b, odd c leaf parities")

    # 3. Exact replay of EX_W18B_Q2_SHRINK_FAIL and EX_W18B_Q2_CASCADE_FAIL
    C = F(7, 3)
    e_s, eps_s = F(1, 20), F(1, 200)

    def mk_q2(cascade):
        def f0(z):
            if not (0 < z < 2):
                return F(0)
            if F(1, 2) - e_s / 2 < z < F(1, 2):
                return F(1)
            if cascade and F(3, 4) - e_s / 2 < z < F(3, 4) - e_s / 4:
                return F(1)
            if 1 - e_s < z < 1 - e_s / 2:
                return F(0)
            if 1 - e_s / 2 < z < 1:
                return F(1)
            if F(3, 2) - e_s < z < F(3, 2) - e_s / 2:
                return F(0)
            if 2 - 2 * e_s < z < 2 - e_s:
                return F(1)
            if 2 - e_s < z < 2:
                return F(0)
            return F(1, 2)

        def f1(z):
            if not (0 < z < 2 + eps_s):
                return F(0)
            if F(1, 2) - e_s / 2 < z < F(1, 2):
                return F(1)
            if cascade and F(3, 4) - e_s / 2 < z < F(3, 4) - e_s / 4:
                return F(1)
            if 1 - e_s < z < 1 - e_s / 2:
                return F(0)
            if 1 - e_s / 2 < z < 1:
                return F(1)
            if F(3, 2) - e_s < z < F(3, 2) - e_s / 2:
                return F(0)
            if 2 - 2 * e_s < z < 2 - e_s:
                return F(0)
            if 2 - e_s < z < 2 + eps_s:
                return F(1)
            return F(1, 2)

        return f0, f1

    bps = sorted({F(0), F(1, 2) - e_s / 2, F(1, 2), F(3, 4) - e_s / 2, F(3, 4) - e_s / 4,
                  1 - e_s, 1 - e_s / 2, F(1), F(3, 2) - e_s, F(3, 2) - e_s / 2,
                  2 - 2 * e_s, 2 - e_s, F(2), 2 + eps_s, C})
    f0_sh, f1_sh = mk_q2(False)
    m0_sh = sum((b - a) * f0_sh((a + b) / 2) for a, b in zip(bps, bps[1:]))
    m1_sh = sum((b - a) * f1_sh((a + b) / 2) for a, b in zip(bps, bps[1:]))
    check(m0_sh == 1 and m1_sh == 1 + eps_s and (m0_sh + m1_sh) / 2 == F(401, 400), "SHRINK mass")
    x_b0 = F(233, 320)
    check(F(3, 4) - e_s / 2 < x_b0 < F(3, 4) - e_s / 4, "SHRINK B0 range")
    check(sum(f0_sh(j * x_b0) for j in range(1, 10) if j * x_b0 < C) == F(1, 2), "SHRINK B0 fail")

    f0_ca, f1_ca = mk_q2(True)
    m0_ca = sum((b - a) * f0_ca((a + b) / 2) for a, b in zip(bps, bps[1:]))
    m1_ca = sum((b - a) * f1_ca((a + b) / 2) for a, b in zip(bps, bps[1:]))
    check(m0_ca == F(161, 160) and m1_ca == F(809, 800) and (m0_ca + m1_ca) / 2 == F(807, 800), "CASCADE mass")
    yc, xc = F(1931, 1600), F(391, 1600)
    check(1 < yc < 2 and 0 < xc < yc / 2, "CASCADE B1 point range")
    forms_c = [(j, k, j * yc + k * xc) for j in range(-2, 4) for k in (-1, 0, 1) if (j or k) and 0 < j * yc + k * xc < C]
    check([(j, k) for j, k, _ in forms_c] == [(0, 1), (1, -1), (1, 0), (1, 1), (2, -1)], "CASCADE B1 forms")
    for b, c in ((0, 1), (1, 0), (1, 1)):
        def fc(z, r):
            return f0_ca(z) if r % 2 == 0 else f1_ca(z)
        vs = [fc(v, j * b + k * c) for j, k, v in forms_c]
        # Star centered at (1,0) (value 1/2): (2,-1) is independent of (1,0) since det != 0.
        check(vs == [F(1, 2), F(0), F(1, 2), F(0), F(0)], f"CASCADE values at ({b},{c})")
        check(vs[2] + (1 - vs[2]) * (vs[0] + vs[1] + vs[3] + vs[4]) == F(3, 4) < 1, f"CASCADE B1 fail at ({b},{c})")

    return True


if __name__ == "__main__":
    base = Path(__file__).resolve().parent / "base_native_bc1375f0"
    sys.path.insert(0, str(base))
    import oracle
    check(run_phase2_checks(oracle) is True, "phase2 checks")
    print("Wave 18B Phase 2 exact checks passed (0 binary floats).")
