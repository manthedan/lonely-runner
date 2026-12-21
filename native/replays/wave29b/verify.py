#!/usr/bin/env python3
"""Exact int/Fraction verification suite for Wave 29B (non-product Cohn-Elkies on v^perp).

Strict Protocol v2.0 rules:
- Pure int / Fraction arithmetic ONLY (0 binary floats, 0 numpy, 0 math.sqrt/sin).
- Explicit ValueError checks (-OB safe; zero assert statements).
- Imports base_native/oracle.py read-only.
"""
from collections import defaultdict
from fractions import Fraction
from math import comb, factorial, gcd
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "base_native"))
import oracle  # noqa: E402


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def primitive(V):
    g = 0
    for x in V:
        g = gcd(g, x)
    return tuple(sorted(x // g for x in V))


def r_in_K_sq(v):
    """Exact squared Euclidean inradius of zonotope K_v = pi_{v^perp}([-1/2, 1/2]^k)."""
    k = len(v)
    best = None
    for i in range(k):
        for j in range(i + 1, k):
            val = Fraction((v[i] + v[j]) ** 2, 4 * (v[i] ** 2 + v[j] ** 2))
            if best is None or val < best:
                best = val
    return best


def r_in_S_sq(v):
    """Exact squared Euclidean inradius of slice S_v = [-1/2, 1/2]^k cap v^perp."""
    sv2 = sum(x * x for x in v)
    vmin = min(v)
    return Fraction(sv2, 4 * (sv2 - vmin * vmin))


def min_l2_odd_coset_sq(v):
    """Exact rational lambda_1(L_1 \\ L_0, B_2)^2 = min_{t in [0,1]} sum_i (1/2 - ||v_i t||)^2."""
    bps = {Fraction(0), Fraction(1)}
    for vi in v:
        for j in range(1, vi):
            bps.add(Fraction(j, vi))
    bps = sorted(bps)
    sv2 = sum(vi * vi for vi in v)
    best = None
    best_t = None
    for idx in range(len(bps) - 1):
        L, R = bps[idx], bps[idx + 1]
        mid = (L + R) / 2
        bs = [int(vi * mid) for vi in v]
        t_opt = Fraction(sum(vi * (2 * b + 1) for vi, b in zip(v, bs)), 2 * sv2)
        cands = [L, R]
        if L <= t_opt <= R:
            cands.append(t_opt)
        for t in cands:
            val = sum((Fraction(1, 2) - oracle.dist_to_int(vi * t)) ** 2 for vi in v)
            if best is None or val < best:
                best = val
                best_t = t
    return best, best_t


def kv_norm_of_half_shift(v, b):
    """Exact ||pi_{v^perp}(b + (1/2)*1)||_{K_v} = max_{i<j} 2|(b_i+1/2)v_j - (b_j+1/2)v_i|/(v_i+v_j)."""
    k = len(v)
    best = Fraction(0)
    for i in range(k):
        for j in range(i + 1, k):
            num = abs((2 * b[i] + 1) * v[j] - (2 * b[j] + 1) * v[i])
            val = Fraction(num, v[i] + v[j])
            if val > best:
                best = val
    return best


def verify_normalization_and_witnesses():
    """Step 1: Verify exact normalization lambda_1(L_1 \\ L_0, K_v) = 1 - 2 L(v) & r_in(S_v) <= r_in(K_v)."""
    V14 = [10, 24, 27, 38, 44, 46, 49, 53, 58, 60, 66, 74, 78, 79]
    cases = [
        ("[2]", [1, 2], Fraction(1, 3)),
        ("[3]", [1, 2, 3], Fraction(1, 4)),
        ("[4]", [1, 2, 3, 4], Fraction(1, 5)),
        ("{1,3,4,7}", [1, 3, 4, 7], Fraction(1, 5)),
        ("EX_TWOGRID_ZERO", oracle.TWO_GRID_ZERO, Fraction(1, 4)),
        ("V_3={1,7,18}", [1, 7, 18], Fraction(7, 19)),
        ("EX_W12B_SUMFREE_14", V14, Fraction(17, 132)),
        ("E12A_CAP", oracle.E12A_CAP, Fraction(1, 12)),
        ("W32_OUTLIER", oracle.W32_OUTLIER, Fraction(3, 91)),
    ]
    for name, V, expected_L in cases:
        L, tL = oracle.exact_L(V)
        require(L == expected_L, f"{name}: expected L={expected_L}, got {L}")
        v = primitive(V)
        # Check mixed parity (at least one even and one odd entry)
        parities = {x % 2 for x in v}
        require(parities == {0, 1}, f"{name}: expected mixed parity")
        # Witness b_i = floor(v_i * tL) attains ||pi(b + 1/2)||_{K_v} = 1 - 2L
        b = [int(vi * tL) for vi in v]
        knorm = kv_norm_of_half_shift(v, b)
        require(knorm == 1 - 2 * L, f"{name}: knorm={knorm} != 1-2L={1 - 2 * L}")
        # Verify inradius inequalities: 1/4 < r_in(S_v)^2 <= r_in(K_v)^2 < 1/2
        rs2 = r_in_S_sq(v)
        rk2 = r_in_K_sq(v)
        require(Fraction(1, 4) < rs2 <= rk2 < Fraction(1, 2),
                f"{name}: bad inradii rs2={rs2}, rk2={rk2}")
        # Verify exact L1/L2 radial check
        l2sq, tl2 = min_l2_odd_coset_sq(v)
        # Check that l2sq / rk2 is strictly greater than (1 - 2L)^2 for all k >= 3
        if len(v) == 2:
            require(l2sq / rk2 == (1 - 2 * L) ** 2, f"{name}: k=2 radial should be exact")
        else:
            require(l2sq / rk2 > (1 - 2 * L) ** 2,
                    f"{name}: expected radial strictly below exact L")
        if name in ("EX_W12B_SUMFREE_14", "E12A_CAP", "W32_OUTLIER"):
            require(l2sq > rk2, f"{name}: expected radial@0 False (l2sq={l2sq} <= rk2={rk2})")
        if name == "{1,3,4,7}":
            # Check delta_rad < 1/5 = 1/(k+1)
            require(l2sq / rk2 == Fraction(17, 32), f"1347 ratio={l2sq / rk2}")
            require(Fraction(17, 32) > Fraction(3, 5) ** 2, "1347 should miss 1/5")
        if name == "EX_TWOGRID_ZERO":
            require(l2sq / rk2 == Fraction(35, 104), f"twogrid ratio={l2sq / rk2}")
            require(Fraction(3, 5) ** 2 > Fraction(35, 104) > Fraction(1, 2) ** 2,
                    "twogrid radial should lie in (1/5, 1/4)")
        if name == "V_3={1,7,18}":
            require(l2sq == Fraction(15, 748), f"V_3 l2sq={l2sq}")
            require(l2sq / rk2 < Fraction(1, 2) ** 2, "V_3 radial should beat 1/4")
    return len(cases)


def verify_radial_kill_consec():
    """Step 2: Exact radial kill on [k] for k=2..21 plus analytic tail k>=22."""
    for k in range(2, 22):
        v = tuple(range(1, k + 1))
        l2sq, tl2 = min_l2_odd_coset_sq(v)
        expected_l2 = Fraction(k * (k - 1), 8 * (2 * k + 1))
        expected_t = Fraction(3, 2 * (2 * k + 1))
        require(l2sq == expected_l2, f"[{k}]: l2sq={l2sq} != {expected_l2}")
        require(tl2 == expected_t, f"[{k}]: tl2={tl2} != {expected_t}")
        rk2 = r_in_K_sq(v)
        rs2 = r_in_S_sq(v)
        require(rk2 == Fraction((k + 1) ** 2, 4 * (k * k + 1)), f"[{k}]: rk2 mismatch")
        if k == 2:
            require(l2sq / rk2 == Fraction(1, 9), "[2] ratio")
        elif k in (3, 4, 5, 6):
            # Strictly fails delta = 1/(k+1), i.e., l2sq/rk2 > ((k-1)/(k+1))^2
            rho_lrc_sq = Fraction(k - 1, k + 1) ** 2
            require(l2sq / rk2 > rho_lrc_sq, f"[{k}]: should miss 1/(k+1)")
            require(l2sq < rk2, f"[{k}]: expected radial@0 True on K_v")
        else:
            # k >= 7: fails even delta = 0 on K_v!
            require(l2sq > rk2, f"[{k}]: expected radial@0 False on K_v")
        if k <= 5:
            require(l2sq < rs2, f"[{k}]: expected radial@0 True on S_v")
        else:
            require(l2sq > rs2, f"[{k}]: expected radial@0 False on S_v")

    # Verify exact decimal-free rational brackets for delta_rad([k]), k=3..6
    # (1 - 2*a)^2 > l2sq/rk2 > (1 - 2*b)^2 => a < delta_rad < b
    brackets = [
        (3, Fraction(241, 1000), Fraction(242, 1000)),
        (4, Fraction(163, 1000), Fraction(164, 1000)),
        (5, Fraction(94, 1000), Fraction(95, 1000)),
        (6, Fraction(33, 1000), Fraction(34, 1000)),
    ]
    for k, lo, hi in brackets:
        ratio = Fraction(k * (k - 1) * (k * k + 1), 2 * (k + 1) ** 2 * (2 * k + 1))
        require((1 - 2 * lo) ** 2 > ratio > (1 - 2 * hi) ** 2,
                f"[{k}]: bracket failed for ratio={ratio}")

    # Analytic tail for ALL k >= 22: pi < 22/7 => pi^2 < 10 => (2k-3)/(8 pi^2) > (2k-3)/80 > 1/2
    pi_hi = Fraction(22, 7)
    require(pi_hi * pi_hi < 10, "pi^2 < 10 failed")
    require(Fraction(2 * 22 - 3, 80) > Fraction(1, 2), "k=22 tail failed")
    # Slice tail for ALL k >= 12: r_in(S_[k])^2 <= r_in(S_[6])^2 = 91/360 < (2*12-3)/80
    require(r_in_S_sq(tuple(range(1, 7))) == Fraction(91, 360), "S_[6] inradius")
    require(Fraction(2 * 12 - 3, 80) > Fraction(91, 360), "S_[k] k=12 tail failed")
    # Bounded-eccentricity tail: k0 = 20*kappa^2 + 2 => (2*k0-3)/80 > kappa^2 / 2
    for kappa in range(1, 11):
        k0 = 20 * kappa * kappa + 2
        require(Fraction(2 * k0 - 3, 80) > Fraction(kappa * kappa, 2),
                f"kappa={kappa} tail failed")
    return 20


def verify_tight_frame_and_ellipsoid_vol():
    """Step 3: Exact tight-frame identity on v^perp, trace bound, and volume collapse."""
    V14 = [10, 24, 27, 38, 44, 46, 49, 53, 58, 60, 66, 74, 78, 79]
    for name, V in [("[2]", [1, 2]), ("[3]", [1, 2, 3]), ("[4]", [1, 2, 3, 4]),
                    ("[5]", [1, 2, 3, 4, 5]), ("{1,3,4,7}", [1, 3, 4, 7]),
                    ("EX_TWOGRID_ZERO", oracle.TWO_GRID_ZERO),
                    ("V_3={1,7,18}", [1, 7, 18]), ("SUMFREE_14", V14)]:
        v = primitive(V)
        k = len(v)
        sv1 = sum(v)
        sv2 = sum(x * x for x in v)
        # Check sum_{i<j} ((v_i+v_j)^2 / (4 ||v||_2^2)) m_{ij} m_{ij}^T = I_k - v v^T / ||v||_2^2
        # Equivalently sum_{i<j} (v_j e_i - v_i e_j)(v_j e_i - v_i e_j)^T = ||v||_2^2 I_k - v v^T
        mat = [[0] * k for _ in range(k)]
        for i in range(k):
            for j in range(i + 1, k):
                w = [0] * k
                w[i] = v[j]
                w[j] = -v[i]
                for a in range(k):
                    if w[a] == 0:
                        continue
                    for b in range(k):
                        if w[b] != 0:
                            mat[a][b] += w[a] * w[b]
        for a in range(k):
            for b in range(k):
                target = (sv2 if a == b else 0) - v[a] * v[b]
                require(mat[a][b] == target, f"{name}: tight-frame mismatch at ({a},{b})")
        # Trace bound: sum_{i<j} (v_i+v_j)^2 / (4 ||v||_2^2) = ((k-2)||v||_2^2 + ||v||_1^2)/(4||v||_2^2) <= (k-1)/2
        lhs_sum = Fraction(sum((v[i] + v[j]) ** 2 for i in range(k) for j in range(i + 1, k)), 4 * sv2)
        closed = Fraction((k - 2) * sv2 + sv1 * sv1, 4 * sv2)
        require(lhs_sum == closed <= Fraction(k - 1, 2), f"{name}: trace bound failed")

    # Verify volume ratio upper bound (Vol(B_2^{k-1}(0, 1/sqrt(2))) / Vol(K_[k]))^2 < 10^{-3} at k=12
    # Exact Gamma((k+1)/2): for odd k=2m+1, m!; for even k=2m, Gamma(m+1/2) = (2m)! sqrt(pi) / (4^m m!)
    pi_hi = Fraction(22, 7)
    pi_lo = Fraction(314, 100)
    prev_ub = None
    for k in range(2, 16):
        n = k - 1
        sv1 = k * (k + 1) // 2
        sv2 = k * (k + 1) * (2 * k + 1) // 6
        volK_sq = Fraction(sv1 * sv1, sv2)
        if k % 2 == 1:
            m = (k - 1) // 2
            gam_sq_lo = Fraction(factorial(m) ** 2)
        else:
            m = k // 2
            c = Fraction(factorial(2 * m), (4 ** m) * factorial(m))
            gam_sq_lo = c * c * pi_lo
        volB_sq_hi = (pi_hi / 2) ** n / gam_sq_lo
        ratio_sq_hi = volB_sq_hi / volK_sq
        # Tight trace bound uses avg eigenvalue <= ((k-2)||v||_2^2 + ||v||_1^2)/(4(k-1)||v||_2^2)
        tr_avg = Fraction((k - 2) * sv2 + sv1 * sv1, 4 * n * sv2)
        require(tr_avg <= Fraction(1, 2), f"k={k}: tr_avg={tr_avg}")
        ratio_tight_sq_hi = ratio_sq_hi * ((2 * tr_avg) ** n)
        if k == 12:
            require(ratio_sq_hi < Fraction(1, 5000), f"k=12 ball vol ratio^2={ratio_sq_hi}")
            require(ratio_tight_sq_hi < Fraction(1, 10000), f"k=12 tight vol ratio^2={ratio_tight_sq_hi}")
        if k == 15:
            require(ratio_sq_hi < Fraction(1, 500000), f"k=15 ball vol ratio^2={ratio_sq_hi}")
            require(ratio_tight_sq_hi < Fraction(1, 1000000), f"k=15 tight vol ratio^2={ratio_tight_sq_hi}")
        prev_ub = ratio_tight_sq_hi
    require(prev_ub > 0, "positive vol bound")
    return True


def f_k1_signed_balance_per_coord(V):
    """Exact per-coordinate signed balance of F_{k,1} on Lambda_V cap {-1,0,1}^k \\ {0}."""
    k = len(V)
    h = k // 2
    L = defaultdict(list)
    R = defaultdict(list)

    def enum(idx, end, val, mask, target):
        if idx == end:
            target[val].append(mask)
            return
        vi = V[idx]
        enum(idx + 1, end, val, mask, target)
        enum(idx + 1, end, val + vi, mask | (1 << idx), target)
        enum(idx + 1, end, val - vi, mask | (1 << idx), target)

    enum(0, h, 0, 0, L)
    enum(h, k, 0, 0, R)
    coord_bal = [Fraction(0)] * k
    total_bal = Fraction(0)
    ev = 0
    od = 0
    for val, ms1 in L.items():
        if -val in R:
            for m1 in ms1:
                for m2 in R[-val]:
                    m = m1 | m2
                    if m == 0:
                        continue
                    s = m.bit_count()
                    sign = 1 if s % 2 == 0 else -1
                    w = Fraction(sign, 1 << s)
                    total_bal += s * w
                    for j in range(k):
                        if (m >> j) & 1:
                            coord_bal[j] += w
                    if s % 2 == 0:
                        ev += 1
                    else:
                        od += 1
    require(sum(coord_bal) == total_bal, "coord balance sum mismatch")
    return total_bal, coord_bal, ev, od


def verify_fourier_slice_and_rank2():
    """Step 4: Rank-2 F_{k,1,eps} certificate + exact F_{k,1} signed balances on canonical sets."""
    # Check F_{k,1} algebraic Fourier coefficient formula on k=3,4,5 directly by expanding prod(1 - (z+z^-1)/2)
    for k in (3, 4, 5):
        # dict: tuple m -> Fraction coeff
        poly = {(0,) * k: Fraction(0)}
        for j in range(k):
            term = {(0,) * k: Fraction(1)}
            for i in range(k):
                factor = {(-1,): Fraction(-1, 2), (1,): Fraction(-1, 2)}
                if i != j:
                    factor[(0,)] = Fraction(1)
                new_term = defaultdict(Fraction)
                for m, c in term.items():
                    for d, fc in factor.items():
                        nm = m[:i] + (d[0],) + m[i + 1:]
                        new_term[nm] += c * fc
                term = new_term
            for m, c in term.items():
                poly[m] = poly.get(m, Fraction(0)) + c
        require(poly[(0,) * k] == 0, f"F_{{{k},1}} constant term nonzero")
        for m, c in poly.items():
            s = sum(1 for x in m if x != 0)
            if s == 0:
                continue
            expected = Fraction((-1 if s % 2 else 1) * s, 1 << s)
            require(c == expected, f"F_{{{k},1}} coeff at {m}: {c} != {expected}")

    # Verify rank-2 F_{9,1,1/1000} at k=9, delta=1/10 (beats 1/(k+1)=1/10 strictly!)
    # q(1/10) = 2 sin^2(pi/10) = (3 - sqrt(5))/4 < 24/125 <=> 125*sqrt(5) > 279 <=> 78125 > 77841
    require(125 * 125 * 5 > 279 * 279, "q(1/10) < 24/125 failed")
    q_hi = Fraction(24, 125)
    eps = Fraction(1, 1000)
    lhs = q_hi / ((1 - eps) * q_hi + eps)
    rhs = (1 - eps * eps) * (1 - eps / 2) ** 8
    require(lhs < rhs, f"F_{{9,1,1/1000}} failed: lhs={lhs} >= rhs={rhs}")

    # Exact F_{k,1} signed balances on canonical sets
    V14 = [10, 24, 27, 38, 44, 46, 49, 53, 58, 60, 66, 74, 78, 79]
    expected_bals = [
        ("[3]", [1, 2, 3], Fraction(-3, 4)),
        ("[4]", [1, 2, 3, 4], Fraction(-1, 1)),
        ("[5]", [1, 2, 3, 4, 5], Fraction(-3, 2)),
        ("[6]", [1, 2, 3, 4, 5, 6], Fraction(-23, 16)),
        ("[7]", [1, 2, 3, 4, 5, 6, 7], Fraction(-11, 8)),
        ("[8]", [1, 2, 3, 4, 5, 6, 7, 8], Fraction(-77, 64)),
        ("{1,3,4,7}", [1, 3, 4, 7], Fraction(-3, 2)),
        ("EX_TWOGRID_ZERO", oracle.TWO_GRID_ZERO, Fraction(-3, 4)),
        ("V_3={1,7,18}", [1, 7, 18], Fraction(0, 1)),
        ("EX_W12B_SUMFREE_14", V14, Fraction(-14621, 4096)),
    ]
    for name, V, exp_bal in expected_bals:
        bal, coord_bal, ev, od = f_k1_signed_balance_per_coord(V)
        require(bal == exp_bal, f"{name}: bal={bal} != {exp_bal}")
        if name == "EX_W12B_SUMFREE_14":
            # Verify weighted F_{14,1,alpha} FAILS at delta = 1/15:
            # sin(pi/15) < pi/15 < (22/7)/15 = 22/105 => q(1/15) = 2 sin^2(pi/15) < 2*(22/105)^2 < 9/100
            pi_hi = Fraction(22, 7)
            q15_hi = 2 * (pi_hi / 15) ** 2
            require(q15_hi < Fraction(9, 100), "q(1/15) bound")
            budget = 2 / q15_hi - 1 - 14  # max sum (alpha_j - 1) when min alpha_j = 1
            max_b = max(coord_bal)
            require(max_b == Fraction(601, 4096), f"SUMFREE_14 max_b={max_b}")
            require(bal + budget * max_b < 0, "weighted F_{14,1} should fail at delta=1/15")
            # Positive witness at delta = 1/21 > 1/28 = 1/(2k) with alpha_44 = alpha_46 = 15, others 1
            alpha = [15 if v in (44, 46) else 1 for v in V14]
            wbal = sum(a * b for a, b in zip(alpha, coord_bal))
            require(wbal > 0, f"weighted F_{{14,1}} at alpha=15 should be >0, got {wbal}")
            q21_hi = 2 * (pi_hi / 21) ** 2
            require(sum(alpha) <= 2 / q21_hi - 1, "alpha constraint at delta=1/21 failed")
            require(Fraction(1, 21) > Fraction(1, 28), "1/21 > 1/(2k)")
    return len(expected_bals)


def exact_G3_moments(V, delta):
    """Exact rational integral of G_3(S(t)) = (1-S)(S-3)(S-4)/12 at threshold delta."""
    Vs = sorted(V)
    bps = {Fraction(0), Fraction(1)}
    for vi in Vs:
        for b in range(vi + 1):
            for s in (-1, 1):
                x = Fraction(b, vi) + s * delta / vi
                if 0 < x < 1:
                    bps.add(x)
    bps = sorted(bps)
    m1 = m2 = m3 = Fraction(0)
    p0 = Fraction(0)
    for i in range(len(bps) - 1):
        L, R = bps[i], bps[i + 1]
        w = R - L
        mid = (L + R) / 2
        S = sum(1 for vi in Vs if oracle.dist_to_int(vi * mid) <= delta)
        if S == 0:
            p0 += w
        m1 += w * S
        m2 += w * S * (S - 1)
        m3 += w * S * (S - 1) * (S - 2)
    g3 = Fraction(1) - m1 + Fraction(5, 12) * m2 - Fraction(1, 12) * m3
    # Cross-check by direct evaluation of (1-S)(S-3)(S-4)/12
    g3_direct = Fraction(0)
    for i in range(len(bps) - 1):
        L, R = bps[i], bps[i + 1]
        mid = (L + R) / 2
        S = sum(1 for vi in Vs if oracle.dist_to_int(vi * mid) <= delta)
        g3_direct += (R - L) * Fraction((1 - S) * (S - 3) * (S - 4), 12)
    require(g3 == g3_direct, "G3 moment vs direct mismatch")
    return g3, p0


def verify_order_hierarchy():
    """Step 5: Exact r-wise interaction hierarchy O_{k,r}(delta) for r=1,2,3 + Fejer smoothing."""
    # r = 1: mu_1 (p=1/k) and G_1
    for k in range(2, 21):
        p = Fraction(1, k)
        require(1 == comb(k, 0) * (p ** 0), "r=1 j=0")
        require(1 == comb(k, 1) * p, "r=1 j=1")

    # r = 2: mu_2 (p=1/(k-1), mass k(k-2)/(k-1)^2 on S=1, 1/(k-1)^2 on S=k) and G_2(S)=(1-S)(k-S)/k
    for k in range(3, 21):
        p = Fraction(1, k - 1)
        q1 = Fraction(k * (k - 2), (k - 1) ** 2)
        qk = Fraction(1, (k - 1) ** 2)
        require(q1 >= 0 and qk >= 0 and q1 + qk == 1, f"r=2 dist bad at k={k}")
        for j in range(3):
            lhs = q1 * comb(1, j) + qk * comb(k, j)
            rhs = comb(k, j) * (p ** j)
            require(lhs == rhs, f"r=2 moment j={j} failed at k={k}")
        # Strictly < 1/(k+1) for all k >= 4
        if k >= 4:
            require(p / 2 < Fraction(1, k + 1), f"r=2 ceiling should be < 1/(k+1) at k={k}")
        # G_2 sign and exact mean
        for S in range(1, k + 1):
            require(Fraction((1 - S) * (k - S), k) <= 0, "G_2 sign")
        # Check G_2 mean identity at p' = 1/(k+1)
        q = Fraction(2, k + 1)
        mean_g2 = sum(Fraction(comb(k, S)) * (q ** S) * ((1 - q) ** (k - S)) * Fraction((1 - S) * (k - S), k)
                      for S in range(k + 1))
        require(mean_g2 == (1 - q) * (1 - (k - 1) * q), f"G_2 mean mismatch at k={k}")

    # r = 3: G_3(S) = (1-S)(S-3)(S-4)/12, binomial expansion, exact mean (k-1)^2/(k+1)^3
    for S in range(1, 30):
        val = Fraction((1 - S) * (S - 3) * (S - 4), 12)
        exp = Fraction(1) - comb(S, 1) + Fraction(5, 6) * comb(S, 2) - Fraction(1, 2) * comb(S, 3)
        require(val == exp <= 0, f"G_3 sign/id failed at S={S}")
    for k in range(2, 26):
        p = Fraction(2, k + 1)
        mean_g3 = (Fraction(1) - comb(k, 1) * p
                   + Fraction(5, 6) * comb(k, 2) * (p ** 2)
                   - Fraction(1, 2) * comb(k, 3) * (p ** 3))
        require(mean_g3 == Fraction((k - 1) ** 2, (k + 1) ** 3) > 0, f"G_3 mean failed at k={k}")

    # r = 3: closed-form mu_3 on {1,2,3,4} at p = 2/(k-1) for ALL k >= 4
    for k in range(4, 31):
        p = Fraction(2, k - 1)
        qs = [
            Fraction(2 * (k - 2) * (k - 3), 3 * (k - 1) ** 2),
            Fraction(2 * (k - 3), (k - 1) ** 2),
            Fraction(4, (k - 1) ** 2),
            Fraction((k - 3) * (k + 1), 3 * (k - 1) ** 2),
        ]
        require(all(q >= 0 for q in qs) and sum(qs) == 1, f"mu_3 invalid at k={k}")
        for j in range(4):
            lhs = sum(qs[s - 1] * comb(s, j) for s in (1, 2, 3, 4))
            rhs = comb(k, j) * (p ** j)
            require(lhs == rhs, f"mu_3 moment j={j} failed at k={k}")

    # Exact Poisson(2) dual witness (2/3)*delta_1 + (1/3)*delta_4
    for j in range(4):
        lhs = Fraction(2, 3) * comb(1, j) + Fraction(1, 3) * comb(4, j)
        rhs = Fraction(2 ** j, factorial(j))
        require(lhs == rhs, f"Poi(2) moment j={j} failed")

    # Exact Fejer smoothing bound for G_3^sm in C_{k, 3D}(1/(k+1)) with D = 15000 k^5
    for k in range(2, 101):
        eta = Fraction(1, 300 * k * k)
        eps = Fraction(1, 100 * k * k * k)
        D = 15000 * (k ** 5)
        require(Fraction(1, 2 * (D + 1) * eta) <= eps, f"Fejer eps failed at k={k}")
        require(Fraction(2, k + 1) + 2 * eta <= Fraction(3, k + 1), f"p' bound failed at k={k}")
        # Check partial derivative bound |dG_3/du_j| <= k^2
        require(Fraction(1) + Fraction(5 * (k - 1), 6) + Fraction((k - 1) * (k - 2), 4) <= k * k,
                f"Lipschitz bound failed at k={k}")
        # Check constant term strictly positive: (k-1)^2/(k+1)^3 - 12 k eta - k^2 eps > 0
        lb = Fraction((k - 1) ** 2, (k + 1) ** 3) - 12 * k * eta - k * k * eps
        require(lb > 0, f"Fejer constant term failed at k={k}: {lb}")

    # Exact G_3 integrals on 15 canonical sets at delta = 1/(k+1)
    V14 = [10, 24, 27, 38, 44, 46, 49, 53, 58, 60, 66, 74, 78, 79]
    g3_expected = [
        ("[2]", [1, 2], Fraction(-1, 18), False),
        ("[3]", [1, 2, 3], Fraction(-1, 36), False),
        ("[4]", [1, 2, 3, 4], Fraction(-7, 180), False),
        ("[5]", [1, 2, 3, 4, 5], Fraction(-101, 1080), False),
        ("[6]", [1, 2, 3, 4, 5, 6], Fraction(-211, 1260), False),
        ("{1,3,4,7}", [1, 3, 4, 7], Fraction(-11, 315), False),
        ("EX_TWOGRID_ZERO", oracle.TWO_GRID_ZERO, Fraction(1, 45), True),
        ("V_3={1,7,18}", [1, 7, 18], Fraction(19, 504), True),
        ("{1,2,4,7}", [1, 2, 4, 7], Fraction(19, 210), True),
        ("{1,3,4,5,9}", [1, 3, 4, 5, 9], Fraction(-2, 27), False),
        ("EX_ODDS_2N_5", oracle.gen_odds_2N(5), Fraction(1, 105), True),
        ("EX_COPRIME_5", oracle.gen_coprime_powers(5), Fraction(1543, 55440), True),
    ]
    for name, V, exp_val, exp_pos in g3_expected:
        k = len(V)
        g3, p0 = exact_G3_moments(V, Fraction(1, k + 1))
        require(g3 == exp_val, f"G3 {name}: {g3} != {exp_val}")
        require((g3 > 0) == exp_pos, f"G3 {name}: sign mismatch")
        if exp_pos:
            require(p0 > 0, f"G3 {name}: positive G3 must certify p0 > 0")
    for name, V in [("EX_W12B_SUMFREE_14", V14), ("E12A_CAP", oracle.E12A_CAP), ("W32_OUTLIER", oracle.W32_OUTLIER)]:
        k = len(V)
        g3, p0 = exact_G3_moments(V, Fraction(1, k + 1))
        require(g3 < 0 and p0 > 0, f"G3 {name}: expected g3<0 despite p0>0, got {g3}, {p0}")
    return len(g3_expected) + 3


def main():
    n1 = verify_normalization_and_witnesses()
    n2 = verify_radial_kill_consec()
    verify_tight_frame_and_ellipsoid_vol()
    n4 = verify_fourier_slice_and_rank2()
    n5 = verify_order_hierarchy()
    print(f"W29B VERIFY PASS: {n1} normalization/witnesses, {n2} consec radial checks (+ analytic tails), "
          f"tight-frame & volume bounds, {n4} F_{{k,1}} balances + rank-2 F_{{9,1,1/1000}}, "
          f"{n5} G_3 integrals + mu_1/mu_2/mu_3/Poi(2)/Fejer checks (0 floats, -OB safe).")


if __name__ == "__main__":
    main()
