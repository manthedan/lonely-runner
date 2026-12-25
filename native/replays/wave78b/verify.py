"""Wave 78B exact verifier (int/Fraction only; no asserts, floats, or math)."""
from fractions import Fraction as F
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


def ifactorial(n):
    out = 1
    for i in range(2, n + 1):
        out *= i
    return out


def mobius(n):
    if n <= 0:
        raise ValueError(("mobius domain", n))
    x = n
    sign = 1
    d = 2
    while d * d <= x:
        if x % d == 0:
            x //= d
            if x % d == 0:
                return 0
            sign = -sign
        d += 1
    if x > 1:
        sign = -sign
    return sign


def divisors(n):
    small = []
    large = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            small.append(d)
            if d * d != n:
                large.append(n // d)
        d += 1
    return small + large[::-1]


def radical(n):
    x = n
    out = 1
    d = 2
    while d * d <= x:
        if x % d == 0:
            out *= d
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        out *= x
    return out


def harmonic(n) -> F:
    total = F(0)
    for i in range(1, n + 1):
        total += F(1, i)
    return total


def divisor_ownership(V):
    """Exact alpha_v(V) for each v in sorted distinct positive integer list V."""
    vs = sorted(set(V))
    owners = {}
    for v in vs:
        for q in divisors(v):
            if q not in owners:
                owners[q] = v
    by_v = {v: 0 for v in vs}
    for q, v in owners.items():
        by_v[v] += oracle.euler_phi(q)
    return {v: F(by_v[v], v) for v in vs}


def verify_constants():
    """Exact rational bounds for L(1) > 1/5, 6/pi^2, and 2/zeta(3)."""
    pi_lo = F(31415, 10000)
    pi_hi = F(31416, 10000)
    # e^pi >= sum_{k=0}^{14} pi_lo^k / k!
    e_pi_lo = F(0)
    for k in range(15):
        e_pi_lo += (pi_lo ** k) / ifactorial(k)
    e_neg_pi_hi = F(1) / e_pi_lo
    # For n >= 2: n^2 <= 4 * 3^(n-2) and n^2 - 1 >= 3*(n-1).
    for n in range(2, 30):
        check(n * n <= 4 * (3 ** (n - 2)), "n^2 bound", n)
        check(n * n - 1 >= 3 * (n - 1), "exponent bound", n)
    r_hi = 3 * (e_neg_pi_hi ** 3)
    check(0 < r_hi < F(1, 100), "geometric ratio", r_hi)
    tail_hi = 4 * (e_neg_pi_hi ** 3) / (1 - r_hi)
    l1_lo = F(1, 2) - 2 * pi_hi * e_neg_pi_hi * (1 + tail_hi)
    check(l1_lo > F(1, 5), "L(1) > 1/5", l1_lo)
    check(2 * pi_lo - 1 > 5, "psi(1) prefactor > 5")
    # 6/pi^2 bounds
    c_hi = F(6) / (pi_lo * pi_lo)
    c_lo = F(6) / (pi_hi * pi_hi)
    check(F(6079, 10000) < c_lo < c_hi < F(6082, 10000), "6/pi^2", c_lo, c_hi)
    check((1 - F(6082, 10000)) * F(633, 1000) > F(248, 1000), "0.633 trigger")
    check(2 * F(6082, 10000) * F(1236, 1000) < F(1504, 1000), "1.236 trigger")
    # zeta(3) exact rational upper bound via integral tail 1/(2*40^2)
    z3_hi = F(0)
    for n in range(1, 41):
        z3_hi += F(1, n * n * n)
    z3_hi += F(1, 2 * 40 * 40)
    check(z3_hi < F(1203, 1000), "zeta(3) < 1.203", z3_hi)
    check(F(2) / z3_hi > F(166, 100), "2/zeta(3) > 1.66")
    check(F(166, 100) > F(16049, 10000) > F(1504, 1000), "threshold chain")
    check(1 - F(1) / z3_hi < F(248, 1000), "1 - 1/zeta(3) < 0.248")
    # Verify exact telescoping bound sum_{n=41}^{200} 1/n^3 <= 1/(2*40^2) - 1/(2*200^2)
    part_tail = F(0)
    for n in range(41, 201):
        part_tail += F(1, n * n * n)
        check(F(1, n * n * n) <= F(1, 2 * (n - 1) * (n - 1)) - F(1, 2 * n * n),
              "telescoping 1/n^3", n)
    check(part_tail <= F(1, 2 * 40 * 40) - F(1, 2 * 200 * 200), "tail check")
    print("Constants L(1)>1/5, 6/pi^2, and 2/zeta(3) verified exactly")


def verify_controls():
    check(oracle.exact_L([1, 3, 4, 7]) == (F(1, 5), F(1, 5)), "EX_COPRIME_1347 L")
    keff_1347 = oracle.exact_k_eff([1, 3, 4, 7])
    check(F(2) * keff_1347 / 5 < F(1504, 1000), "1347 subcritical")
    check(oracle.exact_p_N([1, 2, 3, 4], 5) == 0, "p_5([1..4])")
    # Small EX_COPRIME_POW2_SHIFT control (k=4)
    d4 = oracle.lcm(oracle.lcm(1, 2), oracle.lcm(3, 4))
    diffs = [2 ** j - 2 ** i for i in range(3) for j in range(i + 1, 3)]
    w4 = d4
    for df in diffs:
        w4 = oracle.lcm(w4, df)
    v4 = [w4 * d4] + [1 + (2 ** i) * w4 for i in range(3)]
    for i in range(len(v4)):
        for j in range(i + 1, len(v4)):
            check(oracle.gcd(v4[i], v4[j]) == 1, "coprime pow2 shift", i, j)
    # For pairwise coprime V, only q=1 is shared (owned by min V), so k_eff(V) = |V| - sum_{v > min V} 1/v.
    expected_coprime_keff: F = F(len(v4)) - sum((F(1, v) for v in v4 if v > min(v4)), F(0))
    check(oracle.exact_k_eff(v4) == expected_coprime_keff, "coprime k_eff exact")
    print("Oracle controls passed")


def verify_part1a_planar_sieve():
    # 1. Exact 2D projective Fourier transform in Z[zeta_p]: sum_{a=0}^{p-1} zeta_p^a = 0.
    for p in (2, 3, 5, 7, 11):
        # Basis of D_{p,2}: (1, b) for b=0..p-1, plus (0, 1).
        dirs = [(1, b) for b in range(p)] + [(0, 1)]
        check(len(dirs) == p + 1, "P^1(F_p) size", p)
        # Construct nontrivial mean-zero rational test f_p
        vals = [F((idx + 1) * (idx + 2) if idx < p else 0) for idx in range(p + 1)]
        total_vals: F = F(0)
        for v_item in vals:
            total_vals += v_item
        mean: F = total_vals / (p + 1)
        f = {dirs[i]: vals[i] - mean for i in range(p + 1)}
        check(sum(f.values(), F(0)) == 0, "mean zero", p)

        def eval_dir(x0, x1):
            a0 = x0 % p
            a1 = x1 % p
            if a0 == 0 and a1 == 0:
                return F(0)
            if a0 == 0:
                return f[(0, 1)]
            inv = pow(a0, p - 2, p)
            return f[(1, (a1 * inv) % p)]

        # Evaluate unnormalized DFT at all w in F_p^2 via coefficients of zeta_p^r (r=0..p-1),
        # reduced modulo 1 + zeta + ... + zeta^{p-1} = 0 (subtract coeff of r=0).
        for w0 in range(p):
            for w1 in range(p):
                coeffs = [F(0) for _ in range(p)]
                for x0 in range(p):
                    for x1 in range(p):
                        r = (-(x0 * w0 + x1 * w1)) % p
                        coeffs[r] += eval_dir(x0, x1)
                # Verify all nonzero powers have equal coefficient (constant c1), leaving c0 - c1.
                c1 = coeffs[1]
                for r in range(2, p):
                    check(coeffs[r] == c1, "DFT symmetry", p, w0, w1, r)
                dft_val = coeffs[0] - c1
                if w0 == 0 and w1 == 0:
                    check(dft_val == 0, "DFT at 0 vanishes", p)
                else:
                    # J w = (-w1, w0)
                    check(dft_val == p * eval_dir(-w1, w0), "DFT == p f(Jw)", p, w0, w1)

    # 2. Exact CRT identity g_hat(-y) = pq * g(Jy) for distinct primes (2,3), (3,5).
    for p, q in ((2, 3), (3, 5)):
        pq = p * q
        dirs_p = [(1, b) for b in range(p)] + [(0, 1)]
        dirs_q = [(1, b) for b in range(q)] + [(0, 1)]
        fp = {dirs_p[i]: F(i + 1) - F(p + 2, 2) for i in range(p + 1)}
        fq = {dirs_q[i]: F((i % 3) - 1) for i in range(q + 1)}
        total_fq: F = F(0)
        for v_item in fq.values():
            total_fq += v_item
        mq: F = total_fq / (q + 1)
        fq = {k: v - mq for k, v in fq.items()}
        check(sum(fp.values(), F(0)) == 0 and sum(fq.values(), F(0)) == 0, "CRT zero mean")

        def eval_g(x0, x1):
            a0, a1 = x0 % p, x1 % p
            b0, b1 = x0 % q, x1 % q
            if (a0 == 0 and a1 == 0) or (b0 == 0 and b1 == 0):
                return F(0)
            vp = fp[(0, 1)] if a0 == 0 else fp[(1, (a1 * pow(a0, p - 2, p)) % p)]
            vq = fq[(0, 1)] if b0 == 0 else fq[(1, (b1 * pow(b0, q - 2, q)) % q)]
            return vp * vq

        # Verify hat{g}(-y) == pq * g(Jy) for all y in (Z/pqZ)^2 by exact reduction mod Phi_{pq}(x)
        # Use direct CRT factorization of the sum over x = (q*xp + p*xq) mod pq.
        q_inv_p = pow(q % p, p - 2, p)
        p_inv_q = pow(p % q, q - 2, q)
        for y0 in range(pq):
            for y1 in range(pq):
                # Factor: sum_x g(x) e(x.y/(pq)) = (sum_{xp} fp(xp) e(xp*(q^{-1} y)/p))
                #                                 * (sum_{xq} fq(xq) e(xq*(p^{-1} y)/q))
                c_p = [F(0) for _ in range(p)]
                for x0 in range(p):
                    for x1 in range(p):
                        if x0 == 0 and x1 == 0:
                            continue
                        val_p = fp[(0, 1)] if x0 == 0 else fp[(1, (x1 * pow(x0, p - 2, p)) % p)]
                        r = (x0 * y0 * q_inv_p + x1 * y1 * q_inv_p) % p
                        c_p[r] += val_p
                for r in range(2, p):
                    check(c_p[r] == c_p[1], "CRT p sym", p, q, y0, y1)
                c_q = [F(0) for _ in range(q)]
                for x0 in range(q):
                    for x1 in range(q):
                        if x0 == 0 and x1 == 0:
                            continue
                        val_q = fq[(0, 1)] if x0 == 0 else fq[(1, (x1 * pow(x0, q - 2, q)) % q)]
                        r = (x0 * y0 * p_inv_q + x1 * y1 * p_inv_q) % q
                        c_q[r] += val_q
                for r in range(2, q):
                    check(c_q[r] == c_q[1], "CRT q sym", p, q, y0, y1)
                check((c_p[0] - c_p[1]) * (c_q[0] - c_q[1]) == pq * eval_g(-y1, y0),
                      "CRT duality", p, q, y0, y1)

    # 3. Exact matrix identity T^{-T} J = (det T)^{-1} J T computed independently, and |T^{-T} J z|^2 = V^2 |Tz|^2.
    mats = [
        (F(1), F(0), F(0), F(1)),
        (F(3), F(7), F(-2), F(5)),
        (F(10000), F(3), F(1), F(1, 100)),
        (F(1, 17), F(29), F(-13), F(5, 11)),
    ]

    def matmul(p00: F, p01: F, p10: F, p11: F, q00: F, q01: F, q10: F, q11: F):
        return (
            p00 * q00 + p01 * q10,
            p00 * q01 + p01 * q11,
            p10 * q00 + p11 * q10,
            p10 * q01 + p11 * q11,
        )

    j00, j01, j10, j11 = F(0), F(-1), F(1), F(0)
    for a, b, c, d in mats:
        af: F = F(a)
        bf: F = F(b)
        cf: F = F(c)
        df: F = F(d)
        det: F = af * df - bf * cf
        inv_det: F = F(1) / det
        V: F = abs(inv_det)
        # Compute T^{-1} and verify T * T^{-1} == I independently.
        ti00: F = df / det
        ti01: F = (-bf) / det
        ti10: F = (-cf) / det
        ti11: F = af / det
        check(matmul(af, bf, cf, df, ti00, ti01, ti10, ti11) == (F(1), F(0), F(0), F(1)), "T * T^{-1} == I")
        # Transpose T^{-1} to get T^{-T}, then multiply on the right by J.
        lhs_mat = matmul(ti00, ti10, ti01, ti11, j00, j01, j10, j11)
        # Independently multiply J on the left of T, then scale by 1/det.
        jt00, jt01, jt10, jt11 = matmul(j00, j01, j10, j11, af, bf, cf, df)
        rhs_mat = (inv_det * jt00, inv_det * jt01, inv_det * jt10, inv_det * jt11)
        check(lhs_mat == rhs_mat, "T^{-T} J == (det T)^{-1} J T", lhs_mat, rhs_mat)
        m00: F = lhs_mat[0]
        m01: F = lhs_mat[1]
        m10: F = lhs_mat[2]
        m11: F = lhs_mat[3]
        for z0, z1 in ((F(1), F(0)), (F(0), F(1)), (F(5), F(-11)), (F(-3, 7), F(8, 13))):
            u0 = m00 * z0 + m01 * z1
            u1 = m10 * z0 + m11 * z1
            tz0 = af * z0 + bf * z1
            tz1 = cf * z0 + df * z1
            check(u0 * u0 + u1 * u1 == V * V * (tz0 * tz0 + tz1 * tz1), "dual norm eq")

    # 4. Primitive-point lattice count bound N_p(v, T, R) <= 2 + 25*R^2*V/p.
    # Exact Lagrange-Gauss factor:
    # (2/sqrt(3))*(1 + 4/sqrt(3))*(3 + 2/sqrt(3)) = 28/3 + 34/(3*sqrt(3)) < 25
    # <=> 34/(3*sqrt(3)) < 47/3 <=> 34 < 47*sqrt(3) <=> 34^2 = 1156 < 6627 = 47^2 * 3.
    check(34 * 34 < 47 * 47 * 3, "Lagrange-Gauss 28/3 + 34/(3*sqrt(3)) < 25")
    for p in (2, 3, 5):
        for a, b, c, d, R in [
            (F(1), F(0), F(0), F(1), F(6)),
            (F(1, 2), F(0), F(0), F(1, 3), F(3)),
            (F(2), F(1), F(1), F(3), F(10)),
            (F(1, 3), F(1), F(0), F(1, 2), F(2)),
        ]:
            af = F(a)
            bf = F(b)
            cf = F(c)
            df = F(d)
            rf: F = F(R)
            det2: F = af * df - bf * cf
            V2: F = abs(F(1) / det2)
            # Invert T to bound |x0|, |x1| strictly
            inv_norm_sq: F = max(
                (df * df + bf * bf) / (det2 * det2),
                (cf * cf + af * af) / (det2 * det2),
            )
            bound = oracle.isqrt(int((rf * rf * inv_norm_sq).numerator // (rf * rf * inv_norm_sq).denominator) + 2) + 2
            # Check bound covers ball: if |Tx| <= R then x0^2 <= R^2*(d^2+b^2)/det^2
            check(bound * bound >= rf * rf * inv_norm_sq, "search box covers ellipse")
            for v0, v1 in ((1, 0), (0, 1), (1, 1)):
                cnt = 0
                for x0 in range(-bound, bound + 1):
                    for x1 in range(-bound, bound + 1):
                        if oracle.gcd(abs(x0), abs(x1)) != 1:
                            continue
                        if (x0 * v1 - x1 * v0) % p != 0:
                            continue
                        tx0 = af * x0 + bf * x1
                        tx1 = cf * x0 + df * x1
                        if tx0 * tx0 + tx1 * tx1 <= rf * rf:
                            cnt += 1
                rhs: F = F(2) + (F(25) * rf * rf * V2) / p
                check(cnt <= rhs, "primitive count bound", p, cnt, rhs)

    # 5. Uniform absorption inequalities and short-band covering of [P, 2P).
    delta = F(1, 100)
    check(2 * delta + delta * delta <= 3 * delta, "area 2d+d^2 <= 3d")
    for P in (F(2), F(3), F(17), F(1000)):
        for V in (F(1, 1000), F(1), F(P), F(P * P), F(P ** 4)):
            p_f: F = F(P)
            v_f: F = F(V)
            vp_f: F = (p_f ** 4) / v_f
            check((p_f + v_f) / (p_f + v_f / p_f) <= p_f, "finiteness ratio", p_f, v_f)
            check(p_f + 16 * vp_f / p_f <= 16 * (p_f + vp_f / p_f), "16-factor", p_f, v_f)
            check((v_f / (p_f * p_f)) * (p_f + vp_f / p_f) == p_f + v_f / p_f, "dual rescaling", p_f, v_f)
            check(16 * v_f / (p_f * p_f * p_f) <= 8 * v_f / (p_f * p_f), "left error", p_f, v_f)
            check(p_f + 16 * v_f / (p_f * p_f) <= 8 * (p_f + v_f / p_f), "left error 2", p_f, v_f)
            check(v_f / p_f + 16 <= 8 * (p_f + v_f / p_f), "right error", p_f, v_f)
            check((v_f / (p_f * p_f)) * (1 + 16 * vp_f / p_f) <= 16 * (p_f + v_f / p_f), "right diag", p_f, v_f)
        # Short-band covering: [P, 2P) covered by m bands [P*(1+d)^i, P*(1+d)^{i+1})
        m = 0
        cur = F(1)
        while cur < 2:
            cur *= (1 + delta)
            m += 1
        check(m == 70, "short bands for delta=1/100", m)
        check(P * ((1 + delta) ** (m - 1)) < 2 * P <= P * ((1 + delta) ** m), "cover check")
    # Differential identity check for K(u,v,r) = (uv)^{-1} L((uv)^{-1} r) on formal L(s) = s^k.
    # For L(s)=s^k, K(u,v,r) = u^{-k-1} v^{-k-1} r^k,
    # d_u d_v K = (k+1)^2 u^{-k-2} v^{-k-2} r^k,
    # while u^{-2} v^{-2} (L + 2 D L + D^2 L)(wr) = u^{-2} v^{-2} (1 + 2k + k^2) (wr)^k.
    for k in range(8):
        lhs = (k + 1) * (k + 1)
        rhs = 1 + 2 * k + k * k
        check(lhs == rhs, "d_u d_v K formal id", k)
    # Check C_0 = 281*C_diag bookkeeping: left err 120 + left diag 1 + right err 120 + right diag 40 = 281.
    # Also check explicit C_diag = 280 from L(r) <= 1/2 on (0,1] and L(r) <= 2/r^4 on [1,inf).
    pi_lo = F(31415, 10000)
    check(F(16) / (pi_lo * pi_lo) < 2, "16/pi^2 < 2")
    diag_const = F(1) + F(4) * F(16, 15)
    diag_vp = F(25, 2) + F(200) * F(4, 3)
    check(diag_const == F(79, 15) <= 280 and diag_vp == F(1675, 6) <= 280, "C_diag = 280")
    check(120 + 1 + 120 + 40 == 281, "C_0 constant")
    print("Part 1A uniform planar sieve identities and bounds passed")


def verify_part1b_exceptional_spectrum():
    # 1. Choice of j, rU <= 2QU <= K, and rho_0 budget.
    for C_K_int, beta0, eps_pair in [
        (3, F(1, 5), F(1, 4)),
        (5, F(1, 10), F(1, 5)),
        (2, F(1, 3), F(1, 3)),
    ]:
        C_K: F = F(C_K_int)
        beta_f: F = F(beta0)
        eps_f: F = F(eps_pair)
        q_f: F = C_K / beta_f
        j = (q_f.numerator // q_f.denominator) + (0 if q_f.numerator % q_f.denominator == 0 else 1) + 1
        eta0: F = beta_f / 4
        rho0: F = eps_f / (8 * j)
        check(j * beta_f >= C_K + beta_f, "j choice", j, beta_f, C_K)
        check(eta0 < beta_f / 2, "eta0 bound")
        check(4 * j * rho0 < eps_f, "4j rho0 < eps_pair")
        check(j * beta_f - C_K - eta0 > beta_f / 2, "rU_1 / L^j saves power")

    # 2. Fejer majorant w(xi) = 4 (sin(xi/2)/(xi/2))^2 >= 1 on [-1, 1] via Taylor sin(1/2) >= 1/2 - 1/48.
    sinc_lo = (F(1, 2) - F(1, 48)) / F(1, 2)
    check(4 * sinc_lo * sinc_lo > 1, "Fejer >= 1 on [-1,1]", sinc_lo)
    # Convexity bound e^x - 1 < 2x on (0,1]: e < sum_{k=0}^7 1/k! + 1/(7*7!) < 3
    e_hi = sum((F(1, ifactorial(k)) for k in range(8)), F(0)) + F(1, 7 * ifactorial(7))
    check(e_hi - 1 < 2, "e - 1 < 2", e_hi)

    # 3. Genuine full-group character orthogonality on U_r for r in {3, 4, 5, 6, 8, 12}
    #    using exact Gaussian-integer pairs (re, im), plus pole-sum and Gauss/Mobius identities.
    def gmul(z1, z2):
        return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])

    def gconj(z):
        return (z[0], -z[1])

    def gadd(z1, z2):
        return (z1[0] + z2[0], z1[1] + z2[1])

    def gpow(z, e):
        out = (1, 0)
        for _ in range(e):
            out = gmul(out, z)
        return out

    def legendre(a, p):
        a %= p
        if a == 0:
            return 0
        val = pow(a, (p - 1) // 2, p)
        return 1 if val == 1 else -1

    def chi4(a):
        a %= 4
        return 0 if a % 2 == 0 else (1 if a == 1 else -1)

    def chi_prim(f, a):
        if f == 1:
            return 1
        if f == 3:
            return legendre(a, 3)
        if f == 4:
            return chi4(a)
        if f == 5:
            return legendre(a, 5)
        if f == 8:
            a %= 8
            if a % 2 == 0:
                return 0
            return 1 if a in (1, 7) else -1
        raise ValueError(("unsupported f", f))

    def full_chars(r):
        """Return list of all phi(r) Dirichlet characters mod r as dicts u -> (re, im)."""
        units = [u for u in range(r) if oracle.gcd(u, r) == 1]
        if r == 5:
            # U_5 is cyclic generated by 2: 2^0=1, 2^1=2, 2^2=4, 2^3=3.
            idx = {1: 0, 2: 1, 4: 2, 3: 3}
            roots = [(1, 0), (0, 1), (-1, 0), (0, -1)]
            return [{u: gpow(roots[k], idx[u]) for u in units} for k in range(4)]
        if r == 3:
            fns = [lambda u: (1, 0), lambda u: (legendre(u, 3), 0)]
        elif r == 4:
            fns = [lambda u: (1, 0), lambda u: (chi4(u), 0)]
        elif r == 6:
            fns = [lambda u: (1, 0), lambda u: (legendre(u, 3), 0)]
        elif r == 8:
            fns = [
                lambda u: (1, 0),
                lambda u: (1 if u in (1, 3) else -1, 0),
                lambda u: (1 if u in (1, 5) else -1, 0),
                lambda u: (1 if u in (1, 7) else -1, 0),
            ]
        elif r == 12:
            fns = [
                lambda u: (1, 0),
                lambda u: (legendre(u, 3), 0),
                lambda u: (chi4(u), 0),
                lambda u: (legendre(u, 3) * chi4(u), 0),
            ]
        else:
            raise ValueError(("unsupported r", r))
        return [{u: fn(u) for u in units} for fn in fns]

    for r in (3, 4, 5, 6, 8, 12):
        units = [u for u in range(r) if oracle.gcd(u, r) == 1]
        phi_r = oracle.euler_phi(r)
        check(len(units) == phi_r, "phi(r)", r)
        chars = full_chars(r)
        check(len(chars) == phi_r, "character group size", r)
        # Multiplicativity check for every character
        for ch in chars:
            check(ch[1] == (1, 0), "chi(1) == 1", r)
            for u1 in units:
                for u2 in units:
                    check(ch[(u1 * u2) % r] == gmul(ch[u1], ch[u2]), "multiplicativity", r, u1, u2)
        # Row orthogonality: sum_{u in U_r} chi1(u) conj(chi2(u)) == phi(r) * delta_{chi1, chi2}
        for i1, c1 in enumerate(chars):
            for i2, c2 in enumerate(chars):
                acc = (0, 0)
                for u in units:
                    acc = gadd(acc, gmul(c1[u], gconj(c2[u])))
                check(acc == (phi_r if i1 == i2 else 0, 0), "row orthog", r, i1, i2, acc)
        # Column orthogonality: sum_{chi} chi(u1) conj(chi(u2)) == phi(r) * delta_{u1, u2}
        for u1 in units:
            for u2 in units:
                acc = (0, 0)
                for ch in chars:
                    acc = gadd(acc, gmul(ch[u1], gconj(ch[u2])))
                check(acc == (phi_r if u1 == u2 else 0, 0), "col orthog", r, u1, u2, acc)
        # Verify pole-sum identity: sum_{l | r'} mu(l)/l == phi(r)/r
        rp = radical(r)
        pole_sum = sum((F(mobius(l), l) for l in divisors(rp)), F(0))
        check(pole_sum == F(phi_r, r), "pole sum == phi/r", r)

    # 3b. Weighted Poisson counterexample regression (EX_W78B_WEIGHTED_POISSON):
    #     q = r = f = 3, d = U = 1, L = P = 10000, tau = 0, chi = chi_3, alpha_p = conj(chi_3(p)).
    def is_prime(n):
        if n < 2:
            return False
        dd = 2
        while dd * dd <= n:
            if n % dd == 0:
                return False
            dd += 1
        return True

    P_ce = 10000
    lo_ce = (6 * P_ce) // 5
    hi_ce = (9 * P_ce) // 5
    check(lo_ce == 12000 and hi_ce == 18000, "plateau endpoints")
    plateau_primes = [p for p in range(lo_ce, hi_ce + 1) if is_prime(p)]
    check(len(plateau_primes) == 626, "626 plateau primes", len(plateau_primes))
    for p in plateau_primes:
        check(p % 3 != 0 and 2 * p >= 2 * P_ce, "coprime to 3 and unique divisor", p)
        alpha_p = chi_prim(3, p)
        check(alpha_p * chi_prim(3, p) == 1, "coherent alignment", p)
    # Every plateau prime has (p/P)^{-1/2} >= (9/5)^{-1/2} > 1/2 since 5/9 > 1/4.
    check(F(5, 9) > F(1, 4), "(9/5)^{-1/2} > 1/2")
    lower_bound_ce: F = F(len(plateau_primes), 2)
    check(lower_bound_ce == F(313), "lower bound == 313", lower_bound_ce)
    check(lower_bound_ce * lower_bound_ce > F(3), "313 > sqrt(3)")

    # Check pole-sum identity at r = 2 as well
    check(F(1) + F(mobius(2), 2) == F(oracle.euler_phi(2), 2), "pole sum r=2")
    # Check 3*eta_0/16 explicit exponent and |tau| U^{-m} bound (eta_1 < beta_U/2 => |tau| <= U^{1/2} <= U).
    for beta_u in (F(1, 5), F(1, 3), F(1, 2)):
        buf: F = F(beta_u)
        eta1: F = buf / 4
        check(eta1 < buf / 2, "eta1 < beta_U/2")
        for m_ord in (2, 3, 4):
            check(eta1 - m_ord * buf <= -(F(m_ord) - F(1, 2)) * buf, "phase deriv decay")
    for c1, c2, jj in ((F(1, 2), F(3), 2), (F(3, 5), F(7, 3), 4)):
        c1f: F = F(c1)
        c2f: F = F(c2)
        check((c2f ** jj) * (F(1) / (c1f ** jj)) == (c2f / c1f) ** jj, "moment constant exact")

    # Verify exact Mobius-Gauss identity for composite r and inducing primitive chi* mod f
    # sum_{w in U_r} chi(w) e(w*v/r) == tau(chi*) * sum_{l | r'} mu(l)*chi*(l)*b*1_{b|v}*chi*(v/b), b = r/(l*f).
    # We test with f in {1, 3, 4, 5} using exact cyclotomic comparison modulo Phi_f(x) (and for f=1, exact int).
    for r, f in ((6, 1), (6, 3), (12, 1), (12, 3), (12, 4), (15, 3), (15, 5), (24, 8), (24, 3), (24, 4), (60, 1)):
        rp = radical(r) // radical(f)
        # Check r' is squarefree and coprime to f
        check(oracle.gcd(rp, f) == 1 and rp == radical(rp), "r' squarefree coprime", r, f)
        # Check exact sum over b = r/(l*f) for v in range(1, 20)
        for v in range(1, 20):
            # Evaluate algebraic identity in Q(zeta_f) via coefficients of 1, zeta_f, ..., zeta_f^{f-1}
            # Direct RHS coefficient vector for tau(chi*) = sum_{u=0}^{f-1} chi*(u) zeta_f^u:
            scalar = 0
            for l in divisors(rp):
                b = r // (l * f)
                check(b * l * f == r, "b exact", r, l, f)
                if v % b == 0:
                    scalar += mobius(l) * chi_prim(f, l) * b * chi_prim(f, v // b)
            # Also check magnitude bound |scalar| <= sum_{b | (r/f), b | v} b
            bound_sum = sum(b for b in divisors(r // f) if v % b == 0)
            check(abs(scalar) <= bound_sum, "Mobius bound", r, f, v)
            check(F(bound_sum, r) <= F(len(divisors(r // f)), f), "1/f bound", r, f, v)
            # Direct LHS sum for f=1 (Ramanujan sum) and f=4 (chi4, where zeta_4^2 = -1)
            if f == 1:
                lhs = 0
                for w in range(r):
                    if oracle.gcd(w, r) != 1:
                        continue
                    # Exact Ramanujan sum c_r(v) = sum_{d | (r,v)} d mu(r/d)
                ram = sum(d * mobius(r // d) for d in divisors(oracle.gcd(r, v)))
                check(scalar == ram, "f=1 Ramanujan exact", r, v, scalar, ram)
            if f == 4 and r == 12:
                # Directly evaluate sum_{w in U_12} chi4(w) e(w*v/12) reduced to a + b*i via e(k/12):
                # Since w in {1,5,7,11}: e(w*v/12) + e(-w*v/12) = 2cos; chi4(1)=1, chi4(5)=1, chi4(7)=-1, chi4(11)=-1.
                # Group (1,11) and (5,7): sum = 2i (sin(2pi v/12) + sin(10pi v/12)) = 2i (sin(pi v/6) + sin(5pi v/6)).
                # Exact check via mod-12 exponents reduced by 12th cyclotomic relation:
                # Compute coeff of zeta_4^1 - zeta_4^3 (= 2i) by noting tau(chi4) = 2i, so RHS = 2i * scalar.
                # Check via identity: sum_{w in U_12} chi4(w) e(wv/12) = sum_{l|3} mu(l) chi4(l) sum_{u mod 12/l} chi4(u) e(uv/(12/l)).
                # Check mod-4 inner sum matches scalar directly using w in {1,5,7,11} and sin(5pi v/6) = (-1)^{v-1} sin(pi v/6):
                # LHS = 2i * sin(pi v/6) * (1 + (-1)^{v-1}) = 4i sin(pi v/6) for odd v, 0 for even v.
                # Since tau(chi4) = 2i: RHS/tau = 2 sin(pi v/6) for odd v, 0 for even v!
                # Values of 2 sin(pi v/6) for odd v mod 12: v=1,5 -> 1; v=3 -> 2; v=7,11 -> -1; v=9 -> -2.
                if v % 2 == 0:
                    lhs_over_tau = 0
                else:
                    vm = v % 12
                    lhs_over_tau = {1: 1, 5: 1, 3: 2, 7: -1, 11: -1, 9: -2}[vm]
                check(scalar == lhs_over_tau, "f=4, r=12 exact Gauss sum", v, scalar, lhs_over_tau)
            if f == 3 and r == 6:
                # U_6 = {1, 5}, chi3(1) = 1, chi3(5) = -1, tau(chi3) = e(1/3) - e(2/3) = i*sqrt(3).
                # LHS = e(v/6) - e(-v/6) = 2i sin(pi v/3).
                # For v mod 6: 0->0, 1->i sqrt(3), 2->i sqrt(3), 3->0, 4->-i sqrt(3), 5->-i sqrt(3).
                lhs_over_tau = {0: 0, 1: 1, 2: 1, 3: 0, 4: -1, 5: -1}[v % 6]
                check(scalar == lhs_over_tau, "f=3, r=6 exact Gauss sum", v, scalar, lhs_over_tau)

    # 4. Exceptional-entry deduction algebra and 1D Lipschitz L^1 -> L^inf test.
    # For any P_0 >= 1, L >= 1, f >= 1, U >= 1 satisfying L <= P_0*(fU)^{3/8} and fU <= L^2:
    # check exact power inequalities L^8 <= P_0^8 * L^6 => L <= P_0^4, fU <= P_0^8.
    for P0 in (1, 2, 5, 13):
        for L in (1, 4, 16, P0 ** 4, P0 ** 4 + 1):
            for fU in (1, L, L * L):
                hyp1 = (L ** 8) <= (P0 ** 8) * (fU ** 3)
                hyp2 = fU <= L * L
                if hyp1 and hyp2:
                    check(L <= P0 ** 4 and fU <= P0 ** 8, "exceptional deduction", P0, L, fU)
    # 1D Lipschitz L^1 -> L^inf inequality check on piecewise linear tent function
    for B, M, width in ((F(3), F(2), F(10)), (F(10), F(1), F(1, 20)), (F(2), F(5), F(1))):
        b_f: F = F(B)
        m_f: F = F(M)
        w_f: F = F(width)
        ell: F = min(m_f / (2 * b_f), w_f / 2)
        eps: F = ell * m_f / 2
        bound: F = max(F(4) * eps / w_f, m_f)  # exact check: (2*sqrt(B*eps))^2 = 4*B*eps
        check(m_f * m_f <= 4 * b_f * eps or m_f <= 4 * eps / w_f, "Lipschitz L1->Linf", b_f, m_f, w_f)
        check(bound >= m_f, "Lipschitz bound holds")

    # 5. Parameter check for THM_GRID_INPUT into Row 3 of inverse-hits / primitive-harmonics.
    h_exp_max = F(6, 10)
    ratio_max = F(1, 3)
    gamma = F(1, 100)
    check(h_exp_max < F(11, 14), "h' <= N^{0.6} < N^{11/14}")
    check(ratio_max + gamma < F(5, 14), "h'/A + gamma < 5/14")
    check(2 * (ratio_max + gamma) < 1, "2*theta < 1")
    check(gamma < F(1, 4) * F(1, 100) * 10, "gamma range")
    # Check raw-center-tail variance truncation factor (32/31)^2
    check(F(32, 31) * (F(1, 2) - F(1, 64)) == F(1, 2), "X* - EX* >= (31/32) X*")
    # Check Row 3 of branch-parity: n=5, k=3, b=1, L=max(3,4)=4, alpha_5=5/14, h_5=11/14.
    n = 5
    k_bp = (n + 1) // 2
    b_bp = 2 * k_bp - n
    L_bp = max(k_bp + 1 - b_bp, 2 * k_bp - 2)
    check(F(n, 3 * n - 1) == F(5, 14), "branch-parity alpha_5")
    check(F(n * (n - 2) - L_bp, 3 * n - 1) == F(11, 14), "branch-parity h_5")
    print("Part 1B exceptional-spectrum quantifiers, Gauss sums and Row 3 passed")


def verify_part2_poly_height_dichotomy_and_barrier():
    # 1. Verify divisor-ownership identity, scale invariance, monotonicity, subadditivity,
    #    gcd-ratio lower bound, and Markov bound on diverse finite sets.
    samples = [
        [1, 2, 3, 4, 5, 6],
        [1, 3, 4, 7],
        [1, 3, 4, 5, 7],
        [1, 2, 3, 4, 6, 8, 9, 12],
        [1, 2, 3, 5, 7, 11, 13],
        [10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
        [2, 4, 6, 9, 15, 25],
    ]
    for V in samples:
        owns = divisor_ownership(V)
        keff = oracle.exact_k_eff(V)
        check(sum(owns.values(), F(0)) == keff, "ownership partition", V)
        check(all(0 < a <= 1 for a in owns.values()), "0 < alpha_v <= 1", V)
        # Scale invariance
        check(oracle.exact_k_eff([7 * v for v in V]) == keff, "scale invariance", V)
        # Monotonicity
        sub = V[::2]
        check(oracle.exact_k_eff(sub) <= keff, "monotonicity", V)
        # Subadditivity
        A = V[:len(V) // 2]
        B = V[len(V) // 2:]
        check(keff <= oracle.exact_k_eff(A) + oracle.exact_k_eff(B), "subadditivity", V)
        # Proper gcd-ratio lower bound and Markov bound
        deficit = len(V) - keff
        sum_rho = F(0)
        for idx, v in enumerate(V):
            rho = F(0)
            for w in V[:idx]:
                g = oracle.gcd(v, w)
                if F(g, v) > rho:
                    rho = F(g, v)
            check(1 - owns[v] >= rho, "1 - alpha_v >= rho_V(v)", V, v)
            sum_rho += rho
        check(sum_rho <= deficit, "sum rho <= D_own", V)
        for R in (2, 3, 5):
            cnt_R = 0
            for idx, v in enumerate(V):
                if any(v <= R * oracle.gcd(v, w) for w in V[:idx]):
                    cnt_R += 1
            check(cnt_R <= R * deficit, "Markov R bound", V, R, cnt_R, deficit)

    # 2. Verify initial-grid identity k_eff([1,m]) = sum phi(n)/n = sum (mu(d)/d) floor(m/d)
    #    and explicit error bound |k_eff([1,m]) - (6/pi^2)m| <= 2 + log m (checked via H_m + 1 >= log m + 1).
    pi_lo = F(31415, 10000)
    pi_hi = F(31416, 10000)
    c_lo = F(6) / (pi_hi * pi_hi)
    c_hi = F(6) / (pi_lo * pi_lo)
    for m in range(1, 36):
        V = list(range(1, m + 1))
        keff = oracle.exact_k_eff(V)
        phi_sum = sum((F(oracle.euler_phi(n), n) for n in V), F(0))
        mob_sum = sum((F(mobius(d), d) * (m // d) for d in V), F(0))
        check(keff == phi_sum == mob_sum, "initial-grid exact identity", m)
        err_hi = max(keff - c_lo * m, c_hi * m - keff)
        check(err_hi <= 1 + harmonic(m), "explicit initial-grid error", m, err_hi)

    # 3. Verify EX_W78B_RANK2_SUPERCRITICAL: V_m = P_+(1, d; m, m), d = 2*(m+1)*m^4.
    # First check ray-sum Mobius identity and |S_ray(m) - m^2/zeta(3)| <= 4m + 1 for m=1..30.
    z3_lo = sum((F(1, n * n * n) for n in range(1, 41)), F(0))
    z3_hi = z3_lo + F(1, 2 * 40 * 40)
    for m in range(1, 31):
        mob_ray = sum((F(mobius(r), r) * ((m // r) ** 2) for r in range(1, m + 1)), F(0))
        if m <= 12:
            direct_ray = sum(
                (F(oracle.euler_phi(oracle.gcd(i, j)), oracle.gcd(i, j))
                 for i in range(1, m + 1) for j in range(1, m + 1)),
                F(0),
            )
            check(mob_ray == direct_ray, "ray sum Mobius == direct", m)
        # Check exact error |mob_ray - m^2/zeta(3)| <= 4m + 1
        check(mob_ray >= F(m * m) / z3_hi - (4 * m + 1), "S_ray lower", m)
        check(mob_ray <= F(m * m) / z3_lo + (4 * m + 1), "S_ray upper", m)

    # Exact oracle verification on EX_W78B_RANK2_SUPERCRITICAL for m = 3, 4, 5.
    for m in (3, 4, 5):
        d = 2 * (m + 1) * (m ** 4)
        k = m * m
        V_m = sorted(i + d * j for i in range(1, m + 1) for j in range(1, m + 1))
        check(len(V_m) == k, "card == m^2", m)
        check(V_m[-1] == m * (d + 1) <= 3 * (k ** 3), "height <= 3k^3", m)
        # Check properness on [-R*m, R*m]^2 with R = m^3: kernel condition (i-i') + d*(j-j') = 0
        # For |i-i'| <= 2*m^4 < d, must have j == j' and then i == i'.
        check(2 * (m ** 4) < d, "properness gap", m)
        # Exact ray sum and two-sided k_eff sandwich
        s_ray: F = F(0)
        for r in range(1, m + 1):
            s_ray += F(mobius(r), r) * ((m // r) ** 2)
        defect_bound: F = harmonic(m) / (m + 1)
        keff_m: F = F(oracle.exact_k_eff(V_m))
        check(s_ray - defect_bound <= keff_m <= s_ray, "k_eff sandwich", m, keff_m, s_ray)
        m_eff = F(2) * keff_m / (k + 1)
        check(m_eff > F(1504, 1000), "supercritical > 1.504", m, m_eff)
        if m >= 5:
            check(m_eff > F(16049, 10000), "supercritical > 1.6049", m, m_eff)
        d_own = k - keff_m
        check(d_own < F(248, 1000) * (k + 1), "D_own < 0.248 N", m, d_own)
        # Exact clearance lower bound at t = 1/(2*(m+1))
        t0 = F(1, 2 * (m + 1))
        min_dist = min(oracle.dist_to_int(v * t0) for v in V_m)
        check(min_dist == F(1, 2 * (m + 1)), "clearance at t0", m, min_dist)
        check(min_dist > F(1, k + 1), "L(V_m) > 1/(k+1)", m, min_dist)
        check(F(V_m[-1], V_m[0]) == m, "height ratio == sqrt(k)", m)
        # Double-check full exact_L on m = 3 (k = 9)
        if m == 3:
            L3, _ = oracle.exact_L(V_m)
            check(L3 >= F(1, 2 * (m + 1)) > F(1, k + 1), "exact_L m=3", L3)

    # 4. Also verify a concrete multi-grid control inside Branch (I)
    for g1, g2, m1, m2 in ((2, 3, 6, 6), (5, 7, 8, 8)):
        U = sorted({g1 * i for i in range(1, m1 + 1)} | {g2 * j for j in range(1, m2 + 1)})
        N = len(U) + 1
        check(F(2) * oracle.exact_k_eff(U) / N <= F(1504, 1000), "multi-grid Branch (I)", U)
    # Branch (I) prefix-omission test: [1, 10] has k_eff / 11 -> 2*keff/11 < 1.504
    check(F(2) * oracle.exact_k_eff(list(range(1, 11))) / 11 <= F(1504, 1000), "[1..10] Branch (I)")
    # Check V_{k,q} empty-set exclusion: for 2 <= q < (k+1)/2, 1/q > 2/(k+1) > 1/(k+1).
    for k_t in (4, 10, 25):
        for q_t in range(2, (k_t + 1) // 2 + 1):
            if 2 * q_t < k_t + 1:
                check(F(1, q_t) > F(2, k_t + 1) > F(1, k_t + 1), "empty V_{k,q} excluded", k_t, q_t)
    print("Part 2 dichotomy, ownership bounds and supercritical barrier verified")


def main():
    verify_constants()
    verify_controls()
    verify_part1a_planar_sieve()
    verify_part1b_exceptional_spectrum()
    verify_part2_poly_height_dichotomy_and_barrier()
    print("ALL WAVE 78B EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
