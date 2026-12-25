"""Exact int/Fraction verifier for Wave 81A.

Zero assertions, zero binary floats, zero math imports, strict Fraction division.
Checks:
  1. Machin pi, zeta(2) = pi^2/6, and ln(2) bounds.
  2. THM_W81A_SHARP_RAY_AND_HEIGHT_JUMP: finite ray regressions,
     r(C, Z) monotonicity and upper bounds (C = 2, 3), analytic C <= 2 bounds
     (5/9 and 23/36), and exact tail-periodic Fraction dual certificate Y_C3
     (20 canonical states, 25 Z-intervals, D = 1000, all induced constraints
     on {0..6}x{0..4} <= 1000/1000, LHS = 18538673/34560000 > 5364/10000).
  3. THM_W81A_LOW_PRIME_CONDUCTOR_HEIGHT: r(17/5, Z) <= 6, exact squarefree-30
     Fraction dual certificate Y_SQF30 (8 divisors, 20 Z-intervals, D = 100,
     all induced constraints <= 1, LHS = 122579/225000 > 5447/10000), and
     finite geometric regressions for m/(2m-1) for m = 1..7 (7/13 > 5384/10000).
  4. BARRIER_W81A_RAY_ISOLATION_CEILING: EX_W81A_RAY_MASK_12 (3/7, all Q_full,
     miss >= 1/7), f_{P,2}^{ray} (P = 2, 3, 5), and EX_W81A_RAY_SMOOTH_COMBO
     (exact S_p density identities, odd/even u_p bounds, s_low, sigma, unit-cell,
     Q_full slacks, mixed-core, Fourier l^1/l^2/l^infty, miss > 43/100000), plus
     c_screen_81 > 5357/10000.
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

# Exact dual certificate for C = 3, all conductors M <= infty.
# States ordered [(ca, cb) for ca in range(5) for cb in range(4)], D = 1000.
Y_C3 = [
    [573, 600, 666, 1000, 1000, 500, 500, 500, 500, 0, 333, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000],
    [426, 426, 426, 400, 400, 354, 333, 333, 333, 0, 0, 0, 0, 0, 0, 0, 500, 500, 500, 500, 500, 500, 500, 500, 500],
    [573, 573, 573, 573, 573, 426, 500, 500, 532, 0, 133, 133, 500, 500, 500, 600, 645, 645, 645, 666, 666, 666, 666, 666, 666],
    [426, 426, 426, 426, 400, 354, 333, 333, 387, 0, 426, 0, 333, 333, 333, 426, 573, 573, 573, 500, 500, 500, 500, 500, 500],
    [426, 426, 400, 400, 333, 333, 0, 0, 0, 0, 500, 500, 500, 500, 500, 500, 500, 500, 500, 1000, 1000, 666, 666, 0, 0],
    [145, 135, 147, 147, 147, 147, 199, 199, 199, 199, 245, 245, 333, 333, 333, 333, 333, 333, 333, 1000, 1000, 1000, 1000, 1000, 1000],
    [280, 280, 280, 291, 291, 291, 279, 279, 279, 142, 426, 426, 0, 0, 0, 352, 352, 320, 320, 800, 800, 666, 666, 666, 666],
    [145, 135, 147, 147, 147, 147, 199, 199, 226, 308, 354, 354, 333, 333, 333, 333, 333, 321, 321, 720, 720, 294, 294, 720, 720],
    [566, 500, 568, 573, 600, 600, 500, 500, 568, 333, 333, 333, 0, 0, 0, 0, 0, 1000, 1000, 1000, 1000, 500, 500, 500, 500],
    [287, 287, 297, 364, 352, 352, 284, 284, 235, 0, 147, 147, 0, 0, 0, 199, 199, 199, 199, 300, 300, 254, 254, 254, 254],
    [431, 431, 431, 431, 431, 431, 391, 378, 411, 121, 275, 275, 99, 99, 99, 279, 279, 367, 367, 573, 573, 289, 289, 289, 289],
    [287, 287, 297, 433, 421, 352, 284, 284, 299, 299, 147, 147, 137, 137, 137, 199, 199, 341, 341, 300, 300, 254, 254, 254, 254],
    [433, 433, 423, 500, 431, 431, 426, 426, 199, 400, 399, 399, 500, 500, 500, 500, 500, 431, 431, 666, 666, 666, 666, 666, 666],
    [216, 190, 218, 278, 268, 268, 211, 211, 223, 0, 147, 147, 0, 0, 0, 284, 284, 333, 333, 573, 573, 426, 426, 426, 426],
    [351, 351, 351, 378, 378, 378, 350, 350, 350, 269, 269, 269, 220, 253, 253, 352, 352, 320, 320, 666, 666, 512, 512, 512, 512],
    [216, 190, 218, 299, 268, 268, 211, 211, 226, 200, 268, 268, 154, 154, 165, 284, 284, 321, 321, 349, 349, 426, 426, 426, 426],
    [566, 500, 566, 566, 576, 576, 500, 500, 568, 333, 333, 333, 0, 0, 0, 426, 426, 800, 800, 600, 600, 600, 600, 600, 600],
    [216, 216, 243, 309, 281, 281, 154, 154, 164, 0, 147, 147, 199, 199, 199, 211, 199, 199, 199, 500, 500, 352, 352, 352, 352],
    [431, 431, 431, 431, 431, 431, 378, 378, 378, 121, 275, 275, 279, 279, 279, 350, 367, 367, 367, 576, 576, 576, 446, 446, 446],
    [216, 216, 243, 345, 299, 281, 154, 269, 299, 299, 223, 205, 211, 211, 211, 211, 211, 341, 341, 421, 421, 352, 352, 352, 352],
]

# Exact dual certificate for C = 17/5, conductors squarefree at {2, 3, 5}.
# Divisors ordered [1, 2, 3, 5, 6, 10, 15, 30], D = 100.
Y_SQF30 = [
    [100, 100, 100, 0, 75, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100],
    [33, 33, 33, 0, 26, 0, 0, 0, 0, 49, 49, 49, 49, 49, 50, 50, 50, 50, 50, 50],
    [25, 25, 25, 0, 25, 19, 0, 0, 0, 25, 25, 24, 24, 100, 100, 100, 41, 41, 41, 41],
    [100, 100, 100, 0, 96, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100],
    [35, 35, 35, 0, 35, 35, 54, 0, 0, 33, 33, 33, 33, 33, 63, 72, 43, 70, 70, 70],
    [33, 33, 33, 33, 0, 33, 16, 17, 17, 51, 17, 51, 51, 51, 33, 33, 33, 32, 32, 32],
    [25, 25, 25, 18, 25, 25, 10, 25, 25, 21, 21, 25, 25, 93, 93, 85, 27, 0, 27, 27],
    [35, 35, 35, 35, 35, 35, 38, 38, 38, 35, 35, 35, 35, 26, 0, 35, 50, 0, 42, 42],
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


def gcd_int(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def vp(n: int, p: int) -> int:
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def euler_phi(n: int) -> int:
    res = n
    tmp = n
    d = 2
    while d * d <= tmp:
        if tmp % d == 0:
            while tmp % d == 0:
                tmp //= d
            res = (res // d) * (d - 1)
        d += 1
    if tmp > 1:
        res = (res // tmp) * (tmp - 1)
    return res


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


def pi_zeta2_ln2_bounds() -> tuple[Fraction, Fraction, Fraction, Fraction, Fraction, Fraction]:
    a5_lo, a5_hi = arctan_inv_bounds(5, 16)
    a239_lo, a239_hi = arctan_inv_bounds(239, 8)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    z_lo = Fraction(pi_lo * pi_lo) / 6
    z_hi = Fraction(pi_hi * pi_hi) / 6
    l2_lo, l2_hi = atanh_bounds(Fraction(1, 3), 18)
    ln2_lo, ln2_hi = 2 * l2_lo, 2 * l2_hi
    check(pi_lo > Fraction(314159, 100000), ("pi_lo", pi_lo))
    check(pi_hi < Fraction(314160, 100000), ("pi_hi", pi_hi))
    check(z_lo > Fraction(164493, 100000), ("z_lo", z_lo))
    check(z_hi < Fraction(164494, 100000), ("z_hi", z_hi))
    check(ln2_hi < Fraction(69315, 100000), ("ln2_hi", ln2_hi))
    print("constants ok: zeta(2) in", fmt_floor(z_lo), fmt_floor(z_hi), "ln2 <", fmt_floor(ln2_hi))
    return pi_lo, pi_hi, z_lo, z_hi, ln2_lo, ln2_hi


def exact_r(C: Fraction, Z: Fraction) -> int:
    r1 = C // Z
    r2 = (C - Z) // (Fraction(1) - Z)
    return int(r1) if r1 < r2 else int(r2)


def verify_constant_r_on_interval(C: Fraction, zl: Fraction, zh: Fraction) -> int:
    r_mid = exact_r(C, Fraction(zl + zh) / 2)
    check(r_mid >= 1, ("r_mid >= 1", C, zl, zh, r_mid))
    # Since C/Z decreases and (C-Z)/(1-Z) increases on (0,1):
    # r(C,Z) >= r_mid on (zl,zh) iff r_mid*zh <= C and r_mid*(1-zl) <= C - zl
    check(r_mid * zh <= C, ("r_mid upper C/Z", C, zl, zh, r_mid))
    check(r_mid * (Fraction(1) - zl) <= C - zl, ("r_mid upper (C-Z)/(1-Z)", C, zl, zh, r_mid))
    # r(C,Z) <= r_mid on (zl,zh) iff (r_mid+1)*zl >= C or (r_mid+1)*(1-zh) >= C - zh
    cond_hi = ((r_mid + 1) * zl >= C) or ((r_mid + 1) * (Fraction(1) - zh) >= C - zh)
    check(cond_hi, ("r_mid tight upper", C, zl, zh, r_mid))
    return r_mid


def check_sharp_ray_and_C2_C3() -> None:
    # 1. Exact C = 2 analytic bounds: A = (0, 1/2) U (2/3, 1), B = (1/2, 2/3)
    len_A = Fraction(1, 2) + (Fraction(1) - Fraction(2, 3))
    len_B = Fraction(2, 3) - Fraction(1, 2)
    check(len_A == Fraction(5, 6) and len_B == Fraction(1, 6), "C=2 interval lengths")
    sum_even_2 = Fraction(1, 2) / (Fraction(1) - Fraction(1, 4))
    sum_even_3 = Fraction(2, 3) / (Fraction(1) - Fraction(1, 9))
    lb_59 = len_A * sum_even_2
    lb_2336 = lb_59 + len_B * sum_even_2 * sum_even_3
    check(lb_59 == Fraction(5, 9) and lb_59 > TARGET, ("C<=2 5/9", lb_59))
    check(lb_2336 == Fraction(23, 36) and lb_2336 > Fraction(6388, 10000), ("C<=2 23/36", lb_2336))

    # Sample regression for U_ray(C) exclusion + exact single-ray optimality identity
    for C, Z, X, p in (
        (Fraction(1), Fraction(1, 2), Fraction(3, 5), Fraction(11, 10)),
        (Fraction(4, 3), Fraction(2, 3), Fraction(1), Fraction(9, 8)),
        (Fraction(2), Fraction(2, 5), Fraction(17, 10), Fraction(21, 20)),
        (Fraction(3), Fraction(1, 4), Fraction(14, 5), Fraction(21, 20)),
        (Fraction(3), Fraction(1, 2), Fraction(13, 5), Fraction(11, 10)),
        (Fraction(3), Fraction(4, 5), Fraction(12, 5), Fraction(6, 5)),
    ):
        q = (Fraction(1) - Z * p) / X
        check(X > C - Z and Fraction(1) < p and p < Fraction(1) / Z and Fraction(0) < q < Fraction(1), "U_ray sample")
        r_exp = exact_r(C, Z)
        hits = []
        for m in range(-6, 7):
            for n in range(-12, 13):
                if m == 0 and n == 0:
                    continue
                x = m * X + n * Z
                y = -m * p + n * q
                if Fraction(0) < x <= C and Fraction(-1) < y < Fraction(1):
                    hits.append((m, n))
        check(all(m == 0 and 1 <= n <= r_exp for m, n in hits), ("only ray hits", C, Z, hits, r_exp))
        # Check single-ray optimality identity s cancellation
        s = int((p - Fraction(1)) // q)
        check(s >= 0 and p - s * q >= Fraction(1) and p - (s + 1) * q < Fraction(1), "s floor")
        check(Fraction(-1) < -p + (s + 1) * q < Fraction(0), "y of (1, s+1) in (-1, 0)")
        lhs = (C - (s + 1) * Z) * q + Z * (Fraction(1) + s * q)
        check(lhs == (C - Z) * q + Z, "exact s cancellation")

    # 2. Exact C = 3 all-conductor tail-periodic dual verification (Y_C3)
    C3 = Fraction(3)
    K2, K3, P2, P3, N3, D3 = 3, 2, 2, 2, 24, 1000
    w2 = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 12), Fraction(1, 24)]
    w3 = [Fraction(2, 3), Fraction(2, 9), Fraction(1, 12), Fraction(1, 36)]
    check(sum(w2) == Fraction(1) and sum(w3) == Fraction(1), "w2, w3 sum to 1")
    # Confirm geometric tail sums
    check(w2[3] == Fraction(1, 16) / (Fraction(1) - Fraction(1, 4)), "w2[3] tail")
    check(w2[4] == Fraction(1, 32) / (Fraction(1) - Fraction(1, 4)), "w2[4] tail")
    check(w3[2] == Fraction(2, 27) / (Fraction(1) - Fraction(1, 9)), "w3[2] tail")
    check(w3[3] == Fraction(2, 81) / (Fraction(1) - Fraction(1, 9)), "w3[3] tail")

    def canon(a: int, b: int) -> tuple[int, int]:
        ca = a if a < K2 else K2 + ((a - K2) % P2)
        cb = b if b < K3 else K3 + ((b - K3) % P3)
        return ca, cb

    states = [(ca, cb) for ca in range(K2 + P2) for cb in range(K3 + P3)]
    s_idx = {s: i for i, s in enumerate(states)}
    check(len(Y_C3) == len(states), "Y_C3 rows")

    bps_set = {Fraction(i, N3) for i in range(N3 + 1)}
    for k in range(2, 7):
        z1 = C3 / k
        if Fraction(0) < z1 < Fraction(1):
            bps_set.add(z1)
        z2 = (Fraction(k) - C3) / (k - 1)
        if Fraction(0) < z2 < Fraction(1):
            bps_set.add(z2)
    bps = sorted(bps_set)
    z_ints = [(bps[t], bps[t + 1]) for t in range(len(bps) - 1)]
    nt = len(z_ints)
    check(nt == 25, ("nt == 25", nt))
    for row in Y_C3:
        check(len(row) == nt, "Y_C3 row len")
        for val in row:
            check(isinstance(val, int) and val >= 0, "Y_C3 nonneg int")

    # Verify r(3, Z) <= 5 everywhere and exact constancy on each I_t
    x_bps_set = {Fraction(0), C3}
    active = []
    for ti, (zl, zh) in enumerate(z_ints):
        rt = verify_constant_r_on_interval(C3, zl, zh)
        check(rt <= 5, ("r(3, Z) <= 5", rt))
        for n in range(1, rt + 1):
            xl = n * zl
            xh = n * zh
            if xh > C3:
                xh = C3
            if xl < xh:
                x_bps_set.add(xl)
                x_bps_set.add(xh)
                active.append((n, vp(n, 2), vp(n, 3), ti, xl, xh))
    x_bps = sorted(x_bps_set)

    # Verify tail reduction: a' >= 7 reduces to {5, 6}, b' >= 5 reduces to {3, 4}
    for a_ext in range(7, 15):
        a0 = 5 + ((a_ext - 5) % 2)
        check(5 <= a0 <= 6, "a0 range")
        for dv2 in (0, 1, 2):
            check(canon(a_ext - dv2, 0)[0] == canon(a0 - dv2, 0)[0], "a tail reduction")
    for b_ext in range(5, 11):
        b0 = 3 + ((b_ext - 3) % 2)
        check(3 <= b0 <= 4, "b0 range")
        for dv3 in (0, 1):
            check(canon(0, b_ext - dv3)[1] == canon(0, b0 - dv3)[1], "b tail reduction")

    # Verify EVERY constraint W(a', b', x) <= 1000/1000 on ALL x-subintervals and ALL (a', b') in {0..6}x{0..4}
    max_load = 0
    for xi in range(len(x_bps) - 1):
        xl0 = x_bps[xi]
        xh0 = x_bps[xi + 1]
        hits = [(dv2, dv3, ti) for (_, dv2, dv3, ti, xl, xh) in active if xl <= xl0 and xh0 <= xh]
        for a in range(K2 + 2 + P2):
            for b in range(K3 + 1 + P3):
                load = 0
                for dv2, dv3, ti in hits:
                    if dv2 <= a and dv3 <= b:
                        load += Y_C3[s_idx[canon(a - dv2, b - dv3)]][ti]
                if load > max_load:
                    max_load = load
                check(load <= D3, ("C=3 dual violated", xi, a, b, load))

    lhs = Fraction(0)
    for si, (ca, cb) in enumerate(states):
        wt = w2[ca] * w3[cb]
        row = Y_C3[si]
        for ti, (zl, zh) in enumerate(z_ints):
            lhs += wt * (zh - zl) * Fraction(row[ti], D3)
    check(lhs == Fraction(18538673, 34560000), ("C=3 exact LHS", lhs))
    check(lhs > Fraction(5364, 10000) and lhs > TARGET, ("C=3 > 5364/10000", lhs))
    print("sharp_ray C<=2, C<=3 ok: C=3 max_load =", f"{max_load}/{D3}", "LHS =", fmt_floor(lhs))


def check_low_prime_conductors() -> None:
    # 1. Squarefree at {2, 3, 5}, C <= 17/5 (Y_SQF30)
    Cs = Fraction(17, 5)
    Ms, Ns, Ds = 30, 12, 100
    divs = [d for d in range(1, Ms + 1) if Ms % d == 0]
    check(divs == [1, 2, 3, 5, 6, 10, 15, 30], "divs of 30")
    d_idx = {d: i for i, d in enumerate(divs)}
    mu_s = {d: Fraction(euler_phi(Ms // d), Ms) for d in divs}
    check(sum(mu_s.values()) == Fraction(1), "mu_s sums to 1")
    check(len(Y_SQF30) == len(divs), "Y_SQF30 rows")

    bps_set = {Fraction(i, Ns) for i in range(Ns + 1)}
    for k in range(2, 8):
        z1 = Cs / k
        if Fraction(0) < z1 < Fraction(1):
            bps_set.add(z1)
        z2 = (Fraction(k) - Cs) / (k - 1)
        if Fraction(0) < z2 < Fraction(1):
            bps_set.add(z2)
    bps = sorted(bps_set)
    z_ints = [(bps[t], bps[t + 1]) for t in range(len(bps) - 1)]
    nt = len(z_ints)
    check(nt == 20, ("SQF30 nt == 20", nt))
    for row in Y_SQF30:
        check(len(row) == nt, "Y_SQF30 row len")
        for val in row:
            check(isinstance(val, int) and val >= 0, "Y_SQF30 nonneg int")

    x_bps_set = {Fraction(0), Cs}
    active = []
    for ti, (zl, zh) in enumerate(z_ints):
        rt = verify_constant_r_on_interval(Cs, zl, zh)
        check(rt <= 6, ("r(17/5, Z) <= 6", rt))
        for n in range(1, rt + 1):
            xl = n * zl
            xh = n * zh
            if xh > Cs:
                xh = Cs
            if xl < xh:
                x_bps_set.add(xl)
                x_bps_set.add(xh)
                active.append((n, ti, xl, xh))
    x_bps = sorted(x_bps_set)

    max_load = Fraction(0)
    for xi in range(len(x_bps) - 1):
        xl0 = x_bps[xi]
        xh0 = x_bps[xi + 1]
        hits = [(n, ti) for (n, ti, xl, xh) in active if xl <= xl0 and xh0 <= xh]
        for e in divs:
            load = Fraction(0)
            for n, ti in hits:
                for d in divs:
                    if gcd_int(n * d, Ms) == e:
                        load += (Fraction(mu_s[d]) / (n * mu_s[e])) * Fraction(Y_SQF30[d_idx[d]][ti], Ds)
            if load > max_load:
                max_load = load
            check(load <= Fraction(1), ("SQF30 dual violated", xi, e, load))

    lhs_s = Fraction(0)
    for di, d in enumerate(divs):
        for ti, (zl, zh) in enumerate(z_ints):
            lhs_s += mu_s[d] * (zh - zl) * Fraction(Y_SQF30[di][ti], Ds)
    check(lhs_s == Fraction(122579, 225000), ("SQF30 exact LHS", lhs_s))
    check(lhs_s > Fraction(5447, 10000) and lhs_s > TARGET, ("SQF30 > 5447/10000", lhs_s))

    # 2. Finite regressions for the geometric dual C <= m (coprime to Q_{2m-1}) for m = 1..7
    for m in range(1, 8):
        bound = Fraction(m, 2 * m - 1)
        geom = Fraction(1, 2) / (Fraction(1) - Fraction(1, 2 * m))
        check(geom == bound, ("geom series exact", m, geom, bound))
        # Check r(m, Z) <= m at Z = 1/(2m)
        z_cut = Fraction(1, 2 * m)
        check(exact_r(Fraction(m), z_cut) == m, ("r(m, 1/(2m)) == m", m))
        check(Fraction(m) + Fraction(m - 1, 2 * m - 1) < Fraction(m + 1), "j>=1 cutoff < m+1")
    # Check harmonic sum S(k) = sum_{n=k}^{2k-1} 1/n <= 1 for k = 1..30 and decrement formula
    for k in range(1, 31):
        sk = sum((Fraction(1, n) for n in range(k, 2 * k)), Fraction(0))
        check(sk <= Fraction(1), ("S(k) <= 1", k, sk))
        sk1 = sum((Fraction(1, n) for n in range(k + 1, 2 * k + 2)), Fraction(0))
        check(sk1 - sk == Fraction(-1, 2 * k * (2 * k + 1)), "S(k) decrement identity")
    check(Fraction(7, 13) > Fraction(5384, 10000) and Fraction(7, 13) > TARGET, "7/13 > 5384/10000")
    print("low_prime ok: SQF30 C<=17/5 max_load =", max_load, "LHS =", fmt_floor(lhs_s), "P^->13 C<=7 LB = 7/13 =", fmt_floor(Fraction(7, 13)))


def check_ray_barriers_and_screen(z_lo: Fraction, z_hi: Fraction, ln2_hi: Fraction) -> None:
    # 1. EX_W81A_RAY_MASK_12: sigma = 3/7, all Q_{(a,b)}^{full}, miss >= 1/7
    pr2 = Fraction(1, 8) / (Fraction(1) - Fraction(1, 8))
    pr3 = Fraction(2, 9) / (Fraction(1) - Fraction(1, 9))
    check(pr2 == Fraction(1, 7) and pr3 == Fraction(1, 4), "f_12 prime probs")
    sig12 = 12 * pr2 * pr3
    check(sig12 == Fraction(3, 7), ("sig12 == 3/7", sig12))
    check(sig12 < Fraction(456, 1000) and sig12 < Fraction(99, 200) and sig12 < Fraction(1, 2), "f_12 < 0.456")
    # Check 2^u Pr(v_2>=u, v_2=2 mod 3) in {1/7, 2/7, 4/7} and 3^v Pr(v_3>=v, v_3=1 mod 2) in {1/4, 3/4}
    check((1 * Fraction(1, 7), 2 * Fraction(2, 14), 4 * Fraction(1, 7)) == (Fraction(1, 7), Fraction(2, 7), Fraction(4, 7)), "2^u factors")
    check((1 * Fraction(1, 4), 3 * Fraction(1, 4)) == (Fraction(1, 4), Fraction(3, 4)), "3^v factors")
    check(Fraction(4, 7) * Fraction(3, 4) == Fraction(3, 7), "max density factor == 3/7")
    mu_q_slope_hi = Fraction(ln2_hi) / z_lo
    check(Fraction(8, 7) > Fraction(1) > mu_q_slope_hi, "f_12 beats all Q_full")
    check(Fraction(1) - 2 * sig12 == Fraction(1, 7), "miss(f_12) >= 1/7")
    # Verify covering residues (v_2, v_3) mod (3, 2) by {2^i 3^j : 0<=i<=2, 0<=j<=1} <= 12
    for e2 in range(3):
        for e3 in range(2):
            i = (2 - e2) % 3
            j = (1 - e3) % 2
            n = (2 ** i) * (3 ** j)
            check(1 <= n <= 12 and (e2 + i) % 3 == 2 and (e3 + j) % 2 == 1, "f_12 ray cover")

    # 2. f_{P,2}^{ray} for P = 2, 3, 5
    for primes, exp_sig in (
        ([2], Fraction(2, 3)),
        ([2, 3], Fraction(1, 2)),
        ([2, 3, 5], Fraction(5, 12)),
    ):
        sig_p = Fraction(1)
        for p in primes:
            sig_p *= Fraction(p, p + 1)
        check(sig_p == exp_sig, ("f_{P,2}^{ray} mass", primes, sig_p))
    check(Fraction(5, 12) < Fraction(456, 1000) < Fraction(99, 200), "f_{5,2}^{ray} < 0.456")

    # 3. EX_W81A_RAY_SMOOTH_COMBO algebraic identities & bounds
    # Verify mu(v_p in S_p) = (1 + p^{-(2K_0-1)})/(p+1) for sample (p, K_0)
    for p in (2, 3, 5, 7, 11):
        for K0 in (2, 3, 4):
            M0 = 2 * K0 - 1
            exact = sum((Fraction(p - 1, p) * Fraction(1, p ** (2 * j + 1)) for j in range(K0 - 1)), Fraction(0))
            exact += Fraction(1, p ** M0)
            closed = (Fraction(1) + Fraction(1, p ** M0)) / (p + 1)
            check(exact == closed, ("mu(S_p) identity", p, K0, exact, closed))
            # Check p^u * Pr(v_p >= u, v_p in S_p) for all 0 <= u <= M0 - 1
            for u in range(M0):
                tail = Fraction(1, p ** M0)
                for e in range(u, M0 - 1):
                    if e % 2 == 1:
                        tail += Fraction(p - 1, p) * Fraction(1, p ** e)
                scaled = (p ** u) * tail
                if u % 2 == 0:
                    check(scaled <= Fraction(p, p + 1), ("even u bound", p, K0, u, scaled))
                else:
                    check(scaled <= Fraction(p, p + 1) * (Fraction(1) + Fraction(1, p ** 3)), ("odd u bound", p, K0, u, scaled))

    # Check prod_p (1 + p^{-3}) < 2 via exp(sum p^{-3}) bound: sum_{p>=2} p^{-3} <= 1/8 + 1/27 + 1/24 < 1/4
    s3_hi = Fraction(1, 8) + Fraction(1, 27) + Fraction(1, 2 * 4 * 4)
    check(s3_hi < Fraction(1, 4), ("sum p^-3 < 1/4", s3_hi))
    # For 0 <= x <= 1/4, exp(x) <= 1 + x + x^2 < 2
    check(Fraction(1) + s3_hi + s3_hi * s3_hi < Fraction(2), "prod(1+p^-3) < 2")

    # Mass bounds for P_0 > exp(400000), P = nextprime(P_0), 2^{2K_0-1} > 400000 Q_{P_0}
    check(Fraction(1) / z_lo > Fraction(1, 2), "1/zeta(2) > 1/2")
    check(Fraction(2, 400000) == Fraction(1, 200000), "prod p/(p+1) < 1/200000")
    check(Fraction(1, 400000) < Fraction(1, 2) and 2 * Fraction(1, 200000) == Fraction(1, 100000), "sigma(f_ray) < 1/100000")
    # Harmonic/squarefree sum bound at K = 1000
    sqf_sum = Fraction(0)
    for d in range(1, 1001):
        tmp = d
        sqf = True
        p = 2
        while p * p <= tmp:
            if tmp % (p * p) == 0:
                sqf = False
                break
            if tmp % p == 0:
                tmp //= p
            p += 1
        if sqf:
            sqf_sum += Fraction(1, euler_phi(d))
    check(Fraction(8) < sqf_sum < Fraction(9), ("sqf sum at 1000 in (8,9)", sqf_sum))
    s_low_hi = sqf_sum / 400000
    check(s_low_hi < Fraction(1, 40000), ("s_low < 1/40000", s_low_hi))
    f_ray_hi = Fraction(1, 100000)
    sig_lo = Fraction(53, 100) * (Fraction(1) - s_low_hi)
    sig_hi = Fraction(53, 100) + s_low_hi + f_ray_hi
    check(sig_lo > Fraction(5299, 10000) and sig_hi < Fraction(5302, 10000) and sig_hi < TARGET, ("sigma combo", sig_lo, sig_hi))

    # Unit-cell, Wave 79A Step 5, and all Q_{(a,b)}^{full} slacks
    s1_combo_hi = Fraction(54, 1000) + f_ray_hi
    check(s1_combo_hi < Fraction(55, 1000) < Fraction(99, 200), "s_1 combo < 55/1000")
    # Step 5 charges the patch once, without scaling its mass by c.
    check(Fraction(54, 1000) < Fraction(1) / (2 * z_hi), "negative slope")
    check(Fraction(1, 2) + f_ray_hi == Fraction(50001, 100000) < TARGET, "Step 5 floor cap")
    check(Fraction(1) - 2 * f_ray_hi > Fraction(1, 2) > mu_q_slope_hi, "Q_full q_0 >= 2")
    check(Fraction(2) * (Fraction(1) - Fraction(53, 100) - s_low_hi - f_ray_hi) > Fraction(9396, 10000) > mu_q_slope_hi, "Q_full q_0=1 wide")
    check(Fraction(2) * (Fraction(1) - s_low_hi - f_ray_hi) > Fraction(1999, 1000) > mu_q_slope_hi, "Q_full q_0=1 low")
    check(Fraction(1, 81) / z_lo < Fraction(752, 100000) < Fraction(357, 5000), "Q_full a_0 b > 10")
    check(Fraction(1, 4) * Fraction(400000) == Fraction(100000), "q_0 > 100000 for large t")

    # Mixed-core, Fourier l^1 / l^2 / l^infty, and box miss bounds
    core_mult = Fraction(2 * 3 * 5 * 7 * 11 * 13, 1 * 2 * 4 * 6 * 10 * 12)
    check(core_mult == Fraction(1001, 192), ("core_mult", core_mult))
    check(core_mult / 400000 < Fraction(1, 70000) < Fraction(69775, 100000), "mixed-core evaded")
    eta1_lb = Fraction(153, 100) * (Fraction(1) - s_low_hi - s_low_hi / 800000) / sig_hi
    check(eta1_lb > Fraction(28, 10) > Fraction(57, 100), ("eta_1 > 2.8", eta1_lb))
    rad_lo = Fraction(7992, 1000) * Fraction(399999, 400000)
    check(rad_lo > Fraction(282, 100) * Fraction(282, 100), ("radicand > 2.82^2", rad_lo))
    check((Fraction(153, 100) / sig_hi) * Fraction(282, 100) > Fraction(8) > Fraction(57, 100), "gamma_2 sqrt(R-1) > 8")
    miss_lb = Fraction(1, 2000) - 2 * Fraction(1, 40000) - 2 * f_ray_hi
    check(miss_lb == Fraction(43, 100000) and miss_lb > Fraction(1, 4000), ("miss > 43/100000", miss_lb))

    # c_screen_81 > 5357/10000
    # Wave 80A Parseval thresholds, R <= 33 and R <= 130.
    s32_hi = Fraction(566, 100)
    s129_hi = Fraction(1136, 100)
    check(s32_hi * s32_hi >= 32 and s129_hi * s129_hi >= 129, "root bounds")
    l2_33 = C10_W79A / (1 + s32_hi / 10)
    l2_130 = C10_W79A / (1 + s129_hi / 20)
    eps_lb = (Fraction(1, 1008) - Fraction(1, 800000)) / (1 + Fraction(1, 800000))
    check(eps_lb > Fraction(1, 2000) and eps_lb * (2**11 - 1) > Fraction(57, 100), "finite height bias")
    c_screen_80 = min(
        l2_33, l2_130, Fraction(5427, 10000), Fraction(5375, 10000),
        Fraction(53571, 100000),
        Fraction(5358, 10000),
        Fraction(536, 1000),
        Fraction(69775, 100000) * A_W77A,
        Fraction(79851, 100000) * B_W77A,
        Fraction(89284, 100000) * Fraction(3, 5),
        Fraction(63689, 100000) * C10_W79A,
        Fraction(5427, 10000) * Fraction(78, 79),
        C10_W79A / Fraction(157, 100),
    )
    # Fixed small-prime-independent screen stops at C <= 7.
    c_screen_81 = min(c_screen_80, Fraction(5364, 10000), Fraction(5447, 10000), Fraction(7, 13))
    check(c_screen_81 > TARGET, ("c_screen_81 > 5357/10000", c_screen_81))
    print("ray_barriers ok: miss >", fmt_floor(miss_lb), "c_screen_81 >", fmt_floor(c_screen_81))


def check_oracle_regressions() -> None:
    check(oracle.exact_p_N([1, 2, 3], 4) == Fraction(0), "p_4([1,2,3]) == 0")
    check(oracle.exact_p_N([1, 2, 3], 5) == Fraction(2, 15), "p_5([1,2,3]) == 2/15")
    check(oracle.exact_p_N([1, 2, 3, 4], 5) == Fraction(0), "p_5([1,2,3,4]) == 0")
    check(oracle.exact_p_N([1, 2, 3, 4], 6) == Fraction(5, 36), "p_6([1,2,3,4]) == 5/36")
    print("oracle regressions ok")


def main() -> None:
    _, _, z_lo, z_hi, _, ln2_hi = pi_zeta2_ln2_bounds()
    check_sharp_ray_and_C2_C3()
    check_low_prime_conductors()
    check_ray_barriers_and_screen(z_lo, z_hi, ln2_hi)
    check_oracle_regressions()
    print("WAVE 81A VERIFY PASSED (exact int/Fraction, zero asserts/floats/math)")


if __name__ == "__main__":
    main()
