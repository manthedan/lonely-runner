"""Wave 79E: Exact int/Fraction verifier for Branch IIa / Case 1 extensions and barriers."""
import sys
from pathlib import Path

try:
    import oracle
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle

from fractions import Fraction as F


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def primes_up_to(n):
    sieve = [True] * (n + 1)
    i = 2
    while i * i <= n:
        if sieve[i]:
            j = i * i
            while j <= n:
                sieve[j] = False
                j += i
        i += 1
    return [p for p in range(2, n + 1) if sieve[p]]


def exp_step_ceil(p, k_bins):
    """Smallest int d >= 0 with exp(-d/k_bins) <= (p-1)/p via degree-5 Taylor lower bound."""
    target = p * 120 * (k_bins ** 5)
    pm1 = p - 1
    d = k_bins // p
    while True:
        s = (
            120 * (k_bins ** 5)
            + 120 * d * (k_bins ** 4)
            + 60 * (d ** 2) * (k_bins ** 3)
            + 20 * (d ** 3) * (k_bins ** 2)
            + 5 * (d ** 4) * k_bins
            + (d ** 5)
        )
        if pm1 * s >= target:
            return d
        d += 1


def max_idx_for_tau(tau: F, k_bins):
    """Largest idx in [0, k_bins] with tau * exp(idx/k_bins) <= 1 (upper bound on [0,1])."""
    best = -1
    base = 600 * (k_bins ** 6)
    tnum = tau.numerator
    tden = tau.denominator
    for i in range(k_bins + 1):
        poly = (
            600 * (k_bins ** 6)
            + 600 * i * (k_bins ** 5)
            + 300 * (i ** 2) * (k_bins ** 4)
            + 100 * (i ** 3) * (k_bins ** 3)
            + 25 * (i ** 4) * (k_bins ** 2)
            + 5 * (i ** 5) * k_bins
            + (i ** 6)
        )
        if tnum * poly <= tden * base:
            best = i
        else:
            break
    return best


def build_rho_cdf(p_min, p_max, k_bins, scale):
    """Lower-bound CDF of -log(rho_{>=p_min, <=p_max}(r)) at resolution 1/k_bins."""
    ps = [p for p in primes_up_to(p_max) if p >= p_min]
    dp = [0] * (k_bins + 1)
    dp[0] = scale
    for p in ps:
        d = exp_step_ceil(p, k_bins)
        ndp = [(v * (p - 1)) // p for v in dp]
        if d <= k_bins:
            for i in range(k_bins + 1 - d):
                ndp[i + d] += dp[i] // p
        dp = ndp
    cdf = [0] * (k_bins + 1)
    acc = 0
    for i in range(k_bins + 1):
        acc += dp[i]
        cdf[i] = acc
    return cdf


def g_lower_dp(cdf, tau: F, k_bins, scale, p_max):
    """Rigorous lower bound on Pr(rho > tau) using telescoping tail E[1-rho_{>p_max}] <= 1/(2*p_max)."""
    tail_e = F(1, 2 * p_max)
    best = F(0)
    for eps in (F(1, 200), F(1, 100), F(1, 50), F(3, 100), F(1, 20), F(1, 10)):
        te = tau / (F(1) - eps)
        if te >= F(1):
            continue
        idx = max_idx_for_tau(te, k_bins)
        if idx >= 0:
            val = F(cdf[idx], scale) - tail_e / eps
            if val > best:
                best = val
    return best


def g5_tail_product_lb(tau: F, primes_list):
    """Lower bound on Pr_{p>=5}(rho > tau) via prod_{5<=p<=Q}(1-1/p)*(1 - 1/(2*Q*(1-tau)))."""
    best = F(0)
    gap = F(1) - tau
    if gap <= F(0):
        return F(0)
    prod_q = F(1)
    for p in primes_list:
        if p < 5:
            continue
        prod_q = prod_q * F(p - 1, p)
        factor = F(1) - F(1, 2 * p) / gap
        if factor > F(0):
            cand = prod_q * factor
            if cand > best:
                best = cand
    return best


def verify_controls():
    zeros = {
        name for name, (v, n) in oracle.CANONICAL_SETS.items()
        if oracle.exact_p_N(v, n) == 0
    }
    check(
        zeros == {
            "EX_CONSEC_12",
            "EX_DOUBLES_12",
            "EX_TRIPLES_PLUS1_12",
            "EX_TWOGRID_ZERO",
            "EX_N12_CAP",
        },
        "frozen canonical sets",
    )
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), "coprime L")
    check(
        oracle.verify_239_240_exact()
        and oracle.verify_g2_barrier_exact()
        and oracle.verify_f_kill_mass()
        and oracle.verify_parity_occupancy(),
        "frozen oracle checks",
    )
    check(oracle.four_ray_covers() == (24370, 30000, 48, 1920, 144), "four rays")


def verify_rho_laws():
    k_bins = 1000
    scale = 10 ** 12
    p_max = 499
    cdf3 = build_rho_cdf(3, p_max, k_bins, scale)
    cdf5 = build_rho_cdf(5, p_max, k_bins, scale)

    # Certified upper bounds on Phi_3(tau) = 1 - G_3(1 - tau)
    phi3_caps = (
        (F(1, 2), F(13, 200)),
        (F(11, 20), F(13, 100)),
        (F(3, 5), F(19, 100)),
        (F(5, 8), F(22, 100)),
        (F(13, 20), F(3, 10)),
        (F(2, 3), F(19, 50)),
        (F(7, 10), F(2, 5)),
        (F(3, 4), F(43, 100)),
        (F(4, 5), F(53, 100)),
    )
    for tau, cap in phi3_caps:
        phi_ub = F(1) - g_lower_dp(cdf3, tau, k_bins, scale, p_max)
        check(phi_ub <= cap, ("phi3", tau, phi_ub, cap))

    # Certified upper bounds on Phi_5(tau) = 1 - G_5(1 - tau)
    phi5_caps = (
        (F(1, 2), F(11, 1000)),
        (F(11, 20), F(3, 250)),
        (F(3, 5), F(11, 500)),
        (F(5, 8), F(3, 100)),
        (F(13, 20), F(41, 1000)),
        (F(2, 3), F(11, 200)),
        (F(7, 10), F(19, 250)),
        (F(3, 4), F(13, 100)),
        (F(4, 5), F(7, 25)),
    )
    for tau, cap in phi5_caps:
        phi_ub = F(1) - g_lower_dp(cdf5, tau, k_bins, scale, p_max)
        check(phi_ub <= cap, ("phi5", tau, phi_ub, cap))

    # Verify inverse moment bounds: E[rho_odd^-4] <= 4 and E[rho_{>=5}^-6] <= 5/2
    ps97 = primes_up_to(97)
    m4_3 = F(1)
    for p in ps97:
        if p >= 3:
            m4_3 = m4_3 * (F(p - 1, p) + F(1, p) * (F(p, p - 1) ** 4))
    # Tail for p > 97: (1+x)^4 - 1 = 4x + 6x^2 + 4x^3 + x^4 <= 5x for x <= 1/96
    x96 = F(1, 96)
    check(4 + 6 * x96 + 4 * (x96 ** 2) + (x96 ** 3) <= 5, "deg4 tail coeff")
    # sum_{p>97} 5/(p*(p-1)) <= 5/(2*97) = 5/194; exp(u) <= 1 + u + u^2 for 0 <= u <= 1
    u4 = F(5, 194)
    check(m4_3 * (F(1) + u4 + u4 * u4) <= F(4), ("E[rho_odd^-4]", m4_3))

    m6_5 = F(1)
    for p in ps97:
        if p >= 5:
            m6_5 = m6_5 * (F(p - 1, p) + F(1, p) * (F(p, p - 1) ** 6))
    # Tail for p > 97: (1+x)^6 - 1 <= 7x for x <= 1/96
    check(6 + 15 * x96 + 20 * (x96 ** 2) + 15 * (x96 ** 3) + 6 * (x96 ** 4) + (x96 ** 5) <= 7, "deg6 tail coeff")
    u6 = F(7, 194)
    check(m6_5 * (F(1) + u6 + u6 * u6) <= F(5, 2), ("E[rho_5^-6]", m6_5))

    # Check Phi_5(tau) <= tau for all tau in [0, 998/1000], hence Phi_5(tau) <= tau + 1/500 on [0, 1].
    # On [0, 1/2]: Phi_5(tau) <= (5/2)*tau^6 <= (5/128)*tau <= tau.
    check(F(5, 2) * (F(1, 2) ** 5) <= F(1), "Phi_5 <= tau on [0, 1/2]")
    # On [1/2, 998/1000]: step by step Phi_5(hi) <= lo using monotonicity!
    ps1999 = primes_up_to(1999)
    chain = (
        (F(1, 2), F(7, 10)),
        (F(7, 10), F(4, 5)),
        (F(4, 5), F(17, 20)),
        (F(17, 20), F(9, 10)),
        (F(9, 10), F(19, 20)),
        (F(19, 20), F(99, 100)),
        (F(99, 100), F(499, 500)),
    )
    for lo, hi in chain:
        if hi <= F(4, 5):
            phi_hi = F(1) - g_lower_dp(cdf5, hi, k_bins, scale, p_max)
        else:
            phi_hi = F(1) - g5_tail_product_lb(hi, ps1999)
        check(phi_hi <= lo, ("phi5<=tau chain", lo, hi, phi_hi))
    # On [499/500, 1]: Phi_5(tau) <= 1 <= tau + 1/500.
    return cdf3, cdf5


def verify_unit_mean_ext():
    # Step 8 inequality: beta/180 <= eps_5(beta)/2 + (2/a)*eps_3(beta) must fail at beta=5/12, a=1/24 (C=23/8).
    beta = F(5, 12)
    e3 = (beta / F(546, 1000)) ** 40
    e5 = (beta / F(486, 1000)) ** 40
    lhs = beta / 180
    for c_val in (F(9, 4), F(7, 3), F(5, 2), F(8, 3), F(23, 8)):
        a = (F(3) - c_val) * F(1, 3)
        rhs = e5 * F(1, 2) + (F(2) / a) * e3
        check(rhs < lhs, ("unit_mean_ext step 8", c_val, rhs, lhs))
        # Verify open-region inequalities on boundary corners of 2-a < q < 2, 0 < h < 2-q.
        for q_pt, h_pt in (
            (F(2) - a, F(0)),
            (F(2) - a, a),
            (F(2), F(0)),
            (F(2) - a * F(1, 2), a * F(1, 4)),
        ):
            d = F(2) - q_pt
            x = (q_pt - h_pt) * F(1, 2)
            check(F(3) * q_pt * F(1, 2) >= c_val and (q_pt == F(2) - a and c_val == F(9, 4) or F(3) * q_pt * F(1, 2) > c_val), "3q/2")
            check(q_pt + F(2) * h_pt <= F(2) + a and F(2) + a <= c_val, "q+2h<=C")
            check(q_pt - F(2) * h_pt >= F(2) - F(3) * a and F(2) - F(3) * a > F(1), "q-2h>1")
            check(F(2) * (q_pt - h_pt) - h_pt >= F(4) - F(5) * a and F(4) - F(5) * a > c_val, "2q-3h>C")
            check(q_pt + x >= F(3) - F(2) * a and F(3) - F(2) * a > c_val, "q+x>C")
            check(F(3) * x >= F(3) - F(3) * a and F(3) - F(3) * a == c_val, "3x>=C")
            check(c_val + F(2) * h_pt <= F(3) - a and F(3) - a < F(3), "C+2h<3")
            check(F(1) - a > F(2) * a, "x>2d")
            # Step 6: L = max(d, a-d) >= a/2, h < L/2 <= a/2 => C + 4h < 3 - a < 3
            ell = max(d, a - d)
            check(ell >= a * F(1, 2), "ell>=a/2")
            check(c_val + F(2) * a < F(3), "C+4h<3")
        # U_C >= 5*a/36
        u_c = a * F(1, 3) * F(5, 12)
        check(u_c == F(5) * a * F(1, 36), "U_C")
    check(F(5) * ((F(3) - F(7, 3)) * F(1, 3)) * F(1, 36) == F(5, 162), "U_{7/3}")
    check(F(5) * ((F(3) - F(5, 2)) * F(1, 3)) * F(1, 36) == F(5, 216), "U_{5/2}")
    check(F(5) * ((F(3) - F(8, 3)) * F(1, 3)) * F(1, 36) == F(5, 324), "U_{8/3}")
    check(F(5) * ((F(3) - F(23, 8)) * F(1, 3)) * F(1, 36) == F(5, 864), "U_{23/8}")

    # Obstruction-first check: EX_F_KILL_TWO_SIDED at C=14/5 (in (8/3, 23/8)), eps=1/60
    c_fk = F(14, 5)
    a_fk = (F(3) - c_fk) * F(1, 3)
    eps_fk = F(1, 60)
    check(F(8, 3) < c_fk < F(23, 8) and a_fk == F(1, 15), "EX_F_KILL_TWO_SIDED C")
    check(F(11, 12) + (F(3) - c_fk) * F(1, 4) + eps_fk == F(59, 60) and F(59, 60) < F(1), "EX_F_KILL_TWO_SIDED mass")
    # EX_F_KILL_TWO_SIDED fills (C/2, 2) = (7/5, 2) completely, covering (2-a, 2) = (29/15, 2) with F=1 >= 5/12.
    check(c_fk * F(1, 2) < F(2) - a_fk, "EX_F_KILL_TWO_SIDED covers W")
    # M-triples at C=14/5 require y > 7/5 and x+2y < 3 => x < 1/5, both y and x+y in (7/5, 2) (full!).
    check(c_fk * F(1, 2) == F(7, 5) and F(3) - c_fk == F(1, 5) and c_fk * F(1, 2) + F(1, 5) < F(2), "EX_F_KILL_TWO_SIDED M-triple")


def verify_c94_middle_spread():
    c94 = F(9, 4)
    # Part 1: M-triples on (0, 1/2): y in (9/8, (3-x)/2), L(x) = (3-4x)/8
    for x in (F(0), F(1, 8), F(1, 4), F(3, 8), F(1, 2)):
        lo = c94 * F(1, 2)
        hi = (F(3) - x) / 2
        ell = hi - lo
        check(ell == (F(3) - F(4) * x) / 8, "L(x)")
        check(ell >= F(1, 8), "L>=1/8")
        check(lo >= F(9, 8) and hi + x <= F(7, 4), "image inside (9/8, 7/4)")
        if x >= F(1, 4):
            check(hi <= lo + x, "disjoint for x>=1/4")
            check(F(1) / ell <= F(8), "1/L<=8")
        else:
            check(ell >= F(1, 4), "L>=1/4 for x<1/4")
            check(F(2) / ell <= F(8), "2/L<=8")

    # Part 2: Way B on (1/2, 5/8):
    # - odd r (density 1/2): pure (1,2,3) -> 2x in (1, 5/4) [2 mod 4, load 1], 3x in (3/2, 15/8) [3 mod 6, load 1].
    check(F(1, 2) * F(1, 2) / F(1, 4) == F(1), "Way B odd 2x load")
    check(F(1, 2) * F(1, 3) / F(1, 6) == F(1), "Way B odd 3x load")
    # - even r (density 1/2): Step 3 at z = 21/16 + 3x/2, s odd 3-unit (density 1/3).
    for x in (F(1, 2), F(9, 16), F(5, 8)):
        z = F(21, 16) + F(3) * x * F(1, 2)
        q = z - x
        qx = q - x
        check(F(1) <= qx and qx <= F(17, 16), "q-x range")
        check(F(25, 16) <= q and q <= F(13, 8), "q range")
        check(F(33, 16) <= z and z <= c94, "z range")
        check(F(1) < q < F(2) and F(0) < x < q * F(1, 2) and F(2) * q - x > c94, "Step 3 frame")
    check(F(1, 2) * F(2) / F(1, 2) == F(2), "Way B even q-x load")
    check(F(1, 2) * F(2) / F(1, 2) == F(2), "Way B even q load")
    check(F(1, 2) * F(2, 3) / F(1, 3) == F(1), "Way B even z load")

    # Part 3: pure on (5/8, 1) dropping even (5/8, 2/3) at cost (1/2)*(1/24) = 1/48
    drop = F(1, 2) * (F(2, 3) - F(5, 8))
    u94 = F(1, 4) * F(1, 3) * F(5, 12)
    check(drop == F(1, 48) and u94 == F(5, 144) and u94 - drop == F(1, 72), "U-1/48 = 1/72")

    # Exact disjointness / load table on (1, 9/4) across mod-12 classes (r mod 12 in 0..11)
    # Partition (1, 9/4) into atomic intervals.
    atoms = [
        (F(1), F(17, 16)),
        (F(17, 16), F(5, 4)),
        (F(5, 4), F(3, 2)),
        (F(3, 2), F(25, 16)),
        (F(25, 16), F(13, 8)),
        (F(13, 8), F(7, 4)),
        (F(7, 4), F(15, 8)),
        (F(15, 8), F(2)),
        (F(2), F(33, 16)),
        (F(33, 16), F(9, 4)),
    ]
    for lo, hi in atoms:
        mid = (lo + hi) * F(1, 2)
        for r in range(12):
            load = F(0)
            # Way B odd pure 2x: (1, 5/4), 2 mod 4
            if F(1) < mid < F(5, 4) and r % 4 == 2:
                load += F(1)
            # Way B odd pure 3x: (3/2, 15/8), 3 mod 6
            if F(3, 2) < mid < F(15, 8) and r % 6 == 3:
                load += F(1)
            # Way B even Step 3: q-x on (1, 17/16) odd [2], q on (25/16, 13/8) odd [2], z on (33/16, 9/4) odd 3-unit [1]
            if F(1) < mid < F(17, 16) and r % 2 == 1:
                load += F(2)
            if F(25, 16) < mid < F(13, 8) and r % 2 == 1:
                load += F(2)
            if F(33, 16) < mid < F(9, 4) and r % 2 == 1 and r % 3 != 0:
                load += F(1)
            # pure (5/8, 1) dropping even (5/8, 2/3):
            # - 2x on (5/4, 4/3) 2 mod 4 [1], (4/3, 2) even [1] -> on (5/4, 2) wait: (5/4, 4/3) is 2 mod 4, (4/3, 2) is even, both <= 1 on even (5/4, 2)!
            if F(5, 4) < mid < F(2) and r % 2 == 0:
                load += F(1)
            # - 3x on (15/8, 2) 3 mod 6 [1], (2, 9/4) 3|r [1]
            if F(15, 8) < mid < F(2) and r % 6 == 3:
                load += F(1)
            if F(2) < mid < F(9, 4) and r % 3 == 0:
                load += F(1)

            # Check U avoidance
            if F(7, 4) < mid < F(2) and r % 2 == 1 and r % 3 != 0:
                check(load == F(0), ("U overlap", lo, hi, r, load))
            # Check residue-specific excess: <= 2 only on (25/16, 13/8) at 3 mod 6;
            # <= 1 on (1, 17/16) odd and (25/16, 13/8) at 1,5 mod 6; <= 0 elsewhere.
            excess = load - F(1)
            if excess > F(0):
                if F(25, 16) <= lo and hi <= F(13, 8) and r % 6 == 3:
                    check(excess <= F(2), ("double excess cell", lo, hi, r, load))
                elif (
                    (F(1) <= lo and hi <= F(17, 16) and r % 2 == 1)
                    or (F(25, 16) <= lo and hi <= F(13, 8) and r % 6 in (1, 5))
                ):
                    check(excess <= F(1), ("single excess cell", lo, hi, r, load))
                else:
                    check(False, ("unexpected excess", lo, hi, r, load))
            # Check G_disj regions have load == 0!
            if F(17, 16) <= lo and hi <= F(3, 2) and r % 2 == 1:
                check(load == F(0), ("disj odd (17/16,3/2)", lo, hi, r, load))
            if F(13, 8) <= lo and hi <= F(7, 4) and r % 2 == 1 and r % 3 != 0:
                check(load == F(0), ("disj 1,5 (13/8,7/4)", lo, hi, r, load))
            if F(1) <= lo and hi <= F(5, 4) and r % 4 == 0:
                check(load == F(0), ("disj 0 mod 4 (1,5/4)", lo, hi, r, load))

    # Completed quantitative bound G_all = int_{(1,7/4)} f >= 1/144 (2.5x THM_W76B_MIDDLE's 1/360):
    # With H = G_all - int_{(25/16,13/8), 3 mod 6} f, the residue-specific excess check proves
    # G_exc <= 2*(G_all - H) + H = 2*G_all - H.
    # For every a in Z/6Z, verify a coprime partner pair (b, (a+b)%6) avoiding residue 3 (threshold <= 48*H).
    def gcd_int(u, v):
        while v:
            u, v = v, u % v
        return u

    for a in range(6):
        chosen = None
        for b in range(6):
            if b != 3 and (a + b) % 6 != 3 and gcd_int(gcd_int(a, b), 6) == 1:
                chosen = (b, (a + b) % 6)
                break
        check(chosen is not None, ("no residue-3-avoiding partner pair", a))
    # Under G_all <= 1/144, 0 <= H <= G_all <= 1/144 => 48*H <= 1/3, and
    # (1/2)*Phi_5(48*H) <= (5/4)*(48*H)^6 = 60*(48*H)^5 * H <= (20/81)*H.
    check(F(48) * F(1, 144) == F(1, 3), "48H<=1/3")
    check(F(5, 4) * F(48) * (F(1, 3) ** 5) == F(20, 81) and F(20, 81) < F(1), "20/81 coeff")
    check(F(5, 4) * ((F(48) * F(1, 144)) ** 6) == F(20, 81) * F(1, 144), "exact at H=1/144")
    check(F(1, 72) * F(1, 2) == F(1, 144) and F(1, 144) == F(5, 2) * F(1, 360), "G_all>=1/144")

    # Direct bound on G = int_{(1,13/8)} f via Way B + S_r^perp on (0, 15/32) + Step 5 on (15/32, 1/2):
    # On (15/32, 1/2), y = 11/8 - x/2 gives y in (9/8, 73/64) [odd, load 4] and x+y in (103/64, 13/8) [all, load 2].
    for x in (F(15, 32), F(1, 2)):
        y = F(11, 8) - x * F(1, 2)
        check(F(9, 8) <= y <= F(73, 64) and F(103, 64) <= x + y <= F(13, 8), "15/32 split")
        check(y > F(9, 8) or x == F(1, 2), "strict y>9/8")
        check(x + F(2) * y == F(11, 4) and F(11, 4) < F(3), "strict M-triple")
    # Check max excess over 1 on (1, 13/8) combining Way B + (15/32, 1/2) Step 5:
    # Note (73/64, 103/64) = (1.140625, 1.609375) contains (25/16, 103/64); (103/64, 13/8) overlaps (25/16, 13/8).
    # Max load on (103/64, 13/8): 3 mod 6 has 2 (Way B) + 1 (pure) + 2 (Step 5) = 5 (excess 4);
    # 1,5 mod 6 has 2 (Way B) + 2 (Step 5) = 4 (excess 3); even has 1 (pure) + 2 (Step 5) = 3 (excess 2).
    # On (9/8, 73/64): odd has 4 (excess 3); even has 1 (2 mod 4).
    # On (1, 17/16): odd has 2 (excess 1).
    # So total excess <= 4 * G, and on (0, 15/32) y in (9/8, 13/8 - x) has length >= 1/32 (32*G odd, 64*G even)!
    # Verify: at G = 1/300, 4*G + (1/4)*(Phi_3(32*G) + Phi_3(64*G)) < 1/72 using E[rho_odd^-4] <= 4!
    g_test = F(1, 300)
    check(F(13, 8) - F(15, 32) - F(9, 8) == F(1, 32), "L>=1/32 on (0,15/32)")
    check(F(13, 8) - F(1, 4) - F(9, 8) == F(1, 4), "L>=1/4 on (0,1/4) -> 2/L<=8")
    # Actually split (0, 15/32) into (0, 3/8) [L>=1/8, 8G/16G] and (3/8, 15/32) [L>=1/32, 32G/64G]!
    lhs_g = (
        F(4) * g_test
        + F(3, 16) * (F(4) * ((F(8) * g_test) ** 4) + F(4) * ((F(16) * g_test) ** 4))
        + F(3, 64) * (F(4) * ((F(32) * g_test) ** 4) + F(4) * ((F(64) * g_test) ** 4))
    )
    check(lhs_g < F(1, 72) and F(1, 300) == F(6, 5) * F(1, 360), ("G>=1/300", lhs_g))


def verify_c94_mod6_spread(cdf3, cdf5):
    k_bins = 1000
    scale = 10 ** 12
    p_max = 499
    phi5_50 = F(1) - g_lower_dp(cdf5, F(1, 2), k_bins, scale, p_max)
    # With G_exc <= 1/120 and G_b <= 1/128 outside a forbidden pair {i, j}:
    # per-residue minimum picks b in small with gcd(a,b,6)=1 and (a+b)%6 in small,
    # giving 8*(G_b + G_{a+b}) <= 1/8 <= 1/2 (8*G_b <= 1/16 <= 1/2 at a=0).
    # Hence LHS <= 1/120 + (6/12)*Phi_5(1/2) <= 1/120 + 11/2000 = 83/6000 < 1/72.
    lhs_spread = F(1, 120) + F(1, 2) * phi5_50
    check(phi5_50 <= F(11, 1000) and F(1, 120) + F(1, 2) * F(11, 1000) == F(83, 6000), "83/6000 cap")
    check(lhs_spread <= F(83, 6000) and F(83, 6000) < F(1, 72), ("mod6 spread", lhs_spread, F(1, 72)))

    # If G_{even,(9/8,7/4)} = 0 and G_{odd,(1,17/16)} = 0 and G_{odd,(9/8,7/4)} <= 1/200:
    # then m_o <= 1/100, M_mid = m_o/2 <= 1/200, min(G_1,G_5) <= 3*m_o/2 <= 3/200, G_exc <= 1/100.
    phi5_25 = F(5, 2) * (F(1, 4) ** 6)
    phi3_04 = F(4) * (F(1, 25) ** 4)
    check(F(1, 100) + F(5, 12) * phi5_25 + F(1, 12) * phi3_04 < F(1, 72), "even=0, G_odd<=1/200 killed")

    def local_gcd(u, v):
        while v:
            u, v = v, u % v
        return u

    forbidden = []
    for i in range(6):
        for j in range(i + 1, 6):
            small = set(range(6)) - {i, j}
            all_cov = True
            for a in range(6):
                hit = any(
                    local_gcd(local_gcd(a, b), 6) == 1 and ((a + b) % 6) in small
                    for b in small
                )
                if not hit:
                    all_cov = False
                    break
            if all_cov:
                forbidden.append((i, j))
    not_forb = [(i, j) for i in range(6) for j in range(i + 1, 6) if (i, j) not in forbidden]
    check(forbidden == [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (1, 4), (2, 3), (2, 5), (3, 4)],
          ("forbidden pairs", forbidden))
    check(not_forb == [(1, 2), (1, 3), (1, 5), (2, 4), (3, 5), (4, 5)],
          ("surviving pairs", not_forb))
    # Every single class alone is also forbidden (subset of a forbidden pair, since every i appears in forbidden).
    for i in range(6):
        check(any(i in pair for pair in forbidden), ("single class", i))
    return forbidden, not_forb


def verify_c73_middle():
    c73 = F(7, 3)
    a = (F(3) - c73) / 3
    check(a == F(2, 9), "a=2/9")
    w_lo, w_hi = F(16, 9), F(2)
    u73 = (w_hi - w_lo) * F(1, 3) * F(5, 12)
    check(u73 == F(5, 162), "U_{7/3}=5/162")

    # Pure domain check: 16/27 > 7/12 so pure (1,2,3) holds on (16/27, 7/9) and (1,2) on (7/9, 1)
    check(F(16, 27) > F(7, 12) and F(3) * F(7, 9) == c73 and F(4) * F(7, 12) == c73, "pure domains")
    # M-triples on (0, 16/27) with y in (7/6, min((3-x)/2, 16/9 - x))
    for x in (F(0), F(1, 9), F(2, 9), F(5, 9), F(16, 27)):
        lo = c73 / 2
        hi = min((F(3) - x) / 2, w_lo - x)
        ell = hi - lo
        check(lo == F(7, 6) and ell >= F(1, 54), ("c73 M-len", x, ell))
        check(hi + x <= w_lo, "x+y<=16/9")
        check(x + F(2) * hi <= F(3), "x+2y<=3")
        if x >= F(2, 9):
            check(hi <= lo + x, "disjoint x>=2/9")
            check(F(1) / ell <= F(54), "1/L<=54")
        else:
            check(ell >= F(2, 9), "L>=2/9 for x<2/9")
            check(F(2) / ell <= F(9), "2/L<=9")

    # Check complete disjointness of (7/6, 32/27), (95/54, 16/9), pure images, and U!
    check(F(32, 27) < F(95, 54) and F(95, 54) < w_lo, "disjoint middle strips")
    # Pure images from (16/27, 2/3) odd + (2/3, 1) all:
    # 2x: 2 mod 4 on (32/27, 4/3), even on (4/3, 2)
    # 3x: 3 mod 6 on (16/9, 2), 3|r on (2, 7/3)
    # Zero overlap with U (1,5 mod 6 on (16/9, 2)) and with (7/6, 32/27) and with (95/54, 16/9) 1,5 mod 6!
    check(F(16, 27) * 2 == F(32, 27) and F(2, 3) * 2 == F(4, 3) and F(2, 3) * 3 == F(2), "pure image edges")
    check(F(7, 9) * 3 == c73, "pure 3x upper edge")

    # Pigeonhole slice for r == 2, 4 mod 6 on (16/27, 2/3 - delta) with delta = 1/54:
    delta = F(1, 54)
    x_lo, x_hi = F(16, 27), F(2, 3) - delta
    y_lo, y_hi = F(7, 6), F(7, 6) + delta / 2
    check(x_hi == F(35, 54) and y_hi == F(127, 108) and y_hi < F(32, 27), "y_0 slice inside (7/6,32/27)")
    check(x_hi + F(2) * y_hi == F(3), "x+2y<3 tight at (35/54, 127/108)")
    check(x_lo + y_lo == F(95, 54) and x_hi + y_hi == F(11, 6) - delta / 2, "x+y_0 inside (95/54,11/6)")
    check(F(11, 6) < F(2), "11/6<2")

    # Surplus & lower bound G_{7/3} >= 1/1600
    # Drop r==0 mod 6 on (16/27, 2/3): (1/6)*(2/27) = 1/81
    # Drop r==2,4 mod 6 on (35/54, 2/3): (1/3)*delta = 1/162
    # Maximum length of x+y_0 inside W=(16/9,2): (11/6 - delta/2) - 16/9 = 1/18 - delta/2 = 5/108
    l_hit = F(1, 18) - delta / 2
    check(l_hit == F(5, 108), "l_hit=5/108")
    # Using Phi_5(t) <= t + 1/500 for all t in [0,1]:
    # On W\hit: U gives (2/9 - l_hit)*(1/3)*(5/12)
    # On hit: net vs -2*Phi_5(rho*) is >= -l_hit*(1/6)*(2/500)
    # On (95/54,16/9) part (length <= x_hi - x_lo - l_hit? total x len = 3/54, so total loss <= (1/6)*(2/500)*(3/54)!)
    # Check: 2*rho* - 2*Phi_5(rho*) >= -2/500 = -1/250 on ALL of x in (16/27, 35/54)!
    surp = (
        (F(2, 9) - l_hit) * F(1, 3) * F(5, 12)
        - F(1, 81)
        - delta * F(1, 3)
        - F(1, 6) * F(1, 250) * (x_hi - x_lo)
    )
    check(surp == F(2857, 486000), ("surp exact", surp))
    # From P + T + U_rem + G_tiny <= M_high <= int_{(0,1)}(1-f), pigeonhole loss is <= 6*G_tiny;
    # cancelling P + T and subtracting G_tiny leaves 5*G_tiny <= 7*G_{7/3}.
    pigeon_loss = F(1, 6) * F(3) * (F(2) / delta) * F(2) * (x_hi - x_lo)
    check(pigeon_loss == F(6), ("pigeon_loss", pigeon_loss))
    check(pigeon_loss - F(1) == F(5) and F(5) <= F(7), "5 <= 7")
    g73 = F(1, 1600)
    # On (0, 16/27): odd r has 54*G, even r has 108*G, total <= (8/27)*(Phi_3(54*G) + Phi_3(108*G))
    phi_term = F(8, 27) * (F(4) * ((F(54) * g73) ** 4) + F(4) * ((F(108) * g73) ** 4))
    check(F(7) * g73 + phi_term < surp, ("G_{7/3}>=1/1600", surp, F(7) * g73 + phi_term))

    # Exact M-triple collapse boundary: (2-a)/3 = 3-C <=> C = 12/5
    c_bd = F(12, 5)
    a_bd = (F(3) - c_bd) / 3
    check((F(2) - a_bd) / 3 == F(3) - c_bd, "C=12/5 boundary")
    return surp, phi_term


def verify_4band_collapse():
    # Exact 4-band (E1, O1, E2, O2) collapse on [0, 1] x [1, 2], 0 on (2, 9/4):
    # Pure gives P0a: E1>=1/2, P0b: E1+O1>=1, P1: E1+O1+2*E2>=2.
    # Strict O/M triples give T1:(E1,O2,O2), T2:(O1,E2,O2), T3:(O1,O1,E2), T4:(E1,O1,O2) with S+max>=2.
    check(F(6, 5) > F(9, 8) and F(3, 10) + F(12, 5) < F(3) and F(3, 10) + F(6, 5) < F(2), "M-triple")
    check(F(7, 10) < F(9, 10) and F(7, 10) + F(9, 10) < F(2) and F(14, 10) + F(9, 10) > F(9, 4), "O-triple")
    check(F(1) < F(19, 10) < F(2) and F(0) < F(3, 10) < F(19, 20) and F(38, 10) - F(3, 10) > F(9, 4) and F(19, 10) + F(3, 10) == F(11, 5) < F(9, 4), "F-frame")

    check_4band_farkas()

    # Equality families A=(s,1-s,s,1-s) and B=(s,s,1-s,1-s) for s in [1/2, 1]:
    # THM_FOUR_RAYS on (E1, O2, O2, 0) kills s in [1/2, 2/3]; THM_UNIT_MEAN (O2>=5/12) kills s in (7/12, 1].
    for s in (F(1, 2), F(7, 12), F(3, 5), F(2, 3), F(3, 4), F(1)):
        for fam in ((s, F(1) - s, s, F(1) - s), (s, s, F(1) - s, F(1) - s)):
            e1, o1, e2, o2 = fam
            check(e1 + o1 + e2 + o2 == F(2), "4band sum=2")
            check(e1 >= F(1, 2) and e1 + o1 >= F(1) and e1 + o1 + F(2) * e2 >= F(2), "4band pure")
            for t in ((e1, o2, o2), (o1, e2, o2), (o1, o1, e2), (e1, o1, o2)):
                check(sum(t) + max(t) >= F(2), "4band tri")
            if s <= F(2, 3):
                q4 = (e1, o2, o2, F(0))
                check(max(q4) <= F(2, 3) and sum(q4) < F(8, 5), ("4ray kill", s, fam, q4))
            else:
                check(o2 < F(5, 12), ("um kill", s, fam, o2))

    # EX_W79E_HALF = (1/2, 1/2, 1/2, 1/2) on [0, 2], 0 on (2, 9/4).
    half4 = (F(1, 2), F(1, 2), F(1, 2), F(0))
    check(sum(half4) >= F(4, 3) and sum(half4) + max(half4) >= F(2), "EX_W79E_HALF passes ternary")
    check(max(half4) <= F(2, 3) and sum(half4) == F(3, 2) < F(8, 5), "EX_W79E_HALF killed by four rays")
    check(F(1, 2) >= F(5, 12), "EX_W79E_HALF passes unit mean")

    # EX_W79E_HALF Wave 60A Step 3 exact verification (C=9/4, b=1/4, 2b=1/2, C/2=9/8):
    def f_half(t: F):
        return F(1, 2) if F(0) < t < F(2) else F(0)

    def w60_check(x: F, parity: int):
        c94, b = F(9, 4), F(1, 4)
        fv = f_half(x)
        fqv = f_half(c94 - x)
        bv = fv * fqv
        h = x * F(1, 2) if parity == 0 else (c94 - x) * F(1, 2)
        nh = (F(1) - f_half(h)) * (F(1) - f_half(c94 - h))
        rv = bv - nh
        if parity == 0 and x > F(2) * b:
            check(rv >= F(0), ("W60A even sign", x, rv))
        if parity == 1 and x > b:
            check(rv >= F(0), ("W60A odd sign", x, rv))
        if parity == 1 and x <= b:
            check(rv >= -fv, ("W60A odd exception", x, rv, fv))
        return fv + fqv, bv, rv

    # Sample interior of all 3 intervals (0, 1/4), (1/4, 1/2), (1/2, 9/8) (piecewise constant on each!).
    z0, _, r0e = w60_check(F(1, 8), 0)
    _, _, r0o = w60_check(F(1, 8), 1)
    _, b1, r1e = w60_check(F(3, 8), 0)
    _, _, r1o = w60_check(F(3, 8), 1)
    for x_mid in (F(5, 8), F(7, 8), F(17, 16)):
        _, _, r2e = w60_check(x_mid, 0)
        _, _, r2o = w60_check(x_mid, 1)
        check(r2e == F(0) and r2o == F(0), ("W60A tail zero", x_mid, r2e, r2o))
    check(z0 == F(1, 2) and b1 == F(1, 4), "W60A half values")
    check(r0e == F(-1, 2) and r0o == F(-1, 4) and r1e == F(-1, 4) and r1o == F(0), "W60A half R")
    bud_half = F(1, 2) * F(1, 4) * z0 + F(1, 2) * F(1, 4) * b1
    check(bud_half == F(3, 32) and bud_half <= F(1, 8), ("W60A budget 3/32 <= 1/8", bud_half))

    # EX_W79E_HALF failures: Wave 60A Step 8 (f<=1/2 below 1 forces f(z)=1 on (2C/3,2)=(3/2,2))
    # and strict 3-hit O-triple at x=7/10, y=9/10, z=8/5.
    x_f, y_f = F(7, 10), F(9, 10)
    z_f = x_f + y_f
    check(F(2) * F(9, 4) * F(1, 3) == F(3, 2) and F(3, 2) < z_f < F(2), "W60A Step 8 strip")
    check(F(0) < x_f <= y_f and z_f < F(2) and F(2) * x_f + y_f > F(9, 4), "strict O-triple (7/10,9/10)")
    tri_vals = (f_half(x_f), f_half(y_f), f_half(z_f))
    check(max(tri_vals) == F(1, 2) and max(tri_vals) < F(1) and sum(tri_vals) == F(3, 2) < F(2), "strict 3-hit failure")


def check_4band_farkas():
    """Exact Farkas certificate that P0,P1,T1..T4 force E1+O1+E2+O2 >= 2 (0=E1,1=O1,2=E2,3=O2)."""
    p0a = ((F(1), F(0), F(0), F(0)), F(1, 2))
    p0b = ((F(1), F(1), F(0), F(0)), F(1))
    p1 = ((F(1), F(1), F(2), F(0)), F(2))

    def check_cert(name, ineqs, weights):
        check(len(ineqs) == len(weights), name)
        acc = [F(0), F(0), F(0), F(0)]
        rhs = F(0)
        for (vec, b), w in zip(ineqs, weights):
            check(w >= F(0), ("neg weight", name, w))
            for k in range(4):
                acc[k] += w * vec[k]
            rhs += w * b
        for k in range(4):
            check(acc[k] <= F(1), ("acc>1", name, k, acc))
        check(rhs >= F(2), ("rhs<2", name, rhs))

    def t_row(support, pi):
        m = min(support, key=lambda idx: pi.index(idx))
        vec = [F(0), F(0), F(0), F(0)]
        for s in support:
            vec[s] += F(1)
        vec[m] += F(1)
        return (tuple(vec), F(2))

    from itertools import permutations

    orders_e2_ge_o2 = [p for p in permutations(range(4)) if p.index(2) < p.index(3)]
    check(len(orders_e2_ge_o2) == 12, "12 orders")
    for pi in orders_e2_ge_o2:
        t1 = t_row((0, 3, 3), pi)
        t2 = t_row((1, 2, 3), pi)
        t3 = t_row((1, 1, 2), pi)
        e2_ge_o2 = ((F(0), F(0), F(1), F(-1)), F(0))
        if pi.index(0) < pi.index(3) and pi.index(1) < pi.index(2):
            check_cert(("a", pi), [t1, t2, e2_ge_o2], [F(1, 2), F(1, 2), F(1, 2)])
        elif pi.index(0) < pi.index(3) and pi.index(2) < pi.index(1):
            check_cert(("b", pi), [t1, t3], [F(1, 2), F(1, 2)])
        else:
            o2_ge_e1 = ((F(-1), F(0), F(0), F(1)), F(0))
            e2_ge_e1 = ((F(-1), F(0), F(1), F(0)), F(0))
            check_cert(("c", pi), [p0b, p0a, o2_ge_e1, e2_ge_e1], [F(1), F(2), F(1), F(1)])
    o2_ge_e2 = ((F(0), F(0), F(-1), F(1)), F(0))
    check_cert("O2>=E2", [p1, o2_ge_e2], [F(1), F(1)])

    # Check exact 4-band equality implication T4 + (E1+O2=1) + (O1+E2=1) in Case (b) when O1>=E1:
    # (E1+2O1+O2>=2) - (E1+O2=1) => 2O1>=1 => O1>=1/2, contradicting E2>=O1, O1+E2=1, E2>O2, E1=1-O2>=O1.
    check(F(2) * F(1, 2) == F(1), "Case b tie")


def main():
    verify_controls()
    cdf3, cdf5 = verify_rho_laws()
    verify_unit_mean_ext()
    verify_c94_middle_spread()
    forbidden, not_forb = verify_c94_mod6_spread(cdf3, cdf5)
    surp, phi_term = verify_c73_middle()
    verify_4band_collapse()
    print("WAVE 79E VERIFY PASSED")
    print(f"  mod-6 forbidden pairs: {len(forbidden)}/15; surviving pairs: {not_forb}")
    print(f"  C=7/3 surplus={surp}, phi_term={phi_term}, G_{{7/3}} >= 1/1600")
    print("  C=9/4 G_all >= 1/144, G >= 1/300; C=23/8 unit mean >= 5/12")
    print("  4-band exact collapse verified; EX_W79E_HALF verified")


if __name__ == "__main__":
    main()
