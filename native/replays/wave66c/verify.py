"""Exact int/Fraction verifier for Wave 66C: 2-adic Bochner certificates & coset transport.

Standalone stdlib-only verifier (safe under python3 -OB and isolated execution).
Zero binary floats, zero assert statements, strict visible-Fraction division everywhere.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb, gcd, lcm, prod


def check(cond, msg):
    if not cond:
        raise ArithmeticError(f"Wave 66C check failed: {msg}")


def v2(n):
    return (n & -n).bit_length() - 1


def dist_T(x: Fraction) -> Fraction:
    r = x % 1
    return r if 2 * r <= 1 else Fraction(1) - r


def tent_eval(x: Fraction, rad: Fraction) -> Fraction:
    d_val = dist_T(x)
    return (Fraction(1) - d_val / rad) / rad if d_val < rad else Fraction(0)


def exact_L_shifted(V, alpha=None):
    """Exact rational L(V; alpha) = max_t min_i ||v_i t + alpha_i||."""
    k = len(V)
    if alpha is None:
        alpha = [Fraction(0)] * k
    # Sort speed-phase pairs by speed so vj > vi (signed difference matches aj - ai)
    pairs = sorted(zip(V, alpha), key=lambda p: p[0])
    ts = set()
    for i in range(k):
        vi, ai = pairs[i]
        for n in range(2 * vi):
            ts.add(((Fraction(n) - 2 * ai) / (2 * vi)) % 1)
        for j in range(i + 1, k):
            vj, aj = pairs[j]
            s = vi + vj
            for n in range(s):
                ts.add(((Fraction(n) - ai - aj) / s) % 1)
            d = vj - vi
            if d > 0:
                for n in range(d):
                    ts.add(((Fraction(n) - (aj - ai)) / d) % 1)
    best = Fraction(0)
    best_t = Fraction(0)
    for t in ts:
        cur = Fraction(1, 2)
        for vi, ai in pairs:
            val = dist_T(t * vi + ai)
            if val < cur:
                cur = val
                if cur <= best:
                    break
        if cur > best:
            best = cur
            best_t = t
    return best, best_t


# ---------- Piecewise-linear Bochner autocorrelation integrator ----------

def tent_knots(r: Fraction):
    return [(-r, Fraction(0)), (Fraction(0), Fraction(1) / r), (r, Fraction(0))]


def twobump_knots(a: Fraction, eps: Fraction):
    """Exact autocorrelation phi = h * tilde{h} of symmetric two-boxcar h supported
    on [-(a+eps)/2, (a+eps)/2], valid for 0 < eps <= a/2 (support [-(a+eps), a+eps])."""
    check(Fraction(0) < eps and 2 * eps <= a, "invalid two-bump parameters")
    return [
        (-a - eps, Fraction(0)),
        (-a, Fraction(1) / (4 * eps)),
        (-a + eps, Fraction(0)),
        (-eps, Fraction(0)),
        (Fraction(0), Fraction(1) / (2 * eps)),
        (eps, Fraction(0)),
        (a - eps, Fraction(0)),
        (a, Fraction(1) / (4 * eps)),
        (a + eps, Fraction(0)),
    ]


def eval_knots(knots, x: Fraction) -> Fraction:
    z = (x + Fraction(1, 2)) % 1 - Fraction(1, 2)
    if z <= knots[0][0] or z >= knots[-1][0]:
        return Fraction(0)
    for (x0, y0), (x1, y1) in zip(knots, knots[1:]):
        if x0 <= z <= x1:
            if x1 == x0:
                return y0
            return y0 + (y1 - y0) * (z - x0) / (x1 - x0)
    return Fraction(0)


def integrate_affine_product(vals_l, vals_r, width: Fraction) -> Fraction:
    poly = [Fraction(1)]
    for vl, vr in zip(vals_l, vals_r):
        diff = vr - vl
        nxt = [Fraction(0)] * (len(poly) + 1)
        for idx, c in enumerate(poly):
            nxt[idx] += c * vl
            nxt[idx + 1] += c * diff
        poly = nxt
    total = Fraction(0)
    for idx, c in enumerate(poly):
        total += Fraction(c, idx + 1)
    return width * total


def delta_pw_linear(V, knots_list, alpha=None, t_lo: Fraction = Fraction(0),
                    t_hi: Fraction = Fraction(1)) -> Fraction:
    """Exact int_{t_lo}^{t_hi} prod_i phi_i(v_i*t + alpha_i - 1/2) dt for piecewise-linear phi_i."""
    k = len(V)
    if alpha is None:
        alpha = [Fraction(0)] * k
    active = [(t_lo, t_hi)]
    order = sorted(range(k), key=lambda i: V[i])
    half = Fraction(1, 2)
    for idx in order:
        v = V[idx]
        a = alpha[idx]
        s_lo = knots_list[idx][0][0]
        s_hi = knots_list[idx][-1][0]
        new_active = []
        for A, B in active:
            lo_q = v * A - half + a - s_hi
            hi_q = v * B - half + a - s_lo
            n_lo = lo_q.numerator // lo_q.denominator + 1
            n_hi = (hi_q.numerator - 1) // hi_q.denominator
            for n in range(n_lo, n_hi + 1):
                il = (Fraction(n) + half - a + s_lo) / v
                ir = (Fraction(n) + half - a + s_hi) / v
                lo = A if A > il else il
                hi = B if B < ir else ir
                if lo < hi:
                    new_active.append((lo, hi))
        active = new_active
        if not active:
            return Fraction(0)
    ans = Fraction(0)
    for seg_lo, seg_hi in active:
        cuts = {seg_lo, seg_hi}
        for i in range(k):
            v = V[i]
            a = alpha[i]
            x_lo = v * seg_lo + a - half
            x_hi = v * seg_hi + a - half
            for kx, _ in knots_list[i]:
                q_lo = x_lo - kx
                q_hi = x_hi - kx
                n_s = q_lo.numerator // q_lo.denominator
                n_e = q_hi.numerator // q_hi.denominator + 1
                for n in range(n_s, n_e + 1):
                    t = (Fraction(n) + half - a + kx) / v
                    if seg_lo < t < seg_hi:
                        cuts.add(t)
        sorted_cuts = sorted(cuts)
        for l_pt, r_pt in zip(sorted_cuts, sorted_cuts[1:]):
            mid = (l_pt + r_pt) * Fraction(1, 2)
            if any(eval_knots(knots_list[i], V[i] * mid + alpha[i] - half) == 0 for i in range(k)):
                continue
            vals_l = [eval_knots(knots_list[i], V[i] * l_pt + alpha[i] - half) for i in range(k)]
            vals_r = [eval_knots(knots_list[i], V[i] * r_pt + alpha[i] - half) for i in range(k)]
            ans += integrate_affine_product(vals_l, vals_r, r_pt - l_pt)
    return ans


def delta_tent(V, radii, alpha=None, t_lo: Fraction = Fraction(0),
               t_hi: Fraction = Fraction(1)) -> Fraction:
    return delta_pw_linear(V, [tent_knots(r) for r in radii], alpha, t_lo, t_hi)


# ---------- Exact integer nullspace (Lambda_v and Lambda_v^0) ----------

def integer_kernel_basis_1row(vec):
    """Exact Z-basis of {m in Z^k : m . vec = 0} via unimodular Euclidean reduction."""
    k = len(vec)
    a = list(vec)
    U = [[1 if i == j else 0 for j in range(k)] for i in range(k)]
    # Repeatedly reduce nonzero entries using the smallest positive magnitude entry
    while sum(1 for x in a if x != 0) > 1:
        p = min((i for i in range(k) if a[i] != 0), key=lambda i: abs(a[i]))
        for j in range(k):
            if j != p and a[j] != 0:
                q = a[j] // a[p]
                a[j] -= q * a[p]
                for r in range(k):
                    U[r][j] -= q * U[r][p]
    piv = next(i for i in range(k) if a[i] != 0)
    check(abs(a[piv]) == gcd(*vec), "unimodular gcd")
    basis = [[U[r][j] for r in range(k)] for j in range(k) if j != piv]
    for b in basis:
        check(sum(x * y for x, y in zip(b, vec)) == 0, "kernel row orthogonality")
    return basis


def affine_sublattice_basis(V):
    """Exact Z-basis of Lambda_v and Lambda_v^0 = {m in Lambda_v : sum(m) = 0}."""
    B = integer_kernel_basis_1row(V)
    sums = [sum(b) for b in B]
    d_sig = gcd(*sums)
    if len(B) == 1:
        return B, [], d_sig
    coeffs = integer_kernel_basis_1row(sums)
    B0 = []
    for c in coeffs:
        row = [sum(c[j] * B[j][i] for j in range(len(B))) for i in range(len(V))]
        check(sum(row) == 0 and sum(x * y for x, y in zip(row, V)) == 0, "affine basis row")
        B0.append(row)
    return B, B0, d_sig


# ---------- Section 1: Algebraic exact sequence & character uniqueness ----------

def verify_exact_sequence_and_character_uniqueness():
    half_k6 = [
        ([1, 2, 3, 4, 6, 9], {2, 3, 4, 6}),
        ([1, 2, 3, 4, 7, 9], {2, 3, 4}),
        ([1, 2, 3, 4, 8, 12], {2, 3, 4, 8}),
        ([1, 3, 4, 5, 6, 9], {3, 4, 5, 6}),
        ([2, 3, 4, 5, 6, 9], {4, 6, 9}),
    ]
    half_k8 = [
        ([1, 3, 4, 5, 6, 7, 9, 11], {3, 4, 5, 6, 7}),
        ([1, 2, 3, 4, 6, 8, 10, 15], {2, 3, 4, 6, 8, 10}),
        ([1, 2, 3, 4, 8, 11, 12, 16], {2, 3, 4, 8, 16}),
    ]
    extra = [
        ([1, 2], None),
        ([1, 2, 3], None),
        ([1, 2, 3, 4], None),
        ([1, 3, 4, 7], None),
        ([2, 3, 4, 6], None),
        ([1, 4, 7, 10], None),
        ([1, 6, 11, 16], None),
        ([1, 3, 5, 7], None),
    ]
    checked = 0
    for V, B_fail in half_k6 + half_k8 + extra:
        k = len(V)
        check(gcd(*V) == 1, ("primitive", V))
        B_lat, B0, d_sig = affine_sublattice_basis(V)
        D_V = gcd(*(V[j] - V[i] for i in range(k) for j in range(i + 1, k)))
        check(d_sig == D_V, ("Sigma(Lambda_v) = D(V)Z", V, d_sig, D_V))
        O_mask = sum(1 << i for i, v in enumerate(V) if v % 2 == 1)
        E_mask = ((1 << k) - 1) ^ O_mask
        # Check sum_{i in O} m_i = 0 mod 2 on every basis vector of Lambda_v
        for b in B_lat:
            check(sum(b[i] for i in range(k) if V[i] % 2 == 1) % 2 == 0, ("2-adic parity", V, b))
        # Exhaustive enumeration of all 2^k half-integer subsets B
        pos_masks = []
        for mask in range(1 << k):
            # chi_B(m) = (-1)^{sum_{i not in B} m_i} = +1 on all of B0 iff sum_{i in B} m_i = 0 mod 2
            # (since sum_all m_i = 0 on B0!)
            ok = True
            for row in B0:
                if sum(row[i] for i in range(k) if (mask >> i) & 1) % 2 != 0:
                    ok = False
                    break
            if ok:
                pos_masks.append(mask)
        if D_V % 2 == 1:
            expected = sorted({0, O_mask, (1 << k) - 1, E_mask})
            check(sorted(pos_masks) == expected, ("uniqueness of alpha=0 on Lambda_v^0", V, pos_masks, expected))
        else:
            # All speeds odd => O_mask == (1<<k)-1, E_mask == 0; kernel still has size 2 in Hom(Lambda_v, +-1)
            # giving 4 masks modulo {0, O_mask}: 0, all-ones, plus the higher 2-adic split
            check(len(pos_masks) == 4, ("even D(V) kernel size", V, pos_masks))
        if B_fail is not None:
            fail_mask = sum(1 << i for i, v in enumerate(V) if v in B_fail)
            check(fail_mask not in pos_masks, ("failing half-shift must flip sign on Lambda_v^0", V, B_fail))
            # Verify an explicit affine basis vector flips sign under chi_B while staying +1 under chi_0
            flip_rows = [r for r in B0 if sum(r[i] for i in range(k) if (fail_mask >> i) & 1) % 2 == 1]
            check(len(flip_rows) >= 1, ("explicit flipping affine row", V))
        checked += 1
    # Explicit witness on {1,2,3,4,6,9} with B={2,3,4,6}: 1 + 6 = 3 + 4 => m=(1,0,-1,-1,1,0)
    m_aff = (1, 0, -1, -1, 1, 0)
    V0 = (1, 2, 3, 4, 6, 9)
    check(sum(m_aff) == 0 and sum(a * b for a, b in zip(m_aff, V0)) == 0, "1+6=3+4 affine")
    check(sum(m_aff[i] for i in range(6) if V0[i] not in {2, 3, 4, 6}) % 2 == 1, "1+6=3+4 flips under B")
    return checked


# ---------- Section 2: Exact cyclotomic Parseval cross-check ----------

def verify_cyclic_parseval_and_factorization():
    """Exact cyclic group Z/NZ (N=8,16) verification in Z[X]/(X^(N/2)+1) of:
    time-domain product == full dual-lattice sum == odd-sector factorization == affine-coset sum."""
    checks = 0
    for N, cases in (
        (8, [((1, 2, 3), (2, 3, 2)), ((1, 2, 4), (3, 2, 3)), ((1, 3, 4), (2, 2, 3))]),
        (16, [((1, 2, 3), (5, 3, 5)), ((1, 3, 4), (4, 6, 3))]),
    ):
        n = N // 2

        def mul_cyc(f, g):
            h = [0] * n
            for i, a in enumerate(f):
                if not a:
                    continue
                for j, b in enumerate(g):
                    if not b:
                        continue
                    s = i + j
                    if s < n:
                        h[s] += a * b
                    else:
                        h[s - n] -= a * b
            return h

        def scale_cyc(f, c):
            return [a * c for a in f]

        for V, Ls in cases:
            k = len(V)
            check(gcd(*V) == 1, "cyclic primitive")
            # For boxcar h_i of support L_i on Z/NZ, autocorrelation phi_i(x) = max(0, L_i - ||x||_N)
            # (unnormalized: sum_x phi_i(x) = L_i^2, hat{phi}_i(m) = sum_{|d|<L_i} (L_i-|d|) zeta_N^{d*m} >= 0)
            weights = []
            for L_i in Ls:
                w_i = []
                for m in range(N):
                    poly = [0] * n
                    for d in range(1 - L_i, L_i):
                        idx = (d * m) % N
                        val = L_i - abs(d)
                        if idx < n:
                            poly[idx] += val
                        else:
                            poly[idx - n] -= val
                    w_i.append(poly)
                weights.append(w_i)
            # Time-domain sum for shift alpha=0 (target center n = N/2) and center 0:
            time_half = sum(
                prod(max(0, Ls[i] - min((t * V[i] - n) % N, (n - t * V[i]) % N)) for i in range(k))
                for t in range(N)
            )
            time_zero = sum(
                prod(max(0, Ls[i] - min((t * V[i]) % N, (-t * V[i]) % N)) for i in range(k))
                for t in range(N)
            )
            # Direct dual-lattice sum grouped by affine residue r = sum(m) mod N and by m_E:
            O_idx = [i for i in range(k) if V[i] % 2 == 1]
            E_idx = [i for i in range(k) if V[i] % 2 == 0]
            W_r = [[0] * n for _ in range(N)]
            P_O = [[0] * n for _ in range(N)]
            def add_zeta(poly, exp, coeff):
                idx = exp % N
                if idx < n:
                    poly[idx] += coeff
                else:
                    poly[idx - n] -= coeff

            # Compute P_O(s) for all s mod N directly from odd coordinates:
            for m_O in product(range(N), repeat=len(O_idx)):
                s = sum(m_O[j] * V[O_idx[j]] for j in range(len(O_idx))) % N
                p = [1] + [0] * (n - 1)
                for j, mj in enumerate(m_O):
                    p = mul_cyc(p, weights[O_idx[j]][mj])
                for idx_c in range(n):
                    P_O[s][idx_c] += p[idx_c]
            # Cross-check P_O(s) identically in Z[zeta_N] against time-domain DFT of Phi_O(u) >= 0:
            scale_O = N ** (len(O_idx) - 1) if len(O_idx) >= 1 else 1
            for s in range(N):
                time_PO_s = [0] * n
                for u in range(N):
                    phi_O_u = prod(
                        max(0, Ls[i] - min((u * V[i]) % N, (-u * V[i]) % N))
                        for i in O_idx
                    )
                    check(phi_O_u >= 0, "Phi_O >= 0")
                    add_zeta(time_PO_s, -s * u, scale_O * phi_O_u)
                check(P_O[s] == time_PO_s, ("exact Z[zeta_N] P_O(s) identity", V, s))
            check(all(c == 0 for c in P_O[0][1:]) and P_O[0][0] > 0, "P_O(0) > 0")
            # Check odd-sector factorization sum_{m_E} (-1)^{sum m_E} w_E(m_E) P_O(-m_E . v_E):
            fac_half = [0] * n
            fac_zero = [0] * n
            for m_E in product(range(N), repeat=len(E_idx)):
                s = (-sum(m_E[j] * V[E_idx[j]] for j in range(len(E_idx)))) % N
                p = [1] + [0] * (n - 1)
                for j, mj in enumerate(m_E):
                    p = mul_cyc(p, weights[E_idx[j]][mj])
                term = mul_cyc(p, P_O[s])
                sgn = -1 if sum(m_E) % 2 == 1 else 1
                for idx_c in range(n):
                    fac_zero[idx_c] += term[idx_c]
                    fac_half[idx_c] += sgn * term[idx_c]
            check(all(c == 0 for c in fac_half[1:]) and all(c == 0 for c in fac_zero[1:]), "factorization rational")
            scale_N = N ** (k - 1)
            check(fac_half[0] == scale_N * time_half and fac_zero[0] == scale_N * time_zero,
                  ("Parseval 2-adic factorization", V))
            # Full affine-coset sum W_r in Z[zeta_N]:
            for m in product(range(N), repeat=k):
                if sum(m[i] * V[i] for i in range(k)) % N != 0:
                    continue
                # Verify 2-adic selection rule sum_{i in O} m_i == 0 mod 2
                check(sum(m[i] for i in O_idx) % 2 == 0, ("cyclic 2-adic parity", V, m))
                r = sum(m) % N
                p = [1] + [0] * (n - 1)
                for i in range(k):
                    p = mul_cyc(p, weights[i][m[i]])
                for idx_c in range(n):
                    W_r[r][idx_c] += p[idx_c]
            # Cross-check W_r identically in Z[zeta_N] against time-domain DFT of F_h(theta) >= 0:
            F_theta = [
                sum(
                    prod(max(0, Ls[i] - min((t * V[i] + th) % N, (-t * V[i] - th) % N)) for i in range(k))
                    for t in range(N)
                )
                for th in range(N)
            ]
            check(all(val >= 0 for val in F_theta), "F_h(theta) >= 0")
            scale_W = N ** (k - 2)
            for r in range(N):
                time_Wr = [0] * n
                for th in range(N):
                    add_zeta(time_Wr, -r * th, scale_W * F_theta[th])
                check(W_r[r] == time_Wr, ("exact Z[zeta_N] W_r identity", V, r))
            check(all(c == 0 for c in W_r[0][1:]) and all(c == 0 for c in W_r[n][1:]), "W_0 and W_{N/2} rational")
            check(0 <= W_r[n][0] <= W_r[0][0], "0 <= W_{N/2} <= W_0")
            alt_sum = [sum((-1 if r % 2 == 1 else 1) * W_r[r][c_i] for r in range(N)) for c_i in range(n)]
            tot_sum = [sum(W_r[r][c_i] for r in range(N)) for c_i in range(n)]
            check(all(c == 0 for c in alt_sum[1:]) and all(c == 0 for c in tot_sum[1:]), "sums rational")
            check(alt_sum[0] == scale_N * time_half and tot_sum[0] == scale_N * time_zero, ("affine-coset Parseval", V))
            checks += 1
    return checks


# ---------- Section 3: Continuous Bochner benchmarks (EX_W31A_HALF, tight, Paper 3) ----------

def verify_continuous_bochner_benchmarks():
    half_k6 = [
        ([1, 2, 3, 4, 6, 9], {2, 3, 4, 6}),
        ([1, 2, 3, 4, 7, 9], {2, 3, 4}),
        ([1, 2, 3, 4, 8, 12], {2, 3, 4, 8}),
        ([1, 3, 4, 5, 6, 9], {3, 4, 5, 6}),
        ([2, 3, 4, 5, 6, 9], {4, 6, 9}),
    ]
    half_k8 = [
        ([1, 3, 4, 5, 6, 7, 9, 11], {3, 4, 5, 6, 7}),
        ([1, 2, 3, 4, 6, 8, 10, 15], {2, 3, 4, 6, 8, 10}),
        ([1, 2, 3, 4, 8, 11, 12, 16], {2, 3, 4, 8, 16}),
    ]
    half_count = 0
    for V, B in half_k6 + half_k8:
        k = len(V)
        delta = Fraction(1, k + 1)
        rmax = Fraction(1, 2) - delta
        alpha_B = [Fraction(1, 2) if v in B else Fraction(0) for v in V]
        # Twin gauge B triangle O
        O_set = {v for v in V if v % 2 == 1}
        B_twin = B ^ O_set
        alpha_twin = [Fraction(1, 2) if v in B_twin else Fraction(0) for v in V]
        # Isotropic tents
        d0_iso = delta_tent(V, [rmax] * k)
        dB_iso = delta_tent(V, [rmax] * k, alpha_B)
        dT_iso = delta_tent(V, [rmax] * k, alpha_twin)
        dz_iso = delta_tent(V, [rmax] * k, [Fraction(1, 2)] * k)
        Ew = (dz_iso + d0_iso) / 2
        Ow = (dz_iso - d0_iso) / 2
        check(d0_iso > 0 and dB_iso == 0 and dT_iso == 0 and Ew > Ow, ("iso separation", V))
        # Anisotropic 2-adic windows: tent on odd speeds, two-bump on even speeds (support rmax)
        kn_aniso = [
            tent_knots(rmax) if v % 2 == 1 else twobump_knots(rmax * Fraction(2, 3), rmax * Fraction(1, 3))
            for v in V
        ]
        d0_an = delta_pw_linear(V, kn_aniso)
        dB_an = delta_pw_linear(V, kn_aniso, alpha_B)
        check(d0_an > 0 and dB_an == 0, ("anisotropic 2-adic separation", V))
        half_count += 1
    # Exact pin for EX_W31A_HALF_K6 #1 {1,2,3,4,6,9}
    d0_pin = delta_tent([1, 2, 3, 4, 6, 9], [Fraction(5, 14)] * 6)
    check(d0_pin == Fraction(853979766304, 4805419921875), "EX_W31A_HALF_K6 #1 exact Delta_h")

    # Tight sets: exact 0 at tight endpoint, strictly >0 at subcritical delta = 1/(k+1) - 1/(10*(k+1))
    tight_sets = [
        ([1, 2], True),
        ([1, 2, 3], True),
        ([1, 2, 3, 4], True),
        ([1, 2, 3, 4, 5], True),
        ([1, 2, 3, 4, 5, 6], True),
        ([1, 3, 4, 7], True),
        ([2, 3, 4, 6], False),  # EX_TWOGRID_ZERO has L = 1/4 > 1/5
    ]
    tight_count = 0
    for V, is_tight in tight_sets:
        k = len(V)
        delta = Fraction(1, k + 1)
        rmax = Fraction(1, 2) - delta
        d_crit = delta_tent(V, [rmax] * k)
        if is_tight:
            check(d_crit == 0, ("tight exact zero", V))
            delta_sub = delta - Fraction(1, 10 * (k + 1))
            r_sub = Fraction(1, 2) - delta_sub
            check(delta_tent(V, [r_sub] * k) > 0, ("subcritical positive", V))
        else:
            check(d_crit > 0, ("TWOGRID positive at 1/5", V))
            # Check exact tight endpoint L=1/4
            check(delta_tent(V, [Fraction(1, 4)] * k) == 0, ("TWOGRID tight at 1/4", V))
        tight_count += 1

    # Paper 3 late-arrival champions for k = 4..12 with exact rational witness times
    p3_champions = [
        ("P3_k4", [22, 49, 73, 199], Fraction(1, 4), True),
        ("P3_k5", [38, 90, 111, 146, 191], Fraction(1, 4), True),
        ("P3_k6_n1", [3509, 8581, 11311, 14521, 19141, 21055], Fraction(1, 2), False),
        ("P3_k6_n2", [7018, 17161, 22621, 29041, 38281, 42109], Fraction(1, 4), False),
        ("P3_k7_n1", [297, 700, 932, 1245, 1552, 1721, 2211], Fraction(1, 6), False),
        ("P3_k8", [5000, 6308, 17164, 22899, 28603, 31513, 37144, 40001], Fraction(1, 6), False),
        ("P3_k9", [2000, 4596, 5642, 6479, 8056, 10239, 12308, 15043, 18006], Fraction(3, 22), False),
        ("P3_k10", [10000, 16498, 26651, 37606, 44104, 57295, 61948, 71070, 84070, 100269], Fraction(1, 19), False),
        ("P3_k11", [10000, 26925, 32128, 43240, 50070, 60320, 70209, 76685, 90235, 102923, 111548], Fraction(1, 37), False),
        ("P3_k12", [10000, 36003, 44184, 50556, 56903, 62185, 69308, 79032, 91042, 97546, 108360, 120009], Fraction(29, 59), False),
    ]
    p3_count = 0
    for name, V, t_wit, do_full in p3_champions:
        k = len(V)
        check(gcd(*V) == 1, (name, "primitive"))
        delta = Fraction(1, k + 1)
        rmax = Fraction(1, 2) - delta
        clr = min(dist_T(t_wit * v) for v in V)
        check(clr > delta, (name, "witness clearance > 1/(k+1)", clr, delta))
        # Exact anisotropic 2-adic radii: odd uses rmax, even uses midpoint between 1/2-clr and rmax
        # (strictly smaller than rmax when even speeds exist, still strictly containing the witness!)
        r_even = (rmax + (Fraction(1, 2) - clr)) / 2
        radii_2a = [rmax if v % 2 == 1 else r_even for v in V]
        check(all(Fraction(0) < r <= rmax for r in radii_2a), (name, "valid anisotropic radii"))
        w_half = Fraction(1, 4 * max(V))
        lo = max(Fraction(0), t_wit - w_half)
        hi = min(Fraction(1), t_wit + w_half)
        d_iso_loc = delta_tent(V, [rmax] * k, None, lo, hi)
        d_2a_loc = delta_tent(V, radii_2a, None, lo, hi)
        check(d_iso_loc > 0 and d_2a_loc > 0, (name, "certified positive Bochner lower bound"))
        if do_full:
            d_iso_full = delta_tent(V, [rmax] * k)
            d_2a_full = delta_tent(V, radii_2a)
            check(d_iso_full >= d_iso_loc > 0 and d_2a_full >= d_2a_loc > 0, (name, "full >= local"))
        p3_count += 1
    return half_count, tight_count, p3_count


# ---------- Section 4: 2-Adic regime collapses & sharpness ----------

def verify_2adic_regime_collapses():
    # (a) Top 2-adic stratum anisotropic Bochner limit convergence
    V_str = [1, 3, 4, 12, 20, 28, 36]  # V_R = {4,12,20,28,36}, g_R=4, rest={1,3}, R=2
    R = max(v2(v) for v in V_str)
    VR_idx = [i for i, v in enumerate(V_str) if v2(v) == R]
    rest_idx = [i for i, v in enumerate(V_str) if v2(v) < R]
    gR = gcd(*(V_str[i] for i in VR_idx))
    check(R == 2 and gR == 4 and len(VR_idx) == 5, "stratum test set")
    delta = Fraction(1, 10)  # < 1/(4*2) = 1/8
    r_rest = Fraction(1, 2) - delta
    # Exact discrete limit (1/gR) sum_{j=0}^{gR-1} prod_{i notin VR} phi_i(v_i*(2j+1)/(2gR) - 1/2)
    disc_lim = Fraction(0)
    for j in range(gR):
        tj = Fraction(2 * j + 1, 2 * gR)
        term = Fraction(1)
        for i in rest_idx:
            term *= tent_eval(V_str[i] * tj - Fraction(1, 2), r_rest)
        disc_lim += term
    disc_lim = disc_lim * Fraction(1, gR)
    check(disc_lim > 0, "positive stratum limit")
    # Compare normalized anisotropic Bochner integral as eps shrinks: 1/200, 1/800
    prev_err = None
    for eps in (Fraction(1, 200), Fraction(1, 800)):
        radii = [eps if i in VR_idx else r_rest for i in range(len(V_str))]
        num = delta_tent(V_str, radii)
        # Normalization g_R * Z_eps = int_0^1 prod_{i in VR} phi_eps(v_i t - 1/2) dt
        den = delta_tent([V_str[i] for i in VR_idx], [eps] * len(VR_idx))
        ratio = num / den
        err = abs(ratio - disc_lim)
        if prev_err is not None:
            check(err < prev_err, ("stratum convergence", err, prev_err))
        prev_err = err
    check(prev_err < Fraction(1, 100), "stratum limit close")

    # Exact failure fraction p_i(delta) = 2 floor(q_i delta + 1/2) / q_i and 4M/(2M-1) bound
    for q in (2, 4, 6, 8, 12, 16, 20, 24):
        for num_d, den_d in ((1, 5), (1, 7), (1, 9), (1, 12), (1, 17), (1, 25)):
            d = Fraction(num_d, den_d)
            bad = sum(1 for s in range(q) if dist_T(Fraction(2 * s + 1, 2 * q)) <= d)
            x = q * d + Fraction(1, 2)
            formula = 2 * (x.numerator // x.denominator)
            check(bad == formula, ("bad odd count", q, d, bad, formula))
            p_i = Fraction(bad, q)
            check(p_i <= 4 * d, ("universal 4*delta bound", q, d))
            for M in (1, 2, 3, 4):
                if q * d >= Fraction(2 * M - 1, 2):
                    check(p_i <= Fraction(4 * M, 2 * M - 1) * d, ("gap bound", q, d, M))

    # Sharpness witness EX_W66C_STRATUM_SHARP: V_{b,k} for b=0,1,2,3
    for b in range(4):
        m = 1 << b
        V_low = [2 * j + 1 for j in range(m)]
        V_top = [2 * m * (2 * j + 1) for j in range(3 * m)]
        g_top = gcd(*V_top)
        check(g_top == 2 * m, ("EX_W66C_STRATUM_SHARP g_R", b))
        for j in range(g_top):
            tj = Fraction(2 * j + 1, 2 * g_top)
            for v in V_top:
                check(dist_T(v * tj) == Fraction(1, 2), ("top stratum at 1/2", b, j))
            clr = min(dist_T(v * tj) for v in V_low)
            check(clr == Fraction(1, 4 * m), ("sharp 1/(4m) ceiling on mu_R", b, j, clr))

    # (b) Nair integral bound lcm(1,...,r) >= 2^{r-1} for r = 1..50
    L_cur = 1
    for r in range(1, 51):
        L_cur = lcm(L_cur, r)
        check(L_cur >= (1 << (r - 1)), ("Nair lcm bound", r))
        if r % 2 == 1:
            n = (r - 1) // 2
            I_n = sum(Fraction((-1) ** j * comb(n, j), n + j + 1) for j in range(n + 1))
            val = L_cur * I_n
            check(val.denominator == 1 and val >= 1 and I_n <= Fraction(1, 4 ** n), ("Nair odd", r))
        else:
            n = r // 2
            J_n = sum(Fraction((-1) ** j * comb(n, j), n + j) for j in range(n + 1))
            val = L_cur * J_n
            check(val.denominator == 1 and val >= 1 and J_n <= Fraction(1, 2 * 4 ** (n - 1)), ("Nair even", r))

    # Even-divisor threshold m_*(E) exact checks and E={8} half-shift separation
    def m_star(E):
        m = 2
        while any(v % m == 0 for v in E):
            m += 2
        return m

    for E, exp_m in (([4], 6), ([6], 4), ([8], 6), ([4, 6], 8), ([12], 8)):
        ms = m_star(E)
        check(ms == exp_m, ("m_*(E)", E, ms))
        # Verify t=1/ms clears all odd v < 200 and all v in E
        t_s = Fraction(1, ms)
        check(all(dist_T(v * t_s) >= Fraction(1, ms) for v in list(range(1, 200, 2)) + E), ("m_* witness", E))
        # Verify lcm bound: ms <= 4 + 2*(lcm(v/2).bit_length() - 1)
        L_half = lcm(*(v // 2 for v in E))
        check(ms <= 4 + 2 * (L_half.bit_length() - 1), ("m_* log2 lcm bound", E))
    # Exact zero-phase check at N=12 (implies L(V_N({8})) = 1/6 for all N >= 12 by monotonicity)
    V_12 = list(range(1, 2 * 12, 2)) + [8]
    L0_12, _ = exact_L_shifted(V_12)
    check(L0_12 == Fraction(1, 6), ("E={8} alpha=0 exact 1/6 at N=12", L0_12))
    # Also cross-check unsorted-input invariance of exact_L_shifted on a general shift
    L_unsorted, _ = exact_L_shifted([5, 1, 4, 2, 3], [Fraction(x, 94) for x in (72, 0, 47, 46, 38)])
    check(L_unsorted == Fraction(15, 94), ("exact_L_shifted unsorted invariance", L_unsorted))
    # Exact half-shift separation on E={8}: alpha=0 gives 1/6, B={v in O: v=3 mod 4} drops to 13/136 -> 1/12
    for N, exp_LB in ((16, Fraction(2, 13)), (24, Fraction(6, 55)), (32, Fraction(13, 136))):
        V_N = list(range(1, 2 * N, 2)) + [8]
        B_N = [Fraction(1, 2) if (v % 2 == 1 and v % 4 == 3) else Fraction(0) for v in V_N]
        L0, _ = exact_L_shifted(V_N)
        LB, _ = exact_L_shifted(V_N, B_N)
        check(L0 == Fraction(1, 6), ("E={8} alpha=0 exact 1/6", N, L0))
        check(LB == exp_LB and LB < Fraction(1, 6), ("E={8} half-shift drop", N, LB))
        # Confirm t=1/12 always gives >= 1/12 under B_N
        check(min(dist_T(v * Fraction(1, 12) + a) for v, a in zip(V_N, B_N)) >= Fraction(1, 12), "1/12 floor")

    # (c) Difference-gcd collapse D(V) >= 3 odd
    for V, exp_D in (([1, 4, 7, 10], 3), ([2, 5, 8, 11], 3), ([1, 6, 11, 16], 5)):
        D_V = gcd(*(V[j] - V[i] for i in range(len(V)) for j in range(i + 1, len(V))))
        check(D_V == exp_D, ("D(V)", V, D_V))
        L_val, _ = exact_L_shifted(V)
        floor_D = Fraction(D_V - 1, 2 * D_V)
        check(L_val >= floor_D, ("D(V) collapse", V, L_val, floor_D))
        # Verify Bochner strict positivity at delta < floor_D
        delta_s = floor_D - Fraction(1, 20)
        check(delta_tent(V, [Fraction(1, 2) - delta_s] * len(V)) > 0, ("D(V) Bochner positive", V))

    # (d) Even-projected odd girth bound L(V) > 1/2 - |E|/(2 g_{E,1}(V)) when g_O > 1
    for V, g_O in (([3, 9, 15, 2], 3), ([5, 15, 25, 2], 5), ([5, 15, 25, 4, 6], 5)):
        O = [v for v in V if v % 2 == 1]
        E = [v for v in V if v % 2 == 0]
        check(gcd(*O) == g_O and gcd(*V) == 1, ("g_O setup", V))
        # Compute exact g_{E,1}(V) = min { ||m_E||_1 : sum m_E v_E == 0 mod g_O, sum m_E odd }
        best_gE1 = None
        for r_box in range(1, g_O + 2):
            for mE in product(range(-r_box, r_box + 1), repeat=len(E)):
                if sum(mE) % 2 == 0:
                    continue
                if sum(a * b for a, b in zip(mE, E)) % g_O == 0:
                    l1 = sum(abs(a) for a in mE)
                    if best_gE1 is None or l1 < best_gE1:
                        best_gE1 = l1
            if best_gE1 is not None and best_gE1 <= r_box:
                break
        check(best_gE1 is not None, ("found g_{E,1}", V))
        L_val, _ = exact_L_shifted(V)
        lb_gE = Fraction(1, 2) - Fraction(len(E), 2 * best_gE1)
        check(L_val > lb_gE, ("even-projected odd girth bound", V, L_val, lb_gE, best_gE1))
    return True


# ---------- Section 5: Coset-transport & affine-core barriers ----------

def int_theta_at_t(V, radii, t: Fraction) -> Fraction:
    """Exact int_0^1 prod_i phi_i(v_i*t + theta) dtheta for fixed Fraction t."""
    k = len(V)
    active = [(Fraction(0), Fraction(1))]
    for i in range(k):
        c = (-V[i] * t) % 1
        r = radii[i]
        lo = c - r
        hi = c + r
        good_i = []
        if lo < 0:
            good_i.append((Fraction(0), hi))
            good_i.append((lo + 1, Fraction(1)))
        elif hi > 1:
            good_i.append((Fraction(0), hi - 1))
            good_i.append((lo, Fraction(1)))
        else:
            good_i.append((lo, hi))
        good_i.sort()
        new_act = []
        for A, B in active:
            for il, ir in good_i:
                l_pt = A if A > il else il
                u_pt = B if B < ir else ir
                if l_pt < u_pt:
                    new_act.append((l_pt, u_pt))
        active = new_act
        if not active:
            return Fraction(0)
    ans = Fraction(0)
    for seg_lo, seg_hi in active:
        cuts = {seg_lo, seg_hi}
        for i in range(k):
            c = (-V[i] * t) % 1
            if seg_lo < c < seg_hi:
                cuts.add(c)
        sorted_cuts = sorted(cuts)
        for l_pt, r_pt in zip(sorted_cuts, sorted_cuts[1:]):
            vl = [tent_eval(V[i] * t + l_pt, radii[i]) for i in range(k)]
            vr = [tent_eval(V[i] * t + r_pt, radii[i]) for i in range(k)]
            ans += integrate_affine_product(vl, vr, r_pt - l_pt)
    return ans


def lagrange_int_weights(deg):
    nodes = [Fraction(j, deg) for j in range(deg + 1)]
    weights = []
    for j in range(deg + 1):
        poly = [Fraction(1)]
        for m in range(deg + 1):
            if m == j:
                continue
            den = nodes[j] - nodes[m]
            inv_den = Fraction(1, den)
            nxt = [Fraction(0)] * (len(poly) + 1)
            for idx, c in enumerate(poly):
                nxt[idx] += c * (-nodes[m]) * inv_den
                nxt[idx + 1] += c * inv_den
            poly = nxt
        w = Fraction(0)
        for idx, c in enumerate(poly):
            w += Fraction(c, idx + 1)
        weights.append(w)
    return nodes, weights


def exact_W0_tent(V, radii, deg=None) -> Fraction:
    """Exact rational affine-core mass W_0(h) = int_0^1 int_0^1 prod_i phi_i(v_i*t + theta) dtheta dt."""
    k = len(V)
    if deg is None:
        deg = k + 1
    t_cuts = {Fraction(0), Fraction(1)}
    for i in range(k):
        for j in range(i + 1, k):
            dv = abs(V[j] - V[i])
            si_list = (-radii[i], Fraction(0), radii[i])
            sj_list = (-radii[j], Fraction(0), radii[j])
            diffs = {sj - si for si in si_list for sj in sj_list}
            for diff in diffs:
                for n in range(-2, dv + 3):
                    t = (Fraction(n) + diff) / dv
                    if 0 < t < 1:
                        t_cuts.add(t)
    sorted_t = sorted(t_cuts)
    nodes, weights = lagrange_int_weights(deg)
    total = Fraction(0)
    for a, b in zip(sorted_t, sorted_t[1:]):
        seg_val = Fraction(0)
        for u, w in zip(nodes, weights):
            seg_val += w * int_theta_at_t(V, radii, a + u * (b - a))
        total += (b - a) * seg_val
    return total


def verify_coset_transport_barriers():
    # (a) Exact W_0(h) < O_w(h) on [2], [3], [4], {1,3,4,7}, and non-tight {1,2,3,4,6,9}
    expected_W0 = [
        ([1, 2], Fraction(1), Fraction(5, 4), True),
        ([1, 2, 3], Fraction(23, 15), Fraction(152, 81), True),
        ([1, 2, 3, 4], Fraction(6917605, 3188646), Fraction(14525, 5184), True),
        ([1, 3, 4, 7], Fraction(1827815, 1417176), Fraction(58969075, 31505922), True),
        ([1, 2, 3, 4, 6, 9], Fraction(1347390583233985831, 465117187500000000),
         Fraction(74271007914654341, 13839609375000000), False),
    ]
    for V, exp_w0, exp_ow, cross_deg in expected_W0:
        k = len(V)
        r = Fraction(1, 2) - Fraction(1, k + 1)
        radii = [r] * k
        w0 = exact_W0_tent(V, radii, deg=k + 1)
        check(w0 == exp_w0, ("exact W_0", V, w0, exp_w0))
        if cross_deg:
            # Cross-check exactness by raising quadrature degree to k+2
            w0_hi = exact_W0_tent(V, radii, deg=k + 2)
            check(w0 == w0_hi, ("W_0 degree exactness", V))
        d0 = delta_tent(V, radii)
        dz = delta_tent(V, radii, [Fraction(1, 2)] * k)
        ow = (dz - d0) / 2
        check(ow == exp_ow and w0 < ow, ("W_0 < O_w", V, w0, ow))

    # (b) Exact rational sinc-bound inequalities used in Step 14
    # pi in (3, 22/7): t_1 = 2*pi*rho <= 44/35 < 3/2 for rho <= 1/5
    check(Fraction(44, 35) < Fraction(3, 2), "t_1 upper")
    c_taylor = Fraction(1, 6) - Fraction(9, 4) / 120
    check(c_taylor == Fraction(71, 480) and c_taylor > Fraction(1, 7), "Taylor coeff")
    check(36 * c_taylor > 5, "36 * 71/480 > 5")
    check(Fraction(2, 3) < Fraction(4, 5), "2/pi < 2/3 < 4/5 = 1 - 5*(1/5)^2")

    # (b) Shift-invariant coset-transport impossibility on [5], [6], and non-tight {1,3,4,5,6,9}
    kill_cases = [
        ("[5]@1/6-1/600", [1, 2, 3, 4, 5], [Fraction(x, 94) for x in (0, 46, 38, 47, 72)],
         Fraction(1, 6) - Fraction(1, 600), Fraction(15, 94), Fraction(156, 10)),
        ("[6]@1/7-1/700", [1, 2, 3, 4, 5, 6], [Fraction(x, 67) for x in (0, 39, 37, 51, 62, 54)],
         Fraction(1, 7) - Fraction(1, 700), Fraction(9, 67), Fraction(134, 10)),
        ("HALF_K6_4@1/7", [1, 3, 4, 5, 6, 9],
         [Fraction(1, 2) if v in {3, 4, 5, 6} else Fraction(0) for v in (1, 3, 4, 5, 6, 9)],
         Fraction(1, 7), Fraction(3, 22), Fraction(195, 100)),
    ]
    for name, V, x0, delta, exp_Lx, min_ratio in kill_cases:
        k = len(V)
        Lx, _ = exact_L_shifted(V, x0)
        check(Lx == exp_Lx and Lx < delta, (name, "exact L(V; x0)", Lx, exp_Lx))
        rho = delta - Lx
        check(Fraction(0) < rho <= Fraction(1, 5), (name, "rho range"))
        rad_k = Fraction(1, 2) - delta
        check(rho < rad_k, (name, "rho < r"))
        D0 = delta_tent(V, [rad_k] * k)
        Dx = delta_tent(V, [rad_k] * k, x0)
        check(D0 > 0 and Dx == 0, (name, "D0 > 0 and D(x0) == 0"))
        G_shrunk = delta_tent(V, [rad_k - rho] * k, [xi + Fraction(1, 2) for xi in x0])
        shrink_ratio = Fraction(rad_k - rho, rad_k)
        lb = Fraction(5, 2) * rho * rho * (shrink_ratio ** (2 * k)) * G_shrunk
        check(lb > D0 and lb / D0 > min_ratio, (name, "exact transport kill", lb, D0))

    # (c) Boxcar zero obstruction on {1, 2} at r = 1/4: E_w = 1 (all nonzero even weights vanish), O_w = 2/3, Delta_h = 1/3
    d0_12 = delta_tent([1, 2], [Fraction(1, 4), Fraction(1, 4)])
    dz_12 = delta_tent([1, 2], [Fraction(1, 4), Fraction(1, 4)], [Fraction(1, 2), Fraction(1, 2)])
    Ew_12 = (dz_12 + d0_12) / 2
    Ow_12 = (dz_12 - d0_12) / 2
    check(Ew_12 == Fraction(1) and Ow_12 == Fraction(2, 3) and d0_12 == Fraction(1, 3),
          ("r=1/4 {1,2} exact zero obstruction", Ew_12, Ow_12, d0_12))
    return True


def main():
    n_alg = verify_exact_sequence_and_character_uniqueness()
    n_cyc = verify_cyclic_parseval_and_factorization()
    n_half, n_tight, n_p3 = verify_continuous_bochner_benchmarks()
    verify_2adic_regime_collapses()
    verify_coset_transport_barriers()
    print(
        f"Wave 66C EXACT VERIFICATION PASSED: "
        f"alg={n_alg} sets, cyclic_parseval={n_cyc} groups, "
        f"half_sep={n_half} (EX_W31A_HALF_K6/K8), tight={n_tight}, "
        f"paper3_k4_to_k12={n_p3}, 2adic_collapses+sharpness=OK, "
        f"coset_transport_barriers=OK."
    )


if __name__ == "__main__":
    main()
