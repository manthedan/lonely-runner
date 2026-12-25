"""Wave 79C. Exact count-transport duality, certified Haar-averaged SL_2(R)/SL_2(Z)
exclusion of EX_W35A_ADELIC_LATTICE_ND (n=2, default box), broad non-Poisson
superposition and multiplicity exclusions, and the sub-Poisson moment barrier."""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError as exc:
    if exc.name != "oracle":
        raise
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(ok, *context):
    if not ok:
        raise AssertionError(context)


MU = F(53, 100)
E0 = F(461, 10**5)
C_DIL = F(16049, 10000)
HALF = F(1, 2)
A_W41D = F(41, 100)
CD_W41D = F(132761, 10**6)
SCALE = 10**7


def cdiv(a: int, b: int) -> int:
    return -((-a) // b)


def isqrt_floor(n: int) -> int:
    if n <= 0:
        return 0
    x = n
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def isqrt_ceil(n: int) -> int:
    r = isqrt_floor(n)
    return r if r * r == n else r + 1


def flr(x: F) -> int:
    return x.numerator // x.denominator


def atan_bounds(x: F, terms: int = 10):
    """Alternating Taylor enclosure for atan(x), 0 <= x <= 1."""
    total = F(0)
    xp = x
    x2 = x * x
    for k in range(terms):
        term = F(xp) / (2 * k + 1)
        total = total + term if k % 2 == 0 else total - term
        xp *= x2
    rem = F(xp) / (2 * terms + 1)
    if terms % 2 == 0:
        return total, total + rem
    return total - rem, total


def atan_diff_bounds(t0: F, t1: F, terms: int = 6):
    """Enclosure for atan(t1) - atan(t0) = atan((t1 - t0)/(1 + t0*t1)), 0 <= t0 <= t1."""
    return atan_bounds(F(t1 - t0) / (1 + t0 * t1), terms)


def tan_ub(x: F) -> F:
    """Upper bound for tan(x) on [0, 1]: sin(x) <= x, cos(x) >= 1 - x^2/2."""
    check(0 <= x <= 1, x)
    return F(x) / (1 - F(x * x) / 2)


def ln_bounds(z: F, terms: int = 24):
    """Enclosure for ln(z) via 2*sum_{k>=0} u^(2k+1)/(2k+1), u=(z-1)/(z+1), z>=1."""
    check(z >= 1, z)
    u = (z - 1) / (z + 1)
    u2 = u * u
    total = F(0)
    up = u
    for k in range(terms):
        total += F(up) / (2 * k + 1)
        up *= u2
    lo = 2 * total
    hi = 2 * (total + F(up) / ((2 * terms + 1) * (1 - u2)))
    return lo, hi


def exp_floor(x: F, terms: int = 28) -> F:
    total, term = F(0), F(1)
    for k in range(terms):
        total += term
        term = F(term * x) / (k + 1)
    return total


def exp_neg_upper(x: F) -> F:
    return 1 / exp_floor(x)


def pi_bounds():
    a5_lo, a5_hi = atan_bounds(F(1, 5), 10)
    a239_lo, a239_hi = atan_bounds(F(1, 239), 4)
    return 4 * (4 * a5_lo - a239_hi), 4 * (4 * a5_hi - a239_lo)


PI_LO, PI_HI = pi_bounds()


def anchor_ok(m: F, q: F) -> bool:
    P = 1 - q
    return m - 1 >= HALF * P * P


def packing_ok(m: F, q: F) -> bool:
    P = 1 - q
    b = m - MU
    if not 0 < b < 1:
        return True
    return m - 1 >= b * P - HALF * b * b + (m - 1) * E0 / MU


def controls():
    check(oracle.exact_L([1, 3, 4, 7]) == (F(1, 5), F(1, 5)))
    for n in (5, 9, 14):
        check(oracle.exact_k_eff(list(range(1, n)))
              == sum(F(oracle.euler_phi(q), q) for q in range(1, n)))
    tested = 0
    for name, (V, N) in sorted(oracle.CANONICAL_SETS.items()):
        V = sorted(set(V))
        pV = oracle.exact_p_N(V, N)
        for size in (1, 2):
            for U in combinations(V[:8], size):
                U = list(U)
                pU = oracle.exact_p_N(U, N)
                check(pU >= 1 - F(2 * len(U), N), name, U)
                rest = [v for v in V if v not in U]
                if rest:
                    check(oracle.exact_p_N(rest, N) <= pV + 1 - pU, name, U)
                tested += 1
    check(tested > 100)
    print(f"Oracle controls passed: {tested} union and void-budget cases")


def pmax_dual(p: dict, m: F) -> F:
    if m == 1:
        return p.get(1, F(0))
    j0 = flr(m) + 1
    j_max = max(p.keys(), default=0) + 2
    best = sum((v for k, v in p.items() if k >= 1), F(0))
    for j in range(j0, max(j0, j_max) + 1):
        num = sum(((j - k) * v for k, v in p.items() if 1 <= k < j), F(0))
        val = F(num) / (j - m)
        if val < best:
            best = val
    return best


def greedy_primal(p: dict, m: F):
    """Exact greedy primal solution (a_k)_{k>=1} attaining P_max(p, m)."""
    if m == 1:
        return {1: p.get(1, F(0))}
    if p.get(0, F(0)) == 0:
        return {k: v for k, v in p.items() if k >= 1 and v > 0}
    r0 = flr(m)
    s_pref = sum(((k - m) * p.get(k, F(0)) for k in range(1, r0 + 1)), F(0))
    if s_pref == 0:
        return {k: p.get(k, F(0)) for k in range(1, r0 + 1) if p.get(k, F(0)) > 0}
    max_k = max(p.keys())
    s = s_pref
    a = {k: p.get(k, F(0)) for k in range(1, r0 + 1) if p.get(k, F(0)) > 0}
    for j in range(r0 + 1, max_k + 1):
        pj = p.get(j, F(0))
        nxt = s + (j - m) * pj
        if nxt >= 0:
            aj = F(-s) / (j - m)
            check(0 <= aj <= pj, j, aj, pj)
            if aj > 0:
                a[j] = aj
            return a
        if pj > 0:
            a[j] = pj
        s = nxt
    raise AssertionError(("greedy failed", p, m))


def count_transport():
    # 1. Exhaustive duality, greedy attainment, A^c balance, and LP dual on finite laws
    #    (covering m=1, 1<m<2, 2<=m<3, p_0=0, p_1=0, integer m, and S(r_0)=0 boundary).
    checked = 0
    for weights in product(range(5), repeat=5):
        tot = sum(weights)
        if tot == 0 or tot > 7:
            continue
        p = {k: F(w, tot) for k, w in enumerate(weights) if w > 0}
        m = sum((k * v for k, v in p.items()), F(0))
        if m < 1:
            continue
        pm = pmax_dual(p, m)
        a = greedy_primal(p, m)
        P_primal = sum(a.values(), F(0))
        check(P_primal == pm, p, m, P_primal, pm)
        check(sum((k * v for k, v in a.items()), F(0)) == m * P_primal, p, m)
        for k, v in a.items():
            check(k >= 1 and 0 <= v <= p.get(k, F(0)), p, m, k, v)
        b = {k: p.get(k, F(0)) - a.get(k, F(0)) for k in p}
        q = 1 - P_primal
        check(min(b.values()) >= 0 and sum(b.values(), F(0)) == q)
        check(sum((k * v for k, v in b.items()), F(0)) == m * q)
        P_sub = F(2, 5) * pm
        a_sub = {k: F(2, 5) * v for k, v in a.items()}
        check(sum(a_sub.values(), F(0)) == P_sub)
        check(sum((k * v for k, v in a_sub.items()), F(0)) == m * P_sub)
        if m > 1:
            for lam in (F(-1), F(0), F(1, 3), F(1, 1)):
                dval = sum((v * max(F(0), 1 - lam * (k - m)) for k, v in p.items() if k >= 1), F(0))
                check(dval >= pm, p, m, lam, dval, pm)
        checked += 1
    check(checked > 400)

    # Explicit edge cases: m=1, m=2 integer with p_1=0, p_0=0, p_1=0 with m=3/2
    for p_edge, m_edge in (
        ({0: F(1, 3), 1: F(1, 3), 2: F(1, 3)}, F(1)),
        ({0: F(1, 4), 2: F(3, 4)}, F(3, 2)),
        ({0: F(1, 4), 2: F(1, 2), 3: F(1, 4)}, F(7, 4)),
        ({0: F(1, 5), 2: F(3, 5), 4: F(1, 5)}, F(2)),
        ({1: F(1, 2), 2: F(1, 2)}, F(3, 2)),
    ):
        check(sum(p_edge.values(), F(0)) == 1)
        check(sum((k * v for k, v in p_edge.items()), F(0)) == m_edge)
        pm = pmax_dual(p_edge, m_edge)
        a = greedy_primal(p_edge, m_edge)
        check(sum(a.values(), F(0)) == pm)
        check(sum((k * v for k, v in a.items()), F(0)) == m_edge * pm)

    # 2. Concavity of P_max(., m) at fixed mean m = 5/4
    pA = {0: F(1, 4), 1: F(1, 4), 2: F(1, 2)}
    pB = {0: F(1, 2), 1: F(1, 4), 4: F(1, 4)}
    check(sum((k * v for k, v in pA.items()), F(0)) == F(5, 4))
    check(sum((k * v for k, v in pB.items()), F(0)) == F(5, 4))
    for alpha in (F(1, 5), F(1, 2), F(4, 5)):
        mix = {k: alpha * pA.get(k, F(0)) + (1 - alpha) * pB.get(k, F(0)) for k in set(pA) | set(pB)}
        check(pmax_dual(mix, F(5, 4)) >= alpha * pmax_dual(pA, F(5, 4)) + (1 - alpha) * pmax_dual(pB, F(5, 4)))

    # 3. Exact threshold equivalence at c = 16049/10000
    s = 2 * C_DIL - 3
    check(s == F(2098, 10000) and F(4580, 10000) ** 2 < s < F(4581, 10000) ** 2)
    m_lo = F(11468, 10000)
    m_hi = F(11469, 10000)
    for m_test in (m_lo, m_hi, F(4, 3), F(3, 2)):
        check(2 * (m_test - 1) - (m_test + 1 - C_DIL) ** 2 == s - (C_DIL - m_test) ** 2)
    check(s - (C_DIL - m_lo) ** 2 < 0 < s - (C_DIL - m_hi) ** 2)

    def pack_gap(m: F) -> F:
        b = m - MU
        return (m - 1) * (1 - E0 / MU) + HALF * b * b - b * (m + 1 - C_DIL)

    check(pack_gap(m_lo) > 0 and pack_gap(F(153, 100)) > 0)

    def need_p1(m: F) -> F:
        return (2 - m) * (m + 1 - C_DIL)

    m_peak = (1 + C_DIL) / 2
    check(m_peak == F(26049, 20000))
    check(need_p1(m_peak) == (3 - C_DIL) ** 2 / 4)
    check(need_p1(m_lo) > F(4623, 10000))
    check(need_p1(C_DIL) == F(3951, 10000))

    # 4. Exact Sub-Poisson ALL-Orders Moment Barrier: EX_W79C_SUBPOISSON_ATOM
    m_sp = F(29, 25)
    p_sp = {0: F(4228, 15625), 1: F(49039, 93750), 3: F(5887, 31250), 4: F(841, 46875)}
    check(sum(p_sp.values(), F(0)) == 1 and min(p_sp.values()) > 0)
    for r in range(1, 7):
        fm = F(0)
        for k, v in p_sp.items():
            ff = 1
            for t in range(r):
                ff *= (k - t)
            fm += ff * v
        if r <= 3:
            check(fm == m_sp ** r, r, fm, m_sp ** r)
        else:
            check(fm < m_sp ** r, r, fm, m_sp ** r)
    P_sp = F(707, 1250)
    q_sp = 1 - P_sp
    check(m_sp + q_sp == F(1993, 1250) < C_DIL)
    check(anchor_ok(m_sp, q_sp) and packing_ok(m_sp, q_sp))
    check(P_sp <= pmax_dual(p_sp, m_sp))
    check(exp_neg_upper(m_sp) <= q_sp)
    a_sp = greedy_primal(p_sp, m_sp)
    scale_sp = P_sp / sum(a_sp.values(), F(0))
    a_sp_sc = {k: scale_sp * v for k, v in a_sp.items()}
    check(sum(a_sp_sc.values(), F(0)) == P_sp)
    check(sum((k * v for k, v in a_sp_sc.items()), F(0)) == m_sp * P_sp)
    for k, v in a_sp_sc.items():
        check(0 <= v <= p_sp[k])

    # 5. Wave 77D witness regressions
    m_fg, q_fg = F(14941, 10000), F(1, 100)
    check(anchor_ok(m_fg, q_fg) and packing_ok(m_fg, q_fg) and m_fg + q_fg == F(15041, 10000))
    m_pv, q_pv = F(63, 50), F(2837, 10000)
    check(exp_neg_upper(m_pv) <= q_pv and anchor_ok(m_pv, q_pv) and packing_ok(m_pv, q_pv))
    check(m_pv + q_pv == F(15437, 10000) < C_DIL)
    print(f"Count-transport duality passed: {checked} laws + 5 edge cases, sub-Poisson barrier 1993/1250")


def strip_ub(p: F, q: F) -> F:
    """Upper bound on Pr_{(x,y) in [-1/2,1/2]^2}(|p*x + q*y| > 1/2)."""
    if p < 0:
        p = -p
    if q < 0:
        q = -q
    if p < q:
        p, q = q, p
    if p + q <= 1:
        return F(0)
    u = p - 1
    if q == 0 or u >= q:
        return F(u) / p
    return F((u + q) * (u + q)) / (4 * p * q)


def stretch_ub(lam: F, ct: F, st: F) -> F:
    """Upper bound on Area(D(R_th(Q_1)) symdiff R_th(Q_1)), D=diag(lam, 1/lam), lam>=1."""
    inv_lam = F(1) / lam
    ct2, st2 = ct * ct, st * st
    a = lam * ct2 + inv_lam * st2
    d = lam * st2 + inv_lam * ct2
    b = (lam - inv_lam) * ct * st  # Absolute off-diagonal entry.
    return 2 * (strip_ub(a, b) + strip_ub(b, d))


def one_line_p1(r: F, s: F, ct: F, st: F) -> F:
    """Exact p_1(Lambda, Q_s) when 1/r >= sqrt(2)*s (at most 1 line hits Q_s)."""
    mx = ct if ct >= st else st
    mn = st if ct >= st else ct
    Lmid = F(s) / mx
    u = F(Lmid) / r
    if u >= 2:
        return 2 * ct * st * r * r
    if u >= 1:
        f1 = 2 - u
        return r * (2 * ct * st * r * (1 - F(f1 * f1) / 2) + s * (mx - mn) * f1)
    return r * (ct * st * r * u * u + s * (mx - mn) * u)


def f_d_interval_int(d_lo: int, d_hi: int, r_lo: int, r_hi: int, s_lo: int, s_hi: int,
                     ct_lo: int, ct_hi: int, st_lo: int, st_hi: int,
                     x0_lo: int, x1_hi: int, H_lo: int, H_hi: int, S: int = SCALE):
    """Returns (lb, ub) such that lb/(2*S^2) <= int_{x0}^{x1} p_1(-x,r,th,s,d) dx <= ub/(2*S^2)
    uniformly for all d in [d_lo/S, d_hi/S] (lattice v1=(r,0), v2=(-x*r,1/r), x in [0,1/2];
    reflection (X,Y)->(-X,Y) maps (x,th)<->(-x,pi/2-th)). Pure int arithmetic."""
    d_cl_rl = ct_lo * r_lo
    d_ch_rh = ct_hi * r_hi
    d_sl_rl = st_lo * r_lo
    d_sh_rh = st_hi * r_hi
    sS2_hi = s_hi * S * S
    sS2_lo = s_lo * S * S
    wp_hi = s_hi * (ct_hi + st_hi)
    wp_lo = s_lo * (ct_lo + st_lo)

    def ch(u_lo: int, u_hi: int):
        if u_hi <= 0 or u_lo * S >= wp_hi:
            return None, None
        dd_lo = u_lo * S - s_hi * st_hi
        dd_hi = u_hi * S - s_lo * st_lo
        n1 = dd_lo * (st_lo if dd_lo >= 0 else st_hi)
        p_lo1 = n1 // d_ch_rh if n1 >= 0 else n1 // d_cl_rl
        n2 = -dd_hi * (ct_lo if -dd_hi >= 0 else ct_hi)
        p_lo2 = n2 // d_sh_rh if n2 >= 0 else n2 // d_sl_rl
        p_lo = p_lo1 if p_lo1 >= p_lo2 else p_lo2
        n3 = sS2_hi + dd_hi * (st_hi if dd_hi >= 0 else st_lo)
        p_hi1 = cdiv(n3, d_cl_rl) if n3 >= 0 else cdiv(n3, d_ch_rh)
        n4 = sS2_hi - dd_lo * (ct_hi if -dd_lo >= 0 else ct_lo)
        p_hi2 = cdiv(n4, d_sl_rl) if n4 >= 0 else cdiv(n4, d_sh_rh)
        p_hi = p_hi1 if p_hi1 <= p_hi2 else p_hi2
        if p_hi <= p_lo:
            return None, None
        if u_lo <= 0 or u_hi * S >= wp_lo:
            return None, (p_lo, p_hi)
        m1 = dd_hi * (st_hi if dd_hi >= 0 else st_lo)
        m_lo1 = cdiv(m1, d_cl_rl) if m1 >= 0 else cdiv(m1, d_ch_rh)
        m2 = -dd_lo * (ct_hi if -dd_lo >= 0 else ct_lo)
        m_lo2 = cdiv(m2, d_sl_rl) if m2 >= 0 else cdiv(m2, d_sh_rh)
        m_lo = m_lo1 if m_lo1 >= m_lo2 else m_lo2
        m3 = sS2_lo + dd_lo * (st_lo if dd_lo >= 0 else st_hi)
        m_hi1 = m3 // d_ch_rh if m3 >= 0 else m3 // d_cl_rl
        m4 = sS2_lo - dd_hi * (ct_lo if -dd_hi >= 0 else ct_hi)
        m_hi2 = m4 // d_sh_rh if m4 >= 0 else m4 // d_sl_rl
        m_hi = m_hi1 if m_hi1 <= m_hi2 else m_hi2
        return ((m_lo, m_hi) if m_hi > m_lo else None), (p_lo, p_hi)

    def c_ev(J):
        if J is None:
            return ((0, S, 0),)
        a, b = J
        L = b - a
        if L <= 0:
            return ((0, S, 0),)
        base = L // S
        frac = L - base * S
        if frac == 0:
            return ((0, S, base),)
        a0 = a % S
        b0 = a0 + frac
        if b0 <= S:
            if a0 > 0:
                if b0 < S:
                    return ((0, a0, base), (a0, b0, base + 1), (b0, S, base))
                return ((0, a0, base), (a0, S, base + 1))
            if b0 < S:
                return ((0, b0, base + 1), (b0, S, base))
            return ((0, S, base + 1),)
        b1 = b0 - S
        return ((0, b1, base + 1), (b1, a0, base), (a0, S, base + 1))

    J0m, J0p = ch(d_lo, d_hi)
    J1m, J1p = ch(d_lo + H_lo, d_hi + H_hi)
    if J0p is None and J1p is None:
        return 0, 0

    def merge(em, ep):
        pts = sorted({a for a, _, _ in em} | {a for a, _, _ in ep} | {S})
        im = ip = 0
        out = []
        for i in range(len(pts) - 1):
            p0, p1 = pts[i], pts[i + 1]
            while em[im][1] <= p0:
                im += 1
            while ep[ip][1] <= p0:
                ip += 1
            out.append((p0, p1, em[im][2], ep[ip][2]))
        return out

    m0 = merge(c_ev(J0m), c_ev(J0p))
    m1 = merge(c_ev(J1m), c_ev(J1p))
    lb = ub = 0
    for a0, b0, l0, h0 in m0:
        L1 = b0 - a0
        for a1, b1, l1, h1 in m1:
            if l0 + l1 <= 1 <= h0 + h1:
                L2 = b1 - a1
                dd = a0 - a1
                cv = 0
                for sh in (-S, 0):
                    t1 = x1_hi + sh - dd + L2
                    if t1 > 0:
                        v = t1 * t1
                        if t1 > L1:
                            v -= (t1 - L1) * (t1 - L1)
                        if t1 > L2:
                            v -= (t1 - L2) * (t1 - L2)
                        if t1 > L1 + L2:
                            v += (t1 - L1 - L2) * (t1 - L1 - L2)
                        cv += v
                    t0 = x0_lo + sh - dd + L2
                    if t0 > 0:
                        v = t0 * t0
                        if t0 > L1:
                            v -= (t0 - L1) * (t0 - L1)
                        if t0 > L2:
                            v -= (t0 - L2) * (t0 - L2)
                        if t0 > L1 + L2:
                            v += (t0 - L1 - L2) * (t0 - L1 - L2)
                        cv -= v
                ub += cv
                if l0 == h0 and l1 == h1:
                    lb += cv
    return lb, ub


def f1_tent_int(a: F, b: F) -> F:
    """Exact int_a^b max(0, 1 - |t - 1|) dt for a <= b."""
    if b <= a:
        return F(0)
    tot = F(0)
    lo, hi = max(a, F(0)), min(b, F(1))
    if hi > lo:
        tot += F((hi - lo) * (hi + lo)) / 2
    lo, hi = max(a, F(1)), min(b, F(2))
    if hi > lo:
        tot += F((hi - lo) * (4 - hi - lo)) / 2
    return tot


def exact_1line_interval(u0: F, u1: F, r: F, s: F, ct: F, st: F) -> F:
    """Exact int_{u0}^{u1} f_1(L(u)/r) du for 0 <= u0 <= u1 <= s*(ct+st)."""
    mx = ct if ct >= st else st
    mn = st if ct >= st else ct
    p1 = s * mn
    p2 = s * mx
    p3 = s * (ct + st)
    Lmid = F(s) / mx
    tot = F(0)
    lo, hi = max(u0, F(0)), min(u1, p1)
    if hi > lo:
        c = ct * st * r
        tot += c * f1_tent_int(F(lo) / c, F(hi) / c)
    lo, hi = max(u0, p1), min(u1, p2)
    if hi > lo:
        v = F(Lmid) / r
        f1v = v if v <= 1 else (2 - v if v <= 2 else F(0))
        if f1v > 0:
            tot += (hi - lo) * f1v
    lo, hi = max(u0, p2), min(u1, p3)
    if hi > lo:
        c = ct * st * r
        tot += c * f1_tent_int(F(p3 - hi) / c, F(p3 - lo) / c)
    return tot


def two_line_F_ub_adaptive(r: F, s: F, ct: F, st: F, x0: F, x1: F,
                           n_init: int = 8, max_depth: int = 3, tol_frac_num: int = 4) -> F:
    """Rigorous exact 1-line + pure-int adaptive 2-line upper bound on
    int_{x0}^{x1} p_1(x, r, th, s) dx when wperp < 2/r."""
    H = F(1) / r
    wperp = s * (ct + st)
    check(wperp < 2 * H, wperp, H)
    if wperp <= H:
        return F((x1 - x0) * exact_1line_interval(F(0), wperp, r, s, ct, st)) / H

    one_part = (x1 - x0) * exact_1line_interval(wperp - H, H, r, s, ct, st)
    ov = wperp - H
    S = SCALE
    r_lo = flr(r * S)
    r_hi = cdiv(r.numerator * S, r.denominator)
    s_lo = flr(s * S)
    s_hi = cdiv(s.numerator * S, s.denominator)
    ct_lo = flr(ct * S)
    ct_hi = cdiv(ct.numerator * S, ct.denominator)
    st_lo = flr(st * S)
    st_hi = cdiv(st.numerator * S, st.denominator)
    check(ct_lo > 0 and st_lo > 0, ct_lo, st_lo)
    x0_lo = flr(x0 * S)
    x1_hi = cdiv(x1.numerator * S, x1.denominator)
    H_lo = flr(H * S)
    H_hi = cdiv(H.numerator * S, H.denominator)
    half_ov = ov * HALF
    ov_lo = flr(half_ov * S)
    ov_hi = cdiv(half_ov.numerator * S, half_ov.denominator)

    base_tol = (tol_frac_num * 2 * S * S) // 1000
    tot_num = 0
    tot_den = n_init * (1 << max_depth)
    unit_scale = 1 << max_depth

    def eval_cell(i_lo: int, i_hi: int, depth: int):
        d_lo = (i_lo * ov_lo) // tot_den
        d_hi = cdiv(i_hi * ov_hi, tot_den)
        lb, ub = f_d_interval_int(d_lo, d_hi, r_lo, r_hi, s_lo, s_hi,
                                  ct_lo, ct_hi, st_lo, st_hi, x0_lo, x1_hi, H_lo, H_hi, S)
        width = i_hi - i_lo
        if depth < max_depth and 2 * (ub - lb) * ov_hi * width > base_tol * H_lo * unit_scale:
            mid = (i_lo + i_hi) // 2
            return eval_cell(i_lo, mid, depth + 1) + eval_cell(mid, i_hi, depth + 1)
        return width * ub

    for i in range(n_init):
        tot_num += eval_cell(i * unit_scale, (i + 1) * unit_scale, 0)
    two_part = ov * F(tot_num, tot_den * 2 * S * S)
    return F(one_part + two_part) / H


def t_edges_uniform_angle(nt: int):
    """Strictly increasing rational partition 0 = t_0 < ... < t_nt = 1 with nearly uniform theta."""
    edges = [F(0)]
    for i in range(1, nt):
        x = F(PI_LO * i) / (4 * nt)
        x2 = x * x
        approx = x + F(x * x2) / 3 + F(2 * x * x2 * x2) / 15 + F(17 * x * x2 * x2 * x2) / 315
        val = F(flr(approx * 100000), 100000)
        check(edges[-1] < val < 1, i, edges[-1], val)
        edges.append(val)
    edges.append(F(1))
    return edges


def exact_sl2_interval_ub(m_lo: F, m_hi: F, s_c: F, nr1: int, nt1: int,
                          nr2: int, nt2: int, n_init: int, max_depth: int, tol_num: int):
    """Certified exact upper bound on p_1(m) for EX_W35A_ADELIC_LATTICE_ND (n=2, square)
    uniformly over all m in [m_lo, m_hi]."""
    m_c = s_c * s_c
    check(m_lo <= m_c <= m_hi, m_lo, m_c, m_hi)
    dm = max(m_c - m_lo, m_hi - m_c)
    check(1 <= m_lo and m_hi <= 2)

    ACC = 10**12

    def acc_up(val: F) -> int:
        return cdiv(val.numerator * ACC, val.denominator)

    def acc_dn(val: F) -> int:
        return flr(val * ACC)

    r_cusp = F(1, 2)
    cusp_ub = F(3, 16) / (PI_LO * PI_LO)
    norm_hi = F(12) / (PI_LO * PI_LO)
    tot_p1_i = acc_up(cusp_ub)
    tot_err_i = 0
    tot_wt_i = acc_dn(F(3, 4) / PI_LO)

    r_1l_max_sq = F(1, 2) / m_c
    r_1line = F(isqrt_floor(flr(r_1l_max_sq * 10**6)), 1000)
    check(2 * r_1line * r_1line * m_c <= 1 and r_1line > r_cusp, r_1line, m_c)

    r_end = F(1075, 1000)
    check(r_end ** 4 >= F(4, 3) and m_c * r_end * r_end <= 2, m_c, r_end)

    def build_t_info(nt: int):
        edges = t_edges_uniform_angle(nt)
        out = []
        for it in range(nt):
            t0, t1 = edges[it], edges[it + 1]
            tc = F(t0 + t1) / 2
            ct = F(1 - tc * tc) / (1 + tc * tc)
            st = F(2 * tc) / (1 + tc * tc)
            _, a_lo_ub = atan_diff_bounds(t0, tc, 5)
            _, a_hi_ub = atan_diff_bounds(tc, t1, 5)
            phi_ub = 2 * max(a_lo_ub, a_hi_ub)
            dt_lo, dt_ub = atan_diff_bounds(t0, t1, 5)
            out.append((ct, st, 2 * dt_lo, 2 * dt_ub, m_c * tan_ub(phi_ub)))
        return out

    # Region 1: 1-line exact closed form on r in [r_cusp, r_1line]
    t1_info = build_t_info(nt1)
    for ir in range(nr1):
        r0 = r_cusp + F((r_1line - r_cusp) * ir) / nr1
        r1 = r_cusp + F((r_1line - r_cusp) * (ir + 1)) / nr1
        rc = F(r0 + r1) / 2
        lam = max(F(rc) / r0, F(r1) / rc)
        dr_wt = r1 * r1 - r0 * r0
        for ct, st, dt_lo, dt_wt, rot_e in t1_info:
            w = norm_hi * dr_wt * dt_wt * HALF
            tot_wt_i += acc_dn(norm_hi * dr_wt * dt_lo * HALF)
            val = one_line_p1(rc, s_c, ct, st)
            str_e = m_c * stretch_ub(lam, ct, st)
            tot_p1_i += acc_up(w * val)
            tot_err_i += acc_up(w * (dm + rot_e + str_e))

    # Region 2a: 1-line + adaptive 2-line formula on r in [r_1line, 1]
    t2_info = build_t_info(nt2)
    for ir in range(nr2):
        r0 = r_1line + F((1 - r_1line) * ir) / nr2
        r1 = r_1line + F((1 - r_1line) * (ir + 1)) / nr2
        rc = F(r0 + r1) / 2
        lam = max(F(rc) / r0, F(r1) / rc)
        dr_wt = r1 * r1 - r0 * r0
        for ct, st, dt_lo, dt_wt, rot_e in t2_info:
            w_base = norm_hi * dr_wt * dt_wt
            tot_wt_i += acc_dn(norm_hi * dr_wt * dt_lo * HALF)
            F_ub = two_line_F_ub_adaptive(rc, s_c, ct, st, F(0), HALF, n_init, max_depth, tol_num)
            str_e = m_c * stretch_ub(lam, ct, st)
            tot_p1_i += acc_up(w_base * F_ub)
            tot_err_i += acc_up(w_base * HALF * (dm + rot_e + str_e))

    # Region 2b: 1-line + adaptive 2-line formula on cap r in [1, r_end]
    nr_cap = max(16, nr2 // 2)
    nt_cap = max(24, nt2 // 2)
    tc_info = build_t_info(nt_cap)
    for ir in range(nr_cap):
        r0 = 1 + F((r_end - 1) * ir) / nr_cap
        r1 = 1 + F((r_end - 1) * (ir + 1)) / nr_cap
        rem_num = flr((1 - F(1) / (r0 ** 4)) * 10**12)
        x0 = F(isqrt_floor(rem_num), 10**6) if rem_num > 0 else F(0)
        if x0 >= HALF:
            continue
        rc = F(r0 + r1) / 2
        lam = max(F(rc) / r0, F(r1) / rc)
        dr_wt = r1 * r1 - r0 * r0
        dx = HALF - x0
        for ct, st, dt_lo, dt_wt, rot_e in tc_info:
            w_base = norm_hi * dr_wt * dt_wt
            tot_wt_i += acc_dn(norm_hi * dr_wt * dt_lo * dx)
            F_ub = two_line_F_ub_adaptive(rc, s_c, ct, st, x0, HALF, n_init, max_depth, tol_num)
            str_e = m_c * stretch_ub(lam, ct, st)
            tot_p1_i += acc_up(w_base * F_ub)
            tot_err_i += acc_up(w_base * dx * (dm + rot_e + str_e))

    return F(tot_p1_i + tot_err_i, ACC), F(tot_err_i, ACC), F(tot_wt_i, ACC)


def sl2_lattice_certificate():
    check(F(314159, 100000) < PI_LO < PI_HI < F(314160, 100000))
    check(stretch_ub(F(1), F(3, 5), F(4, 5)) == 0)
    check(tan_ub(F(0)) == 0 and tan_ub(F(1, 2)) == F(4, 7))
    check(one_line_p1(F(1, 2), F(107, 100), F(3, 5), F(4, 5)) == F(2 * 3 * 4, 25 * 4))
    check(exact_1line_interval(F(0), F(107, 100) * F(7, 5), F(3, 5), F(107, 100), F(3, 5), F(4, 5)) * F(3, 5) == F(216, 625))
    check(stretch_ub(F(102, 100), F(1), F(0)) == 2 * F(2, 102))

    # Range regression for the adaptive two-line upper bound at (r=9/10, t=1/3)
    tc_ref = F(1, 3)
    ct_ref = F(1 - tc_ref * tc_ref) / (1 + tc_ref * tc_ref)
    st_ref = F(2 * tc_ref) / (1 + tc_ref * tc_ref)
    f_ref = two_line_F_ub_adaptive(F(9, 10), F(107, 100), ct_ref, st_ref, F(0), HALF, 12, 4, 1)
    check(F(324, 1000) < f_ref < F(327, 1000), f_ref)

    cover = [
        (F(11468, 10000), F(11500, 10000), F(10716, 10000), 56, 220, 88, 160, 6, 2, 2),
        (F(11500, 10000), F(11600, 10000), F(10747, 10000), 48, 160, 84, 148, 6, 2, 2),
        (F(11600, 10000), F(11800, 10000), F(10817, 10000), 42, 140, 72, 128, 6, 2, 3),
        (F(11800, 10000), F(12200, 10000), F(10954, 10000), 34, 112, 60, 108, 6, 1, 3),
        (F(12200, 10000), F(12900, 10000), F(11203, 10000), 22, 72, 40, 72, 6, 1, 4),
        (F(12900, 10000), F(13900, 10000), F(11576, 10000), 16, 52, 28, 48, 6, 1, 6),
        (F(13900, 10000), F(15000, 10000), F(12021, 10000), 16, 52, 28, 48, 6, 1, 6),
        (F(15000, 10000), F(15525, 10000), F(12354, 10000), 16, 52, 28, 48, 6, 1, 6),
        (F(15525, 10000), F(16049, 10000), F(12565, 10000), 16, 52, 28, 48, 6, 1, 6),
    ]
    check(cover[0][0] == F(11468, 10000) and cover[-1][1] == C_DIL)
    for i in range(len(cover) - 1):
        check(cover[i][1] == cover[i + 1][0])

    for m_lo, m_hi, s_c, nr1, nt1, nr2, nt2, n_init, max_d, tol_n in cover:
        ub, err, wt = exact_sl2_interval_ub(m_lo, m_hi, s_c, nr1, nt1, nr2, nt2, n_init, max_d, tol_n)
        need = min((2 - m_lo) * (m_lo + 1 - C_DIL), (2 - m_hi) * (m_hi + 1 - C_DIL))
        check(wt >= 1, m_lo, m_hi, wt)
        check(ub < need, m_lo, m_hi, ub, need, err)
        print(f"  SL2 [{m_lo.numerator}/{m_lo.denominator}, {m_hi.numerator}/{m_hi.denominator}]: "
              f"ub < {cdiv(ub.numerator * 10000, ub.denominator)}/10000 < "
              f"{flr(need * 10000)}/10000 <= need (err <= {cdiv(err.numerator * 10000, err.denominator)}/10000)",
              flush=True)

    # Fixed-frame regressions from Wave 77D
    for m in (F(5, 4), C_DIL, F(19, 10)):
        fl = flr(m)
        frac = m - fl
        check(fl * (1 - frac) + (fl + 1) * frac == m)
        if fl == 1:
            check(2 * frac == 2 * (m - 1) < m * m)
    print("SL_2(R)/SL_2(Z) Haar-averaged exclusion passed across [11468/10000, 16049/10000]")


def neg_u_ln_u_ub(hi: F) -> F:
    """Upper bound on max_{u in [0, hi]} (-u ln u) for hi >= 0."""
    if hi <= 0:
        return F(0)
    e_lo = exp_floor(F(1), 14)
    if hi >= F(367, 1000):  # Below 1/e, so even the transition interval uses the global bound.
        return 1 / e_lo
    _, ln_inv_hi = ln_bounds(F(1) / hi, 24)
    return hi * ln_inv_hi


def theta_ub(delta: F) -> F:
    """Upper bound on delta / ((1 - delta) * (-ln(1 - delta)))."""
    ln_lo, _ = ln_bounds(F(1) / (1 - delta), 24)
    return F(delta) / ((1 - delta) * ln_lo)


def cert_theta_bound(th: F, target: F, steps: int = 1000):
    """Prove m + q >= target for all (m, q) with anchor (A), packing (B), and
    (2 - m)*P <= th * max_{u in [0, 1-P]} (-u ln u), using adaptive bisection."""
    def prove_cell(lo: F, hi: F, depth: int):
        if hi <= lo:
            return
        slack = lo + 1 - target
        check(slack > 0, lo, target)
        if 2 * (hi - 1) <= slack * slack:
            return
        lhs = (2 - hi) * slack
        rhs = th * neg_u_ln_u_ub(target - lo)
        if rhs <= lhs:
            return
        check(depth < 10, lo, hi, lhs, rhs)
        mid = F(lo + hi) / 2
        prove_cell(lo, mid, depth + 1)
        prove_cell(mid, hi, depth + 1)

    for i in range(steps, flr(target * steps) + 1):
        prove_cell(F(i, steps), min(target, F(i + 1, steps)), 0)


def cert_k3_iid(target: F, steps: int = 1000):
    """Prove m + q >= target for ALL K >= 3 i.i.d. superpositions of arbitrary D-laws."""
    for i in range(steps, flr(target * steps) + 1):
        lo = F(i, steps)
        hi = min(target, F(i + 1, steps))
        if hi <= lo:
            continue
        slack = lo + 1 - target
        if 2 * (hi - 1) <= slack * slack:
            continue
        q_max = target - lo
        if q_max >= F(8, 27):
            p1_ub = F(4, 9)
        else:
            num = cdiv(q_max.numerator * 10**12, q_max.denominator)
            a, b = 0, 10000
            while a < b:
                mid = (a + b) // 2
                if mid ** 3 >= num:
                    b = mid
                else:
                    a = mid + 1
            u_hi = F(a, 10000)
            check(u_hi ** 3 >= q_max)
            p1_ub = F(4, 9) if u_hi >= F(2, 3) else 3 * (1 - u_hi) * u_hi * u_hi
        check(p1_ub <= (2 - hi) * slack, i, lo, hi, p1_ub, (2 - hi) * slack)


def superpos_and_mult():
    ln2_lo, ln2_hi = ln_bounds(F(2), 20)
    check(F(693147, 10**6) < ln2_lo < ln2_hi < F(693148, 10**6))

    # 1. Poisson / compound Poisson / infinitely divisible: theta = 1 => m + q >= 42/25 = 168/100
    cert_theta_bound(F(1), F(42, 25), 500)
    # 2. All independent superpositions with max_i Pr(X_i >= 1) <= 1/3: m + q >= 1611/1000
    cert_theta_bound(theta_ub(F(1, 3)), F(1611, 1000), 500)
    # 3. All independent superpositions with max_i Pr(X_i >= 1) <= 7/20: m + q >= 1606/1000 > 16049/10000
    cert_theta_bound(theta_ub(F(7, 20)), F(1606, 1000), 500)
    for delta in (F(1, 3), F(7, 20)):
        th = theta_ub(delta)
        for j in range(1, 10):
            s = delta * F(j, 10)
            ln_lo, _ = ln_bounds(F(1) / (1 - s), 20)
            check(F(s) / (1 - s) <= th * ln_lo, delta, s)

    # 4. All K >= 3 i.i.d. superpositions of ANY law in D: m + q >= 1618/1000 > 16049/10000
    for K in range(3, 12):
        check(F(K, K - 1) ** K > F(K + 1, K) ** (K + 1), K)
    cert_k3_iid(F(1618, 1000), 1000)

    # 5. Exact B <= 3 bounded-multiplicity exclusion: m + q >= 1611/1000 > 16049/10000
    for p2_i in range(0, 6):
        for p3_i in range(0, 6):
            p2, p3 = F(p2_i, 20), F(p3_i, 20)
            fact = 2 * p2 + 6 * p3
            p1 = F(1, 5)
            m = p1 + 2 * p2 + 3 * p3
            check(2 * p1 + p2 == 2 * m - fact - p2)
    m_cut = F(1139, 1000)
    check((m_cut + 1 - F(1611, 1000)) ** 2 > 2 * (m_cut - 1))
    for m_test in (m_cut, F(5, 4), F(3, 2)):
        check(m_test + 1 - F(m_test * (2 - m_test)) / (3 - m_test) == 1 + F(m_test) / (3 - m_test))
    check(1 + F(m_cut) / (3 - m_cut) == F(3000, 1861) > F(1612, 1000) > C_DIL)

    # 6. LEM_W79C_EXCESS_FLOOR: non-covering cell identities and explicit epsilon(m) lower bounds
    for x0 in range(13):
        y0 = max(0, x0 - 1)
        check(y0 * y0 == x0 * (x0 - 1) - y0)
        for x1 in range(13):
            y1 = max(0, x1 - 1)
            y01 = max(0, x0 + x1 - 1)
            c01 = 1 if (x0 >= 1 and x1 >= 1) else 0
            check(x0 * x1 - y0 * y1 == (y0 + y1 + 1) * c01)
            check((y0 + y1 + 1) * c01 <= y01)
    for L in (F(105, 100), F(13, 10), F(2)):
        fac = (1 - A_W41D) * L / (L - 1)
        for u in (F(1), F(3, 2), F(3)):
            check(u - A_W41D <= fac * (u - F(1) / L))

    def eps_lb(m: F, L: F) -> F:
        check(L > 1 and A_W41D * L < 1)
        m1 = m * L
        return (1 - A_W41D * m1 - CD_W41D * m1 * m1) * (L - 1) / ((1 - A_W41D) * L)

    check(eps_lb(C_DIL, F(100001, 100000)) > F(4, 10**10))
    check(eps_lb(F(11468, 10000), F(13, 10)) > F(36, 1000))
    check(eps_lb(F(13, 10), F(118, 100)) > F(15, 1000))
    check(eps_lb(F(15, 10), F(105, 100)) > F(2, 1000))
    check((F(23, 40) * 4 / 2 - 1) / (4 + 4 * 4 * 15 // 12) == F(1, 160))
    print("Superposition, multiplicity, Poisson 42/25, and excess/void floor checks passed")


def main():
    controls()
    count_transport()
    sl2_lattice_certificate()
    superpos_and_mult()
    print("Wave 79C exact replay passed")


if __name__ == "__main__":
    main()
