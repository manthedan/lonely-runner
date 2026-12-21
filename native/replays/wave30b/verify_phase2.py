"""Wave 30B Phase 2 exact verifier: THM_UNIT_PRESSURE/THM_THIRD_PAYMENT + r>1/2 closure + [5/3,2) duals.

Pure int / Fraction arithmetic ONLY — zero binary floats, zero assert statements (-O safe).
"""
from collections import Counter
from fractions import Fraction as F

from base_native import oracle
import certs_w30b_p2
from verify import M_BINS, N_COLS, SCALE, build_cert_row, check, make_cost


def prod_r(primes):
    out = F(1)
    for p in primes:
        check(p >= 3 and p % 2 == 1, "odd prime")
        out *= F(p - 1, p)
    return out


def verify_r_gt_half_closure():
    """Verify exact algebra for THM_W30B_R_GT_HALF_CLOSURE (2 < C <= 9/4)."""
    # 1. Left width (3-C)/3 >= C-2 <=> C <= 9/4 (equality at C=9/4, where both equal 1/4).
    for C in (F(201, 100), F(33, 16), F(17, 8), F(9, 4)):
        a0 = (3 - C) / 3
        bmax = C - 2
        check(a0 >= bmax and a0 >= F(1, 4) and bmax <= F(1, 4), "left width dominates right width")
        check((2 - bmax) >= (2 - a0) and (2 - a0) <= F(7, 4), "strip containment in [2-a0, 2)")
    # At C=9/4, THM_THIRD_PAYMENT pushes left width past 1/3 (strictly beyond 1/4).
    check(F(5, 3) < F(7, 4) and F(1, 3) > F(1, 4), "third payment strict margin")
    # 2. At A = min(a_full, b) / b = 1, THM_W28B_NEXT_INTERVAL Step 5 gives r*(3+A) <= 2 <=> r <= 1/2.
    check(F(1, 6) + F(1, 2) * F(1, 6) == (1 - F(1, 2)) / 2, "r=1/2 exact boundary of (R) at A=1")
    # 3. Verify exact index containment at maximal b=1/4, A=1, T=2:
    #    q_R in [2+1/4, 2+1/4+eps), v <= bn=1/4 => q_R-v in [2, 9/4+eps);
    #    h in (bn/2, bn) = (1/8, 1/4) => 2h in (1/4, 1/2) => q_R-2h in (7/4, 2+eps),
    #    2D = 1/2 < q_R/2 = 9/8, and h < 1/4 < 3/8 (low doubling test range).
    b, T = F(1, 4), 2
    check(2 * b < (2 + b) / 2 and b < F(3, 8), "A=1 b=1/4 index ranges")
    check(2 + b - T * b == F(7, 4) and F(5, 3) < F(7, 4), "q_R - 2h inside [5/3, 2)")
    # 4. Exact prime-set classifications vs r = 1/2 (and vs Wave 28B's r = 20/33).
    closed = [
        ([3], F(2, 3)),
        ([3, 5], F(8, 15)),
        ([3, 7], F(4, 7)),
        ([3, 11], F(20, 33)),
        ([3, 5, 17], F(128, 255)),
        ([3, 7, 11], F(40, 77)),
        ([3, 7, 13], F(48, 91)),
        ([3, 11, 7], F(40, 77)),
        ([5, 7, 11, 13, 17, 19], F(165888, 323323)),
    ]
    for ps, expected in closed:
        r = prod_r(ps)
        check(r == expected and r > F(1, 2), f"closed set {ps}: {r}")
    open_sets = [
        ([3, 5, 7], F(16, 35)),
        ([3, 5, 11], F(16, 33)),
        ([3, 5, 13], F(32, 65)),
        ([5, 7, 11, 13, 17, 19, 23], F(331776, 676039)),
    ]
    for ps, expected in open_sets:
        r = prod_r(ps)
        check(r == expected and r < F(1, 2), f"open set {ps}: {r}")
    # Also check exact parity impossibility: prod_{p in S}(p-1)/p = 1/2 is impossible for finite odd S
    # because 2 * prod(p-1) is even while prod(p) is odd.
    for ps, _ in closed + open_sets:
        r = prod_r(ps)
        check(r != F(1, 2), "r != 1/2")
    print("r>1/2 closure algebra and prime-set classifications OK")


def verify_interval_cert(name, text, b0, b1, inv_p, expected_mass):
    """Exact oracle.verify_lp_dual_exact check for f = 1_{gcd(r,3p)=1} on odd [b0/24, b1/24)."""
    check(0 <= b0 < b1 <= M_BINS, "bin range")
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

    nonu_pens = []
    for c in range(N_COLS):
        v = c % M_BINS
        mk = c // M_BINS
        in_strip = (b0 <= v < b1)
        is_lb1 = (mk == 0 and in_strip)
        is_ub0 = (mk in (1, 2, 3) and in_strip)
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
    sum_pen = sum((p for _, p in nonu_pens), F(0)) / 24
    max_norm_pen = max((p / cost[c] for c, p in nonu_pens if cost[c] > 0), default=F(0))
    max_f_lb = (lower - 1) / sum_pen if sum_pen > 0 else None
    int_lb = (lower - 1) / max_norm_pen if max_norm_pen > 0 else None
    print(f"{name:16s}: counts={dict(counts)} | mass={lower} ({lower - 1} > 0) | "
          f"max_f_nonU>={max_f_lb} | int_nonU>={int_lb}")
    return lower, max_f_lb, int_lb


def main():
    verify_r_gt_half_closure()
    # [5/3, 2) = bins 40..47 (b=0, zero right-of-2 strip!)
    verify_interval_cert("CERT_LEFT35_B0", certs_w30b_p2.CERT_LEFT35_B0, 40, 48, F(1, 5), F(61164653939, 60480000000))
    verify_interval_cert("CERT_LEFT37_B0", certs_w30b_p2.CERT_LEFT37_B0, 40, 48, F(1, 7), F(294487663, 288000000))
    # [5/3, 2+1/24) = bins 40..48
    verify_interval_cert("CERT_L35_P1",    certs_w30b_p2.CERT_L35_P1,    40, 49, F(1, 5), F(37533781961, 36960000000))
    print("ALL WAVE 30B PHASE 2 EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
