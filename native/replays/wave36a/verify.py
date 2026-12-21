"""Wave 36A independent exact verification for THM_VOLUME_ANCHOR and THM_DISPLACEMENT.

Stdlib-only and safe under `python3 -OB` (zero asserts, zero binary floats, zero float/eval/exec).
Verifies:
  1. THM_VOLUME_ANCHOR (volume.md Appendix A.1-A.3) exact algebraic/rational identities.
  2. THM_EFFECTIVE_COPRIME Step 6 & Step 16 interface constant bounds.
  3. THM_DISPLACEMENT (displacement.md) exact inequalities, missing s+d<1/2 bound for all N>=20,
     same-time deficit checks, convolution kernel monotonicity check, and finite constants.
  4. Full exact assert-free replay of all 7 checks from archive/legacy/polynomial-height/check.py.
"""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, pairwise, product
from math import ceil, comb, floor, gcd, lcm, prod


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


# ---------------------------------------------------------------------------
# Part 1: Exact algebraic and rational checks for THM_VOLUME_ANCHOR (App. A)
# ---------------------------------------------------------------------------

def _mat_mul(A, B):
    n = len(A)
    return [
        [sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)]
        for i in range(n)
    ]


def _mat_vec(A, v):
    return [sum(row[j] * v[j] for j in range(len(v))) for row in A]


def _dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def _outer(u, v):
    return [[a * b for b in v] for a in u]


def _mat_inv(A):
    """Exact Gauss-Jordan inverse over Fraction."""
    n = len(A)
    aug = [list(A[i]) + [F(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        pivot = None
        for r in range(col, n):
            if aug[r][col] != 0:
                pivot = r
                break
        require(pivot is not None, "matrix must be invertible")
        if pivot != col:
            aug[col], aug[pivot] = aug[pivot], aug[col]
        piv = aug[col][col]
        aug[col] = [val / piv for val in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                factor = aug[r][col]
                aug[r] = [aug[r][j] - factor * aug[col][j] for j in range(2 * n)]
    return [row[n:] for row in aug]


def check_volume_anchor_identities():
    """Verify A.1 summation by parts, A.2 completing the square & discrete move,
    A.3 torus equivariance, Schur-concavity, and Bernoulli concavity inequality."""
    # A.1 summation by parts coefficient identity:
    # sum_{k=1}^d (W_k - W_{k-1}) * L_k == W_d * L_d + sum_{k=1}^{d-1} W_k * (L_k - L_{k+1})
    # Check with exact symbolic-like basis vectors (L_1..L_d represented as unit basis)
    for d in range(1, 11):
        # For each index j in 1..d, verify coefficient of L_j equals W_j - W_{j-1}
        # and when W_k = rho * k, RHS coefficients are all identically rho.
        for rho in (F(1, 5), F(3, 4), F(9, 10)):
            coeffs = [F(0)] * d
            # W_d * L_d
            coeffs[d - 1] += rho * d
            # sum_{k=1}^{d-1} W_k * (L_k - L_{k+1})
            for k in range(1, d):
                coeffs[k - 1] += rho * k
                coeffs[k] -= rho * k
            require(all(c == rho for c in coeffs), f"A.1 sum-by-parts mismatch for d={d}")

    # A.2 & A.3 concrete rational instances in d=1, 2, 3
    instances = [
        # (covectors u_i, widths c_i, phases theta_i, anchor y, integer shift ell)
        (
            [[F(1)], [F(2)]],
            [F(1, 4), F(1, 3)],
            [F(1, 7), F(2, 5)],
            [F(3, 11)],
            [3],
        ),
        (
            [[F(1), F(0)], [F(0), F(1)], [F(1), F(1)], [F(1), F(-1)]],
            [F(1, 5), F(1, 6), F(1, 8), F(1, 7)],
            [F(1, 3), F(2, 7), F(1, 5), F(3, 11)],
            [F(2, 9), F(-4, 13)],
            [2, -3],
        ),
        (
            [[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)], [F(1), F(1), F(1)]],
            [F(1, 4), F(1, 5), F(1, 6), F(1, 9)],
            [F(1, 2), F(1, 3), F(1, 5), F(1, 7)],
            [F(1, 11), F(2, 13), F(-3, 17)],
            [1, -2, 4],
        ),
    ]
    checked_moves = 0
    for u_list, c_list, theta_list, y, ell in instances:
        d = len(y)
        w_list = [c / _dot(u, u) for c, u in zip(c_list, u_list)]
        M = [[F(0)] * d for _ in range(d)]
        for w, u in zip(w_list, u_list):
            ou = _outer(u, u)
            for i in range(d):
                for j in range(d):
                    M[i][j] += w * ou[i][j]
        A = [[F(1 if i == j else 0) - M[i][j] for j in range(d)] for i in range(d)]
        # Verify A + sum w_i u_i u_i^T == I and w_i |u_i|^2 == c_i
        for i in range(d):
            for j in range(d):
                reconstructed = A[i][j] + sum(w * u[i] * u[j] for w, u in zip(w_list, u_list))
                require(reconstructed == F(1 if i == j else 0), "A + M != I")
        for w, u, c in zip(w_list, u_list, c_list):
            require(w * _dot(u, u) == c, "w_i |u_i|^2 != c_i")

        # Verify A.2 completing-the-square identity & discrete move drop w_i^2 |u_i|^2
        def energy(x, k_vec):
            diff = [x[j] - y[j] for j in range(d)]
            quad = _dot(diff, _mat_vec(A, diff))
            pen = sum(
                w * (_dot(u, x) + th - k - F(1, 2)) ** 2
                for w, u, th, k in zip(w_list, u_list, theta_list, k_vec)
            )
            return quad + pen

        def x_opt(k_vec):
            Ay = _mat_vec(A, y)
            return [
                Ay[j] + sum(
                    w * u[j] * (k + F(1, 2) - th)
                    for w, u, th, k in zip(w_list, u_list, theta_list, k_vec)
                )
                for j in range(d)
            ]

        k_base = [0] * len(u_list)
        xb = x_opt(k_base)
        Eb = energy(xb, k_base)
        # Test arbitrary perturbation x_pert = xb + delta: energy == Eb + |delta|^2
        delta = [F(1, 7) * (j + 1) for j in range(d)]
        x_pert = [xb[j] + delta[j] for j in range(d)]
        require(energy(x_pert, k_base) == Eb + _dot(delta, delta), "A.2 square completion failed")

        # Test flipping each k_i by a = +-1
        for idx in range(len(u_list)):
            r_i = _dot(u_list[idx], xb) + theta_list[idx] - k_base[idx] - F(1, 2)
            for a_sign in (-1, 1):
                k_new = list(k_base)
                k_new[idx] += a_sign
                xn = x_opt(k_new)
                drop = energy(xb, k_new) - energy(xb, k_base)
                require(drop == w_list[idx] * (1 - 2 * a_sign * r_i), "fixed-x diff mismatch")
                reopt = energy(xn, k_new) - energy(xb, k_base)
                expected_reopt = w_list[idx] * (1 - 2 * a_sign * r_i) - w_list[idx] ** 2 * _dot(u_list[idx], u_list[idx])
                require(reopt == expected_reopt, "reoptimization energy drop mismatch")
                checked_moves += 1

        # Verify A.3 equivariance Y(x + ell) - Y(x) == ell for integral ell
        A_inv = _mat_inv(A)

        def Y_map(x, k_vec):
            rhs = [
                x[j] - sum(
                    w * u[j] * (k + F(1, 2) - th)
                    for w, u, th, k in zip(w_list, u_list, theta_list, k_vec)
                )
                for j in range(d)
            ]
            return _mat_vec(A_inv, rhs)

        # Verify Y(x_opt(k), k) == y
        require(Y_map(xb, k_base) == y, "Y(x_opt(k)) != y")
        k_shifted = [k_base[i] + int(_dot(u_list[i], ell)) for i in range(len(u_list))]
        x_shifted = [xb[j] + ell[j] for j in range(d)]
        Y_shifted = Y_map(x_shifted, k_shifted)
        require(Y_shifted == [y[j] + ell[j] for j in range(d)], "A.3 equivariance failed")

    # A.3 Schur-concavity endpoint lemma and Bernoulli inequality (exact rationals)
    schur_tests = 0
    for sigma in (F(1, 2), F(3, 4), F(9, 10)):
        for a, b in ((F(1, 10), F(3, 10)), (F(1, 4), F(1, 4)), (F(1, 5), F(2, 5))):
            for eps in (F(1, 20), F(1, 100)):
                if a - eps >= 0 and b + eps <= sigma and a <= b:
                    diff = (1 - a) * (1 - b) - (1 - (a - eps)) * (1 - (b + eps))
                    require(diff == eps * (b - a) + eps * eps and diff > 0, "Schur step failed")
                    schur_tests += 1

    # Check exact rational form of Bernoulli: for t = p/q in [0, 1], (1 - t*rho)^q >= (1 - rho)^p
    bern_tests = 0
    for rho in (F(1, 10), F(1, 2), F(9, 10), F(99, 100)):
        for q_den in range(1, 13):
            for p_num in range(0, q_den + 1):
                t = F(p_num, q_den)
                require((1 - t * rho) ** q_den >= (1 - rho) ** p_num, "Bernoulli failed")
                bern_tests += 1

    # Check continuity limit at s/rho = j (integer) as sigma -> rho+
    for rho in (F(1, 2), F(3, 4), F(4, 5)):
        for j in (1, 2, 3):
            s = j * rho
            # For sigma > rho with s/sigma > j-1 (so j_sigma = j-1)
            sigma = rho + F(1, 1000)
            if s < j * sigma and s > (j - 1) * sigma:
                j_sig = floor(s / sigma)
                require(j_sig == j - 1, "j_sigma expected j-1")
                val = (1 - sigma) ** j_sig * (1 - s + j_sig * sigma)
                # At sigma = rho limit, equals (1-rho)^j
                limit_val = (1 - rho) ** (j - 1) * (1 - j * rho + (j - 1) * rho)
                require(limit_val == (1 - rho) ** j, "A.3 integer limit mismatch")
                require(val <= limit_val, "monotone approach from below check")
                if j >= 2:
                    require(val < limit_val, "strictly below for j>=2")

    # Check exact (1-rho)^j(1 - s + j*rho) >= (1-rho)^(s/rho) on a rational grid
    grid_tests = 0
    for rho in (F(1, 3), F(1, 2), F(4, 5)):
        for d in (1, 2, 3, 4):
            # Test s = (p/q) * rho <= d * rho
            for p_num in range(0, 4 * d + 1):
                s = F(p_num, 4) * rho
                j = floor(s / rho)
                t_num = p_num - 4 * j
                lhs = (1 - rho) ** j * (1 - s + j * rho)
                # lhs^4 >= ((1-rho)^(4j + t_num)) = (1-rho)^(p_num)
                require(lhs ** 4 >= (1 - rho) ** p_num, "A2 inequality failed")
                grid_tests += 1

    print(
        f"THM_VOLUME_ANCHOR checks passed: {checked_moves} discrete moves, "
        f"{schur_tests} Schur steps, {bern_tests} Bernoulli checks, {grid_tests} (A2) grid checks."
    )


# ---------------------------------------------------------------------------
# Part 2: Exact Step 6 & Step 16 interface checks for THM_EFFECTIVE_COPRIME
# ---------------------------------------------------------------------------

def check_effective_coprime_interfaces():
    # Step 6: THM_GAIN55 gives clearance > 211 / (400 * m) for 2 <= m < 0.51 * n
    gain55_ratio = F(211, 400) / F(51, 100)
    require(gain55_ratio == F(211, 204) and gain55_ratio > 1, "Gain55 ratio failed")

    # Step 6: THM_VOLUME_ANCHOR with rho = 1 - 10^-300 and s <= 2*rho
    one_minus_rho = F(1, 10**300)
    rho = F(1) - one_minus_rho
    require(one_minus_rho ** 2 == F(1, 10**600), "rho^2 mismatch")
    require(one_minus_rho ** 2 > F(1, 10**900), "Step 6 10^-900 bound failed")
    # For k = 1, s <= 1 - 10^-14 < rho
    require(F(1, 10**14) > F(1, 10**900), "Step 6 k=1 bound failed")
    # Step 6 sharper first bound for s in [rho, 2*rho): (1-rho)^1*(1-s+rho) > (1-rho)^2 = 10^-600
    s_test = 2 * rho - F(1, 10**400)
    require(one_minus_rho * (1 - s_test + rho) > one_minus_rho ** 2, "sharper bound failed")

    # Step 7: Chebyshev failure probability <= 3*n^-0.1 / n^-0.04 = 3*n^-0.06
    # Since n^-0.001 < gamma^100 = 10^-10^7, n^-0.06 < 10^-(6*10^8) << 10^-900 - 10^-1000
    require(F(1, 10**900) - 3 * F(1, 10**1000) > F(1, 10**1000), "Step 7 p margin failed")

    # Step 16: THM_DISPLACEMENT contradiction margin
    # Raw bad prob < 10^-1800, mean and prob each shift by <= 2(1 + log n)/n
    # Total delta < 10^-1800 + 4(1 + log n)/n < 10^-12 (for any n >= 10^15)
    # Check using crude log n <= n^(1/2) bound at n = 10^30 (tiny compared to n_0):
    n_lo = 10**30
    delta_hi = F(1, 10**1800) + F(4 * (1 + 10**15), n_lo)
    require(delta_hi < F(1, 10**12), "Step 16 delta margin failed")
    # Step 16 probability restoration sanity check (using Step 15 bounds):
    gamma = F(1, 10**100000)
    p_fail = F(1, 10**1900) + F(1, 10**3000) + 1022 * gamma
    require(p_fail < F(1, 10**1800), "Step 16 restoration bound failed")
    print("THM_EFFECTIVE_COPRIME Steps 6, 7, 15-16 interface constant checks passed.")


# ---------------------------------------------------------------------------
# Part 3: Deep exact checks for THM_DISPLACEMENT (displacement.md)
# ---------------------------------------------------------------------------

def _frac_part(x):
    return x - floor(x)


def _exact_frac_integral(u, D):
    """Exact value of int_u^{u+D} {x} dx for rational u, D >= 0."""
    full = floor(D)
    rem = D - full
    total = F(full, 2)
    a = _frac_part(u)
    if a + rem <= 1:
        total += (a + a + rem) * rem / 2
    else:
        r1 = 1 - a
        r2 = rem - r1
        total += (a + 1) * r1 / 2 + r2 * r2 / 2
    return total


def check_displacement_deep():
    # 1. Exact integer inequalities for all b, c in [0, 199]
    for b in range(200):
        require(b * (b - 1) - (4 * b - 4) == (b - 1) * (b - 4), "quadratic identity")
        require(b * (b - 1) >= 4 * b - 4 - 2 * (b not in (1, 4)), "eq (2) integer bound")
        # Also verify Pr(F=1) >= E[F] - E[(F)_2]
        require((b == 1) >= b - b * (b - 1), "F=1 Bonferroni")
        for c in range(200):
            require(b <= b * (b - 1) // 2 + b * c + (abs(b - c) not in (0, 3)), "eq (4) integer bound")

    # 2. Exact fractional-part integral lemma on a dense rational grid
    frac_tests = 0
    for u_num in range(0, 13):
        u = F(u_num, 12)
        for D_num in range(0, 37):
            D = F(D_num, 12)
            val = _exact_frac_integral(u, D)
            mid = (floor(D) + _frac_part(D) ** 2) / 2
            low = D * min(F(1), D) / 4
            require(val >= mid >= low, "fractional-part integral bound failed")
            frac_tests += 1

    # 3. Same-time deficit (1) exact overlap check on small finite pairs (v, w) with N = 20
    pair_tests = 0
    N_test = 20
    L_test = 2
    for v in range(1, 18):
        for w in range(v, 18):
            g = gcd(v, w)
            ell = (v * w) // g
            H = w // g
            A = F(2 * H, N_test)
            D = F(2 * (v // g), N_test)
            # Verify (A + D) / 2 <= A < ell (no nonzero multiple wraparound)
            require((A + D) / 2 <= A < ell, "nonzero translate wraparound")
            # Exact sum sum_{j != 0} f(j)
            j_max = floor((A + D) / 2)
            s_j = F(0)
            for j in range(1, j_max + 1):
                if j <= (A - D) / 2:
                    f_j = D
                else:
                    f_j = (A + D) / 2 - j
                s_j += 2 * f_j
            # Exact deficit = (g / ell) * (A * D - s_j)
            deficit_exact = F(g, ell) * (A * D - s_j)
            deficit_int = F(2 * g, ell) * _exact_frac_integral((A - D) / 2, D)
            require(deficit_exact == deficit_int, "deficit integral identity mismatch")
            if H <= L_test * N_test:
                rhs = F(2, N_test * N_test) * min(F(v, w), F(1, 2 * L_test))
                require(deficit_exact >= rhs, "eq (1) failed")
            pair_tests += 1

    # 4. Exact dyadic constant check: 1 - 8m >= 11/15 > 2/3 for m <= 1/30
    require(1 - 8 * F(1, 30) == F(11, 15) > F(2, 3), "dyadic m bound failed")

    # 5. Missing proof of s + d < 1/2 in displacement.md line 115 for ALL N >= 20
    delta = F(1, 10**12)
    eps = F(1, 500)
    worst_sd = F(0)
    for N in range(20, 2001):
        V_min = ceil(N * (1 - delta / 2))
        K = V_min - (N // 30)
        Nq_min = 15 * K * (K + 1)
        sd_max = F(2, Nq_min) * (1 + 1 / eps)
        if sd_max > worst_sd:
            worst_sd = sd_max
        require(sd_max < F(1, 2), f"s+d >= 1/2 at N={N}")
    require(worst_sd == F(167, 1050) and worst_sd < F(1, 2), "worst s+d mismatch")
    # For N > 2000: K >= (29/30 - 10^-12)*N > (96/100)*N, so Nq >= 15*K^2 > 13*N^2 > 52_000_000
    require(F(29, 30) - delta / 2 > F(96, 100), "asymptotic K lower bound failed")
    require(15 * F(96, 100) ** 2 > 13, "asymptotic Nq lower bound failed")
    require(F(2, 13 * 2000 * 2000) * (1 + 1 / eps) < F(1, 2), "large-N s+d bound failed")

    # 6. Exact finite constants in displacement.md lines 119-125
    k, L = 16, 1000
    R, z = 2**k, F(1, 15)
    G = F(1, 30)
    for _ in range(k):
        G = (7 * G + 3 * delta) / 8
    G_closed = F(7, 8) ** k / 30 + 3 * delta
    require(G <= G_closed, "dyadic recurrence failed")
    b = 2 * eps + 2 * G_closed
    charge_a = R * (10 / eps + 8)
    charge_b = 2 * L * (10 + 8 * R)
    charge = 2 * delta * max(charge_a, charge_b)
    require(b < F(12, 1000), "b < 0.012 failed")
    require(charge == F(262149, 125000000) and charge < F(21, 10000), "charge < 0.0021 failed")
    require(z - delta - b > F(54, 1000), "LHS > 0.054 failed")
    rhs = F(3, 2) * z * z + F(6, L) + charge + 2 * b + 2 * delta
    require(rhs < F(39, 1000), "RHS < 0.039 failed")
    # Also verify exact worst case over endpoints r in {eps, R}
    for r_val in (eps, F(R)):
        term = F(1, 2) * 4 * delta * max(R * (10 / r_val + 8), 2 * L * (10 + 8 * r_val))
        require(term <= charge, "charge endpoint dominance failed")

    print(
        f"THM_DISPLACEMENT deep checks passed: {frac_tests} fractional integrals, "
        f"{pair_tests} exact deficit pairs, s+d <= {worst_sd} < 1/2 for all N>=20, "
        f"finite constants exact."
    )


# ---------------------------------------------------------------------------
# Part 4: Clean assert-free replay of archive/legacy/polynomial-height/check.py
# ---------------------------------------------------------------------------

@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d != n)


def supported_part(a, b):
    part = 1
    while (g := gcd(a, b)) > 1:
        a //= g
        part *= g
    return part


def replay_legacy_check_py():
    # 1. check_projection
    tests = 0
    for a, d in product(range(1, 13), range(2, 10)):
        if gcd(a, d) != 1:
            continue
        for b in (1, 2, 3, 5, 6):
            t = supported_part(a, b)
            q = d * b
            for k in range(-2 * a, 2 * a + 1):
                hits = [(a * y + k) // d for y in range(q) if (a * y + k) % d == 0]
                require(len(hits) == b, "projection hit count")
                require(sum(label % (b * t) == 0 for label in hits) == (k % t == 0), "projection divisibility")
            for h in divisors(q):
                for z in range(h):
                    for x, c, n in ((F(1, 13), 3, 11), (F(-9, 17), 1, 41)):
                        direct = 0
                        for y in range(z, q, h):
                            phase = F(a, d) * (x + y)
                            label = round(phase)
                            if abs(phase - label) * n <= c and label % (b * t) == 0:
                                direct += gcd(label, a) - 2
                        center = F(a // t, h) * (x + z)
                        width = F(c * d, h * n * t)
                        projected = sum(
                            gcd(t * k, a) - 2
                            for k in range(ceil(center - width), floor(center + width) + 1)
                        )
                        require(direct == projected, "projection equality")
                        tests += 1
    proj_tests = tests

    # 2. check_masks
    rows = sorted((F(a, d), a, d) for d in (2, 3, 4, 6) for a in range(1, 10) if gcd(a, d) == 1)
    period = lcm(*(d for _, _, d in rows))
    tests = 0
    radius = F(3, 13)
    cuts = {F(0), F(period)}
    for v, _, _ in rows:
        for k in range(int(v * period) + 1):
            for sign in (-1, 1):
                cuts.add(((k + sign * radius) / v) % period)
    for left, right in pairwise(sorted(cuts)):
        w = (left + right) / 2
        y = floor(w)
        previous = set()
        previous_same = set()
        for i, (v, a, d) in enumerate(rows):
            label = round(v * w)
            if abs(v * w - label) > radius:
                continue
            z = F(d * label - a * y, a)
            full = basic = True
            for _, a2, d2 in rows[:i]:
                if label % (a * d2 // gcd(a * d2, a2 * d)) == 0:
                    full = False
                    if d2 == d:
                        basic = False
            require(full == (z not in previous), "mask full")
            require(basic == ((z, d) not in previous_same), "mask basic")
            require(gcd(label, a) == gcd(d * label - a * y, a), "mask gcd")
            previous.add(z)
            previous_same.add((z, d))
            tests += 1
    mask_tests = tests

    # 3. check_extended_pair
    rows2 = [(a, d) for a in range(1, 8) for d in range(2, 7) if gcd(a, d) == 1]
    tests = 0
    c, n = 3, 13
    for (a, d), (a2, d2) in combinations(rows2, 2):
        for h in divisors(gcd(d, d2)):
            for b in (1, 2, 3):
                period = lcm(b * d, h)
                step1, step2 = F(b * d, a), F(h, a2)
                r1, r2 = F(c * d, n * a), F(c * d2, n * a2)
                total = 0
                for i in range(int(period / step1)):
                    x = i * step1
                    for j in range(ceil((x - r1 - r2) / step2), floor((x + r1 + r2) / step2) + 1):
                        y = j * step2
                        if x != y:
                            total += max(0, min(x + r1, y + r2) - max(x - r1, y - r2))
                require(total * F(h, d2 * period) <= F(2 * c, n) ** 2 / b, "extended pair bound")
                tests += 1
    ext_tests = tests

    # 4. check_prior_moduli
    tests = 0
    for q in range(1, 121):
        for m in range(1, 81):
            for q0 in divisors(q):
                weight = sum(mobius(z) for z in divisors(q // q0) if m % (q0 * z) == 0)
                require(weight == (gcd(m, q) == q0), "mobius inversion")
            q0 = gcd(m, q)
            for b in (1, 2, 3, 6, 10, 30):
                require(gcd(m * b, q) == gcd(q0 * b, q), "prior modulus gcd")
                tests += 1
    prior_tests = tests

    # 5. check_copied_primes
    prior = ((2, 5, 3), (4, 5, 3))
    q = prod(m * rare * b for m, rare, b in prior)
    tests = 0
    for m, rare, copied, b, a in ((9, 35, 5, 2, 2), (25, 7, 1, 2, 6), (16, 25, 25, 3, 3)):
        d = m * rare
        h = gcd(m * b, q)
        t = supported_part(a, b)
        shared = d * b // copied
        require(gcd(a, d) == gcd(copied, shared) == 1, "copied primes gcd")
        require(gcd(shared, q) == h, "copied primes shared h")
        lift = lcm(q, d * b)
        x = F(7, 19)
        direct = [0] * q
        values = []
        for w in range(d * b):
            phase = F(a, d) * (w + x)
            label = round(phase)
            active = 13 * abs(phase - label) <= 3 and label % (b * t) == 0
            values.append((gcd(a, label) - 1) * active)
        for y in range(lift):
            for fresh in range(copied):
                w = (y + fresh * shared) % (d * b)
                direct[y % q] += values[w]
        require(sum(direct) > 0, "copied primes nonempty")
        for z, amount in enumerate(direct):
            center = F(a // t, h) * (x + z)
            width = F(3 * d, 13 * h * t)
            terms = sum(
                gcd(t * k, a) - 1
                for k in range(ceil(center - width), floor(center + width) + 1)
            )
            require(F(amount * q, copied * lift) == F(h * terms, d * b), "copied primes residue")
            tests += 1
    copied_tests = tests

    # 6. check_expansions
    tests = 0
    for truth in product((0, 1), repeat=8):
        coeff = list(truth)
        for bit in (1, 2, 4):
            for mask in range(8):
                if mask & bit:
                    coeff[mask] -= coeff[mask ^ bit]
        for y in range(8):
            for k in range(4):
                val = sum(coeff[s] for s in range(8) if s & y == s and s.bit_count() <= k)
                bound = (1 + 3 ** (k + 1)) * comb(y.bit_count(), k + 1)
                require(0 <= val + bound - truth[y] <= 2 * bound, "expansion bound")
                tests += 1
    for x in range(25):
        for k in range(0, 16, 2):
            for active in range(min(k, x) + 1):
                rest = x - active
                value = sum((-1) ** j * comb(rest, j) for j in range(k + 1))
                require(0 <= value - (rest == 0) <= comb(rest, k + 1), "Bonferroni bound")
                tests += 1
            require(comb(x, k + 1) >= (x > k), "binomial threshold")
    exp_tests = tests

    print(
        f"Legacy check.py replay passed: projection={proj_tests}, masks={mask_tests}, "
        f"extended_pair={ext_tests}, prior_moduli={prior_tests}, "
        f"copied_primes={copied_tests}, expansions={exp_tests}."
    )


def main():
    check_volume_anchor_identities()
    check_effective_coprime_interfaces()
    check_displacement_deep()
    replay_legacy_check_py()
    print("WAVE36A VERIFY OK")


if __name__ == "__main__":
    main()
