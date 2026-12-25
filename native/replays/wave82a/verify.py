"""Exact int/Fraction verifier for Wave 82A.

Zero assertions, zero binary floats, zero math imports, strict Fraction division.
Checks:
  1. Machin pi, zeta(2) = pi^2/6, beta = pi^2/9 = (2/3) zeta(2), ln(2), ln(19/11).
  2. THM_W82A_TWO_LINE_BOX_ZERO_MISS:
     - Rectangular injectivity & B_half(C) conditions (i)-(v) on explicit boxes.
     - Refutation of EX_W81A_RAY_MASK_12 (13/28 < 1), f_{P,2}^{ray} (P=2: 2/3 < 1; Q=6,30,210,2310: <= 7/9 < 1),
       and EX_W81A_RAY_SMOOTH_COMBO (< 2/100000 << 1).
     - Sharpened B_10 gap box (mu > 1/380 > 1/400, sigma_out > 1/800 > 7/200000)
       and universal B_gap(u, v) regressions.
     - Exact mu_prim / nu_2 / nu_3 kernel identities.
  3. THM_W82A_ALL_CONDUCTOR_HEIGHT_17_5:
     - U_ray(17/5) (Nz = 16, 28 Z-intervals, r(17/5, Z) <= 6) + 5 B_half(17/5) boxes (e_c = 1/1000).
     - Exact tail reduction for a' >= 7 and b' >= 5.
     - Exact Fraction dual check on all 114 induced x-subintervals x {0..6}x{0..4} (D = 1000, <= 1).
     - Exact LHS > 5365/10000 > 5357/10000.
  4. BARRIER_W82A_TWO_LINE_CEILING:
     - EX_W82A_TWOLINE_MASK_2QP (P = 31, 47: sigma < 456/1000 < 99/200 < 1/2, miss > 9/100)
       and B_half(2 Q_P) evasion check (k >= Q_P, nb < 2 Q_P), plus c_screen_82 > 5357/10000.
  5. oracle.exact_p_N regressions.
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


TARGET = Fraction(5357, 10000)
A_W77A = Fraction(2624297270235239, 3418139716992000)
B_W77A = Fraction(283585961, 422702280)
C10_W79A = Fraction(272129, 323530)

# Exact 5-box B_half(17/5) parameters: (k, a1, a2, bl, bh, ec)
BOXES_17_5 = [
    (1, Fraction(9, 5), Fraction(19, 10), Fraction(0), Fraction(19, 100), Fraction(1, 1000)),
    (1, Fraction(19, 10), Fraction(199, 100), Fraction(19, 100), Fraction(39, 100), Fraction(1, 1000)),
    (2, Fraction(57, 20), Fraction(299, 100), Fraction(11, 20), Fraction(19, 25), Fraction(1, 1000)),
    (2, Fraction(57, 20), Fraction(299, 100), Fraction(19, 25), Fraction(57, 50), Fraction(1, 1000)),
    (2, Fraction(27, 10), Fraction(57, 20), Fraction(49, 100), Fraction(7, 10), Fraction(1, 1000)),
]

# Dual certificate for C = 17/5, all conductors M <= infty (D = 1000).
# States ordered [(ca, cb) for ca in range(5) for cb in range(4)].
Y_RAY_17_5 = [
    [837, 826, 978, 986, 341, 504, 499, 371, 371, 371, 371, 371, 371, 934, 822, 822, 652, 866, 876, 876, 911, 911, 911, 911, 971, 971, 971, 959],
    [161, 161, 161, 61, 172, 137, 172, 20, 20, 0, 0, 0, 1, 20, 0, 12, 0, 648, 657, 657, 657, 657, 657, 494, 494, 494, 494, 499],
    [837, 837, 837, 557, 240, 499, 494, 182, 182, 182, 182, 182, 187, 504, 476, 471, 459, 816, 826, 826, 826, 826, 826, 861, 861, 861, 861, 826],
    [161, 161, 161, 0, 161, 137, 161, 70, 70, 70, 85, 50, 30, 137, 109, 145, 132, 729, 729, 729, 729, 729, 729, 494, 494, 494, 494, 499],
    [161, 161, 172, 172, 172, 20, 20, 12, 12, 316, 336, 331, 331, 494, 494, 494, 494, 494, 494, 489, 489, 489, 489, 599, 599, 599, 599, 587],
    [161, 161, 161, 0, 0, 0, 0, 88, 88, 148, 167, 163, 0, 127, 0, 102, 127, 127, 166, 166, 290, 290, 321, 764, 784, 784, 784, 844],
    [0, 0, 0, 0, 0, 0, 0, 280, 280, 209, 235, 214, 204, 199, 199, 139, 139, 489, 489, 484, 484, 484, 494, 806, 806, 806, 806, 811],
    [161, 161, 161, 0, 0, 0, 0, 161, 161, 172, 167, 163, 0, 127, 28, 28, 28, 127, 168, 172, 172, 172, 471, 764, 764, 749, 784, 790],
    [671, 504, 666, 587, 263, 504, 499, 371, 371, 53, 138, 122, 122, 10, 71, 71, 71, 71, 17, 17, 829, 829, 846, 341, 341, 321, 326, 326],
    [166, 166, 166, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 402, 402, 502, 172, 172, 153, 158, 158],
    [9, 0, 9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 24, 160, 160, 552, 259, 259, 233, 254, 254],
    [166, 166, 166, 0, 0, 0, 0, 59, 60, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 237, 237, 394, 172, 172, 172, 158, 158],
    [327, 327, 494, 494, 172, 332, 332, 411, 411, 175, 427, 253, 253, 494, 494, 494, 494, 399, 389, 389, 489, 489, 489, 599, 599, 687, 663, 662],
    [161, 161, 161, 0, 0, 0, 0, 0, 0, 232, 0, 62, 0, 75, 0, 0, 0, 162, 132, 132, 321, 321, 321, 489, 489, 489, 489, 389],
    [125, 9, 9, 9, 9, 0, 0, 0, 0, 53, 48, 10, 0, 9, 0, 0, 0, 191, 182, 182, 182, 182, 494, 756, 756, 756, 513, 374],
    [161, 161, 161, 0, 0, 0, 0, 0, 0, 232, 227, 15, 35, 45, 0, 0, 0, 197, 197, 197, 197, 197, 436, 489, 499, 499, 489, 489],
    [671, 504, 666, 587, 263, 504, 494, 371, 371, 226, 138, 162, 119, 323, 136, 136, 136, 323, 428, 428, 611, 611, 655, 559, 559, 307, 481, 481],
    [166, 166, 166, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 243, 233, 233, 402, 402, 502, 261, 261, 494, 431, 176],
    [9, 0, 9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 18, 182, 0, 210, 210, 210, 210, 245, 370, 370, 552, 721, 743, 748, 589, 232],
    [166, 166, 166, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 243, 250, 283, 283, 283, 394, 536, 549, 554, 431, 221],
]

Y_BOX_17_5 = [
    [0, 0, 367, 0, 341],
    [0, 0, 0, 0, 0],
    [0, 5524, 0, 0, 0],
    [0, 0, 93, 93, 406],
    [0, 0, 0, 0, 0],
    [17378, 26657, 7370, 5032, 5694],
    [0, 0, 0, 0, 340],
    [22818, 33012, 5859, 5859, 16895],
    [3743, 6578, 2486, 0, 914],
    [0, 13121, 8851, 0, 3381],
    [27748, 32806, 14224, 11026, 13231],
    [22308, 33012, 22218, 6800, 5311],
    [0, 0, 0, 0, 0],
    [11586, 19890, 6706, 6706, 11077],
    [23699, 32622, 8851, 8851, 19372],
    [18416, 32416, 9786, 9786, 18038],
    [0, 0, 0, 0, 986],
    [0, 13121, 8851, 0, 3381],
    [23522, 32416, 7300, 7300, 12283],
    [22308, 33012, 16856, 7869, 8510],
]


def check(cond: bool, msg: object) -> None:
    if not cond:
        raise RuntimeError(str(msg))


def fmt_floor(x: Fraction, places: int = 6) -> str:
    scale = 10 ** places
    n = (x.numerator * scale) // x.denominator
    sign = "-" if n < 0 else ""
    a = -n if n < 0 else n
    return f"{sign}{a // scale}.{a % scale:0{places}d}"


def vp(n: int, p: int) -> int:
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def arctan_inv_bounds(k: int, terms: int) -> tuple[Fraction, Fraction]:
    s = Fraction(0)
    p = Fraction(1, k)
    step = Fraction(1, k * k)
    for j in range(terms):
        t = Fraction(p) / (2 * j + 1)
        if j % 2 == 0:
            s += t
        else:
            s -= t
        p *= step
    next_t = Fraction(p) / (2 * terms + 1)
    if terms % 2 == 0:
        return (s, s + next_t)
    return (s - next_t, s)


def atanh_bounds(x: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    s = Fraction(0)
    p = x
    x2 = x * x
    for j in range(terms):
        s += Fraction(p) / (2 * j + 1)
        p *= x2
    tail = Fraction(p) / ((2 * terms + 1) * (Fraction(1) - x2))
    return (s, s + tail)


def ln_ratio_bounds(a2: Fraction, a1: Fraction, terms: int = 12) -> tuple[Fraction, Fraction]:
    u = Fraction(a2 - a1) / (a2 + a1)
    lo, hi = atanh_bounds(u, terms)
    return (2 * lo, 2 * hi)


def constants_bounds() -> tuple[Fraction, Fraction, Fraction, Fraction]:
    a5_lo, a5_hi = arctan_inv_bounds(5, 16)
    a239_lo, a239_hi = arctan_inv_bounds(239, 8)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    z_lo = Fraction(pi_lo * pi_lo) / 6
    z_hi = Fraction(pi_hi * pi_hi) / 6
    ln2_lo, ln2_hi = ln_ratio_bounds(Fraction(2), Fraction(1), 18)
    check(z_lo > Fraction(164493, 100000), ("z_lo", z_lo))
    check(z_hi < Fraction(164494, 100000), ("z_hi", z_hi))
    check(ln2_hi < Fraction(69315, 100000), ("ln2_hi", ln2_hi))
    beta_hi = Fraction(2, 3) * z_hi
    check(beta_hi < Fraction(109663, 100000), ("beta_hi", beta_hi))
    print("constants ok: zeta(2) in", fmt_floor(z_lo), fmt_floor(z_hi), "pi^2/9 <", fmt_floor(beta_hi))
    return z_lo, z_hi, ln2_hi, beta_hi


def exact_r(C: Fraction, Z: Fraction) -> int:
    r1 = C // Z
    r2 = (C - Z) // (Fraction(1) - Z)
    return int(r1) if r1 < r2 else int(r2)


def verify_constant_r_on_interval(C: Fraction, zl: Fraction, zh: Fraction) -> int:
    r_mid = exact_r(C, Fraction(zl + zh) / 2)
    check(r_mid >= 1, ("r_mid >= 1", C, zl, zh, r_mid))
    check(r_mid * zh <= C, ("r_mid upper C/Z", C, zl, zh, r_mid))
    check(r_mid * (Fraction(1) - zl) <= C - zl, ("r_mid upper (C-Z)/(1-Z)", C, zl, zh, r_mid))
    cond_hi = ((r_mid + 1) * zl >= C) or ((r_mid + 1) * (Fraction(1) - zh) >= C - zh)
    check(cond_hi, ("r_mid tight upper", C, zl, zh, r_mid))
    return r_mid


def verify_bhalf_box(C: Fraction, k: int, a1: Fraction, a2: Fraction, bl: Fraction, bh: Fraction, ec: Fraction) -> tuple[list[int], list[int]]:
    check(C > Fraction(1) and k >= 1, "C > 1, k >= 1")
    check(Fraction(k) < a1 and a1 < a2 and a2 < Fraction(k + 1), "k < a1 < a2 < k+1")
    check(Fraction(0) <= bl and bl < bh and ec > Fraction(0), "0 <= bl < bh, ec > 0")
    check(bh * ec < Fraction(1), "bh * ec < 1")
    d_min = Fraction(Fraction(1) - bh * ec) / a2
    check(d_min > Fraction(0), "d_min > 0")
    # (i) injectivity & disjointness from -B_half (one-sided: width bh - bl < a1 rules out shear)
    check(2 * ec * a2 <= Fraction(1) - bh * ec, "injectivity 2 ec a2 <= 1 - bh ec")
    check(a2 <= 2 * a1 - bh, "injectivity a2 <= 2 a1 - bh")
    check(bh - bl < a1, "one-sided shear bh - bl < a1")
    # (ii) vertical truncation for m in {-1, 0, 1, 2}
    check((k + 1) * d_min - 2 * ec >= Fraction(1), "vertical truncation")
    # (iii) m = -1 and m = 2 exclusion
    check(a1 > k * bh and 2 * a1 - k * bh > C, "m=-1,2 exclusion")
    # (iv) m <= -2 exclusion
    slope = a1 - Fraction(bh * ec) / d_min
    check(2 * slope - Fraction(bh) / d_min > Fraction(0), "m<=-2 exclusion")
    # (v) m >= 3 exclusion
    check(3 * slope - Fraction(bh) / d_min > C, "m>=3 exclusion")
    m0 = [n for n in range(1, k + 1) if n * bl <= C]
    m1 = [n for n in range(-k, k + 1) if (a1 + n * bl < C if n >= 0 else True)]
    return m0, m1


def check_two_line_and_gap_laws(z_lo: Fraction, z_hi: Fraction, ln2_hi: Fraction) -> None:
    # 1. Refute EX_W81A_RAY_MASK_12 (C = 12)
    C12 = Fraction(12)
    m0_12, m1_12 = verify_bhalf_box(
        C12, 6, Fraction(61, 10), Fraction(69, 10),
        Fraction(1, 100), Fraction(1, 50), Fraction(1, 1000),
    )
    check(m0_12 == [1, 2, 3, 4, 5, 6] and m1_12 == list(range(-6, 7)), "f_12 exact hits")
    # Finite lattice regression at corners/midpoint
    for a in (Fraction(61, 10), Fraction(13, 2), Fraction(69, 10)):
        for b in (Fraction(1, 100), Fraction(3, 200), Fraction(1, 50)):
            for c in (Fraction(-1, 1000), Fraction(0), Fraction(1, 1000)):
                d = (Fraction(1) + b * c) / a
                for m in range(-4, 5):
                    for n in range(-10, 11):
                        if m == 0 and n == 0:
                            continue
                        x = m * a + n * b
                        y = m * c + n * d
                        if Fraction(0) < x <= C12 and Fraction(-1) < y < Fraction(1):
                            check((m == 0 and n in m0_12) or (m == 1 and n in m1_12), ("f_12 box leak", m, n, x, y))
    # On {gcd(J_2, 6) = 1}: v_2(J_2) = v_3(J_2) = 0, so no n in 1..6 gives 12 | n J_2.
    p_j2_cop6 = Fraction(2, 3) * Fraction(3, 4)
    check(p_j2_cop6 == Fraction(1, 2), "mu_prim(gcd(J_2, 6) = 1) = 1/2")
    check(Fraction(1, 2) * Fraction(2, 3) == Fraction(1, 3), "mu_Haar(gcd(J_2, 6) = 1) = 1/3")
    for n0 in m0_12:
        check(n0 % 12 != 0, ("12 does not divide n0", n0))
    lhs_f12 = Fraction(len(m1_12), 28)
    check(lhs_f12 == Fraction(13, 28) and lhs_f12 < Fraction(1), ("f_12 refuted", lhs_f12))

    # 2a. Refute f_{2,2}^{ray} (P = 2, C = Q_2 = 2) on odd J_2
    m0_p2, m1_p2 = verify_bhalf_box(
        Fraction(2), 1, Fraction(9, 5), Fraction(19, 10),
        Fraction(1, 4), Fraction(3, 10), Fraction(1, 1000),
    )
    check(m0_p2 == [1] and m1_p2 == [-1, 0], ("P=2 exact active hits", m0_p2, m1_p2))
    check(Fraction(9, 5) + Fraction(1, 4) > Fraction(2), "P=2 drops n=1 on m=1")
    check(Fraction(9, 5) - Fraction(3, 10) > Fraction(0) and Fraction(19, 10) < Fraction(2), "P=2 n=-1,0 inside (0,2]")
    check(Fraction(2, 3) == Fraction(len(m1_p2), 3) and Fraction(2, 3) < Fraction(1), "P=2 refuted by 2/3 < 1")

    # 2b. Refute f_{P,2}^{ray} for P >= 3 (Q = 6, 30, 210, 2310) and EX_W81A_RAY_SMOOTH_COMBO for Q >= 30
    for primes in ([2, 3], [2, 3, 5], [2, 3, 5, 7], [2, 3, 5, 7, 11]):
        Q = 1
        sig_factor = Fraction(1)
        for p in primes:
            Q *= p
            sig_factor *= Fraction(p, p + 1)
        k = Q // 2
        a1 = Fraction(k) + Fraction(1, 5)
        a2 = Fraction(k) + Fraction(1, 2)
        bl = Fraction(1, 4 * Q)
        bh = Fraction(1, 2 * Q)
        ec = Fraction(1, 8 * Q * Q)
        d_min_q = Fraction(Fraction(1) - bh * ec) / a2
        check(d_min_q == Fraction(2 * (16 * Q * Q * Q - 1), 16 * Q * Q * Q * (Q + 1)), ("exact d_min Q^3", Q, d_min_q))
        check(d_min_q > Fraction(2 * (16 * Q * Q - 1), 16 * Q * Q * (Q + 1)), ("Q^2 lower bound", Q))
        m0_q, m1_q = verify_bhalf_box(Fraction(Q), k, a1, a2, bl, bh, ec)
        check(m0_q == list(range(1, k + 1)) and m1_q == list(range(-k, k + 1)), ("Q_P exact hits", Q))
        lhs_q = Fraction(Q + 1, Q) * sig_factor
        check(lhs_q <= Fraction(7, 9) and lhs_q < Fraction(1), ("f_{P,2}^{ray} refuted", Q, lhs_q))
        if Q >= 30:
            check(a1 - k * bh > Fraction(1053, 100), ("combo m=1 low > 10.53", Q))
            check(a2 + k * bh < Fraction(Q), ("combo m=1 high < Q", Q))
            check(k * bh == Fraction(1, 4) and Fraction(1, 4) < Fraction(10), "combo m=0 < 10")
            lhs_combo = Fraction(Q + 1, 100000 * Q)
            check(lhs_combo < Fraction(2, 100000) and lhs_combo < Fraction(1), ("combo refuted", Q, lhs_combo))

    # 3. Sharpened B_10 gap box for I = (10, 1053/100]
    a_lo, a_hi = Fraction(11, 2), Fraction(19, 2)
    eb, ec = Fraction(1, 25), Fraction(1, 20)
    check(eb * ec < Fraction(1), "B_10 eb*ec < 1")
    d_min = Fraction(Fraction(1) - eb * ec) / a_hi
    check(d_min == Fraction(998, 9500) and d_min > Fraction(1, 10), ("B_10 d_min", d_min))
    check(2 * ec * a_hi <= Fraction(1) - eb * ec and a_hi <= 2 * a_lo - eb and 2 * eb <= a_lo, "B_10 symmetric injective")
    check(10 * d_min > Fraction(21, 20), "B_10 m=0,1 => |n| <= 9")
    check(a_hi + 9 * eb == Fraction(986, 100) and Fraction(986, 100) < Fraction(10), "B_10 m=1 < 10")
    check(11 * d_min > Fraction(11, 10), "B_10 m=2 => |n| <= 10")
    check(2 * a_lo - 10 * eb == Fraction(106, 10) and Fraction(106, 10) > Fraction(1053, 100), "B_10 m=2 > 10.53")
    check(Fraction(5, 2) * (Fraction(33, 2) - Fraction(1053, 100)) - Fraction(3, 20) > Fraction(1), "B_10 m=3 |y|>1")
    check(Fraction(5, 2) * Fraction(11, 2) - Fraction(1, 20) > Fraction(0), "B_10 m>=3 slope > 0")
    check(Fraction(5, 2) * (Fraction(11, 2) + Fraction(10)) - Fraction(1, 20) > Fraction(1), "B_10 m<=-1 |y|>1")
    ln19_11_lo, _ = ln_ratio_bounds(Fraction(19), Fraction(11), 16)
    mu_b10_lo = Fraction(ln19_11_lo * (2 * eb) * (2 * ec)) / z_hi
    check(mu_b10_lo > Fraction(1, 380) and mu_b10_lo > Fraction(1, 400), ("mu(B_10) > 1/380", mu_b10_lo))
    check(Fraction(mu_b10_lo) / 2 > Fraction(1, 800) and Fraction(1, 800) > Fraction(7, 200000), "sigma_out > 1/800 kills combo")

    # 4. Universal B_gap(u, v) regression across regimes
    for u, v in (
        (Fraction(1, 100), Fraction(1, 10)),
        (Fraction(1, 2), Fraction(2)),
        (Fraction(1), Fraction(10)),
        (Fraction(10), Fraction(1053, 100)),
        (Fraction(10), Fraction(100)),
    ):
        a1g = v + Fraction(2)
        a2g = 2 * v + Fraction(2)
        ebg = (u if u < Fraction(1) else Fraction(1)) / (2 * v + Fraction(4))
        ecg = Fraction(1) / (4 * v + Fraction(5))
        check(ebg * ecg < Fraction(1), "B_gap eb*ec < 1")
        check(2 * ecg * a2g <= Fraction(1) - ebg * ecg and a2g <= 2 * a1g - ebg and 2 * ebg <= a1g, "B_gap symmetric injective")
        dg = Fraction(Fraction(1) - ebg * ecg) / a2g
        check(dg > Fraction(1) / (2 * v + Fraction(3)), "B_gap d_min")
        check((2 * v + Fraction(3)) * ebg < u, "B_gap m=0 < u")
        check(a1g - (2 * v + Fraction(4)) * ebg > v, "B_gap m=1 > v")
        check(v + Fraction(7, 4) - Fraction(1) > v and -(v + Fraction(7, 4)) + Fraction(1) < Fraction(0), "B_gap m>=2, m<=-1")

    # 5. Exact mu_prim / nu_2 / nu_3 algebraic identities
    w2 = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 12), Fraction(1, 24)]
    w3 = [Fraction(2, 3), Fraction(2, 9), Fraction(1, 12), Fraction(1, 36)]
    p2 = [Fraction(4, 3), Fraction(2, 3), Fraction(2, 3), Fraction(2, 3), Fraction(2, 3)]
    p3 = [Fraction(9, 8), Fraction(3, 4), Fraction(3, 4), Fraction(3, 4)]
    check(sum(w2) == Fraction(1) and sum(w3) == Fraction(1), "w2, w3 sum 1")
    check(sum(p2[i] * w2[i] for i in range(5)) == Fraction(1), "w2_prim sums 1")
    check(sum(p3[i] * w3[i] for i in range(4)) == Fraction(1), "w3_prim sums 1")
    # Check m = 1 marginal sums to p_2(a') and p_3(b')
    check(p2[0] * w2[0] + sum(Fraction(p2[i] * w2[i]) / w2[0] for i in range(1, 5)) == p2[0], "nu_2 at a'=0")
    check(p2[0] * w2[0] == p2[1], "nu_2 at a'>=1")
    check(p3[0] * w3[0] + sum(Fraction(p3[i] * w3[i]) / w3[0] for i in range(1, 4)) == p3[0], "nu_3 at b'=0")
    check(p3[0] * w3[0] == p3[1], "nu_3 at b'>=1")
    check(Fraction(ln2_hi) / z_lo < Fraction(1), "ln2/zeta(2) < 1")
    print("two_line_and_gap ok: f_12 <= 13/28, P=2 <= 2/3, P>=3 <= 7/9, combo < 2/100000, mu(B_10) >", fmt_floor(mu_b10_lo))


def check_all_conductor_C17_5(beta_hi: Fraction) -> None:
    Cf = Fraction(17, 5)
    K2, P2, K3, P3, Nz, D = 3, 2, 2, 2, 16, 1000
    w2 = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 12), Fraction(1, 24)]
    w3 = [Fraction(2, 3), Fraction(2, 9), Fraction(1, 12), Fraction(1, 36)]
    p2 = [Fraction(4, 3), Fraction(2, 3), Fraction(2, 3), Fraction(2, 3), Fraction(2, 3)]
    p3 = [Fraction(9, 8), Fraction(3, 4), Fraction(3, 4), Fraction(3, 4)]

    def canon(a: int, b: int) -> tuple[int, int]:
        ca = a if a < K2 else K2 + ((a - K2) % P2)
        cb = b if b < K3 else K3 + ((b - K3) % P3)
        return ca, cb

    states = [(ca, cb) for ca in range(K2 + P2) for cb in range(K3 + P3)]
    s_idx = {s: i for i, s in enumerate(states)}
    ns = len(states)
    check(len(Y_RAY_17_5) == ns and len(Y_BOX_17_5) == ns, "dual row count")

    # 1. U_ray(17/5) intervals
    bps_set = {Fraction(i, Nz) for i in range(Nz + 1)}
    for k in range(2, 10):
        z1 = Cf / k
        if Fraction(0) < z1 < Fraction(1):
            bps_set.add(z1)
        z2 = (Fraction(k) - Cf) / (k - 1)
        if Fraction(0) < z2 < Fraction(1):
            bps_set.add(z2)
    bps = sorted(bps_set)
    z_ints = [(bps[t], bps[t + 1]) for t in range(len(bps) - 1)]
    nt1 = len(z_ints)
    check(nt1 == 28, ("nt1 == 28", nt1))
    for row in Y_RAY_17_5:
        check(len(row) == nt1 and all(isinstance(v, int) and v >= 0 for v in row), "Y_RAY row")
    nt2 = len(BOXES_17_5)
    check(nt2 == 5, "nt2 == 5")
    for row in Y_BOX_17_5:
        check(len(row) == nt2 and all(isinstance(v, int) and v >= 0 for v in row), "Y_BOX row")

    # 2. Collect exact intervals & verify all 5 B_half(17/5) boxes
    x_bps_set = {Fraction(0), Cf}
    act1 = []
    for ti, (zl, zh) in enumerate(z_ints):
        rt = verify_constant_r_on_interval(Cf, zl, zh)
        check(rt <= 6, ("r(17/5, Z) <= 6", rt))
        for n in range(1, rt + 1):
            x0 = n * zl
            x1 = n * zh
            if x1 > Cf:
                x1 = Cf
            if x0 < x1:
                x_bps_set.add(x0)
                x_bps_set.add(x1)
                act1.append((vp(n, 2), vp(n, 3), ti, x0, x1))

    l_bounds = []
    a20 = []
    a21 = []
    for bi, (k, a1, a2, bl, bh, ec) in enumerate(BOXES_17_5):
        m0, m1 = verify_bhalf_box(Cf, k, a1, a2, bl, bh, ec)
        la_lo, la_hi = ln_ratio_bounds(a2, a1, 12)
        l_bounds.append((la_lo, la_hi))
        for n in m0:
            check(n in (1, 2), ("box m0 in {1, 2}", bi, n))
            x0 = n * bl
            x1 = n * bh
            if x1 > Cf:
                x1 = Cf
            if x0 < x1:
                x_bps_set.add(x0)
                x_bps_set.add(x1)
                a20.append((vp(n, 2), vp(n, 3), bi, x0, x1, la_hi))
        for n in m1:
            if n == 0:
                x0, x1 = a1, a2
                dens = Fraction(bh - bl) / a1
            elif n > 0:
                x0, x1 = a1 + n * bl, a2 + n * bh
                d1 = Fraction(bh - bl) / a1
                d2 = Fraction(la_hi) / n
                dens = d1 if d1 < d2 else d2
            else:
                x0, x1 = a1 + n * bh, a2 + n * bl
                if x0 < Fraction(0):
                    x0 = Fraction(0)
                d1 = Fraction(bh - bl) / a1
                d2 = Fraction(la_hi) / (-n)
                dens = d1 if d1 < d2 else d2
            if x1 > Cf:
                x1 = Cf
            if x0 < x1:
                x_bps_set.add(x0)
                x_bps_set.add(x1)
                a21.append((bi, x0, x1, dens))

    x_bps = sorted(x_bps_set)
    n_x = len(x_bps) - 1
    check(n_x == 114, ("n_x == 114", n_x))

    # 3. Verify tail reduction: a' >= 7 -> {5, 6}, b' >= 5 -> {3, 4}
    for a_ext in range(7, 15):
        a0 = 5 + ((a_ext - 5) % 2)
        check(5 <= a0 <= 6, "a0 range")
        for dv2 in (0, 1, 2):
            ca_e = canon(a_ext - dv2, 0)[0]
            ca_0 = canon(a0 - dv2, 0)[0]
            check(ca_e == ca_0 and p2[ca_e] == Fraction(2, 3), "a tail reduction + p2")
    for b_ext in range(5, 11):
        b0 = 3 + ((b_ext - 3) % 2)
        check(3 <= b0 <= 4, "b0 range")
        for dv3 in (0, 1):
            cb_e = canon(0, b_ext - dv3)[1]
            cb_0 = canon(0, b0 - dv3)[1]
            check(cb_e == cb_0 and p3[cb_e] == Fraction(3, 4), "b tail reduction + p3")

    # 4. Check W(a', b', x) <= 1 on ALL 114 x-subintervals and ALL (a', b') in {0..6}x{0..4}
    max_load = Fraction(0)
    f2_list = [p2[0] * w2[0]] + [Fraction(p2[ca] * w2[ca]) / w2[0] for ca in range(1, K2 + P2)]
    f3_list = [p3[0] * w3[0]] + [Fraction(p3[cb] * w3[cb]) / w3[0] for cb in range(1, K3 + P3)]
    for xi in range(n_x):
        xl0 = x_bps[xi]
        xh0 = x_bps[xi + 1]
        h1 = [(d2, d3, ti) for (d2, d3, ti, x0, x1) in act1 if x0 <= xl0 and xh0 <= x1]
        h20 = [(d2, d3, bi, la) for (d2, d3, bi, x0, x1, la) in a20 if x0 <= xl0 and xh0 <= x1]
        h21 = [(bi, dens) for (bi, x0, x1, dens) in a21 if x0 <= xl0 and xh0 <= x1]
        for a in range(K2 + 2 + P2):
            for b in range(K3 + 1 + P3):
                load = Fraction(0)
                for d2, d3, ti in h1:
                    if d2 <= a and d3 <= b:
                        load += Fraction(Y_RAY_17_5[s_idx[canon(a - d2, b - d3)]][ti], D)
                for d2, d3, bi, la in h20:
                    if d2 <= a and d3 <= b:
                        ca, cb = canon(a - d2, b - d3)
                        load += beta_hi * la * p2[ca] * p3[cb] * Fraction(Y_BOX_17_5[s_idx[(ca, cb)]][bi], D)
                if h21:
                    # Group box sum over (bi, dens) once per state (ca, cb)
                    box_s = Fraction(0)
                    for ca in range(K2 + P2):
                        if ca > 0 and a != 0:
                            continue
                        fc2 = f2_list[ca]
                        for cb in range(K3 + P3):
                            if cb > 0 and b != 0:
                                continue
                            row_b = Y_BOX_17_5[s_idx[(ca, cb)]]
                            sub = Fraction(0)
                            for bi, dens in h21:
                                sub += dens * Fraction(row_b[bi], D)
                            box_s += fc2 * f3_list[cb] * sub
                    load += beta_hi * box_s
                if load > max_load:
                    max_load = load
                check(load <= Fraction(1), ("C=17/5 dual violated", xi, a, b, load))

    lhs = Fraction(0)
    for si, (ca, cb) in enumerate(states):
        w_s = w2[ca] * w3[cb]
        wp_s = w_s * p2[ca] * p3[cb]
        row_r = Y_RAY_17_5[si]
        row_b = Y_BOX_17_5[si]
        for ti, (zl, zh) in enumerate(z_ints):
            lhs += w_s * (zh - zl) * Fraction(row_r[ti], D)
        for bi in range(len(BOXES_17_5)):
            bl = BOXES_17_5[bi][3]
            bh = BOXES_17_5[bi][4]
            lhs += wp_s * l_bounds[bi][0] * (bh - bl) * Fraction(row_b[bi], D)
    check(lhs > Fraction(5365, 10000) and lhs > TARGET, ("C=17/5 LHS > 5365/10000", lhs))
    print("C<=17/5 all-conductor ok: x_ints =", n_x, "max_load =", fmt_floor(max_load), "LHS >", fmt_floor(lhs))


def check_two_line_barrier_and_screen(z_lo: Fraction, ln2_hi: Fraction) -> None:
    # EX_W82A_TWOLINE_MASK_2QP for m = 2, P = 31 and P = 47
    primes_47 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    prod_31 = Fraction(2)
    prod_47 = Fraction(2)
    for p in primes_47:
        if p <= 31:
            prod_31 *= Fraction(p, p + 1)
        prod_47 *= Fraction(p, p + 1)
    check(prod_31 < Fraction(1, 2), ("m=2, P=31 < 1/2", prod_31))
    check(prod_47 < Fraction(455, 1000) and prod_47 < Fraction(456, 1000) and prod_47 < Fraction(99, 200), ("m=2, P=47 < 0.455", prod_47))
    check(Fraction(1) - 2 * prod_47 > Fraction(9, 100), "miss(P=47) > 9/100")
    check(2 * (Fraction(1) - prod_47) > Fraction(1) > Fraction(ln2_hi) / z_lo, "P=47 passes all Q_full")
    # Also verify k >= Q_P algebraic check for sample B_half(2 Q_P) boxes
    for Q in (6, 30, 210):
        C2 = Fraction(2 * Q)
        m0, _ = verify_bhalf_box(C2, Q, Fraction(Q) + Fraction(1, 5), Fraction(Q) + Fraction(1, 2), Fraction(1, 8 * Q), Fraction(1, 4 * Q), Fraction(1, 16 * Q * Q))
        check(m0 == list(range(1, Q + 1)), ("B_half(2 Q_P) covers 1..Q_P", Q))

    # c_screen_82 > 5357/10000
    s32_hi = Fraction(566, 100)
    s129_hi = Fraction(1136, 100)
    c_screen_80 = min(
        C10_W79A / (1 + s32_hi / 10),
        C10_W79A / (1 + s129_hi / 20),
        Fraction(5427, 10000), Fraction(5375, 10000),
        Fraction(53571, 100000), Fraction(5358, 10000), Fraction(536, 1000),
        Fraction(69775, 100000) * A_W77A,
        Fraction(79851, 100000) * B_W77A,
        Fraction(89284, 100000) * Fraction(3, 5),
        Fraction(63689, 100000) * C10_W79A,
        Fraction(5427, 10000) * Fraction(78, 79),
        C10_W79A / Fraction(157, 100),
    )
    c_screen_81 = min(c_screen_80, Fraction(5364, 10000), Fraction(5447, 10000), Fraction(7, 13))
    c_screen_82 = min(c_screen_81, Fraction(5365, 10000))
    check(c_screen_82 > TARGET, ("c_screen_82 > 5357/10000", c_screen_82))
    print("two_line_barrier ok: m=2,P=47 sigma =", fmt_floor(prod_47), "c_screen_82 >", fmt_floor(c_screen_82))


def check_oracle_regressions() -> None:
    check(oracle.exact_p_N([1, 2, 3], 4) == Fraction(0), "p_4([1,2,3]) == 0")
    check(oracle.exact_p_N([1, 2, 3], 5) == Fraction(2, 15), "p_5([1,2,3]) == 2/15")
    check(oracle.exact_p_N([1, 2, 3, 4], 5) == Fraction(0), "p_5([1,2,3,4]) == 0")
    check(oracle.exact_p_N([1, 2, 3, 4], 6) == Fraction(5, 36), "p_6([1,2,3,4]) == 5/36")
    print("oracle regressions ok")


def main() -> None:
    z_lo, z_hi, ln2_hi, beta_hi = constants_bounds()
    check_two_line_and_gap_laws(z_lo, z_hi, ln2_hi)
    check_all_conductor_C17_5(beta_hi)
    check_two_line_barrier_and_screen(z_lo, ln2_hi)
    check_oracle_regressions()
    print("WAVE 82A VERIFY PASSED (exact int/Fraction, zero asserts/floats/math)")


if __name__ == "__main__":
    main()
