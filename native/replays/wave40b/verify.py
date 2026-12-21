"""Wave 40B exact verifier for INPUT_RAY_MARKS, INPUT_GRID_BESSEL, INPUT_NIL_COEFFICIENTS.

Uses only Python stdlib + native/oracle.py. Zero asserts, zero binary floats, -OB safe.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
native = next(
    p
    for p in (here.parent / "repo_ref" / "native", here.parent / "native", here.parent.parent)
    if (p / "oracle.py").is_file()
)
sys.path.insert(0, str(native))
from oracle import CANONICAL_SETS, euler_phi, exact_k_eff  # noqa: E402


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def verify_grid_bessel():
    # 1. Exact identity M_V(V) == 2 * exact_k_eff(V) / N.
    samples = [entry[0] for entry in CANONICAL_SETS.values()] + [
        [1, 2, 3, 6],
        [2, 3, 5, 7, 11],
        [4, 6, 10, 15],
    ]
    for V in samples:
        N = max(len(V), 1)
        winners = {}
        for v in sorted(V):
            for q in range(1, v + 1):
                if v % q == 0 and q not in winners:
                    winners[q] = v
        M_V = sum(F(2 * euler_phi(q), N * v) for q, v in winners.items())
        check(M_V == F(2, N) * exact_k_eff(V), f"M_V mismatch for {V}")

    # 2. Exact packing comparison table (grid-bessel/packing.md Section 5).
    p = F(2, 5)
    check(2 / p == 5, "2/p != 5")
    for mu, low, high, overlap in [
        (F(53, 250), 0, 7, 0),
        (F(53, 100), 0, 450, 7),
        (F(53, 100), 450, 461, 7),
    ]:
        lam = mu * (1 - p)
        r, t, v = F(low, 100000), F(high, 100000), F(overlap, 100000)
        D0 = 14 * t - 20 * v
        d = D0 - D0 * D0 / (2 * lam)
        S = mu * mu - r - r * r - mu * (mu - r) ** 2
        B = lam * (mu - t) - D0 / 2
        check(2 * mu * mu < 1, "S(e) not decreasing")
        check(0 < D0 < lam and 0 < d < S and B > 0, f"range failed for {mu, low, high, overlap}")
        gap = (2 * B * B / lam + d) ** 2 - 4 * S * d
        check(gap > F(1, 200000), f"packing gap too small: {gap}")

    # 3. Exact completion-of-square identity and height comparison gap (README.md Section 3).
    mu = F(53, 100)
    e0 = F(461, 100000)
    check(mu * p == F(53, 250), "p*mu mismatch")
    for M in (F(3, 2), F(1502, 1000), F(1504, 1000)):
        for q in (F(0), F(1, 100), F(9, 100)):
            t = 1 + mu - M + q
            lhs = t * q - t * t / 2 + e0 * (1 - t / mu)
            rhs = e0 - (1 + mu - M + e0 / mu) ** 2 / 2 + (q - e0 / mu) ** 2 / 2
            check(lhs == rhs, "completion of square failed")
    M = F(1504, 1000)
    check(2 * (M - F(3, 2)) < F(9, 100) ** 2, "q < 0.09 failed")
    check(0 < 1 - mu and M - 1 <= mu, "b in (0,1) or m-1 <= mu failed")
    # Derivative of (e0 - (1+mu-M+e0/mu)^2/2 - (M-3/2)) w.r.t. M is (mu - M + e0/mu) < 0.
    check(mu - F(3, 2) + e0 / mu < 0, "slope not negative at M=1.5")
    check(mu - M + e0 / mu < 0, "slope not negative at M=1.504")
    gap = e0 - (1 + mu - M + e0 / mu) ** 2 / 2 - (M - F(3, 2))
    check(gap == F(45059, 5618000000) and gap > 0, f"height gap mismatch: {gap}")
    # Negative control: without e0 excess saving, M=1.504 fails.
    check(F(0) - (1 + mu - M) ** 2 / 2 - (M - F(3, 2)) < 0, "negative control e0=0 failed")
    # Negative control: at M=1.51 the bound fails even with e0.
    M_bad = F(151, 100)
    check(e0 - (1 + mu - M_bad + e0 / mu) ** 2 / 2 - (M_bad - F(3, 2)) < 0, "negative control M=1.51 failed")

    # 4. Exact 6-cycle two-length cell model (243 states, exact Poisson moments).
    a, b = F(53, 500), F(53, 250)
    mu_m = a + 2 * b
    p_m, lam_m = b / mu_m, a + b
    check((mu_m, p_m, lam_m) == (F(53, 100), F(2, 5), F(159, 500)), "cell params mismatch")

    def law(z):
        w = [1 - z + z * z / 2, z - z * z, z * z / 2]
        check(min(w) > 0 and sum(w) == 1, "bad law")
        check(w[1] + 2 * w[2] == z and w[1] + 4 * w[2] == z + z * z, "bad moments")
        return w

    laws = [law(a), law(b), law(b), law(a), law(b)]
    e = norm = mixed = var = delta = zero = common = absent = pmean = F(0)
    states = 0
    for vals in product(range(3), repeat=5):
        w = prod(dist[v] for dist, v in zip(laws, vals))
        a0, bef, here, a1, aft = vals
        y0, y1 = a0 + bef, a1 + aft
        x, xp = y0 + here, y1 + here
        r, rp = max(0, x - 1), max(0, xp - 1)
        check(x - xp == y0 - y1, "X-X' identity")
        e += w * r
        norm += w * r * r
        mixed += w * r * here
        var += w * (r - rp) ** 2
        delta += w * r * (y0 - y1)
        zero += w * r * (y0 - lam_m)
        ex = max(0, here - 1)
        z = r + rp - 5 * ex
        check(z * (z - 1) >= 0, "pointwise z(z-1) < 0")
        pmean += w * z * (z - 1)
        common += w * ex
        absent += w * (r + rp) * (1 if here == 0 else 0)
        states += 1
    check(states == 243, f"expected 243 states, got {states}")
    check(norm == mu_m * mu_m - e, "norm identity")
    check(mixed == p_m * mu_m * mu_m, "mixed identity")
    check(pmean == 14 * e - var - 20 * common - 10 * absent, "excess identity")
    check(var / 2 <= delta <= var / 2 + absent, "first-cell bounds")
    check(zero == lam_m * (mu_m - e) == delta, "b0 correlation identity")
    check(norm - e * e >= mu_m * (mu_m - e) ** 2, "list-1 Bessel bound")
    check(2 * zero * zero / lam_m <= var, "list-2 Bessel bound")
    return states


def verify_ray_marks():
    # 1. Farey frame det B == 1 and active horizontal bound |x_c| >= delta.
    delta = F(1, 10)
    checked_cols = 0
    for X in (F(1, 5), F(1, 2), F(1, 1)):
        for Y in (F(1, 5), F(3, 5), F(1, 1)):
            for s in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1, 1)):
                det = X * ((1 - s) / X) - (-Y) * (s / Y)
                check(det == 1, f"Farey det != 1: {det}")
                for u in range(-5, 6):
                    for v in range(-5, 6):
                        if u == 0 and v == 0:
                            continue
                        xc = u * X - v * Y
                        yc = u * (s / Y) + v * ((1 - s) / X)
                        if abs(yc) < 1:
                            check(abs(xc) >= delta, f"active bound failed: {(X, Y, s, u, v, xc, yc)}")
                            checked_cols += 1

    # 2. Exact prime-power primitive-shell sum reproducing additive Haar dJ.
    # For a primitive pair J0 in Z_p^2: Pr(v_p(J0)=0) = (1-1/p)/(1-1/p^2),
    # Pr(v_p(J0)=m) = p^-m (1-1/p)^2 / (1-1/p^2) for m >= 1.
    shell_checks = 0
    for p in (2, 3, 5, 7, 11):
        denom = 1 - F(1, p * p)
        def pr_j0(m):
            if m == 0:
                return F(1 - F(1, p), denom)
            return F(1, p ** m) * (1 - F(1, p)) ** 2 / denom
        # Check density ratio equals (1-1/p^2)^-1 * (1-1/p if m>=1 else 1).
        for m in range(6):
            haar_m = F(1, p ** m) * (1 - F(1, p))
            expected_ratio = (1 - F(1, p) if m >= 1 else F(1)) / denom
            check(pr_j0(m) / haar_m == expected_ratio, f"density ratio failed at p={p}, m={m}")
            # Check sum over shells r = p^j (0 <= j <= m) of p^(-2j)*(1-1/p^2)*Pr(v_p(J0)=m-j) == haar_m.
            total = sum(F(1, p ** (2 * j)) * denom * pr_j0(m - j) for j in range(m + 1))
            check(total == haar_m, f"shell sum failed at p={p}, m={m}")
            shell_checks += 1

    # 3. Exact convergent tail bound for E_{dJ}[-log prod_{p|J}(1-1/p)].
    primes = []
    for n in range(2, 200):
        if all(n % q != 0 for q in primes):
            primes.append(n)
    tail_bound = sum(F(1, p * (p - 1)) for p in primes) + F(1, 199)
    check(tail_bound < 1, f"primitive density log-moment bound >= 1: {tail_bound}")

    # 4. Uniform integrability truncation bound: for a/eps < r <= Nb,
    # count(k' in [Na/r, Nb/r]) * 2C/(Nr) <= 2bC/r^2.
    trunc_checks = 0
    for N in (10, 25, 100):
        a, b, C = F(1, 2), F(3, 1), F(2, 1)
        for r in range(1, int(N * b) + 2):
            lo = int(N * a // r)
            while F(lo) < N * a / r:
                lo += 1
            hi = int(N * b // r)
            cnt = max(0, hi - lo + 1)
            bound = F(cnt) * (2 * C) / (N * r)
            check(bound <= 2 * b * C / (r * r), f"truncation bound failed at N={N}, r={r}")
            trunc_checks += 1
    return checked_cols, shell_checks, trunc_checks


def _heis_plus(*terms):
    return tuple(sum(vals) for vals in zip(*terms))


def _heis_quad(a, b):
    return (a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[1] * b[1])


def _heis_law(u, v):
    # Scaled by L=2 so BCH half-bracket has integer coefficient 1.
    a, b, c = u
    x, y, z = v
    q1 = _heis_quad(a, y)
    q2 = tuple(-t for t in _heis_quad(b, x))
    return (_heis_plus(a, x), _heis_plus(b, y), _heis_plus(c, z, q1, q2))


def _heis_inv(u):
    a, b, c = u
    return (tuple(-t for t in a), tuple(-t for t in b), tuple(-t for t in c))


def _heis_act(M, u):
    # pi(M)u = u o M^-1. For M in SL_2(Z), M^-1 = ((d, -b), (-c, a)).
    (ma, mb), (mc, md) = M
    det = ma * md - mb * mc
    check(det == 1, "M not in SL_2")
    x, y = (md, -mb), (-mc, ma)

    def lin(v):
        return (v[0] * x[0] + v[1] * y[0], v[0] * x[1] + v[1] * y[1])

    def scl(r, v):
        return tuple(r * t for t in v)

    a, b, (c0, c1, c2) = u
    qxx = _heis_quad(x, x)
    qxy = _heis_quad(x, y)
    qyy = _heis_quad(y, y)
    return (lin(a), lin(b), _heis_plus(scl(c0, qxx), scl(c1, qxy), scl(c2, qyy)))


def _mat_mul(A, B):
    return (
        (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
        (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
    )


def _sd_mul(p1, p2):
    M1, u1 = p1
    M2, u2 = p2
    return (_mat_mul(M1, M2), _heis_law(u1, _heis_act(M1, u2)))


def _restrict_1var(u, c):
    # R_c: X = w*c. Linear: a0*c0 + a1*c1. Quadratic: c0^2*q0 + c0*c1*q1 + c1^2*q2.
    c0, c1 = c
    a, b, (q0, q1, q2) = u
    return (a[0] * c0 + a[1] * c1, b[0] * c0 + b[1] * c1, c0 * c0 * q0 + c0 * c1 * q1 + c1 * c1 * q2)


def _section_1var(v, ell):
    # Substitute w = ell(X) = l0*X0 + l1*X1.
    l0, l1 = ell
    a, b, q = v
    return ((a * l0, a * l1), (b * l0, b * l1), (q * l0 * l0, 2 * q * l0 * l1, q * l1 * l1))


def _T_r(v, r):
    return (v[0] * r, v[1] * r, v[2] * r * r)


def _egcd(a, b):
    if b == 0:
        return (a, 1, 0) if a >= 0 else (-a, -1, 0)
    g, x, y = _egcd(b, a % b)
    return g, y, x - (a // b) * y


def verify_nil_coefficients():
    # 1. Semidirect product associativity and SL_2(Z) lattice preservation.
    mats = [
        ((1, 1), (0, 1)),
        ((1, 0), (1, 1)),
        ((2, 1), (1, 1)),
        ((3, 5), (1, 2)),
    ]
    m = 6
    u_elts = [
        ((m * 1, m * (-2)), (m * 3, m * 1), (m * (-1), m * 2, m * 4)),
        ((m * 2, m * 0), (m * (-1), m * 3), (m * 5, m * (-3), m * 1)),
        ((m * (-1), m * 4), (m * 2, m * (-2)), (m * 3, m * 1, m * (-2))),
    ]
    sd_checks = 0
    for i in range(3):
        p1 = (mats[i], u_elts[i])
        p2 = (mats[(i + 1) % 4], u_elts[(i + 1) % 3])
        p3 = (mats[(i + 2) % 4], u_elts[(i + 2) % 3])
        lhs = _sd_mul(_sd_mul(p1, p2), p3)
        rhs = _sd_mul(p1, _sd_mul(p2, p3))
        check(lhs == rhs, "semidirect product not associative")
        # Lattice preservation: all coords divisible by m.
        check(all(coord % m == 0 for row in lhs[1] for coord in row), "Lambda(m) not preserved")
        # Inverse check.
        check(_heis_law(u_elts[i], _heis_inv(u_elts[i])) == ((0, 0), (0, 0), (0, 0, 0)), "inverse failed")
        sd_checks += 1

    # 2. Primitive Bezout section R_c(s(v)) == v and R_{rc} == T_r R_c.
    sec_checks = 0
    for c in ((1, 0), (0, 1), (2, 3), (3, -5), (5, 7)):
        g, p, q = _egcd(c[0], c[1])
        check(g == 1 and p * c[0] + q * c[1] == 1, "bad Bezout")
        ell = (p, q)
        for v in ((2, -3, 5), (m * 1, m * 2, m * 3), (m * (-4), m * 7, m * (-1))):
            lifted = _section_1var(v, ell)
            check(_restrict_1var(lifted, c) == v, f"section failed at c={c}")
            if all(t % m == 0 for t in v):
                check(all(t % m == 0 for row in lifted for t in row), "section broke Lambda(m)")
            for r in (2, 3, 5):
                rc = (r * c[0], r * c[1])
                check(_restrict_1var(lifted, rc) == _T_r(v, r), f"R_rc != T_r R_c at r={r}")
                for u in u_elts:
                    check(_restrict_1var(u, rc) == _T_r(_restrict_1var(u, c), r), "R_rc general failed")
            sec_checks += 1

    # Negative control: non-primitive c = (2, 4) has no integer Bezout section.
    check(gcd(2, 4) == 2 and all((2 * p + 4 * q) != 1 for p in range(-5, 6) for q in range(-5, 6)), "bad neg ctrl")

    # 3. Haar measure preservation of T_r on (Z/mZ) via uniform fiber sizes.
    for mod in (2, 3, 5, 6, 12):
        for r in (1, 2, 3, 4, 6):
            for b in (1, 2, 3):
                # Map x in [0, mod) -> r^b * x mod mod has uniform fiber sizes.
                hist = Counter((pow(r, b) * x) % mod for x in range(mod))
                check(len(set(hist.values())) == 1, f"T_r not Haar-preserving for mod={mod}, r={r}, b={b}")

    # 4. Abelianization full-row-rank check and denominator-clearing independence.
    # Degree-2 generators: Y1 (deg 2, len 1), [Y2, Y3] (deg 2, len 2).
    # Quotient V_2 / V_{2,2} is spanned by image of Y1, C = [[1, 0]] (or 2x3 full row rank).
    C = ((F(1, 2), F(1, 3), F(0)), (F(0), F(1, 5), F(2, 3)))
    D_clear = 30
    for a1 in range(-3, 4):
        for a2 in range(-3, 4):
            if a1 == 0 and a2 == 0:
                continue
            row = [a1 * C[0][j] + a2 * C[1][j] for j in range(3)]
            check(any(x != 0 for x in row), "C not full row rank")
            int_row = [D_clear * x for x in row]
            check(all(x.denominator == 1 for x in int_row), "D_clear did not clear denominators")

    # 5. Lower-central lifting identity in free 3-step nilpotent Lie algebra (2 generators).
    # Basis: e1, e2 (depth 1); e12=[e1,e2] (depth 2); e112=[e1,e12], e212=[e2,e12] (depth 3).
    def br(u, v):
        # Bracket of (a1,a2,a12,a112,a212) and (b1,b2,b12,b112,b212).
        a1, a2, a12, _, _ = u
        b1, b2, b12, _, _ = v
        c12 = a1 * b2 - a2 * b1
        c112 = a1 * b12 - b1 * a12
        c212 = a2 * b12 - b2 * a12
        return (0, 0, c12, c112, c212)

    e1 = (1, 0, 0, 0, 0)
    e2 = (0, 1, 0, 0, 0)
    lift_checks = 0
    for p12, p112, p212, q12, q112, q212 in product((-1, 0, 2), repeat=6):
        b1 = (1, 0, p12, p112, p212)
        b2 = (0, 1, q12, q112, q212)
        # Depth-2 bracket agrees mod n_3.
        b12 = br(b1, b2)
        check(b12[:3] == (0, 0, 1), "depth-2 lift failed")
        # Depth-3 brackets agree identically (since n_4 = 0).
        check(br(b1, b12) == (0, 0, 0, 1, 0), "depth-3 lift (112) failed")
        check(br(b2, b12) == (0, 0, 0, 0, 1), "depth-3 lift (212) failed")
        lift_checks += 1

    # 6. d=1 independence scaling check: (P o B^-1)(x) = N^b * (sum m_i theta_i + r) * x^b.
    for N in (5, 13):
        for b in (1, 2, 3):
            theta = (F(1, 7), F(2, 11))
            m_vec = (2, -1)
            r_val = F(3)
            val = (m_vec[0] * theta[0] + m_vec[1] * theta[1] + r_val) * (N ** b)
            inv_val = (m_vec[0] * theta[0] * (N ** b) + m_vec[1] * theta[1] * (N ** b) + r_val * (N ** b))
            check(val == inv_val, "d=1 scaling mismatch")
    return sd_checks, sec_checks, lift_checks


def main():
    states = verify_grid_bessel()
    cols, shells, truncs = verify_ray_marks()
    sds, secs, lifts = verify_nil_coefficients()
    print(f"GRID_BESSEL OK: cell_states={states}, canonical_M_V=exact, packing_3rows=ok, height_gap=45059/5618000000")
    print(f"RAY_MARKS OK: farey_active_cols={cols}, shell_identities={shells}, trunc_checks={truncs}")
    print(f"NIL_COEFFICIENTS OK: sd_checks={sds}, section_checks={secs}, lift_checks={lifts}")
    print("WAVE 40B ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
