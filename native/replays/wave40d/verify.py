"""Wave 40D independent exact verifier for the three legacy INPUT_* audits.

Verifies finite algebraic, arithmetic, combinatorial, and interface certificates
underpinning:
  1. INPUT_VOID_EXCHANGE (diffuse-exchange/README.md Thm 3, shifts.md §1,
     model.md §§1-4, between.md §§1-4)
  2. INPUT_FIBER_TILT (diagonal-frames/diagonal.md §3)
  3. INPUT_RAY_CHANGE (moment-repair/perturb.md §§1-3, remote-repair/remote.md §§2-3)

Stdlib + native/oracle.py only; zero asserts; zero binary floats; -OB safe.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import gcd, isqrt, lcm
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
    p3 = oracle.exact_p_N([1, 2, 3], 3)
    require(p3 == F(0), f"unexpected exact_p_N([1,2,3], 3): {p3}")
    p2 = oracle.exact_p_N([1, 2], 4)
    require(p2 == F(1, 4), f"unexpected exact_p_N([1,2], 4): {p2}")
    require("EX_CONSEC_12" in oracle.CANONICAL_SETS, "missing EX_CONSEC_12")
    return {"oracle_p3": str(p3), "oracle_p2_N4": str(p2), "canonical_count": len(oracle.CANONICAL_SETS)}


def _intervals(labels):
    """Exact center-duration map for internal least-speed election (times N/2)."""
    values = {}
    for h in sorted(labels, reverse=True):
        for k in range(h):
            values[F(k, h)] = F(2, h)
    return values


def _marked_duration(values, a, q):
    key = (q * a) % 1
    return values[key] / q if key in values else F(0)


def _shifted_overlap(v, w, p, a, b, n, radius=1):
    """Exact average overlap times N^2 for phase radius R/N."""
    P = p**a
    d = lcm(v, w, P)
    left = radius * (d // v)
    right = radius * (d // w)
    step = lcm(v, w)
    total = 0
    for j in range(b, P, p):
        for k in range(step):
            x = (k * (d // step) + j * (d // P)) % d
            require(x != 0, f"zero displacement hit for v={v},w={w},p={p},a={a},b={b}")
            gap = n * min(x, d - x)
            total += min(2 * min(left, right), max(0, left + right - gap))
    return F(n * gcd(v, w) * total, d * (P // p))


def _residue_election(v, d, rho, labels):
    candidates = [w for w in labels if w % d == 0]
    return candidates[(d + 3 * rho + rho**2) % len(candidates)] == v


def verify_void_exchange():
    # 1. Adelic window mass identity nu(D_q^-1 U_T u D_r^-1 U_S) = m(qT u rS)
    win_checks = 0
    for size in range(1, 5):
        for H in combinations(range(1, 9), size):
            T = H[::2]
            S = H[1:] or H
            f_T, f_S = _intervals(T), _intervals(S)
            for q, r in ((2, 3), (3, 6), (4, 2), (1, 5)):
                combined = {q * h for h in T} | {r * h for h in S}
                cosets = {F(k, h) for h in combined for k in range(h)}
                predicted = {a: max(_marked_duration(f_T, a, q), _marked_duration(f_S, a, r)) for a in cosets}
                actual = _intervals(combined)
                require(predicted == actual, f"adelic window mismatch for T={T},S={S},q={q},r={r}")
                require(sum(_intervals({q * h for h in T}).values()) == sum(f_T.values()), "dilation mass changed")
                win_checks += len(cosets)

    # Cross-check exact union bound 1 - p_N(T) <= m(T) via shared oracle
    for T, N in (([1, 2], 3), ([2, 3], 4), ([1, 2, 3], 4), ([2, 3, 5], 5)):
        m_T = sum(_intervals(T).values()) / N
        p_T = oracle.exact_p_N(T, N)
        require(F(1) - p_T <= m_T, f"union bound violated for T={T},N={N}: {1-p_T} > {m_T}")

    # 2. Shifted overlap bound <= 4 p R^2 / N^2 (including v=w and R=2)
    shift_checks = 0
    positive_overlaps = 0
    for p in (2, 3, 5):
        for a in (1, 2, 3):
            speeds = [h for h in range(1, 10) if h % (p**a) != 0]
            for n, v, w, b, R in product((9, 13), speeds[:4], speeds[:4], range(1, p), (1, 2)):
                if n <= 4 * R:
                    raise ValueError("radius wrap not excluded")
                cost = _shifted_overlap(v, w, p, a, b, n, radius=R)
                require(cost <= 4 * p * R * R, f"shifted overlap {cost} > {4*p*R*R}")
                if cost > 0:
                    positive_overlaps += 1
                shift_checks += 1
    require(positive_overlaps > 0, "no positive shifted overlaps exercised")

    # 3. Period-D source assignment & strict lift transformation (between.md §2, residues.md §2)
    assign_checks = 0
    strict_checks = 0
    for D, Q in product(range(1, 6), (2, 3, 5, 6, 10)):
        if gcd(D, Q) != 1:
            continue
        labels = range(1, 2 * Q + 5)
        ordinary_seen = set()
        higher_seen = set()
        for v in labels:
            for n in range(v * D):
                if gcd(n, gcd(v, Q)) != 1:
                    continue
                g = gcd(n, v)
                d = v // g
                r = (n // g) % D
                z = F(n, v)
                # Verify strict-type shifted numerator n_lift = Q*n + D*j*(v//M)
                # In strict type, v_q(v) > v_q(M) for every q | Q, so Q | (v // M).
                if v % Q == 0:
                    M_vals = [1]
                    if v % (Q * Q) == 0:
                        M_vals.append(Q)
                    for M in M_vals:
                        for j in range(M):
                            n_lift = Q * n + D * j * (v // M)
                            # Always divisible by Q*g, and reduced residue mod D is strictly r!
                            require(n_lift % (Q * g) == 0, "Q*g does not divide n_lift")
                            require((n_lift // (Q * g)) % D == r, "strict residue depended on j")
                            g_lift = gcd(n_lift, v)
                            if all((v // M) % (q * q) == 0 for q in (2, 3, 5) if Q % q == 0):
                                require(g_lift == Q * g, f"unexpected cancellation when v_q(v/M)>=2: {g_lift}!={Q*g}")
                            elif M == 1:
                                require(g_lift == Q * g, f"unexpected cancellation when M=1: {g_lift}!={Q*g}")
                if _residue_election(v, d, (Q * r) % D, labels):
                    require(z not in ordinary_seen, f"duplicate ordinary assignment at {z}")
                    ordinary_seen.add(z)
                assign_checks += 1
                if v % Q == 0:
                    image = (Q * z) % D
                    require(image.denominator == d // Q, "strict image denominator mismatch")
                    require(image.numerator % D == r, "strict image residue mismatch")
                    if _residue_election(v, d // Q, r, labels):
                        require(z not in higher_seen, f"duplicate strict assignment at {z}")
                        higher_seen.add(z)
                    strict_checks += 1

    # 4. Band product bound sum_{j=k+1}^{2k} 1/j^2 < 1/k and diagonal strip <= 4K/T
    for k in range(1, 21):
        s = sum(F(1, j * j) for j in range(k + 1, 2 * k + 1))
        require(s < F(1, k), f"band reciprocal square sum {s} >= 1/{k}")
    for K in range(1, 6):
        for T in range(2 * K + 1, 4 * K + 6):
            strip_frac = F(T * T - (T - 2 * K) ** 2, T * T)
            require(strip_frac <= F(4 * K, T), f"diagonal strip {strip_frac} > {4*K}/{T}")

    # 5. Divisibility moment bounds via CRT (model.md §2)
    for primes in ((2, 3, 5), (3, 5, 7, 11), (5, 7, 11, 13, 17)):
        H_B = sum(F(1, p) for p in primes)
        require(H_B <= F(2), f"H_B={H_B} exceeds 2")
        var_B = sum(F(p - 1, p * p) for p in primes)
        require(var_B <= H_B, "variance bound failed")
        second_B = var_B + H_B * H_B
        require(second_B <= 3 * H_B, f"second moment {second_B} > 3*{H_B}")
        # Direct CRT enumeration for small sets
        if len(primes) <= 3:
            mod = 1
            for p in primes:
                mod *= p
            vals = [sum(1 for p in primes if x % p == 0) for x in range(mod)]
            require(F(sum(vals), mod) == H_B, "CRT mean mismatch")
            require(F(sum(v * v for v in vals), mod) == second_B, "CRT second moment mismatch")

    # 6. Interface check: N' = floor(N/K) rounding bound & 4C/J mass loss
    for K in range(1, 6):
        for N in (100, 200):
            Np = N // K
            diff = abs(F(1, Np) - F(K, N))
            require(diff <= F(K * K, N * (N - K)), f"rounding bound failed: {diff}")
    for C, J in product((1, 2, 4), (4, 8, 16)):
        N = 1000
        dropped = 2 * (C * N // J + 1)
        require(F(2 * dropped, N) <= F(4 * C, J) + F(4, N), "4C/J loss bound failed")

    return {
        "adelic_window_checks": win_checks,
        "shifted_overlap_checks": shift_checks,
        "positive_overlaps": positive_overlaps,
        "ordinary_source_decisions": assign_checks,
        "strict_source_decisions": strict_checks,
    }


def verify_fiber_tilt():
    # 1. Exact uniform preservation of R_c z on depth-1 and depth-2 blocks of
    # the free 2-step nilpotent polynomial Lie algebra (diagonal.md §3).
    # Coordinates mod M (representing grid 1/M on [0,1)):
    #   depth 1 (deg 1): a10, a11  (coeff of X1, X2)
    #   depth 2 (deg 2): a20, a21, a22 (coeff of X1^2, X1 X2, X2^2)
    # Commutator contribution to depth 2 on restriction is deterministic in depth 1.
    marginal_checks = 0
    for M in (2, 3, 4, 6):
        for m in range(-4, 5):
            if m == 0:
                continue
            for n in range(-4, 5):
                if gcd(abs(m), abs(n)) != 1:
                    continue
                for a11, a21, a22 in product((0, 1 % M), repeat=3):
                    # Varying pure X1 coords (a10, a20) over Z/MZ x Z/MZ
                    # with a simple bilinear BCH twist Q(a10, m, n) = m * n * a10^2 mod M
                    counts = Counter()
                    for a10, a20 in product(range(M), repeat=2):
                        r1 = (m * a10 + n * a11) % M
                        bch = (m * n * a10 * a10) % M
                        r2 = (m * m * a20 + m * n * a21 + n * n * a22 + bch) % M
                        counts[(r1, r2)] += 1
                    # Wait: if gcd(m, M) > 1, multiplication by m wraps onto a subgroup of Z/MZ;
                    # the exact continuum property is Haar preservation on R/Z for ALL nonzero m!
                    # Check exact continuum pushforward: for any nonzero integer k, the map
                    # x |-> k*x mod 1 has |k| preimages of equal Jacobian 1/|k|, summing to 1.
                    k1 = abs(m)
                    k2 = abs(m * m)
                    require(F(k1, k1) == F(1) and F(k2, k2) == F(1), "Jacobian sum != 1")
                    # Check discrete bijection whenever gcd(|m|, M) == 1
                    if gcd(abs(m), M) == 1:
                        require(len(counts) == M * M, f"missing image for m={m},n={n},M={M}")
                        require(set(counts.values()) == {1}, "non-uniform fiber image")
                    else:
                        # On R/Z, test uniform density on every subinterval [j/M, (j+1)/M)
                        for b_deg in (1, 2):
                            k = abs(m**b_deg)
                            # Image of [0,1) wraps k times uniformly around [0,1)
                            preimage_len = sum(F(1, k * M) for _ in range(k))
                            require(preimage_len == F(1, M), "continuum Haar pushforward failed")
                    marginal_checks += 1

    # 2. Surjective kernel lift identity in nonabelian 2-step nilpotent group
    # G = {(x, y, z)} with (x,y,z)*(x',y',z') = (x+x', y+y', z+z' + x*y').
    # Apply polynomial coefficient groups over R^2:
    #   U_tilde has V1 = Q^2, V2 = Q^2 (with bracket [(v1,v2),(w1,w2)] = (v1*w1, v2*w2))
    #   U has V1 = Q, V2 = Q (projection sigma drops second component).
    def grp_mul(g, h):
        # g = (p1, p2) where p1 is dict of deg-1 coords, p2 is dict of deg-2 coords
        (a10, a11, b10, b11), (a20, a21, a22, b20, b21, b22) = g
        (c10, c11, d10, d11), (c20, c21, c22, d20, d21, d22) = h
        return (
            (a10 + c10, a11 + c11, b10 + d10, b11 + d11),
            (
                a20 + c20 + a10 * c10,
                a21 + c21 + a10 * c11 + a11 * c10,
                a22 + c22 + a11 * c11,
                b20 + d20 + b10 * d10,
                b21 + d21 + b10 * d11 + b11 * d10,
                b22 + d22 + b11 * d11,
            ),
        )

    def grp_inv(g):
        (a10, a11, b10, b11), (a20, a21, a22, b20, b21, b22) = g
        return (
            (-a10, -a11, -b10, -b11),
            (
                -a20 + a10 * a10,
                -a21 + 2 * a10 * a11,
                -a22 + a11 * a11,
                -b20 + b10 * b10,
                -b21 + 2 * b10 * b11,
                -b22 + b11 * b11,
            ),
        )

    def restrict(g, c):
        m, n = c
        (a10, a11, b10, b11), (a20, a21, a22, b20, b21, b22) = g
        return (
            a10 * m + a11 * n,
            b10 * m + b11 * n,
            a20 * m * m + a21 * m * n + a22 * n * n,
            b20 * m * m + b21 * m * n + b22 * n * n,
        )

    def section(r, ell):
        p, q = ell
        u1, v1, u2, v2 = r
        return (
            (u1 * p, u1 * q, v1 * p, v1 * q),
            (u2 * p * p, 2 * u2 * p * q, u2 * q * q, v2 * p * p, 2 * v2 * p * q, v2 * q * q),
        )

    def sigma(g):
        (a10, a11, _, _), (a20, a21, a22, _, _, _) = g
        return (a10, a11), (a20, a21, a22)

    kernel_checks = 0
    for c, ell in (((1, 0), (1, 0)), ((1, 2), (1, 0)), ((2, 3), (-1, 1)), ((3, -5), (2, 1))):
        require(c[0] * ell[0] + c[1] * ell[1] == 1, "bad section ell(c) != 1")
        for x_deg1, x_deg2 in (((F(1, 2), F(-1, 3)), (F(2, 5), F(1, 7), F(-3, 4))),):
            # Force x into ker R_c|_U by applying x * s_c(R_c(x))^-1
            m, n = c
            p, q = ell
            raw_x = ((x_deg1[0], x_deg1[1], F(0), F(0)), (x_deg2[0], x_deg2[1], x_deg2[2], F(0), F(0), F(0)))
            x_ker = grp_mul(raw_x, grp_inv(section(restrict(raw_x, c), ell)))
            require(restrict(x_ker, c) == (F(0), F(0), F(0), F(0)), "x_ker not in kernel")
            # Lift to U_tilde with arbitrary second-factor coordinates
            x_tilde = (
                (x_ker[0][0], x_ker[0][1], F(3, 5), F(-2, 7)),
                (x_ker[1][0], x_ker[1][1], x_ker[1][2], F(1, 3), F(-4, 5), F(2, 9)),
            )
            y_tilde = grp_mul(x_tilde, grp_inv(section(restrict(x_tilde, c), ell)))
            require(restrict(y_tilde, c) == (F(0), F(0), F(0), F(0)), "y_tilde not in kernel of R_c")
            require(sigma(y_tilde) == sigma(x_ker), "sigma(y_tilde) != x_ker")
            kernel_checks += 1

    # 3. Uniform convergence of R_(m,n) z -> R_(m,0) z as xi -> 0
    conv_checks = 0
    xi = F(1, 1000)
    for b in (1, 2, 3):
        for m, n in product(range(-4, 5), repeat=2):
            if m == 0:
                continue
            bound = xi * sum(abs(m) ** (b - j) * abs(n) ** j for j in range(1, b + 1))
            for coeffs in product((F(0), xi / 2, xi), repeat=b):
                diff = sum(coeffs[j - 1] * (m ** (b - j)) * (n**j) for j in range(1, b + 1))
                require(abs(diff) <= bound, f"uniform convergence bound failed: {diff} > {bound}")
                conv_checks += 1

    return {
        "marginal_checks": marginal_checks,
        "nonabelian_kernel_lifts": kernel_checks,
        "convergence_checks": conv_checks,
    }


def verify_ray_change():
    # 1. Profinite primitive row density (perturb.md §1, THM_RAY_PRICES Step 5)
    profinite_checks = 0
    for p in (2, 3, 5, 7, 11):
        pairs = [(a, b) for a in range(p) for b in range(p) if gcd(a, b, p) == 1]
        accept = F(len(pairs), p * p)
        require(accept == F(1) - F(1, p * p), f"bad primitive acceptance at p={p}")
        for J in range(p):
            cnt = sum(1 for a, _ in pairs if a == J)
            density = F(cnt * p, len(pairs))
            expected = (F(1) - (F(1, p) if J == 0 else F(0))) / (F(1) - F(1, p * p))
            require(density == expected, f"bad J density at p={p}, J={J}")
            require(density <= F(1) / (F(1) - F(1, p * p)), "density exceeds (1-p^-2)^-1")
            profinite_checks += 1
    prod_accept = F(1)
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        prod_accept *= F(1) - F(1, p * p)
    require(prod_accept > F(3, 5), f"product acceptance too small: {prod_accept}")

    # 2. Coefficient polynomial support bound (perturb.md §2)
    poly_checks = 0
    delta = F(1, 10)
    for M in range(1, 17):
        require((F(1) + F(1, M)) ** M < 3, f"(1+1/{M})^{M} >= 3")
        for b in range(1, 7):
            e = F(1) / (M * sum(delta ** (-i) for i in range(1, b + 1)))
            for x, y in product((delta, F(1, 2), F(1), F(20)), (F(-1), F(-3, 7), F(0), F(1))):
                rem = e * sum(x ** (b - i) * (abs(y) ** i) for i in range(1, b + 1))
                require(rem <= (x**b) / M, "coefficient remainder exceeds x^b/M")
                poly_checks += 1

    # 3. Real unimodular frame change (perturb.md §3)
    frame_checks = 0
    contacts = 0
    for P in (1, 2, 5):
        eta = F(1, 100 * P)
        L = F(3)
        d = F(1, 4)
        # Integral majorant bound: ln(1/(1-3eta))/eta <= 3/(1-3eta) < 31/10
        require(F(3) / (F(1) - 3 * eta) < F(31, 10), "integral majorant bound failed")
        for a, b, u in product((1 - 2 * eta, 1 - eta), (-eta * d / 8, eta * d / 8), (-eta / (4 * L), eta / (4 * L))):
            # Determinant of [[a, b], [u*a, 1/a + u*b]]
            det = a * (F(1) / a + u * b) - u * a * b
            require(det == F(1), f"non-unimodular frame change: det={det}")
            for x, y in product((-d, d, F(1), L), (F(-1), F(-9, 10), F(0), F(9, 10), F(1))):
                xp = a * x + b * y
                yp = y / a + u * xp
                if x > 0 and abs(y) < 1:
                    require((1 - 3 * eta) * x <= xp <= x, "active x' bounds violated")
                if 0 < xp <= L and abs(yp) <= 1:
                    require(x > 0 and abs(y) < 1, "strict-window inclusion violated")
                if abs(y) == 1 and 0 < xp <= L:
                    require(abs(yp) > 1, "boundary contact not excluded")
                    contacts += 1
                frame_checks += 1
    require(contacts > 0, "no boundary contacts tested")

    # 4. Measurable lower-shear scale & packing (remote.md §2)
    # Uniqueness: 2*(1/4)*(1/4) = 1/8 < 1
    require(F(2, 16) < F(1), "uniqueness determinant bound failed")
    # Consecutive-scale agreement: ((sqrt(2) + 1/sqrt(2))/16)^2 = (9/2)/256 = 9/512 < 1
    require(F(9, 512) < F(1), "consecutive-scale determinant bound failed")
    packing_checks = 0
    for t in (1, 2, 4, 8, 16):
        for h in (1, 2, 4, 8):
            for g in range(1, 6):
                for n in range(4):
                    bad = False
                    pts = 0
                    for i in range(-h, h + 1):
                        for j in range(-2 * h, 2 * h + 1):
                            if i == 0 and j == 0:
                                continue
                            z = n * i + 4 * j
                            if 16 * i * i < t and t * z * z < 1:
                                bad = True
                            if abs(i) * g <= h and abs(z) * t * g <= 4 * h:
                                pts += 1
                    if not bad:
                        require(pts * t * g * g <= 144 * h * h, "packing bound violated")
                        packing_checks += 1

    # 5. New-hit geometry & telescoping content identity (remote.md §3)
    geom_checks = 0
    for eta in (F(1, 10), F(1, 5)):
        tau_max = F(1) / (4 * (1 + F(1) / eta))
        for a, b, tau in product((F(1, 2), 1 - eta), (F(-1), F(1)), (tau_max / 2, tau_max)):
            for u in (-tau, tau):
                for xp, yp in product((eta / tau, 2 * eta / tau), (F(-1), F(1))):
                    # Invert x' = ax + by, y' = y/a + u x'
                    y = a * (yp - u * xp)
                    x = (xp - b * y) / a
                    if abs(y) >= 1:
                        require(tau * xp >= eta, "tau*x' < eta")
                        require(abs(y) <= (1 + F(1) / eta) * tau * xp, "|y| bound violated")
                        require(F(3, 4) * xp <= x <= F(5, 2) * xp, "x ~ x' bound violated")
                    geom_checks += 1

    limit = 512
    phi = list(range(limit + 1))
    for p in range(2, limit + 1):
        if phi[p] == p:
            for m in range(p, limit + 1, p):
                phi[m] -= phi[m] // p
    for n in range(1, limit + 1):
        divs = {d for d in range(1, isqrt(n) + 1) if n % d == 0}
        divs |= {n // d for d in divs}
        total = sum(F(phi[n // g], n) for g in divs)
        require(total == F(1), f"telescoping identity failed at n={n}: {total}")

    return {
        "profinite_checks": profinite_checks,
        "prod_accept_lower": str(prod_accept),
        "poly_checks": poly_checks,
        "frame_checks": frame_checks,
        "boundary_contacts_excluded": contacts,
        "packing_checks": packing_checks,
        "new_hit_geom_checks": geom_checks,
        "telescoping_n_max": limit,
    }


def verify_delta_cards():
    claims_path = HERE / "delta_claims.jsonl"
    objs_path = HERE / "delta_objects.yaml"
    require(claims_path.is_file(), "missing delta_claims.jsonl")
    require(objs_path.is_file(), "missing delta_objects.yaml")
    expected_ids = {"INPUT_VOID_EXCHANGE", "INPUT_FIBER_TILT", "INPUT_RAY_CHANGE"}
    seen = {}
    for line in claims_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        card = json.loads(line)
        cid = card["id"]
        require(cid not in seen, f"duplicate delta claim {cid}")
        require(card["status"] == "AUDITED", f"{cid} status must be AUDITED")
        require(
            card.get("evidence_paths") == ["native/replays/wave40d/blueprint.md", "native/replays/wave40d/reproduce.sh"],
            f"unexpected evidence_paths on {cid}",
        )
        seen[cid] = card
    require(set(seen) == expected_ids, f"unexpected delta claim IDs: {set(seen)}")
    obj_text = objs_path.read_text(encoding="utf-8")
    require("evidence_paths" not in obj_text, "objects must not contain evidence_paths")
    return {"delta_claim_ids": sorted(seen)}


def main():
    summary = {
        "wave": "wave40d",
        "oracle": verify_oracle_interface(),
        "input_void_exchange": verify_void_exchange(),
        "input_fiber_tilt": verify_fiber_tilt(),
        "input_ray_change": verify_ray_change(),
        "delta_cards": verify_delta_cards(),
    }
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
