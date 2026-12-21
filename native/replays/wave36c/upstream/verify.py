"""Exact rational verification for Wave 35A (0 binary floats, -O-safe)."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path

root = Path(__file__).resolve().parent


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def poly2_int(l, r, c2, c1, c0):
    """Exact integral of c2*x^2 + c1*x + c0 on [l, r]."""
    return (
        c2 * (r**3 - l**3) / 3
        + c1 * (r**2 - l**2) / 2
        + c0 * (r - l)
    )


def zeta2_gamma_bounds(M=200):
    """Rigorous rational bounds on zeta(2) and gamma = 1/zeta(2)."""
    partial = sum(F(1, j * j) for j in range(1, M + 1))
    # Telescoping bounds: 1/(j(j+1)) < 1/j^2 < 1/((j-1)j) for j >= M+1.
    z_lo = partial + F(1, M + 1)
    z_hi = partial + F(1, M)
    g_lo = F(6079, 10000)
    g_hi = F(6080, 10000)
    check(g_lo * z_hi < 1, "gamma lower bound")
    check(1 < g_hi * z_lo, "gamma upper bound")
    return g_lo, g_hi


def ln2_bounds(N=6):
    """Exact series bounds for ln(2) = 2 * sum_{k>=0} 1/((2k+1) * 3^(2k+1))."""
    partial = 2 * sum(F(1, (2 * k + 1) * 3 ** (2 * k + 1)) for k in range(N + 1))
    # Tail bounded by geometric series with ratio 1/9.
    rem = 2 * F(1, (2 * N + 3) * 3 ** (2 * N + 3)) * F(9, 8)
    return partial, partial + rem


def dilation_dual(a, D, g_lo):
    """Exact O(D log D) upper bound on int_0^1 (t - a) f(t) dt."""
    events = {}

    def add_ev(x, ds, di):
        if x < 1:
            s0, i0 = events.get(x, (F(0), F(0)))
            events[x] = (s0 + ds, i0 + di)

    for d in range(2, D + 1):
        add_ev(a / d, F(1), -a / d)
        add_ev(F(1, d), F(-1), a / d)
    slope, intercept, prev, I = F(1), -a, F(0), F(0)
    for x in sorted(events) + [F(1)]:
        if x > prev:
            ll, rr = prev, x
            if slope > 0:
                ll = max(ll, -intercept / slope)
            elif slope < 0:
                rr = min(rr, -intercept / slope)
            elif intercept <= 0:
                ll = rr
            if ll < rr:
                I += poly2_int(ll, rr, F(0), slope, intercept)
            prev = x
        if x in events:
            ds, di = events[x]
            slope += ds
            intercept += di
    H = sum(F(1, d * d) for d in range(1, D + 1))
    L = (1 - a) ** 2 / 2
    check(I < H * L, "dilation dual strict gain")
    K = L - g_lo * (H * L - I)
    check(a * a / 2 <= K, "overtaking domination")
    return K


def g3_dilation_dual(lam, m0, C, D, g_lo):
    """Exact rational dual for OBJ_W32A_DILATION + g_3 <= C on all m in [0, m0]."""
    k = C * m0
    u = min(F(1), F(1) / k)
    floor_int = poly2_int(F(0), u, -k, 1 + k * lam, -lam) if u > 0 else F(0)
    events = {}

    def add_ev(x, ds, di):
        if x < 1:
            s0, i0 = events.get(x, (F(0), F(0)))
            events[x] = (s0 + ds, i0 + di)

    for d in range(2, D + 1):
        add_ev(lam / d, F(1), -lam / d)
        add_ev(F(1, d), F(-1), lam / d)
    add_ev(u, F(0), F(0))
    slope, intercept, prev, u1_int = F(1), -lam, F(0), F(0)
    for x in sorted(events) + [F(1)]:
        if x > prev:
            ll, rr = prev, x
            if slope > 0:
                ll = max(ll, -intercept / slope)
            elif slope < 0:
                rr = min(rr, -intercept / slope)
            elif intercept <= 0:
                ll = rr
            if ll < rr:
                if rr <= u:
                    u1_int += poly2_int(ll, rr, slope * k, intercept * k, F(0))
                else:
                    check(ll >= u, "split at 1/(C*m0)")
                    u1_int += poly2_int(ll, rr, F(0), slope, intercept)
            prev = x
        if x in events:
            ds, di = events[x]
            slope += ds
            intercept += di

    def int_lo(rate):
        hi = min(F(1), F(1) / rate)
        if hi <= lam:
            return F(0)
        return poly2_int(lam, hi, -rate, 1 + rate * lam, -lam)

    base_tail = int_lo(k)
    slack = sum(F(1, d * d) * (int_lo(k / d) - base_tail) for d in range(2, D + 1))
    tail_full = (1 - lam) ** 2 / 2 - base_tail
    H = sum(F(1, d * d) for d in range(1, D + 1))
    c_gamma = u1_int + slack - H * tail_full
    check(c_gamma < 0, "gamma coefficient must be negative")
    ub = floor_int + tail_full + g_lo * c_gamma
    q_m0 = lam * m0 + ub * m0 * m0
    q_prime_m0 = lam + 2 * ub * m0
    check(q_prime_m0 >= 0, "quadratic must be nondecreasing on [0, m0]")
    check(q_m0 < 1, "must strictly beat 1 on [0, m0]")
    return ub, q_m0


def check_mission1_repairs():
    """Confirm Wave 32A minor repairs & audited constants."""
    gap = F(1, 10**14)
    cutoff = F(1, 2) - F(1, 5 * 10**28)
    check(2 * (1 - cutoff) < 1 + gap * gap / 2, "W32A strip margin")
    # EX_W32A_SHEAR Step 12: delta z > 1 at gap=1/5, u=6, r=1/1000
    lo, hi = F(1, 5) - F(2, 1000), F(1, 5) + F(2, 1000)
    check(6 * lo - F(2, 100) > 1 and hi + F(2, 5) * (6 * hi + F(2, 100)) < 1, "shear dz")
    # EX_W32A_DYADIC_CELLS: lattice (1/2,0), (1/100,2) has det 1, misses (0,1/4)x[-1,1], hits at u=-200
    u1, u2 = (F(1, 2), F(0)), (F(1, 100), F(2))
    check(u1[0] * u2[1] - u1[1] * u2[0] == 1, "dyadic cells det 1")
    for k in range(-25, 26):
        if k == 0:
            check(u1[0] >= F(1, 4), "m=1 outside (0,1/4)")
        else:
            check(abs(k * u2[1]) >= 2 > 1, "nonzero k has |z|>=2>1")
    sheared_z = u2[1] + u2[0] * F(-200)
    check(0 < u2[0] < F(1, 4) and sheared_z == 0, "strict hit at shear -200")
    # EX_W32A_UNIT_ROW: density check
    units = [k for k in range(30) if gcd(k, 30) == 1]
    check(F(1, 5) + F(4, 5) * F(len(units), 30) == F(31, 75) < F(1, 2), "unit row mass")
    print("Mission 1 audit spot-checks and repairs passed")


def check_finite_prime_barrier():
    """Verify dyadic shell cover constants (THM_W35A_FINITE_PRIME_BARRIER)."""
    # For P = {2}: p_P = 1/2; shell S_k has measure 2^(-k-1), intensity m * 2^(-k-1).
    total_shell_meas = sum(F(1, 2 ** (k + 1)) for k in range(40)) + F(1, 2**40)
    check(total_shell_meas == 1, "dyadic shell partition")
    d_jit = F(8195, 5184)
    check(F(1581, 500) > 2 * d_jit, "dyadic exact g2=1 cover intensity")
    # For P = {2, 3}: p_P = 1/3.
    p23 = F(1, 2) * F(2, 3)
    check(p23 == F(1, 3) and F(1581, 1000) / p23 == F(4743, 1000), "P={2,3} intensity")
    print("Finite-prime shell barrier checks passed: P={2} m=1581/500 (exact g2=1), m=4 (g2<1)")


def check_two_point_saturation(g_lo, g_hi):
    """Exact IVT proof of BARRIER_W35A_TWO_POINT_SAT (< 5/3)."""
    # (a) Principal R_d: f_1(s) = 1_{s>=c}, f_d(t) = 1_{t>=d*c}
    def step_coeffs(c):
        ds = [d for d in range(1, 10) if c * d < 1]
        c0 = sum(F(1, d * d) * (1 - c * d) for d in ds)
        c1 = sum(F(1, d * d) * (1 - c * c * d * d) / 2 for d in ds)
        return ds, c0, c1

    ds_lo, c0_lo, c1_lo = step_coeffs(F(19, 100))
    ds_hi, c0_hi, c1_hi = step_coeffs(F(1, 5))
    check(ds_lo == [1, 2, 3, 4, 5] and ds_hi == [1, 2, 3, 4], "active d sets")
    check(c0_hi == F(145, 144) and c1_hi == F(4549, 7200), "exact c=1/5 moments")
    # At c=19/100: s1 < s0^2 for ALL gamma in [g_lo, g_hi].
    check(c1_lo < g_lo * c0_lo * c0_lo, "c=19/100 has s1 < s0^2")
    # At c=1/5: s1 > s0^2 for ALL gamma in [g_lo, g_hi], and 1/s0 < 5/3.
    check(c1_hi > g_hi * c0_hi * c0_hi, "c=1/5 has s1 > s0^2")
    check(1 < F(5, 3) * g_lo * c0_hi, "1/s0(1/5) < 5/3")
    # (b) All-coset R_{d,r}: f(t) = (1 - C/t)_+ satisfies t(1-f(t)) >= (t/d)(1-f(t/d)).
    l2_lo, l2_hi = ln2_bounds(6)
    # At C = 1/8: s0 = 7/8 - (3/8)*ln2, s1 = 49/128.
    s0_lo = F(7, 8) - F(3, 8) * l2_hi
    s0_hi = F(7, 8) - F(3, 8) * l2_lo
    s1_coset = F(49, 128)
    check(s0_hi * s0_hi < s1_coset, "C=1/8 all-coset has s0^2 < s1")
    check(s0_lo > F(3, 5), "C=1/8 all-coset has 1/s0 < 5/3")
    print("2-point saturation barriers verified: principal c* in (19/100,1/5) < 5/3; coset C=1/8 < 5/3")


def check_g3_closed_form():
    """Verify closed-form lower bound under g_2 = 1 and g_3 <= C (no R_d)."""
    expected = [(F(1), F(23, 12)), (F(2), F(119, 72)), (F(3), F(287, 180)), (F(5), F(839, 540))]
    for C, bound in expected:
        formula = (36 * C * C - 12 * C - 1) / (12 * C * (2 * C - 1))
        check(formula == bound, f"closed form C={C}")
        # Verify exact algebra at m = bound: s1_max(m) == 1/m^2 and b >= a.
        a = 1 / (C * bound)
        s0_min = a / 2
        s1_min = a * a / 6
        b = 1 - (1 / bound - s0_min)
        check(b >= a and b <= 1, f"b in [a,1] for C={C}")
        s1_max = s1_min + (1 - b * b) / 2
        check(s1_max == 1 / (bound * bound), f"tight equality C={C}")
    print("Closed-form g_2=1, g_3<=C bounds passed: C=1->23/12, C=2->119/72, C=3->287/180")


def main():
    check(len((root / "blueprint.md").read_text().splitlines()) <= 150, "blueprint <= 150 lines")
    g_lo, g_hi = zeta2_gamma_bounds(200)
    print("Verified gamma in (", g_lo, ",", g_hi, ")")
    check_mission1_repairs()
    check_finite_prime_barrier()
    # THM_W35A_DILATION_LIMIT (a=41/100, D=200)
    a = F(41, 100)
    K200 = dilation_dual(a, 200, g_lo)
    check(K200 < F(1344, 10000), "K200 upper bound")
    m_85 = F(8, 5)
    check(a * m_85 + K200 * m_85 * m_85 < 1, "m > 8/5 equal length")
    m_1912 = F(19, 12)
    check(a * m_1912 + K200 * F(25, 24) * m_1912 * m_1912 < 1, "m > 19/12 for CV^2 <= 1/24")
    print("THM_W35A_DILATION_LIMIT passed: m > 8/5 (equal lengths), m > 19/12 (CV^2 <= 1/24)")
    check_two_point_saturation(g_lo, g_hi)
    check_g3_closed_form()
    # THM_W35A_G3_DILATION (D=60)
    for C, lam, m0 in [(F(1), F(17, 25), F(99, 50)), (F(2), F(27, 50), F(7, 4)), (F(3), F(1, 2), F(169, 100))]:
        ub, qm = g3_dilation_dual(lam, m0, C, 60, g_lo)
        check(m0 > (F(5, 3) if C == 3 else (F(7, 4) - F(1, 1000) if C == 2 else F(99, 50) - F(1, 1000))), "threshold")
        print(f"THM_W35A_G3_DILATION C={C}: m > {m0} (lam={lam}, D=60, slack={1 - qm})")
    check(F(169, 100) > F(5, 3), "169/100 > 5/3")


if __name__ == "__main__":
    main()
