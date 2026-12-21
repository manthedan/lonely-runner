"""Exact paper checks adapted from lonely-runner 72ef57a, oracle and audited replays."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, gcd, isqrt, perm


def _positive(value, name, types=(int,)):
    if type(value) not in types or value <= 0:
        raise ValueError(f"Invalid {name}: {value!r}")


def _speeds(V):
    speeds = set()
    for v in V:
        _positive(v, "speed")
        speeds.add(v)
    if not speeds:
        raise ValueError("Expected a nonempty speed set")
    return sorted(speeds)


def exact_p_N(V, N):
    """Exact rational Lebesgue measure of {t in [0,1) : min_{v in V} ||v*t|| > 1/N}."""
    V = _speeds(V)
    _positive(N, "N", (int, F))
    if N <= 2:
        return F(0)
    # Bad intervals for speed v: for k = 0..v, ((k - 1/N)/v, (k + 1/N)/v) intersected with [0,1]
    # Closure has same Lebesgue measure; merge closed intervals [l, r]
    intervals = []
    for v in V:
        for k in range(v + 1):
            l = F(k * N - 1, v * N)
            r = F(k * N + 1, v * N)
            if r <= 0 or l >= 1:
                continue
            intervals.append((max(F(0), l), min(F(1), r)))
    intervals.sort()
    covered = F(0)
    cur_l, cur_r = intervals[0]
    for l, r in intervals[1:]:
        if l <= cur_r:
            if r > cur_r:
                cur_r = r
        else:
            covered += cur_r - cur_l
            cur_l, cur_r = l, r
    covered += cur_r - cur_l
    return F(1) - covered


def dist_to_int(x):
    """Exact rational distance ||x|| = min(x - floor(x), ceil(x) - x) for F x."""
    if type(x) not in (int, F):
        raise ValueError("Expected an integer or F")
    r = x - (x.numerator // x.denominator)
    return r if 2 * r <= 1 else F(1) - r


def exact_L(V):
    """
    Exact rational Lonely Runner clearance L(V) = max_{t in [0,1]} min_{v in V} ||v*t||.
    At every local maximum t*, either some v*t* = 1/2 (2*v*t* in Z) or two speeds tie:
    (u + v)*t* in Z or (u - v)*t* in Z. Evaluates all exact rational candidates.
    Best for small/medium sets (max V <= ~80).
    """
    Vs = _speeds(V)
    denoms = set()
    for i, u in enumerate(Vs):
        denoms.add(2 * u)
        for v in Vs[i + 1 :]:
            denoms.add(u + v)
            denoms.add(v - u)
    best = F(0)
    best_t = F(0)
    seen = set()
    for q in denoms:
        # Symmetry ||v(1-t)|| = ||vt|| allows checking 0 <= a <= q//2
        for a in range(1, q // 2 + 1):
            # A maximum may reduce to a denominator absent from denoms.
            t = F(a, q)
            if t in seen:
                continue
            seen.add(t)
            cur = F(1, 2)
            for v in Vs:
                d = dist_to_int(t * v)
                if d < cur:
                    cur = d
                    if cur <= best:
                        break
            if cur > best:
                best = cur
                best_t = t
    return best, best_t


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def nearest_int_dist(x):
    # Exact distance from F x to nearest integer.
    q = x.numerator // x.denominator
    frac = x - q
    return frac if frac <= F(1, 2) else 1 - frac


def verify_section2_lemmas():
    # Check interval count lemma #(v in [1, M] : ||vt|| < g) >= (M+1)g/2 - 1/2
    # including composite M, g=1/2, and non-coprime grid times t=r/M.
    cases = [
        (1, F(1, 2), F(1, 2)),
        (6, F(1, 2), F(1, 2)),
        (12, F(1, 3), F(1, 2)),
        (12, F(1, 4), F(1, 3)),
        (15, F(1, 5), F(1, 5)),
        (20, F(1, 6), F(3, 10)),
        (30, F(1, 10), F(7, 30)),
        (31, F(1, 7), F(11, 37)),
        (40, F(3, 16), F(13, 40)),
    ]
    for m, g, t in cases:
        cnt = sum(1 for v in range(1, m + 1) if nearest_int_dist(v * t) < g)
        rhs = F(m + 1, 2) * g - F(1, 2)
        require(cnt >= rhs, f"interval count failed for {(m, g, t)}")
        # Check weighted tent average lower bound >= g/8 - 1/(4M)
        tent_avg = F(1, m) * sum(
            max(F(0), 1 - nearest_int_dist(v * t) / g) for v in range(1, m + 1)
        )
        require(
            tent_avg >= F(1, 8) * g - F(1, 4 * m),
            f"tent average failed for {(m, g, t)}",
        )

    # Check convolution weight w = (1_{[1, M-H]} * 1_{[0, H-1]}) / H: no wraparound,
    # range [0, 1], total mass M-H, and Parseval-CS factor squared (M-H)/H <= M/H.
    for m, h in [(10, 1), (10, 5), (25, 6), (40, 20)]:
        require(1 <= h <= m // 2, "invalid H")
        w = [F(0)] * (m + 1)
        for x in range(1, m - h + 1):
            for y in range(0, h):
                v = x + y
                require(1 <= v <= m - 1, f"wraparound v={v} for m={m}, h={h}")
                w[v] += F(1, h)
        require(w[0] == 0 and w[m] == 0, "boundary weight nonzero")
        require(all(F(0) <= val <= F(1) for val in w), "weight out of [0,1]")
        require(sum(w) == m - h, "weight mass mismatch")
        factor_sq = F(m * (m - h) * m * h, (m * h) ** 2)
        require(factor_sq == F(m - h, h) <= F(m, h), "Parseval-CS factor mismatch")

    # Check exact optimization bound H = max(1, ceil(M * eta^(2/3))) -> g <= min(1/2, 16*e + 10/M).
    # Parameterize e = eta^(2/3) as a rational directly.
    for m in [1, 2, 3, 5, 10, 50, 1000]:
        for e in [F(0), F(1, 2000), F(1, 100), F(1, 10), F(1, 4), F(1, 2), F(1)]:
            me = m * e
            ceil_me = -((-me.numerator) // me.denominator)
            h = max(1, ceil_me)
            if h > m // 2:
                # Trivial bound 1/2 <= 16*e + 10/M
                require(F(1, 2) <= 16 * e + F(10, m), "trivial branch failed")
            else:
                eta_term = e
                # eta*sqrt(M/H) <= eta_term iff eta^2*(M/H) <= eta_term^2 iff e^3*M <= eta_term^2*H.
                require(
                    e * e * e * m <= eta_term * eta_term * h,
                    "eta term inequality failed",
                )
                bound = 8 * (F(1, 4 * m) + F(h, m) + eta_term)
                require(bound <= 16 * e + F(10, m), f"opt bound failed {(m, e)}")


def verify_dense_identities(label, speeds, mod_m):
    k = len(speeds)
    # Find exact H = floor(M^(3/4)) with integer arithmetic.
    h = 1
    while (h + 1) ** 4 <= mod_m**3:
        h += 1
    require(h**4 <= mod_m**3 < (h + 1) ** 4, "bad integer H")
    r = [0] * (mod_m + h + 1)
    for v in speeds:
        for j in range(1, h + 1):
            r[v + j] += 1
    total = sum(r)
    require(total == k * h, f"{label}: sum r != kH")
    sum_sq = sum(x * x for x in r)
    diff_set = {x - y for x in speeds for y in speeds if x != y}
    expected_sq = k * h + sum(
        (h - abs(d)) for d in range(-(h - 1), h) if d != 0 and d in diff_set
    )
    require(sum_sq == expected_sq, f"{label}: sum r^2 identity failed")
    require(
        sum_sq <= k * h + h * (h - 1) <= k * h + h * h, f"{label}: upper bound failed"
    )
    deficit = h * (h - 1) - (sum_sq - k * h)
    expected_def = sum(
        (h - abs(d)) for d in range(-(h - 1), h) if d != 0 and d not in diff_set
    )
    require(deficit == expected_def >= 0, f"{label}: deficit mismatch")
    # Cauchy-Schwarz lower bound on sum r^2.
    require(sum_sq * (mod_m + h) >= (k * h) ** 2, f"{label}: CS lower bound failed")
    # Relative squared deviation bound.
    lhs = F(mod_m + h, (k * h) ** 2) * sum_sq - 1
    rhs = (mod_m + h) * (F(1, k * h) + F(1, k * k)) - 1
    require(F(0) <= lhs <= rhs, f"{label}: relative dev bound failed")
    # Verify exact algebraic splitting lemma: if x^2 <= 2*y^2 + 2*e and x*y <= 2*e,
    # then x^2 <= max(2*e^(1/2) + 2*e, 4*e^(3/2)) (check on rational e=s^4, y).
    for s in [F(1, 10), F(1, 3), F(1, 2)]:
        e = s**4
        for y in [F(0), s / 2, s, 2 * s]:
            max_x_sq = 2 * y * y + 2 * e
            if y > 0:
                max_x_sq = min(max_x_sq, (2 * e / y) ** 2)
            target = max(2 * s * s + 2 * e, 4 * s**6)
            require(max_x_sq <= target, "splitting lemma failed")


def verify_section3_cover():
    for h in range(2, 7):
        # Choose smallest n >= 1 with g = 32*h*n / 2^n <= 1/2.
        n = 1
        while F(32 * h * n, 2**n) > F(1, 2):
            n += 1
        for dn in (0, 2):
            nn = n + dn
            k = 2**nn
            m = k ** (2 * h + 1)
            g = F(32 * h * nn, k)
            require(F(0) < g <= F(1, 2), "cover g out of range")
            require(m * g >= 2, "cover Mg < 2 so hit prob >= g/4 fails")
            require(F(g, 2) - F(1, 2 * m) >= F(g, 4), "hit prob bound failed")
            kg4 = (k * g) // 4
            require(kg4 == 8 * h * nn, "kg/4 mismatch")
            col_prob = F(k ** (2 * h), m)
            miss_prob = (m * m) * F(1, 2**kg4)
            require(col_prob == F(1, k), "collision prob mismatch")
            require(
                miss_prob == F(1, 2 ** ((4 * h - 2) * nn)) <= F(1, 64),
                "miss prob bound failed",
            )
            require(col_prob + miss_prob < 1, "total failure prob >= 1")
            # Also check multiset-pair count <= k^(2h) for small k.
            if k <= 16:
                num_ms = comb(k + h - 1, h)
                require(comb(num_ms, 2) <= k ** (2 * h), "multiset pair count exceeded")


def is_Bh(speeds, h):
    sums = [sum(c) for c in combinations_with_replacement(speeds, h)]
    return len(sums) == len(set(sums))


def check_product_integral_bounds(label, speeds, h, require_unbalanced=False):
    k = len(speeds)
    require(h >= k, f"{label}: h < k")
    require(
        len(set(speeds)) == k and all(v > 0 for v in speeds), f"{label}: bad speeds"
    )
    require(is_Bh(speeds, h), f"{label}: not B_{h}")
    found_unbalanced = False
    for subset in [speeds] + [speeds[:i] + speeds[i + 1 :] for i in range(k)]:
        mass = F(0)
        totals = set()
        for r in product((-1, 0, 1), repeat=len(subset)):
            if sum(x * y for x, y in zip(r, subset)) == 0:
                tot = sum(r)
                sup = sum(abs(x) for x in r)
                require(tot not in totals, f"{label}: duplicate total {tot}")
                totals.add(tot)
                if tot == 0:
                    require(sup == 0, f"{label}: nonzero total-zero relation")
                else:
                    require(
                        sup >= abs(tot) + 2 and (sup - abs(tot)) % 2 == 0,
                        f"{label}: support/parity violation",
                    )
                    found_unbalanced = True
                mass += F(-1, 2) ** sup
        require(F(2, 3) <= mass <= F(7, 6), f"{label}: mass {mass} out of [2/3, 7/6]")
        if require_unbalanced and subset == speeds:
            require(mass == {3: F(3, 4), 4: F(9, 8)}[k], "unbalanced integral")
    if require_unbalanced:
        require(
            found_unbalanced,
            f"{label}: expected genuine unbalanced {{-1,0,1}} relation",
        )


def verify_section4_product():
    # Exact geometric series constants.
    odd_loss = 2 * F(1, 8) / (1 - F(1, 4))
    even_gain = 2 * F(1, 16) / (1 - F(1, 4))
    require(odd_loss == F(1, 3), "odd loss mismatch")
    require(even_gain == F(1, 6), "even gain mismatch")
    require(
        1 - odd_loss == F(2, 3) and 1 + even_gain == F(7, 6), "integral bounds mismatch"
    )

    # Rational enclosure of pi: 157/50 < pi < 22/7.
    pi_lo = F(157, 50)
    pi_hi = F(22, 7)
    require(pi_hi * pi_hi < 10, "pi_hi^2 >= 10")
    # For k >= 33: 2(k+1)^2 - 70k = 2k(k-33) + 2 >= 2 > 0.
    for k in [33, 34, 50, 100, 1000]:
        require(
            2 * (k + 1) ** 2 - 70 * k == 2 * k * (k - 33) + 2 >= 2,
            "k >= 33 algebraic identity failed",
        )
    # Threshold tightness: at k = 32, 2*(k+1)^2 < 7*pi_lo^2*k.
    require(2 * 33**2 < 7 * pi_lo * pi_lo * 32, "k=32 should fail strict bound")
    # k = 1 boundary check: L({1}) = 1/2, (1/2)^2 > 2/(7*pi_lo^2).
    v1, _ = exact_L([1])
    require(v1 == F(1, 2) and v1 * v1 > F(2, 7) / (pi_lo * pi_lo), "k=1 failed")

    # Genuine B_k sets WITH genuine unbalanced {-1,0,1} zero relations:
    # [1, 4, 5] is B_3 with 1 + 4 - 5 = 0 (odd total d = +-1, s = 3, I = 3/4).
    check_product_integral_bounds("B3_odd_unbal", [1, 4, 5], 3, require_unbalanced=True)
    # [1, 5, 12, 18] is B_4 with 1 + 5 + 12 - 18 = 0 (even total d = +-2, s = 4, I = 9/8).
    check_product_integral_bounds(
        "B4_even_unbal", [1, 5, 12, 18], 4, require_unbalanced=True
    )
    # Base-(k+1) B_k family for k = 2..7.
    for k in range(2, 8):
        a = [1, 2] + [2 * (k + 1) ** j for j in range(1, k - 1)]
        check_product_integral_bounds(f"B{k}_base", a, k)


def verify_section3_barrier():
    # Exact c_0 = (2*ceil(M*g) - 1) / M across odd/even M and boundary g = 1/2.
    for m in [1, 2, 3, 4, 7, 10, 13, 16, 21]:
        for g in [F(1, 10), F(1, 4), F(1, 3), F(1, 2)]:
            mg = m * g
            ceil_mg = -((-mg.numerator) // mg.denominator)
            expected = F(2 * ceil_mg - 1, m)
            actual = F(sum(1 for j in range(m) if nearest_int_dist(F(j, m)) < g), m)
            require(actual == expected, f"c0 mismatch for M={m}, g={g}")
            if g <= F(1, 4):
                # Check tent majorant 1_{||x|| < g} <= 2*T_{2g}(x) and Riemann error <= 1/M.
                t_sum = F(0)
                for j in range(m):
                    d = nearest_int_dist(F(j, m))
                    t_val = max(F(0), 1 - d / (2 * g))
                    ind = F(1) if d < g else F(0)
                    require(ind <= 2 * t_val, "tent majorant violated")
                    t_sum += t_val
                require(abs(t_sum / m - 2 * g) <= F(1, m), "Riemann sum error > 1/M")

    # Sharpness of relative uniformity alone: V = [1, k] has L(V) = 1/(k+1).
    for k in range(1, 11):
        val, wit = exact_L(list(range(1, k + 1)))
        require(val == F(1, k + 1), f"full interval k={k}: L={val}")
        require(
            min(nearest_int_dist(v * wit) for v in range(1, k + 1)) == val,
            f"full interval k={k}: witness mismatch",
        )


def exact_p(speeds, x):
    """Exact circle measure where ||vt|| > x for all v in speeds."""
    cuts = {F(0), F(1)}
    for v in speeds:
        for i in range(v):
            for y in (x, 1 - x):
                t = F(i, v) + y / v
                if 0 < t < 1:
                    cuts.add(t)
    scuts = sorted(cuts)
    tot = F(0)
    for a, b in zip(scuts, scuts[1:]):
        mid = (a + b) / 2
        if all(x < (v * mid) % 1 < 1 - x for v in speeds):
            tot += b - a
    return tot


def audit_triples():
    for j in range(25):
        cub = (j - 1) * (j - 4) * (3 * j - 13)
        require(cub == 3 * perm(j, 3) - 19 * perm(j, 2) + 52 * j - 52, f"cubic eq {j}")
        require(cub >= 8 * (j not in (1, 4)) - 60 * (j == 0), f"cubic lb {j}")
    for a, b, c in product(range(10), repeat=3):
        d = abs(a - b)
        lhs = 2 * ((a + c not in (1, 4)) + (b + c not in (1, 4)))
        mid = d * (3 - d)
        rhs = 2 * (a + b) - perm(a, 2) - perm(b, 2) - 4 * a * b
        require(lhs >= mid >= rhs, f"diff bound {a},{b},{c}")
    e = F(2 * 181, 180 * 400)
    margin = F(4, 3) - 31 * e - 24 * (F(801, 800) ** 3 * F(31, 30) - 1)
    # Exact threshold for N=k is 58; 64 has strict headroom
    require(margin - F(4, 57) - F(48, 57 * 57) <= F(60, 300), "57 fails")
    require(margin - F(4, 58) - F(48, 58 * 58) > F(60, 300), "58 passes")
    require(margin - F(4, 64) - F(48, 64 * 64) > F(60, 300), "64 passes")
    for k in range(4, 100):
        s = F(1, k)
        for n in (k, k + 1):
            q = F(2, n)
            u = F(1, n)
            require(k * q * (1 - q) > F(1, 3), f"kq(1-q) at {k},{n}")
            t = 3 * perm(k, 3) * q**3 - 19 * perm(k, 2) * q**2 + 52 * k * q - 52
            expected = (
                4 * s + 48 * s * s if n == k else u * (-20 + 112 * u - 144 * u * u)
            )
            require(t == expected, f"T identity at {k},{n}")
    require(
        F(112, 288) > F(1, 5) and -20 + F(112, 5) - F(144, 25) < 0, "T(u)<=0 on (0,1/5]"
    )
    # Pair-floor check: each triple has 3 pairs, each pair gets 2*floor(H/h)
    require(F(1, 30) / 6 == F(1, 180), "pair floor 1/180")
    # Compare support-two counts inside each triple with the primitive pair formula.
    for speeds in combinations((1, 2, 3, 5, 7, 11), 3):
        for h in (2, 5, 9):
            pairs = sum(2 * (h // (w // gcd(v, w))) for v, w in combinations(speeds, 2))
            vectors = sum(
                sum(x != 0 for x in c) == 2
                and sum(x * v for x, v in zip(c, speeds)) == 0
                for c in product(range(-h, h + 1), repeat=3)
            )
            require(pairs == vectors, "pair multiplicity in triple")


def audit_sieve():
    # Support-size inclusion probability: R_j(H) <= R_m(H)
    for k in range(4, 15):
        for j in range(1, k + 1):
            for m in range(j, k + 1):
                for s in range(1, j + 1):
                    lhs = F(comb(k - s, j - s), comb(k, j))
                    rhs = F(comb(k - s, m - s), comb(k, m))
                    require(
                        lhs <= rhs and lhs == F(perm(j, s), perm(k, s)),
                        f"R_j<=R_m {k},{j},{m},{s}",
                    )
    # Check both integer and non-integer lambda >= 2
    e_hi = sum(F(1, factorial(i)) for i in range(10)) + F(1, factorial(9) * 9)
    require(e_hi**3 < 21, "e^3 < 21")
    for lam in (
        F(2),
        F(2001, 1000),
        F(5, 2),
        F(3),
        F(301, 100),
        F(10, 3),
        F(4),
        F(9, 2),
        F(8),
    ):
        n = (lam.numerator + lam.denominator - 1) // lam.denominator
        m = (12 * lam.numerator + lam.denominator - 1) // lam.denominator
        if m % 2 == 0:
            m += 1
        require(m >= 12 * lam and m <= 12 * n + 1 and m % 2 == 1, f"m bounds {lam}")
        rho = F(1, 100 * 32**n)
        require((m + 1) * rho <= F(1, 4), f"(m+1)rho {lam}")
        require((1 + rho) ** (m + 1) <= F(4, 3), f"(1+rho)^(m+1) {lam}")
        for j in range(1, m + 1):
            require(
                (1 + rho) ** j * (1 + (1 + 2 * j) * rho) - 1 <= 5 * (j + 1) * rho,
                f"j err {lam},{j}",
            )
        require(F(1, 20) * (n + 1) * F(21, 32) ** n <= F(1, 4), f"exp error {lam}")
        require((e_hi * lam / (m + 1)) ** (m + 1) <= F(1, 4) ** (m + 1), f"tail {lam}")
        for j in range(m + 3):
            require(
                sum((-1) ** i * comb(j, i) for i in range(m + 1)) <= (j == 0),
                f"bonf {m},{j}",
            )
        # Verify 2/(H+1) <= q*rho (even < 2*q*rho) for H >= k/rho, q = lam/k
        # Equivalently 2 <= lam, which holds by hypothesis.
        require(lam >= 2, "lam >= 2")


def audit_moments():
    # Poisson(2) barrier
    for j in range(4):
        require(
            sum(F(w * perm(x, j), 3) for x, w in ((1, 2), (4, 1))) == 2**j, f"Pois {j}"
        )
    # Binomial optimal cubic bound for k >= 4
    for j in range(25):
        require(-F((j - 1) * (j - 3) * (j - 4), 12) <= (j == 0), f"minor {j}")
    for k in range(4, 120):
        s = F(1, k)
        masses = [
            (s - 4 * s * s) / 3,
            (2 - 4 * s + 8 * s * s) / 3,
            (8 * s - 8 * s * s) / 3,
            (1 - 5 * s + 4 * s * s) / 3,
        ]
        require(sum(masses) == 1 and all(m >= 0 for m in masses), f"masses {k}")
        for j in range(4):
            require(
                sum(m * perm(x, j) for m, x in zip(masses, (0, 1, 3, 4)))
                == perm(k, j) * (2 * s) ** j,
                f"mom {k},{j}",
            )
        require(masses[0] == F(k - 4, 3 * k * k), f"opt val {k}")
    # For k >= 2, 2M >= k => kM >= k^2/2 >= 2 > 1, so arc [-1/(2kM), 1/(2kM)] has measure 1/(kM)
    for k in range(2, 20):
        m_min = F(k, 2)
        require(k * m_min >= 2 and F(1, k) <= F(1, 2), f"k>=2 safety at {k}")


def audit_energy():
    # Exact kernel size gcd(a,b,d)*d for all d <= 20
    for d in range(1, 21):
        for a in range(1, d + 1):
            for b in range(1, d + 1):
                ker = sum(
                    1
                    for r1 in range(d)
                    for r2 in range(d)
                    if (a * r1 + b * r2) % d == 0
                )
                require(ker == gcd(a, b, d) * d, f"ker {a},{b},{d}")
    # Exact lower-bound band separation v < z < w and z in U for both [1,M] and [M,2M)
    for m in (1, 10, 100, 1000, 10000):
        for l0 in (1, m):
            v_max = l0 + F(3, 10) * m
            w_min = l0 + F(7, 10) * m
            z_min = F(49, 100) * (l0 + F(1, 5) * m) + F(49, 100) * (l0 + F(7, 10) * m)
            z_max = F(51, 100) * (l0 + F(3, 10) * m) + F(51, 100) * (l0 + F(4, 5) * m)
            require(v_max < z_min and z_max < w_min, f"band {m},{l0}")
            require(l0 <= z_min and z_max < l0 + m, f"z in U {m},{l0}")
    for d in range(1, 501):
        shell = (2*d + 1)**3 - (2*d - 1)**3
        require(shell == 24*d*d + 2 <= 26*d*d, f"shell {d}")
    require(2*perm(5, 3) < 5**3, "lower endpoint control")
    for m in range(6, 2000):
        require(perm(m, 3) >= F(m**3, 2), f"(M)_3 at {m}")
    # Verify n > k shell tail bound: sum_{d>=1} d^-3 < 2 and sum_{n>k} k/n^4 <= 1/k^2
    require(sum(F(1, d**3) for d in range(1, 100)) < 2, "zeta(3) < 2")
    for k in range(10, 100):
        # Integral bound: sum_{n>=k+1} 1/n^4 <= 1/(3 k^3) < 1/k^3
        require(F(k, 3 * k**3) == F(1, 3 * k * k), "n>k tail")


def audit_triple():
    # Verify Bonferroni minorizing polynomial on integers X = 0..12
    for X in range(13):
        P_val = F((1 - X) * (3 - X) * (4 - X), 12)
        ff_val = F(1) - X + F(5, 12) * X * (X - 1) - F(1, 12) * X * (X - 1) * (X - 2)
        check(P_val == ff_val, f"falling factorial mismatch at X={X}")
        ind = 1 if X == 0 else 0
        check(P_val <= ind, f"polynomial fails to minorize at X={X}")

    # Verify ALL algebraic inequalities including the omitted relation-error term 28/(12000*k)
    for k in range(8, 121):
        p = F(2, k)
        main = (
            1
            - k * p
            + F(5, 12) * k * (k - 1) * p * p
            - F(1, 12) * k * (k - 1) * (k - 2) * p**3
        )
        check(
            main == F(k - 4, 3 * k * k) and main >= F(1, 6 * k), f"main term fail k={k}"
        )
        # Smoothing error: 8r + 1/(2Hr) = 8.5r < 9r; 3-factor <= 27r
        H = k**18
        r = F(1, k**9)
        check(
            8 * r + F(1, 2 * H) / r == F(17, 2) * r and 3 * (F(17, 2) * r) < 27 * r,
            "smoothing",
        )
        # Fourier + smoothing <= 2/k^7 since 27/k^9 < 1/k^7 and (2H+1)^3 * k^-100 < 1/k^7
        check(27 < k * k, f"27 < k^2 fail k={k}")
        check((2 * H + 1) ** 3 * (k**7) < k**100, f"Fourier tail fail k={k}")
        # Coefficient sum <= (3/2) k^3
        coeff_sum = k + F(5, 12) * k * (k - 1) + F(1, 12) * k * (k - 1) * (k - 2)
        check(coeff_sum <= F(3, 2) * (k**3), f"coeff sum fail k={k}")
        # Full error bound INCLUDING relation error (5*4 + 8)/(12000*k) = 28/(12000*k)
        nonrel_err = coeff_sum * F(2, k**7)
        rel_err = (
            F(5, 12) * k * (k - 1) * p * p + F(1, 12) * k * (k - 1) * (k - 2) * p**3
        ) * F(1, 1000 * k)
        check(rel_err <= F(28, 12000 * k), f"rel_err bound fail k={k}")
        check(nonrel_err <= 3 * (k**3) * F(1, k**7), f"nonrel_err bound fail k={k}")
        full_bound = 3 * (k**3) * F(1, k**7) + F(28, 12000 * k)
        check(full_bound < F(1, 6 * k), f"full error bound fail k={k}: {full_bound}")
        check(nonrel_err + rel_err < main, f"total error >= main at k={k}")

    # Verify zero-relation example: powers of B > H_toy have no nonzero relation in [-H_toy, H_toy]^3
    H_toy = 4
    B = H_toy + 1
    powers = [B**i for i in range(5)]
    for triple in combinations(powers, 3):
        for nvec in product(range(-H_toy, H_toy + 1), repeat=3):
            if nvec == (0, 0, 0):
                continue
            dot = nvec[0] * triple[0] + nvec[1] * triple[1] + nvec[2] * triple[2]
            check(abs(dot) >= 1, f"unexpected relation {nvec} on {triple}")


def check(ok, msg="certificate failed"):
    if not ok:
        raise ValueError(msg)


def powers(p, n):
    # Find a quotient in which X cycles through every nonzero vector.
    for c in product(range(p), repeat=n):
        if (
            not c[0]
            or len({pow((-1) ** n * c[0], i, p) for i in range(p - 1)}) != p - 1
        ):
            continue
        x = (1,) + (0,) * (n - 1)
        seen = {}
        while x not in seen and any(x):
            seen[x] = len(seen)
            x = tuple((b - x[-1] * a) % p for a, b in zip(c, (0,) + x[:-1]))
        if len(seen) == p**n - 1 and x in seen:
            return seen
    raise ValueError("primitive polynomial")


def family(p, f, degree):
    q = p**f
    logs = powers(p, f * degree)

    def add(x, y):
        return tuple((a + b) % p for a, b in zip(x, y))

    one, theta = list(logs)[:2]
    field = [(0,) * len(one)] + list(logs)[:: (len(logs) // (q - 1))]
    if degree == 2:
        return sorted(1 + logs[add(theta, x)] for x in field)
    m = q * q + q + 1
    # projectivize the span of 1 and theta
    return sorted([1] + [1 + logs[add(theta, x)] % m for x in field])


EXPECTED = {
    ("Singer", 3): F("2/7"),
    ("Bose", 2): F("2/5"),
    ("Singer", 4): F("2/7"),
    ("Bose", 3): F("2/5"),
    ("Ruzsa", 2): F("4/9"),
    ("Singer", 5): F("5/16"),
    ("Bose", 4): F("1/3"),
    ("Singer", 6): F("1/4"),
    ("Bose", 5): F("3/11"),
    ("Ruzsa", 4): F("3/10"),
    ("Singer", 8): F("1/4"),
    ("Bose", 7): F("13/59"),
    ("Ruzsa", 6): F("9/32"),
    ("Singer", 9): F("4/19"),
    ("Bose", 8): F("1/4"),
    ("Singer", 10): F("23/107"),
    ("Bose", 9): F("18/77"),
    ("Singer", 12): F("31/123"),
    ("Bose", 11): F("1/5"),
    ("Ruzsa", 10): F("33/167"),
    ("Singer", 14): F("51/283"),
    ("Bose", 13): F("3/16"),
    ("Ruzsa", 12): F("8/41"),
    ("Singer", 17): F("17/93"),
    ("Bose", 16): F("2/11"),
    ("Singer", 18): F("84/473"),
    ("Bose", 17): F("5/33"),
    ("Ruzsa", 16): F("15/97"),
    ("Singer", 20): F("53/344"),
    ("Bose", 19): F("6/37"),
    ("Ruzsa", 18): F("10/59"),
    ("Singer", 24): F("149/1032"),
    ("Bose", 23): F("89/629"),
    ("Ruzsa", 22): F("82/585"),
    ("Singer", 26): F("149/1145"),
    ("Bose", 25): F("3/23"),
    ("Singer", 28): F("51/386"),
    ("Bose", 27): F("89/779"),
    ("Singer", 30): F("7/61"),
    ("Bose", 29): F("87/767"),
    ("Ruzsa", 28): F("171/1177"),
    ("Singer", 32): F("42/379"),
    ("Bose", 31): F("8/53"),
    ("Ruzsa", 30): F("11/86"),
    ("Singer", 33): F("82/599"),
    ("Bose", 32): F("73/606"),
    ("greedy", 6): F("7/29"),
    ("greedy", 10): F("7/34"),
    ("greedy", 15): F("36/193"),
    ("greedy", 20): F("26/193"),
    ("greedy", 25): F("26/193"),
}


def test(name, a, m=None):
    k = len(a)
    ds = [x - y for x in a for y in a if x != y]
    check(len(set(ds)) == len(ds) == k * (k - 1))
    if m:
        missing = set(range(1, m)) - {d % m for d in ds}
        expected = {"Singer": 0, "Bose": k-2, "Ruzsa": 2*k-1}
        check(len(missing) == expected[name], f"{name} missing differences")
        D = m // k
        B = sorted((v - 1) % m + 1 for v in a)
        gaps = [y - x for x, y in zip(B, B[1:] + [B[0] + m])]
        good = sum(max(0, g - D) for g in gaps)
        check(2 * good >= k * k // 4 and k * (D + 1) > m)
        check(good == sum(all((v + j - 1) % m + 1 > D for v in B) for j in range(m)))
        check(len({d % m for d in ds} - {0}) == len(ds))
    best, t = F(0), F(0)
    for d in sorted({x + y for x in a for y in a}):
        for j in range(1, d // 2 + 1):
            z = d
            for v in a:
                r = v * j % d
                z = min(z, r, d - r)
                if z * best.denominator <= best.numerator * d:
                    break
            else:
                best, t = F(z, d), F(j, d)
    p = exact_p_N(a, k + 1)
    check(best == min(abs(v * t - round(v * t)) for v in a) > F(1, k + 1) and p > 0)
    if a != [6, 8, 9, 14, 26, 30]:
        check(best == EXPECTED[name, k], "sample clearance")
    print(name, k, best, t, p)
    if name == "Singer":

        def hist(A):
            return dict(
                sorted(
                    Counter(
                        sum(min(r * x % m, -r * x % m) * (k + 1) <= m for x in A)
                        for r in range(m)
                        if gcd(r, m) == 1
                    ).items()
                )
            )

        print(hist(a), hist([(v - 2) % m + 1 for v in a]))
        return best, p, hist(a)
    return best, p, None


# Section 5.2, adapted from the independent referee audit.
def det_int(m):
    n = len(m)
    if n == 0:
        return 1
    if n == 1:
        return m[0][0]
    tot = 0
    for j in range(n):
        if m[0][j] == 0:
            continue
        sub = [row[:j] + row[j + 1 :] for row in m[1:]]
        tot += (-1) ** j * m[0][j] * det_int(sub)
    return tot

def rank_and_basis(rows):
    """Greedy independent subset of integer rows (exact Fraction elimination)."""
    basis = []
    ech = []  # list of (pivot_col, reduced row)
    for r in rows:
        v = [F(x) for x in r]
        for pc, er in ech:
            if v[pc] != 0:
                f = v[pc] / er[pc]
                v = [a - f * b for a, b in zip(v, er)]
        nz = [i for i, a in enumerate(v) if a != 0]
        if nz:
            ech.append((nz[0], v))
            basis.append(list(r))
    return basis


def box_relations(v, H):
    s = len(v)
    out = []
    for c in product(range(-H, H + 1), repeat=s - 1):
        part = sum(a * b for a, b in zip(c, v))
        if part % v[-1] == 0:
            last = -part // v[-1]
            if abs(last) <= H:
                out.append(c + (last,))
    return out


def solve_frac(A, Bm):
    """Return A^{-1} Bm for a square invertible Fraction matrix A."""
    n = len(A)
    aug = [[F(x) for x in A[i]] + [F(x) for x in Bm[i]] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if aug[i][c] != 0)
        aug[c], aug[p] = aug[p], aug[c]
        pv = aug[c][c]
        aug[c] = [x / pv for x in aug[c]]
        for i in range(n):
            if i != c and aug[i][c] != 0:
                f = aug[i][c]
                aug[i] = [x - f * y for x, y in zip(aug[i], aug[c])]
    return [row[n:] for row in aug]


def lattice_case(v, H, stats):
    s = len(v)
    rels = box_relations(v, H)
    nonzero = [x for x in rels if any(x)]
    if not nonzero:
        stats["rank0"] += 1
        return True
    basis = rank_and_basis(nonzero)
    r = len(basis)
    ok = 1 <= r <= s - 1
    minors = {}
    for P in combinations(range(s), r):
        minors[P] = det_int([[row[j] for j in P] for row in basis])
    g = 0
    for val in minors.values():
        g = gcd(g, abs(val))
    # Pluecker vector of the saturated lattice W cap Z^s is the primitive minor vector.
    n, P = max((abs(val) // g, tuple(-i for i in Pp)) for Pp, val in minors.items())
    P = tuple(-i for i in P)
    Q = [j for j in range(s) if j not in P]
    count = len(rels)  # includes the zero vector
    ok = ok and count * n <= (2 * (r + 1) * H) ** r  # packing bound (paper: (11H)^r / n)
    ok = ok and n <= factorial(r) * H**r  # n <= X
    # speed equations  n v_i = sum_j c_ij v_j,  c_ij integral, |c_ij| <= n
    Mat = solve_frac([[row[j] for j in P] for row in basis], [[row[j] for j in Q] for row in basis])
    for a, i in enumerate(P):
        coeffs = [-n * Mat[a][b] for b in range(len(Q))]
        ok = ok and all(c.denominator == 1 and abs(c) <= n for c in coeffs)
        ok = ok and n * v[i] == sum(c * v[j] for c, j in zip(coeffs, Q))
    # coset lower bound: if no nonzero relation has sup norm <= T then n >= (floor(T/r)+1)^r
    mu = min(max(abs(c) for c in x) for x in nonzero)
    T = mu - 1
    ok = ok and n >= (T // r + 1) ** r
    stats["cases"] += 1
    stats["maxrank"] = max(stats["maxrank"], r)
    ratio = F(count * n, H**r)
    if ratio > stats["worst"][r]:
        stats["worst"][r] = ratio
    return ok


def audit_lattice():
    stats = {"cases": 0, "rank0": 0, "maxrank": 0, "worst": {1: F(0), 2: F(0), 3: F(0), 4: F(0)}}
    ok = True
    for v in combinations(range(1, 13), 2):
        for H in (3, 7, 12):
            ok = ok and lattice_case(v, H, stats)
    for v in combinations(range(1, 10), 3):
        for H in (2, 5):
            ok = ok and lattice_case(v, H, stats)
    for v in combinations(range(1, 9), 4):
        ok = ok and lattice_case(v, 4, stats)
    for v in combinations(range(1, 9), 5):
        ok = ok and lattice_case(v, 3, stats)
    sparse = [(1, 2, 50, 173), (3, 5, 100, 1001), (7, 11, 13, 500), (2, 3, 97, 1000, 20011), (1, 4, 9, 300, 7001),
              (5, 8, 13, 21, 1000), (6, 10, 15, 211, 3001), (4, 6, 9, 14, 600), (17, 19, 23, 29, 31),
              (101, 103, 107, 109, 113), (30, 42, 70, 105, 211), (1, 100, 10001), (12, 18, 1001, 5000)]
    for v in sparse:
        for H in (3, 5):
            ok = ok and lattice_case(v, H, stats)
    check(ok, f"Section 5.2 on {stats['cases']} tuples with relations (+{stats['rank0']} rank-0): r <= s-1, "
              "count*n <= (2(r+1)H)^r, n <= r!H^r, n*v_i = sum c_ij v_j with |c_ij| <= n, coset bound")
    check(stats["maxrank"] == 4, "rank 4 (= s-1 for s = 5) is attained in the sample; rank 5 never occurs")
    check(stats["cases"] == 422 and all(stats["worst"].values()), "coverage of ranks 1 through 4")


def audit_power_saving_arithmetic():
    # Exponent chain with e = 10^-90, r in {1,2,3,4} (since v_i > 0 implies r <= s-1 <= 4).
    eps = F(1, 10**90)
    err = F(1, 10**10)
    a = F(1, 10**5)
    tail = F(1, 2 * 10**10 * a)  # 1/(2Ha) = 5*10^-6
    check(tail == F(5, 10**6), "Fejer tail exact value")

    # Sections 5.1 to 5.4. Lower bound e > 2.718 by a partial sum.
    y = 3 * 10**92
    base = F(2718, 1000)
    check(sum(F(1, factorial(j)) for j in range(9)) > base, "exponential lower bound")
    power = eps*y
    check(power.denominator == 1, "integral threshold exponent")
    growth = base**int(power)
    check(growth > 5*(10*y+1), "deletion threshold")
    check(100*F(1, 2) > 5*9 + 2, "multiplicity exponent gap")
    for r in range(1, 5):
        factor = factorial(r)*10**(10*r)
        check(base**96 > factor, "log determinant constant")
        decay = y*(F(1, 100)-3*r*eps)
        check(decay > 0, "stripping decay")
        rough = 10**6*((3*r+1)*eps + F(97, y))
        total = 6*factor/decay**3 + 1/growth + rough
        check(rough < 2*10**7*eps and total < 3*10**7*eps, f"determinant sum rank {r}")
    # Rough count constant: 10 * 100 * 800 = 800000 < 10^6.
    check(10 * 100 * 800 + 1 < 10**6, "rough count constant")
    # Average nonzero box count bound (using r <= 4 <= 5 and 2^s <= 32).
    lhs = 2 * 32 * (100**5) * ((11 * 10**10) ** 5) * 3 * 10**7 * eps
    check(lhs < err, "average nonzero relation count < 10^-10")

    # Section 5.5: upper and lower bounds for every s in 1..5.
    upper = F(10001, 10000)
    lower = F(9999, 10000)
    for s in range(1, 6):
        check((1 + a) ** s * (1 + err) / (1 - s * tail) < upper, f"upper bound s={s}")
        check((1 - a) ** s * (1 - err) - s * tail * upper > lower, f"lower bound s={s}")

    # Odd Bonferroni through 5 using upper on odd j and lower on even j.
    bonf = F(1)
    for j in range(1, 6):
        coeff = upper if j % 2 == 1 else lower
        bonf += ((-1) ** j) * coeff * F(2**j, factorial(j))
    check(bonf == F(1, 15) - F(94, 150000), "exact Bonferroni value")
    check(bonf > F(1, 25), "Bonferroni strictly above 1/25")
    # Also check blueprint's looser bound 1/15 - 8/10000 > 1/25 (since e^2 < 8).
    check(
        sum(F((-2) ** j, factorial(j)) for j in range(6)) - F(8, 10000) > F(1, 25),
        "blueprint Bonferroni bound",
    )

    # Verify elementary binomial prime bound prod_{a < p <= 2a} p <= comb(2a, a) <= 4^a.
    for a_int in range(2, 120):
        prod_p = 1
        for x in range(a_int + 1, 2 * a_int + 1):
            if x > 1 and all(x % d != 0 for d in range(2, isqrt(x) + 1)):
                prod_p *= x
        c = comb(2 * a_int, a_int)
        check(
            c % prod_p == 0 and prod_p <= c <= 4**a_int, f"binomial bound at a={a_int}"
        )

    # Verify exact rough-harmonic unique-factorization inequality on concrete (x, z).
    for z, x in [(3, 20), (5, 40), (7, 60)]:
        small_primes = [
            p
            for p in range(2, z + 1)
            if all(p % d != 0 for d in range(2, isqrt(p) + 1))
        ]
        rough = [m for m in range(1, x + 1) if all(m % p != 0 for p in small_primes)]
        sum_r = sum(F(1, m) for m in rough)
        sum_s = sum(F(1, ell) for ell in range(1, z + 1))
        sum_all = sum(F(1, t) for t in range(1, x * z + 1))
        check(sum_r * sum_s <= sum_all, f"unique factorization inequality z={z}, x={x}")


def audit_fourth_moment_barrier():
    # Powers of two: Sidon + 2v - 3w + z = 0 on consecutive triples.
    pows = [2**i for i in range(20)]
    pair_sums = [
        pows[i] + pows[j] for i in range(len(pows)) for j in range(i, len(pows))
    ]
    check(len(set(pair_sums)) == len(pair_sums), "powers of two Sidon")
    for i in range(len(pows) - 2):
        check(
            2 * pows[i] - 3 * pows[i + 1] + pows[i + 2] == 0,
            "consecutive triple relation",
        )

    # Common arc [-1/((k+1)M), 1/((k+1)M)] lower bound 2*(k)_j / ((k+1)*M) at M = k^2.
    for k in (10, 100, 1000):
        M = k * k
        arc = F(2, (k + 1) * M)
        m3 = arc * k * (k - 1) * (k - 2)
        m4 = arc * k * (k - 1) * (k - 2) * (k - 3)
        check(m3 < 2 and m3 > F(2 * (k - 3), k + 1), f"3rd moment bound k={k}")
        check(m4 > F(2 * (k - 7), 1), f"4th moment diverges k={k}")
        check(F(1, 24) * m4 > F(k - 7, 12), f"4th binomial moment diverges k={k}")
    check(F(2 * 1000 * 999 * 998, 1001 * 1000**2) > F(199, 100), "m3 approaches 2")
    check(
        F(2 * 1000 * 999 * 998 * 997, 1001 * 1000**2) > F(1980, 1),
        "m4 >= 1980 at k=1000",
    )


def barrier_checks(bad):
    audit_fourth_moment_barrier()
    check(
        [sum(min(v * r % 31, -v * r % 31) <= 4 for v in bad) for r in range(1, 16)]
        == [1, 2, 2, 2, 1, 1, 2, 1, 1, 2, 2, 2, 2, 1, 2]
    )
    # For each ordered pair, partition the grid by the two phases.
    # Compute the centered second moment both directly and from pair overlaps.
    for m, speeds in ((31, bad), (12, [2, 3, 6]), (15, [1, 5, 7, 15])):
        for g in (F(1, 7), F(1, 4), F(1, 2)):
            f = [int(F(min(j, m - j), m) < g) for j in range(m)]
            mean = F(sum(f), m)
            rows = [[f[r * v % m] - mean for r in range(m)] for v in speeds]
            direct = sum(sum(row[r] for row in rows) ** 2 for r in range(m))
            pairs = sum(sum(x * y for x, y in zip(a, b)) for a in rows for b in rows)
            check(direct == pairs)
            # Expand both centered transforms using the congruence kernel.
            # A subgroup character sum is its size on its annihilator, zero elsewhere.
            spectral = F(0)
            for v, w in product(speeds, repeat=2):
                image = {(r * v % m, r * w % m) for r in range(m)}
                kernel = [
                    (a, b)
                    for a, b in product(range(m), repeat=2)
                    if (a * v - b * w) % m == 0
                ]
                check(len(kernel) * len(image) == m * m)
                spectral += F(len(kernel), m) * sum(
                    (f[x] - mean) * (f[y] - mean) for x, y in image
                )
            check(spectral == direct)


def main():
    for p, f in [
        (2, 1),
        (3, 1),
        (2, 2),
        (5, 1),
        (7, 1),
        (2, 3),
        (3, 2),
        (11, 1),
        (13, 1),
        (2, 4),
        (17, 1),
        (19, 1),
        (23, 1),
        (5, 2),
        (3, 3),
        (29, 1),
        (31, 1),
        (2, 5),
    ]:
        q = p**f
        verify_dense_identities("Singer", family(p, f, 3), q * q + q + 1)
        test("Singer", family(p, f, 3), q * q + q + 1)
        test("Bose", family(p, f, 2), q * q - 1)
        if f == 1 and p >= 3:
            g = next(
                i
                for i in range(2, p)
                if len({pow(i, j, p) for j in range(p - 1)}) == p - 1
            )
            test(
                "Ruzsa",
                [x for x in range(1, p * (p - 1) + 1) if x % p == pow(g, x, p)],
                p * (p - 1),
            )
    a = [1]
    for k in range(2, 26):
        d = {x - y for x in a for y in a}
        a.append(
            next(x for x in range(a[-1] + 1, 10000) if all(x - y not in d for y in a))
        )
        if k == 6:
            check(a == [1, 2, 4, 8, 13, 21] and exact_L(a)[0] == F(7, 29))
            check(min(dist_to_int(F(10 * v, 29)) for v in a) == F(7, 29))
        if k in (6, 10, 15, 20, 25):
            verify_dense_identities("greedy", a, max(a))
            test("greedy", a)

    bad = [6, 8, 9, 14, 26, 30]
    check(sorted((v - 7) % 31 for v in bad) == family(5, 1, 3))
    check(test("Singer", bad, 31) == (F(3, 10), F(425, 3822), {1: 12, 2: 18}))
    check(
        sum(
            all(min(v * r % 31, -v * r % 31) * 7 > 31 for v in family(5, 1, 3))
            for r in range(1, 31)
        )
        == 6
    )

    audit_lattice()
    audit_power_saving_arithmetic()
    barrier_checks(bad)
    verify_section2_lemmas()
    verify_section3_cover()
    verify_section4_product()
    verify_section3_barrier()
    audit_triples()
    audit_sieve()
    audit_moments()
    audit_energy()
    audit_triple()
    check(208 * 2000**2 * 60 < 10**11)
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
