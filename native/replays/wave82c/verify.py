"""Wave 82C. Pure int/Fraction verification for:
1. THM_W82C_K1_CUBIC_SWEEP (one-line cubic polynomial P_3^{(j)}(k) = k(k-j)(k-j-1)/j
   excluding K=1 EX_W35A_ADELIC_LATTICE_ND on n=4 [14330,16049]/10^4,
   n=5 [12600,16049]/10^4, n=6 [12150,16049]/10^4, and all n>=7 [11990,16049]/10^4).
2. THM_W82C_K1_ADELIC_NGE6 (OBJ_W82C_PRIMITIVE_VOID closure of K=1
   EX_W35A_ADELIC_LATTICE_ND for ALL n>=6 and ALL bounded measurable S subset R^{n-1}:
   n=7 via Q_5 + pure Beckner/1/C^7, n=6 via Q_6 + exact rational B_5 polynomial
   integrals (502/3003 and 159/32768) + exact int discrete 1D convolution upper
   bounds + shell tails + exact a=1 GL_2(Z)-HNF R_2^{(4)} counts).
3. BARRIER_W82C_K1_N345_CEILING (exact rational primal witnesses at m=11469/10000:
   contiguous 9-point single-window X witness on {0..8} satisfying full I_3 and
   deg<=5 moment bounds for n=3,4,5, and 5-point primitive-void Z_x witness on
   {0,1,2,7,8} at n=5 with 100-term zeta(5) bracket and n=5 fourth-moment bound)."""
from collections import Counter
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
        raise ValueError(context)


C_DIL = F(16049, 10000)
M_LO = F(11468, 10000)
M_BAR = F(11469, 10000)
MU_P = F(53, 100)
E0 = F(461, 10**5)


def cdiv(a: int, b: int) -> int:
    return -((-a) // b)


def ceil_frac(x: F, scale: int = 10000) -> F:
    return F(cdiv(x.numerator * scale, x.denominator), scale)


def gcd_int(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def phi(n: int) -> int:
    return sum(1 for k in range(1, n + 1) if gcd_int(k, n) == 1)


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


def poly_mul(p, q):
    res = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_int01(p) -> F:
    return sum((F(c) / (i + 1) for i, c in enumerate(p)), F(0))


def zeta_ub(s: int, k_tail: int = 30) -> F:
    # zeta(s) < sum_{k=1}^{k_tail} k^{-s} + 1 / ((s-1) * k_tail^{s-1})
    return sum((F(1, k**s) for k in range(1, k_tail + 1)), F(0)) + F(
        1, (s - 1) * (k_tail ** (s - 1))
    )


def zeta_lb(s: int, k_tail: int = 30) -> F:
    return sum((F(1, k**s) for k in range(1, k_tail + 1)), F(0))


def e3_ub(n: int, k_tail: int = 40) -> F:
    # Exact ratio upper bound 3 * (zeta(n-1)/zeta(n) - 1) for fixed n
    return 3 * (F(zeta_ub(n - 1, k_tail)) / zeta_lb(n, k_tail) - 1)


def e3_ub_monotone(n: int, k_tail: int = 40) -> F:
    # Manifestly nonincreasing in n: 3 * (zeta(n-1)/zeta(n) - 1) < 3 * sum_{k>=2} (k-1)/k^n
    mid = sum((F(k - 1, k**n) for k in range(2, k_tail + 1)), F(0))
    tail = F(1, (n - 2) * (k_tail ** (n - 2)))
    return 3 * (mid + tail)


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


def verify_cubic_sweep():
    # Exact identity: P_3^{(j)}(k) = k(k-j)(k-j-1)/j = (j-1)*k - (2(j-1)/j)*(k)_2 + (1/j)*(k)_3
    for j in range(2, 7):
        for k in range(16):
            p_val = F(k * (k - j) * (k - j - 1), j)
            ff_val = (
                F(j - 1) * ff(k, 1)
                - F(2 * (j - 1), j) * ff(k, 2)
                + F(1, j) * ff(k, 3)
            )
            check(p_val == ff_val, j, k, p_val, ff_val)
            if k == 0 or k in (j, j + 1):
                check(p_val == 0, j, k, p_val)
            elif 1 <= k < j:
                check(p_val - (j - k) == F((j - k) * (j - k) * (k - 1), j), j, k)
                check(p_val >= j - k, j, k, p_val)
            else:
                check(p_val > 0, j, k, p_val)

    # Rigorous cell certification on [lo_int/10000, 16049/10000] (step 10/10000).
    # For g_j(m) = (j-m)(m+1-c) - [(j-1)m - (2(j-1)/j)m^2 + (m^3 + e3*m^2)/j],
    # use endpoint bounds for monotone parts on each cell [ml, mh].
    def certify(n: int, j: int, lo_int: int) -> F:
        e3 = e3_ub(n, 40)
        lo = lo_int
        hi_end = 16049
        step = 10
        worst = None
        while lo < hi_end:
            hi = min(hi_end, lo + step)
            ml, mh = F(lo, 10000), F(hi, 10000)
            lhs_ub = (
                F(j - 1) * mh
                - F(2 * (j - 1), j) * ml * ml
                + (mh**3 + e3 * mh * mh) / j
            )
            rhs_lb = min((j - ml) * (ml + 1 - C_DIL), (j - mh) * (mh + 1 - C_DIL))
            margin = rhs_lb - lhs_ub
            check(margin > 0, n, j, ml, mh, lhs_ub, rhs_lb)
            if worst is None or margin < worst:
                worst = margin
            lo = hi
        return worst

    # Wait: with cell width 10/10000 we lose ~0.002 from separating ml and mh; use step=2 near edge!
    def certify_adaptive(n: int, j: int, lo_int: int, e3: F) -> F:
        stack = [(lo_int, 16049)]
        worst = None
        while stack:
            lo, hi = stack.pop()
            ml, mh = F(lo, 10000), F(hi, 10000)
            lhs_ub = (
                F(j - 1) * mh
                - F(2 * (j - 1), j) * ml * ml
                + (mh**3 + e3 * mh * mh) / j
            )
            rhs_lb = min((j - ml) * (ml + 1 - C_DIL), (j - mh) * (mh + 1 - C_DIL))
            margin = rhs_lb - lhs_ub
            if margin > 0:
                if worst is None or margin < worst:
                    worst = margin
            else:
                check(hi - lo > 1, n, j, lo, hi, margin)
                mid = (lo + hi) // 2
                stack.append((mid, hi))
                stack.append((lo, mid))
        return worst

    m4 = certify_adaptive(4, 4, 14330, e3_ub(4, 40))
    m5 = certify_adaptive(5, 3, 12600, e3_ub(5, 40))
    m6 = certify_adaptive(6, 3, 12150, e3_ub(6, 40))
    m7 = certify_adaptive(7, 3, 11990, e3_ub_monotone(7, 40))
    check(m4 > 0 and m5 > 0 and m6 > 0 and m7 > 0)
    print(
        f"THM_W82C_K1_CUBIC_SWEEP passed: n=4(j=4) [14330,16049] (+{int(m4*100000)}/10^5), "
        f"n=5(j=3) [12600,16049] (+{int(m5*1000000)}/10^6), "
        f"n=6(j=3) [12150,16049] (+{int(m6*100000)}/10^5), "
        f"n>=7(j=3) [11990,16049] (+{int(m7*100000)}/10^5)"
    )


def count_r3s4_by_type(M: int):
    d = Counter()
    for a in range(1, M + 1):
        for b in range(-M, M + 1):
            if b == 0:
                continue
            for c in range(-M, M + 1):
                if c == 0:
                    continue
                for e in range(-M, M + 1):
                    if e == 0:
                        continue
                    if max(a, abs(b), abs(c), abs(e)) != M:
                        continue
                    if gcd_int(gcd_int(a, b), gcd_int(c, e)) != 1:
                        continue
                    d[tuple(sorted((a, abs(b), abs(c), abs(e))))] += 1
    return d


def f1d_rigorous_ub(c5, B: int, cache: dict) -> F:
    nz = tuple(sorted((abs(x) for x in c5 if x != 0), reverse=True))
    if nz in cache:
        return cache[nz]
    C = nz[0]
    rest = nz[1:]
    k = len(rest)
    S = sum(rest)
    if S <= C:
        cache[nz] = F(1)
        return F(1)
    dp = [1]
    denom = 1
    for a in rest:
        w = 2 * a * B
        denom *= w
        ps = [0]
        for v in dp:
            ps.append(ps[-1] + v)
        dp = [
            ps[min(i + 1, len(dp))] - ps[max(0, i + 1 - w)]
            for i in range(len(dp) + w - 1)
        ]
    lo = max(0, B * (S - C) - k + 1)
    hi = min(len(dp) - 1, B * (S + C))
    res = F(sum(dp[lo : hi + 1]), denom)
    cache[nz] = res
    return res


def count_z4_r2_exact(M: int) -> int:
    def key4(cols):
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
    for j0, j1 in combinations(range(4), 2):
        rem = [k for k in range(4) if k not in (j0, j1)]
        for b in range(M):
            if gcd_int(b, M) != 1:
                continue
            pts = []
            for y in range(-M, M + 1):
                x_lo = cdiv(b * y - M, M)
                x_hi = (b * y + M) // M
                for x in range(x_lo, x_hi + 1):
                    if (x, y) == (0, 0) or gcd_int(x, y) != 1:
                        continue
                    if (x, y) in ((1, 0), (-1, 0), (b, M), (-b, -M)):
                        continue
                    pts.append((x, y))
            for p1 in pts:
                for p2 in pts:
                    if p1 == p2 or p1 == (-p2[0], -p2[1]):
                        continue
                    if abs(p1[0] * p2[1] - p1[1] * p2[0]) > M:
                        continue
                    cols = [(0, 0)] * 4
                    cols[j0], cols[j1] = (1, 0), (b, M)
                    cols[rem[0]], cols[rem[1]] = p1, p2
                    g = 0
                    for i in range(4):
                        for j in range(i + 1, 4):
                            g = gcd_int(
                                g,
                                cols[i][0] * cols[j][1] - cols[i][1] * cols[j][0],
                            )
                    if g != 1:
                        continue
                    seen.add(key4(cols))
    return len(seen)


def count_z4_r2_ub_prim(M: int) -> F:
    tot = 0
    for b in range(M):
        if gcd_int(b, M) != 1:
            continue
        pts = []
        for y in range(0, M + 1):
            x_lo = cdiv(b * y - M, M)
            x_hi = (b * y + M) // M
            for x in range(x_lo, x_hi + 1):
                if y == 0 and x <= 0:
                    continue
                if gcd_int(x, y) != 1:
                    continue
                if (x, y) in ((1, 0), (b, M)):
                    continue
                pts.append((x, y))
        for i, p1 in enumerate(pts):
            for j, p2 in enumerate(pts):
                if i != j and abs(p1[0] * p2[1] - p1[1] * p2[0]) <= M:
                    tot += 1
    # 6 choices of J0, 4 sign choices of (p1, p2), divide by 16 for Z_x
    return F(6 * tot, 4)


def verify_quartic_poly(r: int):
    # Q_r(k) = (k-1)(k-2)(k-r)(k-r-1) / (2r(r+1)) >= 1_{k=0} for all k >= 0
    denom = 2 * r * (r + 1)

    def q_val(k: int) -> F:
        return F((k - 1) * (k - 2) * (k - r) * (k - r - 1), denom)

    check(q_val(0) == 1 and q_val(1) == 0 and q_val(2) == 0)
    check(q_val(r) == 0 and q_val(r + 1) == 0)
    for k in range(3, r):
        check(q_val(k) > 0, r, k)
    # Forward differences at 0 extract exact falling-factorial coeffs c_0..c_4
    cur = [q_val(j) for j in range(5)]
    deltas = []
    for _ in range(5):
        deltas.append(cur[0])
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    facts = [1, 1, 2, 6, 24]
    cs = [F(deltas[i]) / facts[i] for i in range(5)]
    for k in range(15):
        check(
            sum((cs[i] * ff(k, i) for i in range(5)), F(0)) == q_val(k),
            r,
            k,
        )
    # Verify global strict convexity on R via discriminant of f''(u) = 2c2 + 6c3 u + 12c4 u^2
    a_q, b_q, c_q = 12 * cs[4], 6 * cs[3], 2 * cs[2]
    check(a_q > 0 and b_q * b_q - 4 * a_q * c_q < 0, r, a_q, b_q, c_q)
    # Verify f'(u) < 0 on [0, 1.3] (since f'' > 0, f' is strictly increasing, so check f'(13/10) < 0)
    fp_hi = cs[1] + 2 * cs[2] * F(13, 10) + 3 * cs[3] * F(13, 10) ** 2 + 4 * cs[4] * F(13, 10) ** 3
    check(fp_hi < 0, r, fp_hi)
    # Verify |supp|=3 cancellation: cs[3] + 4 * cs[4] * C_DIL < 0
    check(cs[3] + 4 * cs[4] * C_DIL < 0, r, cs[3], cs[4])
    return cs


def verify_k1_adelic_nge6():
    # 1. Exact rational B_5 polynomial integrals (Riesz rearrangement on d=5):
    # int_0^1 (1-t^2)^2 dt = 8/15; cap5(u) = (15/8) int_u^1 (1-t^2)^2 dt = 1 - (15/8)u + (5/4)u^3 - (3/8)u^5
    cap5 = [F(1), F(-15, 8), F(0), F(5, 4), F(0), F(-3, 8)]
    check(cap5[0] == 1 and sum(cap5, F(0)) == 0)
    # Differentiate cap5(u) to verify cap5'(u) = -(15/8)(1-u^2)^2
    deriv = [cap5[i] * i for i in range(1, len(cap5))]
    check(deriv == [F(-15, 8), F(0), F(15, 4), F(0), F(-15, 8)], deriv)
    b5_par = 5 * 32 * poly_int01([F(0)] * 4 + poly_mul(cap5, cap5))
    check(b5_par == F(502, 3003), b5_par)
    cap5_half = [c * (F(1, 2) ** i) for i, c in enumerate(cap5)]
    b5_h3 = 5 * poly_int01([F(0)] * 4 + cap5_half)
    check(b5_h3 == F(159, 512), b5_h3)
    b5_22 = 5 * 32 * poly_int01([F(0)] * 4 + poly_mul(cap5, cap5_half))
    check(b5_22 == F(23735, 48048), b5_22)
    # Elementary Fubini bound: E_x[alpha_x] <= 2^{-n} for all measurable B of volume m!
    ev6_ub = F(1, 64)

    # 2. Exact quartic polynomials Q_5 (for n=7) and Q_6 (for n=6)
    c5 = verify_quartic_poly(5)
    c6 = verify_quartic_poly(6)
    check(c5 == [F(1), F(-1), F(1, 2), F(-2, 15), F(1, 60)], c5)
    check(c6 == [F(1), F(-1), F(1, 2), F(-5, 42), F(1, 84)], c6)

    # 3. Exact r3 |supp|=4 type counts for M=1..5 and Pick verification for A([-1,1]^2)
    r3_types = {M: count_r3s4_by_type(M) for M in range(1, 6)}
    r3_totals = {M: sum(r3_types[M].values()) for M in range(1, 6)}
    check(
        r3_totals == {1: 8, 2: 112, 3: 512, 4: 1280, 5: 2944},
        r3_totals,
    )
    for M in range(1, 16):
        for b in range(M):
            if gcd_int(b, M) != 1:
                continue
            pts = 0
            for y in range(-M, M + 1):
                x_lo = cdiv(b * y - M, M)
                x_hi = (b * y + M) // M
                if x_hi >= x_lo:
                    pts += x_hi - x_lo + 1
            check(pts == 4 * M + 5, M, b, pts)

    # 4. Exact r2 counts for M=1..4 (a=1 GL_2(Z)-HNF, phi(M) matrices)
    r2_ex = {M: count_z4_r2_exact(M) for M in range(1, 5)}
    check(r2_ex == {1: 0, 2: 48, 3: 384, 4: 576}, r2_ex)
    # Verify Pick upper bound 3*phi(M)*M*(2M-1) dominates exact counts and prim-line counts
    r2_prim = {M: count_z4_r2_ub_prim(M) for M in range(5, 9)}
    check(
        r2_prim == {5: F(240), 6: F(90), 7: F(660), 8: F(438)},
        r2_prim,
    )
    for M in range(2, 5):
        check(F(r2_ex[M], 16) <= F(3 * phi(M) * M * (2 * M - 1)), M)
    for M in range(5, 9):
        check(r2_prim[M] <= F(3 * phi(M) * M * (2 * M - 1)), M)

    # 5. Certify n=7 low-m window [11468, 12500]/10^4 (ZERO Riesz, ZERO 1D bound, pure Beckner + 1/C^7!)
    bk6 = sqrt_ub(F(16**6, 27**6), 10**6)
    r3_n7 = F(0)
    for M in range(1, 6):
        for lam, cnt in r3_types[M].items():
            for s in product((-1, 1), repeat=4):
                c0 = -sum(lam[i] * s[i] for i in range(4))
                C = max(abs(c0), max(lam))
                if C == 1:
                    r3_n7 += F(cnt, 16) * F(2, 3) * bk6
                else:
                    r3_n7 += F(cnt, 16 * (C**7))
    r3_n7 += sum((F(4 * (M**4 - (M - 1) ** 4), M**7) for M in range(6, 40)), F(0))
    r3_n7 += F(16, 3 * (39**3))
    r2_n7 = 4 * (
        sum((F(r2_ex[M], 16 * (M**7)) for M in (2, 3, 4)), F(0))
        + sum((F(r2_prim[M]) / (M**7) for M in range(5, 9)), F(0))
        + sum((F(3 * phi(M) * M * (2 * M - 1), M**7) for M in range(9, 40)), F(0))
        + F(6, 3 * (39**3))
    )

    def eval_f(cs, u: F) -> F:
        return sum((cs[i] * (u**i) for i in range(5)), F(0))

    def certify_zx(n: int, cs, lo_int: int, hi_int: int, r3_c: F, r2_c: F, ev_ub: F) -> F:
        z_hi = zeta_ub(n, 30)
        z_lo = zeta_lb(n, 30)
        lo = lo_int
        step = 10
        worst = None
        while lo < hi_int:
            hi = min(hi_int, lo + step)
            ml, mh = F(lo, 10000), F(hi, 10000)
            # f is decreasing and globally convex on [0, 1.3];
            # alpha_x in [0,1] with E[alpha_x] <= ev_ub gives E[f(mu_x)] <= f(mu_max) + ev_ub * (f(mu_max/2) - f(mu_max)).
            # Upper bound mu_max from below by ml / z_hi, and upper bound mu_max/2 from below by ml / (2*z_hi);
            #Wait: check! f(u) + ev*(f(u/2) - f(u)) = (1-ev)*f(u) + ev*f(u/2), BOTH strictly decreasing in u!
            u_lb = F(ml) / z_hi
            check(F(mh) / z_lo <= F(13, 10), n, mh, z_lo)
            f_ub = (1 - ev_ub) * eval_f(cs, u_lb) + ev_ub * eval_f(cs, F(u_lb) / 2)
            e4_ub = r3_c * (mh**3) + r2_c * (mh**2)
            p1_ub = mh * (f_ub + cs[4] * e4_ub)
            rhs_lb = min((2 - ml) * (ml + 1 - C_DIL), (2 - mh) * (mh + 1 - C_DIL))
            margin = rhs_lb - p1_ub
            check(margin > 0, n, ml, mh, p1_ub, rhs_lb)
            if worst is None or margin < worst:
                worst = margin
            lo = hi
        return worst

    r3_n7_ub = ceil_frac(r3_n7, 10000)
    r2_n7_ub = ceil_frac(r2_n7, 10000)
    check(r3_n7 <= r3_n7_ub and r2_n7 <= r2_n7_ub)
    m7_zx = certify_zx(7, c5, 11468, 12500, r3_n7_ub, r2_n7_ub, F(1, 128))
    check(m7_zx > F(3174, 100000), m7_zx)

    # 6. Certify n=6 low-m window [11468, 12200]/10^4 (exact Riesz B_5 + exact int discrete 1D bound B=16 + shell tail!)
    # Sanity check discrete 1D upper bound on (-2,-1,0,1,2) (exact 5/6)
    cache1d = {}
    check(f1d_rigorous_ub((2, -1, 0, 1, 2), 16, cache1d) >= F(5, 6))
    r3_n6 = F(0)
    for M in range(1, 6):
        for lam, cnt in r3_types[M].items():
            for s in product((-1, 1), repeat=4):
                c5_vec = (-sum(lam[i] * s[i] for i in range(4)),) + tuple(
                    lam[i] * s[i] for i in range(4)
                )
                C = max(abs(x) for x in c5_vec)
                s_abs = tuple(sorted(abs(x) for x in c5_vec))
                f1 = f1d_rigorous_ub(c5_vec, 16, cache1d)
                if C == 1:
                    r3_n6 += F(cnt, 16) * F(2, 3) * b5_par
                elif s_abs == (0, 1, 1, 2, 2):
                    r3_n6 += F(cnt, 16 * (2**6)) * b5_22 * f1
                elif s_abs == (1, 1, 2, 2, 2):
                    r3_n6 += F(cnt, 16 * (2**6)) * b5_h3 * f1
                else:
                    r3_n6 += F(cnt, 16 * (C**6)) * f1
    r3_n6 += sum((F(4 * (M**4 - (M - 1) ** 4), M**6) for M in range(6, 50)), F(0))
    r3_n6 += F(16, 2 * (49**2))
    r2_n6 = 4 * (
        sum((F(r2_ex[M], 16 * (M**6)) for M in (2, 3, 4)), F(0))
        + sum((F(r2_prim[M]) / (M**6) for M in range(5, 9)), F(0))
        + sum((F(3 * phi(M) * M * (2 * M - 1), M**6) for M in range(9, 50)), F(0))
        + F(6, 2 * (49**2))
    )
    r3_n6_ub = ceil_frac(r3_n6, 10000)
    r2_n6_ub = ceil_frac(r2_n6, 10000)
    check(r3_n6 <= r3_n6_ub and r2_n6 <= r2_n6_ub)
    m6_zx = certify_zx(6, c6, 11468, 12200, r3_n6_ub, r2_n6_ub, ev6_ub)
    check(m6_zx > F(526, 100000), m6_zx)
    print(
        f"THM_W82C_K1_ADELIC_NGE6 passed: b5_par={b5_par}, b5_h3={b5_h3}, b5_22={b5_22}, ev6={ev6_ub}, "
        f"r3_n6<={r3_n6_ub} ({cdiv(r3_n6.numerator*10000, r3_n6.denominator)}/10^4), "
        f"r2_n6<={r2_n6_ub} ({cdiv(r2_n6.numerator*10000, r2_n6.denominator)}/10^4), "
        f"r3_n7<={r3_n7_ub} ({cdiv(r3_n7.numerator*10000, r3_n7.denominator)}/10^4), "
        f"r2_n7<={r2_n7_ub} ({cdiv(r2_n7.numerator*10000, r2_n7.denominator)}/10^4), "
        f"n=7 [11468,12500] (+{int(m7_zx*100000)}/10^5), "
        f"n=6 [11468,12200] (+{int(m6_zx*100000)}/10^5)"
    )


def solve_exact(A, b):
    n = len(b)
    mat = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if mat[r][col] != 0)
        mat[col], mat[piv] = mat[piv], mat[col]
        d = mat[col][col]
        mat[col] = [F(x) / d for x in mat[col]]
        for r in range(n):
            if r != col and mat[r][col] != 0:
                fac = mat[r][col]
                mat[r] = [mat[r][j] - fac * mat[col][j] for j in range(n + 1)]
    return [mat[i][n] for i in range(n)]


def verify_n345_barriers():
    # 1. Single-window X moment barrier EX_W82C_K1_MOMENT_BARRIER at m=11469/10000
    # Contiguous support {0..8}: assign mass 1/10^5 to each of {2, 5, 6, 7} and solve
    # for the remaining 5 weights on {0, 1, 3, 4, 8} matching r in {0, 1, 2, 3, 4}:
    # E[X]=m, E[(X)_2]=m^2, E[(X)_3]=m^3+(13/100)m^2, E[(X)_4]=m^4.
    fixed_x = {2: F(1, 10**5), 5: F(1, 10**5), 6: F(1, 10**5), 7: F(1, 10**5)}
    sup_x = (0, 1, 3, 4, 8)
    targets_x = [F(1), M_BAR, M_BAR**2, M_BAR**3 + F(13, 100) * (M_BAR**2), M_BAR**4]
    rhs_x = [
        targets_x[r] - sum((fixed_x[k] * ff(k, r) for k in fixed_x), F(0))
        for r in range(5)
    ]
    A_x = [[F(ff(k, r)) for k in sup_x] for r in range(5)]
    w_x = solve_exact(A_x, rhs_x)
    p_x = dict(fixed_x)
    for k, wk in zip(sup_x, w_x):
        p_x[k] = wk
    check(set(p_x.keys()) == set(range(9)) and all(p_x[k] > 0 for k in range(9)), p_x)
    check(sum((p_x[k] for k in range(9)), F(0)) == 1)
    for r in range(5):
        check(sum((p_x[k] * ff(k, r) for k in range(9)), F(0)) == targets_x[r], r)
    e5_x = sum((p_x[k] * ff(k, 5) for k in range(9)), F(0))
    # Strict 5th-moment cap against n=5 Beckner M=1 parallelogram bound (5120/2187)
    par5_bk = F(5120, 2187)
    check(M_BAR**5 <= e5_x < M_BAR**5 + par5_bk * (M_BAR**4), e5_x)
    # 100-term lower bound on 3*(zeta(n-1)/zeta(n)-1) for n=5 (hence also n=3,4)
    e3_5_lb = 3 * (F(zeta_lb(4, 100)) / zeta_ub(5, 100) - 1)
    check(F(13, 100) <= e3_5_lb, e3_5_lb)
    check(e3_5_lb <= 3 * (F(zeta_lb(3, 100)) / zeta_ub(4, 100) - 1))
    check(e3_5_lb <= 3 * (F(zeta_lb(2, 100)) / zeta_ub(3, 100) - 1))
    # Verify full I_3 at q = c - m, P = m + 1 - c:
    q_bar = C_DIL - M_BAR
    P_bar = M_BAR + 1 - C_DIL
    check(F(0) <= q_bar <= F(1) and M_BAR + q_bar <= C_DIL)
    # Anchor (A): 2(m-1) >= P^2
    anchor_gap = 2 * (M_BAR - 1) - P_bar**2
    check(anchor_gap == F(9, 250000) and anchor_gap > 0, anchor_gap)
    # Packing (B): (m-1)(1 - e0/mu) + b^2/2 - b*P >= 0 with b = m - mu
    b_bar = M_BAR - MU_P
    check(0 < b_bar < 1)
    pack_gap = (M_BAR - 1) * (1 - F(E0) / MU_P) + F(b_bar * b_bar) / 2 - b_bar * P_bar
    check(pack_gap > 0, pack_gap)
    # Transport for ALL integers j >= 2: explicit j=2..9, then nondecreasing affine tail j >= 9
    for j in range(2, 10):
        lhs = sum(((j - k) * p_x.get(k, F(0)) for k in range(1, j)), F(0))
        check(lhs > (j - M_BAR) * P_bar, j, lhs, (j - M_BAR) * P_bar)
    # Since supp(p_x) = {0..8}, for all j >= 9: sum_{1<=k<j}(j-k)p_k - (j-m)P = j(1-p_0-P) - m(1-P).
    check(1 - p_x[0] >= P_bar)
    check(9 * (1 - p_x[0]) - M_BAR > (9 - M_BAR) * P_bar)
    check(p_x[0] <= q_bar)

    # 2. Primitive-void Z_x degree-4 barrier EX_W82C_ZX_N5_BARRIER at n=5, m=11469/10000, e4=4
    mu_z = F(11059595, 10000000)
    z5_lo = zeta_lb(5, 100)
    z5_hi = zeta_ub(5, 100)
    # Certify 0 < alpha = 2(1 - mu_z*zeta(5)/m) < 1/32 = 2^{-5} strictly via 100-term zeta(5) bracket
    alpha_lo = 2 * (1 - F(mu_z * z5_hi) / M_BAR)
    alpha_hi = 2 * (1 - F(mu_z * z5_lo) / M_BAR)
    check(F(0) < alpha_lo and alpha_hi < F(1, 32), alpha_lo, alpha_hi)
    # Verify dimension-5 counting cap (support-four rank three plus rank two) (same argument as n=7 with n=5 exponents) admits excess 4
    r3_types = {M: count_r3s4_by_type(M) for M in range(1, 6)}
    r2_ex = {M: count_z4_r2_exact(M) for M in range(1, 5)}
    r2_prim = {M: count_z4_r2_ub_prim(M) for M in range(5, 9)}
    bk4 = sqrt_ub(F(16**4, 27**4), 10**6)
    r3_n5 = F(0)
    for M in range(1, 6):
        for lam, cnt in r3_types[M].items():
            for s in product((-1, 1), repeat=4):
                c0 = -sum(lam[i] * s[i] for i in range(4))
                C = max(abs(c0), max(lam))
                r3_n5 += F(cnt, 16) * (F(2, 3) * bk4 if C == 1 else F(1, C**5))
    r3_n5 += sum((F(4 * (M**4 - (M - 1) ** 4), M**5) for M in range(6, 40)), F(0))
    r3_n5 += F(16, 39)
    r2_n5 = 4 * (
        sum((F(r2_ex[M], 16 * (M**5)) for M in (2, 3, 4)), F(0))
        + sum((F(r2_prim[M]) / (M**5) for M in range(5, 9)), F(0))
        + sum((F(3 * phi(M) * M * (2 * M - 1), M**5) for M in range(9, 40)), F(0))
        + F(6, 39)
    )
    e4_n5_ub = r3_n5 * (M_BAR**3) + r2_n5 * (M_BAR**2)
    check(e4_n5_ub > 16, e4_n5_ub)
    # Solve exact 5-point law on {0, 1, 2, 7, 8}
    sup_z = (0, 1, 2, 7, 8)
    A_z = [[F(ff(k, r)) for k in sup_z] for r in range(5)]
    b_z = [F(1), mu_z, mu_z**2, mu_z**3, mu_z**4 + F(4)]
    w_z = solve_exact(A_z, b_z)
    check(all(w > 0 for w in w_z), w_z)
    check(sum(w_z, F(0)) == 1)
    for r in range(5):
        check(sum((w_z[i] * ff(sup_z[i], r) for i in range(5)), F(0)) == b_z[r], r)
    rhs_j2 = (2 - M_BAR) * P_bar
    check(rhs_j2 == F(4623802, 10**7), rhs_j2)
    check(M_BAR * w_z[0] > rhs_j2, M_BAR * w_z[0], rhs_j2)
    # Anchor and packing also hold at m=11469/10000 for this j=2 excess
    e5_err_ub = ceil_frac(F(e5_x - M_BAR**5) / (M_BAR**4), 10000)
    check(F(e5_x - M_BAR**5) / (M_BAR**4) <= e5_err_ub and e5_err_ub < par5_bk)
    print(
        f"BARRIER_W82C_K1_N345_CEILING passed (m=11469/10000): anchor={anchor_gap}, "
        f"X 9-pt contiguous e5_err<={e5_err_ub} (<5120/2187), "
        f"2p1~{int(2*p_x[1]*10000)}/10^4 (trunc), 2p1+p2>{int((2*p_x[1]+p_x[2])*10000)}/10^4>{int((3-M_BAR)*P_bar*10000)}/10^4; "
        f"Z_x 5-pt (n=5, e4=4<{int(e4_n5_ub)}) alpha in ({int(alpha_lo*10**8)}/10^8, {cdiv(alpha_hi.numerator*10**8, alpha_hi.denominator)}/10^8) subset (0,1/32), "
        f"m*p0>{int(M_BAR*w_z[0]*100000)}/10^5>{rhs_j2}"
    )


def main():
    controls()
    verify_cubic_sweep()
    verify_k1_adelic_nge6()
    verify_n345_barriers()
    print("ALL WAVE 82C VERIFICATION CHECKS PASSED")


if __name__ == "__main__":
    main()
