"""Wave 38A independent exact verifier for Wave 37A Phase 1 (Wall 3 -> LRC bridge)."""
from fractions import Fraction as F
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
native = next(
    p for p in (root.parent.parent, root.parent / "repo_ref/native")
    if (p / "oracle.py").is_file()
)
sys.path.insert(0, str(native))
from oracle import verify_lp_dual_exact  # noqa: E402


def check(cond, msg):
    if not cond:
        raise ValueError(f"CHECK FAILED: {msg}")


def penalty(j):
    return (j - 1) * (j - 4) + 2 if j >= 5 else 0


def in_h(j):
    return 1 if (j >= 1 and j not in (1, 4)) else 0


def interval_len(lo, hi):
    return hi - lo if hi > lo else F(0)


def interval_diff_len(a0, a1, b0, b1):
    """Exact Lebesgue measure of [a0, a1] \\ [b0, b1]."""
    left = interval_len(a0, min(a1, b0))
    right = interval_len(max(a0, b1), a1)
    return left + right


def exact_rational_q_n(speeds, n_val, drop_zero=False):
    """Exact Q_N = E[T(Z_distinct)], E[T(Z_all)], p_N(V), and Pr(0 hit) by event sweep."""
    # Each raw hit interval for speed v, numerator a mod v, radius 1/(N*v) on [0, 1).
    events = []
    zero_intervals = []
    for v in speeds:
        for a in range(v):
            if drop_zero and a == 0:
                continue
            center = F(a, v)
            rad = F(1, n_val * v)
            lo, hi = center - rad, center + rad
            segs = []
            if lo < 0:
                segs.append((F(0), hi))
                segs.append((lo + 1, F(1)))
            elif hi > 1:
                segs.append((lo, F(1)))
                segs.append((F(0), hi - 1))
            else:
                segs.append((lo, hi))
            for s0, s1 in segs:
                if s1 > s0:
                    events.append((s0, 1, center, v))
                    events.append((s1, -1, center, v))
                    if a == 0:
                        zero_intervals.append((s0, s1))
    # Collect distinct rational breakpoints in [0, 1].
    pts = sorted({F(0), F(1)} | {e[0] for e in events})
    active_by_center = {}
    all_hits = 0
    idx = 0
    events.sort(key=lambda e: (e[0], e[1]))
    # Sweep open subintervals (pts[k], pts[k+1]).
    q_dist = F(0)
    q_all = F(0)
    p_miss = F(0)
    p_zero = F(0)
    for k in range(len(pts) - 1):
        x0, x1 = pts[k], pts[k + 1]
        while idx < len(events) and events[idx][0] <= x0:
            _, delta, ctr, v = events[idx]
            if delta == 1:
                active_by_center.setdefault(ctr, set()).add(v)
                all_hits += 1
            else:
                active_by_center[ctr].remove(v)
                if not active_by_center[ctr]:
                    del active_by_center[ctr]
                all_hits -= 1
            idx += 1
        w = x1 - x0
        z_dist = len(active_by_center)
        z_all = all_hits
        check(z_dist <= z_all, "distinct count exceeds raw hit count")
        # Verify least-speed owner equivalence: if v hits center c, min speed at c hits c.
        for ctr, vs in active_by_center.items():
            owner = min(v for v in speeds if (ctr * v).denominator == 1)
            check(owner in vs, "least-speed owner missing from active set")
        q_dist += w * penalty(z_dist)
        q_all += w * penalty(z_all)
        if z_dist == 0:
            p_miss += w
        if F(0) in active_by_center:
            p_zero += w
    return q_dist, q_all, p_miss, p_zero


def test_obj_w37a_burst():
    for j in range(51):
        t_j = penalty(j)
        if j <= 4:
            check(t_j == 0, f"T({j}) must vanish")
        else:
            check(t_j == (j - 2) * (j - 3), f"T({j}) factorization mismatch")
            check(t_j == (j - 1) * (j - 4) + 2, f"T({j}) expansion mismatch")
        check(t_j <= j * j, f"T({j}) <= j^2 failed for UI bound")
        if j < 50:
            check(t_j <= penalty(j + 1), f"T not nondecreasing at {j}")
        if j >= 4 and j < 50:
            check(t_j < penalty(j + 1), f"T not strictly increasing at {j}")
        if j >= 1:
            check(t_j == (j - 1) * (j - 4) + 2 * in_h(j), f"H expansion failed at {j}")
    # Negative control: j=0 violates the positive-integer expansion.
    check(penalty(0) != (0 - 1) * (0 - 4) + 2 * in_h(0), "j=0 control should fail")


def test_thm_w37a_two_time():
    # Integer inequality |B-A| >= A+B-2AB on [0, 20]^2.
    for a in range(21):
        for b in range(21):
            check(abs(b - a) >= a + b - 2 * a * b, f"|B-A| bound failed at {(a, b)}")
    # Negative control: fails for non-integer A=B=1/2.
    half = F(1, 2)
    check(abs(half - half) < half + half - 2 * half * half, "non-integer control failed")

    # Endpoint charge inequality d(3-d) <= 2(1_H(i) + 1_H(j)) on [1, 20]^2.
    for i in range(1, 21):
        for j in range(1, 21):
            d = abs(i - j)
            check(d * (3 - d) <= 2 * (in_h(i) + in_h(j)), f"charge failed at {(i, j)}")

    # Exact LP dual across rational u values.
    matrix = [[1, 0, 0], [0, -1, 0], [-3, 1, 2]]
    cost = [0, 0, 1]
    dual = [F(3, 2), F(1, 2), F(1, 2)]
    for u in (F(0), F(1, 6), F(1, 4), F(1, 3), F(1, 2), F(2, 3), F(1)):
        rhs = [2 * u - 2 * u * u, -2 * u, 0]
        val = verify_lp_dual_exact(matrix, rhs, cost, dual)
        check(val == 2 * u - 3 * u * u, f"dual mismatch at u={u}")
        check(val == F(1, 3) - 3 * (u - F(1, 3)) ** 2, f"peak identity failed at u={u}")
    # Negative control: infeasible dual must be rejected.
    bad_dual_accepted = False
    try:
        verify_lp_dual_exact(matrix, [F(4, 9), F(-2, 3), 0], cost, [2, 1, 1])
        bad_dual_accepted = True
    except ValueError:
        pass
    check(not bad_dual_accepted, "infeasible dual was accepted")

    # Single-time zero-penalty distribution Z in {1:2/3, 4:1/3}: m=2, E[(Z)_2]=4, E[T(Z)]=0.
    p1, p4 = F(2, 3), F(1, 3)
    m = p1 * 1 + p4 * 4
    f2 = p1 * 0 + p4 * 12
    et = p1 * penalty(1) + p4 * penalty(4)
    check(m == 2 and f2 == m * m and et == 0, "unique single-time zero-penalty law mismatch")
    # At u=1/3, THM_W37A_TWO_TIME forces E[T(Z)] >= 1/3 > 0, ruling out this marginal.
    check(et < (m - 2) ** 2 + F(1, 3), "two-time bound fails to rule out {1,4} law")

    # Check exact 4-pattern recombination identity on rational points.
    for m_val in (F(3, 2), F(8, 5), F(7, 4), F(2)):
        for p11, p10, p01 in (
            (F(0), F(1, 2), F(1, 2)),
            (F(1, 4), F(3, 8), F(3, 8)),
            (F(1, 2), F(1, 4), F(1, 4)),
            (F(1), F(0), F(0)),
        ):
            lhs = p11 * ((m_val - 2) ** 2 + F(1, 3)) + F(1, 2) * (p10 + p01) * (m_val - 2) ** 2
            pf0 = p11 + p10
            pf1 = p11 + p01
            rhs = F(1, 2) * (pf0 + pf1) * (m_val - 2) ** 2 + p11 * F(1, 3)
            check(lhs == rhs, "4-pattern recombination mismatch")


def test_thm_w37a_clock_burst():
    # Unit-window shift h = 1/(3m): disjoint differences of mean 1/3.
    for m_val in (F(1), F(3, 2), F(33, 20), F(13, 8), F(2), F(5, 2), F(3)):
        h = F(1, 3) / m_val
        check(0 < h <= F(1, 3) < 1, f"shift h not in (0, 1/3] for m={m_val}")
        check(interval_diff_len(F(0), F(1), h, 1 + h) == h, "departing length != h")
        check(interval_diff_len(h, 1 + h, F(0), F(1)) == h, "arriving length != h")
        check(m_val * h == F(1, 3), "exclusive mean != 1/3")

    # B=5 corollary lower bound on Pr(Z=5).
    check(((F(33, 20) - 2) ** 2 + F(1, 3)) / 6 == F(547, 7200), "B=5 m=33/20 bound mismatch")
    check(((F(2) - 2) ** 2 + F(1, 3)) / 6 == F(1, 18), "B=5 m=2 bound mismatch")

    # Variable-interval exclusive region identity: |[-l/2, l/2] \ [b-l/2, b+l/2]| = min(b, l).
    for ell in (F(0), F(1, 5), F(1, 2), F(1), F(2), F(7, 3)):
        for b in (F(0), F(1, 4), F(1, 2), F(1), F(3)):
            dl = interval_diff_len(-ell / 2, ell / 2, b - ell / 2, b + ell / 2)
            dr = interval_diff_len(b - ell / 2, b + ell / 2, -ell / 2, ell / 2)
            expected = min(b, ell)
            check(dl == expected and dr == expected, f"var-len diff failed at {(ell, b)}")

    # Discrete variable-length mixture of mean m=3/2 attains u(b)=1/3.
    atoms = [(F(2), F(1, 4)), (F(1, 2), F(2))]  # (weight, length)
    m_mix = sum(w * ell for w, ell in atoms)
    check(m_mix == F(3, 2), "mixture mean mismatch")
    # For b in [0, 1/4], u(b) = (5/2)*b; hits 1/3 at b = 2/15 < 1/4.
    b_star = F(2, 15)
    u_star = sum(w * min(b_star, ell) for w, ell in atoms)
    check(b_star < F(1, 4) and u_star == F(1, 3), "mixture u(b*) != 1/3")


def test_thm_w37a_burst_bridge():
    # Scaled-error interval difference |[-1,1] \ ([-1,1]-delta)| = 2*min(1, delta/2).
    for delta in (F(0), F(1, 4), F(1), F(2), F(3), F(5)):
        d_left = interval_diff_len(F(-1), F(1), F(-1) - delta, F(1) - delta)
        d_right = interval_diff_len(F(-1) - delta, F(1) - delta, F(-1), F(1))
        expected = 2 * min(F(1), delta / 2)
        check(d_left == expected and d_right == expected, f"scaled diff failed at {delta}")

    # Cubic bound f(y) = (1-y)y^2 + (1-2y)/3, y = 2 - m in [0, 1/2).
    def f_y(y):
        return (1 - y) * y * y + (1 - 2 * y) * F(1, 3)

    check(f_y(F(0)) == F(1, 3), "f(0) != 1/3")
    check(f_y(F(1, 2)) == F(1, 8), "f(1/2) != 1/8")

    # Exact degree-3 derivative verification on 4 distinct nodes.
    def fp_y(y):
        return 2 * y - 3 * y * y - F(2, 3)

    for y in (F(0), F(1, 4), F(1, 3), F(1, 2)):
        check(fp_y(y) == -3 * (y - F(1, 3)) ** 2 - F(1, 3), f"f' mismatch at y={y}")
        check(fp_y(y) <= -F(1, 3), f"f' not <= -1/3 at y={y}")

    # Exact global monotonicity factorization f(y1)-f(y2) >= (y2-y1)/3 for all y1 < y2.
    samples = (F(0), F(1, 10), F(1, 4), F(1, 3), F(2, 5), F(1, 2), F(1))
    for i, y1 in enumerate(samples):
        for y2 in samples[i + 1:]:
            a = y1 - F(1, 3)
            b = y2 - F(1, 3)
            quad = a * a + a * b + b * b + F(1, 3)
            check(f_y(y1) - f_y(y2) == (y2 - y1) * quad, "monotonicity factorization failed")
            check(quad == (a + b / 2) ** 2 + F(3, 4) * b * b + F(1, 3), "SOS check failed")
            check(f_y(y1) - f_y(y2) >= F(1, 3) * (y2 - y1), "slope lower bound failed")

    # Exact finite-set event sweeps for Q_N, p_N, zero-center bound, and Z_distinct <= Z_all.
    for speeds, n_val in (([1, 2], 3), ([2, 4], 3), ([1, 2, 3], 4), ([2, 3, 5, 7], 5), ([2, 4, 6], 4)):
        q_d, q_a, p_miss, p_zero = exact_rational_q_n(speeds, n_val, drop_zero=False)
        q_d0, _, _, p_zero0 = exact_rational_q_n(speeds, n_val, drop_zero=True)
        check(q_d <= q_a, "Q_distinct > Q_all")
        check(q_d0 <= q_d, "dropping zero increased Q")
        check(p_zero <= F(2, n_val), f"Pr(0 hit)={p_zero} > 2/{n_val}")
        check(p_zero0 == 0, "dropped zero still hit")
        if speeds == [1, 2] and n_val == 3:
            check(q_d == 0 and p_miss == 0, "{1,2} at N=3 should have Q=0, p_3=0")
        if speeds == [2, 4] and n_val == 3:
            check(q_d == 0 and p_miss == 0, "{2,4} at N=3 should have Q=0, p_3=0")


def test_thm_w37a_energy_burst():
    # Bound g(r, a) = a*(r-2)^2 + max(2a-1, 0)/3 > 0 for r in (1, 2], a in [r-1, 1].
    def g_ra(r, a):
        return a * (r - 2) ** 2 + max(2 * a - 1, F(0)) * F(1, 3)

    for r in (F(101, 100), F(6, 5), F(3, 2), F(7, 4), F(2)):
        a_lo = r - 1
        for a in (a_lo, (a_lo + 1) / 2, F(1)):
            if a > 1:
                continue
            val = g_ra(r, a)
            check(val > 0, f"energy bound not strictly positive at r={r}, a={a}")
            # Exact recombination check for every feasible p11 in [max(2a-1,0), a].
            for p11 in (max(2 * a - 1, F(0)), a):
                p10 = a - p11
                p01 = a - p11
                recomb = p11 * ((r - 2) ** 2 + F(1, 3)) + F(1, 2) * (p10 + p01) * (r - 2) ** 2
                check(recomb == a * (r - 2) ** 2 + p11 * F(1, 3), "energy recomb mismatch")
                check(recomb >= val, "energy recomb below lower bound")
    check(g_ra(F(2), F(1)) == F(1, 3), "r=2, a=1 should give 1/3")
    # Negative control: r=1, a=0 gives 0.
    check(g_ra(F(1), F(0)) == 0, "negative control r=1, a=0 should vanish")


def main():
    test_obj_w37a_burst()
    test_thm_w37a_two_time()
    test_thm_w37a_clock_burst()
    test_thm_w37a_burst_bridge()
    test_thm_w37a_energy_burst()
    print(
        "PASS wave38a: OBJ_W37A_BURST, THM_W37A_TWO_TIME, THM_W37A_CLOCK_BURST, "
        "THM_W37A_BURST_BRIDGE, THM_W37A_ENERGY_BURST (exact int/Fraction + negative controls)"
    )


if __name__ == "__main__":
    main()
