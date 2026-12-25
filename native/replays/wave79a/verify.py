"""Exact int/Fraction verifier for Wave 79A (Rev. 2).

Zero assertions, zero binary floats, zero math imports, strict Fraction division.
Checks:
  1. Machin pi bounds and atanh bounds on ln(2), ln(4/3), zeta(2) = pi^2/6.
  2. THM_W79A_PRIMITIVE_RAY_AND_CUSPS thresholds, finite lattice-exclusion regressions
     for Q_{1/2,1} and q=2,3 rational cusps, and g(c) convexity endpoint inequalities.
  3. THM_W79A_CERTAIN_LINE_SURPLUS: Sol's uncapped denominator-layer radius regression
     (v=e_1, B=[[1,1/3],[3/2,3/2]], F=[[1,0],[2,1]], (1,2) bit hitting at (1/2,3/4)),
     EX_W79A_INTRA_PARITY exact moments and genuine B_{l,1}(mU) == B_{ml,1}(U)
     consistency regression including the height cutoff, and R_{1/2}/4 miss bound.
  4. THM_W79A_UNCOND_CONDUCTOR_AND_FOURIER: R_{10}, D(s) == floor(1/s) a.e. check on
     (1/10, 1), exact W_{10} check (n < 1024) plus harmonic tail (n >= 1024), c_{10},
     R_0^{unc}, c_rough^{unc}, w^{(6)} p_7 >= 79 cutoff, prime-product floors,
     Wiener l^1 cutoff (57/100), and finite Ramanujan lambda_M(m) regression
     (1 <= M <= 60, 1 <= m <= 10).
  5. BARRIER_W79A_SURPLUS_AND_CORRELATION: U_odd lattice-exclusion regression and exact
     measure, EX_W78A_MARGINAL_REPAIR direct R_0 incomplete-line bound (> 45/100),
     mass-1/2 EX_W77A_GROUPS h_S / 3/(2 h_S) < 219 < q_4 regression, and
     oracle.exact_p_N regressions.
"""
from fractions import Fraction
import os
import sys

try:
    import oracle
except ImportError:
    _HERE = os.path.dirname(os.path.abspath(__file__))
    for _cand in (_HERE, os.path.dirname(os.path.dirname(_HERE))):
        if os.path.isfile(os.path.join(_cand, "oracle.py")):
            if _cand not in sys.path:
                sys.path.insert(0, _cand)
            break
    import oracle


def check(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError("FAIL: " + msg)


def my_gcd(a: int, b: int) -> int:
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        x, y = y, x % y
    return x


def int_floor_frac(x: Fraction) -> int:
    return x.numerator // x.denominator


def totient(n: int) -> int:
    res = n
    t = n
    d = 2
    while d * d <= t:
        if t % d == 0:
            while t % d == 0:
                t //= d
            res = (res // d) * (d - 1)
        d += 1
    if t > 1:
        res = (res // t) * (t - 1)
    return res


def mobius(n: int) -> int:
    cnt = 0
    t = n
    d = 2
    while d * d <= t:
        if t % d == 0:
            cnt += 1
            t //= d
            if t % d == 0:
                return 0
        d += 1
    if t > 1:
        cnt += 1
    return -1 if cnt % 2 == 1 else 1


def omega(n: int) -> int:
    cnt = 0
    t = n
    d = 2
    while d * d <= t:
        if t % d == 0:
            cnt += 1
            while t % d == 0:
                t //= d
        d += 1
    if t > 1:
        cnt += 1
    return cnt


def primes_in(lo: int, hi: int) -> list:
    out = []
    for k in range(2, hi + 1):
        is_p = True
        d = 2
        while d * d <= k:
            if k % d == 0:
                is_p = False
                break
            d += 1
        if is_p and k >= lo:
            out.append(k)
    return out


def atan_recip_bounds(m: int, pairs: int) -> tuple:
    """Alternating Taylor bounds for arctan(1/m)."""
    lo = Fraction(0)
    hi = Fraction(0)
    s = Fraction(0)
    for k in range(2 * pairs):
        term = Fraction(1, (2 * k + 1) * (m ** (2 * k + 1)))
        if k % 2 == 0:
            s = s + term
            hi = s
        else:
            s = s - term
            lo = s
    return lo, hi


def ln_ratio_bounds(p: int, q: int, terms: int) -> tuple:
    """Bounds for ln(p/q) = 2 * sum_{k>=0} z^{2k+1}/(2k+1) with z = (p-q)/(p+q)."""
    z = Fraction(p - q, p + q)
    z2 = z * z
    lo = Fraction(0)
    pw = z
    for k in range(terms):
        lo = lo + pw / (2 * k + 1)
        pw = pw * z2
    rem = pw / (2 * terms + 1) * (Fraction(1) / (Fraction(1) - z2))
    return lo * 2, (lo + rem) * 2


def D_threshold_count(s: Fraction) -> int:
    """THM_W77A_BLOCK_DILATIONS Step 7 unconditional threshold count D(s)."""
    cnt = 0
    for k in range(1, 11):
        if s < Fraction(1, k):
            cnt += 1
    if s < Fraction(4, 69):
        cnt += 1
    if s < Fraction(211, 4400):
        num = 211 * s.denominator
        den = 400 * s.numerator
        kmax = (num - 1) // den
        if kmax >= 11:
            cnt += kmax - 10
    return cnt


def verify_constants() -> tuple:
    a5_lo, a5_hi = atan_recip_bounds(5, 6)
    a239_lo, a239_hi = atan_recip_bounds(239, 3)
    pi_lo = (a5_lo * 4 - a239_hi) * 4
    pi_hi = (a5_hi * 4 - a239_lo) * 4
    check(pi_lo > Fraction(314159, 100000), "pi_lo > 3.14159")
    check(pi_hi < Fraction(314160, 100000), "pi_hi < 3.14160")
    z2_lo = (pi_lo * pi_lo) / Fraction(6)
    z2_hi = (pi_hi * pi_hi) / Fraction(6)
    ln2_lo, ln2_hi = ln_ratio_bounds(2, 1, 10)
    check(ln2_lo > Fraction(693147, 1000000), "ln2_lo")
    check(ln2_hi < Fraction(693148, 1000000), "ln2_hi")
    ln43_lo, ln43_hi = ln_ratio_bounds(4, 3, 6)
    check(ln43_lo > Fraction(28768, 100000), "ln43_lo")
    check(ln43_hi < Fraction(28769, 100000), "ln43_hi")
    return pi_lo, pi_hi, z2_lo, z2_hi, ln2_lo, ln2_hi, ln43_lo, ln43_hi


def verify_part1_primitive_ray_and_cusps(
    pi_lo: Fraction, pi_hi: Fraction, z2_lo: Fraction, z2_hi: Fraction,
    ln2_lo: Fraction, ln2_hi: Fraction, ln43_lo: Fraction, ln43_hi: Fraction
) -> None:
    out_lo = Fraction(1, 2) - Fraction(3) / (pi_lo * pi_lo)
    check(out_lo > Fraction(19603, 100000), "outside mass > 19603/100000")
    check(out_lo - Fraction(14603, 100000) > Fraction(5, 100), "beats W78A by > 0.05")
    ext_lo = Fraction(1) - Fraction(3) / (pi_lo * pi_lo)
    check(ext_lo > Fraction(69603, 100000), "extension > 69603/100000")
    check(Fraction(5357, 10000) - out_lo < Fraction(33967, 100000), "S_rho(1/2) cap")
    check(Fraction(1) - Fraction(1) / z2_lo > Fraction(0), "1 - 1/zeta(2) > 0")
    check(Fraction(1, 2) < Fraction(1) / z2_hi, "1/2 < 1/zeta(2)")

    check(ln2_lo > Fraction(1, 2), "ln2 > 1/2")
    q_num_lo = ln2_hi * (Fraction(1) - ln2_hi)
    q_lo = q_num_lo / z2_hi
    check(q_lo > Fraction(12930, 100000), "mu(Q_{1/2,1}) > 12930/100000")
    check(q_lo > Fraction(357, 5000), "mu(Q_{1/2,1}) > 357/5000")
    check(Fraction(1, 2) + q_lo / 2 > Fraction(56465, 100000), "upper-half floor > 56465/100000")
    check(Fraction(47105, 100000) + q_lo / 2 > Fraction(5357, 10000), "int S(1/2,1) > 47105/100000")

    cusp2_lo = (ln2_lo * ln43_lo) / Fraction(z2_hi)
    check(cusp2_lo > Fraction(12122, 100000), "cusp q=2, c=1/2 > 12122/100000")

    # Finite lattice-exclusion regressions for Q_{1/2, 1}
    q_samples = [
        (Fraction(3, 5), Fraction(4, 5), Fraction(-3, 4)),
        (Fraction(3, 4), Fraction(3, 4), Fraction(-2, 3)),
        (Fraction(4, 5), Fraction(9, 10), Fraction(-1, 2)),
    ]
    for X, Z, y1 in q_samples:
        y2 = (Fraction(1) + Z * y1) / X
        check(Fraction(1, 2) < X < Fraction(1), "Q sample X")
        check(Fraction(1, 2) < Z < Fraction(1), "Q sample Z")
        check(Fraction(-1) < y1 < Fraction(0), "Q sample y1")
        check(Fraction(0) < y2 < Fraction(1), "Q sample y2")
        for m in range(-5, 6):
            for n in range(-5, 6):
                if (m, n) == (0, 0):
                    continue
                x = X * m + Z * n
                y = y1 * m + y2 * n
                if x > 0 and x <= Fraction(1, 2) and Fraction(-1) < y < Fraction(1):
                    check(False, "Q sample hit (0, 1/2]")
                if (m, n) in ((1, 0), (0, 1)):
                    check(Fraction(1, 2) < x <= Fraction(1) and Fraction(-1) < y < Fraction(1),
                          "Q sample basis hit")

    # Finite lattice-exclusion regressions for q=2, 3 rational cusps (Z' > 1 - (1-c)/q)
    for q in (2, 3):
        c = Fraction(1, 2)
        X = Fraction(3, 4)
        Z = Fraction(1) - Fraction(1, 4 * q)
        y1 = Fraction(-3, 4)
        y2 = (Fraction(1) + Z * y1) / X
        check(y2 > 0, "cusp y2 > 0")
        for m in range(-8, 9):
            for n in range(-8, 9):
                if (m, n) == (0, 0):
                    continue
                x = X * m + (Z * q) * n
                y = (y1 * m) / Fraction(q) + y2 * n
                if m % q == 0:
                    if x > 0 and x <= c * q and Fraction(-1) < y < Fraction(1):
                        check(False, "cusp q|m hit S_q(c)")
                else:
                    if x > 0 and x <= c and Fraction(-1) < y < Fraction(1):
                        check(False, "cusp q nmid m hit S_1(c)")

    # Convexity endpoint inequalities for g(c) = 1 - 2c/zeta(2) + mu(Q_c)
    check(Fraction(-2) / z2_hi < Fraction(-1), "g'(1/2) < -1")
    check(Fraction(1) - Fraction(1) / z2_hi < Fraction(1, 2), "g(1/2) < 1/2")


def v2_int(n: int) -> int:
    cnt = 0
    t = n
    while t % 2 == 0:
        cnt += 1
        t //= 2
    return cnt


def intra_parity_bit(ell: int, x: Fraction, e: int, c: int) -> int:
    """EX_W79A_INTRA_PARITY bit B_{ell, 1}(x, J, c) with v_2(J) = e."""
    if ell * x <= Fraction(1) and (e + v2_int(ell)) % 2 == c:
        return 1
    return 0


def verify_part2_certain_line_surplus(
    z2_lo: Fraction, z2_hi: Fraction, ln2_lo: Fraction
) -> None:
    # Uncapped denominator-layer radius regression (referee counterexample to capping at 1):
    # v = e_1, B = [[1, 1/3], [3/2, 3/2]], F = [[1, 0], [2, 1]], bit (ell, b) = (1, 2).
    b11, b12 = Fraction(1), Fraction(1, 3)
    b21, b22 = Fraction(3, 2), Fraction(3, 2)
    check(b11 * b22 - b12 * b21 == Fraction(1), "radius regression det B == 1")
    f11, f12, f21, f22 = 1, 0, 2, 1
    check(f11 * f22 - f12 * f21 == 1, "radius regression det F == 1")
    Xv, Yv = b11, b21
    Jv, Wv = f11, f21
    ell, b = 1, 2
    check(my_gcd(ell, b) == 1 and Wv % b == 0, "radius regression (1,2) admissible")
    check(my_gcd(Jv, b) == 1, "radius regression (J_v, 2) == 1")
    # Capped min(1, b/ell) == 1 rejects |Y_v| = 3/2; uncapped r(1, 2) = b/ell = 2 accepts it.
    capped_r = min(Fraction(1), Fraction(b, ell))
    uncapped_r = Fraction(b, ell)
    check(abs(Yv) >= capped_r, "capped radius falsely rejects |Y_v|=3/2")
    check(abs(Yv) < uncapped_r, "uncapped radius accepts |Y_v|=3/2")
    # Gate column u = (1/2) e_1 hits at (1/2, 3/4) in (0, infty) x (-1, 1) with W_u = 1 in K.
    xu, yu = (Xv * ell) / Fraction(b), (Yv * ell) / Fraction(b)
    ju, wu = Fraction(Jv * ell, b), Fraction(Wv * ell, b)
    check(xu == Fraction(1, 2) and yu == Fraction(3, 4), "gate hit at (1/2, 3/4)")
    check(xu > 0 and Fraction(-1) < yu < Fraction(1), "gate hit inside strip")
    check(ju == Fraction(1, 2) and wu == Fraction(1), "gate finite entries (1/2, 1)")

    # EX_W79A_INTRA_PARITY exact moments (b=1 only, so r(l,1)=1/l<=1; unchanged by uncapping)
    mu_cert_lo = Fraction(1, 2) / z2_hi
    mu_inc_lo = Fraction(3, 4) / z2_hi
    mu_intra_lo = Fraction(1) - Fraction(5, 4) / z2_lo
    check(mu_cert_lo > Fraction(30396, 100000), "INTRA_PARITY mu_cert > 30396/100000")
    check(mu_inc_lo > Fraction(45594, 100000), "INTRA_PARITY mu_inc > 45594/100000")
    check(mu_intra_lo > Fraction(24009, 100000), "INTRA_PARITY mu_intra > 24009/100000")
    check(Fraction(1, 2) / z2_lo + Fraction(3, 4) / z2_lo + (Fraction(1) - Fraction(5, 4) / z2_lo) == Fraction(1),
          "INTRA_PARITY surplus sum identity")
    check(mu_inc_lo > Fraction(0), "INTRA_PARITY rules out zero miss at sigma=1/2")

    # R_{1/2} miss lower bound: (ln 2)^2 / (4 zeta(2)) > 7301/100000
    r_miss_lo = (ln2_lo * ln2_lo) / (Fraction(z2_hi) * 4)
    check(r_miss_lo > Fraction(7301, 100000), "R_{1/2}/4 > 7301/100000")

    # Genuine EX_W79A_INTRA_PARITY consistency regression: B_{ell,1}(mU) == B_{m*ell,1}(U)
    # including height cutoffs strictly below, equal to, and strictly above 1/(m*ell).
    for e in range(5):
        for m in range(1, 5):
            vm = v2_int(m)
            for ell_t in range(1, 5):
                x_vals = [
                    Fraction(1, m * ell_t + 1),
                    Fraction(1, m * ell_t),
                    Fraction(1, m * ell_t) + Fraction(1, 1000),
                ]
                for x in x_vals:
                    for c in (0, 1):
                        # Evaluate B_{ell_t, 1} at scaled state mU = (m*x, e + v_2(m))
                        lhs = intra_parity_bit(ell_t, m * x, e + vm, c)
                        # Evaluate B_{m*ell_t, 1} at unscaled state U = (x, e)
                        rhs = intra_parity_bit(m * ell_t, x, e, c)
                        check(lhs == rhs, "INTRA_PARITY B_{l,1}(mU) == B_{ml,1}(U)")
                    # Also check marginals over c in {0, 1} equal 1/2 iff ell_t*m*x <= 1
                    marg = Fraction(
                        intra_parity_bit(ell_t, m * x, e + vm, 0)
                        + intra_parity_bit(ell_t, m * x, e + vm, 1),
                        2,
                    )
                    expected = Fraction(1, 2) if m * ell_t * x <= Fraction(1) else Fraction(0)
                    check(marg == expected, "INTRA_PARITY marginal == (1/2) * 1_{mlx<=1}")
    # Verify Y_v = 1 for |y| < 1/2, X <= 1/2 (active set contains l=1,2)
    for e in range(5):
        hits = set()
        for c in (0, 1):
            if intra_parity_bit(1, Fraction(1, 2), e, c) == 1 or intra_parity_bit(2, Fraction(1, 2), e, c) == 1:
                hits.add(c)
        check(hits == {0, 1}, "INTRA_PARITY Y_v = 1 on X<=1/2, |y|<1/2")


def integrate_step_D(u: list, T: int) -> Fraction:
    """Exact integral of w(s) = u[floor(T*s)] * D(s) on [1/T, 1)."""
    cuts = {Fraction(1, T), Fraction(1)}
    for j in range(1, T + 1):
        cuts.add(Fraction(j, T))
    for k in range(1, 11):
        t = Fraction(1, k)
        if Fraction(1, T) <= t <= Fraction(1):
            cuts.add(t)
    t469 = Fraction(4, 69)
    if Fraction(1, T) <= t469 <= Fraction(1):
        cuts.add(t469)
    for k in range(11, T + 5):
        t = Fraction(211, 400 * k)
        if Fraction(1, T) <= t <= Fraction(1):
            cuts.add(t)
    s_cuts = sorted(cuts)
    tot = Fraction(0)
    for i in range(len(s_cuts) - 1):
        a = s_cuts[i]
        b = s_cuts[i + 1]
        mid = (a + b) / Fraction(2)
        j = int_floor_frac(mid * T)
        if 1 <= j < len(u) and u[j] != 0:
            tot = tot + u[j] * D_threshold_count(mid) * (b - a)
    return tot


def verify_part3_uncond_conductor_and_fourier() -> None:
    u10 = [
        Fraction(0), Fraction(1), Fraction(1, 2), Fraction(1, 6), Fraction(1, 6),
        Fraction(0), Fraction(2, 15), Fraction(0), Fraction(0), Fraction(0),
    ]
    R10 = integrate_step_D(u10, 10)
    check(R10 == Fraction(1903, 2100), "R_{10} == 1903/2100")

    # Verify D(s) == floor(1/s) a.e. on (1/10, 1) (open subintervals; reciprocal endpoints differ by 1)
    test_pts = [Fraction(1, 10) + Fraction(1, 1000)]
    for k in range(1, 10):
        test_pts.append(Fraction(1, k + 1) + Fraction(1, 1000))
        test_pts.append(Fraction(1, k) - Fraction(1, 1000))
    for s in test_pts:
        check(D_threshold_count(s) == int_floor_frac(Fraction(1) / s), "D(s) == floor(1/s) a.e. on (1/10,1)")
    for k in range(2, 10):
        check(D_threshold_count(Fraction(1, k)) == k - 1, "D(1/k) == k - 1 at reciprocal endpoint")

    # Exact verification of W_{10}(x) for 1 <= n = floor(10*x) < 1024
    peak = Fraction(32353, 30030)
    max_seen = Fraction(0)
    max_n = 0
    for n in range(1, 1024):
        val = Fraction(0)
        for j in range(1, 10):
            if u10[j] == 0:
                continue
            lo = n // (j + 1)
            hi = n // j
            if hi > lo:
                s = Fraction(0)
                for m in range(lo + 1, hi + 1):
                    s = s + Fraction(1, m)
                val = val + u10[j] * s
        if val > max_seen:
            max_seen = val
            max_n = n
    check(max_seen == peak and max_n == 13, "W_{10} exact peak 32353/30030 at n=13")

    # Harmonic tail proof for n >= 1024
    tail_hi = Fraction(0)
    for j in range(1, 10):
        if u10[j] == 0:
            continue
        hsum = Fraction(0)
        for l in range(200 * j, 200 * (j + 1)):
            hsum = hsum + Fraction(1, l)
        tail_hi = tail_hi + u10[j] * (hsum + Fraction(j + 1, 1024))
    check(tail_hi < peak, "W_{10} tail n>=1024 < peak")

    c10 = R10 / peak
    check(c10 == Fraction(272129, 323530), "c_{10} == 272129/323530")
    check(c10 > Fraction(84112, 100000), "c_{10} > 84112/100000")

    w0 = [
        Fraction(0), Fraction(1), Fraction(1, 2), Fraction(1, 6), Fraction(1, 6),
        Fraction(0), Fraction(2, 15), Fraction(0), Fraction(0), Fraction(0),
        Fraction(31, 420), Fraction(0), Fraction(0), Fraction(0),
    ]
    R0_unc = integrate_step_D(w0, 14)
    check(R0_unc == Fraction(5309, 5880), "R_0^{unc} == 5309/5880")
    c0_unc = R0_unc / peak
    check(c0_unc == Fraction(2277561, 2717652), "c_rough^{unc} == 2277561/2717652")
    check(c0_unc > Fraction(83806, 100000), "c_rough^{unc} > 83806/100000")

    A_val = Fraction(2624297270235239, 3418139716992000)
    B_val = Fraction(283585961, 422702280)
    check(A_val > Fraction(76775, 100000), "A > 76775/100000")
    check(B_val > Fraction(67088, 100000), "B > 67088/100000")
    check(Fraction(5427, 10000) > Fraction(5357, 10000), "5427/10000 > 5357/10000")
    check(Fraction(5427, 10000) * Fraction(78, 79) > Fraction(5358, 10000), "w^{(6)} * 78/79 > 5358/10000")

    check(c10 * Fraction(63689, 100000) > Fraction(5357, 10000), "phi/M > 63689/100000 gives > 0.5357")
    for lo, hi, target in [
        (13, 59, Fraction(54, 100)),
        (17, 83, Fraction(5357, 10000)),
        (17, 79, Fraction(54, 100)),
        (19, 109, Fraction(5357, 10000)),
        (19, 107, Fraction(54, 100)),
        (23, 157, Fraction(5357, 10000)),
        (23, 151, Fraction(54, 100)),
    ]:
        prod = Fraction(1)
        for p in primes_in(lo, hi):
            prod = prod * Fraction(p - 1, p)
        check(c10 * prod > target, f"c10 * prod({lo}..{hi}) > {target}")

    check(c10 / Fraction(157, 100) > Fraction(5357, 10000), "c10 / 1.57 > 0.5357")

    # Finite Ramanujan lambda_M(m) regression for 1 <= M <= 60, 1 <= m <= 10
    for M in range(1, 61):
        mx_div = 0
        for d in range(1, M + 1):
            if M % d == 0:
                val = d * (2 ** omega(M // d)) - 1
                if val > mx_div:
                    mx_div = val
        check(mx_div == M - 1, f"max divisor lambda regression for M={M}")
        for m in range(1, 11):
            g_m = my_gcd(m, M)
            M0 = M // g_m
            lhs = Fraction(0)
            for r in range(1, M):
                q = M0 // my_gcd(r, M0)
                mu_q = mobius(q)
                if mu_q != 0:
                    lhs = lhs + Fraction(1, totient(q))
            rhs = Fraction(g_m * (2 ** omega(M0)) - 1)
            check(lhs == rhs, f"lambda_M(m) regression mismatch at M={M}, m={m}")


def verify_part4_barrier_and_oracle(
    z2_lo: Fraction, z2_hi: Fraction, ln2_lo: Fraction
) -> None:
    u_odd_lo = Fraction(1, 24) / z2_hi
    check(u_odd_lo > Fraction(2533, 100000), "1/(24 zeta(2)) > 2533/100000")
    check(u_odd_lo - Fraction(1, 50) > Fraction(1, 200), "EX_W79A_BOOL_REPAIR miss > 1/200")

    # Finite lattice-exclusion regression on U_odd
    u_samples = [
        (Fraction(3, 5), Fraction(1, 5), Fraction(1, 5)),
        (Fraction(3, 4), Fraction(1, 2), Fraction(1, 8)),
        (Fraction(9, 10), Fraction(4, 5), Fraction(1, 20)),
    ]
    for x1, x2, y1 in u_samples:
        y2 = (Fraction(1) + x2 * y1) / x1
        check(Fraction(1, 2) < x1 < Fraction(1), "U_odd x1")
        check(Fraction(0) < x2 < x1, "U_odd x2")
        check(Fraction(0) < y1 < Fraction(1) - x1, "U_odd y1")
        check(y2 > Fraction(1), "U_odd y2 > 1")
        for m in range(-8, 9):
            for n in range(-8, 9):
                if (m, n) in ((0, 0), (1, 0)):
                    continue
                x = x1 * m + x2 * n
                y = y1 * m + y2 * n
                if x > 0 and x <= Fraction(1) and Fraction(-1) < y < Fraction(1):
                    check(False, "U_odd extra hit in (0,1] x (-1,1)")

    # EX_W78A_MARGINAL_REPAIR direct R_0 incomplete-line bound for B >= 1, eps in (0, 1/10]:
    # alpha <= 7/600, eps <= 1/10 => 3(1+eps/2)/(4 zeta(2)) - alpha*eps*(2-alpha)/(1-alpha) > 45/100 > 3 eps/2.
    alpha_max = Fraction(7, 600)
    eps_max = Fraction(1, 10)
    mr_inc_lo = Fraction(3, 4) / z2_hi - alpha_max * eps_max * (Fraction(2) - alpha_max) / (Fraction(1) - alpha_max)
    check(mr_inc_lo > Fraction(45, 100), "MARGINAL_REPAIR direct R_0 mu_inc > 45/100")
    check(mr_inc_lo > eps_max * Fraction(3, 2), "MARGINAL_REPAIR direct R_0 mu_inc > 3 eps/2")

    # Mass-1/2 EX_W77A_GROUPS (m=1, 7 groups): exact groups 1..3 (2..127), then 4 groups with q_g >= 131
    h123 = Fraction(1)
    for p in primes_in(2, 127):
        h123 = h123 * Fraction(p - 1, p)
    h_grp_lo = h123 * ((Fraction(1, 2) * Fraction(130, 131)) ** 4)
    check(h_grp_lo > Fraction(1, 146), "EX_W77A_GROUPS h_S > 1/146")
    check(Fraction(3, 2) / h_grp_lo < Fraction(219), "EX_W77A_GROUPS 3/(2 h_S) < 219")
    # Confirm group 4 cannot finish before p = 219, so 219 < q_4 < q_7 = max S
    h4_prefix = Fraction(1)
    for p in primes_in(131, 219):
        h4_prefix = h4_prefix * Fraction(p - 1, p)
    check(h4_prefix > Fraction(1, 2), "EX_W77A_GROUPS q_4 > 219")

    # oracle.exact_p_N regressions matching Wave 79A phenomena
    check(oracle.exact_p_N(list(range(1, 20)), 20) == Fraction(0), "[1..19] covers at N=20")
    check(oracle.exact_p_N([v for v in range(1, 21) if v != 10], 20) > Fraction(0), "[1..20]\\{10} misses")
    p_odd = oracle.exact_p_N(list(range(1, 41, 2)), 40)
    check(p_odd > Fraction(1, 4), "odds in [1..40] miss > 1/4")
    p_hi = oracle.exact_p_N(list(range(21, 41)), 40)
    check(p_hi > Fraction(12930, 100000), "(20..40] miss > mu(Q_{1/2,1})")
    p_lo = oracle.exact_p_N(list(range(1, 21)), 40)
    check(p_lo > Fraction(19603, 100000), "[1..20] miss > 19603/100000")
    V_grp = [v for v in range(1, 76) if my_gcd(v, 30) == 1]
    check(oracle.exact_p_N(V_grp, 40) > Fraction(1, 4), "EX_W77A_GROUPS proxy Q=30 misses > 1/4")


def main() -> None:
    vals = verify_constants()
    verify_part1_primitive_ray_and_cusps(*vals)
    verify_part2_certain_line_surplus(vals[2], vals[3], vals[4])
    verify_part3_uncond_conductor_and_fourier()
    verify_part4_barrier_and_oracle(vals[2], vals[3], vals[4])
    print("WAVE 79A VERIFY PASS: all exact int/Fraction checks and oracle regressions succeeded.")


if __name__ == "__main__":
    main()
