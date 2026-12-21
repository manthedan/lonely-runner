"""Wave 25B Phase 2 exact verifier (PROTOCOL v2.0: 0 binary floats, -O-safe ValueError, oracle.verify_lp_dual_exact)."""
import base64, json, sys, zlib
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from pathlib import Path

BASE = Path(__file__).resolve().parent / "base_native"
sys.path.insert(0, str(BASE))
import oracle

SCALE = 1000000

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def nofloat(x):
    raise ValueError(f"float/constant disallowed in payload: {x}")

def build_q6_local_poly(n, s_vec):
    q = 6
    off_L = [i * (2 * n) for i in range(q)]
    off_H = [q * 2 * n + i * (4 * n) for i in range(q)]
    off_M = [q * 6 * n + i * n for i in range(q)]
    nx = q * 7 * n
    A, b, tag = [], [], []
    def add(terms, rhs, tg=None):
        row = {}
        for idx, coeff in terms:
            row[idx] = row.get(idx, 0) + coeff
        A.append(row); b.append(rhs); tag.append(tg)
    for i in range(q):
        for k in range(n):
            add([(off_L[i] + k, 2), (off_L[(2 * i) % q] + 2 * k, 1), (off_L[(2 * i) % q] + 2 * k + 1, 1)], 2)
            add([(off_M[i] + k, 2), (off_H[(2 * i) % q] + n + 2 * k, 1), (off_H[(2 * i) % q] + n + 2 * k + 1, 1)], 2)
            add([(off_M[i] + k, 1), (off_M[(1 - i) % q] + n - 1 - k, 1)], 1)
        for k in range(2 * n):
            add([(off_L[i] + k, 1), (off_H[(1 - i) % q] + 2 * n + k, 1), (off_H[(1 + i) % q] + 2 * n - 1 - k, 1)], 1)
        add([(off_M[i] + k, 2) for k in range(n)] + [(off_H[(2 * i) % q] + z, 1) for z in range(n, 3 * n)], n)
    for i in (1, 5):
        for z in range(n, 2 * n):
            add([(off_H[i] + z, 1)], 1)
    for i in range(q):
        si = s_vec[i]
        for k in range(n - si, n):
            add([(off_L[i] + k, 1)], 1)
        for j in range(q):
            if gcd(i, j, q) > 1:
                continue
            for z in range(n, 4 * n):
                add([(off_H[j] + z, 1), (off_H[(j + i) % q] + z, 1), (off_H[(j - i) % q] + z, 1)], 1, ("a", i, 2))
            di = n - si
            if si < n:
                for z in range(max(n, di), 4 * n - di):
                    add([(off_H[j] + z, 1), (off_H[(j + i) % q] + z - di, 1), (off_H[(j - i) % q] + z + di, 1)], 1, ("s", i, 2))
    return nx, A, b, tag

def build_q6_macro_static(n, sat_lo, d_enl=(), full_list=(), full_a=None, zstep=1):
    q, m = 6, (9 * n) // 4
    nx = q * m
    A, b, tag = [], [], []
    def add(terms, rhs, tg=None):
        row = {}
        for idx, coeff in terms:
            row[idx] = row.get(idx, 0) + coeff
        A.append(row); b.append(rhs); tag.append(tg)
    def span(r, l, h, u):
        return [(r * m + x, u) for x in range(max(0, l), min(m, h))]
    for i in range(q):
        for x in range(n // 2, n):
            terms = []
            for k in range(1, (m - 1) // x + 1):
                check(12 % k == 0, "Band 0 k divides 12")
                terms.extend(span((k * i) % q, k * x, k * (x + 1), 12 // k))
            add(terms, 12)
    for z in range(m, 3 * n + 1, zstep):
        for i in range(q):
            for j in range(q):
                if gcd(i, j, q) > 1:
                    continue
                for x in range(z // 2):
                    terms = (span(i, x, x + 1, 12) + span((2 * i) % q, 2 * x, 2 * x + 2, 6)
                           + span((j - i) % q, z - x - 1, z - x, 12) + span((j - 2 * i) % q, z - 2 * x - 2, z - 2 * x, 6))
                    add(terms, 12)
    for i in (1, 5):
        for x in range(sat_lo, 2 * n):
            add([(i * m + x, 12)], 12)
    if full_a is not None:
        for i, Alen in enumerate(full_a):
            for x in range(Alen):
                add([(i * m + x, 12)], 12)
    else:
        for i in range(q):
            for j in range(q):
                if gcd(i, j, q) > 1:
                    continue
                for u in range(n, 3 * n // 2):
                    check(2 * (u + 1) <= 3 * n, "diff-star upper bound")
                    terms = (span(j, u, u + 1, 12) + span((j + i) % q, u, u + 1, 12)
                           + span((2 * j) % q, 2 * u, 2 * u + 2, 6)
                           + span((2 * j + 2 * i) % q, 2 * u, 2 * u + 2, 6)
                           + span((2 * j + i) % q, 2 * u, 2 * u + 2, 6))
                    add(terms, 12, ("a", i, 12))
                for y in range((m + 1) // 2, 2 * n):
                    check(2 * y >= m and y > n and y < 2 * n, "x-star domain")
                    add(span(j, y, y + 1, 12) + span((j + i) % q, y, y + 1, 12) + span((j - i) % q, y, y + 1, 12), 12, ("a", i, 24))
    wls = (1, 2, 4, 8) if n == 16 else (1, 2, 3, 4)
    for i, dl, dh in d_enl:
        for j in range(q):
            if gcd(i, j, q) > 1:
                continue
            for wl in wls:
                for y in range(max((m + dh + 1) // 2, n + dh), 2 * n - wl + 1):
                    check(2 * y > m + dh and y > 2 * dh and y > n and y - dh >= 0 and y + wl <= 2 * n, "d_enl domain")
                    terms = span(j, y, y + wl, 12) + span((j - i) % q, y - dh, y + wl - dl, 12) + span((j + i) % q, y + dl, y + wl + dh, 12)
                    add(terms, 12 * wl)
    for i, l, h in full_list:
        for x in range(l, h):
            add([(i * m + x, 12)], 12)
    return nx, A, b, tag

def verify_oracle_poly(nx, A, b, tag, w, bdiv, cdiv, adir):
    wt = dict(w)
    check(len(wt) == len(w) and all(type(i) is int and type(v) is int and 0 <= i < len(A) and v > 0 for i, v in w), "dual weights")
    loads = [0] * nx
    mat, rhs, y = [], [], []
    ca = [0] * 6
    cs = [0] * 6
    for i, v in wt.items():
        r_vec = [0] * nx
        for c, u in A[i].items():
            r_vec[c] = u
            loads[c] += u * v
        mat.append(r_vec); rhs.append(b[i]); y.append(F(v, bdiv * SCALE))
        if tag[i] is not None:
            if tag[i][0] == "a":
                ca[tag[i][1]] += tag[i][2] * v
            else:
                cs[tag[i][1]] += tag[i][2] * v
    for c in range(nx):
        if loads[c] > bdiv * SCALE:
            r_vec = [0] * nx; r_vec[c] = -1
            mat.append(r_vec); rhs.append(-1); y.append(F(loads[c] - bdiv * SCALE, bdiv * SCALE))
    val = oracle.verify_lp_dual_exact(mat, rhs, [1] * nx, y)
    return val / cdiv, [F(v, adir * SCALE) for v in ca], [F(v, adir * SCALE) for v in cs]

def verify_z2z3_barrier():
    edges = [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    def is_tree(es):
        if len(es) != 3:
            return False
        par = list(range(4))
        def find(a):
            while par[a] != a:
                a = par[a]
            return a
        for u, v in es:
            ru, rv = find(u), find(v)
            if ru == rv:
                return False
            par[ru] = rv
        return True
    trees = [es for es in combinations(edges, 3) if is_tree(es)]
    check(len(trees) == 8, "HW 8 trees count")
    for fs in product((0, 1), repeat=4):
        if fs[2] != 1:
            continue
        for T in trees:
            check(sum(fs) - sum(fs[u] * fs[v] for u, v in T) >= 1, "HW tree rooted at f3=1")

    I = (F(1, 10), F(1, 9))
    I2 = (2 * I[0], 2 * I[1])
    I3 = (3 * I[0], 3 * I[1])
    I4 = (4 * I[0], 4 * I[1])
    I6 = (6 * I[0], 6 * I[1])
    check(0 < I[0] < I[1] < I2[0] < I2[1] < F(1, 4) < I3[0] < I3[1] < I4[0] < I4[1] < I6[0] < I6[1] < F(3, 4) < 1, "disjoint intervals")

    def f12(x, r):
        r %= 12
        if I[0] < x < I[1] and r % 2 == 1:
            return F(0)
        if I2[0] < x < I2[1] and r % 4 == 0:
            return F(0)
        return F(1)
    x0 = F(19, 180)
    for x in (x0, 2 * x0, 4 * x0):
        for r in range(12):
            check(f12(x, r) + f12(2 * x, 2 * r) >= 1, "Q12 Band 0")
    for r in range(12):
        check(f12(F(1, 3), r) == 1 and f12(F(2, 1), r) == 1, "Q12 unit strip")
    for i in (1, 3, 5):
        Fi = (f12(x0, i) + f12(x0, i + 6)) / 2
        F2i = (f12(2 * x0, (2 * i) % 6) + f12(2 * x0, (2 * i) % 6 + 6)) / 2
        check(Fi == 0 and F2i == F(1, 2) and Fi + F2i == F(1, 2) < 1, "Q12 doubling 1/2 loss")

    def f18(x, r):
        r %= 18
        if I[0] < x < I[1] and r in (1, 7, 13):
            return F(0)
        if I2[0] < x < I2[1] and r in (2, 8, 14):
            return F(0)
        if I3[0] < x < I3[1] and r in (9, 15):
            return F(0)
        return F(1)
    for x in (x0, 2 * x0, 3 * x0, 4 * x0, 6 * x0):
        for r in range(18):
            check(f18(x, r) + f18(2 * x, 2 * r) + f18(3 * x, 3 * r) >= 1, "Q18 Band 0")
    for r in (1, 5, 7, 11, 13, 17):
        for x in (2 * x0, 3 * x0, 4 * x0, 6 * x0, F(1, 1), F(3, 2), F(2, 1)):
            check(f18(x, r) == 1, "Q18 unit strip")
    def F6(x, i):
        return sum(f18(x, i + 6 * t) for t in range(3)) / 3
    check(F6(x0, 1) == 0 and F6(2 * x0, 2) == 0 and F6(3 * x0, 3) == F(1, 3), "Q18 tripling values")
    check(F6(x0, 1) + F6(2 * x0, 2) + F6(3 * x0, 3) == F(1, 3) < 1, "Q18 tripling 1/3 loss")
    check(F6(x0, 1) + F6(2 * x0, 2) + 3 * F6(3 * x0, 3) == 1, "Q18 tripling 3x factor")

    # Non-constant a(g) across coset 1 + 6 Z_2: holes only on r=1 mod 12
    def f12a(x, r):
        return F(0) if (I[0] < x < I[1] and r % 12 == 1) else F(1)
    check(f12a(x0, 1) == 0 and f12a(x0, 7) == 1 and f12a(F(1, 20), 1) == 1, "non-constant a(g)")
    check(f12a(x0, 1) + f12a(2 * x0, 2) == 1, "f12a Band 0")

PAYLOAD = """
eNrtfcluZbmS5L/UWgvOQ/9KolaN2jVQQC+70f/eZj6RR1JEXOXLqEQ9vUQNZOjq6hwORnN3c+f//bf/9Z//M/3b//jjj/SWB/6b
//72R37rif+hWc+/tvOv663Kf2ju08zX7+Vyta/fzP1q77ecvFPS3Snnz5brEUp7G9Hu17+P64nTeaKar3a9PnM9Ub1/d552y9cD
tXJ32jUo1/u0ef37Ov/ey3mKXq/29bv9eop+/+4+3znq9RCj3Z1xd+bdWXfnHvCJGcJ/g836VuQ/Tkq9njBjcK7OvDr3S+V+zUvG
a53OuL9g3F+wHnM8ronF37HOv79xeeYPy7PMORc/+rYb/3u/UGuyN+tvdeG//eqajV98t2b9D/5kyd7zca/Hst5KP2vzrLV7l/2V
azP+2mNtPtfjaV9/+ZX1+JevwV365kTM9jZb4vRt/Ilts7rHW5u2Mvc87ZzK+VDOSyZIZwhTdD52D2C+RzD3dAYqYxTOF/Rr/XAx
12orKGNQzh9dXHEZ/0lnXN+28PL+baVc01naOL9T8G2xjlc731xWP52a8GW6xrEZ/mPmwc3wB/YAB1VWuDTQwv/8cWHfBX3XVr02
d7uQ6DSv/Xrv1nup53v15Xv15Xt15Ht1YA9dnWsv5mszYkO1hY90tvPVLle7Xm1szIpFM3TLXfvvXn7lXn7lXn71fqt6v1W9Bqde
o4P1FH8dy+m019Xep/3cm/XdIXI69+i0+03a/Sb42mvO8mNb1WuSx3pssnG9wCr3E+0b0ve8/1ZO+57/3B8/LI+zoOzHD9tjftt4
rJ3OEw3LWLZnX4/jAaPVCr4taw8zPXfPeo60+5XyxAwXAP6STTofZ9YE1tWOLaWf3OOx8nhuYYfmoj1OycTzyEok0Mc5uMv9pfuB
aCUBxuZKRVZh2vcazqM/mMx94pf6PEDafYqWth8rdWScg3OVVrW37t59MJfRAGa71ZK1l6/eTI/HmVjz+Nms2sGzzZX1OycAqWGJ
bencs4+xJKRVrBDtrbv3AP6yAN8dszyG9pqwDAHTsgcm2A9s9OrpVeyXa5ulNO/eg9OlXh97GBBdeknL4HIDb7PswwxMmCOVVrRH
+K/6spiH+w8QmPF/ZrfevHuPE6visfF+e++uPX7NyvrRegMYeoSwouc7lvZOfZSpvccb1HuDooeljeFvS3o7XT1M3AOkADtz77ml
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
WVU=
"""

def main():
    bp2 = Path(__file__).resolve().parent / "blueprint_phase2.md"
    check(len(bp2.read_text().splitlines()) <= 100, "blueprint_phase2 line cap")
    data = json.loads(zlib.decompress(base64.b64decode(PAYLOAD)), parse_float=nofloat, parse_constant=nofloat)

    # 1. Local 12D polytopes (LOC0, LOC1)
    lb0, ca0, cs0 = verify_oracle_poly(*build_q6_local_poly(2, (0, 0, 0, 0, 0, 0)), data["loc0"], 1, 12, 6)
    check(lb0 == F(6074073, 2000000) > 3, "LOC0 lb")
    check(ca0[4] == 0 and ca0[5] == 0 and cs0[0] == 0 and cs0[3] == 0 and cs0[5] == 0, "LOC0 free coords")
    check(sum(ca0) + sum(cs0) == F(5111111, 3000000), "LOC0 sum coeff")
    r0_inf = (lb0 - 3) / (sum(ca0) + sum(cs0))
    r0_l1 = (lb0 - 3) / max(ca0 + cs0)
    check(r0_inf == F(222219, 10222222) and r0_l1 == F(222219, 3333334), "LOC0 radii")

    lb1, ca1, cs1 = verify_oracle_poly(*build_q6_local_poly(2, (0, 0, 1, 0, 1, 0)), data["loc1"], 1, 12, 6)
    check(lb1 == F(36111107, 12000000) > 3, "LOC1 lb")
    check(ca1[4] == 0 and ca1[5] == 0 and cs1[0] == 0 and cs1[3] == 0, "LOC1 free coords")
    check(sum(ca1) + sum(cs1) == F(5611109, 3000000), "LOC1 sum coeff")
    r1_inf = (lb1 - 3) / (sum(ca1) + sum(cs1))
    r1_l1 = (lb1 - 3) / max(ca1 + cs1)
    check(r1_inf == F(811, 163828) and r1_l1 == F(111107, 10777776), "LOC1 radii")
    print("THM_W25B_Q6_LOCAL_12D_POLYTOPE OK:", lb0, "r_inf=", r0_inf, "|", lb1, "r_inf=", r1_inf)

    # 2. Macro e in [7/16, 2] (n=16, sat_lo=25, zstep=2, 4 branches)
    expected_e716 = [F(961933, 960000), F(32551773, 32000000), F(13020709, 12800000), F(3714347, 3600000)]
    seen_e716 = set()
    rads_e716 = []
    for (de, fl, w), exp in zip(data["e716"], expected_e716):
        de_t = [tuple(x) for x in de]; fl_t = [tuple(x) for x in fl]
        seen_e716.add((tuple(de_t), tuple(fl_t)))
        lb, ca, _ = verify_oracle_poly(*build_q6_macro_static(16, 25, de_t, fl_t, zstep=2), w, 12, 96, 72)
        check(lb == exp and lb > 1 and sum(ca) > 0, ("E716 mismatch", lb, exp))
        rads_e716.append((lb - 1) / sum(ca))
    check(seen_e716 == {
        (((1, 8, 10), (5, 8, 10)), ()),
        (((1, 8, 10),), ((5, 8, 10),)),
        (((5, 8, 10),), ((1, 8, 10),)),
        ((), ((1, 8, 10), (5, 8, 10))),
    }, "E716 4-branch cover")
    check(rads_e716[0] == F(48325, 71173004) and min(rads_e716) == rads_e716[0], "E716 min radius")
    check(rads_e716[1] == F(1655319, 297161072) and rads_e716[2] == F(1103545, 198107392) and rads_e716[3] == F(571735, 58783431), "E716 branch radii")

    # 3. Macro e in [1/2, 2] (n=8, sat_lo=12, zstep=1, 4 branches)
    expected_e12 = [F(146191997, 144000000), F(148033687, 144000000), F(14803369, 14400000), F(1168931, 1125000)]
    seen_e12 = set()
    rads_e12 = []
    for (de, fl, w), exp in zip(data["e12"], expected_e12):
        de_t = [tuple(x) for x in de]; fl_t = [tuple(x) for x in fl]
        seen_e12.add((tuple(de_t), tuple(fl_t)))
        lb, ca, _ = verify_oracle_poly(*build_q6_macro_static(8, 12, de_t, fl_t, zstep=1), w, 12, 48, 72)
        check(lb == exp and lb > 1 and sum(ca) > 0, ("E12 mismatch", lb, exp))
        rads_e12.append((lb - 1) / sum(ca))
    check(seen_e12 == {
        (((1, 4, 5), (5, 4, 5)), ()),
        (((1, 4, 5),), ((5, 4, 5),)),
        (((5, 4, 5),), ((1, 4, 5),)),
        ((), ((1, 4, 5), (5, 4, 5))),
    }, "E12 4-branch cover")
    check(rads_e12[0] == F(2191997, 185650776) and min(rads_e12) == rads_e12[0], "E12 min radius")
    check(rads_e12[1] == F(4033687, 202655856) and rads_e12[2] == F(2016845, 101327928) and rads_e12[3] == F(702896, 29796717), "E12 branch radii")

    # 4. Zero-star e in [1/2, 2]: ALL 15 four-fiber a_i >= 1/4 AND ALL 15 two-fiber a_i >= 1/2
    check(len(data["zero4"]) == 15 and {tuple(c) for c, _ in data["zero4"]} == set(combinations(range(6), 4)), "zero4 cover")
    z4_vals = []
    for comb, w in data["zero4"]:
        fa = [2 if i in comb else 0 for i in range(6)]
        lb, _, _ = verify_oracle_poly(*build_q6_macro_static(8, 12, full_a=fa, zstep=1), w, 12, 48, 72)
        check(lb > 1, ("zero4 fail", comb, lb))
        z4_vals.append(lb)
    check(min(z4_vals) == F(142309, 140625), "zero4 min")

    check(len(data["zero2"]) == 15 and {tuple(c) for c, _ in data["zero2"]} == set(combinations(range(6), 2)), "zero2 cover")
    z2_vals = []
    for comb, w in data["zero2"]:
        fa = [4 if i in comb else 0 for i in range(6)]
        lb, _, _ = verify_oracle_poly(*build_q6_macro_static(8, 12, full_a=fa, zstep=1), w, 12, 48, 72)
        check(lb > 1, ("zero2 fail", comb, lb))
        z2_vals.append(lb)
    check(min(z2_vals) == F(146212417, 144000000), "zero2 min")
    print("THM_W25B_Q6_MACRO_CONTINUOUS_E OK: E716 min=", expected_e716[0], "r=", rads_e716[0],
          "| E12 min=", expected_e12[0], "r=", rads_e12[0],
          "| ZERO4 min=", min(z4_vals), "| ZERO2 min=", min(z2_vals))

    # 5. Verbatim Z_2 x Z_3 lift barrier
    verify_z2z3_barrier()
    print("BARRIER_W25B_Z2Z3_VERBATIM_LIFT OK: Q=12 (1/2 loss), Q=18 (1/3 loss, 3x charge), non-const a(g)")

if __name__ == "__main__":
    main()
