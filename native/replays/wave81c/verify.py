"""Wave 81C. Pure int/Fraction verification for:
1. THM_W81C_K1_ADELIC_NGE8 (K=1 EX_W35A_ADELIC_LATTICE_ND exclusion for all n>=8
   and all bounded measurable S subset R^{n-1}, plus zero-enumeration n>=9).
2. THM_W81C_B4_TIGHT_BOUNDS (55-state length-agnostic 3-interval p0 floor and
   315-state unit-length 5-interval Identities A/B with j=4 transport giving
   unit m<14244/10000, variable m<14354/10000, void-only 15062/10000 &
   15092/10000, p2>=(4m^2-3E[(X)_3])/42, t*=650/13461, and p2+p4>=m^2/36).
3. BARRIER_W81C_B4_5SYM_SHARPNESS (exact rational primal witnesses
   EX_W81C_5SYM_P0_TIGHT with P_max=21/25, EX_W81C_5SYM_P2_TIGHT, and 27-state
   target-marginal witness EX_W81C_PERTURBED_5SYM at h=1/12).
4. THM_W81C_ZERO_TSPLIT_BRIDGE and BARRIER_W81C_STEP8_REALIZATION (anchor/packing
   monotonicity, relaxed scalar B<=3 stability up to delta<=56/1000, and bound
   tests for completion price, band enlargement, and pair-series divergence)."""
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


C_DIL = F(16049, 10000)
M_LO = F(11468, 10000)
MU = F(53, 100)
E0 = F(461, 10**5)
HALF = F(1, 2)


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


def sqrt_ub(x: F, prec: int = 10**6) -> F:
    check(x >= 0, x)
    if x == 0:
        return F(0)
    num = cdiv(x.numerator * prec * prec, x.denominator)
    return F(isqrt_ceil(num), prec)


def comb_int(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    res = 1
    for i in range(k):
        res = res * (n - i) // (i + 1)
    return res


def ff(k: int, r: int) -> int:
    res = 1
    for i in range(r):
        res *= k - i
    return res


def gcd_int(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def sigma1(n: int) -> int:
    return sum(d for d in range(1, n + 1) if n % d == 0)


def controls():
    check(oracle.exact_L([1, 3, 4, 7]) == (F(1, 5), F(1, 5)))
    for n in (5, 9, 14):
        check(
            oracle.exact_k_eff(list(range(1, n)))
            == sum((F(oracle.euler_phi(q), q) for q in range(1, n)), F(0))
        )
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
    print(f"Oracle controls passed: {tested} union and void-budget cases")


def count_r3_primitive(M: int) -> int:
    cnt = 0
    for a in range(-M, M + 1):
        for b in range(-M, M + 1):
            for c in range(-M, M + 1):
                for d in range(-M, M + 1):
                    e = -(a + b + c + d)
                    if abs(e) > M:
                        continue
                    if max(abs(a), abs(b), abs(c), abs(d), abs(e)) != M:
                        continue
                    tup = (a, b, c, d, e)
                    nz = [x for x in tup if x != 0]
                    if len(nz) < 3 or nz[0] < 0:
                        continue
                    g = 0
                    for x in nz:
                        g = gcd_int(g, x)
                    if g == 1:
                        cnt += 1
    return cnt


def count_r2_hnf(M: int) -> int:
    def rref_key(cols):
        for i in range(4):
            xi, yi = cols[i]
            for j in range(i + 1, 4):
                xj, yj = cols[j]
                det = xi * yj - yi * xj
                if det != 0:
                    return tuple(
                        (F(yj * x - xj * y, det), F(-yi * x + xi * y, det))
                        for x, y in cols
                    )
        raise ValueError("Rank < 2 matrix")

    seen = set()
    for j0, j1, j2 in combinations(range(5), 3):
        rem = [k for k in range(5) if k not in (j0, j1, j2)]
        for d in range(1, M + 1):
            if M % d != 0:
                continue
            a = M // d
            for b in range(d):
                pts = []
                for y in range(-d, d + 1):
                    lo = -(a - b) * y
                    hi = M + b * y
                    x_lo = cdiv(lo, d)
                    x_hi = hi // d
                    for x in range(x_lo, x_hi + 1):
                        pts.append((x, y))
                c_j1, c_j2 = (a, 0), (b, d)
                pts_r = [p for p in pts if p not in ((0, 0), c_j1, c_j2)]
                for p1 in pts_r:
                    for p2 in pts_r:
                        if p1 == p2:
                            continue
                        c5 = [(0, 0)] * 5
                        c5[j0], c5[j1], c5[j2] = (0, 0), c_j1, c_j2
                        c5[rem[0]], c5[rem[1]] = p1, p2
                        dx0, dy0 = c5[0]
                        cols4 = [(c5[k][0] - dx0, c5[k][1] - dy0) for k in range(1, 5)]
                        g = 0
                        for i in range(4):
                            for j in range(i + 1, 4):
                                det = cols4[i][0] * cols4[j][1] - cols4[i][1] * cols4[j][0]
                                g = gcd_int(g, det)
                        if g != 1:
                            continue
                        all5 = [(0, 0)] + cols4
                        ok = True
                        for i0, i1, i2 in combinations(range(5), 3):
                            x1 = all5[i1][0] - all5[i0][0]
                            y1 = all5[i1][1] - all5[i0][1]
                            x2 = all5[i2][0] - all5[i0][0]
                            y2 = all5[i2][1] - all5[i0][1]
                            if abs(x1 * y2 - y1 * x2) > M:
                                ok = False
                                break
                        if ok:
                            seen.add(rref_key(cols4))
    return len(seen)


def verify_k1_adelic_nge8():
    # 1. Exact polynomial P(k) = 2C(k,1)-3C(k,2)+3C(k,3)-2C(k,4)+(3/4)C(k,5) >= 2*1_{k=1}+1_{k=2}
    def poly(k: int) -> F:
        return (
            2 * comb_int(k, 1)
            - 3 * comb_int(k, 2)
            + 3 * comb_int(k, 3)
            - 2 * comb_int(k, 4)
            + F(3, 4) * comb_int(k, 5)
        )

    check(poly(0) == 0 and poly(1) == 2 and poly(2) == 1)
    check(poly(3) == 0 and poly(4) == 0 and poly(5) == F(3, 4))
    # Forward differences Delta^j P(6) for j=0..5 prove P(6+t) > 0 for all t >= 0.
    cur = [poly(6 + j) for j in range(6)]
    deltas = []
    for _ in range(6):
        deltas.append(cur[0])
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    check(deltas == [F(3, 2), F(1, 4), F(0), F(9, 4), F(5, 2), F(3, 4)], deltas)
    check(all(v >= 0 for v in deltas) and deltas[0] > 0)
    # Verify falling-factorial expansion matches polynomial on k=0..10.
    for k in range(11):
        ff_val = (
            F(2) * ff(k, 1)
            - F(3, 2) * ff(k, 2)
            + F(1, 2) * ff(k, 3)
            - F(1, 12) * ff(k, 4)
            + F(1, 160) * ff(k, 5)
        )
        check(ff_val == poly(k), k, ff_val, poly(k))

    # 2. Exact counts for s=3 (M=1,2), s=2 (M=1,2), and Pick boundary check for M<=30
    c3_1 = count_r3_primitive(1)
    c3_2 = count_r3_primitive(2)
    check(c3_1 == 15 and c3_2 == 140, c3_1, c3_2)
    c2_1 = count_r2_hnf(1)
    c2_2 = count_r2_hnf(2)
    check(c2_1 == 0 and c2_2 == 135, c2_1, c2_2)
    for M in range(1, 31):
        for d in range(1, M + 1):
            if M % d != 0:
                continue
            a = M // d
            for b in range(d):
                check(a + gcd_int(b, d) + gcd_int(a - b, d) <= M + 2, M, a, b, d)
        if M >= 4:
            check(2 * sigma1(M) <= M * M, M, sigma1(M))

    # Verify M=1..4 triangle lattice point count matches <= 3M+3
    for M in range(1, 5):
        for d in range(1, M + 1):
            if M % d != 0:
                continue
            a = M // d
            for b in range(d):
                pts = 0
                for y in range(-d, d + 1):
                    x_lo = cdiv(-(a - b) * y, d)
                    x_hi = (M + b * y) // d
                    if x_hi >= x_lo:
                        pts += x_hi - x_lo + 1
                check(pts <= 3 * M + 3, M, a, b, d, pts)

    # 3. Rigorous upper bounds on error coefficients for ALL n >= 8 (monotone in n)
    K_TAIL = 20

    def certify_dim(n: int, use_exact_m2: bool):
        # e3_c >= zeta(n-1)/zeta(n) - 1 < sum_{k>=2} (k-1)/k^n
        e3_sum = sum((F(k - 1, k**n) for k in range(2, K_TAIL + 1)), F(0))
        e3_tail = F(1, (n - 2) * (K_TAIL ** (n - 2)))
        e3_coeff = 3 * (e3_sum + e3_tail)
        # Parallelograms: 15 * (2/3) * (4/(3*sqrt(3)))^(n-1) = 10 * sqrt((16/27)^(n-1))
        par_ub = 10 * sqrt_ub(F(16 ** (n - 1), 27 ** (n - 1)), 10**6)
        # Rank 3: M=2 exact 140 (or crude 5*5^3=625), M>=3 ub 5*(2M+1)^3
        r3_m2 = F(140 if use_exact_m2 else 5 * 5**3, 2**n)
        r3_mid = sum((F(5 * (2 * M + 1) ** 3, M**n) for M in range(3, K_TAIL + 1)), F(0))
        # For M >= 3, 2M+1 <= 7M/3, so 5(2M+1)^3/M^n <= (1715/27) * M^(3-n)
        r3_tail = F(1715, 27 * (n - 4) * (K_TAIL ** (n - 4)))
        r3_ub = r3_m2 + r3_mid + r3_tail
        # Rank 2: M=2 exact 135 (or crude 10*3*6*5=900), M>=3 Pick ub 10*sigma1(M)*3M*(3M-1)
        r2_m2 = F(135 if use_exact_m2 else 10 * 3 * 6 * 5, 2**n)
        r2_mid = sum((F(10 * sigma1(M) * 3 * M * (3 * M - 1), M**n) for M in range(3, K_TAIL + 1)), F(0))
        # For M >= 4, sigma1(M) <= M^2/2 and 3M(3M-1) < 9M^2 => <= 45 * M^(4-n)
        r2_tail = F(45, (n - 5) * (K_TAIL ** (n - 5)))
        r2_ub = r2_m2 + r2_mid + r2_tail
        # Rank 1: M >= 4, ub 10*(M-1)*(M-2)*(M-3)/M^n <= 10 * M^(3-n)
        r1_mid = sum((F(10 * (M - 1) * (M - 2) * (M - 3), M**n) for M in range(4, K_TAIL + 1)), F(0))
        r1_tail = F(10, (n - 4) * (K_TAIL ** (n - 4)))
        r1_ub = r1_mid + r1_tail

        a2 = F(1, 2) * e3_coeff + F(1, 160) * r1_ub
        a3 = F(1, 160) * r2_ub
        a4 = F(1, 160) * (par_ub + r3_ub)

        # Cover [11468/10000, 16049/10000] with cells of width 1/1000
        lo = 11468
        hi_end = 16049
        step = 10
        worst_margin = None
        cells = 0
        while lo < hi_end:
            hi = min(hi_end, lo + step)
            ml, mh = F(lo, 10000), F(hi, 10000)
            lhs_ub = (
                2 * mh
                - F(3, 2) * ml * ml
                + F(1, 2) * mh**3
                - F(1, 12) * ml**4
                + F(1, 160) * mh**5
                + a2 * mh * mh
                + a3 * mh**3
                + a4 * mh**4
            )
            rhs_l = (3 - ml) * (ml + 1 - C_DIL)
            rhs_h = (3 - mh) * (mh + 1 - C_DIL)
            rhs_lb = min(rhs_l, rhs_h)
            margin = rhs_lb - lhs_ub
            check(margin > 0, n, ml, mh, lhs_ub, rhs_lb)
            if worst_margin is None or margin < worst_margin:
                worst_margin = margin
            cells += 1
            lo = hi
        return worst_margin, cells

    m8, cells8 = certify_dim(8, True)
    check(m8 > F(10, 1000), m8)
    m9, cells9 = certify_dim(9, False)
    check(m9 > F(6, 1000), m9)
    print(
        f"THM_W81C_K1_ADELIC_NGE8 finite checks: r3=(15,140), r2=(0,135), "
        f"n>=8 margin>{int(m8 * 10000)}/10000 ({cells8} cells), "
        f"n>=9 zero-enum margin>{int(m9 * 10000)}/10000 ({cells9} cells)"
    )


def gen_states5():
    states = []
    for t0 in range(5):
        for t1 in range(5 - t0):
            for t2 in range(5 - t0 - t1):
                for t3 in range(5 - t1 - t2):
                    for t4 in range(5 - t2 - t3):
                        states.append((t0, t1, t2, t3, t4))
    return states


def verify_b4_tight_bounds():
    # 1. Length-agnostic 3-interval identity on all 55 triples (y0, s, y1)
    triples = [(y0, s, y1) for y0 in range(5) for s in range(5 - y0) for y1 in range(5 - s)]
    check(len(triples) == 55, len(triples))
    for y0, s, y1 in triples:
        x0, x1 = y0 + s, s + y1
        lhs = 3 * ((1 if x0 == 0 else 0) + (1 if x1 == 0 else 0))
        rhs = (s - 1) * (s - 4) + (y0 + y1) * (s - 1) - 2 * y0 * y1
        check(lhs >= rhs, (y0, s, y1), lhs, rhs)
    # Check expectation algebra at h = 1/(3m) for sample m and boundary m=15092/10000
    for m in (F(1, 3), F(11468, 10000), F(3, 2), F(15092, 10000)):
        h = F(1, 3) / m
        check(0 < h <= 1, m, h)
        exp_rhs = (
            4
            - 4 * m * (1 - h)
            + m * m * (1 - h) ** 2
            - 2 * m * h
            + 2 * m * m * h * (1 - h)
            - 2 * m * m * h * h
        )
        check(F(exp_rhs, 6) == F(3 * m * m - 12 * m + 13, 18), m, exp_rhs)
    # Void budget p0<=c-m alone forces m < 15092/10000; j=4 transport forces m < 14354/10000.
    m_3 = F(15092, 10000)
    check(3 * (m_3 + 1) ** 2 > 18 * C_DIL - 10)
    check(3 * (F(15091, 10000) + 1) ** 2 < 18 * C_DIL - 10)
    g3_hi = (4 - F(14354, 10000)) * (C_DIL - F(14354, 10000)) - F(2, 9) * (
        3 * F(14354, 10000) ** 2 - 12 * F(14354, 10000) + 13
    )
    g3_lo = (4 - F(14353, 10000)) * (C_DIL - F(14353, 10000)) - F(2, 9) * (
        3 * F(14353, 10000) ** 2 - 12 * F(14353, 10000) + 13
    )
    check(g3_hi == F(-17083, 450000000) and g3_hi < 0 < g3_lo, g3_hi, g3_lo)
    # g3'(m) = (2/3)m - c - 4/3 < 0 on [0, c]
    check(F(2, 3) * C_DIL - C_DIL - F(4, 3) < 0)

    # 2. Unit-length 5-interval Identities A and B on all 315 tuples
    states5 = gen_states5()
    check(len(states5) == 315, len(states5))
    for t0, t1, t2, t3, t4 in states5:
        X0, X1, X2 = t0 + t1 + t2, t1 + t2 + t3, t2 + t3 + t4
        d01 = lambda k: (1 if X0 == k else 0) - (1 if X1 == k else 0)
        d12 = lambda k: (1 if X1 == k else 0) - (1 if X2 == k else 0)
        lhs_a = 20 * (1 if X0 == 0 else 0)
        rhs_a = (
            16
            - 16 * t1
            - 16 * t2
            - 12 * t3
            + 4 * t4
            - ff(t0, 2)
            + 3 * ff(t1, 2)
            + 4 * ff(t2, 2)
            + 3 * ff(t3, 2)
            - ff(t4, 2)
            - 4 * t0 * t3
            - 4 * t0 * t4
            + 8 * t1 * t2
            + 8 * t1 * t3
            - 4 * t1 * t4
            + 8 * t2 * t3
            + 16 * d01(0)
            + 2 * d01(3)
            + 6 * d01(4)
            - 6 * d12(0)
            - 6 * d12(1)
            - 2 * d12(2)
        )
        check(lhs_a >= rhs_a, "IdA", (t0, t1, t2, t3, t4), lhs_a, rhs_a)
        lhs_b = 14 * (1 if X0 == 2 else 0)
        rhs_b = (
            -4 * ff(t0, 2)
            + ff(t1, 2)
            + ff(t2, 2)
            + ff(t3, 2)
            - 4 * ff(t4, 2)
            - 8 * t0 * t3
            - 4 * t0 * t4
            + 6 * t1 * t2
            - 2 * t1 * t3
            - 8 * t1 * t4
            + 6 * t2 * t3
            - ff(X0, 3)
            - 14 * d01(0)
            - 14 * d01(1)
            + 18 * d01(4)
            + 8 * d12(0)
            + 8 * d12(1)
            + 8 * d12(2)
        )
        check(lhs_b >= rhs_b, "IdB", (t0, t1, t2, t3, t4), lhs_b, rhs_b)

    # Check expectation algebra of Identity A for arbitrary m, h and optimum h=1/(4m)
    for m in (F(11468, 10000), F(29, 25), F(3, 2), F(15062, 10000)):
        h = F(1, 4) / m
        check(0 < h < HALF, m, h)
        l = [h, h, 1 - 2 * h, h, h]
        exp_a = (
            16
            + (-16 * l[1] - 16 * l[2] - 12 * l[3] + 4 * l[4]) * m
            + (
                -l[0] ** 2
                + 3 * l[1] ** 2
                + 4 * l[2] ** 2
                + 3 * l[3] ** 2
                - l[4] ** 2
                - 4 * l[0] * l[3]
                - 4 * l[0] * l[4]
                + 8 * l[1] * l[2]
                + 8 * l[1] * l[3]
                - 4 * l[1] * l[4]
                + 8 * l[2] * l[3]
            )
            * m
            * m
        )
        check(F(exp_a) / 20 == F(4 * m * m - 16 * m + 17) / 20, m, exp_a)
    # Void budget p0<=c-m alone forces m < 15062/10000;
    # combining Identity A with j=4 transport q >= 4p0/(4-m) and q <= c-m forces m < 14244/10000.
    m_5 = F(15062, 10000)
    check((2 * m_5 + 1) ** 2 > 20 * C_DIL - 16)
    check((2 * F(15061, 10000) + 1) ** 2 < 20 * C_DIL - 16)
    m_j4_hi = F(14244, 10000)
    m_j4_lo = F(14243, 10000)
    g_hi = (4 - m_j4_hi) * (C_DIL - m_j4_hi) - F(4 * m_j4_hi * m_j4_hi - 16 * m_j4_hi + 17) / 5
    g_lo = (4 - m_j4_lo) * (C_DIL - m_j4_lo) - F(4 * m_j4_lo * m_j4_lo - 16 * m_j4_lo + 17) / 5
    check(g_hi == F(-19561, 125000000) and g_hi < 0 < g_lo, g_hi, g_lo)
    # g(m) = (1/5)m^2 - (c+4/5)m + (4c-17/5), g'(m) = (2/5)m - c - 4/5 < 0 on [0, c]
    check(F(2, 5) * C_DIL - C_DIL - F(4, 5) < 0)
    g_32 = (4 - F(3, 2)) * (C_DIL - F(3, 2)) - F(4 * F(9, 4) - 24 + 17) / 5
    check(g_32 < 0, g_32)

    # Check expectation algebra of Identity B at h=1/12
    h = F(1, 12)
    l = [h, h, 1 - 2 * h, h, h]
    coeff_m2 = (
        -4 * l[0] ** 2
        + l[1] ** 2
        + l[2] ** 2
        + l[3] ** 2
        - 4 * l[4] ** 2
        - 8 * l[0] * l[3]
        - 4 * l[0] * l[4]
        + 6 * l[1] * l[2]
        - 2 * l[1] * l[3]
        - 8 * l[1] * l[4]
        + 6 * l[2] * l[3]
    )
    check(coeff_m2 == F(4, 3), coeff_m2)
    # At m=29/25, E[(X)_3]=m^3
    m_sp = F(29, 25)
    p2_lb = (4 * m_sp * m_sp - 3 * m_sp**3) / 42
    check(p2_lb == F(43732, 2625000) and p2_lb > F(166, 10000), p2_lb)
    p4_min = (m_sp**3 - m_sp * m_sp) / 12
    p4_max = m_sp**4 / 24
    t_star = p2_lb / (6 * (p4_max - p4_min))
    check(t_star == F(650, 13461) and t_star > F(482, 10000), t_star)
    # Moment-free corollary p2 + p4 >= m^2 / 36 (check at m=11468/10000 and p4<=1/50)
    check(M_LO * M_LO / 36 > F(365, 10000))
    check(M_LO * M_LO / 36 - F(1, 50) > F(165, 10000))
    # Verify exact algebraic identity: 42*p2 + 3*(m^2 - 2*p2 + 12*p4) - 4*m^2 == 36*(p2 + p4) - m^2
    for p2, p4, m2 in ((F(1, 10), F(1, 20), F(1)), (F(43732, 2625000), F(1, 50), m_sp * m_sp)):
        lhs_exact = 42 * p2 + 3 * (m2 - 2 * p2 + 12 * p4) - 4 * m2
        check(lhs_exact == 36 * (p2 + p4) - m2, lhs_exact)
    print(
        f"THM_W81C_B4_TIGHT_BOUNDS finite checks: unit m<14244/10000 (void-only 15062/10000), "
        f"var m<14354/10000 (void-only 15092/10000), p2(29/25,m^3)={p2_lb}, t*={t_star}, p2+p4>=m^2/36"
    )


def verify_primal_witness(witness: dict, m: F, h: F, check_r3: bool = False):
    lens = [h, h, 1 - 2 * h, h, h]
    total = F(0)
    for t, w in witness.items():
        check(len(t) == 5 and all(v >= 0 for v in t), t)
        check(t[0] + t[1] + t[2] <= 4 and t[1] + t[2] + t[3] <= 4 and t[2] + t[3] + t[4] <= 4, t)
        check(w >= 0, t, w)
        total += w
    check(total == 1, total)
    for i in range(5):
        check(sum((w * t[i] for t, w in witness.items()), F(0)) == m * lens[i], i)
        check(sum((w * ff(t[i], 2) for t, w in witness.items()), F(0)) == (m * lens[i]) ** 2, i)
    for i in range(5):
        for j in range(i + 1, 5):
            check(
                sum((w * t[i] * t[j] for t, w in witness.items()), F(0)) == m * m * lens[i] * lens[j],
                (i, j),
            )
    marg = []
    for s in range(3):
        p = {}
        for t, w in witness.items():
            x = t[s] + t[s + 1] + t[s + 2]
            p[x] = p.get(x, F(0)) + w
        marg.append(p)
    check(marg[0] == marg[1] and marg[1] == marg[2], marg)
    if check_r3:
        r3 = sum((w * ff(t[0] + t[1] + t[2], 3) for t, w in witness.items()), F(0))
        check(r3 == m**3, r3)
    return marg[0]


def verify_sharpness_barriers():
    ex_p0_tight = {
        (0, 0, 0, 0, 1): F(3, 160),
        (0, 0, 0, 1, 0): F(13, 160),
        (0, 0, 1, 0, 0): F(89, 240),
        (0, 0, 1, 0, 1): F(7, 160),
        (0, 0, 1, 0, 3): F(1, 120),
        (0, 0, 1, 1, 2): F(1, 160),
        (0, 0, 1, 2, 1): F(1, 40),
        (0, 0, 3, 1, 0): F(1, 60),
        (0, 0, 4, 0, 0): F(7, 480),
        (0, 1, 0, 0, 0): F(13, 160),
        (0, 1, 0, 0, 1): F(7, 480),
        (0, 1, 0, 1, 0): F(1, 80),
        (0, 1, 3, 0, 0): F(1, 40),
        (0, 1, 3, 0, 1): F(23, 480),
        (0, 2, 0, 2, 0): F(1, 160),
        (0, 3, 0, 1, 0): F(1, 120),
        (1, 0, 0, 0, 0): F(3, 160),
        (1, 0, 0, 0, 1): F(1, 16),
        (1, 0, 0, 1, 0): F(7, 480),
        (1, 0, 1, 0, 0): F(7, 160),
        (1, 0, 3, 1, 0): F(23, 480),
        (2, 1, 1, 0, 0): F(1, 32),
    }
    p_a = verify_primal_witness(ex_p0_tight, F(3, 2), F(1, 6), False)
    check(p_a.get(0, F(0)) == F(1, 10) and F(1, 10) < C_DIL - F(3, 2), p_a)
    # Check exact P_max = 21/25 < 8951/10000 = m + 1 - c (fails j=4 I3 transport!)
    pmax_a = min(
        F(sum(((j - k) * p_a.get(k, F(0)) for k in range(1, j)), F(0))) / (j - F(3, 2))
        for j in (2, 3, 4, 5)
    )
    check(pmax_a == F(21, 25) and pmax_a < F(3, 2) + 1 - C_DIL == F(8951, 10000), pmax_a)

    ex_p2_tight = {
        (0, 0, 0, 0, 0): F(406789, 2250000),
        (0, 0, 0, 0, 1): F(1122329, 23625000),
        (0, 0, 0, 1, 0): F(130094, 2953125),
        (0, 0, 0, 1, 2): F(15979, 15750000),
        (0, 0, 1, 0, 0): F(151409, 375000),
        (0, 0, 1, 0, 2): F(115217, 31500000),
        (0, 0, 1, 1, 1): F(115217, 15750000),
        (0, 0, 1, 2, 0): F(841, 180000),
        (0, 0, 2, 1, 0): F(841, 90000),
        (0, 0, 3, 0, 0): F(6728, 65625),
        (0, 0, 3, 0, 1): F(81577, 5906250),
        (0, 0, 3, 1, 0): F(81577, 11812500),
        (0, 1, 0, 0, 0): F(1122329, 23625000),
        (0, 1, 2, 0, 0): F(115217, 15750000),
        (0, 1, 2, 0, 1): F(841, 90000),
        (0, 1, 2, 1, 0): F(841, 90000),
        (0, 1, 3, 0, 0): F(211091, 47250000),
        (0, 2, 1, 0, 0): F(841, 180000),
        (1, 0, 0, 0, 0): F(2129441, 47250000),
        (1, 0, 1, 0, 0): F(115217, 15750000),
        (1, 0, 2, 0, 1): F(841, 90000),
        (1, 0, 2, 1, 0): F(841, 90000),
        (1, 0, 3, 0, 0): F(81577, 11812500),
        (1, 1, 2, 0, 0): F(841, 90000),
        (2, 0, 1, 0, 0): F(841, 180000),
    }
    m_sp = F(29, 25)
    p_b = verify_primal_witness(ex_p2_tight, m_sp, F(1, 12), True)
    check(p_b.get(2, F(0)) == F(43732, 2625000), p_b)
    check(p_b.get(2, F(0)) + p_b.get(4, F(0)) == F(m_sp * m_sp) / 36, p_b)

    # Confirm EX_W80C_PERTURBED_SUBPOISSON (t=1/20) differs from ex_p2_tight, sits strictly above both
    # floors, AND is realized verbatim inside OBJ_W81C_FIVE_INTERVAL_B4 at h=1/12 by 27-state witness.
    p4_min = (m_sp**3 - m_sp * m_sp) / 12
    p4_max = m_sp**4 / 24
    p4_pert = p4_min + F(1, 20) * (p4_max - p4_min)
    p2_pert = (m_sp * m_sp - m_sp**3 + 12 * p4_pert) / 2
    pert_law = {
        0: 1 - m_sp + F(m_sp * m_sp) / 2 - F(m_sp**3) / 6 + p4_pert,
        1: m_sp - m_sp * m_sp + F(m_sp**3) / 2 - 4 * p4_pert,
        2: p2_pert,
        3: F(m_sp**3 - 24 * p4_pert) / 6,
        4: p4_pert,
    }
    check(p_b != pert_law)
    check(p2_pert > F(172, 10000) and p2_pert > p_b.get(2, F(0)))
    check(p2_pert + p4_pert > F(380, 10000) and p2_pert + p4_pert > F(m_sp * m_sp) / 36)

    ex_pert_5sym = {
        (0, 0, 0, 0, 0): F(101309549, 562500000),
        (0, 0, 0, 0, 1): F(76549937, 1687500000),
        (0, 0, 0, 1, 0): F(149714849, 3375000000),
        (0, 0, 0, 1, 2): F(4093147, 1125000000),
        (0, 0, 1, 0, 0): F(1837933, 4500000),
        (0, 0, 1, 0, 1): F(656821, 112500000),
        (0, 0, 1, 0, 2): F(387701, 375000000),
        (0, 0, 1, 1, 1): F(387701, 187500000),
        (0, 0, 1, 2, 0): F(1766941, 1125000000),
        (0, 0, 1, 3, 0): F(387701, 375000000),
        (0, 0, 2, 1, 0): F(539081, 31250000),
        (0, 0, 3, 0, 0): F(104769257, 1125000000),
        (0, 0, 3, 0, 1): F(25927189, 1687500000),
        (0, 0, 3, 1, 0): F(14911771, 3375000000),
        (0, 1, 0, 0, 0): F(147183439, 3375000000),
        (0, 1, 2, 0, 0): F(6419353, 562500000),
        (0, 1, 2, 0, 1): F(841, 90000),
        (0, 1, 2, 1, 0): F(841, 90000),
        (0, 1, 3, 0, 0): F(10158439, 1687500000),
        (0, 2, 1, 0, 0): F(841, 180000),
        (1, 0, 0, 0, 0): F(16199429, 337500000),
        (1, 0, 2, 0, 1): F(841, 90000),
        (1, 0, 2, 1, 0): F(841, 90000),
        (1, 0, 3, 0, 0): F(2496929, 168750000),
        (1, 1, 1, 0, 0): F(656821, 112500000),
        (2, 0, 1, 0, 0): F(656821, 225000000),
        (2, 1, 0, 0, 0): F(394429, 225000000),
    }
    p_c = verify_primal_witness(ex_pert_5sym, m_sp, F(1, 12), True)
    check(p_c == pert_law, p_c, pert_law)
    print(
        "BARRIER_W81C_B4_5SYM_SHARPNESS finite checks: 22-state p0=1/10 (P_max=21/25), "
        "25-state p2=10933/656250, & 27-state EX_W80C_PERTURBED_SUBPOISSON witnesses"
    )


def verify_step8_bridge_and_barriers():
    # 1. Packing (B) monotonicity: Q'(x) = (x - P) + (1 - mu - e0/mu) > 0 for x >= 1 >= P
    coeff = 1 - MU - E0 / MU
    check(coeff == F(24449, 53000) and coeff > 0, coeff)

    # 2. Perturbed B<=3 stability: ((3-m)(m+1-c)-m(2-m)) - delta*(c-m) == (3-3c-delta*c)+(c+delta)*m
    delta = F(56, 1000)
    delta_star = ((3 - 3 * C_DIL) + C_DIL * M_LO) / (C_DIL - M_LO)
    check(delta_star == F(644983, 11452500) and delta < delta_star, delta_star)
    for m in (M_LO, F(13, 10), F(15, 10), C_DIL):
        num = (3 - m) * (m + 1 - C_DIL) - m * (2 - m)
        check(num == (3 - 3 * C_DIL) + C_DIL * m, m, num)
        check(num - delta * (C_DIL - m) > 0, m)
    check(((3 - 3 * C_DIL) + C_DIL * M_LO) - delta * (C_DIL - M_LO) == F(3643, 25000000))

    # 3. Four obstructions in BARRIER_W81C_STEP8_REALIZATION
    pairs = ((2, 3), (5, 7), (11, 13), (17, 19), (29, 31))
    ratios = [F(p * q, p + q - 1) for p, q in pairs]
    check(ratios[0] == F(3, 2) and ratios[1] == F(35, 11))
    check(all(r1 < r2 for r1, r2 in zip(ratios, ratios[1:])), ratios)
    # Single {2,3} Poisson cloud at s=1/20, m0=11468/10000, q=1/20
    s = F(1, 20)
    q = F(1, 20)
    letter_coeff = M_LO / 2 + 5 * s
    m_orig = M_LO + 8 * s
    m_y = M_LO + 12 * s
    check(letter_coeff == F(8234, 10000) and letter_coeff <= 1)
    check(m_orig + q == F(15968, 10000) and m_orig + q < C_DIL)
    check(m_y + q == F(17968, 10000) and m_y + q > F(42, 25))
    # Harmonic divergence vs letter convergence for q >= p+1, q <= 2p (p >= 2)
    for p, qp in pairs:
        check(p + 1 <= qp <= 2 * p)
        check(F(p + qp, p**3) <= F(3, p * p))
        check(F((p - 1) * (qp - 1), p**3) >= F(1, 2 * p))
    # Flat band enlargement at R=2: (R+1)/2 * m_lo = 17202/10000 > C_DIL
    check(F(3, 2) * M_LO == F(17202, 10000) and F(3, 2) * M_LO > C_DIL)
    # Check finite-prime omission U={101} stays inside I3 window at m_lo, q=2/5 and below 14244/10000
    m_y_101 = M_LO * F(101, 100)
    check(m_y_101 + F(2, 5) < C_DIL and m_y_101 < F(14244, 10000))
    print(
        f"THM_W81C_ZERO_TSPLIT_BRIDGE & BARRIER_W81C_STEP8_REALIZATION finite checks: "
        f"delta*={delta_star}, {{2,3}} gap=17968 vs 15968, R=2 2lambda=17202/10000"
    )


def main():
    controls()
    verify_k1_adelic_nge8()
    verify_b4_tight_bounds()
    verify_sharpness_barriers()
    verify_step8_bridge_and_barriers()
    print("ALL WAVE 81C VERIFICATION CHECKS PASSED")


if __name__ == "__main__":
    main()
