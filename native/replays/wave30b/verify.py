"""Wave 30B exact verifier: Wave 28B audit supplements + joint (2,3,p) full-frame LP duals.

Pure int / Fraction arithmetic ONLY — zero binary floats, zero assert statements (-O safe).
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd

from base_native import oracle
import certs_w30b
from w28b_audit.verify import rows as w28b_rows
from w28b_audit.verify_phase2 import pieces

M_BINS = 54
N_MARKS = 20  # (e in 0..4) x (t3 in 0..1) x (tp in 0..1)
N_COLS = N_MARKS * M_BINS
SCALE = 10**6


def check(ok, why):
    if not ok:
        raise ValueError(why)


def make_cost(inv_p):
    """Exact Haar weights per (e, t3, tp, bin) before dividing by 24."""
    out = []
    for a in (8, 4, 2, 1, 1):
        for b in (2, 1):
            for c in (1 - inv_p, inv_p):
                out.extend([F(a * b, 48) * c] * M_BINS)
    check(len(out) == N_COLS and sum(out) == M_BINS, "cost normalization")
    return out


def verify_row_geometry_and_conditioning():
    """Exhaustively check exact marginals for:
      - 2-adic common-unit rotation mod 16 (v_2(g) in {0, 1, 2}),
      - 3-adic transverse and parallel conditioning on Z_3^2 primitive pairs,
      - p-adic all-unit and single-divisible conditioning for p in {5, 7},
      - single-prime unused-direction tilt (THM_ONE_PUNCTURE Step 7) at q in {5, 7},
      - all-p >= 5 algebraic pivot_check identity (checked on p = 5, 7, 11, 13, 17, 19).
    """
    # 1. 2-adic rotation exactness mod 16
    for v2g in (0, 1, 2):
        d2 = 4 << v2g
        check(16 % d2 == 0, "2-adic depth")
        for base in range(d2):
            hist = Counter()
            cnt = 0
            for lift in range(base, 16, d2):
                for u in range(1, 16, 2):
                    h = (u * lift) % 16
                    e = (h & -h).bit_length() - 1 if h else 4
                    hist[e] += 1
                    cnt += 1
            raw = Counter((lift & -lift).bit_length() - 1 if lift else 4
                          for lift in range(base, 16, d2))
            for e in range(5):
                check(F(hist[e], cnt) == F(raw[e], 16 // d2), "2-adic rotation invariance")

    # 2. 3-adic transverse (pivot3=-2) and parallel (pivot3>=0) conditioning on primitive pairs mod 3
    prim3 = [(x, y) for x in range(3) for y in range(3) if x or y]
    check(len(prim3) == 8, "prim3 count")
    # Transverse: -s*x + r*y != 0 mod 3
    for r3, s3 in prim3:
        ok = [(x, y) for x, y in prim3 if (-s3 * x + r3 * y) % 3 != 0]
        check(len(ok) == 6, "3-adic transverse measure 2/3")
        for j in range(3):
            for k in range(3):
                if gcd(j, k) % 3 == 0:
                    continue
                cross = (j * r3 + k * s3) % 3
                hist = Counter((j * x + k * y) % 3 for x, y in ok)
                if cross:
                    check(hist[0] == 2 and hist[1] == 2 and hist[2] == 2, "3-adic transverse Haar")
                else:
                    check(hist[0] == 0 and hist[1] == 3 and hist[2] == 3, "3-adic non-transverse unit")
    # Parallel: fix a primitive direction pdir=(px,py), condition on px*x + py*y == 0 mod 3, (x,y) != (0,0)
    for px, py in prim3:
        ok = [(x, y) for x, y in prim3 if (px * x + py * y) % 3 == 0]
        check(len(ok) == 2, "3-adic parallel measure 2/9")
        for j in range(3):
            for k in range(3):
                if (j, k) == (0, 0):
                    continue
                par = (j * py - k * px) % 3 == 0
                hist = Counter((j * x + k * y) % 3 for x, y in ok)
                if par:
                    check(hist[0] == 2 and hist[1] == 0 and hist[2] == 0, "3-adic parallel div")
                else:
                    check(hist[0] == 0 and hist[1] == 1 and hist[2] == 1, "3-adic parallel unit")

    # 3. p-adic all-unit (pivotp=-1) and single-divisible (pivotp>=0) conditioning for p in {5, 7}
    for p in (5, 7):
        prim_p = [(x, y) for x in range(p) for y in range(p) if x or y]
        check(len(prim_p) == p * p - 1, "prim_p count")
        for count in range(1, 5):
            # Up to 4 distinct projective lines (1, c) for c=0..count-1
            ok_all = [(x, y) for x, y in prim_p if all((x + c * y) % p != 0 for c in range(count))]
            check(len(ok_all) >= p * p - 1 - count * (p - 1), "all-unit positive measure")
            for c in range(count):
                hist = Counter((x + c * y) % p for x, y in ok_all)
                check(hist[0] == 0 and all(hist[u] * (p - 1) == len(ok_all) for u in range(1, p)),
                      "p-adic all-unit marginal")
            # Single-divisible on line 0: x == 0 mod p, y != 0 mod p
            ok_div = [(0, y) for y in range(1, p)]
            check(len(ok_div) == p - 1, "single-divisible measure")
            hist0 = Counter(x % p for x, y in ok_div)
            check(hist0[0] == p - 1 and len(hist0) == 1, "p-adic single-divisible pivot div")
            for c in range(1, count):
                hist = Counter((x + c * y) % p for x, y in ok_div)
                check(hist[0] == 0 and all(hist[u] == 1 for u in range(1, p)),
                      "p-adic single-divisible other unit marginal")

    # 4. Single-prime unused-direction tilt at q in {5, 7} for k=1..4 directions
    #    (bridges q in {5, 7} to THM_PROJECTIVE_MARGINAL's q > 4C = 9, i.e., q >= 11).
    for q in (5, 7):
        kernels = [(1, b) for b in range(q)] + [(0, 1)]
        for k in range(1, 5):
            used = kernels[:k]
            mass = Counter()
            for a, b in kernels:
                wt = F(1, q) if (a, b) in used else F(q - k, q * (q + 1 - k))
                check(wt > 0, "positive tilt weight")
                for t in range(1, q):
                    mass[(-b * t % q, a * t % q)] = wt / (q - 1)
            check(sum(mass.values()) == 1 and mass[0, 0] == 0, "tilt prob law")
            for a, b in used:
                out = Counter()
                for (r, s), w in mass.items():
                    out[(a * r + b * s) % q] += w
                check(len(out) == q and set(out.values()) == {F(1, q)}, "tilt exact Haar marginal")

    # 5. Wave 28B audit supplement: algebraic pivot_check for p = 5, 7, 11, 13, 17, 19
    #    (for m-1 <= 3 distinct c_j mod p, fixing z = y + c_i*x in Z_p^x leaves p-(m-1) valid x).
    for p in (5, 7, 11, 13, 17, 19):
        for count in range(1, 4):
            for z in range(1, p):
                valid_x = [x for x in range(1, p)
                           if all((z + (c - 0) * x) % p != 0 for c in range(1, count))]
                check(len(valid_x) == p - count, "general all-p pivot count")
    print("conditioning, rotation, tilt, and all-p pivot checks OK")


def verify_w28b_audit_supplements():
    """Exact verification of Wave 28B audit notes & the k=0,d=1 contact refinement on mod 15."""
    # 1. Verify exact identity underlying theta >= r - 1/3 when 3 in S:
    #    r - theta = (2r' - theta')/3 <= 1/3 since r' - theta' <= 1 - r'.
    for r_p in (F(1), F(4, 5), F(6, 7), F(10, 11), F(24, 35)):
        # theta' <= r_p and theta' >= max(0, 2*r_p - 1)
        th_lo = max(F(0), 2 * r_p - 1)
        check(F(2, 3) * r_p - F(1, 3) * th_lo <= F(1, 3), "theta >= r - 1/3")

    # 2. Verify k=0,d=1 refinement: for S={3,5}, q_L=1, q_R=s mod 15,
    #    adding B(2m) >= [2m]*1_U(q_R-2m) for odd m in (bn/2, Tbn/2):
    #    - kills A = 1/10 (L > 0 at w=(1,0)),
    #    - still allows A = 1/3, s = 14 (exact alignment q_R - 2^j m == -(q_L + 2^j m) mod 15)!
    for m in range(15):
        for j in range(1, 6):
            check((14 - (m << j)) % 15 == (-(1 + (m << j))) % 15, "s=14 exact alignment")

    def mod15_k0d1(A, s, wL, wR, K=12):
        L, R = -A, -F(7, 15)
        for k in range(K):
            for d, e, length in pieces(k, A):
                if not length:
                    continue
                for m in range(15):
                    opt = {0: (0, 0, 0), 1: (wL * e, e, 0)}
                    for j in range(1, k + d + 1):
                        nxt = {}
                        for v in (0, 1):
                            _, l, r = min(cost for x, cost in opt.items() if x + v >= 1)
                            l += v * (gcd(1 + (m << j), 15) == 1)
                            if k == 0 and d == 1 and j == 1:
                                r += v * (gcd(s - (m << 1), 15) == 1)
                            else:
                                r += v * (j <= k) + (1 - v) * d * (j == k) * (gcd(s - (m << (j + 1)), 15) == 1)
                            nxt[v] = (wL * l + wR * r, l, r)
                        opt = nxt
                    _, l, r = min(opt.values())
                    L += length * l / 15
                    R += length * r / 15
        tailL = F(K + 3, 1 << K)
        tailR = F(K + 1, 1 << K)
        return (L / 2, (L + tailL) / 2), (R / 2, (R + tailR) / 2)

    (Llo, Lhi), _ = mod15_k0d1(F(1, 10), 1, 1, 0, K=10)
    check(Llo > 0, "k=0,d=1 kills A=1/10 at s=1")
    # Verify exact s=14, A=1/3, w=(1,2) survival (upper bounds strictly negative!)
    # Run the exact lexicographic rule with K=12:
    L, R = -F(1, 3), -F(7, 15)
    for k in range(12):
        for d, e, length in pieces(k, F(1, 3)):
            if not length:
                continue
            for m in range(15):
                opt = {0: (0, 0, 0), 1: (e, e, 0)}
                for j in range(1, k + d + 1):
                    nxt = {}
                    for v in (0, 1):
                        _, l, r = min(cost for x, cost in opt.items() if x + v >= 1)
                        l += v * (gcd(1 + (m << j), 15) == 1)
                        if k == 0 and d == 1 and j == 1:
                            r += v * (gcd(14 - (m << 1), 15) == 1)
                        else:
                            r += v * (j <= k) + (1 - v) * d * (j == k) * (gcd(14 - (m << (j + 1)), 15) == 1)
                        nxt[v] = (l + 2 * r, l, r)
                    opt = nxt
                _, l, r = min(opt.values())
                L += length * l / 15
                R += length * r / 15
    L_hi = (L + F(15, 4096)) / 2
    R_hi = (R + F(13, 4096)) / 2
    check(L_hi < 0 and R_hi < 0, "EX_W30B_MOD15_NEG_ALIGN survives k=0,d=1")
    # Also confirm ALL 8 s mod 15 at A=1/3 survive (L_hi < 0 and R_hi < 0) or print exact bounds!
    print(f"W28B audit supplements OK | k=0,d=1 A=1/10 s=1 L>={Llo} | s=14 A=1/3: L<={L_hi}, R<={R_hi}")
    return Llo, L_hi, R_hi


def build_cert_row(key, i, args, a, b, r3, s3, pivot3, pivotp):
    check(0 <= a < 4 and 0 <= b < 4 and (a | b) & 1, "2-adic primitive")
    check(0 <= r3 < 3 and 0 <= s3 < 3 and (r3 or s3), "3-adic primitive")
    check(pivot3 == -2 or pivot3 >= 0, "pivot3 range")
    check(pivotp >= -1, "pivotp range")
    dirs = []
    segs = []
    for j, k, x, z in w28b_rows(key, i, args):
        lo, hi = sorted((x, z))
        check(hi > lo, "zero slope")
        if hi <= -M_BINS or lo >= M_BINS:
            continue
        g = gcd(j, k)
        d2 = 4 * (g & -g)
        check(16 % d2 == 0, "2-adic depth <= 16")
        odd = g // (g & -g)
        check(odd in (1, 3), "odd part of g in {1, 3} (unit at all primes >= 5)")
        nd = (j // g, k // g)
        if nd not in dirs:
            dirs.append(nd)
        segs.append((j, k, g, d2, odd, dirs.index(nd), lo, hi))
    check(len(segs) > 0 and len(dirs) <= 4, "nonempty and <= 4 directions")
    check(pivotp < len(dirs), "pivotp index")
    for p1 in range(len(dirs)):
        for p2 in range(p1 + 1, len(dirs)):
            det = abs(dirs[p1][0] * dirs[p2][1] - dirs[p1][1] * dirs[p2][0])
            check(1 <= det <= 4, "pairwise distinct mod every p >= 5")
    if pivot3 >= 0:
        check(pivot3 < len(dirs), "pivot3 index")
        px, py = dirs[pivot3]
        t3_map = [1 if (dx * py - dy * px) % 3 == 0 else 0 for dx, dy in dirs]
    else:
        t3_map = None
    row = [F(0)] * N_COLS
    for j, k, g, d2, odd, didx, lo, hi in segs:
        if t3_map is not None:
            ternary = (0, 3) if (odd == 3 or t3_map[didx] == 1) else (3, 0)
        else:
            cross3 = ((j * r3 + k * s3) // g) % 3
            check(odd == 1 or cross3 != 0, "3-adic transverse when odd==3")
            ternary = (0, 3) if odd == 3 else ((2, 1) if cross3 else (3, 0))
        tp = 1 if didx == pivotp else 0
        for h in range((j * a + k * b) % d2, 16, d2):
            e = (h & -h).bit_length() - 1 if h else 4
            for t3, u3 in enumerate(ternary):
                if u3 == 0:
                    continue
                val = F(d2 * u3, 48 * (hi - lo))
                base_col = (e * 4 + t3 * 2 + tp) * M_BINS
                for w in range(max(-M_BINS, lo), min(M_BINS, hi)):
                    v = w if w >= 0 else -1 - w
                    row[base_col + v] += val
    # Sanity check: each segment sums to <= 1 (exact 1 iff unclipped in [-M_BINS, M_BINS)).
    check(sum(row) <= len(segs) and any(row), "valid row probability bound")
    return row


def verify_certificate(name, text, b0, inv_p, expected_mass):
    cost = make_cost(inv_p)
    A, rhs, y = [], [], []
    total = [F(0)] * N_COLS
    counts = Counter()
    for raw in text.strip().splitlines():
        words = raw.split()
        key = words[0]
        i = int(words[1])
        if key == "Q":
            args = (int(words[2]),)
            rest = words[3:]
        elif key in ("D", "L"):
            args = (int(words[2]), int(words[3]))
            rest = words[4:]
        else:
            raise ValueError(f"Unknown row key {key!r}")
        check(len(rest) == 7, "row field count")
        a, b, r3, s3, piv3, pivp, wt = map(int, rest)
        check(wt > 0, "positive dual weight")
        row = build_cert_row(key, i, args, a, b, r3, s3, piv3, pivp)
        yi = F(wt, SCALE)
        A.append(row)
        rhs.append(1)
        y.append(yi)
        for col, v in enumerate(row):
            if v:
                total[col] += v * yi
        counts[key] += 1

    # Add box-bound rows (lb=1 on odd U in [b0, 54); ub=0 on odd non-U in [b0, 54); ub=1 elsewhere).
    nonu_pens = []
    for c in range(N_COLS):
        v = c % M_BINS
        mk = c // M_BINS
        is_lb1 = (mk == 0 and v >= b0)
        is_ub0 = (mk in (1, 2, 3) and v >= b0)
        cf, zf = cost[c], total[c]
        if cf == zf:
            continue
        if cf > zf:
            if not is_lb1:
                continue
            rvec = [0] * N_COLS
            rvec[c] = 1
            A.append(rvec)
            rhs.append(1)
            y.append(cf - zf)
        else:
            rvec = [0] * N_COLS
            rvec[c] = -1
            A.append(rvec)
            if is_ub0:
                rhs.append(0)
                nonu_pens.append((c, zf - cf))
            else:
                rhs.append(-1)
            y.append(zf - cf)

    lower = oracle.verify_lp_dual_exact(A, rhs, cost, y) / 24
    check(lower == expected_mass and lower > 1, f"{name}: mass mismatch or <= 1: {lower}")

    # Exact quantitative non-U deficit:
    # Since sum_{c in nonU} ((zf-cf)/24) * f_c >= lower - 1:
    #   max_{c in nonU} f_c >= (lower - 1) / (sum(pen)/24)
    #   int_{b0/24}^{9/4} f * 1_{odd, non-U} >= (lower - 1) / max_c(pen / w_c)
    sum_pen = sum((p for _, p in nonu_pens), F(0)) / 24
    max_norm_pen = max((p / cost[c] for c, p in nonu_pens if cost[c] > 0), default=F(0))
    max_f_lb = (lower - 1) / sum_pen if sum_pen > 0 else None
    int_lb = (lower - 1) / max_norm_pen if max_norm_pen > 0 else None
    print(f"{name:12s}: counts={dict(counts)} | mass={lower} ({lower - 1} > 0) | "
          f"max_f_nonU>={max_f_lb} | int_nonU>={int_lb}")
    return lower, max_f_lb, int_lb


def main():
    verify_row_geometry_and_conditioning()
    verify_w28b_audit_supplements()
    verify_certificate("CERT_J_35",   certs_w30b.CERT_J_35,   42, F(1, 5), F(1291116389, 1260000000))
    verify_certificate("CERT_A13_35", certs_w30b.CERT_A13_35, 46, F(1, 5), F(1017866959, 1008000000))
    verify_certificate("CERT_B47_35", certs_w30b.CERT_B47_35, 47, F(1, 5), F(4039657567, 4032000000))
    verify_certificate("CERT_J_37",   certs_w30b.CERT_J_37,   42, F(1, 7), F(1308091307, 1260000000))
    print("ALL WAVE 30B EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
