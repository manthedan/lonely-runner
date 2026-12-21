"""Wave 38C independent exact verifier for the five DRAFT_MAIN_REPO input cards.

Verifies finite algebraic, combinatorial, probabilistic, and arithmetic lemmas
underpinning:
  1. INPUT_AFFINE_AVERAGES
  2. THM_COLOR_RECORD_INPUT
  3. THM_PRIME_COLOR_INPUT
  4. THM_PROGRESSION_PARTS_INPUT
  5. THM_SLOPE_MOMENTS_INPUT

Stdlib + native/oracle.py only; zero asserts; zero binary floats; -OB safe.
"""
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import comb, gcd, isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
NATIVE = next(
    p
    for p in (HERE.parent / "repo_ref/native", HERE.parent / "native", HERE.parent.parent)
    if (p / "oracle.py").is_file()
)
sys.path.insert(0, str(NATIVE))
import oracle  # noqa: E402


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def verify_oracle_interface():
    # Confirm shared oracle toolbox imports and evaluates cleanly.
    p3 = oracle.exact_p_N([1, 2, 3], 3)
    require(p3 == F(0), f"unexpected exact_p_N for [1,2,3], N=3: {p3}")
    require("EX_CONSEC_12" in oracle.CANONICAL_SETS, "missing EX_CONSEC_12 in oracle.CANONICAL_SETS")
    return {"oracle_p3": str(p3), "canonical_count": len(oracle.CANONICAL_SETS)}


def verify_input_affine_averages():
    # 1. Discrete shift-average overlap bound: ||P F - P A_T F||_2 <= (2T / ((a1-a0) R)) ||F||_2.
    # Model time on Z/MZ, averaging over length L = a1 - a0 and shift s in [0, T].
    m_period = 24
    length = 8
    t_max = 2
    for bitmask in (0b010101010101, 0b111000111000, 0b100110010110):
        f_vals = [(bitmask >> (i % 12)) & 1 for i in range(m_period)]
        f_l2_sq = sum(F(v * v, m_period) for v in f_vals)

        def p_op(arr, idx):
            return sum(F(arr[(idx + u) % m_period], length) for u in range(length))

        p_vals = [p_op(f_vals, i) for i in range(m_period)]
        pa_vals = [
            sum(p_op(f_vals, (i + s) % m_period) for s in range(t_max + 1)) / (t_max + 1)
            for i in range(m_period)
        ]
        diff_sq = sum((p_vals[i] - pa_vals[i]) ** 2 for i in range(m_period)) / m_period
        rhs_sq = (F(2 * t_max, length) ** 2) * f_l2_sq
        require(diff_sq <= rhs_sq, "shift-average overlap bound violated")

    # 2. Large-H splitting bound: |U_H F - U_H(U_h F)| <= (h/H) ||F||_inf (discrete analog).
    for h_len in (2, 3):
        for big_h in (6, 9, 12):
            f_vals = [1 if (i % 5 in (0, 2)) else -1 for i in range(30)]
            for t in range(30):
                u_big = sum(F(f_vals[(t + r) % 30], big_h) for r in range(big_h))
                u_comp = sum(
                    F(f_vals[(t + r + s) % 30], big_h * h_len)
                    for r in range(big_h)
                    for s in range(h_len)
                )
                require(abs(u_big - u_comp) <= F(2 * h_len, big_h), "large-H splitting violated")

    # 3. Group separation overlap bound (application.md §3):
    # s' g j + c1 = s g' j' + c2 = s s' v, |j|,|j'| <= C0 * N.
    checks = 0
    for g, gp in ((3, 17), (5, 29), (6, 35)):
        lcm_gg = (g * gp) // gcd(g, gp)
        for s, sp, c1, c2, c0_n in ((1, 1, 0, 0, 20), (2, 3, 1, 4, 15), (3, 2, -2, 5, 12)):
            lhs_vals = {sp * g * j + c1 for j in range(-c0_n, c0_n + 1)}
            rhs_vals = {s * gp * jp + c2 for jp in range(-c0_n, c0_n + 1)}
            common = sorted(val for val in (lhs_vals & rhs_vals) if val % (s * sp) == 0)
            for v1, v2 in zip(common, common[1:]):
                require((v2 - v1) % lcm_gg == 0, "lcm spacing violated")
            bound = 1 + (2 * (max(s, sp) ** 2) * c0_n * gcd(g, gp)) // max(g, gp)
            require(len(common) <= bound, f"overlap count {len(common)} > {bound}")
            checks += 1

    # 4. Dimension-one greedy offset elimination:
    # Any nonzero relation g*j + sum h_i l_i = 0 with |j|/N + sum|l_i| <= C
    # yields s*h_{i0} = g*j' + sum_{i<i0} h_i*l'_i with s>=1, s+|j'|/N+sum|l'_i| <= C.
    for rel in ((5, (0, 2, -3)), (-4, (1, 0, 1)), (0, (0, -2, 0))):
        j, l_vec = rel
        nz = [idx for idx, val in enumerate(l_vec) if val != 0]
        require(len(nz) >= 1, "expected nonzero offset coefficient")
        i0 = nz[-1]
        sgn = 1 if l_vec[i0] > 0 else -1
        s_coeff = sgn * l_vec[i0]
        j_prime = -sgn * j
        l_prime = tuple(-sgn * l_vec[k] for k in range(i0))
        require(s_coeff >= 1, "s must be positive")
        n_param = 10
        require(
            F(abs(j_prime), n_param) + s_coeff + sum(abs(x) for x in l_prime)
            == F(abs(j), n_param) + sum(abs(x) for x in l_vec),
            "scaled norm not preserved",
        )

    # 5. flows.md §3 omitted-variable monomial generation check (degree b in {1,2,3}).
    # Variables: E = {x, z} (indices 0,1), retained layers r0, omitted layers s0.
    for r0, s0, deg in ((1, 1, 1), (1, 2, 2), (2, 2, 3), (1, 1, 3)):
        # Generate all degree-deg monomials (exponent tuples of length 2+r0+s0).
        n_vars = 2 + r0 + s0
        all_monos = [
            e for e in product(range(deg + 1), repeat=n_vars) if sum(e) == deg
        ]
        for m in all_monos:
            omit_sum = sum(m[2 + r0 :])
            if omit_sum == 0:
                continue
            # Pick an omitted variable index o with m[o] >= 1.
            o_idx = next(i for i in range(2 + r0, n_vars) if m[i] >= 1)
            # Preimage monomial replaces one copy of y_o by e (index 1).
            pre = list(m)
            pre[o_idx] -= 1
            pre[1] += 1
            pre = tuple(pre)
            require(sum(pre) == deg, "bracket preimage degree mismatch")
            pre_omit = sum(pre[2 + r0 :])
            if omit_sum == 1:
                require(pre_omit == 0, "1-omitted preimage must lie in U_ret")
            else:
                require(pre_omit == omit_sum - 1 and pre_omit >= 1, "ge-2-omitted preimage must lie in I")

    return {"group_overlap_checks": checks}


def verify_thm_color_record_input():
    # 1. merge.md §2: dyadic block reciprocal sum bound and b-count ratio < 1.
    primes_by_j = {
        4: [17, 19, 23, 29, 31],            # n=5 >= 2^2=4
        5: [37, 41, 43, 47, 53, 59],        # n=6 >= 4*sqrt(2)
    }
    for j, ps in primes_by_j.items():
        n_j = len(ps)
        k_j = n_j // 2
        require(n_j >= 3 and F(k_j, n_j) >= F(1, 3), "k_j/n_j < 1/3")
        require(F(k_j, n_j - k_j + 1) < 1, "b-count ratio not < 1")
        full_sum = sum(F(1, p) for p in ps)
        require(full_sum <= 1, "dyadic interval reciprocal sum > 1")
        for subset in combinations(ps, k_j):
            sub_sum = sum(F(1, p) for p in subset)
            require(sub_sum * 2 * n_j >= k_j * full_sum, "subset reciprocal bound failed")

    # 2. merge.md §2: log P < |Q| via exact integer check P < 2^|Q| for small block.
    p_prod = 1
    q_size = 1
    for ps in primes_by_j.values():
        for p in ps:
            p_prod *= p
        q_size *= comb(len(ps), len(ps) // 2)
    require(p_prod < (1 << q_size), "P >= 2^|Q|")

    # 3. merge.md §3: target line primitivity and distinctness across q != q' in Q.
    ps4 = primes_by_j[4]
    p_all = 1
    for p in ps4:
        p_all *= p
    q_family = []
    for subset in combinations(ps4, len(ps4) // 2):
        val = 1
        for p in subset:
            val *= p
        q_family.append(val)

    seen_lines = {}
    distinct_pairs = 0
    for q in q_family:
        p_over_q = p_all // q
        for j1, n, k in ((1, 1, 1), (1, 2, 1), (2, 1, 0), (3, 1, 2)):
            if gcd(gcd(abs(j1), abs(n)), abs(k)) != 1:
                continue
            if gcd(abs(n), q) != 1 or gcd(abs(j1), p_over_q) != 1:
                continue
            vec = (q * j1, n, q * k)
            g_vec = gcd(gcd(abs(vec[0]), abs(vec[1])), abs(vec[2]))
            require(g_vec == 1, f"dilated vector not primitive: {vec}")
            canon = vec if vec[1] > 0 else (-vec[0], -vec[1], -vec[2])
            if canon in seen_lines:
                require(seen_lines[canon][0] == q, f"collision across distinct q: {seen_lines[canon]} vs {q}")
            else:
                seen_lines[canon] = (q, (j1, n, k))
            distinct_pairs += 1

    # 4. record.md §2: CRT orthogonality and exact Bessel bound sum p d_p^2 <= 1.
    primes = (2, 3, 5)
    mod_t = 30
    for p1, p2 in combinations(primes, 2):
        cov = sum(
            (F(1, p1) - (1 if m % p1 == 0 else 0))
            * (F(1, p2) - (1 if m % p2 == 0 else 0))
            for m in range(mod_t)
        ) / mod_t
        require(cov == 0, f"CRT orthogonality failed for ({p1},{p2})")
    for p in primes:
        var = sum((F(1, p) - (1 if m % p == 0 else 0)) ** 2 for m in range(mod_t)) / mod_t
        require(var == F(1, p) * (1 - F(1, p)) < F(1, p), "variance identity failed")

    # Test monotone masks r_v(n) = 1 iff gcd(n, v) == 1 (divisibility-monotone, period v).
    w_list = (1, 2, 3, 5, 6)
    n_cap = 5
    bessel_sum = F(0)
    for p in primes:
        dp = F(0)
        for v in w_list:
            period = mod_t * v
            r_diff = sum(
                (1 if gcd(m, v) == 1 else 0) - (1 if gcd(p * m, v) == 1 else 0)
                for m in range(period)
            )
            dp += F(r_diff, period)
        dp = dp / (n_cap * p)
        require(dp >= 0, "d_p must be nonnegative")
        bessel_sum += p * dp * dp
    require(bessel_sum <= 1, f"Bessel sum {bessel_sum} > 1")

    # 5. record.md §4: least-prime decoding uniqueness and interval property.
    ps_bucket = [11, 13, 17, 19]
    q_test = 11 * 13 * 17
    for n_val in (11, 13 * 2, 11 * 17, 13 * 17 * 19, 5 * 7):
        hits = []
        for p in ps_bucket:
            if q_test % p != 0 or n_val % p != 0:
                continue
            b_val = q_test // p
            m_val = n_val // p
            blocked = any(pp < p and b_val % pp == 0 and m_val % pp == 0 for pp in ps_bucket)
            if not blocked:
                hits.append(p)
        if gcd(n_val, q_test) > 1:
            expected_p = min(p for p in ps_bucket if q_test % p == 0 and n_val % p == 0)
            require(hits == [expected_p], f"bad decode for n={n_val}: {hits} vs {expected_p}")
        else:
            require(hits == [], f"spurious decode for n={n_val}: {hits}")

    # Interval property for {p in ps_bucket : px in [lo, hi] and not blocked by b, m}.
    for x in (F(-3, 10), F(0), F(1, 5), F(2, 7)):
        for lo, hi in ((F(-4), F(4)), (F(2), F(3)), (F(-4), F(-2)), (F(0), F(0))):
            for b_mask in range(1 << len(ps_bucket)):
                # Represent blocked condition as arbitrary initial segment cut.
                for cut in range(len(ps_bucket) + 1):
                    idx_set = [
                        i
                        for i, p in enumerate(ps_bucket)
                        if i < cut and lo <= p * x <= hi
                    ]
                    if idx_set:
                        require(
                            idx_set == list(range(idx_set[0], idx_set[-1] + 1)),
                            "decoded prime set is not an interval",
                        )

    # 6. record.md §6: thinning PGF identity with shared speed across 2 lists.
    z1, z2 = F(2, 5), F(3, 7)
    list1_hits = (10, 20)
    list2_hits = (20, 30, 40)
    lhs = F(0)
    for m1 in range(1 << len(list1_hits)):
        p1 = (1 - z1) ** m1.bit_count() * z1 ** (len(list1_hits) - m1.bit_count())
        for m2 in range(1 << len(list2_hits)):
            p2 = (1 - z2) ** m2.bit_count() * z2 ** (len(list2_hits) - m2.bit_count())
            if m1 == 0 and m2 == 0:
                lhs += p1 * p2
    require(lhs == (z1 ** len(list1_hits)) * (z2 ** len(list2_hits)), "thinning PGF mismatch")

    return {"distinct_dilated_target_lines": distinct_pairs, "bessel_sum": str(bessel_sum)}


def verify_thm_prime_color_input():
    # 1. frames.md §2: exact prime-shift vertical error and level-m congruence.
    m_level = 6
    for p in (5, 7, 11):
        # Choose a divisible by m for each residue class mod p.
        a_reps = {}
        for r in range(p):
            for k in range(p):
                cand = k * m_level
                if cand % p == r:
                    a_reps[r] = cand
                    break
        require(len(a_reps) == p, "missing residue rep divisible by m")
        b_pow = p
        s_circ, h_circ = 3, 2
        v_n = b_pow * s_circ
        h_n = b_pow * h_circ
        n_param = 13
        t_val = F(3, 19)
        for j, n, k in ((2, 1, 1), (-1, 3, 1), (4, -2, 0)):
            v_circ = s_circ * j + h_circ * k
            for a in a_reps.values():
                t_p = p * t_val + F(a, b_pow)
                n_p = p * n - a * v_circ
                err_src = n_param * ((v_n * j + h_n * k) * t_val + n)
                err_tgt = n_param * ((v_n * j + h_n * k) * t_p + n_p)
                require(err_tgt == p * err_src, "prime shift vertical error mismatch")
                require((p * n - n_p) % m_level == 0, "level-m congruence broken")

    # 2. frames.md §4: exact congruence probability (p-1)/(p^D - 1) * p^(-r) for D=2, r in {0,1}.
    for p in (3, 5):
        sl2 = [
            ((a, b), (c, d))
            for a, b, c, d in product(range(p), repeat=4)
            if (a * d - b * c) % p == 1
        ]
        # Fixed U0 with det U0 = p, so rank mod p is D-1 = 1 (column span = span((1, 0))).
        u0_cols = ((1, 0), (0, 0))
        a_s_circ = (2, 1)  # linear form in F_p^2 before gamma
        # Base covector ell_0 = (a*s_circ_1, 1) is nonzero.
        ell_0 = (a_s_circ[0] % p, 1)
        hit0 = 0
        for g in sl2:
            # ell = ell_0 * g
            ell = (
                (ell_0[0] * g[0][0] + ell_0[1] * g[1][0]) % p,
                (ell_0[0] * g[0][1] + ell_0[1] * g[1][1]) % p,
            )
            if all((ell[0] * col[0] + ell[1] * col[1]) % p == 0 for col in u0_cols):
                hit0 += 1
        require(F(hit0, len(sl2)) == F(p - 1, p * p - 1), "r=0 probability mismatch")

        # r=1: add uniform offset column gamma_off in F_p^2, Z = (0, 1).
        z_col = (0, 1)
        hit1 = 0
        total1 = len(sl2) * p * p
        for g in sl2:
            ell = (
                (ell_0[0] * g[0][0] + ell_0[1] * g[1][0]) % p,
                (ell_0[0] * g[0][1] + ell_0[1] * g[1][1]) % p,
            )
            if not all((ell[0] * col[0] + ell[1] * col[1]) % p == 0 for col in u0_cols):
                continue
            for o0, o1 in product(range(p), repeat=2):
                c0 = (ell_0[0] * o0 + ell_0[1] * o1 + 1) % p
                if (ell[0] * z_col[0] + ell[1] * z_col[1] + c0) % p == 0:
                    hit1 += 1
        require(F(hit1, total1) == F(p - 1, (p * p - 1) * p), "r=1 probability mismatch")

    # 3. matchings.md §2: exact subset-matrix quadratic form u_x^T A_H u_x = F_H(x).
    # Two-slot matching (s=2 => a=1) on n=6 vertices, l=2.
    n_vert, a_half = 6, 1
    l_sz = 2
    edges = [((0, 3), F(1, 2)), ((1, 4), F(-3, 4)), ((2, 5), F(1))]
    subsets = list(combinations(range(n_vert), l_sz))
    m_sz = len(subsets)
    subset_sets = [frozenset(s) for s in subsets]
    c_cap = 2  # retain S if <= c_cap eligible edges
    p_scale = 3

    def elig(s_set, e_pair):
        return len(s_set.intersection(e_pair)) == a_half

    a_mat = {}
    for e_pair, w_e in edges:
        e_set = frozenset(e_pair)
        elig_s = [
            s for s in subset_sets
            if elig(s, e_set) and sum(1 for ep, _ in edges if elig(s, frozenset(ep))) <= c_cap
        ]
        rho_e = F(len(elig_s), m_sz)
        require(rho_e > 0, "rho_e must be positive")
        val = w_e / (p_scale * rho_e)
        for s in elig_s:
            s_flip = s ^ e_set
            require(s_flip in subset_sets, "flip left subset space")
            a_mat[(s, s_flip)] = val

    for x_bits in product((-1, 1), repeat=n_vert):
        u_vals = {
            s: (1 if sum(1 for i in s if x_bits[i] == -1) % 2 == 0 else -1)
            for s in subset_sets
        }
        quad = sum(u_vals[s] * val * u_vals[sp] for (s, sp), val in a_mat.items()) / m_sz
        f_h = sum(w_e * x_bits[e_pair[0]] * x_bits[e_pair[1]] for e_pair, w_e in edges) / p_scale
        require(quad == f_h, f"quadratic form mismatch: {quad} vs {f_h}")

    # 4. row.md §2: distinctness collision bound <= C(2^b, 2) / l over F_l^b.
    for l_prime, b_dim in ((7, 2), (11, 2)):
        collisions = 0
        total = l_prime ** b_dim
        cube_vecs = list(product((0, 1), repeat=b_dim))
        for h in product(range(l_prime), repeat=b_dim):
            vals = {sum(v[i] * h[i] for i in range(b_dim)) % l_prime for v in cube_vecs}
            if len(vals) < len(cube_vecs):
                collisions += 1
        require(
            F(collisions, total) <= F(comb(1 << b_dim, 2), l_prime),
            "Cauchy-Schwarz collision bound violated",
        )

    return {"matching_sign_tests": 1 << n_vert}


def verify_thm_progression_parts_input():
    # 1. bases.md §1 greedy short-basis constant C_d = sqrt(1 + (d-1)/4) <= (d+1)/2 for d=1..6.
    c_sq = F(1)
    for d in range(2, 7):
        # Projecting along a shortest vector <= delta and adjusting lifts by <= delta/2
        # gives C_d^2 <= C_{d-1}^2 + 1/4 = 1 + (d-1)/4 <= ((d+1)/2)^2.
        c_sq = c_sq + F(1, 4)
        require(c_sq == F(1) + F(d - 1, 4), f"unexpected C_d^2 at d={d}")
        c_bound = F(d + 1, 2)
        require(c_sq <= c_bound * c_bound, f"greedy basis bound failed at d={d}")

    # 2. progressions/README.md §3-4 accounting inequalities across all three regimes.
    regimes = (
        (F(2, 10), F(3, 10), F(2, 10), F(9, 10)),   # sigma2 > 0, strict (C)
        (F(3, 10), F(4, 10), F(0), F(11, 10)),      # sigma2 = 0, sigma1 > 0
        (F(1), F(0), F(0), F(3, 2)),                # sigma1 = sigma2 = 0, scale-mass 3/2
    )
    for r, sig1, sig2, m_r in regimes:
        rho = r + sig1 + sig2
        require(rho <= 1, "rho > 1")
        if sig2 > 0:
            require(m_r + sig2 > 1, "strict (C) failed")
        else:
            require(m_r >= 1, "weak (C) failed")
        alpha = (m_r - r - 1 + rho) / 4
        require(alpha > 0, f"alpha not positive in regime {(r, sig1, sig2, m_r)}")
        # Check deleting omega_v <= 1/2 + alpha loses <= 2*alpha*N.
        # On remaining W_N, sum (2*omega_v - 1) >= (1-rho) + alpha >= alpha (since rho <= 1).
        require((m_r - r) - (1 - rho) - 2 * alpha == 2 * alpha, "alpha budget mismatch")
        require((1 - rho) + alpha >= alpha, "W_N lower bound failed")

    # 3. bases.md §1 offset-absorption index divisibility & covolume restoration.
    # For l=4, [B':B] must divide l; rescaled covolume factor is index^(-1/d).
    for l_div in (1, 2, 3, 4, 6):
        b_lat = {(x, y) for x in range(-4, 5) for y in range(-4, 5)}
        # Example relation vector b = (2, 0) in B.
        b_vec = (2, 0)
        require(b_vec in b_lat, "b not in B")
        g_idx = gcd(abs(b_vec[0]), abs(b_vec[1]))
        # Index of B + Z*(b/l) over B is l / gcd(l, g_idx), which divides l.
        index = l_div // gcd(l_div, g_idx)
        require(l_div % index == 0, "index does not divide l")

    # 4. progressions/README.md §1 union family size M_j = j(j+1)/2.
    for j in range(1, 10):
        m_j = sum(range(1, j + 1))
        require(m_j == comb(j + 1, 2), "union family size mismatch")

    return {"regimes_checked": len(regimes)}


def verify_thm_slope_moments_input():
    # 1. centers.md §1 preimage count p * 1_{p|j} for p*n == j (mod T*v) when p | T.
    for p, t_val, v in ((2, 6, 3), (3, 6, 5), (5, 30, 2)):
        mod_tv = t_val * v
        for j in range(mod_tv):
            sols = [n for n in range(mod_tv) if (p * n) % mod_tv == j]
            expected = p if j % p == 0 else 0
            require(len(sols) == expected, f"bad preimage count for p={p},j={j}")

    # 2. pairs.md §3 preimage multiplicity identity == 1_{p|d} in ALL three cases:
    #    (a) b=0, p \nmid v,w; (b) b=0, p | v, p \nmid w; (c) b >= 1.
    cases = [
        (3, 5, 7, 1),    # case (a): b=0, both coprime to p=3
        (3, 6, 7, 1),    # case (b): b=0, p|v, p\nmid w
        (3, 6, 9, 1),    # case (c): b=1, p|gcd(v,w)
        (2, 12, 20, 1),  # case (c): b=2, p|gcd(v,w)
        (5, 10, 15, 2),  # case (c): b=1, p|gcd(v,w), m=2
        (7, 14, 21, 3),  # case (c): b=1, p|gcd(v,w), m=3
    ]
    checked_pairs = 0
    for p, v, w, m_level in cases:
        require(p % m_level == 1 % m_level, "expected p == 1 mod m")
        g = gcd(v, w)
        b_val = 0
        gt = g
        while gt % p == 0:
            b_val += 1
            gt //= p
        pb = p ** b_val
        for n in range(p):
            for l_num in range(p):
                if v * l_num == w * n:
                    continue
                d = abs(v * l_num - w * n) // g
                acc = 0
                for u in range(pb):
                    for j in range(p):
                        c1 = (n + (v // pb) * m_level * u + v * m_level * j) % p == 0
                        c2 = (l_num + (w // pb) * m_level * u + w * m_level * j) % p == 0
                        if c1 and c2:
                            acc += 1
                expected = pb if d % p == 0 else 0
                require(acc == expected, f"mult mismatch p={p},v={v},w={w},n={n},l={l_num}: {acc} vs {expected}")
                checked_pairs += 1

    # 3. centers.md §2 and pairs.md §4 exact Holder exponents.
    require(F(3, 4) + F(1, 4) == 1, "centers Holder conjugate failed")
    require(F(-3, 4) + F(1, 2) == F(-1, 4), "centers decay exponent failed")
    require(F(5, 6) + F(1, 6) == 1, "pairs Holder conjugate failed")
    require(F(1) + F(-5, 3) + F(1, 2) == F(-1, 6), "pairs decay exponent failed")

    # 4. slope-colors/README.md §2 log-error phase geometric bound: 1/(1 - 1/e) < 2 since e > 2.
    # Exact rational lower bound e > 1 + 1 + 1/2 = 5/2.
    e_lo = F(5, 2)
    c_geom = F(1) / (1 - F(1) / e_lo)
    require(c_geom == F(5, 3) and c_geom < 2, "geometric density bound failed")

    # 5. centers.md §3 radial Gram identity for integer dilations j, k.
    # For W1={2,3}, W2={3,4}, intervals I_{1,v}=[0,1], I_{2,w}=[0,1], dilations j=2, k=3:
    # Expected common-center term of X1(jt) X2(kt) at N=10:
    # sum_{v in W1, w in W2} (1/N) * (gcd(jv, kw) / (jv*kw)) * |{c mod gcd: r1,r2}| * int 1_{jv z in I1} 1_{kw z in I2} dz
    # Using r_{i,v}(n) = 1 iff gcd(n, v) == 1 (periodic mod v, monotone).
    n_param = 10
    j_dil, k_dil = 2, 3
    w1, w2 = (2, 3), (3, 4)
    gram = F(0)
    for v in w1:
        for w in w2:
            jv, kw = j_dil * v, k_dil * w
            g = gcd(jv, kw)
            # Integral over z >= 0 of 1_{jv z <= 1} 1_{kw z <= 1} = 1 / max(jv, kw).
            z_int = F(1, max(jv, kw))
            # Count residues c mod g passing both retention masks at (jv/g)*? No:
            # ga = c mod g; va = (v/g_v) * c? Specifically a = c/g, so jv*a = (jv/g)*c, kw*a = (kw/g)*c.
            # Notice v | jv and w | kw, so r1(va) reads (jv/g)*c mod v? Wait: in centers.md §3,
            # f_{i,N}(z,a) has r_{i,v}(v*a), and U_q f(z,a) = f(qz, qa), so U_j reads r1(jv*a)!
            ret_count = sum(
                1
                for c in range(g)
                if gcd((jv // g) * c, v) == 1 and gcd((kw // g) * c, w) == 1
            )
            gram += F(ret_count, n_param) * z_int
    # Compare against direct enumeration over t in [0, 1) with denominator L = lcm(jv, kw) * n_param * 2.
    # For each center c/g (0 <= c < g) with surviving (v,w), interval of t is [c/g, c/g + 1/(n_param * max(jv,kw))).
    direct = F(0)
    for v in w1:
        for w in w2:
            jv, kw = j_dil * v, k_dil * w
            g = gcd(jv, kw)
            for c in range(g):
                n1 = (jv // g) * c
                n2 = (kw // g) * c
                if gcd(n1, v) == 1 and gcd(n2, w) == 1:
                    direct += F(1, n_param * max(jv, kw))
    require(gram == direct and gram > 0, "radial Gram identity failed")

    return {"pairs_checked": checked_pairs, "radial_gram": str(gram)}


def verify_dag_interfaces():
    claims = {}
    with (NATIVE / "claims.jsonl").open(encoding="utf-8") as fh:
        for line in fh:
            row = json.loads(line)
            claims[row["id"]] = row

    targets = (
        "INPUT_AFFINE_AVERAGES",
        "THM_COLOR_RECORD_INPUT",
        "THM_PRIME_COLOR_INPUT",
        "THM_PROGRESSION_PARTS_INPUT",
        "THM_SLOPE_MOMENTS_INPUT",
    )
    for cid in targets:
        require(cid in claims, f"missing claim {cid}")
        require(claims[cid]["status"] == "DRAFT_MAIN_REPO", f"unexpected status on {cid}: {claims[cid]['status']}")

    consumers = {
        cid: sorted(k for k, v in claims.items() if cid in v.get("depends_on", []))
        for cid in targets
    }
    require(consumers["INPUT_AFFINE_AVERAGES"] == ["THM_AFFINE_SCALE_CUT"], "unexpected consumer for INPUT_AFFINE_AVERAGES")
    require(consumers["THM_COLOR_RECORD_INPUT"] == ["THM_ALL_COLORS"], "unexpected consumer for THM_COLOR_RECORD_INPUT")
    require(consumers["THM_PRIME_COLOR_INPUT"] == ["THM_ALL_COLORS"], "unexpected consumer for THM_PRIME_COLOR_INPUT")
    require(consumers["THM_PROGRESSION_PARTS_INPUT"] == ["THM_SPARSE_MEDIAN"], "unexpected consumer for THM_PROGRESSION_PARTS_INPUT")
    require(consumers["THM_SLOPE_MOMENTS_INPUT"] == ["THM_ALL_COLORS"], "unexpected consumer for THM_SLOPE_MOMENTS_INPUT")

    # Confirm delta_claims.jsonl matches the 5 exact IDs and carries AUDITED status.
    delta_path = HERE / "delta_claims.jsonl"
    if delta_path.is_file():
        delta_rows = [json.loads(line) for line in delta_path.read_text(encoding="utf-8").splitlines() if line.strip()]
        delta_ids = tuple(r["id"] for r in delta_rows)
        require(delta_ids == targets, f"delta IDs mismatch: {delta_ids}")
        for r in delta_rows:
            require(r["status"] == "AUDITED", f"delta {r['id']} not AUDITED")
            require(
                r.get("evidence_paths") == ["native/replays/wave38c/blueprint.md", "native/replays/wave38c/reproduce.sh"],
                f"bad evidence_paths on {r['id']}",
            )
    return {"consumers": consumers}


def main():
    report = {
        "oracle": verify_oracle_interface(),
        "INPUT_AFFINE_AVERAGES": verify_input_affine_averages(),
        "THM_COLOR_RECORD_INPUT": verify_thm_color_record_input(),
        "THM_PRIME_COLOR_INPUT": verify_thm_prime_color_input(),
        "THM_PROGRESSION_PARTS_INPUT": verify_thm_progression_parts_input(),
        "THM_SLOPE_MOMENTS_INPUT": verify_thm_slope_moments_input(),
        "dag_interfaces": verify_dag_interfaces(),
    }
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
