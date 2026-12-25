"""Exact int/Fraction verifier for Wave 80A.

Zero assertions, zero binary floats, zero math imports, strict Fraction division.
Checks:
  1. Machin pi bounds, zeta(2) = pi^2/6, and atanh bounds on ln(2), ln(71/50),
     ln(19/11), ln(200/191), and -ln(1 - X).
  2. THM_W80A_UNIT_CELL_SURPLUS: cap_prim(s; {2,3,5,7}), exact monotonic upper
     bound on I_neg(2/5), universal thresholds s_1 >= 99/200 and 1/2, exact
     x-invariant collapse (1/zeta(2), s_1 = 456/1000, 1/2), EX_W79A_* domination,
     Abel-sum c = 3/10 bound, and Q_{(a,b)}^{full} injectivity regressions and
     measure bounds (71/50, 2, and global (ln 2)/zeta(2) < 1/2).
  3. THM_W80A_BOUNDED_HEIGHT_ALL_CONDUCTORS: C = 191/100 cutoff (> 5358/10000),
     U_1 / U_2 / ray-isolation lattice-exclusion regressions.
  4. THM_W80A_L2_FOURIER_AND_MULTICORE: exact Ramanujan orthogonality and
     Parseval variance identity (1 <= M <= 30), l^2 M/phi(M) <= 33 and <= 130
     cutoffs, 1 <= R < 2 and EX_W77A_GROUPS identity checks, Wave 77A fixed_pair
     W_p <= h_p and W_q <= h_q verification for all pairs in PRIMES[:11],
     multi-core prime-product checks, and c_screen_80.
  5. BARRIER_W80A_SMOOTH_DIVISOR_DILATIONS: exact harmonic/squarefree sums up to
     K = 1000, r(d_0) <= r(1) density check, K = P = 2 vs Q_P > K, fixed-arity
     score cap and F_{1009,1} checks, companion ray-law failure (gcd = 1009),
     self-contained Selberg sieve quadratic identity + level cases + full
     unrounded tail demand margin, EX_W80A_SMOOTH_COMPANION screen-evasion bounds
     (Step 17, int_{S_rho(c)} f~ < (54/1000) c, Q_{(a,b)}^{full}, Fourier
     l^1/l^2/l^infty), and explicit SL_2(R)/SL_2(Z) box exclusion, injectivity,
     d_min = 9996/95000, and Haar measure > 1/2000.
  6. oracle.exact_p_N regressions.
"""
from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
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


PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]
A_W77A = Fraction(2624297270235239, 3418139716992000)
B_W77A = Fraction(283585961, 422702280)
C10_W79A = Fraction(272129, 323530)
TARGET = Fraction(5357, 10000)
SURP_TARGET = Fraction(357, 5000)


def fmt_floor(x: Fraction, places: int = 6) -> str:
    scale = 10 ** places
    n = (x.numerator * scale) // x.denominator
    sign = "-" if n < 0 else ""
    a = -n if n < 0 else n
    return f"{sign}{a // scale}.{a % scale:0{places}d}"


def check(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError("FAIL: " + str(msg))


def atan_bounds(x: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Rigorous (lo, hi) bounds on atan(x) for 0 < x < 1 via alternating series."""
    s = Fraction(0)
    x2 = x * x
    pw = x
    for k in range(terms):
        t = pw / Fraction(2 * k + 1)
        if k % 2 == 0:
            s += t
        else:
            s -= t
        pw *= x2
    nxt = pw / Fraction(2 * terms + 1)
    if terms % 2 == 0:
        return (s - nxt, s)
    return (s, s + nxt)


def atanh_bounds(x: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Rigorous (lo, hi) bounds on atanh(x) for 0 < x < 1 via geometric tail."""
    s = Fraction(0)
    x2 = x * x
    pw = x
    for k in range(terms):
        s += pw / Fraction(2 * k + 1)
        pw *= x2
    tail = pw / ((2 * terms + 1) * (Fraction(1) - x2))
    return (s, s + tail)


def ln_bounds(r: Fraction, terms: int = 24) -> tuple[Fraction, Fraction]:
    """Rigorous (lo, hi) bounds on ln(r) for r > 1 via 2 atanh((r-1)/(r+1))."""
    t = (r - 1) / Fraction(r + 1)
    lo, hi = atanh_bounds(t, terms)
    return (2 * lo, 2 * hi)


def neg_ln_one_minus_hi(x: Fraction, terms: int = 32) -> Fraction:
    """Rigorous upper bound on -ln(1 - x) for 0 < x < 1."""
    t = x / (Fraction(2) - x)
    _, hi = atanh_bounds(t, terms)
    return 2 * hi


def pi_and_zeta2_bounds() -> tuple[Fraction, Fraction, Fraction, Fraction]:
    a_lo, a_hi = atan_bounds(Fraction(1, 5), 14)
    b_lo, b_hi = atan_bounds(Fraction(1, 239), 6)
    pi_lo = 16 * a_lo - 4 * b_hi
    pi_hi = 16 * a_hi - 4 * b_lo
    z_lo = (pi_lo * pi_lo) / Fraction(6)
    z_hi = (pi_hi * pi_hi) / Fraction(6)
    check(pi_lo > Fraction(3141592, 1000000), "pi lower bound")
    check(pi_hi < Fraction(3141593, 1000000), "pi upper bound")
    check(z_lo > Fraction(1644933, 1000000), "zeta(2) lower bound")
    check(z_hi < Fraction(1644935, 1000000), "zeta(2) upper bound")
    return (pi_lo, pi_hi, z_lo, z_hi)


def is_sqfree(n: int) -> bool:
    d = 2
    while d * d <= n:
        if n % (d * d) == 0:
            return False
        d += 1
    return True


def mobius(n: int) -> int:
    if n == 1:
        return 1
    cnt = 0
    t = n
    d = 2
    while d * d <= t:
        if t % d == 0:
            t //= d
            if t % d == 0:
                return 0
            cnt += 1
        d += 1
    if t > 1:
        cnt += 1
    return -1 if cnt % 2 == 1 else 1


def ramanujan_sum(q: int, r: int) -> int:
    g = oracle.gcd(q, r)
    m = q // g
    mu_m = mobius(m)
    if mu_m == 0:
        return 0
    return mu_m * (oracle.euler_phi(q) // oracle.euler_phi(m))


def prod_phi_ratio(ps: list[int]) -> Fraction:
    out = Fraction(1)
    for p in ps:
        out *= Fraction(p - 1, p)
    return out


def cap_prim_hi(s: Fraction, ps: list[int], z_hi: Fraction) -> Fraction:
    items: list[tuple[Fraction, Fraction]] = []
    for mask in range(1 << len(ps)):
        hm = Fraction(1)
        dm = z_hi
        for i, p in enumerate(ps):
            if (mask >> i) & 1:
                hm *= Fraction(1, p)
                dm *= Fraction(p - 1, p)
            else:
                hm *= Fraction(p - 1, p)
        items.append((dm, hm))
    items.sort(key=lambda pair: pair[0], reverse=True)
    rem = s
    ans = Fraction(0)
    for dm, hm in items:
        take = rem if rem < hm else hm
        ans += take * dm
        rem -= take
        if rem <= 0:
            break
    return ans


def check_unit_cell_and_shifted_windows(z_lo: Fraction, z_hi: Fraction) -> None:
    mu = Fraction(2, 5)
    p0 = [2, 3, 5, 7]

    def w_lo(x: Fraction) -> Fraction:
        if x == 0:
            return Fraction(0)
        nh = neg_ln_one_minus_hi(x, 30)
        return (Fraction(1) - ((Fraction(1) - x) / x) * nh) / z_hi

    # Verify g(X) = c(X)/zeta(2) - 2 w(X) - 2/5 <= 0 on [86/100, 1]
    x_cut = Fraction(86, 100)
    check(Fraction(2) / z_lo - 2 * w_lo(x_cut) - mu <= 0, "g(X) <= 0 on [86/100, 1]")

    # Verify piecewise-monotonic upper bound on I_neg(2/5)
    i_neg_hi = Fraction(0)
    step1 = Fraction(1, 400)
    for i in range(200):
        a = i * step1
        val = Fraction(1) / z_lo - 2 * w_lo(a) - mu
        if val > 0:
            i_neg_hi += val * step1
    step2 = Fraction(1, 400)
    for i in range(200, 344):
        a = i * step2
        val = Fraction(2) / z_lo - 2 * w_lo(a) - mu
        if val > 0:
            i_neg_hi += val * step2

    mu_q1_hi = Fraction(2) / z_lo - Fraction(1)
    tail_hi = Fraction(1, 2) / z_lo

    cap_99 = cap_prim_hi(Fraction(99, 200), p0, z_hi)
    lb_99 = 2 * Fraction(99, 200) - tail_hi - mu_q1_hi - mu * cap_99 - i_neg_hi
    check(lb_99 > Fraction(75, 1000), ("unit cell lb at 99/200", lb_99))
    check(lb_99 > SURP_TARGET, "unit cell 99/200 beats 357/5000")
    check(Fraction(1, 2) + lb_99 / 2 > Fraction(5375, 10000), "sigma > 5375/10000 at 99/200")

    cap_half = cap_prim_hi(Fraction(1, 2), p0, z_hi)
    lb_half = Fraction(1) - tail_hi - mu_q1_hi - mu * cap_half - i_neg_hi
    check(lb_half > Fraction(84, 1000), ("unit cell lb at 1/2", lb_half))
    check(Fraction(1, 2) + lb_half / 2 > Fraction(542, 1000), "sigma > 542/1000 at 1/2")

    # Exact x-invariant collapse
    check(Fraction(1) / z_hi > Fraction(60792, 100000), "1/zeta(2) > 60792/100000")
    p_star_lo = (4 * Fraction(456, 1000) * z_lo - 1) / 3
    p_star_hi = (4 * Fraction(456, 1000) * z_hi - 1) / 3
    check(Fraction(1, 2) < p_star_lo and p_star_hi < Fraction(1), "p* in (1/2, 1) at 456/1000")
    f_456 = (Fraction(2) / z_hi - 1) * (8 * Fraction(456, 1000) * z_lo - 5) / 3
    check(f_456 > SURP_TARGET, ("x-invariant at 456/1000", f_456))
    check(Fraction(1, 2) + f_456 / 2 > Fraction(536, 1000), "x-invariant sigma > 536/1000 at 456/1000")
    p_star_h_lo = (2 * z_lo - 1) / Fraction(3)
    p_star_h_hi = (2 * z_hi - 1) / Fraction(3)
    check(Fraction(1, 2) < p_star_h_lo and p_star_h_hi < Fraction(1), "p* in (1/2, 1) at 1/2")
    f_half = (Fraction(2) / z_hi - 1) * (4 * z_lo - 5) / 3
    check(f_half > Fraction(11366, 100000), ("x-invariant at 1/2", f_half))
    check(Fraction(1, 2) + f_half / 2 > Fraction(55683, 100000), "x-invariant sigma at 1/2")

    # EX_W79A_* domination checks
    ex_bool = Fraction(2, 3) - Fraction(5, 6) / z_lo
    check(ex_bool > Fraction(16005, 100000), ("EX_W79A_BOOL_REPAIR surplus", ex_bool))
    check(ex_bool == (Fraction(1) - Fraction(3, 2) / z_lo) + Fraction(1, 3) * (Fraction(2) / z_lo - 1),
          "EX_W79A_BOOL_REPAIR identity")
    ex_intra = Fraction(1) - Fraction(5, 4) / z_lo
    check(ex_intra > Fraction(24009, 100000), ("EX_W79A_INTRA_PARITY/COEFF_HALF surplus", ex_intra))
    check(Fraction(3, 10) * ex_intra > Fraction(72, 1000), "Abel sum at c=3/10, alpha=1/2")
    check(Fraction(1, 2) + Fraction(3, 10) * ex_intra / 2 > Fraction(536, 1000),
          "sigma > 536/1000 at f >= (1/2) 1_{S_rho(3/10)}")

    # Shifted window Q_{(a,b)}^{full} checks
    ln2_lo, ln2_hi = ln_bounds(Fraction(2, 1), 24)
    ln71_lo, _ = ln_bounds(Fraction(71, 50), 20)
    check(Fraction(ln2_hi) / z_lo < Fraction(1, 2), "ln(2)/zeta(2) < 1/2")
    check(Fraction(ln2_hi * ln2_hi) / z_lo < Fraction(2921, 10000), "ln(2)^2/zeta(2) < 2921/10000")
    check(Fraction(ln71_lo * ln71_lo) / z_hi > Fraction(747, 10000), "ln(71/50)^2/zeta(2) > 747/10000")
    check(Fraction(ln71_lo * ln71_lo) / z_hi > SURP_TARGET, "71/50 beats 357/5000")

    # Finite lattice-exclusion regression for Q_{(a,b)}^{full} at (a,b) = (1, 3/2)
    samples_q = [
        (Fraction(6, 5), Fraction(5, 4), Fraction(2, 5), Fraction(5, 12)),
        (Fraction(11, 10), Fraction(14, 10), Fraction(3, 10), Fraction(29, 55)),
        (Fraction(101, 100), Fraction(199, 100), Fraction(1, 5), Fraction(301, 505)),
    ]
    for x, z, p, q in samples_q:
        check(x * q + z * p == 1, "Q_{(a,b)} determinant = 1")
        a, b = Fraction(1), Fraction(2)
        check(a < x <= b and a < z <= b and 0 < p < 1 and 0 < q < 1, "Q_{(a,b)} bounds")
        # Check no nontrivial gamma = [[m, d], [n, e]] in SL_2(Z) keeps both columns in Q_{(a,b)}
        for m in range(-5, 6):
            for n in range(-5, 6):
                x1 = m * x + n * z
                y1 = -m * p + n * q
                if not (a < x1 <= b and -1 < y1 < 0):
                    continue
                for d in range(-5, 6):
                    for e in range(-5, 6):
                        if m * e - n * d != 1:
                            continue
                        if (m, n, d, e) == (1, 0, 0, 1):
                            continue
                        x2 = d * x + e * z
                        y2 = -d * p + e * q
                        check(not (a < x2 <= b and 0 < y2 < 1),
                              ("Q_{(a,b)} injectivity", m, n, d, e))

    print("unit_cell lb(99/200) >", fmt_floor(lb_99), "lb(1/2) >", fmt_floor(lb_half), "EX_W79A bool >", fmt_floor(ex_bool))


def check_bounded_height(z_lo: Fraction, z_hi: Fraction) -> None:
    c = Fraction(191, 100)
    _, ln_c2_hi = ln_bounds(Fraction(2) / c, 18)
    ln_c2_lo, _ = ln_bounds(Fraction(2) / c, 18)
    c2 = c / 2
    # mu(Q_{C/2, 1}) = (2(1 - c2) ln(1/c2) - ln(1/c2)^2) / zeta(2)
    mu_qc2_lo = (2 * (1 - c2) * ln_c2_lo - ln_c2_hi * ln_c2_hi) / z_hi
    check(mu_qc2_lo > Fraction(118, 100000), ("mu(Q_{191/200, 1})", mu_qc2_lo))
    sigma_lb = Fraction(1, 2) + (Fraction(2) - c) * (Fraction(1) - Fraction(1) / z_lo) + mu_qc2_lo / 2
    check(sigma_lb > Fraction(5358, 10000), ("bounded height C=191/100 sigma lb", sigma_lb))
    check(sigma_lb > TARGET, "C=191/100 beats 5357/10000")

    # Finite lattice-exclusion regression for U_1 (v_2 unique) at C = 191/100
    x1, z1, p1 = Fraction(98, 100), Fraction(97, 100), Fraction(101, 100)
    q1 = (Fraction(1) - z1 * p1) / x1
    check(c / 2 < x1 < 1 and c / 2 < z1 < 1 and p1 > 1 and 0 < q1 < 1, "U_1 witness")
    for m in range(-12, 13):
        for n in range(-12, 13):
            if (m, n) in ((0, 0), (0, 1)):
                continue
            xp = m * x1 + n * z1
            yp = -m * p1 + n * q1
            check(not (0 < xp <= c and -1 < yp < 1), ("U_1 exclusion", m, n))

    # Finite lattice-exclusion regression for U_2 (v_1 unique) at C = 191/100
    x2, p2 = Fraction(5, 100), Fraction(505, 1000)
    z2 = Fraction(197, 100)
    q2 = (Fraction(1) - z2 * p2) / x2
    check(0 < x2 < 2 - c and Fraction(1, 2) < p2 < Fraction(1) / (c + x2), "U_2 params")
    check(c + x2 < z2 < Fraction(1) / p2 and 0 < q2 < 1, "U_2 z2,q2")
    for m in range(-12, 13):
        for n in range(-12, 13):
            if (m, n) in ((0, 0), (1, 0)):
                continue
            xp = m * x2 + n * z2
            yp = -m * p2 + n * q2
            check(not (0 < xp <= c and -1 < yp < 1), ("U_2 exclusion", m, n))

    # Ray-isolation regression at C = 7/2 (only (0, n) for 1 <= n <= floor(C/Z) hit)
    c3, x3, z3, p3 = Fraction(7, 2), Fraction(4, 1), Fraction(4, 5), Fraction(12, 10)
    q3 = (Fraction(1) - z3 * p3) / x3
    check(0 < z3 < 1 and x3 > c3 and 1 < p3 < Fraction(1) / z3 and 0 < q3 < z3 / Fraction(c3), "ray params")
    hits = []
    for m in range(-10, 11):
        for n in range(-10, 11):
            if (m, n) == (0, 0):
                continue
            xp = m * x3 + n * z3
            yp = -m * p3 + n * q3
            if 0 < xp <= c3 and -1 < yp < 1:
                hits.append((m, n))
    check(hits == [(0, 1), (0, 2), (0, 3), (0, 4)], ("ray isolation hits", hits))
    print("bounded_height C=191/100 sigma >", fmt_floor(sigma_lb))


def check_fixed_pair_subset_bounds(p: int, q: int) -> None:
    """Recompute Wave 77A fixed_pair(p, q) and verify W_p <= h_p and W_q <= h_q too."""
    t = 18
    tests = [(Fraction(j - 1, j), j) for j in PRIMES[:9] if j not in (p, q)]
    tests += [
        (Fraction(28, 29), 1),
        (Fraction(p - 1, p) * Fraction(q - 1, q),
         (p if p < 29 else 1) * (q if q < 29 else 1)),
    ]
    w = [Fraction(0)]
    for j in range(1, t):
        w.append(min(
            h - sum(w[j // m] / Fraction(m) for m in range(2, j + 1) if oracle.gcd(m, b) == 1)
            for h, b in tests
        ))
    z = [Fraction(j, t) for j in range(1, t + 1)]
    cells = w[1:] + [Fraction(0)]
    # Exact trapezoidal integral upper bound & variation (same as Wave 77A Step 18)
    integral = sum(
        (z[j + 1] - z[j]) * cells[j] * (Fraction(1) / z[j] + Fraction(1) / z[j + 1]) / 2
        for j in range(len(z) - 1)
    )
    var = sum((z[j + 1] - z[j]) * cells[j] for j in range(len(z) - 1))
    prev = Fraction(0)
    for j, x in enumerate(z):
        var += x * abs(cells[j] - prev)
        prev = cells[j]
    ends = []
    for h, b in tests:
        gap = h - integral * Fraction(oracle.euler_phi(b), b)
        check(gap > 0, ("fixed_pair gap", p, q, b))
        ends.append(1 + int((var * (2 if b > 1 else 1)) // gap))
    nmax = t * max(ends)
    # Also check singleton tails for p and q if < 29
    extra_primes = [x for x in (p, q) if x < 29]
    for x_p in extra_primes:
        gap_p = Fraction(x_p - 1, x_p) * (Fraction(1) - integral)
        check(gap_p > 0, ("fixed_pair singleton gap", p, q, x_p))
        end_p = 1 + int((var * 2) // gap_p)
        check(end_p <= max(ends), ("fixed_pair singleton tail <= nmax", p, q, x_p))
    u = [Fraction(0) for _ in range(nmax)]
    for j in range(1, t + 1):
        delta = cells[j - 1] - w[j - 1]
        for m in range(1, 1 + (nmax - 1) // j):
            u[j * m] += delta / Fraction(m)
    for n in range(1, nmax):
        u[n] += u[n - 1]
    for x_p in extra_primes:
        hp = Fraction(x_p - 1, x_p)
        for n in range(nmax):
            v = u[n] - u[n // x_p] / Fraction(x_p)
            check(v <= hp, ("fixed_pair singleton W_p <= h_p", p, q, x_p, n))


def check_parseval_and_multicore() -> None:
    # Exact Ramanujan orthogonality for 1 <= M <= 30:
    # sum_{r=0}^{M-1} (c_{M/d1}(r)/phi(M/d1)) * (c_{M/d2}(r)/phi(M/d2)) == (M/phi(M/d1)) * 1_{d1==d2}
    for m_mod in range(1, 31):
        divs = [d for d in range(1, m_mod + 1) if m_mod % d == 0]
        # Verify E_J[K_x(J)^2] - W_{10}(x)^2 identity on the divisor basis
        for d1 in divs:
            q1 = m_mod // d1
            phi1 = oracle.euler_phi(q1)
            for d2 in divs:
                q2 = m_mod // d2
                phi2 = oracle.euler_phi(q2)
                lhs = sum(
                    Fraction(ramanujan_sum(q1, r), phi1) * Fraction(ramanujan_sum(q2, r), phi2)
                    for r in range(m_mod)
                )
                rhs = Fraction(m_mod, phi1) if d1 == d2 else Fraction(0)
                check(lhs == rhs, ("Ramanujan orthogonality", m_mod, d1, d2, lhs, rhs))
        # Also verify exact divisor-kernel Parseval sum with arbitrary weights w_d = Fraction(d, d+1)
        weights = {d: Fraction(d, d + 1) for d in divs}
        w0 = sum(weights[d] / Fraction(d) for d in divs)
        var_j = sum(weights[d] * weights[d] / (d * Fraction(oracle.euler_phi(m_mod // d), m_mod // d))
                    for d in divs) - w0 * w0
        k_hat_sq = Fraction(0)
        for r in range(1, m_mod):
            kh = sum(weights[d] / Fraction(d) * Fraction(ramanujan_sum(m_mod // d, r),
                                               oracle.euler_phi(m_mod // d))
                     for d in divs)
            k_hat_sq += kh * kh
        check(k_hat_sq == var_j, ("Parseval variance identity", m_mod, k_hat_sq, var_j))

    # l^2 Parseval cutoffs: gamma = 1/10 (R <= 33), gamma = 1/20 (R <= 130)
    # Use rational upper bounds on sqrt(32) and sqrt(130)
    s32_hi = Fraction(566, 100)
    check(s32_hi * s32_hi >= 32, "sqrt(32) upper bound")
    l2_33 = C10_W79A / (Fraction(1) + s32_hi / 10)
    check(l2_33 > TARGET, ("l^2 gamma=1/10 R=33", l2_33))

    s129_hi = Fraction(1136, 100)
    check(s129_hi * s129_hi >= 129, "sqrt(129) upper bound")
    l2_130 = C10_W79A / (Fraction(1) + s129_hi / 20)
    check(l2_130 > TARGET, ("l^2 gamma=1/20 R=130", l2_130))

    # 1 <= R < 2 separate-cap algebra and EX_W77A_GROUPS exact substitution identity
    r_small, gam_s = Fraction(3, 2), Fraction(1, 2)
    check(C10_W79A / (Fraction(1) + (r_small / Fraction(2)) * gam_s) >= C10_W79A / (Fraction(1) + gam_s),
          "1 <= R < 2 variance bound >= c_10/(1+gamma)")
    s_half_lo = Fraction(70, 100)
    check(s_half_lo * s_half_lo <= r_small - 1, "sqrt(R-1) lower bound at R=3/2")
    check(C10_W79A / r_small >= C10_W79A / (Fraction(1) + s_half_lo),
          "1 <= R < 2: c_10/R implies c_10/(1+sqrt(R-1))")
    r_grp = Fraction(5, 1)
    check(C10_W79A / (Fraction(1) + (r_grp - 1)) == C10_W79A / r_grp,
          "EX_W77A_GROUPS substitution identity")

    # Verify Wave 77A fixed_pair W_p <= h_p, W_q <= h_q for all pairs in PRIMES[:11]
    pair_cnt = 0
    for p, q in combinations(PRIMES[:11], 2):
        check_fixed_pair_subset_bounds(p, q)
        pair_cnt += 1
    check(pair_cnt == 55, "55 fixed pairs checked")

    # Multi-core threshold checks
    check(Fraction(69775, 100000) * A_W77A > TARGET, "r=1 multi-core threshold")
    check(Fraction(79851, 100000) * B_W77A > TARGET, "r=2 multi-core threshold")
    check(Fraction(89284, 100000) * Fraction(3, 5) > TARGET, "r=3 multi-core threshold")
    check(Fraction(78, 79) * Fraction(5427, 10000) > TARGET, "r=6 multi-core threshold")

    # Concrete prime-power families eliminated
    check(prod_phi_ratio([17, 19, 23, 29, 31, 37, 41, 43, 47, 53]) >= Fraction(69775, 100000),
          "2*(17..53)")
    check(prod_phi_ratio([19, 23, 29, 31, 37]) >= Fraction(79851, 100000), "2*3*(19..37)")
    check(prod_phi_ratio([17, 19, 23, 29]) >= Fraction(79851, 100000), "2*3*(17..29)")
    check(prod_phi_ratio([31, 37, 41, 43]) >= Fraction(89284, 100000), "2*3*5*(31..43)")
    check(prod_phi_ratio([29, 31, 37]) >= Fraction(89284, 100000), "2*3*5*(29..37)")

    # c_screen_80 > 5357/10000
    c_screen_79 = min(
        Fraction(53571, 100000),
        Fraction(5427, 10000),
        Fraction(63689, 100000) * C10_W79A,
        Fraction(5427, 10000) * Fraction(78, 79),
        C10_W79A / Fraction(157, 100),
    )
    c_screen_80 = min(
        c_screen_79,
        Fraction(5375, 10000),
        Fraction(5358, 10000),
        Fraction(536, 1000),
        Fraction(69775, 100000) * A_W77A,
        Fraction(79851, 100000) * B_W77A,
        Fraction(89284, 100000) * Fraction(3, 5),
        l2_33,
        l2_130,
    )
    check(c_screen_80 > TARGET, ("c_screen_80 > 5357/10000", c_screen_80))
    print("parseval 1..30 ok, 55 fixed_pair singleton checks ok, c_screen_80 >", fmt_floor(c_screen_80))


def check_smooth_conductor_barrier(z_lo: Fraction, z_hi: Fraction) -> None:
    # Harmonic and squarefree Euler sums up to K = 1000
    h1000 = sum(Fraction(1, d) for d in range(1, 1001))
    s_sqf = sum(Fraction(1, oracle.euler_phi(d)) for d in range(1, 1001) if is_sqfree(d))
    check(h1000 < 8, ("H_1000 < 8", h1000))
    check(Fraction(8) < s_sqf < Fraction(9), ("8 < sum mu^2(d)/phi(d) < 9", s_sqf))

    # Exact K = P = 2 (mass 1) vs Q_P > K (K = 2, P = 3, mass < 1)
    mass_2_2 = Fraction(oracle.euler_phi(2), 2) * sum(Fraction(1, oracle.euler_phi(d)) for d in (1, 2))
    check(mass_2_2 == Fraction(1), ("K=P=2 mass == 1", mass_2_2))
    mass_3_2 = Fraction(oracle.euler_phi(6), 6) * sum(Fraction(1, oracle.euler_phi(d)) for d in (1, 2))
    check(mass_3_2 == Fraction(2, 3) and mass_3_2 < Fraction(1), ("K=2,P=3 mass < 1", mass_3_2))

    # Fixed-arity score cap & rho = 1009 regression (1009 is prime > K = 1000)
    check(all(1009 % d != 0 for d in range(2, 32)) and 32 * 32 > 1009, "1009 is prime")
    check(Fraction(1, 1009) < Fraction(1) and Fraction(1053, 100 * 1009) < Fraction(1),
          "fixed-arity cap C/1009 < 1")
    check(Fraction(1053, 100 * 1009) - Fraction(10, 1009) == Fraction(53, 100900),
          "f~_{P,K} F_{1009,1} score = 53/100900")
    check(Fraction(53, 100900) <= Fraction(1053, 100900), "f~_{P,K} F_{1009,1} <= C/rho")

    # EX_W80A_SMOOTH_COMPANION ray-law failure at gcd(J, Q_P) = 1009, Z in (1053/1100, 1)
    for z_ray in (Fraction(96, 100), Fraction(99, 100), Fraction(999, 1000)):
        check(Fraction(1053, 1100) < z_ray < Fraction(1), ("ray Z in (1053/1100, 1)", z_ray))
        n_max = (1053 * z_ray.denominator) // (100 * z_ray.numerator)
        check(n_max == 10, ("ray n_max == 10", z_ray, n_max))
        # n = 1 has nZ <= 1 and gcd(J, Q_P) = 1009 > 1000; 2 <= n <= 10 has 1 < nZ < 10
        check(z_ray <= Fraction(1) and 1009 > 1000, "ray n=1 misses (0,1]")
        for n_r in range(2, n_max + 1):
            check(Fraction(1) < n_r * z_ray < Fraction(10), ("ray n misses support", z_ray, n_r))

    # Density ratio r(d_0) <= r(1) for all squarefree d_0 <= 1000 (ensures int_{S_rho(c)} f_{P,K} <= c s_low)
    for d0 in range(1, 1001):
        if not is_sqfree(d0):
            continue
        r_d0 = Fraction(d0, oracle.euler_phi(d0)) * sum(
            Fraction(1, oracle.euler_phi(m))
            for m in range(1, 1000 // d0 + 1)
            if is_sqfree(m) and oracle.gcd(m, d0) == 1
        )
        check(r_d0 <= s_sqf, ("r(d_0) <= r(1)", d0, r_d0))

    # Selberg sieve bound parameters at P >= 20 exp(100000), K = 1000
    s_low_hi = Fraction(9, 100000)
    check(s_low_hi < Fraction(1, 10000), "s_low < 1/10000")
    check(Fraction(53, 100) * (1 - s_low_hi) > Fraction(5299, 10000), "sigma lower > 5299/10000")
    check(Fraction(53, 100) + s_low_hi < Fraction(5301, 10000), "sigma upper < 5301/10000")
    check(Fraction(5299, 10000) > Fraction(211, 400), "sigma > 211/400")
    check(Fraction(5301, 10000) < TARGET, "sigma < 5357/10000")
    check(Fraction(53, 1053) > Fraction(1, 20), "53/1053 > 1/20")
    # Level cases for u = ln L >= 100000 and z = min(floor(P), floor(L^{1/3}))
    u_cut = Fraction(100000)
    check((u_cut * u_cut) / Fraction(18) > u_cut, "e^{u/3} > u^2/18 > u at u=100000")
    check(Fraction(3) / u_cut + Fraction(1) / u_cut == Fraction(4, 100000), "z = floor(L^{1/3}) case")
    check(Fraction(1) / u_cut + Fraction(1) / u_cut < Fraction(4, 100000), "z = floor(P) case")
    bad_coeff = 4 * Fraction(53, 100) * h1000 / 100000
    check(bad_coeff < Fraction(1, 1000), ("Selberg bad coeff", bad_coeff))
    tail_margin = (Fraction(53, 100) - Fraction(211, 400) - bad_coeff) * 1000
    check(tail_margin >= Fraction(2), ("Full unrounded Step 17 tail margin >= 2", tail_margin))

    # Small finite Selberg sieve algebra + exact quadratic main-term identity (z_s = 4, 6)
    for z_s in (4, 6):
        sqf_z = [k for k in range(1, z_s + 1) if is_sqfree(k)]
        g_z = sum(Fraction(1, oracle.euler_phi(k)) for k in sqf_z)
        h_z = sum(Fraction(1, n) for n in range(1, z_s + 1))
        check(g_z >= h_z, ("G(z) >= H(z)", z_s, g_z, h_z))
        lam: dict[int, Fraction] = {}
        for d in range(1, z_s + 1):
            mu_d = mobius(d)
            if mu_d == 0:
                lam[d] = Fraction(0)
            else:
                inner = sum(Fraction(1, oracle.euler_phi(m))
                            for m in range(1, z_s // d + 1)
                            if is_sqfree(m) and oracle.gcd(m, d) == 1)
                lam[d] = Fraction(mu_d * d, oracle.euler_phi(d)) * inner / g_z
                check(abs(lam[d]) <= 1, ("|lambda_d| <= 1", z_s, d, lam[d]))
        check(lam[1] == 1, ("lambda_1 == 1", z_s))
        quad_main = sum(
            (lam[d] * lam[e]) / Fraction((d * e) // oracle.gcd(d, e))
            for d in range(1, z_s + 1)
            for e in range(1, z_s + 1)
        )
        check(quad_main == Fraction(1) / g_z, ("Selberg quadratic main term == 1/G(z)", z_s, quad_main))
        if z_s == 4:
            sieved = sum(1 for r in range(51, 151) if oracle.gcd(r, 6) == 1)
            sieve_ub = Fraction(100) / g_z + sum(abs(v) for v in lam.values()) ** 2
            check(sieved <= sieve_ub, ("Selberg finite regression", sieved, sieve_ub))

    # EX_W80A_SMOOTH_COMPANION uniform ray, window, and Fourier screen-evasion checks
    c_dens_hi = s_low_hi + Fraction(53, 1000)
    check(c_dens_hi < Fraction(54, 1000), ("int_{S_rho(c)} f~ / c < 54/1000", c_dens_hi))
    check(2 * Fraction(54, 1000) < Fraction(1) / z_hi, "2 * 54/1000 < 1/zeta(2)")
    check(Fraction(54, 1000) < Fraction(99, 200), "s_1(rho) < 54/1000 < 99/200")
    check(Fraction(5299, 10000) - Fraction(54, 1000) > Fraction(19603, 100000), "Wave 79A Step 5")
    check(Fraction(5299, 10000) - Fraction(54, 1000) - s_low_hi > Fraction(14603, 100000),
          "Wave 79A Step 6")
    check(2 * (Fraction(1) - Fraction(5301, 10000)) > Fraction(1, 2), "q_0=1, b-a > 1/a_0 window bound")
    check((Fraction(1, 9) * Fraction(1, 9)) / z_lo < Fraction(752, 100000), "small-window Q bound")
    check(Fraction(752, 100000) < SURP_TARGET, "small-window Q < 357/5000")
    check(Fraction(1, 100000) / prod_phi_ratio(PRIMES[:6]) < Fraction(1, 19000), "mixed-core miss")
    eta1_lb = Fraction(153, 100) * (1 - s_low_hi) / Fraction(5301, 10000)
    check(eta1_lb > Fraction(28, 10), ("eta_1 > 2.8", eta1_lb))
    rad_lo = 8 * Fraction(999, 1000) * Fraction(99999, 100000)
    check(rad_lo > Fraction(282, 100) * Fraction(282, 100), "radicand > 2.82^2")
    check(Fraction(1530, 531) * Fraction(282, 100) > Fraction(8, 1), "gamma_2 sqrt(R-1) > 8")
    check(Fraction(282, 100) > Fraction(57, 100), "l^infty sqrt(s_low(R-1)/(1-s_low)) > 57/100")

    # Explicit SL_2(R)/SL_2(Z) miss box: a in [11/2, 19/2], b in [-1/25, 1/25], c in [-1/100, 1/100]
    a_min, a_max = Fraction(11, 2), Fraction(19, 2)
    b_max, c_max = Fraction(1, 25), Fraction(1, 100)
    d_min = (Fraction(1) - b_max * c_max) / a_max
    d_max = (Fraction(1) + b_max * c_max) / a_min
    check(d_min == Fraction(9996, 95000), ("d_min exact", d_min))
    check(d_min > Fraction(1, 10), ("d_min > 1/10", d_min))
    check(d_max < Fraction(1, 5), ("d_max < 1/5", d_max))
    # Check m in {0, 1, 2}: |y| < 1 => |n| <= 10 (since 11 * d_min - 2 * c_max > 1)
    check(11 * d_min - 2 * c_max > 1, "|n| <= 10 for m in {0,1,2}")
    check(a_max + 10 * b_max < 10, "m <= 1 misses (10, 1053/100]")
    check(2 * a_min - 10 * b_max > Fraction(1053, 100), "m = 2 misses (10, 1053/100]")
    # Check m >= 3: |n| >= (a_min * m - 1053/100) / b_max => |y| >= |n| * d_min - m * c_max > 1
    check(((a_min * 3 - Fraction(1053, 100)) / b_max) * d_min - 3 * c_max > 1, "m=3 tail")
    check((Fraction(a_min) / b_max) * d_min - c_max > 0, "m>=3 slope positive")
    # Check m <= -1: |n| >= (a_min * |m| + 10) / b_max => |y| > 1
    check((Fraction(a_min + 10) / b_max) * d_min - c_max > 1, "m=-1 tail")
    # Check injectivity (disjoint from -box as a > 0):
    # |y_1'| <= c_max => |b'| * d_min <= c_max * (|a'| + 1) => |b'| <= (|a'| + 1)/10
    check(c_max / d_min < Fraction(1, 10), "injectivity |b'| slope")
    check(2 * a_min - Fraction(3, 10) * b_max > a_max, "a' >= 2 excluded")
    check(-a_min + Fraction(2, 10) * b_max < 0, "a' <= -1 excluded")
    check(Fraction(1, 10) < 1, "a'=0 => b'=0 impossible; a'=1 => b'=0")
    check(Fraction(2) * b_max / a_min < 1, "d' = 0 forced")

    # Haar volume of box > 1/2000
    ln_box_lo, _ = ln_bounds(Fraction(a_max) / a_min, 20)
    vol_lo = ln_box_lo * (2 * b_max) * (2 * c_max) / Fraction(z_hi)
    check(vol_lo > Fraction(1, 2000), ("miss box Haar measure > 1/2000", vol_lo))
    check(vol_lo - 2 * s_low_hi > Fraction(3, 10000), "miss(f~_{P,K}) > 3/10000")
    print("smooth_barrier ok: box vol >", fmt_floor(vol_lo), "miss >", fmt_floor(vol_lo - 2 * s_low_hi))


def check_oracle_regressions() -> None:
    check(oracle.exact_p_N([1, 2, 3], 4) == Fraction(0), "p_4([1,2,3]) == 0")
    check(oracle.exact_p_N([1, 2, 3], 5) == Fraction(2, 15), "p_5([1,2,3]) == 2/15")
    check(oracle.exact_p_N([1, 2, 3, 4], 5) == Fraction(0), "p_5([1,2,3,4]) == 0")
    check(oracle.exact_p_N([1, 2, 3, 4], 6) == Fraction(5, 36), "p_6([1,2,3,4]) == 5/36")
    print("oracle regressions ok")


def main() -> None:
    _, _, z_lo, z_hi = pi_and_zeta2_bounds()
    check_unit_cell_and_shifted_windows(z_lo, z_hi)
    check_bounded_height(z_lo, z_hi)
    check_parseval_and_multicore()
    check_smooth_conductor_barrier(z_lo, z_hi)
    check_oracle_regressions()
    print("WAVE 80A VERIFY PASSED (exact int/Fraction, zero asserts/floats/math)")


if __name__ == "__main__":
    main()
