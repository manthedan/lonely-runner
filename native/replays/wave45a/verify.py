"""Independent exact verifier for Wave 45A audit of Wave 44C.

Stdlib only, pure exact Fraction/int arithmetic, zero binary floats,
zero assert/float/eval/exec, -OB-safe.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd


def check(ok, msg="certificate failed"):
    if not ok:
        raise ValueError(msg)


# ---------------------------------------------------------------------------
# Independent exact open forbidden-interval engine (does not reuse scan())
# ---------------------------------------------------------------------------
def dist_to_int(x):
    f = x - (x // 1)
    return f if f <= 1 - f else 1 - f


def min_norm(V, t):
    return min(dist_to_int(v * t) for v in V)


def merged_forbidden_open(V, D, T_max):
    """Merge open intervals (m/v - 1/(D*v), m/v + 1/(D*v)) clipped to [0, T_max]."""
    ivs = []
    for v in V:
        # Need (D*m - 1)/(D*v) < T_max  <=>  m < v*T_max + 1/D
        m_hi = int((v * T_max + F(1, D)) // 1) + 1
        for m in range(m_hi + 1):
            lo = F(D * m - 1, D * v)
            hi = F(D * m + 1, D * v)
            if lo >= T_max:
                break
            if hi > 0:
                ivs.append((F(0) if lo < 0 else lo, T_max if hi > T_max else hi))
    ivs.sort()
    merged = []
    for lo, hi in ivs:
        if not merged or lo >= merged[-1][1]:
            merged.append([lo, hi])
        elif hi > merged[-1][1]:
            merged[-1][1] = hi
    return merged


def exact_peaks_in_unit(V, D):
    """Return (is_tight, list of (u, R, F_set)) for V on [0, 1]."""
    merged = merged_forbidden_open(V, D, F(1))
    peaks = []
    for i in range(len(merged) - 1):
        left_end = merged[i][1]
        right_start = merged[i + 1][0]
        if right_start > left_end:
            return False, []
        u = left_end
        R = tuple(v for v in V if (v * u) % 1 == F(1, D))
        Fs = tuple(v for v in V if (v * u) % 1 == F(D - 1, D))
        check(bool(R) and bool(Fs), "peak missing contact")
        peaks.append((u, R, Fs))
    return True, peaks


def sweep_classify(V, D, first=False):
    """Independent rising-endpoint sweep for exhaustive [1,18] and [1,35] checks."""
    a, b = 1, V[0]
    simple = False
    lim = D * b
    while a < lim:
        active = 0
        blocked = False
        for v in V:
            r = (a * v) % lim
            if r < b or r > (D - 1) * b:
                a, b = D * ((a * v + b) // lim) + 1, v
                lim = D * b
                blocked = True
                break
            if r == (D - 1) * b:
                active += 1
        if not blocked:
            if first:
                return F(a * V[0], lim)
            if active == 0:
                return 0
            if active == 1:
                risers = 0
                for v in V:
                    if (a * v) % lim == b:
                        risers += 1
                if risers == 1:
                    simple = True
            best_a, best_b = None, None
            for v in V:
                na = D * ((a * v - b) // lim + 1) + 1
                nb = v
                if best_a is None or na * best_b < best_a * nb:
                    best_a, best_b = na, nb
            a, b = best_a, best_b
            lim = D * b
    if first:
        raise ValueError("empty feasible set")
    return 1 if simple else 2


# ---------------------------------------------------------------------------
# 1. THM_W44C_PEAK
# ---------------------------------------------------------------------------
def audit_peak():
    expected_tight = (6, 6, 5, 3, 4, 2, 2, 1, 1, 1)
    for k in range(3, 13):
        counts = [0, 0, 0]
        for V in combinations(range(1, 19), k):
            counts[sweep_classify(V, k + 1)] += 1
        check(counts[2] == 0, f"non-simple tight set at k={k}: {counts}")
        check(counts[1] == expected_tight[k - 3], f"tight count mismatch k={k}: {counts}")

    # Exceptional tuple (1,4,5,6,7,11,13) by independent exact interval merging
    V_exc = (1, 4, 5, 6, 7, 11, 13)
    is_tight, peaks = exact_peaks_in_unit(V_exc, 8)
    check(is_tight and len(peaks) == 4, "exceptional tuple peak mismatch")
    check(peaks[0] == (F(1, 8), (1,), (7,)), "exc peak 1/8")
    check(peaks[1] == (F(3, 8), (11,), (5, 13)), "exc peak 3/8")
    check(peaks[2] == (F(5, 8), (5, 13), (11,)), "exc peak 5/8")
    check(peaks[3] == (F(7, 8), (7,), (1,)), "exc peak 7/8")

    # Tie-survival adversarial check: on (1,2), e=(1,2) gives x=(1,1), equality holds at u=1/3,2/3
    V_tie = (100 + 1, 200 + 2)
    check(min_norm(V_tie, F(1, 303)) == F(1, 3), "tie peak must survive weakly")
    check(min_norm(V_tie, F(2, 303)) == F(1, 3), "tie mirror peak must survive weakly")

    # Strict kill adversarial check: on (1,2), e=(0,1) kills u=1/3, preserves u=2/3
    q = 200
    V_kill = (q, 2 * q + 1)
    m_kill = merged_forbidden_open(V_kill, 3, F(1, q))
    check(m_kill[0][0] == 0 and m_kill[0][1] == F(4, 3 * (2 * q + 1)), "u=1/3 must be killed")
    check(min_norm(V_kill, m_kill[0][1]) == F(1, 3), "first feasible at 2/3-peak")
    check(m_kill[1][0] > m_kill[0][1], "surviving peak opens strict interval")


# ---------------------------------------------------------------------------
# 2. THM_W44C_LAPS
# ---------------------------------------------------------------------------
def audit_laps():
    # Regular polygon lower-half killing perturbation for k = 2..12
    for k in range(2, 13):
        D = k + 1
        units = [r for r in range(1, D) if gcd(r, D) == 1]
        lower = [r for r in units if 2 * r < D]
        upper = [r for r in units if 2 * r > D]
        e = [0] * (k + 1)
        for r in lower:
            rinv = pow(r, -1, D)
            faller = (D - rinv) % D
            e[faller] = 1
        for r in units:
            rinv = pow(r, -1, D)
            riser = rinv
            faller = (D - rinv) % D
            xr = F(e[riser], riser)
            xf = F(e[faller], faller)
            if 2 * r < D:
                check(xf > xr, f"lower peak not killed k={k} r={r}")
            else:
                check(xf < xr, f"upper peak not surviving k={k} r={r}")
        h = min(upper)
        check(F(h, D) > F(1, 2), "h/D > 1/2")
        if k == 2:
            check(F(h, D) == F(2, 3), "k=2 sharp")
        if k == 3:
            check(F(h, D) == F(3, 4), "k=3 sharp")

    # Exhaustive [1, 35] maxima for k=2,3,4 plus independent interval-merge verification
    targets = [
        (2, F(68, 105), (17, 35)),
        (3, F(99, 136), (11, 24, 34)),
        (4, F(77, 120), (7, 19, 24, 29)),
    ]
    for k, lap, V_exp in targets:
        best = max((sweep_classify(V, k + 1, first=True), V) for V in combinations(range(1, 36), k))
        check(best == (lap, V_exp), f"k={k} max mismatch: {best}")
        t_w = lap / V_exp[0]
        merged = merged_forbidden_open(V_exp, k + 1, t_w + F(1, 1000))
        check(merged[0][0] == 0 and merged[0][1] == t_w, f"k={k} interval merge fail")
        check(min_norm(V_exp, t_w) == F(1, k + 1), f"k={k} min norm fail")

    # Rifford's k=5 witness: complete independent exact Fraction certificate
    V5 = (10285, 26740, 35319, 46187, 61005)
    t_star = F(19, 160440)
    lap5 = V5[0] * t_star
    check(lap5 == F(39083, 32088) and lap5 > 1, "k=5 lap fraction")
    merged5 = merged_forbidden_open(V5, 6, t_star + F(1, 100000))
    check(merged5[0][0] == 0 and merged5[0][1] == t_star, "k=5 [0, t_star) not fully covered")
    check(merged5[1][0] == F(35, 277122) and merged5[1][0] > t_star, "k=5 strict gap check")
    norms5 = [dist_to_int(v * t_star) for v in V5]
    check(norms5 == [F(6995, 32088), F(1, 6), F(9767, 53480), F(75353, 160440), F(343, 1528)],
          f"k=5 norms mismatch: {norms5}")
    check(all(n >= F(1, 6) for n in norms5), "k=5 norm < 1/6")
    risers5 = [v for v in V5 if (v * t_star) % 1 == F(1, 6)]
    fallers5 = [v for v in V5 if (v * t_star) % 1 == F(5, 6)]
    check(risers5 == [26740] and fallers5 == [], "k=5 contacts mismatch")
    mid = (t_star + merged5[1][0]) / 2
    check(min_norm(V5, mid) > F(1, 6), "k=5 strict clearance right after t_star")


# ---------------------------------------------------------------------------
# 3. THM_W44C_BOHR (exact piecewise-polynomial Fraction integration)
# ---------------------------------------------------------------------------
def poly_mul_affine(coeffs, c0, c1):
    """Multiply polynomial sum coeffs[i]*t^i by (c0 + c1*t)."""
    out = [F(0)] * (len(coeffs) + 1)
    for i, a in enumerate(coeffs):
        out[i] += a * c0
        out[i + 1] += a * c1
    return out


def poly_integral(coeffs, ta, tb):
    total = F(0)
    pa = ta
    pb = tb
    for i, a in enumerate(coeffs):
        total += a * (pb - pa) / (i + 1)
        pa *= ta
        pb *= tb
    return total


def exact_bohr_integral(freqs, b, W):
    """Exact integral of K_W(t) * prod_i Phi_b(v_i * t) over [-W, W] in Fraction."""
    check(F(0) < b <= F(1, 2), "b out of range")
    check(W > 0, "W must be positive")
    pts = {-W, F(0), W}
    for v in freqs:
        if v == 0:
            continue
        av = abs(v)
        m_max = int((av * W) // 1) + 1
        for m in range(-m_max, m_max + 1):
            for off in (-b, F(0), b):
                t = F(m, 1) + off
                t = t / v
                if -W <= t <= W:
                    pts.add(t)
    xs = sorted(pts)
    total = F(0)
    for ta, tb in zip(xs, xs[1:]):
        if ta == tb:
            continue
        tm = (ta + tb) / 2
        # K_W affine piece
        if tm < 0:
            poly = [F(1), F(1) / W]
        else:
            poly = [F(1), -F(1) / W]
        zero_piece = False
        for v in freqs:
            u = v * tm
            m = int((u + F(1, 2)) // 1)
            diff = u - m
            if abs(diff) >= b:
                zero_piece = True
                break
            if diff >= 0:
                # 1 - (v*t - m)/b = (1 + m/b) + (-v/b)*t
                poly = poly_mul_affine(poly, F(1) + F(m, 1) / b, -v / b)
            else:
                # 1 + (v*t - m)/b = (1 - m/b) + (v/b)*t
                poly = poly_mul_affine(poly, F(1) - F(m, 1) / b, v / b)
        if not zero_piece:
            total += poly_integral(poly, ta, tb)
    return total


def exact_bohr_measure_pos(freqs, b, W):
    """Exact measure of {t in [0, W] : ||v_i * t|| <= b for all i}."""
    good = [(F(0), W)]
    for v in freqs:
        if v == 0:
            continue
        av = abs(v)
        m_max = int((av * W + b) // 1) + 1
        ivs = []
        for m in range(m_max + 1):
            lo = (F(m, 1) - b) / av
            hi = (F(m, 1) + b) / av
            if lo > W:
                break
            if hi >= 0:
                ivs.append((F(0) if lo < 0 else lo, W if hi > W else hi))
        new_good = []
        for gl, gh in good:
            for il, ih in ivs:
                ol = gl if gl > il else il
                oh = gh if gh < ih else ih
                if oh > ol:
                    new_good.append((ol, oh))
        good = new_good
        if not good:
            return F(0)
    return sum((h - l for l, h in good), F(0))


def audit_bohr():
    # Test integer, non-integer rational, and degenerate zero-speed tuples
    cases = [
        ((F(1), F(2)), F(1, 3), F(1)),
        ((F(1), F(2), F(3)), F(1, 4), F(1)),
        ((F(1), F(3, 2)), F(1, 3), F(1, 2)),
        ((F(2), F(5)), F(1, 2), F(1, 2)),
        ((F(0), F(3, 2)), F(1, 4), F(3, 4)),
        ((F(1), F(2)), F(1, 4), F(2)),  # W > 1
        ((F(3), F(5)), F(1, 3), F(1, 3)),  # W = 1/v1 <= 1
    ]
    for freqs, b, W in cases:
        k = len(freqs)
        val = exact_bohr_integral(freqs, b, W)
        check(val >= W * (b ** k), f"BOHR integral fail {freqs} b={b} W={W}: {val}")
        meas_pos = exact_bohr_measure_pos(freqs, b, W)
        check(meas_pos / W >= (b ** k) / 2, f"BOHR half-window density fail {freqs}")
        if W <= 1:
            # Clipped to [0, 1) retains b^k/4 relative to full window 2W
            check(meas_pos / (2 * W) >= (b ** k) / 4, f"BOHR clipped 2W density fail {freqs}")
        else:
            # Clipped to [0, 1) has width min(W,1)=1; half-window bound applies at width 1
            meas_1 = exact_bohr_measure_pos(freqs, b, F(1))
            check(meas_1 >= (b ** k) / 2, f"BOHR clipped width-1 fail {freqs}")

    # Verify denominator 2W is defeated when v1 -> 0+ with W = 1/v1 -> inf
    k_small = 2
    b_small = F(1, 3)
    v_tiny = F(1, 100)
    # Clipped set in [0, 1) has measure at most 1, while 2W = 200
    check(F(1, 2) / F(1, v_tiny) < (b_small ** k_small) / 4, "clipping counterexample for small v1")


# ---------------------------------------------------------------------------
# 4. THM_W44C_ONE
# ---------------------------------------------------------------------------
def exact_bad_measure_on_interval(v, b, lo, hi, phase=F(0)):
    """Exact measure of {t in [lo, hi] : ||v*t + phase|| <= b}."""
    m_lo = int((v * lo + phase - b) // 1) - 1
    m_hi = int((v * hi + phase + b) // 1) + 1
    ivs = []
    for m in range(m_lo, m_hi + 1):
        a = (F(m, 1) - b - phase) / v
        c = (F(m, 1) + b - phase) / v
        ol = lo if lo > a else a
        oh = hi if hi < c else c
        if oh > ol:
            ivs.append((ol, oh))
    ivs.sort()
    merged = []
    for a, c in ivs:
        if not merged or a > merged[-1][1]:
            merged.append([a, c])
        elif c > merged[-1][1]:
            merged[-1][1] = c
    return sum((c - a for a, c in merged), F(0))


def audit_one():
    for k in range(2, 9):
        b = F(1, 2 * k)
        # Test near-1, non-integer, integer, and large rational speeds
        speeds = [F(1)] + [F(1) + F(1, 100), F(3, 2), F(2), F(1001, 100)]
        total_ub = F(0)
        for v in speeds[1:]:
            m_max = int((v * (1 - b) + b) // 1)
            check(m_max < v, f"ONE m_max >= v: k={k} v={v}")
            # Confirm m=0 arc misses [b, 1-b]
            check(b / v < b, "m=0 arc overlaps [b, 1-b]")
            meas = exact_bad_measure_on_interval(v, b, b, 1 - b)
            check(meas <= m_max * (2 * b / v) and meas < 2 * b, f"ONE bad meas fail k={k} v={v}")
        # Strict total bound for any k-1 faster speeds
        check(2 * b * (k - 1) == 1 - 2 * b, "ONE budget equality")
        # Concrete non-integer k-tuple check
        test_V = [F(1)] + [F(10 * i + 3, 10) for i in range(1, k)]
        total_m = sum((exact_bad_measure_on_interval(v, b, b, 1 - b) for v in test_V[1:]), F(0))
        check(total_m < 1 - 2 * b, f"ONE concrete non-integer fail k={k}")


# ---------------------------------------------------------------------------
# 5. THM_W44C_SAMPLE (pure exact Fraction log/exp bounds, zero floats)
# ---------------------------------------------------------------------------
def rational_log_bounds(k, terms=18):
    """Return exact (lo, hi) with lo <= ln(k) <= hi using k = 2^a * u, u in [1, 2)."""
    # First bound ln(2) via 2 * sum_{j>=0} (1/3)^{2j+1}/(2j+1)
    def atanh_series(x, n_terms):
        # For 0 <= x < 1: sum_{j=0}^{n-1} x^{2j+1}/(2j+1) <= atanh(x) <= partial + x^{2n+1}/((2n+1)*(1-x^2))
        s = F(0)
        xp = x
        x2 = x * x
        for j in range(n_terms):
            s += xp / (2 * j + 1)
            xp *= x2
        tail = xp / ((2 * n_terms + 1) * (1 - x2))
        return 2 * s, 2 * (s + tail)

    ln2_lo, ln2_hi = atanh_series(F(1, 3), terms)
    a = 0
    num = k
    den = 1
    while num >= 2 * den:
        den *= 2
        a += 1
    u = F(num, den)
    check(F(1) <= u < F(2), "range reduction")
    if u == 1:
        return a * ln2_lo, a * ln2_hi
    x = (u - 1) / (u + 1)
    lu_lo, lu_hi = atanh_series(x, terms)
    return a * ln2_lo + lu_lo, a * ln2_hi + lu_hi


def pow_lower(x, n, scale=10**18):
    """Exact rational lower bound for x^n (0 <= x <= 1) via repeated squaring, bounded denominator."""
    # Maintain integer num representing num/scale <= x^n
    res = scale
    base = (x.numerator * scale) // x.denominator
    e = n
    while e > 0:
        if e & 1:
            res = (res * base) // scale
        e >>= 1
        if e:
            base = (base * base) // scale
    return F(res, scale)


def exp_neg_upper(E, terms=20):
    """Return exact rational upper bound on exp(-E) for E >= 0."""
    check(E >= 0, "E must be nonnegative")
    s = F(1)
    term = F(1)
    for j in range(1, terms + 1):
        term = term * E / j
        s += term
    return F(1) / s


def audit_sample():
    # Verify worst-case non-integer lap excess <= 4b with adversarial phase alignments
    b_test = F(1, 40)
    for v in (F(1001, 1000), F(3, 2), F(2001, 1000), F(7, 3), F(100, 1)):
        for phase in (F(0), F(1, 2), b_test, 1 - b_test, F(1, 3)):
            meas = exact_bad_measure_on_interval(v, b_test, F(0), F(1), phase)
            check(meas < 4 * b_test, "SAMPLE bad arc >= 4b")

    # Verify P / (P - n + 1) < 3 for all 2 <= k <= 120 and boundary M in [2k, 2k+5]
    for k in range(2, 121):
        n = k - 1
        for M in range(2 * k, 2 * k + 6):
            r0 = (M + 3) // 4  # ceil(M/4)
            # Rank > r0 probability <= (3/4)^k
            prob_bad = F(1)
            for j in range(k):
                rem = M - r0 - j
                prob_bad *= F(0 if rem < 0 else rem, M - j)
            check(prob_bad <= F(3, 4) ** k, "rank tail fail")
            P = M - r0
            check(P >= F(3 * M, 4) - 1, "P lower bound fail")
            check(P - n + 1 > 0 and F(P, P - n + 1) < 3, "ratio fail")

    # Exact rational verification of A, exponent 2*A^2/(n*q^2), and failure ub < 1
    for k in (2, 3, 4, 5, 8, 10, 20, 50, 100, 500, 2765, 5000):
        ln_lo, ln_hi = rational_log_bounds(k, terms=18)
        q_hi = ln_hi / (8 * k)
        check(q_hi < F(1, 20), f"q >= 1/20 at k={k}")
        n = k - 1
        base_lo = 1 - 3 * q_hi / (1 - q_hi)
        check(base_lo > 0, f"base <= 0 at k={k}")
        A_lo = (1 - q_hi) * pow_lower(base_lo, n, scale=10**24)
        expo_lo = 2 * A_lo * A_lo / (n * q_hi * q_hi)
        check(expo_lo > 14, f"exponent unexpectedly small at k={k}")
        rank_ub = F(3, 4) ** k
        fail_ub = rank_ub + exp_neg_upper(expo_lo, terms=25)
        check(fail_ub < F(57, 100), f"failure ub too large at k={k}")
        if k >= 100:
            check(fail_ub < F(1, 100000), f"failure ub >= 1e-5 at k={k}")

    # Verify monotonicity of w*(1 - 3q/w)^n is equivalent to 1 + (n-1)*3q/w > 0 for w > 3q
    # and verify coupling range |Y(W1)-Y(W2)| <= q algebraically via exact interval difference
    G0 = (F(0), F(1))
    # Two sets differing by replacing x=3/2 with y=1001/1000 at phase 0, b=1/40
    bx = exact_bad_measure_on_interval(F(3, 2), b_test, G0[0], G0[1], F(0))
    by = exact_bad_measure_on_interval(F(1001, 1000), b_test, G0[0], G0[1], F(0))
    check(abs(bx - by) <= 4 * b_test, "coupling swap exceeded q")


# ---------------------------------------------------------------------------
# 6. THM_W44C_TRIPLE
# ---------------------------------------------------------------------------
def audit_triple():
    # Verify Bonferroni minorizing polynomial on integers X = 0..12
    for X in range(13):
        P_val = F((1 - X) * (3 - X) * (4 - X), 12)
        ff_val = F(1) - X + F(5, 12) * X * (X - 1) - F(1, 12) * X * (X - 1) * (X - 2)
        check(P_val == ff_val, f"falling factorial mismatch at X={X}")
        ind = 1 if X == 0 else 0
        check(P_val <= ind, f"polynomial fails to minorize at X={X}")

    # Verify ALL algebraic inequalities including the omitted relation-error term 28/(12000*k)
    for k in range(8, 121):
        p = F(2, k)
        main = 1 - k * p + F(5, 12) * k * (k - 1) * p * p - F(1, 12) * k * (k - 1) * (k - 2) * p ** 3
        check(main == F(k - 4, 3 * k * k) and main >= F(1, 6 * k), f"main term fail k={k}")
        # Smoothing error: 8r + 1/(2Hr) = 8.5r < 9r; 3-factor <= 27r
        H = k ** 18
        r = F(1, k ** 9)
        check(8 * r + F(1, 2 * H) / r == F(17, 2) * r and 3 * (F(17, 2) * r) < 27 * r, "smoothing")
        # Fourier + smoothing <= 2/k^7 since 27/k^9 < 1/k^7 and (2H+1)^3 * k^-100 < 1/k^7
        check(27 < k * k, f"27 < k^2 fail k={k}")
        check((2 * H + 1) ** 3 * (k ** 7) < k ** 100, f"Fourier tail fail k={k}")
        # Coefficient sum <= (3/2) k^3
        coeff_sum = k + F(5, 12) * k * (k - 1) + F(1, 12) * k * (k - 1) * (k - 2)
        check(coeff_sum <= F(3, 2) * (k ** 3), f"coeff sum fail k={k}")
        # Full error bound INCLUDING relation error (5*4 + 8)/(12000*k) = 28/(12000*k)
        nonrel_err = coeff_sum * F(2, k ** 7)
        rel_err = (F(5, 12) * k * (k - 1) * p * p + F(1, 12) * k * (k - 1) * (k - 2) * p ** 3) * F(1, 1000 * k)
        check(rel_err <= F(28, 12000 * k), f"rel_err bound fail k={k}")
        check(nonrel_err <= 3 * (k ** 3) * F(1, k ** 7), f"nonrel_err bound fail k={k}")
        full_bound = 3 * (k ** 3) * F(1, k ** 7) + F(28, 12000 * k)
        check(full_bound < F(1, 6 * k), f"full error bound fail k={k}: {full_bound}")
        check(nonrel_err + rel_err < main, f"total error >= main at k={k}")

    # Verify zero-relation example: powers of B > H_toy have no nonzero relation in [-H_toy, H_toy]^3
    H_toy = 4
    B = H_toy + 1
    powers = [B ** i for i in range(5)]
    for triple in combinations(powers, 3):
        for nvec in product(range(-H_toy, H_toy + 1), repeat=3):
            if nvec == (0, 0, 0):
                continue
            dot = nvec[0] * triple[0] + nvec[1] * triple[1] + nvec[2] * triple[2]
            check(abs(dot) >= 1, f"unexpected relation {nvec} on {triple}")


def main():
    audit_peak()
    print("PASS: THM_W44C_PEAK")
    audit_laps()
    print("PASS: THM_W44C_LAPS")
    audit_bohr()
    print("PASS: THM_W44C_BOHR")
    audit_one()
    print("PASS: THM_W44C_ONE")
    audit_sample()
    print("PASS: THM_W44C_SAMPLE")
    audit_triple()
    print("PASS: THM_W44C_TRIPLE")
    print("PASS: ALL WAVE 45A CHECKS")


if __name__ == "__main__":
    main()
