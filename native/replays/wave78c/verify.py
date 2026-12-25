"""Wave 78C exact rational verifier (zero floats, zero asserts, strict AST).

Verifies exact phase ladder, Test I ceiling normalization, untrimmed vs
fixed-margin gap-width ratios, K_gap invariant (without extra s factor),
multigrid floor transitions (including N=25 -> 9/11 > 809/1000 and N>=100),
elementary Lipschitz interval-hit bounds, near-extremal high-tail divisor/prime
bounds, strict vs weak clearance separation (incl. THM_MISSING_1_D at N=k),
Haar valuation tail masses, theorem-normalized B_T, small-index return kills,
and finite oracle checks.
"""
from fractions import Fraction
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError as exc:
    if exc.name != "oracle":
        raise
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(cond, message):
    if not cond:
        raise ValueError(message)


def isqrt_exact(n):
    check(isinstance(n, int) and n >= 0, "isqrt domain")
    if n < 2:
        return n
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def divisor_count(a):
    check(isinstance(a, int) and a >= 1, "divisor_count domain")
    r = isqrt_exact(a)
    total = 0
    for d in range(1, r + 1):
        if a % d == 0:
            total += 1 if d * d == a else 2
    return total


def primes_in_open_interval(lo_frac, hi_frac):
    lo = lo_frac.numerator // lo_frac.denominator + 1
    if hi_frac.numerator % hi_frac.denominator == 0:
        hi = hi_frac.numerator // hi_frac.denominator - 1
    else:
        hi = hi_frac.numerator // hi_frac.denominator
    if hi < lo:
        return []
    sieve = [True] * (hi + 1)
    sieve[0] = False
    if hi >= 1:
        sieve[1] = False
    limit = isqrt_exact(hi)
    for p in range(2, limit + 1):
        if sieve[p]:
            for m in range(p * p, hi + 1, p):
                sieve[m] = False
    return [p for p in range(max(lo, 2), hi + 1) if sieve[p]]


def nu_p(n, p):
    check(n > 0 and p >= 2, "nu_p domain")
    val = 0
    while n % p == 0:
        n //= p
        val += 1
    return val


def ceil_div_frac(k, c_frac: Fraction):
    """Exact ceil(k / c_frac) for positive int k and positive Fraction c_frac."""
    q = Fraction(k, 1) / c_frac
    return q.numerator // q.denominator + (1 if q.numerator % q.denominator else 0)


def coprime_B_T(V, c_frac: Fraction, t0: Fraction):
    """THM_COPRIME_3Q normalization: D^2 * #{u != v : D*max(u,v) <= T0*gcd(u,v)}, D=2c/|V|."""
    n = len(V)
    check(n >= 1 and c_frac > 0 and t0 > 0, "coprime_B_T domain")
    d_val = 2 * c_frac / Fraction(n, 1)
    ratio_thresh = t0 / d_val
    return 4 * c_frac * c_frac * oracle.exact_B_T(V, T=ratio_thresh)


def brute_coprime_B_T(V, c_frac: Fraction, t0: Fraction):
    """Direct ordered-pair count matching THM_COPRIME_3Q."""
    n = len(V)
    d_val = 2 * c_frac / Fraction(n, 1)
    hits = 0
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            u, v = V[i], V[j]
            if d_val * max(u, v) <= t0 * oracle.gcd(u, v):
                hits += 1
    return d_val * d_val * hits


def check_phase_boundaries_and_ceiling_norm():
    ladder = [
        ("zero", Fraction(0, 1)),
        ("half", Fraction(1, 2)),
        ("chart_51", Fraction(51, 100)),
        ("gain55", Fraction(211, 400)),
        ("two_thirds", Fraction(2, 3)),
        ("palm_3q", Fraction(3, 4)),
        ("eff_cover", Fraction(94, 125)),
        ("w76c_univ", Fraction(15061, 20000)),
        ("rat_dil_cstar", Fraction(3873307, 5045040)),
        ("w76c_r3", Fraction(159, 200)),
        ("w76c_r52", Fraction(1601, 2000)),
        ("w76c_r2", Fraction(809, 1000)),
        ("one", Fraction(1, 1)),
    ]
    for i in range(len(ladder) - 1):
        n1, v1 = ladder[i]
        n2, v2 = ladder[i + 1]
        check(v1 < v2, f"ordering failed: {n1}={v1} >= {n2}={v2}")

    c_eff = Fraction(94, 125)
    c_chart = Fraction(51, 100)
    c_star = Fraction(3873307, 5045040)
    c_3q = Fraction(3, 4)
    c_gain = Fraction(211, 400)
    c_w76c_u = Fraction(15061, 20000)
    c_w76c_r2 = Fraction(809, 1000)

    check(2 * c_eff == Fraction(1504, 1000), "2 * 94/125 == 1.504")
    check(c_eff - c_chart == Fraction(121, 500), "complement bound 121/500")
    check(Fraction(121, 500) < Fraction(1, 4), "121/500 < 1/4")
    check(Fraction(1, 1) - 2 * Fraction(121, 500) == Fraction(129, 250), "1 - 2r >= 129/250")
    check(c_chart / c_eff == Fraction(255, 376), "sigma_1/c >= 255/376")
    check(Fraction(255, 376) > Fraction(2, 3), "255/376 > 2/3")
    check((c_eff - c_chart) / c_eff == Fraction(121, 376), "comp/c <= 121/376")
    check(Fraction(121, 376) < Fraction(1, 3), "121/376 < 1/3")
    check(c_chart - c_eff / 2 == Fraction(67, 500), "Delta(94/125) = 67/500")
    check((c_chart - c_eff / 2) / c_eff == Fraction(67, 376), "Delta/c = 67/376")
    check(Fraction(67, 376) > Fraction(1, 6), "67/376 > 1/6")
    check(c_chart - c_3q / 2 == Fraction(27, 200), "Delta(3/4) = 27/200")
    check((c_chart - c_3q / 2) / c_3q == Fraction(9, 50), "Delta(3/4)/(3/4) = 9/50")
    check(c_chart - Fraction(1, 2) == Fraction(1, 100), "Delta(1) = 1/100")

    # Test I ceiling normalization: N_k = ceil(k/c) => 0 <= 2k(c/k - 1/N_k) = 2(cN_k - k)/N_k < 2c/N_k
    strict_gap_seen = False
    for c_test in [Fraction(3, 5), c_3q, c_eff]:
        c_val = Fraction(c_test)
        for k in [2, 3, 4, 17, 100, 1000, 2056]:
            n_k = ceil_div_frac(k, c_val)
            check(Fraction(1, n_k) <= c_val / Fraction(k, 1), "1/N_k <= c/k")
            check(c_val / Fraction(k, 1) < Fraction(1, 2), "c/k < 1/2 for k>=2")
            miss_ub = 2 * k * (c_val / Fraction(k, 1) - Fraction(1, n_k))
            alt_ub = 2 * (c_val * n_k - k) / Fraction(n_k, 1)
            check(miss_ub == alt_ub, "ceiling miss identity")
            check(0 <= miss_ub < 2 * c_val / Fraction(n_k, 1), "0 <= miss_ub < 2c/N_k")
            if k == 100 and c_val == c_eff:
                check(n_k == 133 and Fraction(1, n_k) < c_val / Fraction(k, 1), "strict rounding gap at k=100")
                strict_gap_seen = True
    check(strict_gap_seen, "strict rounding gap witnessed")

    # Multigrid uniform miss floor check vs bare |E| < eta*N_k/2 in Test I
    eta_ex = Fraction(1001, 10000)
    n_ex = 1000
    e_bare = 50
    floor_ex = eta_ex - 2 * Fraction(e_bare, n_ex)
    check(2 * e_bare < eta_ex * n_ex, "integer bare margin")
    check(floor_ex == Fraction(1, 10000) < 2 * c_eff / n_ex, "bare margin can fail")
    check(eta_ex - 2 * Fraction(49, n_ex) > 2 * c_eff / n_ex, "larger margin clears 2c/N_k")

    # Anchor-chart overlap refinement (THM_W78C_REGIME1_ATLAS_REFINEMENT)
    overlap_new = Fraction(1, 3) + c_chart - c_eff
    overlap_old = Fraction(1, 3) + Fraction(1, 2) - c_eff
    check(overlap_new == Fraction(137, 1500), "overlap 137/1500")
    check(overlap_old == Fraction(61, 750), "old overlap 61/750")
    check(overlap_new - overlap_old == Fraction(1, 100), "overlap gain 1/100")
    check(c_star - c_eff == Fraction(1985923, 126126000), "c_* - 94/125 exact")
    check(c_star - c_3q == Fraction(89527, 5045040), "c_* - 3/4 exact")
    check(c_w76c_u - c_eff == Fraction(21, 20000), "15061/20000 - 94/125 exact")
    check(c_w76c_r2 - c_eff == Fraction(57, 1000), "809/1000 - 94/125 exact")
    check(c_eff - c_3q == Fraction(1, 500), "94/125 - 3/4 = 1/500")

    # Untrimmed vs fixed-margin width ratios for THM_W78C_GAP_AMPLIFIER(b)
    untrimmed_ratio = (c_3q - Fraction(1, 2)) / (c_gain - Fraction(1, 2))
    check(untrimmed_ratio == Fraction(100, 11), "untrimmed ratio 100/11")
    check(untrimmed_ratio > Fraction(9, 1), "100/11 > 9")
    for delta, dp, dpp in [(Fraction(1, 1000), Fraction(1, 1000), Fraction(1, 1000)),
                           (Fraction(1, 200), Fraction(1, 200), Fraction(1, 200)),
                           (Fraction(1, 100), Fraction(1, 100), Fraction(1, 100))]:
        d_v, dp_v, dpp_v = Fraction(delta), Fraction(dp), Fraction(dpp)
        w_b = Fraction(1, 4) - d_v - dp_v
        w_g_trim = Fraction(11, 400) - d_v - dpp_v
        w_g_full = Fraction(11, 400)
        check(w_g_trim > 0 and w_b > 0, "positive trimmed widths")
        check(w_b / w_g_trim > w_b / w_g_full, "trimmed denominator gives larger ratio")
        check(w_b / w_g_full < untrimmed_ratio, "fixed-margin vs untrimmed baseline strictly < 100/11")

    # Sharp cutoff c/k < 1/(k+1) for c=94/125 iff k>=4 (k=3 gives 94/375 > 1/4)
    for k in range(1, 20):
        check((c_eff * (k + 1) < k) == (k >= 4), f"cutoff k={k}")
    check(c_eff / Fraction(3, 1) == Fraction(94, 375) and Fraction(94, 375) > Fraction(1, 4), "k=3 fails cutoff")
    check(c_eff * 2057 < 2056, "k=2056 check")

    # Branch IIb exclusion of finite grid majority & IIb-1 burst thresholds
    check(Fraction(1, 1) - (Fraction(1, 2) + Fraction(1, 100)) < Fraction(1, 2), "IIb excludes majority")
    check(Fraction(4, 1) * Fraction(1, 4) > c_eff, "at most 3 charts of mass >= 1/4 in Test I")


def check_gap_amplifier():
    # Exact K_gap invariant (s is already inside K_gap, no extra * s!)
    for k in [10, 25, 100, 500, 2056]:
        for delta in [Fraction(1, 100), Fraction(1, 20), Fraction(1, 10)]:
            for gamma in [Fraction(1, 10), Fraction(1, 5), Fraction(1, 3)]:
                for lam0 in [Fraction(1, 100), Fraction(1, 10), Fraction(1, 2)]:
                    d_v, g_v, l_v = Fraction(delta), Fraction(gamma), Fraction(lam0)
                    n_prime = (Fraction(1, 1) - g_v) * (k + 1)
                    n_p = n_prime.numerator // n_prime.denominator
                    r_frac = (Fraction(1, 2) + d_v) * (k + 1)
                    r = r_frac.numerator // r_frac.denominator
                    if Fraction(r, 1) < r_frac:
                        r += 1
                    if r >= k or n_p <= 0 or n_p >= k + 1:
                        continue
                    s = k - r
                    x_val = Fraction(r, n_p)
                    check(x_val / Fraction(r, 1) > Fraction(1, k + 1), "x/r > 1/(k+1)")
                    k_gap = (Fraction(2 * r * s * (k + 1), 1) * (Fraction(1, 1) - l_v)
                             / ((x_val * (k + 1) - r) * (2 * r - k + 1) ** 2 * l_v))
                    mid = (Fraction(2 * n_p * s * (k + 1), 1) * (Fraction(1, 1) - l_v)
                           / ((k + 1 - n_p) * (2 * r - k + 1) ** 2 * l_v))
                    check(k_gap == mid, "exact x=r/N' cancellation")
                    rhs = ((Fraction(1, 1) - g_v) * (Fraction(1, 1) - 2 * d_v) * (Fraction(1, 1) - l_v)
                           / (4 * g_v * d_v * d_v * l_v))
                    check(k_gap < rhs, f"K_gap bound failed at k={k}, d={d_v}, g={g_v}, l={l_v}")

    # Monotonicity of h(u) = 2u(1-u)/(2u-1)^2 = (1-t^2)/(2t^2) for t=2u-1 in (0,1)
    prev = None
    for num in range(51, 100):
        u_h = Fraction(num, 100)
        t_u = 2 * u_h - 1
        val = (2 * u_h * (1 - u_h)) / (t_u * t_u)
        alt = (Fraction(1, 1) - t_u * t_u) / (2 * t_u * t_u)
        check(val == alt, "h(u) identity")
        if prev is not None:
            check(val < prev, f"h(u) not strictly decreasing at {u_h}")
        prev = val

    # Family (b) K_gap bound on u in [1/2+delta, 3/4-delta']
    for delta, dp in [(Fraction(1, 100), Fraction(1, 100)),
                      (Fraction(1, 20), Fraction(1, 10)),
                      (Fraction(1, 10), Fraction(1, 10))]:
        d_fb = Fraction(delta)
        dp_fb = Fraction(dp)
        x = Fraction(3, 4) - dp_fb / 2
        g0 = dp_fb / 2
        bound_b = (Fraction(1, 1) - 4 * d_fb * d_fb) / (4 * d_fb * d_fb * dp_fb)
        for k in [50, 200, 1000]:
            lo_f = (Fraction(1, 2) + d_fb) * (k + 1)
            hi_f = (Fraction(3, 4) - dp_fb) * (k + 1)
            r_lo = lo_f.numerator // lo_f.denominator + (1 if lo_f.numerator % lo_f.denominator else 0)
            r_hi = hi_f.numerator // hi_f.denominator
            for r in [r_lo, (r_lo + r_hi) // 2, r_hi]:
                if r_lo <= r <= r_hi and r < k:
                    s = k - r
                    check(r >= 2 and 2 * r >= k and s >= 1, "Family (b) size bounds")
                    check(x * (k + 1) - r >= g0 * (k + 1), "Family (b) margin")
                    exact_b = Fraction(2 * r * s * (k + 1), 1) / ((x * (k + 1) - r) * (2 * r - k + 1) ** 2)
                    check(exact_b < bound_b, "Family (b) upper bound")

    # Family (c) gap constant at gamma=delta=1/10 and multigrid floor transitions
    g_c, d_c = Fraction(1, 10), Fraction(1, 10)
    const_c = (Fraction(1, 1) - g_c) * (Fraction(1, 1) - 2 * d_c) / (4 * g_c * d_c * d_c)
    check(const_c == Fraction(180, 1), f"expected 180, got {const_c}")
    for eta_val in [Fraction(1, 100), Fraction(1, 10), Fraction(1, 2)]:
        e_v = Fraction(eta_val)
        check(const_c * (Fraction(2, 1) - e_v) / e_v == Fraction(180, 1) * (2 - e_v) / e_v, "180(2-eta)/eta")
        check(const_c * (Fraction(1, 1) - e_v) / e_v == Fraction(180, 1) * (1 - e_v) / e_v, "180(1-eta)/eta")

    # EX_W78C_MULTIGRID_PLUS_GAP exact floor checks: fails at N=25 (9/11 > 809/1000), holds for all N>=100
    theta_r2 = Fraction(809, 1000)
    n25_p = (9 * 25) // 10
    b25 = (72 * 25) // 100
    check(n25_p == 22 and b25 == 18, "N=25 floors")
    check(Fraction(b25, n25_p) == Fraction(9, 11), "18/22 = 9/11")
    check(Fraction(9, 11) > theta_r2, "9/11 > 809/1000 at N=25")
    for n in range(100, 501):
        n_pi = (9 * n) // 10
        a0 = (8 * n) // 100
        b0 = (72 * n) // 100
        check(Fraction(b0, n_pi) <= theta_r2, f"b0/N' <= 809/1000 failed at N={n}")
        check(a0 + b0 < n - 1, f"s >= 1 failed at N={n}")
        check(Fraction(a0 + b0, n) >= Fraction(3, 5), f"delta=1/10 failed at N={n}")
    # Analytic sufficiency for all N>=100: 720*N <= 809*(0.9*N - 1) <=> 81*N >= 8090 <=> N >= 100
    check(81 * 99 < 8090 and 81 * 100 >= 8090, "analytic cutoff N>=100")


def exact_bad_measure_on_interval(f, n, a, b):
    check(b > a and n >= 3 and f > 0, "interval domain")
    rad = Fraction(1, n)
    lo_f = f * a - rad
    hi_f = f * b + rad
    j_min = lo_f.numerator // lo_f.denominator - 1
    j_max = hi_f.numerator // hi_f.denominator + 1
    segs = []
    for j in range(j_min, j_max + 1):
        l = max(a, (j - rad) / f)
        r = min(b, (j + rad) / f)
        if r > l:
            segs.append((l, r))
    if not segs:
        return Fraction(0, 1)
    segs.sort()
    cur_l, cur_r = segs[0]
    total = Fraction(0, 1)
    for l, r in segs[1:]:
        if l <= cur_r:
            if r > cur_r:
                cur_r = r
        else:
            total += cur_r - cur_l
            cur_l, cur_r = l, r
    total += cur_r - cur_l
    return total


def check_lipschitz_gap_lemma():
    for n in [4, 5, 10, 50]:
        for r in [1, 2, n // 2, n]:
            for eta in [Fraction(1, 100), Fraction(1, 4), Fraction(1, 1)]:
                eta_val = Fraction(eta)
                sigma = eta_val * Fraction(n, 4 * r)
                check(sigma <= Fraction(n, 2) - 1, "sigma <= N/2 - 1")
                check((Fraction(1, 1) + sigma) / Fraction(n, 1) <= Fraction(1, 2), "(1+sigma)/N <= 1/2")
                r0 = eta_val / Fraction(4 * r, 1)
                check(2 * r0 <= Fraction(1, 2), "2*r0 <= 1/2")

    cases = [
        (Fraction(17, 1), 10, Fraction(1, 100), Fraction(3, 100)),
        (Fraction(3, 1), 8, Fraction(1, 10), Fraction(1, 5)),
        (Fraction(101, 3), 12, Fraction(1, 1000), Fraction(7, 1000)),
        (Fraction(2, 1), 6, Fraction(1, 3), Fraction(1, 3) + Fraction(1, 100)),
        (Fraction(25, 2), 15, Fraction(2, 7), Fraction(2, 7) + Fraction(1, 30)),
        (Fraction(1, 1), 10, Fraction(1, 5), Fraction(2, 5)),
        (Fraction(7, 2), 10, Fraction(-1, 20), Fraction(1, 20)),
    ]
    for f, n, a, b in cases:
        f_val = Fraction(f)
        meas = exact_bad_measure_on_interval(f_val, n, a, b)
        length = Fraction(b - a)
        bound = 2 * length / Fraction(n, 1) + Fraction(2 * (n + 2), 1) / (f_val * n * n)
        check(meas <= bound, f"bad measure bound failed: {meas} > {bound}")

    # End-to-end check on S={1,2}, N=4, F={f} (integer F -> p_N > 0 on R/Z)
    S = [1, 2]
    N = 4
    eta: Fraction = oracle.exact_p_N(S, N)
    check(eta == Fraction(1, 4), f"exact_p_N([1,2],4) = {eta}")
    r, s = len(S), 1
    thresh = Fraction(4 * r * s * (N + 2), 1) / (eta * N * (N - 2 * s))
    f = ((thresh.numerator // thresh.denominator) + 1) * max(S)
    check(Fraction(f, max(S)) > thresh, "gap strictly exceeds threshold")
    check(oracle.exact_p_N(S + [f], N) > 0, "p_N(S U {f}) > 0")
    check(oracle.exact_L(S + [f])[0] > Fraction(1, N), "L(S U {f}) > 1/N")


def check_near_extremal_high_tail():
    for a in range(1, 2001):
        check(divisor_count(a) <= 2 * isqrt_exact(a), f"tau({a}) > 2*isqrt")

    for n in [2, 3, 5, 10]:
        n8 = n ** 8
        target_sq = Fraction(4, n ** 6)
        samples = [
            (n8 + 1, 1), (n8 + 1, n), (n8 + 17, n ** 9),
            (1, n8 + 1), (n, n8 + 1), (n ** 9, n8 + 1),
            (n ** 4, n8 + 3), (n ** 10, 7),
        ]
        for a, b in samples:
            m1 = min(Fraction(1, b * b), Fraction(n * n, a * a))
            m2 = min(Fraction(n * n, a), Fraction(n, b))
            check(Fraction(4 * a, 1) * m1 <= 4 * m2, "4a*m1 <= 4*m2")
            check(4 * m2 < target_sq, f"high-tail bound failed at n={n}, a={a}, b={b}")
            if a <= 2000:
                t = divisor_count(a)
                check(Fraction(t * t, 1) * m1 < target_sq, "exact tau bound failed")

    for n in [3, 4, 10, 256, 1000]:
        check(2 * n + n // 256 < n * n and 2 < n, "odd multiple bounds")

    delta = Fraction(1, 20)
    for n in [1000, 3000]:
        ps = primes_in_open_interval((2 + delta / Fraction(2, 1)) * n, (2 + delta) * n)
        check(len(ps) > 0, f"primes exist at n={n}")
        for p in ps:
            check(p > 2 * n and Fraction(1, p) < delta, "prime strip conditions")
        check(ps[0] * ps[0] > 4 * n * n, "p1*p2 > 4n^2 > n^2")
    check(Fraction(2, 1) + Fraction(1, 256) < 3, "2 + 1/256 < 3")


def check_strict_vs_weak_and_valuations():
    # Strict vs weak clearance separation on V=[k] (L == 1/(k+1), p_{k+1} == 0, NOT L < 1/(k+1))
    for k in [3, 10, 16, 20]:
        V = list(range(1, k + 1))
        lv = oracle.exact_L(V)[0]
        check(lv == Fraction(1, k + 1), f"L([1..{k}]) == 1/(k+1)")
        check(not (lv < Fraction(1, k + 1)), "V=[k] is weak failure, not strict")
        check(oracle.exact_p_N(V, k + 1) == 0, f"p_{{k+1}}([1..{k}]) == 0")
        check(oracle.exact_k_eff(V) <= k, "k_eff <= k")
        r3 = max(nu_p(v, 3) for v in V)
        check(sum(1 for v in V if nu_p(v, 3) == r3) <= k // 2, f"nu_3 top <= k/2 at k={k}")
        if k >= 16:
            r2 = max(nu_p(v, 2) for v in V)
            check(sum(1 for v in V if nu_p(v, 2) >= r2 - 2) <= k // 2, f"nu_2 top 3 <= k/2 at k={k}")
        even_lcm = 1
        for v in V:
            if v % 2 == 0:
                even_lcm = oracle.lcm(even_lcm, v // 2)
        check(even_lcm >= 2 ** (k // 2 - 1), f"even lcm bound at k={k}")

    # THM_MISSING_1_D applied at N=k (targeting 1/(k+1)): V=[2,3,4,5], k=4, 1 notin V, m=1, 4m=4<=4
    V_miss1 = [2, 3, 4, 5]
    check(len(V_miss1) == 4 and 1 not in V_miss1, "V_miss1 setup")
    m_out = sum(1 for v in V_miss1 if v > 4)
    check(m_out == 1 and 4 * m_out <= 4, "THM_MISSING_1_D at N=k=4")
    check(oracle.exact_p_N(V_miss1, 5) > 0 and oracle.exact_L(V_miss1)[0] > Fraction(1, 5), "p_5 > 0")

    # Haar mass on K: Haar({nu_2 >= m}) = 2^{-m} for m>=0
    acc = Fraction(0, 1)
    for m in range(10):
        shell_mass = Fraction(1, 2 ** (m + 1))
        check(Fraction(1, 1) - acc == Fraction(1, 2 ** m), f"Haar tail >= {m}")
        acc += shell_mass

    # EX_W76A_SMALL and EX_W76A_FOUR
    check(oracle.exact_L([1])[0] == Fraction(1, 2), "L({1}) = 1/2")
    check(oracle.exact_L([1, 2])[0] == Fraction(1, 3), "L({1,2}) = 1/3")
    check(oracle.exact_L([1, 3, 12, 25, 30, 48, 76])[0] == Fraction(22, 73), "EX_W76A_FOUR L=22/73")

    # Test I k_eff bound on sample sets with N_k = ceil(k / (94/125))
    c_eff = Fraction(94, 125)
    for k in [4, 12, 20]:
        V = list(range(1, k + 1))
        n_k = ceil_div_frac(k, c_eff)
        check(k <= c_eff * n_k, "k <= (94/125) N_k")
        check(2 * oracle.exact_k_eff(V) <= Fraction(1504, 1000) * n_k, "2 k_eff <= 1.504 N_k")

    # EX_W78C_COPRIME_PLUS_AP with THM_COPRIME_3Q normalized B_T
    S = [19, 23, 29, 31, 37, 41]
    k = 10
    r = len(S)
    c_probe = Fraction(3, 5)
    t0_probe = Fraction(2, 1)
    check(Fraction(r, k + 1) == Fraction(6, 11), "r/(k+1) = 6/11")
    check(Fraction(211, 400) < Fraction(6, 11) < Fraction(3, 4), "6/11 in (0.5275, 0.75)")
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            check(oracle.gcd(S[i], S[j]) == 1, "S pairwise coprime")
    # On S: D = 2*(3/5)/6 = 1/5, T0/D = 10 < 19, so B_2(S) = 0
    bt_S = coprime_B_T(S, c_probe, t0_probe)
    check(bt_S == brute_coprime_B_T(S, c_probe, t0_probe), "coprime_B_T matches brute force on S")
    check(bt_S == 0, "B_2(S) = 0 in THM_COPRIME_3Q normalization")
    for M in [100, 1000]:
        F = [M * j for j in range(1, 5)]
        V = S + F
        bt_V = coprime_B_T(V, c_probe, t0_probe)
        check(bt_V == brute_coprime_B_T(V, c_probe, t0_probe), "coprime_B_T matches brute force on V")
        # On V: D = 2*(3/5)/10 = 3/25, T0/D = 50/3 in (4, 19), so exactly the 12 ordered internal pairs of F count:
        expected_bt = Fraction(4, 1) * c_probe * c_probe * Fraction(12, 100)
        check(bt_V == expected_bt, f"B_2(V) = {expected_bt} independent of M={M}, got {bt_V}")
        check(oracle.exact_L(V)[0] > Fraction(1, k + 1), f"L(V) > 1/11 at M={M}")

    # EX_W78C_SMALL_INDEX_KILL: both W_rho and explicit Wave 76C Step 4 index bound
    rho = Fraction(2, 5)
    c_cut = Fraction(2, 5)
    for N in [10, 15, 25, 40]:
        upper_a = (c_cut * N).numerator // (c_cut * N).denominator
        upper_j = (rho * N).numerator // (rho * N).denominator
        A = set(range(1, upper_a + 1))
        for j in range(2, upper_j + 1):
            check(j in A, f"j={j} in A at N={N}")
            for a in range(1, j):
                if oracle.gcd(a, j) == 1:
                    for x in [Fraction(1, 100), Fraction(1, 5), rho - Fraction(1, 100)]:
                        x_val = Fraction(x)
                        t = (Fraction(a, 1) + x_val / Fraction(N, 1)) / Fraction(j, 1)
                        d = oracle.dist_to_int(j * t)
                        check(d == x_val / Fraction(N, 1) and d < rho / Fraction(N, 1) and d < Fraction(1, N),
                              "W_rho small-index kill")
    # Wave 76C Step 4 explicit index bound check: c_G=1/2, eps_G=1/8, K=2, Q=1 => j <= floor(N/96)
    c_g, eps_g, K_val, Q_val = Fraction(1, 2), Fraction(1, 8), 2, 1
    j_lim_frac = c_g * eps_g / Fraction(2 * (K_val + 1), 1)
    check(j_lim_frac == Fraction(1, 96), "explicit Step 4 ratio 1/96")
    check(2 * eps_g < Fraction(1, 2), "2*eps_G < 1/2")
    N_s4 = 400
    j_top = (j_lim_frac * N_s4).numerator // (j_lim_frac * N_s4).denominator
    c_s4 = Fraction(1, 50)  # c_s4 > 1/96
    check(c_s4 > j_lim_frac, "c_s4 > c_G eps_G/(2(K+1))")
    A_s4 = set(range(1, (c_s4 * N_s4).numerator // (c_s4 * N_s4).denominator + 1))
    for j in range(2 * Q_val, j_top + 1):
        check(j in A_s4, f"Step 4 j={j} in A_s4")
        t_s4 = (Fraction(1, 1) + (2 * eps_g) / Fraction(N_s4, 1)) / Fraction(j, 1)
        check(oracle.dist_to_int(j * t_s4) <= 2 * eps_g / Fraction(N_s4, 1) < Fraction(1, 2 * N_s4),
              "Step 4 kill")

    # Single-band trivial baseline (not a W_rho return)
    for R, M in [(2, 100), (3, 77), (5, 41)]:
        B = [M, M + 1, (R * M + M) // 2, R * M]
        t = Fraction(1, (R + 1) * M)
        min_d = min(oracle.dist_to_int(v * t) for v in B)
        check(min_d >= Fraction(1, R + 1), f"trivial single-band lower bound failed at R={R}")


def main():
    check_phase_boundaries_and_ceiling_norm()
    check_gap_amplifier()
    check_lipschitz_gap_lemma()
    check_near_extremal_high_tail()
    check_strict_vs_weak_and_valuations()
    print("WAVE 78C VERIFIER PASSED: all exact rational checks and oracle tests green.")


if __name__ == "__main__":
    main()
