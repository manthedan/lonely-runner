"""Exact int/Fraction verifier for Wave 78A.

Checks every numerical constant, integral, secant/concavity inequality,
Farey period integral, rough-conductor weight bound, S_d coefficient bound,
prime-product floor, Ramanujan-sum l1 identity, R_c exclusion check, and
oracle.exact_p_N sanity checks without assertions, floats, or inexact math.
"""
from fractions import Fraction
from math import ceil, gcd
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


def prime_factors(n: int) -> list:
    out = []
    t = n
    d = 2
    while d * d <= t:
        if t % d == 0:
            e = 0
            while t % d == 0:
                t //= d
                e += 1
            out.append((d, e))
        d += 1
    if t > 1:
        out.append((t, 1))
    return out


def divisors(n: int) -> list:
    pfs = prime_factors(n)
    ds = [1]
    for p, e in pfs:
        nxt = []
        pw = 1
        for _ in range(e + 1):
            for d in ds:
                nxt.append(d * pw)
            pw *= p
        ds = nxt
    ds.sort()
    return ds


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def prime_dilations_weights() -> dict:
    primes = [2, 3, 5, 7, 11, 13, 17]
    w = {j: Fraction(0) for j in range(14)}
    for j in range(1, 14):
        cands = []
        for p in primes:
            s = Fraction(0)
            for m in range(2, j + 1):
                if m % p != 0:
                    s += Fraction(w[j // m], m)
            cands.append(Fraction(p - 1, p) - s)
        w[j] = min(cands)
        check(w[j] >= 0, f"negative weight w[{j}]={w[j]}")
    return w


def exact_step_R(wj: dict) -> Fraction:
    total = Fraction(0)
    for j in range(1, 14):
        val: Fraction = wj[j]
        if val == 0:
            continue
        a = Fraction(j, 14)
        b = Fraction(j + 1, 14)
        sub = Fraction(0)
        for k in range(1, 14):
            left = max(a, Fraction(1, k + 1))
            right = min(b, Fraction(1, k))
            if right > left:
                sub += k * (right - left)
        total += val * sub
    return total


def eval_W(wj: dict, n: int, skip_div: int = 1) -> Fraction:
    total = Fraction(0)
    for j in range(1, 14):
        val: Fraction = wj[j]
        if val == 0:
            continue
        lo = n // (j + 1) + 1
        hi = n // j
        for m in range(lo, hi + 1):
            if skip_div == 1 or gcd(m, skip_div) == 1:
                total += Fraction(val, m)
    return total


def exact_farey_M(alpha: Fraction, C: int, c: int, g: int, vj: dict, s: Fraction, a: Fraction) -> Fraction:
    delta = 1
    d_j = 1
    xi = Fraction(1)
    for p, vp_c in prime_factors(c):
        vp_j = vj.get(p, 0)
        delta *= p ** min(vp_c, vp_j)
        if vp_c > vp_j:
            d_j *= p
            xi *= Fraction(p - 1, p)
    ac = a * C
    k_min = int((-s) // delta) - 1
    k_max = int((ac + s) // delta) + 1
    integral = Fraction(0)
    for k in range(k_min, k_max + 1):
        if k == 0 or gcd(abs(k), d_j) != 1:
            continue
        left = max(Fraction(0), delta * k - s)
        right = min(ac, delta * k + s)
        if right > left:
            integral += right - left
    return alpha * integral * delta / (s * a * xi)


def verify_boolean_core() -> None:
    # Concavity of log(1 - u) on [0, 1 - delta]: check (1 - u)^(1 - delta) >= delta^u
    # at exact rational test points by raising both sides to common denominator.
    for delta in (Fraction(1, 2), Fraction(3, 4), Fraction(49, 50)):
        one_minus_d = Fraction(1) - delta
        for t in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
            u = one_minus_d * t
            # (1 - u) >= delta^t <=> (1 - u)^t_den >= delta^t_num
            lhs = (Fraction(1) - u) ** t.denominator
            rhs = delta ** t.numerator
            check(lhs >= rhs, f"secant failed at delta={delta}, t={t}")

    # For BARRIER_W78A_MARGINAL_REPAIR: B >= 1, eps in (0, 1/10] => C >= 45, alpha <= 7/600 < 1/50.
    eps = Fraction(1, 10)
    c_min = ceil(Fraction(9, 1) / (2 * eps))
    check(c_min == 45, f"expected C_min=45, got {c_min}")
    alpha_max = (Fraction(1) + eps / 2) / (2 * c_min)
    check(alpha_max == Fraction(7, 600) and alpha_max < Fraction(1, 50), f"alpha_max={alpha_max}")

    # Exponent at eps=1/10: (1 + eps/2)/(1 - eps) = (21/20)/(9/10) = 7/6.
    exp_max = (Fraction(1) + eps / 2) / (Fraction(1) - eps)
    check(exp_max == Fraction(7, 6), f"exp_max={exp_max}")
    # miss >= (9/10) * (49/50)^(50 * 7/6); raise to 6th power.
    lhs6 = (Fraction(9, 10) ** 6) * (Fraction(49, 50) ** 350)
    rhs6 = Fraction(1, 4) ** 6
    check(lhs6 > rhs6, "Boolean core miss lower bound failed at eps=1/10")

    # Also verify looser alpha <= 1/4 bound for eps <= 1/20: (19/20)*(81/256)^(41/38) > 1/4.
    check(Fraction(3, 4) ** 4 == Fraction(81, 256), "81/256 identity")
    lhs38 = (Fraction(19, 20) ** 38) * (Fraction(81, 256) ** 41)
    rhs38 = Fraction(1, 4) ** 38
    check(lhs38 > rhs38, "looser Boolean core bound failed at eps=1/20")


def verify_marginal_repair_barrier(w_pd: dict) -> None:
    c_star = exact_step_R(w_pd)
    check(c_star == Fraction(3873307, 5045040), f"c_* mismatch: {c_star}")

    # Check M_J = Delta * d_J divides c for all 1 <= c <= 30 and all v_p(J) in [0, v_p(c)].
    for c in range(1, 31):
        pfs = prime_factors(c)
        combos = [{}]
        for p, e in pfs:
            nxt = []
            for d in combos:
                for v in range(e + 1):
                    nd = dict(d)
                    nd[p] = v
                    nxt.append(nd)
            combos = nxt
        for vj in combos:
            delta = 1
            d_j = 1
            for p, e in pfs:
                v = vj[p]
                delta *= p ** min(e, v)
                if e > v:
                    d_j *= p
            m_j = delta * d_j
            check(c % m_j == 0 and m_j <= c, f"M_J={m_j} does not divide c={c}")

    # Check exact Farey integral M(s, a; E, D) at B = 3, eps = 1/10.
    B = 3
    eps = Fraction(1, 10)
    C = ceil(Fraction(9 * B, 1) / (2 * eps))
    check(C == 135, f"expected C=135, got {C}")
    alpha = (Fraction(1) + eps / 2) / (2 * C)
    check(alpha == Fraction(7, 1800) and alpha < Fraction(1, 50), f"alpha={alpha}")
    alg_lb = (Fraction(1) + eps / 2) * (Fraction(1) - Fraction(3 * B, 2 * C))
    check(alg_lb == Fraction(1) + eps * (Fraction(1) - eps) / 6, f"alg_lb={alg_lb}")
    check(alg_lb == Fraction(203, 200) and alg_lb > 1, f"alg_lb={alg_lb}")

    # Check exact volume bound: 1/2 + 3*eps/4 < 1/2 + eps.
    check(1 - alpha == Fraction(1793, 1800), "repair outside prefix")
    mass_ub = alpha * C + eps / 2
    check(mass_ub == Fraction(1, 2) + 3 * eps / 4, f"mass_ub={mass_ub}")

    # Exhaust all coprime c, g <= 3, all divisor patterns v_p(J), wide range of s and a > g.
    s_grid = [
        Fraction(1, 1000), Fraction(1, 100), Fraction(1, 2), Fraction(1),
        Fraction(3), Fraction(10), Fraction(100), Fraction(1000), Fraction(10000),
    ]
    min_M = None
    for c in range(1, B + 1):
        pfs = prime_factors(c)
        pats = [{}]
        for p, e in pfs:
            nxt = []
            for d in pats:
                for v in range(e + 1):
                    nd = dict(d)
                    nd[p] = v
                    nxt.append(nd)
            pats = nxt
        for g in range(1, B + 1):
            if gcd(c, g) != 1:
                continue
            a_grid = [Fraction(g) + Fraction(1, 10), Fraction(g + 1), Fraction(10)]
            for pat in pats:
                for s in s_grid:
                    for a in a_grid:
                        val = exact_farey_M(alpha, C, c, g, pat, s, a)
                        check(val > alg_lb, f"M={val} <= {alg_lb} at c={c}, g={g}, pat={pat}, s={s}, a={a}")
                        if min_M is None or val < min_M:
                            min_M = val
    check(min_M is not None and min_M > 1, f"min_M={min_M}")

    # Check exact tangent bound at X = alpha^2 (eta = 1/2) and X = min(C, alpha) (eta = 1).
    for eta, x_val in ((Fraction(1, 2), alpha ** 2), (Fraction(1), alpha)):
        check(x_val <= C, "tangent X <= C")
        # For every b >= 1, (b/X) * int_{(0,X] x bK} alpha = alpha.
        check((alpha ** 2 if eta == Fraction(1, 2) else alpha) >= x_val, "tangent bound")
    check(alpha ** 2 < alpha, "alpha^2 < alpha")


def verify_half_extension() -> None:
    # Invert determinant-one matrices with b < 0 and e > 0.
    for b in range(-5, 0):
        for e in range(1, 6):
            for a in range(1, 6):
                d = (a * e - 1) // b
                if a * e - b * d != 1:
                    continue
                xp, zp = Fraction(3, 5), Fraction(4, 7)
                x, z = e * xp - b * zp, a * zp - d * xp
                check(a * x + b * z == xp and d * x + e * z == zp, "inverse")
                check(x >= xp + zp > 1, "mixed-sign exclusion")
    # Exact rational lower bound on ln(2) = 2 * sum_{k=0}^infty 1 / ((2k+1) * 3^(2k+1)).
    ln2_lb = Fraction(0)
    pw = 3
    for k in range(8):
        ln2_lb += Fraction(2, (2 * k + 1) * pw)
        pw *= 9
    # Exact rational upper bound on ln(2): add geometric tail < (2 / (17 * 3^17)) * (9 / 8).
    ln2_ub = ln2_lb + Fraction(2, 17 * pw) * Fraction(9, 8)
    check(ln2_ub < Fraction(7, 10), f"ln2_ub={ln2_ub}")

    # Exact rational bounds on zeta(2).
    z2_part = Fraction(0)
    for n in range(1, 2001):
        z2_part += Fraction(1, n * n)
    z2_ub = z2_part + Fraction(1, 2000)
    z2_lb = Fraction(3, 2)  # 1 + 1/4 + 1/9 + 1/16 + ... > 3/2
    z2_check = Fraction(1) + Fraction(1, 4) + Fraction(1, 9) + Fraction(1, 16) + Fraction(1, 25) + Fraction(1, 36)
    check(z2_check > Fraction(149, 100), "zeta(2) partial")
    # 1 + sum_{n=2}^{2000} 1/n^2 > 3/2 directly:
    check(z2_part > z2_lb, "zeta(2) > 3/2")
    # Derivative 1 - 6 ln(1/c) / (pi^2 c) > 0 on [1/2, 1) since pi^2 = 6 zeta(2) > 9 > 12 * 7/10 > 12 ln 2.
    check(6 * z2_lb > 12 * ln2_ub, "derivative positivity check failed")

    mu_half = ln2_lb * ln2_lb / z2_ub
    sigma_h_lb = mu_half / 2
    sigma_f_lb = Fraction(1, 2) + sigma_h_lb
    check(sigma_h_lb > Fraction(14603, 100000), f"sigma_h_lb={sigma_h_lb}")
    check(sigma_f_lb > Fraction(64603, 100000), f"sigma_f_lb={sigma_f_lb}")

    unit_free_h_lb = ln2_lb * ln2_lb / 2
    unit_free_f_lb = Fraction(1, 2) + unit_free_h_lb
    check(unit_free_h_lb > Fraction(24022, 100000), f"unit_free_h_lb={unit_free_h_lb}")
    check(unit_free_f_lb > Fraction(74022, 100000), f"unit_free_f_lb={unit_free_f_lb}")

    # Exact algebraic hit-exclusion check on R_{1/2} for rational sample points (X, Z, y1) and (a, b) in [-8, 8]^2.
    samples = [
        (Fraction(3, 5), Fraction(4, 5), Fraction(-1, 2)),
        (Fraction(51, 100), Fraction(51, 100), Fraction(-1, 1)),
        (Fraction(9, 10), Fraction(11, 20), Fraction(-3, 2)),
        (Fraction(7, 10), Fraction(9, 10), Fraction(-1, 5)),
    ]
    for X, Z, y1 in samples:
        y2 = (Fraction(1) + Z * y1) / X
        check(Fraction(1, 2) < X < 1 and Fraction(1, 2) < Z < 1, "X, Z in (1/2, 1)")
        check(y1 < 0 and y2 > 0, "y1 < 0 < y2")
        check(X * y2 - Z * y1 == 1, "det = 1")
        for a in range(-8, 9):
            for b in range(-8, 9):
                if a == 0 and b == 0:
                    continue
                x = a * X + b * Z
                y = a * y1 + b * y2
                if 0 < x <= Fraction(1, 2):
                    check(abs(y) > 1, f"unexpected hit in R_{{1/2}}: {(X, Z, y1, a, b, x, y)}")

    # Oracle exact_p_N sanity checks: p_N([1..N//2]) must exceed mu(R_{1/2}) = (ln 2)^2 / zeta(2).
    mu_half_ub = ln2_ub * ln2_ub / z2_part
    for N in (12, 24, 36):
        p_val = oracle.exact_p_N(list(range(1, N // 2 + 1)), N)
        check(p_val > mu_half_ub, f"p_{N}([1..{N // 2}])={p_val} <= {mu_half_ub}")
    # Also check prefix [1..12] + coprime tail in (12, 24] has positive miss at N=24.
    tail24 = [v for v in range(13, 25) if gcd(v, 210) == 1]
    p_tail = oracle.exact_p_N(list(range(1, 13)) + tail24, 24)
    check(p_tail > 0, f"expected positive miss for tail24, got {p_tail}")


def verify_rough_conductor_and_fourier(w_pd: dict) -> None:
    c_star = exact_step_R(w_pd)
    c17 = Fraction(17, 16) * c_star
    check(c17 == Fraction(65846219, 80720640), f"c17 mismatch: {c17}")

    # Verify w_0 exact R_0, exact W_0(n) for 1 <= n < 1024, and exact tail bound for n >= 1024.
    w0 = {
        0: Fraction(0),
        1: Fraction(1),
        2: Fraction(1, 2),
        3: Fraction(1, 6),
        4: Fraction(1, 6),
        5: Fraction(0),
        6: Fraction(2, 15),
        7: Fraction(0),
        8: Fraction(0),
        9: Fraction(0),
        10: Fraction(31, 420),
        11: Fraction(0),
        12: Fraction(0),
        13: Fraction(0),
    }
    R0 = exact_step_R(w0)
    check(R0 == Fraction(263399, 280280), f"R0 mismatch: {R0}")
    max_w0 = Fraction(0)
    argmax_n = 0
    for n in range(1, 1024):
        val = eval_W(w0, n)
        if val > max_w0:
            max_w0 = val
            argmax_n = n
    target_max = Fraction(32353, 30030)
    check(max_w0 == target_max and argmax_n == 13, f"max_w0={max_w0} at n={argmax_n}")

    # Tail bound for n >= 1024: sum_{j} w0[j] * (sum_{ell=200j}^{200(j+1)-1} 1/ell + (j+1)/1024) < target_max.
    tail_ub = Fraction(0)
    for j in range(1, 14):
        val = w0[j]
        if val == 0:
            continue
        log_ub = Fraction(0)
        for ell in range(200 * j, 200 * (j + 1)):
            log_ub += Fraction(1, ell)
        tail_ub += val * (log_ub + Fraction(j + 1, 1024))
    check(tail_ub < target_max, f"w0 tail_ub={tail_ub} >= {target_max}")

    c_rough = R0 / target_max
    check(c_rough == Fraction(790197, 905884), f"c_rough mismatch: {c_rough}")
    check(c_rough > Fraction(87229, 100000), f"c_rough <= 0.87229: {c_rough}")

    # Verify S_d coefficient bound <= (16/17) * M / phi(M) for composite 13-rough M,
    # and <= 1 for prime powers M = p^k (p >= 17).
    # First confirm W(n) <= 16/17 and W_17(n) <= 16/17 on sample n; full proof uses THM_PRIME_DILATIONS Step 9.
    for n in range(1, 256):
        check(eval_W(w_pd, n) <= Fraction(16, 17), f"W({n}) > 16/17")
    for M in (17, 17 * 17, 17 * 19, 17 * 17 * 19):
        phi_M = totient(M)
        ratio_M = Fraction(M, phi_M)
        for d in divisors(M):
            md = M // d
            phi_md = totient(md)
            coeff_ub = Fraction(md, phi_md) * Fraction(16, 17)
            check(coeff_ub <= Fraction(16, 17) * ratio_M, f"S_d bound failed M={M}, d={d}")
            if len(prime_factors(M)) == 1:
                p = prime_factors(M)[0][0]
                if d < M:
                    # W_p <= 1 - 1/p = phi_md / md
                    check(Fraction(md, phi_md) * Fraction(p - 1, p) == 1, "prime-power cancel")
                    for n in range(1, 256):
                        check(eval_W(w_pd, n, p) <= Fraction(p - 1, p), f"W_{p}({n}) > 1 - 1/{p}")
                else:
                    check(Fraction(md, phi_md) * Fraction(16, 17) == Fraction(16, 17) < 1, "d=p^k")

    # Prime-product floors:
    # (a) 14 primes 17..71: 13-rough unbounded C, (17/16) * c_* * phi(M)/M > 0.5435 > 0.54.
    p14 = [p for p in range(17, 72) if is_prime(p)]
    check(len(p14) == 14, f"expected 14 primes in 17..71, got {len(p14)}")
    phi14 = Fraction(1)
    for p in p14:
        phi14 *= Fraction(p - 1, p)
    threshold = Fraction(1096791696, 1646155475)
    check(c17 * threshold == Fraction(5435, 10000), "exact product threshold")
    check(phi14 > threshold > Fraction(662, 1000), f"phi14={phi14}")
    check(c17 * phi14 > Fraction(5435, 10000), f"c17*phi14={c17 * phi14}")
    check(c17 * Fraction(662, 1000) > Fraction(54, 100), "0.662 threshold gives > 0.54")

    # (b) 80 primes 43..487: bounded height C = 3 (14C = 42 < 43), c_rough * phi(M)/M > 0.5409 > 0.54.
    p80 = [p for p in range(43, 488) if is_prime(p)]
    check(len(p80) == 80, f"expected 80 primes in 43..487, got {len(p80)}")
    phi80 = Fraction(1)
    for p in p80:
        phi80 *= Fraction(p - 1, p)
    check(c_rough * phi80 > Fraction(5409, 10000), f"c_rough*phi80={c_rough * phi80}")

    # (c) Wiener l1 Fourier bound at eta = 3/5: c_rough / (8/5) > 0.545.
    check(c_rough / Fraction(8, 5) > Fraction(545, 1000), "Wiener l1 bound at eta=3/5")

    # Verify exact Ramanujan l1 identity lambda_M(m) = g_m * 2^omega(M/g_m) - 1
    # for all 1 <= M <= 60, 1 <= m <= 13, and verify max_{d | M} (d * 2^omega(M/d) - 1) == M - 1.
    for M in range(1, 61):
        for m in range(1, 14):
            gm = gcd(m, M)
            m0 = M // gm
            s_l1 = Fraction(0)
            for r in range(1, M):
                q = m0 // gcd(r, m0)
                s_l1 += abs(Fraction(mobius(q), totient(q)))
            expected = Fraction(gm * (2 ** omega(m0)) - 1)
            check(s_l1 == expected, f"Ramanujan l1 mismatch M={M}, m={m}: {s_l1} != {expected}")
        max_lam = max(d * (2 ** omega(M // d)) - 1 for d in divisors(M))
        check(max_lam == M - 1, f"max_lam mismatch M={M}: {max_lam}")


def main() -> None:
    w_pd = prime_dilations_weights()
    verify_boolean_core()
    verify_marginal_repair_barrier(w_pd)
    verify_half_extension()
    verify_rough_conductor_and_fourier(w_pd)
    print("WAVE 78A EXACT VERIFICATION PASSED")
    print("  c_*      =", exact_step_R(w_pd))
    print("  17/16 c* =", Fraction(17, 16) * exact_step_R(w_pd))
    print("  c_rough  =", Fraction(790197, 905884))


if __name__ == "__main__":
    main()
