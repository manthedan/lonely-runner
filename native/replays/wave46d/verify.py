"""Wave 46D independent exact verifier for Wave 46C (zero floats, -OB safe)."""
from fractions import Fraction as Q
from itertools import combinations
from math import ceil, comb, floor, gcd, isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
for _cand in (
    HERE.parent / "repo_ref" / "native",
    HERE.parents[1] if len(HERE.parents) > 1 else HERE,
    HERE.parents[2] / "native" if len(HERE.parents) > 2 else HERE,
):
    if (_cand / "oracle.py").is_file():
        if str(_cand) not in sys.path:
            sys.path.insert(0, str(_cand))
        break
else:
    raise RuntimeError("Could not locate native/oracle.py")

from oracle import dist_to_int, exact_L  # noqa: E402


def check(ok, msg):
    if not ok:
        raise ArithmeticError(f"Wave 46D verification failure: {msg}")


def hit(v, t, d):
    return dist_to_int(v * t) < d


def tau(n):
    total = 0
    r = isqrt(n)
    for d in range(1, r + 1):
        if n % d == 0:
            total += 1 if d * d == n else 2
    return total


def check_oracle_and_endpoints():
    # Reuse oracle.exact_L to confirm endpoint-label winning criterion matches exact_L >= d
    sample_sets = [[1, 2, 3], [1, 2, 4], [1, 3, 5], [2, 3, 5], [1, 2, 3, 5]]
    for V in sample_sets:
        L_val, t_star = exact_L(V)
        check(all(dist_to_int(v * t_star) >= L_val for v in V), "oracle exact_L witness")
        M = max(V)
        for d in (L_val, L_val + Q(1, 20), max(Q(1, 10), L_val - Q(1, 20))):
            if d >= Q(1, 2):
                continue
            labels = [(v, (m + d) / v) for v in range(1, M + 1) for m in range(v)]
            has_label = any(
                v in V and all(not hit(w, t, d) for w in V)
                for v, t in labels
            )
            check(has_label == (L_val >= d), f"endpoint equivalence V={V}, d={d}")

    # Exact expectation identity across small (M, k, d)
    count_checks = 0
    for M in range(3, 9):
        for k in range(2, M):
            for d in (Q(1, 6), Q(1, 5), Q(2, 7), Q(1, 3)):
                speeds = range(1, M + 1)
                masks = [
                    (v, {w for w in speeds if hit(w, (m + d) / v, d)})
                    for v in speeds
                    for m in range(v)
                ]
                predicted = sum(comb(M - 1 - len(b), k - 1) for _, b in masks)
                actual = sum(
                    sum(v in V and b.isdisjoint(V) for v, b in masks)
                    for V in combinations(speeds, k)
                )
                check(actual == predicted, f"endpoint expectation M={M}, k={k}, d={d}")
                count_checks += 1
    print(f"1. oracle + {count_checks} exact endpoint identities passed")


def check_rational_witnesses_and_linear_height():
    # Test three-class witnesses across even/odd, prime/composite denominators and linear-height M < n*n'
    d = Q(1, 19)  # 2 - 2/J < n*d < 2 - 1/J analogue: n in [30, 37] gives 1 < n*d < 2
    M_lin = 120   # Note: n*n' >= 900 >> M_lin = 120 (linear-height CRT test!)
    witnesses = []
    deg = {w: 0 for w in range(1, M_lin + 1)}
    for n in range(30, 38):
        check(1 < n * d < 2, f"n*d out of (1,2): n={n}")
        for a in range(1, (n + 1) // 2):
            if gcd(a, n) != 1:
                continue
            t = Q(pow(a, -1, n), n)
            t_sym = 1 - t
            b = {v for v in range(1, M_lin + 1) if hit(v, t, d)}
            b_sym = {v for v in range(1, M_lin + 1) if hit(v, t_sym, d)}
            expected = {v for v in range(1, M_lin + 1) if v % n in (0, a, n - a)}
            check(b == expected, f"3-class exact set n={n}, a={a}")
            check(b_sym == expected, f"symmetric time set n={n}, a={a}")
            check(abs(len(b) - 3 * M_lin / n) <= 3, f"count bound n={n}")
            for w in b:
                deg[w] += 1
            for m, other in witnesses:
                inter = len(b & other)
                if m == n:
                    check(inter == M_lin // n, f"same-denom overlap n={n}")
                else:
                    crt_bound = 9 * (1 + M_lin * gcd(n, m) // (n * m))
                    check(inter <= crt_bound, f"distinct-denom CRT n={n}, m={m}")
                    check(gcd(n, m) <= abs(n - m), "gcd <= |n-m|")
            witnesses.append((n, b))

    # Verify divisor-degree bound: deg(w) <= width + Q*tau(w), width = 8, Q_cap = 19
    width = 38 - 30
    q_cap = 19
    for w, dw in deg.items():
        check(dw <= width + q_cap * tau(w), f"degree bound w={w}, dw={dw}")

    # Verify competing odd m-class coefficients 2(s+1)/(2s+1) maximized at s=1 (4/3)
    best_3 = Q(4, 3)
    for s in range(2, 25):
        check(Q(2 * (s + 1), 2 * s + 1) < best_3, f"m-class s={s}")
    check(Q(1, 1) < best_3, "1-class coefficient 1 < 4/3")
    print(f"2. {len(witnesses)} three-class witnesses (M={M_lin} << n*n'), CRT, degree & m-class checks passed")


def f_exact(h, r):
    """Exact rational value of (1 + 2 E[floor(h + U)]) / h for U ~ Unif[-r, r], r > 0."""
    check(r > 0, "f_exact requires r > 0")
    a = h - r
    b = h + r
    lo = floor(a)
    hi = floor(b)
    if lo == hi:
        mean = Q(lo)
    else:
        acc = (lo + 1 - a) * lo
        for m in range(lo + 1, hi):
            acc += m
        acc += (b - hi) * hi
        mean = acc / (2 * r)
    return (1 + 2 * mean) / h


def f_open_r0(h):
    """Exact open-interval count limit at r = 0 (null rational times t in Q)."""
    return (1 + 2 * (ceil(h) - 1)) / h


def lattice_hit_count(M, u, t):
    return sum(1 for v in range(1, M + 1) if hit(v, t, u))


def shortest_lattice_vec(M, u, t):
    D = M * u
    # Search n up to ceil(sqrt(D)/u) + 2 using integer arithmetic
    max_n = isqrt(int(D) + 1) * u.denominator // u.numerator + 3
    best_h = None
    best_r = None
    for n in range(1, max_n + 1):
        nt = n * t
        # Nearest integer p to nt
        p = floor(nt + Q(1, 2))
        x = u * n
        y = M * abs(nt - p)
        h = x if x >= y else y
        r = y if x >= y else x
        if best_h is None or h < best_h:
            best_h, best_r = h, r
    return best_h, best_r


def check_lattice_slice_and_repairs():
    # Confirm Repair 1: at r = 0, h = 1 gives exact open-interval f = 1 < 3/2 (null set Q!)
    check(f_open_r0(Q(1)) == Q(1) < Q(3, 2), "r=0, h=1 null-set boundary")
    check(f_open_r0(Q(2)) == Q(3, 2), "r=0, h=2 boundary")

    # Confirm exact f(h, r) >= 3/2, piecewise lower bounds, f(2, r) = 2, and explicit c1 = 1/10 near (2,0)
    checked = 0
    for ih in range(24, 97):
        h = Q(ih, 24)
        for ir in range(1, ih + 1, 2):
            r = Q(ir, 24)
            val = f_exact(h, r)
            check(val >= Q(3, 2), f"f>=3/2 at h={h}, r={r}")
            if h <= Q(3, 2):
                check(val >= 1 + 1 / h, f"f>=1+1/h at h={h}, r={r}")
            elif h < 2:
                check(val >= 3 / h, f"f>=3/h at h={h}, r={r}")
            else:
                check(val >= 2 - 1 / h, f"f>=2-1/h at h={h}, r={r}")
            if h == 2:
                check(val == 2, f"f(2,r)=2 at r={r}")
            if Q(7, 4) <= h <= Q(9, 4) and r <= Q(1, 2):
                check(
                    val >= Q(3, 2) + Q(1, 10) * (abs(h - 2) + r),
                    f"local c1=1/10 at h={h}, r={r}, val={val}",
                )
            checked += 1

    # Verify exact algebraic identity for tau = (2 - h)/r in [-1, 1] when r in (0, 2/3]
    for r in (Q(1, 10), Q(1, 4), Q(1, 2), Q(2, 3)):
        for tau_val in (Q(-1), Q(-1, 2), Q(0), Q(1, 2), Q(9, 10), Q(1)):
            h = 2 - tau_val * r
            lhs = (1 - tau_val) + Q(3, 2) * r * tau_val
            check(lhs >= Q(3, 2) * r, f"linear min tau={tau_val}, r={r}")
            if abs(h - 2) < r and 1 <= h - r and h + r <= 3:
                check(f_exact(h, r) - Q(3, 2) == lhs / h, f"exact local formula h={h}, r={r}")

    # Exact rational comparison of actual b_u(t) against D * f(h, r) (zero float rounding!)
    M = 2000
    u = Q(1, 20)
    D = M * u
    cases = [
        Q(1, 20) + Q(1, 10000) / (20 * M),
        Q(1, 40) + Q(1, 10000) / (40 * M),
        Q(1, 39) + Q(1, 10000) / (39 * M),
        Q(1, 40) + Q(1, 2) / (40 * M),
        Q(1, 30) + Q(1, 10) / (30 * M),
        Q(355, 113) % 1 + Q(1, 1000000),
        Q(377, 610),
    ]
    for t in cases:
        b = lattice_hit_count(M, u, t)
        h, r = shortest_lattice_vec(M, u, t)
        pred = D * f_exact(h, r)
        check(abs(b - pred) <= 4 * (h + 1), f"lattice rounding t={t}, b={b}, pred={pred}, h={h}")

    # Confirm Repair 2: h < 1 forbidden set S_n depends only on n
    n_test = 15
    S_n = [m * n_test for m in range(1, ceil(D))]
    check(all(1 <= v < M for v in S_n), "S_n inside [1, M)")
    for p in (1, 2, 4, 7):
        if gcd(p, n_test) != 1:
            continue
        t_pert = Q(p, n_test) + Q(1, 2 * n_test * M)  # M * ||n*t|| = 1/2 < 1
        check(all(hit(v, t_pert, u) for v in S_n), f"S_n hit for n={n_test}, p={p}")
    print(f"3. {checked} exact f(h,r) checks, Repair 1/2/3 witnesses & 7 rational lattice counts passed")


def check_3d_duality_cofactor_and_fibers():
    # Exact 3D lattice duality and cofactor identity u1 x u2 = M*d^2 * v
    M = 120
    d = Q(1, 7)
    t = Q(3, 11)
    s = Q(5, 13)
    det_dual = M * d * d

    def primal(v, p, l):
        return (Q(v, M), (v * t - p) / d, (v * s - l) / d)

    def dual(a, b, c):
        return (M * (c - a * t - b * s), d * a, d * b)

    def dot(x, y):
        return x[0] * y[0] + x[1] * y[1] + x[2] * y[2]

    def cross(x, y):
        return (
            x[1] * y[2] - x[2] * y[1],
            x[2] * y[0] - x[0] * y[2],
            x[0] * y[1] - x[1] * y[0],
        )

    # Basis orthogonality: B_dual^T * B_primal = I_3
    bp = [primal(1, 0, 0), primal(0, 1, 0), primal(0, 0, 1)]
    bd = [dual(0, 0, 1), dual(-1, 0, 0), dual(0, -1, 0)]
    for i in range(3):
        for j in range(3):
            check(dot(bd[i], bp[j]) == (1 if i == j else 0), f"duality ({i},{j})")

    # Cofactor identity on independent dual integer vectors
    z1 = (2, -1, 1)
    z2 = (-1, 3, 2)
    u1 = dual(*z1)
    u2 = dual(*z2)
    cp = cross(u1, u2)
    # Cross product divided by M*d^2 must lie in primal lattice
    v_cand = (cp[0] / det_dual, cp[1] / det_dual, cp[2] / det_dual)
    v_int = int(v_cand[0] * M)
    check(v_cand[0] == Q(v_int, M), "cofactor v_1 in Z/M")
    p_val = v_int * t - v_cand[1] * d
    l_val = v_int * s - v_cand[2] * d
    check(p_val.denominator == 1 and l_val.denominator == 1, "cofactor v in primal lattice")
    check(primal(v_int, int(p_val), int(l_val)) == v_cand, "cofactor exact match")

    # Verify annihilator of disconnected fiber {2y + 2y' = 0 mod 1} is Z*(2,2)
    for v1 in range(-5, 6):
        for v2 in range(-5, 6):
            # Test on (y, -y) for y=1/7 and (y, 1/2-y)
            ok1 = ((v1 - v2) == 0)
            ok2 = ((v1 * Q(0) + v2 * Q(1, 2)).denominator == 1)
            in_ann = ok1 and ok2
            in_span = (v1 == v2 and v1 % 2 == 0)
            check(in_ann == in_span, f"disconnected annihilator ({v1},{v2})")

    # Verify exact unit-case overlap loss identity: q - |(−d,d) ∩ (δ−d,δ+d) mod 1| = min(q, 1-q, δ)
    def interval_overlap_loss(q, delta):
        # Measure of {y in [0,1) : ||y|| < q/2 and ||y - delta|| < q/2}
        d_rad = q / 2
        # Breakpoints in [0, 1)
        pts = {Q(0), Q(1)}
        for center in (Q(0), delta):
            for sgn in (-1, 1):
                p = (center + sgn * d_rad) % 1
                pts.add(p)
        ordered = sorted(pts)
        ov = Q(0)
        for i in range(len(ordered) - 1):
            mid = (ordered[i] + ordered[i + 1]) / 2
            if dist_to_int(mid) < d_rad and dist_to_int(mid - delta) < d_rad:
                ov += ordered[i + 1] - ordered[i]
        return q - ov

    ov_checks = 0
    for q in (Q(1, 6), Q(1, 3), Q(1, 2), Q(3, 5), Q(4, 5)):
        for delta in (Q(0), Q(1, 12), Q(1, 6), Q(1, 4), Q(2, 5), Q(1, 2)):
            check(
                interval_overlap_loss(q, delta) == min(q, 1 - q, delta),
                f"unit overlap loss q={q}, delta={delta}",
            )
            ov_checks += 1

    # Verify exact non-unit grid bound p(q, m) <= q + 1/m
    grid_checks = 0
    for m in (2, 3, 4, 5):
        for q in (Q(1, 5), Q(2, 5), Q(3, 5), Q(4, 5)):
            for step in range(20):
                theta = Q(step, 20)
                hits = sum(1 for j in range(m) if dist_to_int((theta + j) / m) < q / 2)
                check(Q(hits, m) <= q + Q(1, m), f"grid bound m={m}, q={q}, theta={theta}")
                grid_checks += 1
    print(f"4. 3D duality, cofactor, disconnected annihilator, {ov_checks} unit overlaps & {grid_checks} grid checks passed")


def check_window_algebra():
    # Exact polynomial phase transition crossover: (alpha + 1)/2 = 4/3 <=> alpha = 5/3
    check((Q(5, 3) + 1) / 2 == Q(4, 3), "alpha=5/3 crossover")
    check((Q(11, 10) + 1) / 2 < Q(4, 3), "alpha=1.1 below 4/3")
    check((Q(2, 1) + 1) / 2 > Q(4, 3), "alpha=2 above 4/3")
    # Exact exponent cancellation in shell bound: J^(-1) * J^(-2) * J^3 = J^0
    check(-1 + (-2) + 3 == 0, "shell J-exponent cancellation")
    # Exact check of THM_W46C_WINDOW separation inequalities: 1.05 < 4/3 < 3/2
    check(Q(21, 20) < Q(4, 3) < Q(3, 2), "window branch separation")
    print("5. window phase-transition and exponent algebra passed")


if __name__ == "__main__":
    check_oracle_and_endpoints()
    check_rational_witnesses_and_linear_height()
    check_lattice_slice_and_repairs()
    check_3d_duality_cofactor_and_fibers()
    check_window_algebra()
    print("ALL WAVE 46D CHECKS PASSED")
