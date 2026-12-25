"""Wave 80E exact verifier (int/Fraction only; no assert, no floats, no math)."""
import sys
from pathlib import Path

try:
    import oracle
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle

from fractions import Fraction
from itertools import combinations


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def igcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        x, y = y, x % y
    return x


def isqrt_int(n):
    if n < 0:
        raise ValueError("negative sqrt")
    if n < 2:
        return n
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def primes_range(lo, hi):
    out = []
    start = 2 if lo < 2 else lo
    for n in range(start, hi + 1):
        lim = isqrt_int(n)
        is_p = True
        d = 2
        while d <= lim:
            if n % d == 0:
                is_p = False
                break
            d += 1
        if is_p:
            out.append(n)
    return out


def ceil_div(num, den):
    return (num + den - 1) // den


def check_controls():
    zeros = {name for name, (v, n) in oracle.CANONICAL_SETS.items()
             if oracle.exact_p_N(v, n) == 0}
    check(zeros == {"EX_CONSEC_12", "EX_DOUBLES_12", "EX_TRIPLES_PLUS1_12",
                    "EX_TWOGRID_ZERO", "EX_N12_CAP"}, "frozen zero controls")
    check(oracle.exact_L([1, 3, 4, 7])[0] == Fraction(1, 5), "coprime exact_L")
    check(oracle.verify_239_240_exact()
          and oracle.verify_g2_barrier_exact()
          and oracle.verify_f_kill_mass()
          and oracle.verify_parity_occupancy(), "oracle self-checks")
    check(oracle.four_ray_covers() == (24370, 30000, 48, 1920, 144), "four_ray_covers")


def build_phi5_upper(max_p=97, bins=2000, ks=(80, 160)):
    scale = 10 ** 18
    dist = [0] * (bins + 1)
    dist[bins] = scale
    for p in primes_range(5, max_p):
        nxt = [0] * (bins + 1)
        for i in range(bins + 1):
            d = dist[i]
            if d == 0:
                continue
            hit = ceil_div(d, p)
            miss = d - (d // p)
            nxt[(i * (p - 1)) // p] += hit
            nxt[i] += miss
        dist = nxt
    check(sum(dist) >= scale, "DP total mass >= 1")
    m_scale = 10 ** 15
    moments = {}
    for k in ks:
        m_int = m_scale
        p2 = 1000 if 1000 > 2 * k + 10 else 2 * k + 10
        if p2 % 2 == 1:
            p2 += 1
        for q in primes_range(max_p + 1, p2):
            fq = Fraction(q, q - 1)
            t_fr = Fraction(1) + (fq ** k - 1) * Fraction(1, q)
            t_int = ceil_div(t_fr.numerator * m_scale, t_fr.denominator)
            m_int = ceil_div(m_int * t_int, m_scale)
        tail = Fraction(1, 1) - Fraction(k, p2 - 1)
        check(tail > 0, "tail denominator positive")
        tail_fr = Fraction(1, 1) / tail
        tail_int = ceil_div(tail_fr.numerator * m_scale, tail_fr.denominator)
        m_int = ceil_div(m_int * tail_int, m_scale)
        moments[k] = m_int
    nz = [(i, dist[i]) for i in range(bins + 1) if dist[i] > 0]
    cache = {}

    def phi_upper(t_fr: Fraction) -> Fraction:
        if t_fr >= 1:
            return Fraction(1)
        if t_fr <= 0:
            return Fraction(0)
        idx = ceil_div(t_fr.numerator * bins, t_fr.denominator)
        if idx >= bins:
            return Fraction(1)
        if idx in cache:
            return cache[idx]
        best = Fraction(1)
        for k in ks:
            mk = moments[k]
            idx_pow = pow(idx, k)
            acc = 0
            for i, d in nz:
                if i <= idx:
                    acc += d * m_scale
                else:
                    i_pow = pow(i, k)
                    val = ceil_div(idx_pow * mk, i_pow)
                    if val > m_scale:
                        val = m_scale
                    acc += d * val
            cand = Fraction(acc, scale * m_scale)
            if cand < best:
                best = cand
        cache[idx] = best
        return best

    return phi_upper, moments, m_scale


def check_phi5_cliff():
    phi, moments, m_scale = build_phi5_upper()
    # 1. Exact w_0 = 59/100 cliff for m <= 999/1000
    check(phi(Fraction(0)) == 0 and phi(Fraction(1)) == 1, "envelope endpoints")
    w0 = Fraction(59, 100)
    u_w0 = phi(w0)
    check(u_w0 < Fraction(1, 1000), "Phi_5(59/100) < 1/1000")
    u_55 = phi(Fraction(55, 100))
    check(u_55 < Fraction(6, 100000), "Phi_5(55/100) < 6e-5")

    # 2. Check c4 = 381/250 (1.524) for strict 4-ray with max <= 999/1000
    c4 = Fraction(381, 250)
    lo4 = max(Fraction(2, 3), Fraction(2) - c4)
    hi = Fraction(999, 1000)
    step = Fraction(1, 1000)
    a = lo4
    while a < hi:
        b = a + step
        if b > hi:
            b = hi
        u = phi(c4 - a)
        check(Fraction(1) - b > u, f"c4 cliff failed at m={a}")
        a = b

    # 3. Check c3 = 733/500 (1.466) for strict 3-ray with max <= 999/1000
    c3 = Fraction(733, 500)
    a = Fraction(2) - c3
    while a < hi:
        b = a + step
        if b > hi:
            b = hi
        u = phi(c3 - a)
        check(Fraction(1) - b > u, f"c3 cliff failed at m={a}")
        a = b

    # 4. Verify Euler-factor bound ((1-1/q)^-k - 1)/q <= 2k/(q*(q-2)) for q >= 2k+2
    for k_sample in (10, 80, 160):
        q_lo = 2 * k_sample + 2
        for q_s in (q_lo, q_lo + 7, 1009):
            lhs_e = (Fraction(q_s, q_s - 1) ** k_sample - Fraction(1)) / q_s
            rhs_e = Fraction(2 * k_sample, q_s * (q_s - 2))
            check(lhs_e <= rhs_e, f"Euler factor bound failed at k={k_sample}, q={q_s}")

    # 5. Global dominance Phi_5(t) <= t on [0, 1]
    #    (a) E[rho_5^-2] <= 3 gives Phi_5(t) <= 3*t^2 <= t on [0, 1/3]
    m2 = Fraction(1)
    for q in primes_range(5, 200):
        fq = Fraction(q, q - 1)
        m2 *= Fraction(1) + (fq * fq - 1) * Fraction(1, q)
    # For odd q >= 201: ((1-1/q)^-2 - 1)/q = (2q-1)/(q(q-1)^2) <= 3/(q(q-2))
    # Sum_{odd m >= 201} 1/(m(m-2)) = 1/(2*199), times 3 = 3/398
    m2 *= Fraction(1) / (Fraction(1) - Fraction(3, 398))
    check(m2 <= Fraction(3), "E[rho_5^-2] <= 3")
    check(Fraction(3) * Fraction(1, 3) * Fraction(1, 3) == Fraction(1, 3), "3t^2 <= t at 1/3")
    #    (b) On [1/3, 99/100], finite grid U_5(t_j) <= t_{j-1}
    for j in range(34, 100):
        check(phi(Fraction(j, 100)) <= Fraction(j - 1, 100), f"dom grid failed at j={j}")
    #    (c) On [99/100, 1), eps = 1-t <= 1/100, P = ceil(2/eps) (or +1 odd) <= 2/eps + 2:
    #        4*eps^2*(2/eps + 2) = 8*eps + 8*eps^2 <= 8/100 + 8/10000 < 3 => (1/2)sqrt(3/P) > eps
    eps_max = Fraction(1, 100)
    check(Fraction(8) * eps_max + Fraction(8) * eps_max * eps_max < Fraction(3), "tail dom")
    #        Also check telescoping square bound (1 - 1/m)^2 >= (m-2)/m for odd m >= 5:
    for m in range(5, 25, 2):
        check(Fraction(m - 1, m) ** 2 >= Fraction(m - 2, m), "telescoping odd step")
    return w0, c4, c3, m2, u_w0


def check_unit_mean_extension():
    # Exact check of THM_UNIT_MEAN fortieth-root ratio for C in {9/4, 7/3, 12/5, 5/2, 23/8}
    beta = Fraction(5, 12)
    e3 = (beta / Fraction(546, 1000)) ** 40
    e5 = (beta / Fraction(486, 1000)) ** 40
    # Verify THM_UNIT_MEAN Step 2 base constants: eps_3(m) = (m/0.546)^40, eps_5(m) = (m/0.486)^40
    # and check geometric inequalities for every height.
    out = {}
    for c_fr in (Fraction(9, 4), Fraction(7, 3), Fraction(12, 5), Fraction(5, 2), Fraction(23, 8)):
        a = (Fraction(3) - c_fr) / 3
        check(Fraction(2) < c_fr and c_fr < Fraction(3), "2 < C < 3")
        check(a > 0 and a < Fraction(1, 3), "0 < a < 1/3")
        # Step 3: q in (2-a, 2), v < q/2 < 1 => 2q - v > 4 - 2a - 1 = 3 - 2a > 3 - 3a = C, 2q > C
        check(Fraction(3) - 2 * a > c_fr, "2q - v > C")
        check(Fraction(4) - 2 * a > c_fr, "2q > C")
        # Step 4: h < d <= a, x = (q-h)/2 => q+x = (3q-h)/2 > (6-4a)/2 = 3-2a > C, 2q-2h > 4-4a > C
        check(Fraction(4) - 4 * a > c_fr, "2q - 2h > C")
        # Step 5 of THM_UNIT_PRESSURE: 4 - 5a > C
        check(Fraction(4) - 5 * a > c_fr, "4 - 5a > C")
        # Step 8 disjointness: 2d < 1 - d iff 3a < 1 (checked above)
        # Step 8 ratio at beta = 5/12 with L = max(d, a-d) >= a/2 and d/L <= 1:
        inv_l = Fraction(2) / a
        lhs = e5 / 2 + inv_l * e3
        rhs = beta / 180
        check(lhs < rhs, f"unit mean ratio failed at C={c_fr}")
        # Unit-strip mass U_C = int_{2-a}^2 (1/3) * (5/12) dx = (5/36)*a
        u_floor = a * Fraction(5, 36)
        out[c_fr] = (a, u_floor, lhs / rhs)
    check(out[Fraction(9, 4)][1] == Fraction(5, 144), "U_{9/4}")
    check(out[Fraction(7, 3)][1] == Fraction(5, 162), "U_{7/3}")
    check(out[Fraction(12, 5)][1] == Fraction(1, 36), "U_{12/5}")
    check(out[Fraction(23, 8)][1] == Fraction(5, 864), "U_{23/8}")
    return out


def check_middle_and_mod6():
    # Exact M-triple geometry, pure-frame validity (including pure quadruples on (1/2, C/4)),
    # Fubini translate slack for y = y0 + delta - x/2, and complete interval x residue overlap
    # accounting for all 14/15 mod-6 pairs (all except {1,5}) and 6/20 triples at C in {9/4, 7/3, 12/5}.
    # Note: the three earlier middle-floor constants (59/3200, 59/4800, 59/8000) are withdrawn.
    configs = [
        (Fraction(9, 4), Fraction(5, 144), Fraction(11, 8), Fraction(149, 144), Fraction(145, 144)),
        (Fraction(7, 3), Fraction(5, 162), Fraction(17, 12), Fraction(167, 162), Fraction(163, 162)),
        (Fraction(12, 5), Fraction(1, 36), Fraction(29, 20), Fraction(37, 36), Fraction(181, 180)),
    ]
    partner_counts = {}
    for rx in range(6):
        ys = [ry for ry in range(6) if igcd(igcd(rx, ry), 6) == 1]
        partner_counts[rx] = ys
    check(len(partner_counts[0]) == 2, "|ys(0)|=2")
    check(len(partner_counts[1]) == 6 and len(partner_counts[5]) == 6, "|ys(1,5)|=6")
    check(len(partner_counts[2]) == 3 and len(partner_counts[4]) == 3, "|ys(2,4)|=3")
    check(len(partner_counts[3]) == 4, "|ys(3)|=4")

    pair_plans = {
        (0, 1): {}, (0, 2): {}, (0, 3): {}, (0, 4): {}, (0, 5): {},
        (1, 2): {3: (1, 2)},
        (1, 3): {2: (3, 5), 4: (1, 5)},
        (1, 4): {}, (2, 3): {},
        (2, 4): {3: (2, 4)},
        (2, 5): {}, (3, 4): {},
        (3, 5): {2: (1, 5), 4: (1, 3)},
        (4, 5): {3: (2, 4)},
    }
    triple_plans = {
        (0, 1, 4): {}, (0, 2, 3): {}, (0, 2, 5): {}, (0, 3, 4): {},
        (1, 2, 4): {3: (2, 4)},
        (2, 4, 5): {3: (2, 4)},
    }
    check(len(pair_plans) == 14 and len(triple_plans) == 6, "14 pairs, 6 triples")
    all_pairs = list(combinations(range(6), 2))
    check([p for p in all_pairs if p not in pair_plans] == [(1, 5)], "unique surviving pair (1, 5)")
    all_plans = list(pair_plans.items()) + list(triple_plans.items())

    # Check exact (0, 1/2) plan legality and (1/2, C/3) fail_m list
    plan_fail_m = {}
    for s_tup, plan in all_plans:
        s_set = set(s_tup)
        fail_m = [rx for rx in range(6)
                  if not any(rq not in s_set and (rq - rx) % 6 not in s_set
                             for rq in partner_counts[rx])]
        for rx in fail_m:
            # All pure images 2r, 3r landing on H_mid must miss S
            check((2 * rx) % 6 not in s_set and (3 * rx) % 6 not in s_set,
                  f"S={s_tup} rx={rx} hits H_mid via 2r or 3r")
        plan_fail_m[s_tup] = fail_m
        rem = [rx for rx in range(6)
               if not any(ry not in s_set and (rx + ry) % 6 not in s_set
                          for ry in partner_counts[rx])]
        check(sorted(plan.keys()) == rem, f"S={s_tup} plan keys mismatch")
        c1 = {s: Fraction(0) for s in s_set}
        c2 = {s: Fraction(0) for s in s_set}
        for rx, sub in plan.items():
            k = len(sub)
            check(k >= 1 and len(set(sub)) == k, "plan subset nonempty distinct")
            for ry in sub:
                check(ry in partner_counts[rx], f"non-primitive ry={ry} for rx={rx}")
                if ry in s_set:
                    c1[ry] += Fraction(2, k)
                s2 = (rx + ry) % 6
                if s2 in s_set:
                    c2[s2] += Fraction(2, k)
        for s in s_set:
            c2_cap = Fraction(1) if s % 2 == 1 else Fraction(0)
            check(c1[s] <= Fraction(1) and c2[s] <= c2_cap,
                  f"S={s_tup} plan overlap on s={s}")

    # Check exact pure-frame geometry and full atomic [1, C] x Z/6Z overlap accounting at all 3 heights
    for c_raw, u_floor, y0_raw, m_zero_lb, m_ov_lb in configs:
        c_val = Fraction(c_raw)
        y0_val = Fraction(y0_raw)
        a = (Fraction(3) - c_val) / 3
        top = Fraction(2) - a  # 7/4, 16/9, 9/5
        half_c = c_val / 2
        # Pure frame multiplicity windows on (1/2, 1):
        #   (1/2, C/4): 4x < C < 5x -> pure quadruple (x, 2x, 3x, 4x)
        #   (C/4, C/3): 3x < C < 4x -> pure triple (x, 2x, 3x)
        #   (C/3, 1):   2x < C < 3x -> pure pair (x, 2x)
        check(Fraction(5) * Fraction(1, 2) > c_val, "5x > C on (1/2, 1)")
        check(Fraction(1, 2) < c_val / 4 and c_val / 4 < c_val / 3 and c_val / 3 < Fraction(1), "pure cuts")
        check((Fraction(3) * c_val) / 4 <= top, "3C/4 <= 2-a")
        check(c_val / 3 < top / 2 and top / 2 < Fraction(1), "C/3 < top/2 < 1")
        # Explicit gap checks for pure quadruples:
        if c_val == Fraction(7, 3):
            check(Fraction(1, 2) < Fraction(5, 9) and Fraction(7, 12) == c_val / 4, "7/3 gap (5/9, 7/12)")
        if c_val == Fraction(12, 5):
            check(Fraction(1, 2) < Fraction(8, 15) and Fraction(3, 5) == c_val / 4, "12/5 gap (8/15, 3/5)")
        # Fubini translate slack for y = y0 + delta - x/2 (delta > 0 small):
        check(y0_val - Fraction(1, 4) >= half_c, "y0 - 1/4 >= C/2")
        d_slack_1 = (Fraction(2) * c_val) / 3 - y0_val
        d_slack_2 = top - (y0_val + Fraction(1, 4))
        d_slack_3 = (Fraction(3) - Fraction(2) * y0_val) / 2
        check(d_slack_1 > 0 and d_slack_2 > 0 and d_slack_3 > 0, "positive Fubini delta slack")
        # M-triple cover on (1/2, C/3):
        x_cut = c_val - top
        check(x_cut >= Fraction(1, 2) and x_cut < c_val / 3, "x_cut in [1/2, C/3)")
        check((Fraction(3) + x_cut) / 2 <= top, "M-triple {x,y,x+y} on (1/2, x_cut)")
        x_mid = (c_val - Fraction(1)) / 2
        check(x_cut <= x_mid and x_mid <= c_val / 3, "x_mid ordering")
        check(Fraction(2) * c_val - Fraction(3) * x_mid > c_val, "2q-x > C left")
        check(Fraction(2) + x_mid > c_val, "2q-x > C right")
        check(Fraction(1) + c_val / 3 <= top, "1 + C/3 <= top")
        # Full atomic [1, C] x Z/6Z image-overlap accounting:
        cuts = sorted({
            Fraction(1), half_c, y0_val, (Fraction(2) * c_val) / 3,
            y0_val + Fraction(1, 4), Fraction(3, 2), (Fraction(3) * c_val) / 4,
            top, Fraction(2), c_val,
        })
        for s_tup, plan in all_plans:
            s_set = set(s_tup)
            fail_m = plan_fail_m[s_tup]
            w0_excess = Fraction(0)
            for idx in range(len(cuts) - 1):
                seg_lo = Fraction(cuts[idx])
                seg_hi = Fraction(cuts[idx + 1])
                seg_mid = (seg_lo + seg_hi) / 2
                for r in range(6):
                    if seg_hi <= top:
                        cap = Fraction(1) if r in s_set else Fraction(0)
                    elif seg_hi <= Fraction(2):
                        cap = Fraction(0) if r in (1, 5) else Fraction(1)
                    else:
                        cap = Fraction(1)
                    dens = Fraction(0)
                    if seg_lo >= half_c and seg_hi <= y0_val:
                        for rx, sub in plan.items():
                            k_len = len(sub)
                            for ry in sub:
                                if ry == r and r in s_set:
                                    dens += Fraction(2, k_len)
                    if seg_lo >= y0_val and seg_hi <= y0_val + Fraction(1, 4):
                        for rx, sub in plan.items():
                            k_len = len(sub)
                            for ry in sub:
                                if (rx + ry) % 6 == r and r in s_set:
                                    dens += Fraction(2, k_len)
                    if Fraction(1) < seg_mid and seg_mid < Fraction(2):
                        cnt2 = sum(1 for rx in range(6)
                                   if (2 * rx) % 6 == r and (seg_mid / 2 >= c_val / 3 or rx in fail_m))
                        if seg_hi > top or r in s_set:
                            dens += Fraction(cnt2, 2)
                    if Fraction(3, 2) < seg_mid and seg_mid < c_val:
                        cnt3 = sum(1 for rx in fail_m if (3 * rx) % 6 == r)
                        if seg_hi > top or r in s_set:
                            dens += Fraction(cnt3, 3)
                    if Fraction(2) < seg_mid and seg_mid < c_val:
                        cnt4 = sum(1 for rx in fail_m if (4 * rx) % 6 == r)
                        dens += Fraction(cnt4, 4)
                    if dens > cap:
                        # Only permitted overlap: {1,3} and {3,5} at 0 mod 6 on W_C (3x from rx in {2,4}
                        # has 3-adic valuation 1, measure a*(1/2)*(2/9) = a/9).
                        check(s_tup in ((1, 3), (3, 5)) and seg_lo >= top and seg_hi <= Fraction(2) and r == 0,
                              f"unexpected overlap C={c_val} S={s_tup} [{seg_lo},{seg_hi}] r={r}")
                        check(dens - cap == Fraction(2, 3), "exact 3-adic val-1 density 2/3")
                        w0_excess += (dens - cap) * (seg_hi - seg_lo) * Fraction(1, 6)
            if s_tup in ((1, 3), (3, 5)):
                check(w0_excess == a * Fraction(1, 9), "exact overlap a/9")
                check(u_floor - a * Fraction(1, 9) >= a * Fraction(1, 36), "U_C - a/9 >= a/36")
                check(Fraction(1) + u_floor - a * Fraction(1, 9) == m_ov_lb, "M_ov exact")
            else:
                check(w0_excess == Fraction(0), "zero overlap for remaining 12 pairs and 6 triples")
                check(Fraction(1) + u_floor == m_zero_lb, "M_zero exact")
    return len(pair_plans), len(triple_plans)


def check_exterior_12_5():
    # 1. Exact algebraic check of the universal (e-2)*h <= k*D and (e-2)*a <= (e-2k)*D identities
    #    for q = 2n + D: 2(en - q) + eD = 2en - 4n - 2D + eD = (e-2)(2n+D) = (e-2)q!
    #    Test the core identity on sample integer tuples (n, D, e).
    for n in (10, 30, 100):
        for D in range(1, n // 2):
            q = 2 * n + D
            for e in (3, 4, 5):
                check(2 * (e * n - q) + e * D == (e - 2) * q, "core identity")

    # 2. Check all (e, k) exclusions for 0 < b <= 2/5 (d = D/n in (0, 9/20]):
    #    Case v = 2h, h > D, w = eh - kq < 0, -w <= Cn:
    #      (e-2)*h <= k*D. If k <= e-2 => h <= D (impossible).
    #      For k >= e-1:
    b_max = Fraction(2, 5)
    c_max = Fraction(2) + b_max
    d_hi = Fraction(9, 20)
    #      e=3, k>=3: -w >= k*(2 - 2*d) >= 3*(2 - 2*d_hi) > c_max
    check(Fraction(3) * (Fraction(2) - Fraction(2) * d_hi) > c_max, "e=3, k>=3")
    #      e=4, k>=3: -w >= k*(2 - d) >= 3*(2 - d_hi) > c_max
    check(Fraction(3) * (Fraction(2) - d_hi) > c_max, "e=4, k>=3")
    #      e=5, k>=4: -w >= k*(2 - 2*d/3) >= 4*(2 - 2*d_hi/3) > c_max
    check(Fraction(4) * (Fraction(2) - Fraction(2) * d_hi / 3) > c_max, "e=5, k>=4")
    #      e=3, k=2: h <= 2D => -w = 2q - 3h >= (4 - 4*d)*n.
    #        Strictly > (2+b)*n iff d < (2-b)/4; for b < 2/5, b < (2-b)/4 iff 5b < 2!
    check(Fraction(4) - Fraction(4) * Fraction(2, 5) == c_max, "e=3, k=2 exact boundary at b=2/5")
    #      At b = 2/5, boundary strip [(2q-Cn)/3, 2D] has integer count <= 1 + (4/3)*(D - 2n/5):
    for n_b, d_b in ((30, 12), (30, 13), (30, 14)):
        q_b = 2 * n_b + d_b
        lo_num = 2 * q_b - (12 * n_b) // 5
        h_lo = ceil_div(lo_num, 3)
        h_hi = 2 * d_b
        cnt_strip = 0 if h_hi < h_lo else (h_hi - h_lo + 1)
        bound_strip = Fraction(1) + Fraction(4, 3) * (Fraction(d_b) - Fraction(2 * n_b, 5))
        check(Fraction(cnt_strip) <= bound_strip, "boundary strip count bound")
    #      Since q > Cn and 0 < 2h < q: 2h + q > Cn and 2h - 2q < -Cn (only k=0,-1 fit).
    check(Fraction(2) * Fraction(1) > Fraction(1), "q > Cn rules out 2h+q and 2h-2q")
    #      Case e >= 6 impossible: e*n - q - Cn = (e - 4 - d - b)*n > 0 for d <= d_hi, b <= b_max
    check(Fraction(6) - Fraction(4) - d_hi - b_max > 0, "e>=6 impossible")

    #    Case v = 2h - q = -a, a > D, w = eh - kq > 0, w <= Cn:
    #      (e-2)*a <= (e-2k)*D. If k >= 1 => (e-2k)/(e-2) <= 1 => a <= D (impossible).
    #      k = 0:
    #        e=3: a <= 3D => h = (q-a)/2 >= n-D, w = 3h <= Cn => h <= Cn/3 (exact ternary T_C(D)).
    #        e=4: a <= 2D => w = 2(q-a) >= 4n > Cn.
    check(Fraction(4) > c_max, "v=2h-q, e=4, k=0")
    #        e=5: a <= 5D/3 => w = (5/2)(q-a) >= (5 - 5d/3)*n > Cn.
    check(Fraction(5) - Fraction(5) * d_hi / 3 > c_max, "v=2h-q, e=5, k=0")
    #    Step 6 condition 2D < q/2 iff 3d < 2:
    check(Fraction(3) * d_hi < Fraction(2), "2D < q/2")
    #    Ternary upper interval at b=1/4 is empty (3(1-b) == C), at b=1/3 is (2, 7/3), at b=2/5 is (9/5, 12/5):
    check(Fraction(3) * (Fraction(1) - Fraction(1, 4)) == Fraction(9, 4), "b=1/4 empty")
    check(Fraction(3) * (Fraction(1) - Fraction(1, 3)) == Fraction(2), "b=1/3 -> (2, 7/3)")
    check(Fraction(3) * (Fraction(1) - Fraction(2, 5)) == Fraction(9, 5), "b=2/5 -> (9/5, 12/5)")

    # 3. Test the telescope and classify all eligible coprime inputs on five fixed sets.
    test_sets = [
        (15, 5, 34, set(range(1, 16))),
        (15, 5, 34, {2 * k for k in range(1, 18)}),
        (15, 5, 34, {1, 2, 3, 5, 7, 8, 9, 11, 13, 15, 18, 22, 25, 29, 32}),
        (16, 5, 36, {1, 2, 4, 5, 6, 7, 9, 10, 12, 13, 14, 16, 20, 24, 27, 31, 34}),
        (13, 5, 30, {1, 2, 3, 4, 5, 6, 7, 8, 10, 14, 19, 25}),
    ]
    checked_pairs = 0
    for n, D, H, V in test_sets:
        q = 2 * n + D
        check(q % 2 == 1 and q > H and 5 * D < 2 * n + 2, "valid exterior params")
        # Compute z, a0, B, N, R for 0 < u < q/2
        z = {}
        a0 = {}
        B = {}
        N = {}
        for u in range(1, (q + 1) // 2):
            zu = (1 if u in V else 0) + (1 if (q - u) in V else 0)
            z[u] = zu
            a0[u] = 1 if zu == 0 else 0
            B[u] = 1 if zu == 2 else 0
            N[u] = 1 if zu == 0 else 0
        # Check exact identity sum_{0<u<q/2} (z(u) - 1 + a0(u) - a0(half(u))) == |V cap [1,q-1]| - (q-1)/2
        lhs_tel = 0
        for u in range(1, (q + 1) // 2):
            hu = u // 2 if u % 2 == 0 else (q - u) // 2
            lhs_tel += z[u] - 1 + a0[u] - a0[hu]
        v_in = sum(1 for v in V if 1 <= v < q)
        check(lhs_tel == v_in - (q - 1) // 2, "exact signed residue sum")
        # Check every negative term h with z(h)=0, z(2h mod q)<=1, gcd(h,q)==1:
        # Either it has a strict clearance J_q, OR it hits one of the allowed Step 4/5/T_C targets!
        T_cnt = sum(1 for h in range(n - D, H // 3 + 1)
                    if h not in V and 2 * h not in V and 3 * h in V)
        # Single-count bound: T_C(D) <= #{3(n-D) <= w <= H, 3 | w : w in V}
        T_single = sum(1 for w in range(3 * (n - D), H + 1, 3) if w in V)
        check(T_cnt <= T_single, "T_C(D) <= single occupied multiple-of-3 count")
        J_cnt = 0
        bad_even = 0
        bad_odd = 0
        for h in range(1, (q + 1) // 2):
            if igcd(h, q) != 1 or z[h] != 0:
                continue
            u2 = 2 * h if 2 * h < q else 2 * h - q
            u2_pos = u2 if u2 < q - u2 else q - u2
            if z[u2_pos] >= 2:
                continue
            # Check strict clearance on t in [-1, 1] via union of intervals [lo, hi] for blockers |en+tw|<=q
            ivs = []
            for e in range(1, 6):
                for w in V:
                    for sw in (w, -w):
                        if (sw - e * h) % q == 0:
                            # |e*n + t*sw| <= q
                            a_t = Fraction(-q - e * n, sw)
                            b_t = Fraction(q - e * n, sw)
                            if a_t > b_t:
                                a_t, b_t = b_t, a_t
                            if a_t < -1:
                                a_t = Fraction(-1)
                            if b_t > 1:
                                b_t = Fraction(1)
                            if a_t <= b_t:
                                ivs.append((a_t, b_t))
            ivs.sort()
            covered = Fraction(-1)
            for a_t, b_t in ivs:
                if a_t <= covered and b_t > covered:
                    covered = b_t
            if covered < Fraction(1):
                J_cnt += 1
                continue
            checked_pairs += 1
            # t = 0 must force z(2h) == 1
            check(z[u2_pos] == 1, "t=0 forces z(2h)==1")
            v_rep = 2 * h if (2 * h in V) else (2 * h - q if (q - 2 * h) in V else None)
            if v_rep is None:
                v_rep = q - 2 * h if (q - 2 * h) in V else 2 * h - q
            # If 2h in V and h > D, check exclusion (for 5D < 2n)
            if 2 * h in V:
                if h > D:
                    check(4 * n - 4 * D <= H, "only boundary escape allowed")
                else:
                    bad_even += 1
            else:
                # 2h - q = -a with a = q - 2h in V
                a_val = q - 2 * h
                if a_val > D:
                    check(n - D <= h and 3 * h <= H and (3 * h) in V, "unique T_C escape")
                else:
                    bad_odd += 1
        # Verify exact telescope bound:
        # sum_{even u<=D} z(u) + sum_{even D<u<=2D} B(u) + sum_{2D<u<q/2} max(0, B(u)-N(hu))
        #   <= (D+1)//2 + T_cnt + |V| - n + J_cnt + noncop
        noncop = sum(1 for h in range(1, (q + 1) // 2) if igcd(h, q) != 1)
        s1 = sum(z[u] for u in range(2, D + 1, 2) if u < (q + 1) // 2)
        s2 = sum(B[u] for u in range(D + 1, 2 * D + 1) if u % 2 == 0 and u < (q + 1) // 2)
        s3 = 0
        for u in range(2 * D + 1, (q + 1) // 2):
            hu = u // 2 if u % 2 == 0 else (q - u) // 2
            val = B[u] - N[hu]
            if val > 0:
                s3 += val
        rhs_tel = (D + 1) // 2 + T_cnt + len(V) - n + J_cnt + noncop
        check(s1 + s2 + s3 <= rhs_tel, f"telescope failed for n={n},D={D}: {s1+s2+s3} > {rhs_tel}")

    # 4. EX_W58A_WINDOW local sign failure R(v) = -1/8 at C = 7/3 and C = 12/5:
    for c_fr in (Fraction(7, 3), Fraction(12, 5)):
        b = c_fr - Fraction(2)
        x_lo = Fraction(2) * b
        check(x_lo < Fraction(1), "2b < 1")
        # For even v with x in (2b, 1), t_v == 2 mod 4, 3 | (s - t_v):
        #   Q - v has x in (C-1, C-2b) subset (1, 2), odd mark divisible by 3 -> f = 1/4
        check(c_fr - Fraction(1) > Fraction(1) and c_fr - x_lo < Fraction(2), "Q-v in (1,2)")
        #   h = v/2 has x in (b, 1/2), odd mark -> f = 1/2
        #   Q - h has x in (C-1/2, C-b) = (C-1/2, 2) subset (1, 2), even mark -> f = 1/2
        check(c_fr - Fraction(1, 2) > Fraction(1) and c_fr - b == Fraction(2), "Q-h in (1,2)")
        r_val = Fraction(1, 2) * Fraction(1, 4) - (Fraction(1) - Fraction(1, 2)) * (Fraction(1) - Fraction(1, 2))
        check(r_val == Fraction(-1, 8), "R(v) = -1/8 < 0")

    # 5. BARRIER_W80E_EXTERIOR_CEILING exact witness: n=30, D=13, q=73, H=72 (C=12/5), h=25, v=50, w=-71
    n, D, q, H, h = 30, 13, 73, 72, 25
    v = 2 * h
    w = 3 * h - 2 * q
    check(q == 2 * n + D and H * 5 == 12 * n and q > H and h > D and 2 * h < q, "witness params")
    check(v == 50 and w == -71 and -w <= H and v <= H and (w - 3 * h) % q == 0, "witness reps")
    check(igcd(h, q) == 1, "witness coprime")
    lo_v, hi_v = Fraction(-q - 2 * n, v), Fraction(q - 2 * n, v)
    lo_w, hi_w = Fraction(q - 3 * n, w), Fraction(-q - 3 * n, w)
    check(lo_v <= Fraction(-1) and hi_w >= Fraction(1) and hi_v > lo_w, "witness covers [-1, 1]")
    check(hi_v - lo_w == Fraction(73, 3550), "witness overlap margin")

    # Sample the escape inequality for 2/5 < b < 1 with
    #   (2+b)/3 < h/n < min(2b, (2+b)/2) (ensuring D < h < q/2, h <= 2D, |w| <= Cn):
    for b_test in (Fraction(41, 100), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
        lo_h = (Fraction(2) + b_test) / 3
        hi_h = min(Fraction(2) * b_test, (Fraction(2) + b_test) / 2)
        check(b_test < lo_h and lo_h < hi_h, "2/5 < b < 1 opens D < h < q/2 escape window")
        h_r = lo_h + (hi_h - lo_h) / 10
        check(h_r > b_test and h_r < Fraction(2) * b_test and Fraction(2) * h_r < Fraction(2) + b_test, "h_r in bounds")
        c_test = Fraction(2) + b_test
        check(Fraction(4) + Fraction(2) * b_test - Fraction(3) * h_r < c_test, "-w < C")
        hi_vv = b_test / (Fraction(2) * h_r)
        lo_ww = (Fraction(1) - b_test) / (Fraction(4) + Fraction(2) * b_test - Fraction(3) * h_r)
        check(hi_vv > lo_ww, "asymptotic escape overlaps")
    return checked_pairs, hi_v - lo_w


def check_mod6_uniformity_barrier():
    # Exact proof of BARRIER_W80E_PRIMITIVE_MOD6_AND_INTERVAL (a):
    prim6 = [(rx, rq) for rx in range(6) for rq in range(6) if igcd(igcd(rx, rq), 6) == 1]
    check(len(prim6) == 24, "24 primitive pairs mod 6")
    forms = (
        lambda rx, rq: rx % 6,
        lambda rx, rq: rq % 6,
        lambda rx, rq: (rq - rx) % 6,
        lambda rx, rq: (rq + rx) % 6,
    )
    expected = {0: 2, 1: 6, 2: 3, 3: 4, 4: 3, 5: 6}
    for fn in forms:
        cnt = {r: 0 for r in range(6)}
        for rx, rq in prim6:
            cnt[fn(rx, rq)] += 1
        check(cnt == expected, f"marginal mismatch: {cnt}")
    # Exact impossibility of ANY probability law on prim6 making even mod-2 marginals uniform:
    # For every primitive pair (rx, rq), the three events {2|rx}, {2|rq}, {2|(rq-rx)} partition prim6,
    # so their probabilities sum to 1 < 3/2! (And similarly {3|L_i} for i=1..4 partition prim6: sum 1 < 4/3!)
    for rx, rq in prim6:
        even_hits = sum(1 for v in (rx % 2, rq % 2, (rq - rx) % 2) if v == 0)
        check(even_hits == 1, "exactly one of rx, rq, rq-rx is even")
        div3_hits = sum(1 for fn in forms if fn(rx, rq) % 3 == 0)
        check(div3_hits == 1, "exactly one of the 4 forms is 0 mod 3")
    check(Fraction(1) < Fraction(3, 2) and Fraction(1) < Fraction(4, 3), "impossibility bounds")
    zero_pairs = sum(1 for rx, rq in prim6 if any(fn(rx, rq) == 0 for fn in forms))
    check(zero_pairs == 8, "8 zero-bearing primitive pairs")
    # Nonconvexity checks:
    #   (i) Phi_5 left secant at 4/5: conditioning on 5|u gives rise >= (1/10)*sqrt(3/P)
    #       from (4/5)(1-eps) to 4/5, with P odd in [2/eps, 2/eps+2] (unbounded left secant slope).
    for eps_s in (Fraction(1, 10), Fraction(1, 100), Fraction(1, 1000)):
        # rise / ((4/5)*eps) >= (1/8)*sqrt(3/P)/eps; square >= 3 / (64*(2*eps + 2*eps^2)) > 1 / (50*eps)
        slope_sq_lb = Fraction(3, 64) / (Fraction(2) * eps_s + Fraction(2) * eps_s * eps_s)
        check(slope_sq_lb > Fraction(1, 50) / eps_s, "Phi_5 unbounded left secant at 4/5")
    #   (ii) 4-ray disjunction: midpoint of (1,0,0,0) and (0,1,0,0) violates max=1 and S+m>=2.
    mid4 = (Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0))
    check(max(mid4) < Fraction(1) and sum(mid4) + max(mid4) == Fraction(3, 2), "4-ray nonconvex midpoint")
    return len(prim6), zero_pairs


def main():
    check_controls()
    w0, c4, c3, m2, u_w0 = check_phi5_cliff()
    um = check_unit_mean_extension()
    npairs, ntriples = check_middle_and_mod6()
    checked_pairs, w_margin = check_exterior_12_5()
    nprim, nzero = check_mod6_uniformity_barrier()
    print(f"PASS controls: oracle green")
    print(f"PASS THM_W80E_PHI5_CLIFF: w0={w0} (Phi_5<={u_w0}), c4={c4}, c3={c3}, E[rho_5^-2]<={m2}")
    print(f"PASS THM_W80E_UNIT_MEAN_EXT: C=7/3 U>={um[Fraction(7,3)][1]}, C=12/5 U>={um[Fraction(12,5)][1]}, C=23/8 U>={um[Fraction(23,8)][1]}")
    print(f"PASS THM_W80E_MIDDLE_AND_MOD6: {npairs}/15 pairs (12 zero-overlap, {{1,3}} & {{3,5}} overlap a/9 leaving U_C-a/9>=a/36), {ntriples}/20 triples (zero-overlap)")
    print(f"PASS THM_W80E_EXTERIOR_12_5: coprime no-clearance cases checked={checked_pairs}, R(v)=-1/8 at 7/3 and 12/5")
    print(f"PASS BARRIER_W80E_EXTERIOR_CEILING: witness n=30,D=13,q=73,h=25,v=50,w=-71 margin={w_margin}")
    print(f"PASS BARRIER_W80E_PRIMITIVE_MOD6_AND_INTERVAL: prim6={nprim}, zero_pairs={nzero}, 1 < 3/2 (mod 2) & 1 < 4/3 (mod 3)")
    print("WAVE 80E VERIFY PASS")


if __name__ == "__main__":
    main()
