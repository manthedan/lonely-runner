"""Independent Wave 44A exact verifier and adversarial audit for Wave 43C."""
from fractions import Fraction as F
from math import comb, factorial


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def curve(t, d):
    return 1 + sum(
        F((-2) ** j, factorial(j)) * max(F(0), t - (j - 1) * d) ** j
        for j in range(1, 2 + int(t // d))
    )


def curve_deriv_d(t, d):
    return sum(
        F((-2) ** j * (-(j - 1)), factorial(j - 1))
        * max(F(0), t - (j - 1) * d) ** (j - 1)
        for j in range(2, 2 + int(t // d))
    )


def delay_seq(k, h, n):
    q = F(2, k)
    p = [F(1)]
    for i in range(1, n + 1):
        p.append(p[-1] - q * p[max(0, i - h)])
    return p


def subtract_interval(segs, a, b):
    out = []
    for l, r in segs:
        if b <= l or a >= r:
            out.append((l, r))
        else:
            if l < a:
                out.append((l, a))
            if b < r:
                out.append((b, r))
    return out


def exact_survivor_measure(speeds, phases, k, start, end):
    segs = [(start, end)]
    half_q = F(1, k + 1)
    for w, alpha in zip(speeds, phases):
        m_min = int((w * start - alpha - half_q) // 1) - 1
        m_max = int((w * end - alpha + half_q) // 1) + 1
        for m in range(m_min, m_max + 1):
            a = (m + alpha - half_q) / w
            b = (m + alpha + half_q) / w
            segs = subtract_interval(segs, a, b)
    return sum((r - l for l, r in segs), F(0)), len(segs)


def delay_bound(speeds, k, h, width=None):
    n = len(speeds)
    q = F(2, k)
    p = delay_seq(k, h, n)
    if any(x <= 0 for x in p):
        return None
    if width is None:
        errs = [
            q * sum((F(speeds[j], speeds[i - 1]) for j in range(i - h)), F(0))
            for i in range(1, n + 1)
        ]
    else:
        errs = [
            q / (width * speeds[i - 1])
            * (1 + sum((width * speeds[j] + 2 for j in range(i - h)), F(0)))
            for i in range(1, n + 1)
        ]
    return p[n] - sum(errs, F(0))


def audit_delay():
    # Exact recurrence, gap-compression binomial formula, and impulse response
    for k in range(2, 31):
        q = F(2, k)
        for h in range(1, k + 2):
            p = delay_seq(k, h, k)
            surv = [F(1)]
            res = []
            for i in range(1, k + 1):
                binom_val = 1 + sum(
                    (-q) ** j * comb(i - (h - 1) * (j - 1), j)
                    for j in range(1, 2 + (i - 1) // h)
                )
                check(p[i] == binom_val, f"binom mismatch k={k} h={h} i={i}")
                r_i = F((i * 3 + h) % 7 - 3, 97)
                res.append(r_i)
                surv.append(surv[-1] - q * surv[max(0, i - h)] + r_i)
                imp = p[i] + sum(
                    r * p[max(0, i - j - h)] for j, r in enumerate(res)
                )
                check(surv[i] == imp, f"impulse mismatch k={k} h={h} i={i}")

    # k=1 vacuousness
    check(delay_seq(1, 1, 1)[1] == F(-1), "k=1 should give P_1=-1")

    # Adversarial exact interval-union replay on shifted circle and interval
    circle_cases = [
        ([1, 5, 25, 125], [F(0), F(1, 3), F(1, 7), F(2, 5)], 10, 1),
        ([1, 5, 25, 125], [F(0), F(1, 3), F(1, 7), F(2, 5)], 10, 2),
        ([1, 2, 10, 20, 100], [F(1, 11), F(3, 13), F(5, 17), F(7, 19), F(2, 23)], 12, 2),
        ([1, 2, 3, 4, 5], [F(0), F(1, 2), F(1, 3), F(1, 4), F(1, 5)], 11, 2),
        ([1, 3, 9, 27], [F(1, 100), F(2, 100), F(3, 100), F(4, 100)], 9, 2),
        ([2, 3, 5, 7], [F(1, 2), F(1, 3), F(1, 5), F(1, 7)], 9, 1),
    ]
    for speeds, phases, k, h in circle_cases:
        meas, ncomp = exact_survivor_measure(speeds, phases, k, F(0), F(1))
        check(ncomp <= sum(speeds) + 1, "circle component bound failed")
        lb = delay_bound(speeds, k, h, width=None)
        check(lb is None or meas >= lb, "circle delay lower bound violated")

    interval_cases = [
        ([15, 60, 240], [F(0), F(1, 5), F(3, 7)], 10, 1, F(1, 11), F(2, 11)),
        ([15, 60, 240], [F(1, 2), F(1, 3), F(1, 4)], 10, 2, F(1, 11), F(2, 11)),
        ([6, 7, 30, 31], [F(0), F(1, 2), F(1, 3), F(2, 3)], 12, 2, F(1, 13), F(2, 13)),
        ([10, 11, 12], [F(0), F(0), F(0)], 7, 1, F(1, 8), F(2, 8)),
    ]
    for speeds, phases, k, h, start, end in interval_cases:
        width = end - start
        meas_abs, ncomp = exact_survivor_measure(speeds, phases, k, start, end)
        check(ncomp <= 1 + sum(width * w + 2 for w in speeds), "interval component bound failed")
        lb = delay_bound(speeds, k, h, width=width)
        check(lb is None or meas_abs / width >= lb, "interval delay lower bound violated")
    print("THM_W43C_DELAY OK")


def audit_windows():
    d1 = F(21, 100)
    mesh1 = [curve(d1 * i, d1) for i in range(1, 1 + int(F(1) // d1))] + [curve(F(1), d1)]
    check(all(v > F(1, 2000) for v in mesh1), "d=21/100 mesh failed")
    check(mesh1[-1] == F(9695837, 18750000000), "exact F_0.21(1) mismatch")
    check(mesh1[-1] - F(1, 2000) == F(320837, 18750000000), "exact margin mismatch")

    # Sharpness checks around d=0.21 and d=0.30
    check(curve(F(1), F(211, 1000)) == F(-111236064773, 312500000000000), "F_0.211(1) mismatch")
    check(curve(F(1), F(21001, 100000)) > F(1, 2000), "d=0.21001 should exceed 1/2000")
    check(curve(F(1), F(21002, 100000)) < F(1, 2000), "d=0.21002 should be below 1/2000")
    check(curve_deriv_d(F(1), d1) == F(-8161207, 9375000), "dF_d(1)/dd mismatch")

    # Verify first-order O(1/k) coefficient identity c1(theta) = (1/2 - theta)(-dF_d/dd)
    dp = curve_deriv_d(F(1), d1)
    for theta in [F(0), F(1, 2), F(79, 100), F(99, 100)]:
        c1 = sum(
            F((-2) ** j, factorial(j))
            * (1 - (j - 1) * d1) ** (j - 1)
            * sum((j - 1) * (1 - theta) - r for r in range(j))
            for j in range(1, 6)
        )
        check(c1 == (F(1, 2) - theta) * (-dp), f"c1 identity failed at theta={theta}")

    # Confirm small-k ceiling oscillation on non-multiples of 100
    check(delay_seq(301, (21 * 301 + 99) // 100, 301)[301] < 0, "P_301 should be negative")
    p501 = delay_seq(501, (21 * 501 + 99) // 100, 501)[501]
    check(F(0) < p501 < F(1, 2000), "P_501 should sit in (0, 1/2000)")

    d2 = F(3, 10)
    end2 = F(11, 20)
    mesh2 = [curve(d2 * i, d2) for i in range(1, 1 + int(end2 // d2))] + [curve(end2, d2)]
    check(mesh2 == [F(2, 5), F(1, 40)], "d=3/10 mesh mismatch")
    check(min(mesh2) > F(1, 50), "d=3/10 bound mismatch")
    check(curve(end2, F(31, 100)) == F(19, 1250), "F_0.31(11/20) mismatch")
    check(F(19, 1250) < F(1, 50), "d=0.31 should drop below 1/50")
    print("THM_W43C_WINDOWS OK")


def audit_mixed():
    # Exact check of explicit mixed-growth construction with denominator clearing
    e_lb = sum((F(1, factorial(j)) for j in range(25)), F(0))
    for k in [20, 40, 60, 100]:
        u_ceil = 2
        log_ceil = 1
        while e_lb ** log_ceil < k:
            log_ceil += 1
        r1 = F(k + u_ceil, k)
        r2 = F(k + 4 * log_ceil, k)
        p_len = 9 * k // 20
        t_len = 11 * k // 20
        vals = [r1 ** i for i in range(p_len)] + [k * r2 ** i for i in range(t_len)]
        denom = k ** (t_len - 1)
        check(all(denom % v.denominator == 0 for v in vals), "denominator failed to clear")
        ints = [v.numerator * (denom // v.denominator) for v in vals]
        check(len(ints) == k, "wrong length")
        check(all(ints[i] < ints[i + 1] for i in range(k - 1)), "not strictly increasing")
        a = ints[0]
        omitted = [x for x in ints if 2 * x <= k * a]
        check(len(omitted) == p_len, "omitted count mismatch")
        # Verify strict safety on open interval (1/((k+1)a), 2/((k+1)a)) endpoints
        lo = F(1, (k + 1) * a)
        hi = F(2, (k + 1) * a)
        for v in omitted:
            check(lo * v >= F(1, k + 1), "left endpoint unsafe")
            check(hi * v <= F(k, k + 1), "right endpoint unsafe")
        # Verify normalized reciprocal sum bound
        width = hi - lo
        tail = ints[p_len:]
        rec_sum = sum((F(1, 1) / (width * v) for v in tail), F(0))
        bound = F(2 * (k + 1), k) * (1 + F(k, u_ceil))
        check(rec_sum < bound, "reciprocal sum bound violated")
        # Verify tail window ratio against k for k >= 40
        h = (3 * k + 9) // 10
        if k >= 40:
            min_win = min(F(tail[i], tail[i - h]) for i in range(h, t_len))
            check(min_win > k, f"window ratio <= k at k={k}")
    # Check k=10000 log lower bound for (1 + 4*ceil(ln k)/k)^(3k/10) / k
    k = 10000
    log_ceil = 1
    while e_lb ** log_ceil < k:
        log_ceil += 1
    x = F(4 * log_ceil, k)
    margin_ln = (3 * k // 10) * (x - x * x / 2) - log_ceil
    check(margin_ln > F(1), "k=10000 tail window log margin too small")
    print("THM_W43C_MIXED OK")


def audit_barrier():
    # Construct full explicit s=4 packing set and check every claimed property directly
    s = 4
    m = 2 ** (s * s)
    k = 5 * s * m
    # Verify block bounds, strict ordering, minimum ratio, dyadic band cap
    block_bounds = []
    for j in range(5 * s):
        scale = 3 ** j * (1 if j < 2 * s else k * k)
        lo = scale * m
        hi = scale * (2 * m - 1)
        block_bounds.append((lo, hi))
    check(all(block_bounds[j][1] < block_bounds[j + 1][0] for j in range(5 * s - 1)), "blocks overlap")
    # Dyadic band cap: any j3 >= j1 + 2 has lo_3 > 2 * hi_1
    for j1 in range(5 * s - 2):
        check(block_bounds[j1 + 2][0] > 2 * block_bounds[j1][1], "dyadic band hit >=3 blocks")
    # Omitted cluster check (only first 2s blocks <= k*a/2)
    a = block_bounds[0][0]
    check(2 * block_bounds[2 * s - 1][1] <= k * a, "cluster 1 not omitted")
    check(2 * block_bounds[2 * s][0] > k * a, "cluster 2 wrongly omitted")

    # Parametric exact checks for s in 4..25
    for s in range(4, 26):
        m = 2 ** (s * s)
        k = 5 * s * m
        check(k % 20 == 0, "k not divisible by 20")
        check(F(1, 2 * m - 2) > F(2 * s, k), "within-block gap failed")
        check(F(3 * m, 2 * m - 1) > F(3, 2), "inter-block gap failed")
        check(F(3, 2) > 1 + F(2 * s, k), "inter-block gap below 1+2s/k")
        check(2 * 3 ** (2 * s) < k // 2, "cluster 1 span >= k/2")
        check(2 * 3 ** (3 * s) < k, "cluster 2 span >= k")
        # Delay failure check (last k/20 indices and full tail for h = k//2 - 1)
        h = k // 2 - 1
        n_tail = 3 * k // 5
        last20 = F(2, k) * (k // 20) ** 2 / (2 * 3 ** (3 * s))
        check(last20 == F(k, 400 * 3 ** (3 * s)), "last20 identity mismatch")
        check((last20 > 1) == (s >= 6), f"last20 threshold mismatch at s={s}")
        full_cnt = (n_tail - h) * (n_tail - h + 1) // 2
        full_tail = F(2 * full_cnt, k * 2 * 3 ** (3 * s))
        if s in (4, 5):
            check(full_tail < 1, f"expected full_tail < 1 at s={s}")
        else:
            check(full_tail > 1, f"expected full_tail > 1 at s={s}")
        # Inductive growth ratio k_{s+1}/k_s > 27 guarantees all s>=4
        k_next = 5 * (s + 1) * 2 ** ((s + 1) ** 2)
        check(k_next > 27 * k, "inductive ratio failed")
        # Short-relation density bound (zero coordinates allowed, vector count)
        rel_lb = F(5 * s * comb(m, 3), comb(k, 3)) * (F((k + 1) ** 3, 6 * m * k + 1) - 1)
        check(rel_lb > F(33, 1250) * F(k, s), "33/1250 * k/s lower bound failed")
        check(rel_lb > F(1, 30), "failed to beat 1/30 cutoff")
    # Small exact pigeonhole spot check on triple (m, m+1, m+2) with small k_test=30
    m_t, k_t = 16, 30
    dots = {}
    for c0 in range(k_t + 1):
        for c1 in range(k_t + 1):
            for c2 in range(k_t + 1):
                val = c0 * m_t + c1 * (m_t + 1) + c2 * (m_t + 2)
                dots[val] = dots.get(val, 0) + 1
    check(max(dots.keys()) <= 6 * m_t * k_t, "dot product exceeded 6mk")
    check(max(dots.values()) - 1 >= F((k_t + 1) ** 3, 6 * m_t * k_t + 1) - 1, "pigeonhole failed")
    print("BARRIER_W43C_PACK OK")


def main():
    audit_delay()
    audit_windows()
    audit_mixed()
    audit_barrier()
    print("ALL WAVE 44A CHECKS PASSED")


if __name__ == "__main__":
    main()
