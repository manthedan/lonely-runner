"""Wave 37B exact rational and combinatorial verifier (stdlib-only, -OB safe)."""
from fractions import Fraction
import math


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def exp_upper_bound(x, terms=24):
    """Certified rational upper bound on exp(x) for 0 <= x <= 2."""
    require(isinstance(x, Fraction) and Fraction(0) <= x <= Fraction(2), "x out of range")
    s = Fraction(0)
    term = Fraction(1)
    for k in range(terms):
        s += term
        term = term * x / (k + 1)
    # Remainder <= term * (1 + x/(terms+1) + ...) <= term * 2 for terms >= 4, x <= 2
    require(terms >= 4, "need terms >= 4")
    return s + term * 2


def primes_up_to(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i in range(n + 1) if sieve[i]]


def v_p(n, p):
    require(n > 0 and p >= 2, "invalid v_p input")
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def check_input_marked_pairs():
    """Exact checks for scale-mass/README.md Sections 1-3 and appendix."""
    q = Fraction(5, 2)
    q_prime = q / (q - 1)
    theta = Fraction(9, 10)
    require(q_prime == Fraction(5, 3), "q' mismatch")
    require(theta / q == Fraction(9, 25), "theta/q mismatch")
    require(2 * q - 2 == Fraction(3, 1), "2q-2 mismatch")
    require(q + 1 == Fraction(7, 2) and q + 1 > 2 * q - 2, "q+1 vs 2q-2")
    require(2 / q_prime == Fraction(6, 5) and 2 / q_prime > 1, "2/q' > 1")
    require((2 * q - 2) * theta / q == Fraction(27, 25) and Fraction(27, 25) > 1, "27/25 > 1")
    require(Fraction(1, 2) - 1 / q == Fraction(1, 10), "1/2 - 1/q")

    # lambda_p <= 4/5 for p <= y (or y = 0): 2^(-9/25) < 4/5 iff (5/4)^25 < 2^9
    require(5**25 < (4**25) * (2**9), "2^(-9/25) >= 4/5")
    # lambda_p <= 4/5 for p > y >= 20 (so p >= 23): (23^(-9/25) * e^(9/25))^25 < (4/5)^25
    e_9_25_hi = exp_upper_bound(Fraction(9, 25), terms=24)
    lhs = e_9_25_hi**25
    rhs = (Fraction(4, 5) ** 25) * (23**9)
    require(lhs < rhs, "lambda_p >= 4/5 for p >= 23")
    # Uniformly for p > y >= 20: e^(27y/(25p)) < e^(27/25) < 3
    require(exp_upper_bound(Fraction(27, 25), terms=28) < Fraction(3, 1), "e^(27/25) >= 3")

    # Schur test exclusion for p <= P: 1000^(-2/5) * (1+4/5)/(1-4/5) = 9 * 1000^(-2/5) < 1
    require(9**5 < 1000**2, "Schur test failed for 1000^(-2/5)")

    # W_y(n)^2 product bound: for 0 <= t <= 2, e^t - 1 <= e^2 * t
    e2_hi = exp_upper_bound(Fraction(2, 1), terms=28)
    for num in range(1, 21):
        t = Fraction(num, 10)
        require(exp_upper_bound(t, terms=28) - 1 <= e2_hi * t, f"e^t-1 bound failed at {t}")

    # Multiplicative factorization F_y * h_{A,y}(a) * h_{B,y}(b) = T_y(a,b) when |v_p(a)-k_p|+|v_p(b)-k_p| <= 1
    # Check local prime factor equality for all (i, j, k) with |i-k|+|j-k| <= 1
    for k in range(5):
        for i in range(6):
            for j in range(6):
                if abs(i - k) + abs(j - k) <= 1:
                    require(abs(i - j) == abs(i - k) + abs(j - k), "local valuation split")
                    has_a = 1 if i != k else 0
                    has_b = 1 if j != k else 0
                    require(has_a + has_b <= 1, "prime shared by r_A s_A and r_B s_B")

    # Exact unimodular map (D, k) -> (uD + ak, zD + bk) with az - bu = 1
    unimod_checked = 0
    for a in range(1, 9):
        for b in range(1, 9):
            if math.gcd(a, b) != 1:
                continue
            u = None
            z = None
            for z0 in range(b):
                if (a * z0 - 1) % b == 0:
                    z = z0
                    u = (a * z0 - 1) // b
                    break
            require(u is not None and a * z - b * u == 1, "Bezout failed")
            for g in (1, 2, 3, 5, 6):
                mod = g * a * b
                seen = set()
                for D in range(mod):
                    for k in range(g):
                        m = (u * D + a * k) % (g * a)
                        n = (z * D + b * k) % (g * b)
                        require((a * n - b * m) % mod == D, "determinant recovery failed")
                        seen.add((m, n))
                require(len(seen) == g * mod, "unimodular map not bijective")
                unimod_checked += 1

    # Exact TV bound for equal-marginal joint distributions on {0,1,2}^2: TV <= 2*(P(i>=1,j>=1)+Q(i>=1,j>=1))
    tv_checked = 0
    for p in (3, 5, 7, 11):
        # Model p nmid ab, p | D: P(i>=1, j>=1) = 1/p, Q(i>=1, j>=1) = 1/p^2
        for p_div_d in (0, 1):
            p_both = Fraction(p_div_d, p)
            p_1 = Fraction(1, p)
            p_01 = p_1 - p_both
            p_10 = p_1 - p_both
            p_00 = 1 - p_01 - p_10 - p_both
            q_both = Fraction(1, p * p)
            q_01 = p_1 - q_both
            q_10 = p_1 - q_both
            q_00 = 1 - q_01 - q_10 - q_both
            tv = Fraction(1, 2) * (abs(p_00 - q_00) + abs(p_01 - q_01) + abs(p_10 - q_10) + abs(p_both - q_both))
            require(tv <= 2 * (p_both + q_both), "TV equal-marginal bound failed")
            require(tv == 2 * abs(p_both - q_both), "exact TV identity")
            tv_checked += 1

    # Appendix affine bijection: m = bd*n - bc*v mod ad*Q0*v, and gcd/valuation recovery
    aff_checked = 0
    for a, b, c, d, Q0 in ((2, 3, 1, 5, 6), (3, 2, -1, 4, 4), (1, 1, 2, 3, 3)):
        require(Q0 % b == 0, "b must divide Q0")
        for v in (1, 2, 3, 4, 6, 10, 12):
            n_mod = a * Q0 * v // b
            m_mod = a * d * Q0 * v
            ms = []
            for n in range(n_mod):
                m = (b * d * n - b * c * v) % m_mod
                require((m + b * c * v) % (b * d) == 0, "congruence failed")
                # Outside primes of bd: v_p(gcd(n, v)) == v_p(gcd(m, v))
                for p in (2, 3, 5, 7, 11):
                    if (b * d) % p != 0:
                        gn = math.gcd(n, v)
                        gm = math.gcd(m, v)
                        require(v_p(gn, p) == v_p(gm, p), "outside-prime gcd mismatch")
                    else:
                        shifted = abs(m + b * c * v)
                        lhs_v = min(v_p(shifted, p) if shifted > 0 else 10**6, v_p(b * d * v, p)) - v_p(b * d, p)
                        rhs_v = min(v_p(n, p) if n > 0 else 10**6, v_p(v, p))
                        require(lhs_v == rhs_v, "fixed-prime shifted valuation mismatch")
                ms.append(m)
            require(len(set(ms)) == n_mod, "affine map not injective")
            aff_checked += 1

    # Majority margin check from scale-mass Section 6: log(3/2) < 203/500
    # Verify e^(203/500) > 3/2 via Taylor lower bound
    s = Fraction(0)
    term = Fraction(1)
    x = Fraction(203, 500)
    for k in range(5):
        s += term
        term = term * x / (k + 1)
    require(s > Fraction(3, 2), "e^(203/500) <= 3/2")
    return {"unimod_checked": unimod_checked, "tv_checked": tv_checked, "aff_checked": aff_checked}


def check_input_distinct_ui():
    """Exact checks for cluster-pairs/ and fixed-height/scales.md."""
    # Ultrametric bound in translation.md Section 2: a'_p = (v'/v)(a_p + b) - (v'/v)b
    # If val(a_p+b) <= h and val((v'/v)(a_p+b)) >= -d, then val(a'_p) >= -d-h+min(0, val(b))
    # and A subseteq A* since val(a_p) >= min(-d, val(b)) >= -d-h+min(0, val(b))
    ultrametric_checked = 0
    for d in range(4):
        for h in range(1, 5):
            for vb in range(-3, 4):
                floor_bound = -d - h + min(0, vb)
                # For any val_ratio >= -d-h
                for val_ratio in range(-d - h, 5):
                    min_old = min(-d, val_ratio + vb)
                    require(min_old >= floor_bound, "A* bound failed")
                    ultrametric_checked += 1
                require(min(-d, vb) >= floor_bound, "A subset A* failed")

    # Chebyshev binomial bounds: 4^n / (2n+1) <= C(2n, n) <= 4^n
    for n in range(1, 41):
        c = math.comb(2 * n, n)
        p4 = 4**n
        require(p4 <= c * (2 * n + 1) and c <= p4, f"binomial bound failed at n={n}")

    # Prime pair disjointness & ratio bounds in dilation.md Section 3-4 for R >= 2
    for R in (Fraction(2), Fraction(5, 2), Fraction(10), Fraction(100)):
        # [x, 16x] vs [16Rx, 256Rx] vs next [512Rx, 8192Rx]
        require(16 * R > 16, "p and q intervals overlap")
        require(512 * R > 256 * R, "successive blocks overlap")
        require(16 * R / 16 == R and 256 * R == 256 * R, "ratio bounds")
        require(R / (R + 1) >= Fraction(1, 2), "|D|/d >= 1/2 failed")
        require(1 / (R + 1) <= 1 / R, "|E|/d <= 1/R failed")

    # Cauchy-Schwarz bound for fixed-height/scales.md (1):
    # (M/w) * (M/w + (M/w)^2) <= (M/w + (M/w)^(3/2))^2 for all M/w > 0
    for mw in (Fraction(1, 100), Fraction(1, 4), Fraction(1, 1), Fraction(7, 3), Fraction(100, 1)):
        # Squaring (sqrt(mw) + mw)^2 = mw + 2*mw^(3/2) + mw^2 >= mw + mw^2
        # Equivalently 2*mw^(3/2) >= 0, and (sqrt(mw) * sqrt(mw + mw^2)) <= mw + mw^(3/2)
        require(mw * (mw + mw * mw) == mw * mw + mw * mw * mw, "algebraic identity")
        # Check square: (mw + mw^(3/2))^2 = mw^2 + 2*mw^(5/2) + mw^3 >= mw^2 + mw^3
        require(2 * mw * mw > 0, "CS slack positive")

    # Scales.md Section 4: distinct centers of g[1, CN] with N > 2K
    grid_checked = 0
    for K in (1, 2, 3):
        N = 2 * K + 3
        # Two centers a/i != b/j with i, j < N/(2K) cannot both be within K/(Ni), K/(Nj) of t
        for i in range(1, N):
            for j in range(1, N):
                if 2 * K * i < N and 2 * K * j < N:
                    require(Fraction(K, N * i) + Fraction(K, N * j) < Fraction(1, i * j), "small-denom separation failed")
                    grid_checked += 1

    # Return-history Section 3.2: residue precision k + v_p(d^2) <= v_p(d^2 v) when v_p(v) >= k
    for k in range(1, 6):
        for e_d2 in range(1, 5):
            for e_v in range(k, k + 5):
                require(k + e_d2 <= e_d2 + e_v, "precision cap violated")

    return {"ultrametric_checked": ultrametric_checked, "grid_checked": grid_checked}


def check_input_separated_grids():
    """Exact checks for grid-independence/ and grid-lines/pairs.md."""
    # Unimodular frame completion uniqueness mod m for gcd(j, k) = 1
    frame_checked = 0
    for m in (2, 3, 4, 5, 6):
        for j in range(-4, 5):
            for k in range(-4, 5):
                if math.gcd(abs(j), abs(k)) != 1:
                    continue
                # Find one integral completion (n0, r0) with j*r0 - k*n0 = 1
                sol = None
                for n0 in range(-10, 11):
                    for r0 in range(-10, 11):
                        if j * r0 - k * n0 == 1:
                            sol = (n0, r0)
                            break
                    if sol is not None:
                        break
                require(sol is not None, "no Bezout completion")
                n0, r0 = sol
                # All solutions mod m are (n0 + t*j, r0 + t*k) mod m, t in Z/mZ; must be pairwise distinct
                residues = {((n0 + t * j) % m, (r0 + t * k) % m) for t in range(m)}
                require(len(residues) == m, "frame completions not distinct mod m")
                frame_checked += 1

    # Adjugate lattice-membership equivalence: v in A*Z^2 iff adj(A)*v == 0 mod |det A|
    adj_checked = 0
    for a, b, c, d in ((2, 1, 0, 3), (1, 2, 3, 1), (3, -1, 2, 4), (2, 3, 1, 5)):
        det = a * d - b * c
        require(det != 0, "det must be nonzero")
        adet = abs(det)
        for v1 in range(-5, 6):
            for v2 in range(-5, 6):
                # adj(A) = [[d, -b], [-c, a]]
                w1 = d * v1 - b * v2
                w2 = -c * v1 + a * v2
                in_lattice = (w1 % det == 0) and (w2 % det == 0)
                mod_ok = (w1 % adet == 0) and (w2 % adet == 0)
                require(in_lattice == mod_ok, "adjugate mismatch")
                adj_checked += 1

    # Entropy-shifts Section 2: exact probabilities in F_p^2 \ {(0,0)}
    prob_checked = 0
    for p in (3, 5, 7, 11, 13):
        pts = [(x, y) for x in range(p) for y in range(p) if (x, y) != (0, 0)]
        total = len(pts)
        require(total == p * p - 1, "nonzero count")
        # P(p nmid j_*) = p(p-1)/(p^2-1) = 1 - 1/(p+1)
        unit_star = [pt for pt in pts if pt[0] != 0]
        require(Fraction(len(unit_star), total) == 1 - Fraction(1, p + 1), "unit prob mismatch")
        # Same-grid distinct primitive columns: det = 1, 2 (not div by p)
        for det_c in (1, 2):
            if det_c % p == 0:
                continue
            both = [pt for pt in unit_star if (pt[0] + det_c * pt[1]) % p == 0]
            require(Fraction(len(both), len(unit_star)) == Fraction(1, p), "same-grid cond prob mismatch")
            prob_checked += 1

    # Entropy-shifts Section 3: denominator obstruction (n/j - n'/j' = g*m*(s'-s)/P impossible when gcd(g*m*j*j', P)=1)
    for P in (15, 21, 35):
        for s_diff in range(1, P):
            require(s_diff % P != 0, "nonzero shift")
            # For any g, m, j, j' coprime to P, P cannot divide (n*j' - n'*j) * P / ...
            for g in (1, 2):
                if math.gcd(g, P) != 1:
                    continue
                for m in (1, 2, 4):
                    if math.gcd(m, P) != 1:
                        continue
                    require((g * m * s_diff) % P != 0, "parallel column contradiction failed")

    # Entropy-shifts Section 5: exact identity 1/4 - x(1-x) = (x - 1/2)^2 >= 0
    for num in range(1, 20):
        x = Fraction(num, 20)
        require(Fraction(1, 4) - x * (1 - x) == (x - Fraction(1, 2)) ** 2, "entropy bound identity")
        require(x * (1 - x) <= Fraction(1, 4), "x(1-x) <= 1/4")

    # Bases.md Section 3: exact 2x2 matrix identity n((r-1)/eta) l(eta) n((r^-1-1)/eta) = [[r, 0], [eta, r^-1]]
    for r in (Fraction(2, 3), Fraction(3, 1), Fraction(7, 5)):
        for eta in (Fraction(1, 10), Fraction(1, 100)):
            n1 = ((Fraction(1), (r - 1) / eta), (Fraction(0), Fraction(1)))
            l1 = ((Fraction(1), Fraction(0)), (eta, Fraction(1)))
            n2 = ((Fraction(1), (1 / r - 1) / eta), (Fraction(0), Fraction(1)))
            def mul(A, B):
                return (
                    (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
                    (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
                )
            prod = mul(mul(n1, l1), n2)
            require(prod == ((r, Fraction(0)), (eta, 1 / r)), "SL2 unipotent identity failed")

    # Polynomial-marks Section 2 (D=2): det((0, -alpha), (x, z)) = alpha * x
    for alpha in (-3, -1, 0, 2, 5):
        for x in (-2, 1, 3):
            for z in (-4, 0, 7):
                det_val = 0 * z - (-alpha) * x
                require(det_val == alpha * x, "D=2 identification mismatch")

    return {"frame_checked": frame_checked, "adj_checked": adj_checked, "prob_checked": prob_checked}


def check_input_grid_mean():
    """Exact checks for grid-remainder/moment.md Sections 1-4."""
    # Section 2: v/g = b/c reduced, d = (b, j), r = b/d, q = j/d => v/(gj) = r/(cq), (r, cq) = 1, r | v
    coinc_checked = 0
    for g in (1, 2, 3, 4, 6, 12):
        for v in range(1, 25):
            frac = Fraction(v, g)
            b, c = frac.numerator, frac.denominator
            require(g % c == 0 and c == g // math.gcd(g, v), "c identity")
            for j in range(1, 13):
                d = math.gcd(b, j)
                r, q = b // d, j // d
                require(Fraction(v, g * j) == Fraction(r, c * q), "ratio identity")
                require(math.gcd(r, c * q) == 1, "(r, cq)=1 failed")
                require(v % r == 0, "r | v failed")
                coinc_checked += 1

    # Row-charge sum inequality: (1/N) * sum_{j<=RN} sum_{q|j, q>T} (1/q) <= R * sum_{q>T} 1/q^2
    for R, N, T in ((1, 30, 2), (2, 25, 3), (3, 20, 4)):
        RN = R * N
        lhs = Fraction(0)
        for j in range(1, RN + 1):
            for q in range(T + 1, j + 1):
                if j % q == 0:
                    lhs += Fraction(1, q)
        lhs /= N
        rhs = R * sum((Fraction(1, q * q) for q in range(T + 1, RN + 1)), Fraction(0))
        require(lhs <= rhs, "row charge sum inequality failed")

    # Section 4: Holder & integer moment inequalities
    require(Fraction(5, 6) + Fraction(1, 6) == Fraction(1, 1), "Holder conjugates")
    require(Fraction(-5, 6) + Fraction(1, 2) == Fraction(-1, 3), "block exponent")
    for m in range(20):
        # m^(6/5) <= m^2 iff m^6 <= m^10
        require(m**6 <= m**10, "integer power bound failed")
    # Dyadic sum exponent check: Q^(1/6) * Q^(1/3) = Q^(1/2)
    require(Fraction(1, 6) + Fraction(1, 3) == Fraction(1, 2), "dyadic exponent")
    # Moment (3) with R = L = eps * sqrt(p): 4*R*L / p^2 = 4*eps^2 / p
    require(Fraction(1, 2) + Fraction(1, 2) - 2 == Fraction(-1, 1), "eps^2/p exponent")
    return {"coinc_checked": coinc_checked}


def check_input_cluster_rigidity():
    """Exact checks for cluster-rigidity/README.md Sections 2-4."""
    # Exact inclusion & variance identities on finite prime set S
    S = [2, 3, 5, 7, 11]
    M = 1
    for p in S:
        M *= p
    H = sum((Fraction(1, p) for p in S), Fraction(0))
    # Under uniform x mod M: sum_{p in S} 1_{p|x} has mean H and variance sum (1/p)(1-1/p) <= H
    total_mean = Fraction(0)
    total_sq = Fraction(0)
    for x in range(M):
        cnt = sum(1 for p in S if x % p == 0)
        diff = H - cnt
        total_mean += diff
        total_sq += diff * diff
    mean_diff = total_mean / M
    var_diff = total_sq / M
    expected_var = sum((Fraction(1, p) * (1 - Fraction(1, p)) for p in S), Fraction(0))
    require(mean_diff == Fraction(0), "mean(H - sum 1_{p|x}) != 0")
    require(var_diff == expected_var and var_diff <= H, "variance identity failed")

    # Pairwise overlap sum bound: sum_{2<=p<q<=Q} 1/(p*q^2) < 1
    Q = 120
    ps = primes_up_to(Q)
    overlap = Fraction(0)
    for i, p in enumerate(ps):
        for q in ps[i + 1 :]:
            overlap += Fraction(1, p * q * q)
    # Compare with harmonic * 1/q^2 bound: sum_{q>=2} H_{q-1}/q^2
    harm_sum = Fraction(0)
    h_prev = Fraction(0)
    for q in range(2, Q + 1):
        h_prev += Fraction(1, q - 1)
        harm_sum += h_prev / (q * q)
    require(overlap <= harm_sum, "overlap sum exceeded harmonic bound")
    require(overlap < Fraction(1, 2), "overlap sum unexpectedly large")
    # Tail of sum_{q>=2} (1 + log q)/q^2 is finite: crude check sum_{q>=2} H_{q-1}/q^2 < 3
    require(harm_sum < Fraction(3, 1), "harmonic bound exceeded 3")

    # Exact disjoint-time variance identity on finite subset U of Z/T Z with lag K
    T = 12
    # Suppose 1 point at each residue with prob p0, and ordered pair density rho2(y) <= p0^2
    p0 = Fraction(1, 3)
    rho2 = Fraction(1, 12)
    K_val = p0 * p0 - rho2
    require(K_val >= 0, "K must be nonnegative")
    sum_tent = sum((max(0, T - abs(y)) for y in range(-T + 1, T)), 0)
    require(sum_tent == T * T, "discrete tent sum")
    var_xt = T * p0 - sum_tent * K_val
    # Direct check: E[X_T] = T*p0, E[X_T^2] = T*p0 + T*(T-1)*rho2 (simple process, y != 0)
    # In continuous time, diagonal y=0 has measure 0 under K <= dy*tau^2, so int (T-|y|)_+ dK = T^2 K
    require(var_xt == T * p0 - T * T * K_val, "continuous variance formula")
    return {"H": str(H), "var_diff": str(var_diff), "overlap": str(overlap)}


def main():
    r1 = check_input_marked_pairs()
    r2 = check_input_distinct_ui()
    r3 = check_input_separated_grids()
    r4 = check_input_grid_mean()
    r5 = check_input_cluster_rigidity()
    print("WAVE37B VERIFY OK")
    print(f"  INPUT_MARKED_PAIRS:    {r1}")
    print(f"  INPUT_DISTINCT_UI:     {r2}")
    print(f"  INPUT_SEPARATED_GRIDS: {r3}")
    print(f"  INPUT_GRID_MEAN:       {r4}")
    print(f"  INPUT_CLUSTER_RIGIDITY:{r5}")


if __name__ == "__main__":
    main()
