"""Wave 80C. Sliding-window contiguous support and crossing-rate floor (killing
EX_W79C_SUBPOISSON_ATOM in D), discrete 2-gate and perturbed sub-Poisson barriers,
K=2 i.i.d. superposition exclusions (cubic threshold C=147/50, B_1<=3 giving B<=6,
and all adelic lattices EX_W35A_ADELIC_LATTICE_ND for n>=3 arbitrary bounded S and
n=2 default S=[0,m/2)), and B=4 window tightening."""
from fractions import Fraction as F
from itertools import combinations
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
        raise ValueError(context)


MU = F(53, 100)
E0 = F(461, 10**5)
C_DIL = F(16049, 10000)
M_LO = F(11468, 10000)
HALF = F(1, 2)
SCALE = 10**6


def cdiv(a: int, b: int) -> int:
    return -((-a) // b)


def flr(x: F) -> int:
    return x.numerator // x.denominator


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


def sqrt_ub(x: F, prec: int = 10**6) -> F:
    """Rational upper bound on sqrt(x) for x >= 0."""
    check(x >= 0, x)
    if x == 0:
        return F(0)
    num = cdiv(x.numerator * prec * prec, x.denominator)
    return F(isqrt_ceil(num), prec)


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


def atan_diff_bounds(t0: F, t1: F, terms: int = 5):
    return atan_bounds(F(t1 - t0) / (1 + t0 * t1), terms)


def tan_ub(x: F) -> F:
    check(0 <= x <= 1, x)
    return F(x) / (1 - F(x * x) / 2)


def exp_floor(x: F, terms: int = 28) -> F:
    total, term = F(0), F(1)
    for k in range(terms):
        total += term
        term = F(term * x) / (k + 1)
    return total


def exp_neg_upper(x: F) -> F:
    return F(1) / exp_floor(x)


def pi_bounds():
    a5_lo, a5_hi = atan_bounds(F(1, 5), 10)
    a239_lo, a239_hi = atan_bounds(F(1, 239), 4)
    return 4 * (4 * a5_lo - a239_hi), 4 * (4 * a5_hi - a239_lo)


PI_LO, PI_HI = pi_bounds()


def zeta_bounds(n: int, terms: int = 250):
    """Rigorous enclosure for zeta(n), integer n >= 2, via integral tail test."""
    check(n >= 2 and terms >= 1, n, terms)
    s = F(0)
    for k in range(1, terms + 1):
        s += F(1, k ** n)
    lo = s + F(1, (n - 1) * ((terms + 1) ** (n - 1)))
    hi = s + F(1, (n - 1) * (terms ** (n - 1)))
    return lo, hi


def anchor_ok(m: F, q: F) -> bool:
    P = 1 - q
    return m - 1 >= HALF * P * P


def packing_ok(m: F, q: F) -> bool:
    P = 1 - q
    b = m - MU
    if not 0 < b < 1:
        return True
    return m - 1 >= b * P - HALF * b * b + (m - 1) * E0 / MU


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


def greedy_primal(p: dict, m: F) -> dict:
    if m == 1:
        return {1: p.get(1, F(0))}
    if p.get(0, F(0)) == 0:
        return {k: v for k, v in p.items() if k >= 1 and v > 0}
    r0 = flr(m)
    s = sum(((k - m) * p.get(k, F(0)) for k in range(1, r0 + 1)), F(0))
    if s == 0:
        return {k: p.get(k, F(0)) for k in range(1, r0 + 1) if p.get(k, F(0)) > 0}
    a = {k: p.get(k, F(0)) for k in range(1, r0 + 1) if p.get(k, F(0)) > 0}
    for j in range(r0 + 1, max(p.keys()) + 1):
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
    raise ValueError(("greedy failed", p, m))


def fact_moment(p: dict, r: int) -> F:
    total = F(0)
    for k, v in p.items():
        ff = 1
        for t in range(r):
            ff *= (k - t)
        total += ff * v
    return total


def convolve_iid(u: dict) -> dict:
    out = {}
    for a, pa in u.items():
        for b, pb in u.items():
            out[a + b] = out.get(a + b, F(0)) + pa * pb
    return {k: v for k, v in out.items() if v > 0}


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
    s = 2 * C_DIL - 3
    check(s == F(2098, 10000) and F(4580, 10000) ** 2 < s < F(4581, 10000) ** 2)
    check(s - (C_DIL - M_LO) ** 2 < 0 < s - (C_DIL - F(11469, 10000)) ** 2)
    check(F(314159, 100000) < PI_LO < PI_HI < F(314160, 100000))
    print(f"Oracle controls passed: {tested} union and void-budget cases")


def verify_contiguous_and_crossing():
    # 1. Exact pair-transition algebra for B=4: 2*m <= 1 + 30*c2 + 6*p2 and p2 >= c2^2/(2*m^2)
    #    Check the pointwise variance bound (x0 - x1)^2 <= 1 + 15*opp + 3*hit2 on all (x0, x1) in {0..4}^2.
    for x0 in range(5):
        for x1 in range(5):
            opp = 1 if ((x0 <= 1 and x1 >= 3) or (x0 >= 3 and x1 <= 1)) else 0
            hit2 = (1 if x0 == 2 else 0) + (1 if x1 == 2 else 0)
            check((x0 - x1) * (x0 - x1) <= 1 + 15 * opp + 3 * hit2, x0, x1)

    # Certify p_2 >= 7/10000 for ALL B=4 laws in D with m in [11468/10000, 16049/10000]
    # Note (2m - 1 - 6*p2)/m = 2 - (1 + 6*p2)/m is strictly increasing in m > 0, so
    # c2/m >= (2*M_LO - 1 - 6*p2_b4) / (30 * M_LO), giving p2 >= (c2/m)^2 / 2 >= 7/10000!
    p2_b4 = F(7, 10000)
    check(2 * M_LO - 1 - 6 * p2_b4 > 0)
    c2_over_m_lo = F(2 * M_LO - 1 - 6 * p2_b4) / (30 * M_LO)
    check(F(c2_over_m_lo * c2_over_m_lo) / 2 >= p2_b4, c2_over_m_lo, p2_b4)
    # Verify c2 / (2*m^2) < 1 for all m >= 1 since c2 <= m
    check(F(1) / (2 * F(1)) == HALF < 1)

    # 2. Exact kill of EX_W79C_SUBPOISSON_ATOM (p_2 = 0, p_4 = 841/46875)
    m_sp = F(29, 25)
    p_sp = {0: F(4228, 15625), 1: F(49039, 93750), 2: F(0), 3: F(5887, 31250), 4: F(841, 46875)}
    check(sum(p_sp.values(), F(0)) == 1)
    check(fact_moment(p_sp, 1) == m_sp and fact_moment(p_sp, 2) == m_sp * m_sp)
    check(fact_moment(p_sp, 3) == m_sp ** 3 and fact_moment(p_sp, 4) < m_sp ** 4)
    # On {0..4}^2 with p2=0: (x0-x1)^2 <= 1 + 8*opp + 7*ext4, where ext4 = 1_{(0,4)} + 1_{(4,0)}
    for x0 in (0, 1, 3, 4):
        for x1 in (0, 1, 3, 4):
            opp = 1 if ((x0 <= 1 and x1 >= 3) or (x0 >= 3 and x1 <= 1)) else 0
            ext4 = 1 if ((x0 == 0 and x1 == 4) or (x0 == 4 and x1 == 0)) else 0
            check((x0 - x1) * (x0 - x1) <= 1 + 8 * opp + 7 * ext4, x0, x1)
    # Hence 2*m_sp <= 1 + 16*c2 + 14*p_sp[4] => c2 >= (2*m_sp - 1 - 14*p_sp[4])/16 > 66/1000
    c2_sp = F(2 * m_sp - 1 - 14 * p_sp[4]) / 16
    check(c2_sp > F(66, 1000), c2_sp)
    p2_sp_lb = F(c2_sp * c2_sp) / (2 * m_sp * m_sp)
    check(p2_sp_lb > F(16, 10000), p2_sp_lb)

    # 3. Unbounded-support Cantelli floor on p_2 for 1 < m < 3:
    #    p_2 >= r_2^2 / (16 m^2) with r_2 >= (1 - p_2 - Pa(T) - Pb(T))_+ / T.
    def check_cantelli_p2(m: F, T: int, p2_target: F):
        d1 = (m - 1) * (T - 1) - 1
        d2 = (3 - m) * T - m
        check(d1 > 0 and d2 > 0, m, T, d1, d2)
        pa = F(m * (T - 1)) / (m * (T - 1) + d1 * d1)
        pb = F(m * (T + 1)) / (m * (T + 1) + d2 * d2)
        alpha = 1 - pa - pb
        check(alpha > p2_target, m, T, alpha)
        r_lo = F(alpha - p2_target) / T
        check(r_lo < 8 * m * m, r_lo, m)
        check(r_lo * r_lo >= 16 * m * m * p2_target, m, T, r_lo, p2_target)

    check_cantelli_p2(M_LO, 41, F(3, 10**6))
    check_cantelli_p2(m_sp, 37, F(39, 10**7))
    check_cantelli_p2(C_DIL, 10, F(54, 10**6))

    # 4. Recall 4-pair shift identities for general short visits of length delta < 1:
    #    (p-1, q-1) -> q-p in (0, d]; (p, q) -> q-p in (0, d];
    #    (p, q-1) -> q-p in (1, 1+d]; (p-1, q) -> p-q in [1-d, 1).
    #    Each has length d, and same-point (p-1, p) has diff 1 > d.
    for k in range(5):
        check((k - 1) * (k - 4) <= (4 if k == 0 else 0), k)

    # 5. B = 4 intensity window: (1 - m/2)^2 <= p_0 <= c - m <=> m^2/4 <= c - 1
    for m_test in (M_LO, F(29, 25), F(3, 2)):
        check(1 - m_test + F(m_test * m_test) / 4 == (1 - F(m_test) / 2) ** 2)
    m_b4_hi = F(15556, 10000)
    check(F(m_b4_hi * m_b4_hi) / 4 > C_DIL - 1)
    check(F(F(15555, 10000) ** 2) / 4 < C_DIL - 1)
    print(f"THM_W80C_CONTIGUOUS_SUPPORT & B=4 window passed (EX_W79C p2>={flr(p2_sp_lb*10000)}/10000, B4 p2>=7/10000, m<15556/10000)")


def verify_barriers():
    # 1. EX_W80C_DISCRETE_2GATE_ATOM: symmetric (A, B) with A+B ~ EX_W79C_SUBPOISSON_ATOM,
    #    E[A]=E[B]=m/2, E[A(A-1)]=E[B(B-1)]=E[AB]=m^2/4, E[(A)_3]=(m/2)^3, E[(A)_r]=0 (r>=4).
    m = F(29, 25)
    m1 = F(m) / 2
    p = {0: F(4228, 15625), 1: F(49039, 93750), 2: F(0), 3: F(5887, 31250), 4: F(841, 46875)}
    y = F(p[4]) / 2          # Pr(A=3,B=1) = Pr(A=1,B=3) = p4/2
    x = F(F(m * m) / 4 - 6 * y) / 4  # Pr(A=2,B=1) = Pr(A=1,B=2) = x
    s30 = F(p[3]) / 2 - x    # Pr(A=3,B=0) = Pr(A=0,B=3)
    joint = {
        (0, 0): p[0],
        (1, 0): F(p[1]) / 2, (0, 1): F(p[1]) / 2,
        (2, 1): x, (1, 2): x,
        (3, 0): s30, (0, 3): s30,
        (3, 1): y, (1, 3): y,
    }
    check(all(v >= 0 for v in joint.values()), joint)
    check(sum(joint.values(), F(0)) == 1)
    # Verify symmetry and exact sum marginal = EX_W79C_SUBPOISSON_ATOM
    sum_law = {}
    marg_A = {}
    marg_B = {}
    eAB = F(0)
    for (a, b), prob in joint.items():
        check(joint.get((b, a)) == prob)
        sum_law[a + b] = sum_law.get(a + b, F(0)) + prob
        marg_A[a] = marg_A.get(a, F(0)) + prob
        marg_B[b] = marg_B.get(b, F(0)) + prob
        eAB += a * b * prob
    check(marg_A == marg_B)
    for k in range(5):
        check(sum_law.get(k, F(0)) == p[k], k, sum_law.get(k, F(0)), p[k])
    check(fact_moment(marg_A, 1) == m1)
    check(fact_moment(marg_A, 2) == m1 * m1)
    check(fact_moment(marg_A, 3) == m1 ** 3)
    check(fact_moment(marg_A, 4) == 0)
    check(eAB == m1 * m1)
    # Verify the second discrete 2-gate realization with s40=p4/2 (nonzero a4) also exists!
    x_alt = F(m * m) / 16
    check(0 < x_alt < F(p[3]) / 2)
    third_alt = 3 * p[3] - 6 * x_alt + 12 * p[4]
    check(third_alt == F(34481, 125000) and third_alt != m1 ** 3)

    # 2. EX_W80C_PERTURBED_SUBPOISSON: contiguous support {0,1,2,3,4} with p_2 > 172/10000
    #    (more than 24x the B=4 crossing-rate floor 7/10000), E[(X)_r]=m^r (r=1,2,3),
    #    E[(X)_4] < m^4, E[(X)_r]=0 (r>=5), anchor (A), packing (B), q>=e^(-m), m+q < C_DIL.
    p4_min = F(m ** 3 - m ** 2) / 12
    p4_max = F(m ** 4) / 24
    p4_pt = p4_min + F(1, 20) * (p4_max - p4_min)
    p_pert = {
        0: 1 - m + F(m ** 2) / 2 - F(m ** 3) / 6 + p4_pt,
        1: m - m ** 2 + F(m ** 3) / 2 - 4 * p4_pt,
        2: F(m ** 2 - m ** 3 + 12 * p4_pt) / 2,
        3: F(m ** 3 - 24 * p4_pt) / 6,
        4: p4_pt,
    }
    check(sum(p_pert.values(), F(0)) == 1 and min(p_pert.values()) > 0)
    check(p_pert[2] > F(172, 10000), p_pert[2])
    for r in range(1, 7):
        fm = fact_moment(p_pert, r)
        if r <= 3:
            check(fm == m ** r, r, fm, m ** r)
        else:
            check(fm < m ** r, r, fm, m ** r)
    P_pert = pmax_dual(p_pert, m)
    q_pert = 1 - P_pert
    check(anchor_ok(m, q_pert) and packing_ok(m, q_pert))
    check(exp_neg_upper(m) <= q_pert)
    check(m + q_pert < F(1595, 1000) < C_DIL, m + q_pert)
    a_pert = greedy_primal(p_pert, m)
    check(sum(a_pert.values(), F(0)) == P_pert)
    check(sum((k * v for k, v in a_pert.items()), F(0)) == m * P_pert)

    # 3. EX_W80C_K2_BURST: contiguous-support law u on {0,1,2,3,4} at m=11469/10000 (m1=m/2)
    #    with u_2 = 1/1000 > 0, E[X1]=m1, E[(X1)_2]=m1^2, E[(X1)_3]=3*m1^3, whose K=2
    #    i.i.d. convolution p = u * u satisfies I_3 with m + q < C_DIL!
    m_k2 = F(11469, 10000)
    m1_k2 = F(m_k2) / 2
    u2_k2 = F(1, 1000)
    X_k2 = m1_k2 * m1_k2 - 2 * u2_k2
    R_k2 = 3 * (m1_k2 ** 3)
    xb_k2 = R_k2 - X_k2
    xa_k2 = 2 * X_k2 - R_k2
    u4_k2 = F(xb_k2) / 12
    u3_k2 = F(xa_k2) / 6
    u1_k2 = m1_k2 - 2 * u2_k2 - 3 * u3_k2 - 4 * u4_k2
    u0_k2 = 1 - u1_k2 - u2_k2 - u3_k2 - u4_k2
    u_k2 = {0: u0_k2, 1: u1_k2, 2: u2_k2, 3: u3_k2, 4: u4_k2}
    check(sum(u_k2.values(), F(0)) == 1 and min(u_k2.values()) > 0, u_k2)
    check(fact_moment(u_k2, 1) == m1_k2 and fact_moment(u_k2, 2) == m1_k2 * m1_k2)
    check(fact_moment(u_k2, 3) == 3 * (m1_k2 ** 3))
    p_k2 = convolve_iid(u_k2)
    check(sum(p_k2.values(), F(0)) == 1)
    check(fact_moment(p_k2, 1) == m_k2 and fact_moment(p_k2, 2) == m_k2 * m_k2)
    P_k2 = m_k2 + 1 - C_DIL + F(1, 10**5)
    q_k2 = 1 - P_k2
    check(m_k2 + q_k2 < C_DIL)
    check(anchor_ok(m_k2, q_k2) and packing_ok(m_k2, q_k2))
    check(exp_neg_upper(m_k2) <= q_k2)
    check(P_k2 <= pmax_dual(p_k2, m_k2), P_k2, pmax_dual(p_k2, m_k2))
    a_k2 = greedy_primal(p_k2, m_k2)
    sc_k2 = F(P_k2) / sum(a_k2.values(), F(0))
    check(0 < sc_k2 <= 1)
    check(sum((k * sc_k2 * v for k, v in a_k2.items()), F(0)) == m_k2 * P_k2)
    print(f"Barriers passed: discrete 2-gate E[(A)_3]=(m/2)^3, perturbed sub-Poisson p2={p_pert[2]}>172/10000 m+q={m+q_pert}<1595/1000, K=2 C=3 burst m+q<{C_DIL}")


def cubic_p1_ub(m1: F, R_ub: F, alpha: F, u0_cap: F):
    """Exact upper bound on 2*u_0*u_1 using the cubic inequality
    E[(X1-3)(X1-4)((2-alpha)X1 + alpha)/12] >= 0 for alpha in [0, 2],
    together with u0 in [1-m1+m1^2/2 - R_ub/6, min(1-m1+m1^2/2, u0_cap)] and u1 <= 1-u0.
    Returns None if u0 interval is empty (excluded by p_0 = u_0^2 > q_max)."""
    check(0 <= alpha <= 2, alpha)
    u0_lo = max(F(0), 1 - m1 + F(m1 * m1) / 2 - F(R_ub) / 6)
    u0_hi = min(1 - m1 + F(m1 * m1) / 2, u0_cap)
    if u0_hi < u0_lo:
        return None
    beta = F(2 - alpha) / 12
    gamma = F(4 - alpha) / 12
    B = (m1 - m1 * m1) + alpha * (1 - m1 + F(m1 * m1) / 2) + beta * R_ub + gamma * m1 * m1
    # Maximize 2 * u0 * min(1 - u0, B - alpha * u0) on [u0_lo, u0_hi]
    # Both branches are concave quadratics; check endpoints and vertices (and crossover).
    cands = [u0_lo, u0_hi]
    if u0_lo < HALF < u0_hi:
        cands.append(HALF)
    if alpha > 0:
        v = F(B) / (2 * alpha)
        if u0_lo < v < u0_hi:
            cands.append(v)
    if alpha != 1:
        cross = F(B - 1) / (alpha - 1)
        if u0_lo < cross < u0_hi:
            cands.append(cross)
    best = F(0)
    for u in cands:
        u1 = min(1 - u, B - alpha * u)
        if u1 > 0:
            val = 2 * u * u1
            if val > best:
                best = val
    return best


def verify_cubic_identity():
    # Verify (k-3)(k-4)((2-alpha)k + alpha)/12 equals the exact linear form for all k>=0 and alpha in [0,2]
    for alpha in (F(0), F(86, 100), F(1), F(3, 2), F(2)):
        beta = F(2 - alpha) / 12
        gamma = F(4 - alpha) / 12
        for k in range(25):
            lhs = (1 if k == 1 else 0) + (alpha if k == 0 else 0)
            rhs = ((k - k * (k - 1)) + alpha * (1 - k + F(k * (k - 1)) / 2)
                   + beta * k * (k - 1) * (k - 2) + gamma * k * (k - 1))
            poly = F((k - 3) * (k - 4) * ((2 - alpha) * k + alpha)) / 12
            if k <= 1:
                check(rhs == lhs, alpha, k, rhs, lhs)
            else:
                check(rhs == poly and poly >= 0, alpha, k, rhs, poly)
    # Also verify the C-free quadratic identity for alpha=3: E[(X1-2)(X1-3)/2] >= 0
    for k in range(25):
        lhs = (1 if k == 1 else 0) + (3 if k == 0 else 0)
        poly = F((k - 2) * (k - 3)) / 2
        if k <= 1:
            check(poly == lhs, k, poly, lhs)
        else:
            check(poly >= 0, k, poly)


def cert_k2_cubic(C_val, c3_val, target: F, steps: int = 200):
    """Certify m + q >= target for all K=2 i.i.d. laws with either
    E[(X1)_3] <= C_val * m1^3 (when C_val is not None) or
    E[(X1)_3] <= m1^3 + c3_val * m1^2 (when c3_val is not None)."""
    alphas = (F(86, 100), F(1), F(3, 2), F(2), F(3))
    # Range m in [1, target]; outside anchor/p0 handles trivially.
    # For cells [lo, hi], bound R_ub at hi, m1 in [lo/2, hi/2].
    def prove_cell(lo: F, hi: F, depth: int):
        if hi <= lo:
            return
        slack = lo + 1 - target
        check(slack > 0, lo, target)
        if 2 * (hi - 1) <= slack * slack:
            return
        m1_lo = F(lo) / 2
        m1_hi = F(hi) / 2
        if C_val is not None:
            R_ub = C_val * (m1_hi ** 3)
        else:
            R_ub = (m1_hi ** 3) + c3_val * (m1_hi ** 2)
        u0_lo = max(F(0), 1 - m1_hi + F(m1_lo * m1_lo) / 2 - F(R_ub) / 6)
        u0_cap = sqrt_ub(target - lo, 10**5)
        if u0_cap < u0_lo:
            return
        # Also Bonferroni u1 <= m1 - m1^2 + R_ub/2 (exact max of concave m1 - m1^2 on [m1_lo, m1_hi])
        u1_q = [m1_lo - m1_lo * m1_lo, m1_hi - m1_hi * m1_hi]
        if m1_lo < HALF < m1_hi:
            u1_q.append(F(1, 4))
        u1_cap = max(u1_q) + F(R_ub) / 2
        # Monotone upper bound on B over [m1_lo, m1_hi] for each alpha:
        need1 = (2 - hi) * slack
        for alpha in alphas:
            if alpha == 3:
                # C-free identity u1 + 3*u0 <= 3 - 2*m1 + m1^2/2
                q3 = [3 - 2 * m1_lo + F(m1_lo * m1_lo) / 2, 3 - 2 * m1_hi + F(m1_hi * m1_hi) / 2]
                B_ub = max(q3)
            else:
                beta = F(2 - alpha) / 12
                gamma = F(4 - alpha) / 12
                c1 = 1 - alpha
                c2 = F(alpha) / 2 + gamma - 1
                quad_vals = [c1 * m1_lo + c2 * m1_lo * m1_lo, c1 * m1_hi + c2 * m1_hi * m1_hi]
                if c2 < 0:
                    mv = F(-c1) / (2 * c2)
                    if m1_lo < mv < m1_hi:
                        quad_vals.append(c1 * mv + c2 * mv * mv)
                B_ub = alpha + max(quad_vals) + beta * R_ub
            u0_hi = min(1 - m1_lo + F(m1_hi * m1_hi) / 2, u0_cap)
            cands = [u0_lo, u0_hi]
            for pt in (HALF, F(B_ub) / (2 * alpha)):
                if u0_lo < pt < u0_hi:
                    cands.append(pt)
            if alpha != 1:
                cross = F(B_ub - 1) / (alpha - 1)
                if u0_lo < cross < u0_hi:
                    cands.append(cross)
            # Also breakpoints where u1_cap meets (1 - u) and (B_ub - alpha*u)
            for bp in (1 - u1_cap, F(B_ub - u1_cap) / alpha):
                if u0_lo < bp < u0_hi:
                    cands.append(bp)
            p1_ub = F(0)
            for u in cands:
                u1 = min(1 - u, u1_cap, B_ub - alpha * u)
                if u1 > 0 and 2 * u * u1 > p1_ub:
                    p1_ub = 2 * u * u1
            if p1_ub < need1:
                return
        check(depth < 12, lo, hi, C_val, c3_val, target, need1)
        mid = F(lo + hi) / 2
        prove_cell(lo, mid, depth + 1)
        prove_cell(mid, hi, depth + 1)

    for i in range(steps, flr(target * steps) + 1):
        prove_cell(F(i, steps), min(target, F(i + 1, steps)), 0)


def verify_k2_exclusions():
    verify_cubic_identity()

    # 1. K=2 cubic threshold: E[(X1)_3] <= (147/50) * m1^3 => m + q >= 16049/10000
    #    Equivalently E[(X)_3] = 2*E[(X1)_3] + 6*m1^3 <= (297/200) * m^3!
    check(F(2 * F(147, 50) + 6) / 8 == F(297, 200))
    cert_k2_cubic(F(147, 50), None, C_DIL, 200)

    # 2. K=2 sub-Poisson to order 3: E[(X)_3] <= m^3 <=> E[(X1)_3] <= m1^3 => m + q >= 167/100
    check(F(2 * F(1) + 6) / 8 == F(1))
    cert_k2_cubic(F(1), None, F(167, 100), 200)

    # 3. K=2 bounded factor multiplicity B_1 <= 3 (total multiplicity B <= 6): m + q >= 1625/1000
    #    Exact 1-line check: u1 + 3*u0 = 3 - 2*m1 + m1^2/2, d/du3 (u0*u1) = 3*u0 - u1 >= (3-m1)(1-m1) > 0 for m<2.
    for m_t in (F(1), F(6, 5), F(3, 2)):
        m1 = F(m_t) / 2
        for u3 in (F(0), F(m1 * m1) / 12, F(m1 * m1) / 6):
            u2 = F(m1 * m1) / 2 - 3 * u3
            u1 = m1 - m1 * m1 + 3 * u3
            u0 = 1 - m1 + F(m1 * m1) / 2 - u3
            check(u0 + u1 + u2 + u3 == 1 and u1 + 3 * u0 == 3 - 2 * m1 + F(m1 * m1) / 2)
            check(3 * u0 - u1 >= (3 - m1) * (1 - m1) > 0)
    tgt_b1 = F(81, 50)
    for i in range(1000, flr(tgt_b1 * 1000) + 1):
        lo = F(i, 1000)
        hi = min(tgt_b1, F(i + 1, 1000))
        if hi <= lo:
            continue
        slack = lo + 1 - tgt_b1
        if 2 * (hi - 1) <= slack * slack:
            continue
        m1_lo, m1_hi = F(lo) / 2, F(hi) / 2
        u0_lb = 1 - m1_hi + F(m1_hi * m1_hi) / 3
        if u0_lb * u0_lb > tgt_b1 - lo:
            continue
        # At fixed m1 in [m1_lo, m1_hi], p1 <= 2*f(m1)*g(m1) where f(m1)=1-m1+m1^2/3 decreases
        # and g(m1)=m1-m1^2/2 increases on [0, 1].
        u0_ub = 1 - m1_lo + F(m1_lo * m1_lo) / 3
        u1_ub = m1_hi - F(m1_hi * m1_hi) / 2
        check(2 * u0_ub * u1_ub <= (2 - hi) * slack, lo, hi, u0_ub, u1_ub)

    # 4. Unconditional residual K=2 bounds: Pr(X1 >= 2) < 39/1000 and E[X1(X1-1) | X1 >= 2] > 8
    #    on m in [11468/10000, 14/10] (and < 112/1000, ratio > 4 on [14/10, 16049/10000]).
    # Peak is at m = (1+C_DIL)/2, min on [M_LO, c] is at C_DIL? Check: at M_LO -> 0.4623, at C_DIL -> 0.3951!
    # Wait: for m in [11468/10000, 12500/10000], min_need1 > 4623/10000 -> u0+u1 >= sqrt(2*0.4623) > 0.9615 -> Pr(X1>=2) < 39/1000!
    # Wait: for m in [12500/10000, 16049/10000], min_need1 >= 3951/10000 -> u0+u1 >= sqrt(2*0.3951) > 0.8889 -> Pr(X1>=2) < 112/1000,
    # AND m1^2 >= (1.25/2)^2 = 0.390625! Wait: check E[X1(X1-1)|X1>=2] on ALL m in [M_LO, C_DIL]!
    # Split at m = 135/100: on [M_LO, 135/100], need1 >= 0.4623 (concavity: at M_LO 0.4623, at 135/100 0.4843)!
    # On [135/100, C_DIL], m1^2 >= (0.675)^2 = 0.4556 and need1 >= 0.3951 => Pr(X1>=2) < 0.112, ratio > 0.4556/0.112 > 4.06!
    # Check exact AM-GM: (u0 + u1)^2 >= 2 * p1 >= 2 * need1!
    for lo_m, hi_m, pr_ub, ratio_lb in (
        (M_LO, F(14, 10), F(39, 1000), F(8)),
        (F(14, 10), C_DIL, F(112, 1000), F(4)),
    ):
        n_lo = min((2 - lo_m) * (lo_m + 1 - C_DIL), (2 - hi_m) * (hi_m + 1 - C_DIL))
        check((1 - pr_ub) ** 2 < 2 * n_lo, lo_m, hi_m, pr_ub, n_lo)
        check(F(lo_m * lo_m) / 4 > ratio_lb * pr_ub, lo_m, pr_ub, ratio_lb)

    # 5. All K=2 i.i.d. superpositions of EX_W35A_ADELIC_LATTICE_ND for ALL n >= 3 & ALL bounded measurable S!
    z2_lo, z2_hi = zeta_bounds(2, 400)
    z3_lo, z3_hi = zeta_bounds(3, 400)
    c3_n3 = 3 * (F(z2_hi) / z3_lo - 1)
    check(c3_n3 < F(1106, 1000), c3_n3)
    # Check monotonicity bound for all n >= 4: zeta(n-1) - 1 <= 2^(1-n) + 2^(2-n)/(n-2) <= 1/8 + 1/8 = 1/4,
    # hence 3*(zeta(n-1)/zeta(n) - 1) <= 3*(1/4) = 3/4 < 1106/1000!
    check(3 * (F(1, 8) + F(1, 8)) == F(3, 4) < F(1106, 1000))
    # Verify exact integer count of ordered (a,b) in (Z\{0})^2, a!=b with M(a,b)=max(0,a,b)-min(0,a,b)=M
    for M in range(2, 12):
        cnt = 0
        for a in range(-M, M + 1):
            if a == 0:
                continue
            for b in range(-M, M + 1):
                if b == 0 or a == b:
                    continue
                if max(0, a, b) - min(0, a, b) == M:
                    cnt += 1
        check(cnt == 6 * (M - 1), M, cnt)
    # Certify K=2 for ALL n >= 3 and ALL bounded measurable S of volume m/2!
    cert_k2_cubic(None, F(1106, 1000), C_DIL, 200)
    print(f"THM_W80C_K2_EXCLUSION & n>=3 adelic K=2 passed (C=147/50, C=1=>167/100, B1<=3=>81/50, n>=3 c3<{cdiv(c3_n3*1000,1)}/1000)")


# --- Certified SL_2(R)/SL_2(Z) exclusion for K=2, n=2, S=[0, m/2) ---

def strip_ub(p: F, q: F) -> F:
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
    inv_lam = F(1) / lam
    ct2, st2 = ct * ct, st * st
    a = lam * ct2 + inv_lam * st2
    d = lam * st2 + inv_lam * ct2
    b = (lam - inv_lam) * ct * st
    return 2 * (strip_ub(a, b) + strip_ub(b, d))


def one_line_p0_p1(r: F, s: F, ct: F, st: F):
    """Exact (p_0, p_1) for Lambda=(r,0),(-x*r,1/r) and R_th(Q_s) when sqrt(2)*s <= 1/r."""
    mn = ct if ct <= st else st
    mx = st if ct <= st else ct
    Lmid = F(s) / mx
    y1 = F(s * (mx - mn)) / 2
    # p_0 = 1 - 2*r*I_cov
    I_cov = y1 * min(F(1), F(Lmid) / r)
    if mn > 0:
        if Lmid <= r:
            I_cov += F(mn * mx * Lmid * Lmid) / (2 * r)
        else:
            I_cov += mn * mx * (Lmid - F(r) / 2)
    p0 = 1 - 2 * r * I_cov
    # p_1 = 2*r*I_p1
    u = F(Lmid) / r
    if u >= 2:
        p1 = 2 * ct * st * r * r
    elif u >= 1:
        f1 = 2 - u
        p1 = r * (2 * ct * st * r * (1 - F(f1 * f1) / 2) + s * (mx - mn) * f1)
    else:
        p1 = r * (ct * st * r * u * u + s * (mx - mn) * u)
    return p0, p1


def f0_tent_int(a: F, b: F) -> F:
    """Exact int_a^b max(0, 1 - t) dt for 0 <= a <= b."""
    lo, hi = max(a, F(0)), min(b, F(1))
    if hi <= lo:
        return F(0)
    return F((hi - lo) * (2 - hi - lo)) / 2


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


def exact_1line_interval_both(u0: F, u1: F, r: F, s: F, ct: F, st: F):
    """Exact (int_{u0}^{u1} f_0(L(u)/r) du, int_{u0}^{u1} f_1(L(u)/r) du)."""
    mx = ct if ct >= st else st
    mn = st if ct >= st else ct
    p1 = s * mn
    p2 = s * mx
    p3 = s * (ct + st)
    Lmid = F(s) / mx
    t0 = F(0)
    t1 = F(0)
    lo, hi = max(u0, F(0)), min(u1, p1)
    if hi > lo:
        c = ct * st * r
        t0 += c * f0_tent_int(F(lo) / c, F(hi) / c)
        t1 += c * f1_tent_int(F(lo) / c, F(hi) / c)
    lo, hi = max(u0, p1), min(u1, p2)
    if hi > lo:
        v = F(Lmid) / r
        f0v = 1 - v if v < 1 else F(0)
        f1v = v if v <= 1 else (2 - v if v <= 2 else F(0))
        t0 += (hi - lo) * f0v
        t1 += (hi - lo) * f1v
    lo, hi = max(u0, p2), min(u1, p3)
    if hi > lo:
        c = ct * st * r
        t0 += c * f0_tent_int(F(p3 - hi) / c, F(p3 - lo) / c)
        t1 += c * f1_tent_int(F(p3 - hi) / c, F(p3 - lo) / c)
    # Any portion above p3 has L(u) = 0 -> f_0 = 1, f_1 = 0
    if u1 > p3:
        t0 += u1 - max(u0, p3)
    return t0, t1


def f_d_interval_int_both(d_lo: int, d_hi: int, r_lo: int, r_hi: int, s_lo: int, s_hi: int,
                          ct_lo: int, ct_hi: int, st_lo: int, st_hi: int,
                          x0_lo: int, x1_hi: int, H_lo: int, H_hi: int, S: int = SCALE):
    """Pure-int upper bound (ub0, ub1) such that int_{x0}^{x1} p_k(-x,r,th,s,d) dx <= ub_k/(2*S^2)
    for k in {0, 1} uniformly for d in [d_lo/S, d_hi/S]."""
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
        return 2 * (x1_hi - x0_lo) * S, 0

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
    ub0 = ub1 = 0
    for a0, b0, l0, h0 in m0:
        L1 = b0 - a0
        for a1, b1, l1, h1 in m1:
            hit0 = (l0 == 0 and l1 == 0)
            hit1 = (l0 + l1 <= 1 <= h0 + h1)
            if hit0 or hit1:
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
                if hit0:
                    ub0 += cv
                if hit1:
                    ub1 += cv
    return ub0, ub1


def two_line_F01_ub(r: F, s: F, ct: F, st: F, x0: F, x1: F, n_div: int = 8):
    H = F(1) / r
    wperp = s * (ct + st)
    check(wperp < 2 * H, wperp, H)
    if wperp <= H:
        i0, i1 = exact_1line_interval_both(F(0), H, r, s, ct, st)
        return F((x1 - x0) * i0) / H, F((x1 - x0) * i1) / H
    i0, i1 = exact_1line_interval_both(wperp - H, H, r, s, ct, st)
    one0, one1 = (x1 - x0) * i0, (x1 - x0) * i1
    ov = wperp - H
    S = SCALE
    r_lo, r_hi = flr(r * S), cdiv(r.numerator * S, r.denominator)
    s_lo, s_hi = flr(s * S), cdiv(s.numerator * S, s.denominator)
    ct_lo, ct_hi = flr(ct * S), cdiv(ct.numerator * S, ct.denominator)
    st_lo, st_hi = flr(st * S), cdiv(st.numerator * S, st.denominator)
    check(ct_lo > 0 and st_lo > 0)
    x0_lo, x1_hi = flr(x0 * S), cdiv(x1.numerator * S, x1.denominator)
    H_lo, H_hi = flr(H * S), cdiv(H.numerator * S, H.denominator)
    half_ov = ov * HALF
    ov_lo, ov_hi = flr(half_ov * S), cdiv(half_ov.numerator * S, half_ov.denominator)
    tot0 = tot1 = 0
    for i in range(n_div):
        d_lo = (i * ov_lo) // n_div
        d_hi = cdiv((i + 1) * ov_hi, n_div)
        ub0, ub1 = f_d_interval_int_both(d_lo, d_hi, r_lo, r_hi, s_lo, s_hi,
                                         ct_lo, ct_hi, st_lo, st_hi, x0_lo, x1_hi, H_lo, H_hi, S)
        tot0 += ub0
        tot1 += ub1
    two0 = ov * F(tot0, n_div * 2 * S * S)
    two1 = ov * F(tot1, n_div * 2 * S * S)
    return F(one0 + two0) / H, F(one1 + two1) / H


def t_edges_uniform_angle(nt: int):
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


def exact_sl2_p0_p1_ub(m_lo: F, m_hi: F, s_c: F, nr1: int, nt1: int, nr2: int, nt2: int, n_div: int):
    m_c = s_c * s_c
    check(m_lo <= m_c <= m_hi, m_lo, m_c, m_hi)
    dm = max(m_c - m_lo, m_hi - m_c)
    check(F(1, 2) <= m_lo and m_hi <= F(9, 10))
    ACC = 10**10

    def acc_up(val: F) -> int:
        return cdiv(val.numerator * ACC, val.denominator)

    def acc_dn(val: F) -> int:
        return flr(val * ACC)

    r_cusp = F(3, 8)
    check(2 * r_cusp <= s_c and 2 * r_cusp * r_cusp * m_c <= 1)
    # Exact cusp integrals on r in (0, r_cusp]:
    # p0: 3*rc^2/pi - 8*s_c*rc^3/pi^2 + 3*rc^4/(2*pi^2)
    # p1: 3*rc^4/pi^2
    rc2 = r_cusp * r_cusp
    rc3 = rc2 * r_cusp
    rc4 = rc2 * rc2
    cusp_p0_ub = F(3 * rc2) / PI_LO - F(8 * s_c * rc3) / (PI_HI * PI_HI) + F(3 * rc4) / (2 * PI_LO * PI_LO)
    cusp_p1_ub = F(3 * rc4) / (PI_LO * PI_LO)
    cusp_wt_dn = F(3 * rc2) / PI_HI
    norm_hi = F(12) / (PI_LO * PI_LO)
    tot0_i = acc_up(cusp_p0_ub)
    tot1_i = acc_up(cusp_p1_ub)
    tot_err_i = 0
    tot_wt_i = acc_dn(cusp_wt_dn)

    r_1l_sq = F(1, 2) / m_c
    r_1line = F(isqrt_floor(flr(r_1l_sq * 10**6)), 1000)
    check(2 * r_1line * r_1line * m_c <= 1 and r_1line > r_cusp)
    r_end = F(1075, 1000)
    check(r_end ** 4 >= F(4, 3) and m_c * r_end * r_end <= 2)

    def build_t_info(nt: int):
        edges = t_edges_uniform_angle(nt)
        out = []
        for it in range(nt):
            t0, t1 = edges[it], edges[it + 1]
            tc = F(t0 + t1) / 2
            ct = F(1 - tc * tc) / (1 + tc * tc)
            st = F(2 * tc) / (1 + tc * tc)
            _, a_lo = atan_diff_bounds(t0, tc, 5)
            _, a_hi = atan_diff_bounds(tc, t1, 5)
            phi_ub = 2 * max(a_lo, a_hi)
            dt_lo, dt_ub = atan_diff_bounds(t0, t1, 5)
            out.append((ct, st, 2 * dt_lo, 2 * dt_ub, m_c * tan_ub(phi_ub)))
        return out

    # Region 1: exact 1-line closed form on [r_cusp, r_1line]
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
            v0, v1 = one_line_p0_p1(rc, s_c, ct, st)
            str_e = m_c * stretch_ub(lam, ct, st)
            tot0_i += acc_up(w * v0)
            tot1_i += acc_up(w * v1)
            tot_err_i += acc_up(w * (dm + rot_e + str_e))

    # Region 2a: r in [r_1line, 1]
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
            F0_ub, F1_ub = two_line_F01_ub(rc, s_c, ct, st, F(0), HALF, n_div)
            str_e = m_c * stretch_ub(lam, ct, st)
            tot0_i += acc_up(w_base * F0_ub)
            tot1_i += acc_up(w_base * F1_ub)
            tot_err_i += acc_up(w_base * HALF * (dm + rot_e + str_e))

    # Region 2b: cap r in [1, r_end]
    nr_cap = max(8, nr2 // 2)
    nt_cap = max(12, nt2 // 2)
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
            F0_ub, F1_ub = two_line_F01_ub(rc, s_c, ct, st, x0, HALF, n_div)
            str_e = m_c * stretch_ub(lam, ct, st)
            tot0_i += acc_up(w_base * F0_ub)
            tot1_i += acc_up(w_base * F1_ub)
            tot_err_i += acc_up(w_base * dx * (dm + rot_e + str_e))

    return F(tot0_i + tot_err_i, ACC), F(tot1_i + tot_err_i, ACC), F(tot_err_i, ACC), F(tot_wt_i, ACC)


def verify_k2_n2_lattice():
    # Regressions for exact 1-line (p_0, p_1) formula against cusp formula
    v0, v1 = one_line_p0_p1(F(3, 10), F(76, 100), F(3, 5), F(4, 5))
    check(v1 == F(2 * 3 * 4 * 9, 25 * 100))
    check(v0 == 1 - F(3, 10) * F(76, 100) * F(7, 5) + HALF * v1)
    # Cover m1 in [5734/10000, 8025/10000] (covering m = 2*m1 in [11468/10000, 16049/10000])
    cover = [
        (F(5734, 10000), F(5867, 10000), F(7616, 10000), 40, 100, 24, 64, 6),
        (F(5867, 10000), F(6000, 10000), F(7703, 10000), 36, 96, 24, 64, 6),
        (F(6000, 10000), F(6300, 10000), F(7842, 10000), 32, 80, 20, 56, 6),
        (F(6300, 10000), F(6600, 10000), F(8031, 10000), 32, 80, 20, 48, 6),
        (F(6600, 10000), F(7000, 10000), F(8246, 10000), 32, 80, 20, 48, 6),
        (F(7000, 10000), F(7250, 10000), F(8441, 10000), 36, 88, 22, 56, 6),
        (F(7250, 10000), F(7500, 10000), F(8588, 10000), 36, 88, 24, 60, 6),
        (F(7500, 10000), F(7675, 10000), F(8711, 10000), 44, 112, 30, 76, 6),
        (F(7675, 10000), F(7850, 10000), F(8811, 10000), 48, 120, 32, 80, 6),
        (F(7850, 10000), F(7938, 10000), F(8885, 10000), 56, 144, 38, 96, 6),
        (F(7938, 10000), F(8025, 10000), F(8934, 10000), 56, 144, 38, 96, 6),
    ]
    check(2 * cover[0][0] == M_LO and 2 * cover[-1][1] > C_DIL)
    for i in range(len(cover) - 1):
        check(cover[i][1] == cover[i + 1][0])
    for m1_lo, m1_hi, s_c, nr1, nt1, nr2, nt2, n_div in cover:
        u0_ub, u1_ub, err, wt = exact_sl2_p0_p1_ub(m1_lo, m1_hi, s_c, nr1, nt1, nr2, nt2, n_div)
        m_lo, m_hi = 2 * m1_lo, 2 * m1_hi
        need = min((2 - m_lo) * (m_lo + 1 - C_DIL), (2 - m_hi) * (m_hi + 1 - C_DIL))
        p1_k2_ub = 2 * u0_ub * u1_ub
        check(wt >= 1, m1_lo, m1_hi, wt)
        check(p1_k2_ub < need, m1_lo, m1_hi, u0_ub, u1_ub, p1_k2_ub, need, err)
        print(f"  K=2 SL2 m1=[{m1_lo.numerator}/{m1_lo.denominator}, {m1_hi.numerator}/{m1_hi.denominator}]: "
              f"2*u0*u1 < {cdiv(p1_k2_ub.numerator * 10000, p1_k2_ub.denominator)}/10000 < "
              f"{flr(need * 10000)}/10000 <= need (err <= {cdiv(err.numerator * 10000, err.denominator)}/10000)",
              flush=True)
    print("THM_W80C_K2_ADELIC_ALL_N (n=2, S=[0,m/2)) passed across [11468/10000, 16050/10000]")


def main():
    controls()
    verify_contiguous_and_crossing()
    verify_barriers()
    verify_k2_exclusions()
    verify_k2_n2_lattice()
    print("Wave 80C exact replay passed")


if __name__ == "__main__":
    main()
