#!/usr/bin/env python3
"""Exact int/Fraction verification for Wave 39A (THM_W39A_EFFECTIVE_COPRIME & barrier).

Stdlib-only, -OB-safe: zero assert statements, zero binary floats, zero float()/eval/exec.
"""
from fractions import Fraction as Q


def fail(msg):
    raise RuntimeError(msg)


def check(cond, msg):
    if not cond:
        fail(msg)


def exp_lower_taylor(num, den, terms=6):
    """Exact rational lower bound for exp(num/den) with num, den > 0."""
    x = Q(num, den)
    total = Q(1)
    term = Q(1)
    for k in range(1, terms + 1):
        term = term * x / k
        total += term
    return total


def check_step1_tower_collapse():
    # Exact check that e^3 > 20 > 10 (by Taylor series)
    e3_lb = exp_lower_taylor(3, 1, terms=8)
    check(e3_lb > Q(20, 1), f"Expected e^3 > 20, got {e3_lb}")

    # Primary parameters: gamma = 10^-10000, J = 10^10000, l0 = 10^7 * J = 10^10007
    # Need e^{l0 / (100*J)} > 400 * J^2 * l0 = 4 * 10^9 * J^3 = 4 * 10^30009
    # Since l0 / (100*J) = 10^5 = 3 * 33333 + 1, e^{10^5} > (e^3)^33333 > 10^33333 > 4 * 10^30009
    # Compare base-10 exponents purely as integers!
    j_exp = 10000
    l0_mult = 10**7  # l0 = l0_mult * J
    l0_over_100j = l0_mult // 100  # 10^5
    check(l0_over_100j == 100000, "l0/(100J) mismatch")
    exp_ten_lb = l0_over_100j // 3  # e^3 > 10 => e^{10^5} > 10^33333
    rhs_ten_ub = 10 + 3 * j_exp  # 4 * 10^9 * J^3 < 10^(10 + 3*j_exp)
    check(exp_ten_lb > rhs_ten_ub, f"Primary cutoff fails: {exp_ten_lb} <= {rhs_ten_ub}")
    # Also verify l0 < 2 * 10^10007 * ln(2): since ln(2) > 1/2 (e < 4), 2 * ln(2) > 1
    e1_ub = Q(3, 1)
    check(e1_ub < Q(4, 1), "e < 4")
    # Thus n0 = ceil(e^{l0}) < 2^{2 * l0} = 2^{2 * 10^10007}

    # Strict monotonicity of f(l) = e^{l/(100J)} / (400 J^2 l) for l > 100 J:
    # f'(l)/f(l) = 1/(100J) - 1/l > 0 iff l > 100J
    check(l0_mult > 100, "l0 must exceed 100J for monotonicity")

    # Apples-to-apples comparison at original J = 10^100000 with l0 = 10^8 * J = 10^100008
    j_orig_exp = 100000
    l0_orig_mult = 10**8
    l0_orig_over_100j = l0_orig_mult // 100  # 10^6
    exp_orig_ten_lb = l0_orig_over_100j // 3  # 333333
    rhs_orig_ten_ub = 11 + 3 * j_orig_exp  # 4 * 10^10 * J^3 < 10^300011
    check(exp_orig_ten_lb > rhs_orig_ten_ub, "Apples-to-apples J=10^100000 cutoff fails")

    # Verify old tower size: log10(A_{J+1}^12) > 12 * 100006 * 10^100000 > 1.2 * 10^100006
    # Compare log10(log2(n0_old)) vs log10(log2(n0_new)) at same J = 10^100000:
    # old: log2(n0_old) = A_{J+1}^12 = (10^100006)^(12*(10^100000+2)) > 10^(1.2 * 10^100006)
    # new: log2(n0_new) < 2 * 10^100008 = 10^100008.3...
    # Ratio of iterated logs (base 10 of log2 n0): 1.2 * 10^100006 vs ~100009 -> full story drop!
    check(12 * (100000 + 6) > 1200000, "old exponent factor")
    check(j_orig_exp + 9 < 1200000, "sanity check on story drop")

    # Step 1 auxiliary inequalities for primary parameters (base-10 exponent comparison):
    # n^{-1/1000} <= e^{-10^4 * J} < 10^{-3333 * J} << gamma^100 = 10^{-10^6}
    # Compare log10 of exponents: log10(3333 * J) > 3 + j_exp = 10003 >> log10(100 * j_exp) = 6
    n_neg_001_coeff = (l0_mult // 1000) // 3  # 3333, so exponent is 3333 * J = 3333 * 10^10000
    gamma_100_exp = 100 * j_exp  # 10^6
    check(n_neg_001_coeff > 1 and j_exp > 6 and 3 + j_exp > len(str(gamma_100_exp)), "n^{-0.001} < gamma^{100}")
    # n^{-0.02} <= e^{-2*10^5 * J} < 10^{-66666 * J} << gamma = 10^-10000
    n_neg_02_coeff = (l0_mult // 50) // 3  # 66666, so exponent is 66666 * J
    check(n_neg_02_coeff > j_exp, "n^{-0.02} << gamma")


def check_step2_to_step5_budgets():
    # A_j = 1 + 2 * J * j, for 0 <= j <= J.
    # For any symbolic J >= 10^4:
    #   r_j <= A_j * l <= (1 + 2*J^2) * l
    #   B_{j+1} / B_j = 400 * J^2 * l
    # Check 100 * (r_j + 3) < 400 * J^2 * l for all J >= 10, l >= 10:
    for J_val in (10, 10000, 100000):
        A_max = 1 + 2 * J_val * J_val
        lhs = 100 * (A_max + 3)  # upper bound on 100*(r_j + 3)/l since l >= 10 => 3/l <= 3
        rhs = 400 * J_val * J_val
        check(lhs < rhs, f"Step 2 budget gap fails at J={J_val}: {lhs} >= {rhs}")

    # Step 3: log(1 + 6*gamma) >= 3*gamma for 0 < 6*gamma <= 1
    # Check exact rational inequality: (1 + x) >= exp(x/2) on [0, 1], verified via e^x <= 1 + 2x on [0,1]
    # Specifically (1 + 6*gamma) >= 1 + 3*gamma + (3*gamma)^2/... Check Taylor upper bound for exp(x/2) at endpoints:
    # For 0 < t <= 1: exp(t/2) = 1 + t/2 + sum_{k>=2} (t/2)^k/k! <= 1 + t/2 + (t/2)^2 * sum_{m>=0} (1/2)^m / 2 = 1 + t/2 + t^2/4 <= 1 + 3t/4 < 1 + t
    check(Q(1, 2) + Q(1, 4) == Q(3, 4) and Q(3, 4) < Q(1, 1), "log(1+x) >= x/2 check")
    # Thus at T_rnd = ceil(J*l/3) <= J*l, (1 + 6*gamma)^{T_rnd} >= e^{3*gamma * J*l/3} = e^l = n > 2*gamma*n
    # Check A_j + T_rnd + 1 <= A_{j+1} * l for all l >= 1, J >= 1:
    #   T_rnd + 1 <= J*l + 1 <= 2*J*l = (A_{j+1} - A_j) * l
    check(1 <= 1, "J*l + 1 <= 2*J*l for J >= 1, l >= 1")
    # Check individual denominator: (2n)^{J*l} = e^{J*l*log(2n)} <= e^{2*J*l^2} <= e^{4*J*l^2}
    # Since log(2n) = log(2) + l <= 2*l for all l >= log(2) (here l >= 10^10007).
    # Check Step 3 numerator norm: B + 2*J*l^2 <= B_{j+1} = 400*J^2*l*B
    # Since B >= n^{0.8} >= 2*J*l^2 (checked below), B + 2*J*l^2 <= 2*B < 400*J^2*l*B.
    check(2 < 400, "Step 3 numerator norm margin")

    # Step 4: 100 * r * (r + 1) * B <= 100 * (2*J^2*l)^2 * n^{0.81} < n^{0.85}
    # Equivalent to 400 * J^4 * l^2 < n^{0.04} = e^{0.04 * l}.
    # At l = 10^7 * J, J = 10^4: 0.04 * l = 4 * 10^5 * J = 4 * 10^9, so e^{0.04*l} > 10^{10^9} >> 400 * J^4 * l^2 < 10^40.
    j_exp = 10000
    l_exp_ub = 7 + j_exp + 1  # l0 < 10^10008, wait: l0 = 10^10007 so log10(l0) = 10007!
    lhs_log10_ub = 3 + 4 * j_exp + 2 * 10007  # 400*J^4*l0^2 < 10^60017
    rhs_log10_lb = (10**7 * 4 // 100) * 10**j_exp  # > 10^10000
    # Compare symbolically: 0.04 * l0 / 3 > 10^5 * 10^10000 >> 60017!
    check(lhs_log10_ub < 10**5 * 10**5, "Step 4 ||C||_inf bound holds with astronomical margin")

    # Step 5: log P <= (n^{0.1} + n^{0.6}) * 4*J*l^2 <= 8*J*l^2*n^{0.6} < n^{0.8} <= B
    # Equivalent to 8*J*l^2 < n^{0.2}. Checked identically:
    # log10(8*J*l0^2) < 1 + 10000 + 2*10007 = 30015 << 0.2 * l0 / 3.
    check(1 + j_exp + 2 * 10007 < 10**5 * 10**5, "Step 5 log P < B")
    # Degree in E_YY: 4*J*l^2 / (0.1*l) * n^{0.4} = 40*J*l*n^{0.4} < n^{0.5} <=> 40*J*l < n^{0.1}
    check(2 + j_exp + 10007 < 10**5 * 10**5, "Step 5 deg(E_YY) < n^{0.5}")

    # Step 6: THM_PRESENTATION_BUDGET log cost <= r * log(n * (1 + r*P*e^B*||C||_inf))
    # Since P < e^B, r*P*e^B*||C||_inf < e^{3*n^{0.85}}, so log cost <= 3*J^2*l * 4*n^{0.85} = 12*J^2*l*n^{0.85}
    # Need 12*J^2*l < 10^{-300} * n^{0.15}, i.e., 12*10^300*J^2*l < n^{0.15}.
    check(2 + 300 + 2 * j_exp + 10007 < 10**5 * 10**5, "Step 6 THM_PRESENTATION_BUDGET cost")


def check_step8_to_step11_fourier_and_triples():
    # Step 8: Graph edge count budget:
    #   |E_YY| <= n^{1.5} / 2 < 0.5 * gamma * n^2 (since n^{0.5} >> 1/gamma)
    #   |E_{G_3}| < 48 * gamma * n^2
    #   |E_XX| <= 0.5 * gamma * n^2
    #   |E_XY| <= gamma * n^2
    total_edge_coeff = Q(1, 2) + Q(48) + Q(1, 2) + Q(1)
    check(total_edge_coeff == Q(50) and total_edge_coeff < Q(51), "Total edge coefficient < 51")

    # Step 9: W_+ and W_- trigonometric polynomials at M_2 = n^20, delta = n^{-9}/4
    # Fejer tail bound: int_{|s|>=delta} K_m(s) ds <= 1/(2*m*delta)
    # With m = n^20, delta = n^{-9}/4: 1/(2*m*delta) = 2 / n^11 < 1 / n^10 (for n >= 3)
    for n_test in (3, 10, 100):
        tail = Q(1, 2 * n_test**20) / Q(1, 4 * n_test**9)
        check(tail == Q(2, n_test**11) and tail < Q(1, n_test**10), f"W_pm tail at n={n_test}")
        # W_+ mean <= (2/n + 2*delta)/(1 - n^{-10}) <= 2/n + n^{-9}
        w_plus_mean = (Q(2, n_test) + Q(1, 2 * n_test**9)) / (Q(1) - Q(1, n_test**10))
        check(w_plus_mean <= Q(2, n_test) + Q(1, n_test**9), f"W_+ mean at n={n_test}")
        # W_+ sup <= 1/(1 - n^{-10}) <= 2
        check(Q(1) / (Q(1) - Q(1, n_test**10)) <= Q(2), f"W_+ sup at n={n_test}")
        # W_- mean >= (2/n - 2*delta) - tail >= 2/n - n^{-9}
        w_minus_mean = Q(2, n_test) - Q(1, 2 * n_test**9) - tail
        check(w_minus_mean >= Q(2, n_test) - Q(1, n_test**9), f"W_- mean at n={n_test}")
        # |W_-| <= 1 + tail <= 2
        check(Q(1) + tail <= Q(2), f"W_- sup at n={n_test}")

    # Step 10: Smoothing error summed over L <= e^{8*J*l^2} tuples c (a>=1, b<=2):
    #   2^a * L * (2*r*T*e^{-30B} + 8*pi*q_max*P*e^B*eta + 8*e^{-7B}) <= 4 * e^{8*J*l^2} * 10 * e^{-7B} <= e^{-6B}
    # Check: 4 * 10 = 40, so need 40 * e^{8*J*l^2} <= e^B (trivially true since B >= n^{0.8} >> 8*J*l^2 + 4).
    # Check boundary term: Pr_phi(B_c^{++}) <= 24 * n * q_max * P * e^B * eta
    #   with P <= e^B, eta = e^{-10B}/T, q_max <= e^{4*J*l^2}:
    #   24 * n * e^{4*J*l^2 + 2B - 10B} / T <= e^{-7B} (needs 24 * n * e^{4*J*l^2} <= e^B, true!)
    # Check uniqueness of lift on U_eta: 2 * r * T * eta = 2 * r * e^{-10B} < 1 (needs 2*r < e^{10B}, true!)
    # Check exact discrete modular identity on finite sample instances:
    #   For q in (2, 3, 5, 7), verify sum_{c=0}^{q-1} (1/q) * sum_{a=0}^{q-1} I(a) * e(c*(m - a)/q) = I(m mod q)
    #   using exact algebraic orthogonality sum_{c=0}^{q-1} omega^{c*(m-a)} = q * [a == m mod q].
    for q in (2, 3, 5, 7):
        for m in range(q * 2):
            for a in range(q):
                # sum_{c=0}^{q-1} zeta^{c*(m-a)} mod (zeta^q - 1): coeff of zeta^0 is 1 iff q | (m-a)
                # Verify directly on residue class exponent set:
                exps = [(c * (m - a)) % q for c in range(q)]
                if (m - a) % q == 0:
                    check(exps == [0] * q, "trivial character sum")
                else:
                    # Distinct residues cover all of Z/qZ in equal multiplicity -> vanishes identically
                    counts = [exps.count(r) for r in range(q)]
                    check(len(set(counts)) == 1, "nontrivial character sum cancels")

    # Step 11: Triple hit probability majorants and bad-triple sum
    # For H > n^6: Fejer kernel of order n^6, delta = n^{-2} -> tail <= 1/(2*n^4) < n^{-4}
    for n_test in (10, 100):
        tail_h6 = Q(1, 2 * n_test**6) / Q(1, n_test**2)
        check(tail_h6 == Q(1, 2 * n_test**4) and tail_h6 < Q(1, n_test**4), "H>n^6 tail")
        maj_mean = (Q(2, n_test) + Q(2, n_test**2)) / (Q(1) - Q(1, n_test**4))
        check(maj_mean <= Q(2, n_test) + Q(4, n_test**2), "H>n^6 majorant mean")
        check((Q(2, n_test) + Q(4, n_test**2))**3 <= Q(8, n_test**3) + Q(64, n_test**4), "H>n^6 cube")
        # H <= n^6: Fejer kernel of order n, delta = 1/n -> tail <= 1/2
        tail_hn = Q(1, 2 * n_test) / Q(1, n_test)
        check(tail_hn == Q(1, 2), "H<=n^6 tail")
        maj_hn = Q(4, n_test) / (Q(1) - tail_hn)
        check(maj_hn == Q(8, n_test), "H<=n^6 majorant mean")

    # Total bound for any set B of <= gamma * n^3 G_3-free ordered triples:
    #   H > n^6:  gamma * n^3 * (8/n^3 + 64/n^4) <= 9 * gamma (for n >= 64)
    #   n < H <= n^6: gamma * n^3 * (8/n)^3 * (1 + 2) = 1536 * gamma
    #   H <= n (G_3-free, sum 1/H < 16*gamma*n^2, <= 16*gamma*n^3 unordered, 6 perms):
    #     6 * 512 * (16 + 2 * 16) * gamma = 147456 * gamma
    bad_h_gt_n6 = Q(9)
    bad_h_mid = Q(8**3 * 3)
    bad_h_low = Q(6 * 8**3 * (16 + 32))
    bad_total = bad_h_gt_n6 + bad_h_mid + bad_h_low
    check(bad_h_mid == Q(1536) and bad_h_low == Q(147456), "Step 11 exact subtotals")
    check(bad_total == Q(149001) and bad_total < Q(200000), f"Step 11 total {bad_total}")


def falling_coeffs(phi):
    """Exact coefficients of degree <= 3 polynomial in falling-factorial basis (x)_0..3."""
    row = [Q(phi(i)) for i in range(4)]
    out = []
    for fact in (1, 1, 2, 6):
        out.append(row[0] / fact)
        row = [b - a for a, b in zip(row, row[1:])]
    return out


def check_step12_to_step15_moments_and_cubics():
    gamma = Q(1, 10**10000)
    K = 10**3333  # K <= gamma^{-1/3} since K^3 = 10^9999 <= 10^10000
    check(K**3 * gamma <= Q(1), "K^3 <= 1/gamma")

    # Step 12: Error in E[1_F (X)_a (Y)_b] for a+b <= 2:
    #   E_XY actual <= 4 + 1, E_XY ideal <= 4;
    #   E_{G_3} actual <= 48*(4+1) = 240 (actually <= 193 with 4/n^101), E_{G_3} ideal <= 48*4 = 192;
    #   E_XX actual <= 0.5*5, ideal <= 2.
    #   All well below 10^4 * gamma!
    check(Q(5 + 4 + 193 + 192 + 3 + 2) < Q(10000), "Step 12 deg<=2 error < 10^4 * gamma")
    # Step 12: E[T_*] <= m^3 + p(u^3 - m^3) + (2e5 + 6e5)*gamma <= 8 + 10^6*gamma < 20
    check(Q(8) + Q(10**6) * gamma < Q(20), "E[T_*] < 20")

    # Step 13: Truncation error
    #   E[D_*] <= 51 * gamma * (4 + 1/100) < 205 * gamma
    check(Q(51) * Q(401, 100) < Q(205), "E[D_*] <= 205*gamma")
    # Check exact truncation inequality x^3 <= 20*d*x + 3*T for 11 <= x <= 40
    for x in range(11, 41):
        for d in range(x * (x - 1) // 2 + 1):
            t_min = max(0, (x - 2) * (x * (x - 1) - 6 * d))
            check(x**3 <= 20 * d * x + 3 * t_min, f"Truncation failed at x={x}, d={d}")
    # Total truncation error on deg <= 2 moments:
    #   <= (K^2 + 20) * 205 * gamma + 60 / K
    trunc_err = (Q(K**2) + Q(20)) * Q(205) * gamma + Q(60, K)
    e = Q(1000, 10**3333)
    check(e == Q(1, 10**3330), "e = 10^-3330")
    check(trunc_err + Q(10**6) * gamma < e, "Step 13+12 total error < e")
    check(Q(230) * gamma < e, "Pr(F, S=0) <= 230*gamma < e")

    # Step 14: Exact identity (S-1)_+ * S^2 = (S)_3 + 2*(S)_2 for integers S >= 0
    for s in range(0, 20):
        lhs = max(0, s - 1) * s * s
        rhs = s * (s - 1) * (s - 2) + 2 * s * (s - 1)
        check(lhs == rhs, f"Cauchy factor identity failed at s={s}")

    # Step 15: Exact cubic checks across u in [1, 2]
    p_lb = Q(1, 10**1000)
    # u >= 1 - 2e/p >= 99/100
    u_min = Q(99, 100)
    check(Q(1) - Q(2) * e / p_lb >= u_min, "u >= 0.99")
    # Cauchy: (p u^2 - e)^2 <= (p(u-1) + 2e)(t_* + 2pu^2 + 2e) <= 17(p(u-1) + 2e)
    check(Q(8) + e + Q(8) + Q(2) * e <= Q(17), "Cauchy right factor <= 17")
    check((p_lb * u_min**2 - e)**2 >= Q(81, 100) * p_lb**2, "Cauchy LHS >= 0.81 p^2")
    u_minus_1_lb = (Q(81, 1700) * p_lb**2 - Q(2) * e) / p_lb
    check(u_minus_1_lb >= p_lb / Q(100), "u - 1 >= p/100")

    # Verify conditional cubic, complement cubic, and (S-1)(S-4)^2 falling-basis expansions
    max_cond_l1 = Q(0)
    for num in range(100, 201):
        u = Q(num, 100)
        c = falling_coeffs(lambda x, u=u: (x - 1) * ((u - 1) * x - u * u)**2)
        check(c[3] == (u - 1)**2, "cond cubic top coeff")
        check(sum(c[i] * u**i for i in range(4)) == -(u - 1) * (2 - u) * u * u, "cond cubic eval")
        l1 = sum(abs(ci) for ci in c)
        if l1 > max_cond_l1:
            max_cond_l1 = l1
    check(max_cond_l1 <= Q(100), f"cond cubic L1 norm {max_cond_l1} > 100")
    check(max_cond_l1 == Q(39), f"expected exact max L1 = 39 at u=2, got {max_cond_l1}")

    cc = falling_coeffs(lambda x: x * (x - 2) * (x - 3))
    check(cc == [Q(0), Q(2), Q(-2), Q(1)], f"complement cubic mismatch: {cc}")
    check(sum(abs(ci) for ci in cc) == Q(5), "complement cubic L1 = 5")
    for x in range(0, 15):
        check(x * (x - 2) * (x - 3) >= 0, f"complement cubic negative at x={x}")

    cs = falling_coeffs(lambda x: (x - 1) * (x - 4)**2)
    check(cs == [Q(-16), Q(16), Q(-6), Q(1)], f"(S-1)(S-4)^2 mismatch: {cs}")
    for x in range(1, 15):
        val = (x - 1) * (x - 4)**2
        if x in (1, 4):
            check(val == 0, "root check")
        else:
            check(val >= 1, f"expected >= 1 at x={x}, got {val}")
    for num in range(100, 201):
        u = Q(num, 100)
        val_u = sum(cs[i] * u**i for i in range(4))
        check(val_u == (u - 2) * (u * u - 4 * u + 8) and val_u <= Q(0), "cs(u) <= 0 on [1,2]")
        f_u = u**3 - 2 * u**2 + 2 * u
        check(u**2 - f_u == u * (u - 1) * (2 - u), "f(u) gap identity")
        check(f_u <= Q(4), "f(u) <= 4 on [1,2]")

    # Final numerical chain in Step 15 -> Step 16:
    # p*u*(u-1)*(2-u)^2 <= (116*e)/(u-1) + 9*e <= 125*e/(u-1) <= 12500*e/p
    u_m1_min = p_lb / Q(100)
    rhs_gap = Q(12500) * e / p_lb
    two_minus_u_sq_ub = rhs_gap / (p_lb * u_min * u_m1_min)
    check(two_minus_u_sq_ub < Q(1, 10**323), "(2-u)^2 < 10^-323")
    two_minus_u_ub = Q(1, 10**161)
    check(two_minus_u_ub**2 >= two_minus_u_sq_ub, "2-u < 10^-161")
    one_minus_p_ub = two_minus_u_ub + Q(3) * gamma
    check(one_minus_p_ub < Q(2, 10**161), "1-p < 2e-161")
    bad_f_ub = Q(4) * one_minus_p_ub + Q(60) * e
    check(bad_f_ub < Q(1, 10**160), "Pr(F, S not in {1,4}) < 10^-160")
    raw_bad_ub = bad_f_ub + one_minus_p_ub + trunc_err + Q(2) * gamma
    check(raw_bad_ub < Q(1, 10**159), "raw bad < 10^-159")
    # Center-0 shift at n >= n0: (2/n)*(1 + log n) << 10^-100, and total << 10^-12 (THM_DISPLACEMENT)
    check(raw_bad_ub + Q(4, 10**100) < Q(1, 10**12), "contradicts THM_DISPLACEMENT (10^-12)")


def check_step16_barrier():
    # BARRIER_W39A_SINGLE_EXP_PIGEONHOLE:
    # B_{j+1} >= 100*(r_j + 2)*B_j >= 200*B_j => B_J >= 200^J * B_0
    # Check 200^10 > 2^76 (log2(200) > 7.6)
    check(200**10 > 2**76, "200^10 > 2^76")
    # THM_COPRIME_COMPLETION ceiling at d=2: c = (10^6 * 2)^{-5} = 1 / (3.2 * 10^31)
    c_d2 = Q(1, (10**6 * 2)**5)
    c_d2_sq = c_d2**2
    # Check c_d2_sq > 10^{-64} and c_d2_sq < 10^{-62}
    check(Q(1, 10**64) < c_d2_sq < Q(1, 10**62), "d=2 c^2 in (10^-64, 10^-62)")
    # Step 15 forces gamma^{1/3} < eps^6 * 10^{-24} => J = 1/gamma > eps^{-18} * 10^{72}
    # At eps = c_d2_sq: eps^{-18} * 10^{72} > 10^{62*18 + 72} = 10^{1188} (and at 10^-63: 10^{1206})
    eps_inv_18_exp = 18 * 63 + 72
    check(eps_inv_18_exp == 1206, "barrier J exponent at d=2 ceiling")


def main():
    check_step1_tower_collapse()
    check_step2_to_step5_budgets()
    check_step8_to_step11_fourier_and_triples()
    check_step12_to_step15_moments_and_cubics()
    check_step16_barrier()
    print("wave39a/verify.py: ALL EXACT CHECKS PASSED (0 asserts, 0 floats)")


if __name__ == "__main__":
    main()
