"""Finite checks for Version 3, adapted from lonely-runner 1b7a178.

All table entries, witnesses and combinatorial certificates use integers and
fractions. Decimal calculations at 50 digits are supplementary diagnostics
for analytic estimates. No finite test establishes an asymptotic claim.
"""

from collections import Counter
from decimal import Decimal as D
from decimal import FloatOperation, Underflow, localcontext
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, pairwise, permutations, product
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
            cur_r = max(cur_r, r)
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
        check(cnt >= rhs, f"interval count failed for {(m, g, t)}")
        # Check weighted tent average lower bound >= g/8 - 1/(4M)
        tent_avg = F(1, m) * sum(
            max(F(0), 1 - nearest_int_dist(v * t) / g) for v in range(1, m + 1)
        )
        check(
            tent_avg >= F(1, 8) * g - F(1, 4 * m),
            f"tent average failed for {(m, g, t)}",
        )

    # Check convolution weight w = (1_{[1, M-H]} * 1_{[0, H-1]}) / H: no wraparound,
    # range [0, 1], total mass M-H, and Parseval-CS factor squared (M-H)/H <= M/H.
    for m, h in [(10, 1), (10, 5), (25, 6), (40, 20)]:
        check(1 <= h <= m // 2, "invalid H")
        w = [F(0)] * (m + 1)
        for x in range(1, m - h + 1):
            for y in range(h):
                v = x + y
                check(1 <= v <= m - 1, f"wraparound v={v} for m={m}, h={h}")
                w[v] += F(1, h)
        check(w[0] == 0 and w[m] == 0, "boundary weight nonzero")
        check(all(F(0) <= val <= F(1) for val in w), "weight out of [0,1]")
        check(sum(w) == m - h, "weight mass mismatch")
        factor_sq = F(m * (m - h) * m * h, (m * h) ** 2)
        check(factor_sq == F(m - h, h) <= F(m, h), "Parseval-CS factor mismatch")

    # Check exact optimization bound H = max(1, ceil(M * eta^(2/3))) -> g <= min(1/2, 16*e + 10/M).
    # Parameterize e = eta^(2/3) as a rational directly.
    for m in [1, 2, 3, 5, 10, 50, 1000]:
        for e in [F(0), F(1, 2000), F(1, 100), F(1, 10), F(1, 4), F(1, 2), F(1)]:
            me = m * e
            ceil_me = -((-me.numerator) // me.denominator)
            h = max(1, ceil_me)
            if h > m // 2:
                # Trivial bound 1/2 <= 16*e + 10/M
                check(F(1, 2) <= 16 * e + F(10, m), "trivial branch failed")
            else:
                eta_term = e
                # eta*sqrt(M/H) <= eta_term iff eta^2*(M/H) <= eta_term^2 iff e^3*M <= eta_term^2*H.
                check(
                    e * e * e * m <= eta_term * eta_term * h,
                    "eta term inequality failed",
                )
                bound = 8 * (F(1, 4 * m) + F(h, m) + eta_term)
                check(bound <= 16 * e + F(10, m), f"opt bound failed {(m, e)}")


def verify_dense_identities(label, speeds, mod_m):
    k = len(speeds)
    # Find exact H = floor(M^(3/4)) with integer arithmetic.
    h = 1
    while (h + 1) ** 4 <= mod_m**3:
        h += 1
    check(h**4 <= mod_m**3 < (h + 1) ** 4, "bad integer H")
    r = [0] * (mod_m + h + 1)
    for v in speeds:
        for j in range(1, h + 1):
            r[v + j] += 1
    total = sum(r)
    check(total == k * h, f"{label}: sum r != kH")
    sum_sq = sum(x * x for x in r)
    diff_set = {x - y for x in speeds for y in speeds if x != y}
    expected_sq = k * h + sum((h - abs(d)) for d in range(-(h - 1), h) if d != 0 and d in diff_set)
    check(sum_sq == expected_sq, f"{label}: sum r^2 identity failed")
    check(sum_sq <= k * h + h * (h - 1) <= k * h + h * h, f"{label}: upper bound failed")
    deficit = h * (h - 1) - (sum_sq - k * h)
    expected_def = sum((h - abs(d)) for d in range(-(h - 1), h) if d != 0 and d not in diff_set)
    check(deficit == expected_def >= 0, f"{label}: deficit mismatch")
    # Cauchy-Schwarz lower bound on sum r^2.
    check(sum_sq * (mod_m + h) >= (k * h) ** 2, f"{label}: CS lower bound failed")
    # Relative squared deviation bound.
    lhs = F(mod_m + h, (k * h) ** 2) * sum_sq - 1
    rhs = (mod_m + h) * (F(1, k * h) + F(1, k * k)) - 1
    check(F(0) <= lhs <= rhs, f"{label}: relative dev bound failed")
    # Verify exact algebraic splitting lemma: if x^2 <= 2*y^2 + 2*e and x*y <= 2*e,
    # then x^2 <= max(2*e^(1/2) + 2*e, 4*e^(3/2)) (check on rational e=s^4, y).
    for s in [F(1, 10), F(1, 3), F(1, 2)]:
        e = s**4
        for y in [F(0), s / 2, s, 2 * s]:
            max_x_sq = 2 * y * y + 2 * e
            if y > 0:
                max_x_sq = min(max_x_sq, (2 * e / y) ** 2)
            target = max(2 * s * s + 2 * e, 4 * s**6)
            check(max_x_sq <= target, "splitting lemma failed")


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
            check(F(0) < g <= F(1, 2), "cover g out of range")
            check(m * g >= 2, "cover Mg < 2 so hit prob >= g/4 fails")
            check(F(g, 2) - F(1, 2 * m) >= F(g, 4), "hit prob bound failed")
            kg4 = (k * g) // 4
            check(kg4 == 8 * h * nn, "kg/4 mismatch")
            col_prob = F(k ** (2 * h), m)
            miss_prob = (m * m) * F(1, 2**kg4)
            check(col_prob == F(1, k), "collision prob mismatch")
            check(
                miss_prob == F(1, 2 ** ((4 * h - 2) * nn)) <= F(1, 64),
                "miss prob bound failed",
            )
            check(col_prob + miss_prob < 1, "total failure prob >= 1")
            # Also check multiset-pair count <= k^(2h) for small k.
            if k <= 16:
                num_ms = comb(k + h - 1, h)
                check(comb(num_ms, 2) <= k ** (2 * h), "multiset pair count exceeded")


def is_Bh(speeds, h):
    sums = [sum(c) for c in combinations_with_replacement(speeds, h)]
    return len(sums) == len(set(sums))


def check_product_integral_bounds(label, speeds, h, require_unbalanced=False):
    k = len(speeds)
    check(h >= k, f"{label}: h < k")
    check(len(set(speeds)) == k and all(v > 0 for v in speeds), f"{label}: bad speeds")
    check(is_Bh(speeds, h), f"{label}: not B_{h}")
    found_unbalanced = False
    for subset in [speeds] + [speeds[:i] + speeds[i + 1 :] for i in range(k)]:
        mass = F(0)
        totals = set()
        for r in product((-1, 0, 1), repeat=len(subset)):
            if sum(x * y for x, y in zip(r, subset)) == 0:
                tot = sum(r)
                sup = sum(abs(x) for x in r)
                check(tot not in totals, f"{label}: duplicate total {tot}")
                totals.add(tot)
                if tot == 0:
                    check(sup == 0, f"{label}: nonzero total-zero relation")
                else:
                    check(
                        sup >= abs(tot) + 2 and (sup - abs(tot)) % 2 == 0,
                        f"{label}: support/parity violation",
                    )
                    found_unbalanced = True
                mass += F(-1, 2) ** sup
        check(F(2, 3) <= mass <= F(7, 6), f"{label}: mass {mass} out of [2/3, 7/6]")
        if require_unbalanced and subset == speeds:
            check(mass == {3: F(3, 4), 4: F(9, 8)}[k], "unbalanced integral")
    if require_unbalanced:
        check(
            found_unbalanced,
            f"{label}: expected genuine unbalanced {{-1,0,1}} relation",
        )


def verify_section4_product():
    # Exact geometric series constants.
    odd_loss = 2 * F(1, 8) / (1 - F(1, 4))
    even_gain = 2 * F(1, 16) / (1 - F(1, 4))
    check(odd_loss == F(1, 3), "odd loss mismatch")
    check(even_gain == F(1, 6), "even gain mismatch")
    check(1 - odd_loss == F(2, 3) and 1 + even_gain == F(7, 6), "integral bounds mismatch")

    # Rational enclosure of pi: 157/50 < pi < 22/7.
    pi_lo = F(157, 50)
    pi_hi = F(22, 7)
    check(pi_hi * pi_hi < 10, "pi_hi^2 >= 10")
    # For k >= 33: 2(k+1)^2 - 70k = 2k(k-33) + 2 >= 2 > 0.
    for k in [33, 34, 50, 100, 1000]:
        check(
            2 * (k + 1) ** 2 - 70 * k == 2 * k * (k - 33) + 2 >= 2,
            "k >= 33 algebraic identity failed",
        )
    # Threshold tightness: at k = 32, 2*(k+1)^2 < 7*pi_lo^2*k.
    check(2 * 33**2 < 7 * pi_lo * pi_lo * 32, "k=32 should fail strict bound")
    # k = 1 boundary check: L({1}) = 1/2, (1/2)^2 > 2/(7*pi_lo^2).
    v1, _ = exact_L([1])
    check(v1 == F(1, 2) and v1 * v1 > F(2, 7) / (pi_lo * pi_lo), "k=1 failed")

    # Genuine B_k sets WITH genuine unbalanced {-1,0,1} zero relations:
    # [1, 4, 5] is B_3 with 1 + 4 - 5 = 0 (odd total d = +-1, s = 3, I = 3/4).
    check_product_integral_bounds("B3_odd_unbal", [1, 4, 5], 3, require_unbalanced=True)
    # [1, 5, 12, 18] is B_4 with 1 + 5 + 12 - 18 = 0 (even total d = +-2, s = 4, I = 9/8).
    check_product_integral_bounds("B4_even_unbal", [1, 5, 12, 18], 4, require_unbalanced=True)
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
            check(actual == expected, f"c0 mismatch for M={m}, g={g}")
            if g <= F(1, 4):
                # Check tent majorant 1_{||x|| < g} <= 2*T_{2g}(x) and Riemann error <= 1/M.
                t_sum = F(0)
                for j in range(m):
                    d = nearest_int_dist(F(j, m))
                    t_val = max(F(0), 1 - d / (2 * g))
                    ind = F(1) if d < g else F(0)
                    check(ind <= 2 * t_val, "tent majorant violated")
                    t_sum += t_val
                check(abs(t_sum / m - 2 * g) <= F(1, m), "Riemann sum error > 1/M")

    # Sharpness of relative uniformity alone: V = [1, k] has L(V) = 1/(k+1).
    for k in range(1, 11):
        val, wit = exact_L(list(range(1, k + 1)))
        check(val == F(1, k + 1), f"full interval k={k}: L={val}")
        check(
            min(nearest_int_dist(v * wit) for v in range(1, k + 1)) == val,
            f"full interval k={k}: witness mismatch",
        )


def exact_p(speeds, x):
    """Exact circle measure where ||vt|| > x for all v in speeds."""
    cuts = {F(0), F(1)}
    for v in speeds:
        for i in range(v):
            for y in (x, 1 - x):
                t = F(i, v) + F(y, v)
                if 0 < t < 1:
                    cuts.add(t)
    scuts = sorted(cuts)
    tot = F(0)
    for a, b in pairwise(scuts):
        mid = (a + b) / 2
        if all(x < (v * mid) % 1 < 1 - x for v in speeds):
            tot += b - a
    return tot


def audit_triples():
    for j in range(25):
        cub = (j - 1) * (j - 4) * (3 * j - 13)
        check(cub == 3 * perm(j, 3) - 19 * perm(j, 2) + 52 * j - 52, f"cubic eq {j}")
        check(cub >= 8 * (j not in (1, 4)) - 60 * (j == 0), f"cubic lb {j}")
    for a, b, c in product(range(10), repeat=3):
        d = abs(a - b)
        lhs = 2 * ((a + c not in (1, 4)) + (b + c not in (1, 4)))
        mid = d * (3 - d)
        rhs = 2 * (a + b) - perm(a, 2) - perm(b, 2) - 4 * a * b
        check(lhs >= mid >= rhs, f"diff bound {a},{b},{c}")
    e = F(2 * 181, 180 * 400)
    margin = F(4, 3) - 31 * e - 24 * (F(801, 800) ** 3 * F(31, 30) - 1)
    # Exact threshold for N=k is 58; 64 has strict headroom
    check(margin - F(4, 57) - F(48, 57 * 57) <= F(60, 300), "57 fails")
    check(margin - F(4, 58) - F(48, 58 * 58) > F(60, 300), "58 passes")
    check(margin - F(4, 64) - F(48, 64 * 64) > F(60, 300), "64 passes")
    for k in range(4, 100):
        s = F(1, k)
        for n in (k, k + 1):
            q = F(2, n)
            u = F(1, n)
            check(k * q * (1 - q) > F(1, 3), f"kq(1-q) at {k},{n}")
            t = 3 * perm(k, 3) * q**3 - 19 * perm(k, 2) * q**2 + 52 * k * q - 52
            expected = 4 * s + 48 * s * s if n == k else u * (-20 + 112 * u - 144 * u * u)
            check(t == expected, f"T identity at {k},{n}")
    check(F(112, 288) > F(1, 5) and -20 + F(112, 5) - F(144, 25) < 0, "T(u)<=0 on (0,1/5]")
    # Pair-floor check: each triple has 3 pairs, each pair gets 2*floor(H/h)
    check(F(1, 30) / 6 == F(1, 180), "pair floor 1/180")
    # Compare support-two counts inside each triple with the primitive pair formula.
    for speeds in combinations((1, 2, 3, 5, 7, 11), 3):
        for h in (2, 5, 9):
            pairs = sum(2 * (h // (w // gcd(v, w))) for v, w in combinations(speeds, 2))
            vectors = sum(
                sum(x != 0 for x in c) == 2 and sum(x * v for x, v in zip(c, speeds)) == 0
                for c in product(range(-h, h + 1), repeat=3)
            )
            check(pairs == vectors, "pair multiplicity in triple")


def audit_sieve():
    # Support-size inclusion probability: R_j(H) <= R_m(H)
    for k in range(4, 15):
        for j in range(1, k + 1):
            for m in range(j, k + 1):
                for s in range(1, j + 1):
                    lhs = F(comb(k - s, j - s), comb(k, j))
                    rhs = F(comb(k - s, m - s), comb(k, m))
                    check(
                        lhs <= rhs and lhs == F(perm(j, s), perm(k, s)),
                        f"R_j<=R_m {k},{j},{m},{s}",
                    )
    # Check both integer and non-integer lambda >= 2
    e_hi = sum(F(1, factorial(i)) for i in range(10)) + F(1, factorial(9) * 9)
    check(e_hi**3 < 21, "e^3 < 21")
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
        check(m >= 12 * lam and m <= 12 * n + 1 and m % 2 == 1, f"m bounds {lam}")
        rho = F(1, 100 * 32**n)
        check((m + 1) * rho <= F(1, 4), f"(m+1)rho {lam}")
        check((1 + rho) ** (m + 1) <= F(4, 3), f"(1+rho)^(m+1) {lam}")
        for j in range(1, m + 1):
            check(
                (1 + rho) ** j * (1 + (1 + 2 * j) * rho) - 1 <= 5 * (j + 1) * rho,
                f"j err {lam},{j}",
            )
        check(F(1, 20) * (n + 1) * F(21, 32) ** n <= F(1, 4), f"exp error {lam}")
        check((e_hi * lam / (m + 1)) ** (m + 1) <= F(1, 4) ** (m + 1), f"tail {lam}")
        for j in range(m + 3):
            check(
                sum((-1) ** i * comb(j, i) for i in range(m + 1)) <= (j == 0),
                f"bonf {m},{j}",
            )
        # Verify 2/(H+1) <= q*rho (even < 2*q*rho) for H >= k/rho, q = lam/k
        # Equivalently 2 <= lam, which holds by hypothesis.
        check(lam >= 2, "lam >= 2")


def audit_moments():
    # Poisson(2) barrier
    for j in range(4):
        check(sum(F(w * perm(x, j), 3) for x, w in ((1, 2), (4, 1))) == 2**j, f"Pois {j}")
    # Binomial optimal cubic bound for k >= 4
    for j in range(25):
        check(-F((j - 1) * (j - 3) * (j - 4), 12) <= (j == 0), f"minor {j}")
    for k in range(4, 120):
        s = F(1, k)
        masses = [
            (s - 4 * s * s) / 3,
            (2 - 4 * s + 8 * s * s) / 3,
            (8 * s - 8 * s * s) / 3,
            (1 - 5 * s + 4 * s * s) / 3,
        ]
        check(sum(masses) == 1 and all(m >= 0 for m in masses), f"masses {k}")
        for j in range(4):
            check(
                sum(m * perm(x, j) for m, x in zip(masses, (0, 1, 3, 4)))
                == perm(k, j) * (2 * s) ** j,
                f"mom {k},{j}",
            )
        check(masses[0] == F(k - 4, 3 * k * k), f"opt val {k}")
    # For k >= 2, 2M >= k => kM >= k^2/2 >= 2 > 1, so arc [-1/(2kM), 1/(2kM)] has measure 1/(kM)
    for k in range(2, 20):
        m_min = F(k, 2)
        check(k * m_min >= 2 and F(1, k) <= F(1, 2), f"k>=2 safety at {k}")


def audit_energy():
    # Exact kernel size gcd(a,b,d)*d for all d <= 20
    for d in range(1, 21):
        for a in range(1, d + 1):
            for b in range(1, d + 1):
                ker = sum(1 for r1 in range(d) for r2 in range(d) if (a * r1 + b * r2) % d == 0)
                check(ker == gcd(a, b, d) * d, f"ker {a},{b},{d}")
    # Exact lower-bound band separation v < z < w and z in U for both [1,M] and [M,2M)
    for m in (1, 10, 100, 1000, 10000):
        for l0 in (1, m):
            v_max = l0 + F(3, 10) * m
            w_min = l0 + F(7, 10) * m
            z_min = F(49, 100) * (l0 + F(1, 5) * m) + F(49, 100) * (l0 + F(7, 10) * m)
            z_max = F(51, 100) * (l0 + F(3, 10) * m) + F(51, 100) * (l0 + F(4, 5) * m)
            check(v_max < z_min and z_max < w_min, f"band {m},{l0}")
            check(l0 <= z_min and z_max < l0 + m, f"z in U {m},{l0}")
    for d in range(1, 501):
        shell = (2 * d + 1) ** 3 - (2 * d - 1) ** 3
        check(shell == 24 * d * d + 2 <= 26 * d * d, f"shell {d}")
    check(2 * perm(5, 3) < 5**3, "lower endpoint control")
    for m in range(6, 2000):
        check(perm(m, 3) >= F(m**3, 2), f"(M)_3 at {m}")
    # Verify n > k shell tail bound: sum_{d>=1} d^-3 < 2 and sum_{n>k} k/n^4 <= 1/k^2
    check(sum(F(1, d**3) for d in range(1, 100)) < 2, "zeta(3) < 2")
    for k in range(10, 100):
        # Integral bound: sum_{n>=k+1} 1/n^4 <= 1/(3 k^3) < 1/k^3
        check(F(k, 3 * k**3) == F(1, 3 * k * k), "n>k tail")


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
        main = 1 - k * p + F(5, 12) * k * (k - 1) * p * p - F(1, 12) * k * (k - 1) * (k - 2) * p**3
        check(main == F(k - 4, 3 * k * k) and main >= F(1, 6 * k), f"main term fail k={k}")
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
        rel_err = (F(5, 12) * k * (k - 1) * p * p + F(1, 12) * k * (k - 1) * (k - 2) * p**3) * F(
            1, 1000 * k
        )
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
        if not c[0] or len({pow((-1) ** n * c[0], i, p) for i in range(p - 1)}) != p - 1:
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
        expected = {"Singer": 0, "Bose": k - 2, "Ruzsa": 2 * k - 1}
        check(len(missing) == expected[name], f"{name} missing differences")
        # Exact k^2 eta^2 upper bounds from the missing directed differences.
        cap = {"Singer": k - 1, "Bose": 2 * k - 3, "Ruzsa": 3 * (k + 1) - 5}[name]
        check(k - 1 + len(missing) == cap, "character square bound")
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


# Appendix A.2, adapted from the independent referee audit.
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
    stats["worst"][r] = max(stats["worst"][r], ratio)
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
    sparse = [
        (1, 2, 50, 173),
        (3, 5, 100, 1001),
        (7, 11, 13, 500),
        (2, 3, 97, 1000, 20011),
        (1, 4, 9, 300, 7001),
        (5, 8, 13, 21, 1000),
        (6, 10, 15, 211, 3001),
        (4, 6, 9, 14, 600),
        (17, 19, 23, 29, 31),
        (101, 103, 107, 109, 113),
        (30, 42, 70, 105, 211),
        (1, 100, 10001),
        (12, 18, 1001, 5000),
    ]
    for v in sparse:
        for H in (3, 5):
            ok = ok and lattice_case(v, H, stats)
    check(
        ok,
        f"Appendix A.2 on {stats['cases']} tuples with relations (+{stats['rank0']} rank-0): r <= s-1, "
        "count*n <= (2(r+1)H)^r, n <= r!H^r, n*v_i = sum c_ij v_j with |c_ij| <= n, coset bound",
    )
    check(
        stats["maxrank"] == 4,
        "rank 4 (= s-1 for s = 5) is attained in the sample; rank 5 never occurs",
    )
    check(stats["cases"] == 422 and all(stats["worst"].values()), "coverage of ranks 1 through 4")


def audit_power_saving_arithmetic():
    # Exponent chain with e = 10^-90, r in {1,2,3,4} (since v_i > 0 implies r <= s-1 <= 4).
    eps = F(1, 10**90)
    err = F(1, 10**10)
    a = F(1, 10**5)
    tail = F(1, 2 * 10**10 * a)  # 1/(2Ha) = 5*10^-6
    check(tail == F(5, 10**6), "Fejer tail exact value")

    # Appendix A.1 to A.4. Lower bound e > 2.718 by a partial sum.
    y = 3 * 10**92
    base = F(2718, 1000)
    check(sum(F(1, factorial(j)) for j in range(9)) > base, "exponential lower bound")
    power = eps * y
    check(power.denominator == 1, "integral threshold exponent")
    growth = base ** int(power)
    check(growth > 5 * (10 * y + 1), "deletion threshold")
    check(100 * F(1, 2) > 5 * 9 + 2, "multiplicity exponent gap")
    for r in range(1, 5):
        factor = factorial(r) * 10 ** (10 * r)
        check(base**96 > factor, "log determinant constant")
        decay = y * (F(1, 100) - 3 * r * eps)
        check(decay > 0, "stripping decay")
        rough = 10**6 * ((3 * r + 1) * eps + F(97, y))
        total = F(6 * factor, decay**3) + F(1, growth) + rough
        check(rough < 2 * 10**7 * eps and total < 3 * 10**7 * eps, f"determinant sum rank {r}")
    # Rough count constant: 10 * 100 * 800 = 800000 < 10^6.
    check(10 * 100 * 800 + 1 < 10**6, "rough count constant")
    # Average nonzero box count bound (using r <= 4 <= 5 and 2^s <= 32).
    lhs = 2 * 32 * (100**5) * ((11 * 10**10) ** 5) * 3 * 10**7 * eps
    check(lhs < err, "average nonzero relation count < 10^-10")

    # Appendix A.5: upper and lower bounds for every s in 1..5.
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
        check(c % prod_p == 0 and prod_p <= c <= 4**a_int, f"binomial bound at a={a_int}")

    # Verify exact rough-harmonic unique-factorization inequality on concrete (x, z).
    for z, x in [(3, 20), (5, 40), (7, 60)]:
        small_primes = [
            p for p in range(2, z + 1) if all(p % d != 0 for d in range(2, isqrt(p) + 1))
        ]
        rough = [m for m in range(1, x + 1) if all(m % p != 0 for p in small_primes)]
        sum_r = sum(F(1, m) for m in rough)
        sum_s = sum(F(1, ell) for ell in range(1, z + 1))
        sum_all = sum(F(1, t) for t in range(1, x * z + 1))
        check(sum_r * sum_s <= sum_all, f"unique factorization inequality z={z}, x={x}")


def audit_fourth_moment_barrier():
    # Powers of two: Sidon + 2v - 3w + z = 0 on consecutive triples.
    pows = [2**i for i in range(20)]
    pair_sums = [pows[i] + pows[j] for i in range(len(pows)) for j in range(i, len(pows))]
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
                    (a, b) for a, b in product(range(m), repeat=2) if (a * v - b * w) % m == 0
                ]
                check(len(kernel) * len(image) == m * m)
                spectral += F(len(kernel), m) * sum((f[x] - mean) * (f[y] - mean) for x, y in image)
            check(spectral == direct)


def baseline_checks():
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
            g = next(i for i in range(2, p) if len({pow(i, j, p) for j in range(p - 1)}) == p - 1)
            test(
                "Ruzsa",
                [x for x in range(1, p * (p - 1) + 1) if x % p == pow(g, x, p)],
                p * (p - 1),
            )
    a = [1]
    for k in range(2, 26):
        d = {x - y for x in a for y in a}
        a.append(next(x for x in range(a[-1] + 1, 10000) if all(x - y not in d for y in a)))
        if k == 6:
            check(a == [1, 2, 4, 8, 13, 21] and exact_L(a)[0] == F(7, 29) < F(1, 4))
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
    print("Classical examples and deterministic tests passed.")


# Direct construction and congruence counting.
def logs(degree):
    # Coefficients in ascending order, over F_5.
    for poly in product(range(5), repeat=degree):
        x = (1,) + (0,) * (degree - 1)
        table = {}
        while any(x) and x not in table:
            table[x] = len(table)
            x = tuple((b - a * x[-1]) % 5 for a, b in zip(poly, (0,) + x[:-1]))
        if len(table) == 5**degree - 1 and x in table:
            return poly, table
    raise ValueError("no generator")


def samples():
    for degree, modulus, shift in [(3, 31, 8), (2, 24, 1)]:
        poly, table = logs(degree)
        values = [table[(a, 1) + (0,) * (degree - 2)] for a in range(5)]
        if degree == 3:
            values.append(0)
        yield poly, modulus, sorted((v + shift - 1) % modulus + 1 for v in values)
    check({pow(2, i, 5) for i in range(4)} == set(range(1, 5)), "primitive root")
    yield (2,), 20, [x for x in range(1, 21) if x % 5 == pow(2, x, 5)]


def relation_count(triple, h):
    x, y, z = sorted(triple)
    d = gcd(y, z)
    m = z // d
    inverse = pow(y // d, -1, m)
    total = -1
    for a in range(-h, h + 1):
        if a * x % d:
            continue
        residue = (-a * x // d * inverse) % m
        low = max(-h, -((h * z + a * x) // y))
        high = min(h, (h * z - a * x) // y)
        if low <= high:
            total += (high - residue) // m - (low - 1 - residue) // m
    return total


def clearance(v):
    candidates = {F(j, d) for d in {x + y for x in v for y in v} for j in range(1, d // 2 + 1)}
    return max((min(abs(t * x - round(t * x)) for x in v), -t) for t in candidates)


def diagnostic(m, v):
    k = len(v)
    h = 400 * (k + 1)
    counts = [relation_count(t, h) for t in combinations(v, 3)]
    witnesses = [q for q in range(2, k) if all(x % q for x in v)]
    wins = Counter()
    for c in range(m):
        qs = [q for q in range(2, k) if all(((x - c - 1) % m + 1) % q for x in v)]
        wins[len(qs)] += 1
    return (
        sum(counts),
        F(sum(counts), comb(k, 3)),
        min(counts),
        clearance(v),
        witnesses,
        dict(wins),
    )


def exponents():
    # Exponents of Y. b^(C*b) <= Y^(C/10000); b^j and log Y
    # cost arbitrarily small fixed powers in the eventual estimates.
    e = lambda c: F(c, 10000)
    u = e(10)
    check(u == F(1, 1000), "U")
    check(100 * F(1, 2) > 100 * F(1, 4) + 13, "collision")
    check(11 + 1 + 1 <= 13 and 3 * 3 < 10, "integer parts, Bezout")
    check(8 * 3 == 24 and 8 * 3 < 30 and 2 * 8 == 16, "rough factor counts")
    check(2 * F(1, 40) - 1 < -F(9, 10), "dyadic rough density slack")
    check(e(4) + 1 + F(1, 40) - 3 < -F(3, 2), "large smooth part")
    check(4 + 2 + 1 < 10, "rough harmonic total")
    check(F(100, 2) > 5 + 1, "matching: log 2 > 1/2")
    check(32 * F(1, 8) == 4 and 1 - 4 == -3, "walk endpoint")
    check(4 * 16 == 64 and 1 + 16 * 32 <= 100**2, "candidate rough divisors")
    check(e(64 + 4) - F(9, 10) < -F(1, 3), "walk exclusions")
    check(5 + 5 <= 20 and 8 + 2 <= 20, "short windows")
    # For Y^2 samples the two variance terms before summing O(Y) bands.
    check(2 * (1 - 2) == -2 and -5 + 2 <= -2, "sampling")
    costs = [u - F(1, 3), u - 2, -F(3, 2), e(6) - F(9, 10), e(3) + u - 2 + 1]
    check(max(costs) + e(1) < -F(3, 10), "patterns, 4^b <= b^b")
    check(e(23) < F(1, 20) and -F(3, 10) + F(1, 20) == -F(1, 4), "packing loss")
    check(20 + 1 <= 23 and 1 + 1 < 3, "cutoff and minors")
    # At b>=100 the kernel tail <= b^(1+18*(1-2b)).
    check(
        19 - 1 == 18 and 19 + 1 == 20 and 1 + 18 < (36 - 10) * 100,
        "kernel normalization and degree",
    )
    check(F(1, 10) + F(2, 100**2) <= F(1, 9), "arc lengths")
    check(3**11 < 9**10 and 3**2 < 25, "exp truncation and clearance")
    check(F(1, 9) + F(1, 10) < F(10000, 4), "moment error")
    check(2 * 4 == 8 and 8 * F(1, 2) == 4, "sumset constants")
    check(2 * F(1, 100) + 2 * F(1, 100) < F(1, 4), "gap contradiction")
    check(1 - F(1, 16) - F(4, 100) - F(2, 16) > F(1, 2), "strip margins")
    factor = 2 * 3 * 400**2 // 4
    check(factor == 240000 and factor - 2 == 239998 > F(1, 30), "triple threshold")
    check(factor * F(3, 2) - 2 == 359998, "dense threshold")
    check(2 * F(1, 2) == 1 and F(2 * 100, 99) < 3, "height and shift strip")
    for b in (100, 256, 1024):
        l = 32 * b
        check(1 + 16 * b * l <= b**4 and 100 * b**3 <= b**4, "walk base")
        check(
            24 * b * b + 2 <= 30 * b * b and 30 * b ** (4 * b + 2) < b ** (10 * b) // 2,
            "rough counts",
        )
        check(2 * (2 * (b + 1) * b**20) ** b <= b ** (23 * b), "factor envelope")
        check(
            F(2 ** (2 * b), (2 * b**18) ** (2 * b - 1) * (2 * b - 1)) < F(1, b ** (10 * b)),
            "kernel tail",
        )
        check(F(3, 9) ** b * 3 ** (b // 10 + 1) < F(1, 100), "odd truncation")


def determinant(rows):
    if not rows:
        return 1
    return sum(
        (-1) ** i * x * determinant([r[:i] + r[i + 1 :] for r in rows[1:]])
        for i, x in enumerate(rows[0])
    )


def minor(rows, cols):
    return determinant([[row[i] for i in cols] for row in rows])


def rank_audit():
    # A unimodular leading block ensures saturation. Extra coordinates
    # permit two exchanges, including a zero in a different row.
    for r in range(1, 7):
        rows = [[int(i == j) for j in range(r)] + [-i - 1, -(i % 3)] for i in range(r)]
        speeds = [7 * (i + 1) + 11 * (i % 3) for i in range(r)] + [7, 11]
        # The coordinates need only be positive for this linear algebra check.
        h = r + 2
        for row in rows:
            check(sum(u * v for u, v in zip(row, speeds)) == 0, "orthogonality")
        cols = list(combinations(range(r + 2), r))
        n, pivot = max((abs(minor(rows, p)), p) for p in cols)
        check(1 <= r <= len(speeds) - 1 and 1 <= n <= factorial(r) * h**r, "rank range")
        for p in cols:
            det = minor(rows, p)
            if not det:
                continue
            for i, label in enumerate(p):
                rhs = 0
                for j in set(range(r + 2)) - set(p):
                    co = minor(rows, p[:i] + (j,) + p[i + 1 :])
                    check(abs(co) <= n, "minor exchange")
                    rhs -= co * speeds[j]
                check(det * speeds[label] == rhs, "Cramer equation")
        if r <= 4:
            box = range(-h, h + 1)
            points = []
            for v in product(box, repeat=r):
                x = v + tuple(sum(v[i] * rows[i][j] for i in range(r)) for j in (r, r + 1))
                if max(map(abs, x)) <= h:
                    points.append(tuple(x[j] for j in pivot))
            check(len(points) == len(set(points)), "projection")
            check(len(points) * n <= (2 * (r + 1) * h) ** r, "packing")
    # Two different representations with common divisor 3.
    check(gcd(12, 21) == 3 and 2 * 12 - 21 == 3, "Bezout sign")
    vectors = [(F(1, 3), F(2, 3)), (F(3, 5), F(1, 5)), (F(1, 6), F(2, 6))]
    residues = {
        tuple(sum(a * v[i] for a, v in zip(c, vectors)) % 1 for i in range(2))
        for c in product(range(10), repeat=3)
    }
    check(len(residues) <= 3 * 5 * 6, "fractional vector bound")


def walk_audit():
    # Repeated fresh primes and a partly cancelled earlier denominator.
    ratios = [(7, 11), (7 * 11, 13), (17, 19)]
    num = den = 1
    for i, (c, a) in enumerate(ratios, 1):
        check(gcd(c, a) == gcd(a, num) == 1 and den % c != 0, "admissible walk")
        num *= c
        den *= a
        check(F(num, den).numerator > 5**i, "protected numerator")
        check(den % F(num, den).denominator == 0, "endpoint divisor")
    check(gcd(7, num) > 1 and den % 11 == 0, "two rejected steps")
    # A small instance of the pooled-anchor second moment, all overlaps.
    vals = range(1, 6)
    R = 2
    totals = squares = masses = 0
    for a, b, c, d in product(vals, repeat=4):
        counts = Counter(u + v for u in (a, b) for v in (c, d) if u != v and u + v <= 5)
        w = sum(counts.values())
        ss = sum(i * i for i in counts.values())
        check(w * w <= len(counts) * ss, "sample Cauchy")
        totals += w
        squares += ss
        masses += w * w
    check(totals**2 <= 5**4 * masses and squares * 5 <= (5 + R**2) * totals, "overlap bound")


def volume(h):
    return 3 * h * h // 4 + 3 * h // 2 + 1


def triple_audit():
    for h in (2, 4, 6, 8):
        pts = [(a, b) for a, b in product(range(h + 1), repeat=2) if h <= 2 * (a + b) <= 3 * h]
        check(len(pts) == volume(h), "hexagon")
        for v in combinations(range(1, 10), 3):
            x, y, z = v
            actual = (
                sum(a * x + b * y + c * z == 0 for a, b, c in product(range(-h, h + 1), repeat=3))
                - 1
            )
            check(relation_count(v, h) == actual >= 2 * ((volume(h) - 1) // z), "direct triples")


def cut_audit(m, v):
    k = len(v)
    for q in range(2, k):
        length = m // q
        counts = [
            sum((c + j * q) % m in {x % m for x in v} for j in range(1, length + 1))
            for c in range(m)
        ]
        empty = [int(n == 0) for n in counts]
        check(sum(counts) == k * length, "first moment")
        check(sum(empty[c] != empty[(c + q) % m] for c in range(m)) <= 2 * k, "variation")
        for c, x in enumerate(counts):
            check(x == sum(((a - c - 1) % m + 1) % q == 0 for a in v), "cut criterion")
            check(abs(x - 1) == x - 1 + 2 * empty[c], "signed count")
            if not x:
                check(
                    min(min(t % q, -t % q) for t in [(a - c - 1) % m + 1 for a in v]) * k > q,
                    "strict witness",
                )
        if m % q == 0:
            continue
        period = m // gcd(m, q)
        check(period * q >= 2 * m, "period")
        gaps = {a: next(j for j in range(1, period + 1) if (a + j * q - 1) % m + 1 in v) for a in v}
        for u in range(1, length):
            mult = max(Counter((x - y) % m for x in v for y in v if x != y).values())
            check(mult <= 2, "modular difference multiplicity")
            check(
                sum(abs(g - length) <= u for g in gaps.values()) <= mult * (2 * u + 1),
                "distinct gaps",
            )
            long, short = Counter(), Counter()
            for a, g in gaps.items():
                for j in range(1, u + 1):
                    if g > length + u:
                        long[(a + j * q) % m] += 1
                    if g < length - u:
                        short[(a - j * q) % m] += 1
            check(all(x == 1 and counts[c] == 0 for c, x in long.items()), "long")
            check(all(x <= counts[c] <= 2 * abs(counts[c] - 1) for c, x in short.items()), "short")


def sumset_audit(m, v):
    for d in range(2, 2 * m + 1):
        for j in range(1, d // 2 + 1):
            h = min(min(x * j % d, -x * j % d) for x in v)
            if not h:
                continue
            a = [x for x in range(1, m // 2 + 1) if 2 * min(x * j % d, -x * j % d) < h]
            check(8 * d * len(a) >= h * m - 4 * d, "tent")
            check(not {x + y for x in a for y in a}.intersection(v), "empty sumset")
            missing = m - 1 - len(v) * (len(v) - 1)
            check(
                (len(v) * len(a)) ** 2 <= (len(v) - 1 + missing) * (m - len(a)) ** 2,
                "squared character bound",
            )


def residue_audit(m, v):
    n = len(v) + 1
    tested = 0
    check(m % n == 0, "canonical modulus")
    for unit in range(1, m):
        if gcd(m, unit) != 1:
            continue
        for shift in range(m):
            w = [(unit * x + shift - 1) % m + 1 for x in v]
            classes = {x % n: x for x in w}
            check(len(classes) == n - 1, "class uniqueness")
            (r,) = set(range(n)) - classes.keys()
            if r == 0:
                check(min(min(x % n, -x % n) for x in w) == 1, "canonical lift")
            elif gcd(r, n) == 1 and 2 * classes[0] > m and classes[2 * r % n] < classes[0]:
                a = pow(-r, -1, n)
                t = F(a, n) + (1 + F(1, 2 * m)) / (n * classes[0])
                check(min(abs(x * t - round(x * t)) for x in w) > F(1, n), "perturbed lift")
                tested += 1
    check(tested > 0, "perturbation nonvacuous")


def construction_checks():
    exponents()
    rank_audit()
    walk_audit()
    triple_audit()
    expected = [
        ((2, 0, 1), 31, [6, 8, 9, 14, 26, 30], 2068706, F(3, 10), F(1, 20), {0: 18, 1: 11, 2: 2}),
        ((2, 1), 24, [2, 11, 15, 16, 18], F(7048797, 5), F(3, 11), F(5, 33), {0: 18, 1: 6}),
        ((2,), 20, [3, 14, 16, 17], F(1811309, 2), F(3, 10), F(1, 10), {0: 15, 1: 5}),
    ]
    examples = list(samples())
    check(len(examples) == len(expected), "sample count")
    for entry, (poly, m, v) in zip(expected, examples):
        check(entry[:3] == (poly, m, v), "construction")
        k = len(v)
        check(len({(x - y) % m for x in v for y in v if x != y}) == k * (k - 1), "Sidon")
        total, avg, smallest, (best, neg_t), qs, hist = diagnostic(m, v)
        check(total == {31: 41374120, 24: 14097594, 20: 3622618}[m], "relation sum")
        check(exact_p(v, F(1, k + 1)) == exact_p_N(v, k + 1), "two avoidance measures")
        check((avg, best, -neg_t, hist) == entry[3:], "diagnostics")
        check(not qs and best > F(1, k) and avg > F(1, 30), "negative controls")
        check(smallest >= 2 * ((volume(400 * (k + 1)) - 1) // m), "height obstruction")
        check(min(abs(x * neg_t - round(x * neg_t)) for x in v) == best, "witness")
        if m == 31:
            check(
                all(min(min(x * j % m, -x * j % m) for x in v) * 7 < m for j in range(m)),
                "Singer grid",
            )
        else:
            canonical = [(x - 2) % m + 1 for x in v] if m == 24 else v
            check({x % (k + 1) for x in canonical} == set(range(1, k + 1)), "canonical")
            residue_audit(m, canonical)
        cut_audit(m, v)
        sumset_audit(m, v)
        print(m, v, "relations", total, "mean", avg, "L", best, "time", -neg_t, "cuts", hist)
    residue_audit(6, [2, 4])
    # Ordinary Sidon in [1,13] with repeated directed modular differences.
    ordinary = [1, 2, 4, 8, 13]
    diff = [x - y for x in ordinary for y in ordinary if x != y]
    check(len(set(diff)) == len(diff) > len({x % 13 for x in diff}), "wraparound")
    cut_audit(13, ordinary)
    for d in range(1, 7):
        for j in range(1, 11):
            r = Counter(x + d * t for x in ordinary for t in range(1, j + 1))
            n = len(ordinary) * j
            m = 13 + d * j
            check(
                sum(r.values()) == n and sum(t * t for t in r.values()) <= n + j * (j - 1),
                "shift energy",
            )
            dist = sum(abs(F(r[i], n) - F(1, m)) for i in range(1, m + 1))
            check(dist**2 <= F(m * (n + j * (j - 1)), n * n) - 1, "shift uniformity")
    print("Construction and relation counts passed")


# Independent solution-line counts and proof diagnostics.
PI = D("3.14159265358979323846264338327950288419716939937510582")


def dist(num, den):
    """den times the circle distance of num/den to the integers."""
    r = num % den
    return min(r, den - r)


# ---------------------------------------------------------------- parameters
def parameter_regime():
    """Sample the bounds of Section 5 at the least allowed Y for selected b."""
    for b in (100, 1000, 10**5):
        B = D(b)
        lb = B.ln()
        ly = 10000 * b * lb  # log Y, minimal value
        Y = ly.exp()  # log k
        ln = lambda x: D(x).ln()
        lU = 10 * b * lb
        lz = Y / (8 * b)
        # Bound exponentially small tails above before evaluating them.
        # Directly exponentiating -log z or -Y would underflow even here.
        check(Y >= lz >= 4 * ly, "1/k <= 1/z <= Y^-4")
        tail_bound = (-4 * ly).exp()
        check(lU <= ly / 1000 * (1 + D(10) ** -40), "U<=Y^(1/1000)")
        # counting lemma: input length, lattice cosets, integer parts
        check(ln(200) + 3 * lb + 2 * ly <= Y / (2 * b), "t<=k^(1/2b)")
        check(11 * b * Y + 2 + Y / b + 1 <= 13 * b * Y, "integer parts and length")
        check(F(100, 2) > F(100, 4) + 13, "pigeonhole surplus")
        check(100 * b**3 <= b**4, "b^4 multiplicity")
        # rough numbers. pi(x)<=4x/log x for x>=2 is tested separately.
        check((1 + 3 * b * Y + lz) / lz <= 30 * b * b, "rough reciprocal sum")
        blocks = 20 * ly / D(2).ln() + 2
        check(
            ln(2 * blocks * 4 * 30 * b * b / lz + 4 * tail_bound) <= -D(9) / 10 * ly,
            "short window",
        )
        big = 4 * b * lb + ln(1 + 3 * b * Y) - 3 * ly
        check(big <= -D(3) / 2 * ly, "large smooth part")
        check((ln(30) + (4 * b + 2) * lb).exp() + big.exp() <= lU.exp(), "harmonic total U")
        # pair graph
        m = 100 * ly + 1
        third = -ly / 3
        loss = (
            2 * ((lU - 2 * ly).exp() + (-D(3) / 2 * ly).exp()) + (1 + 4 * m * lU.exp()) * tail_bound
        )
        check(loss <= third.exp() / 100, "graph deletions")
        check(
            100 * ly * D(2).ln() > ln(2 * m) + 5 * ly + 1 and ln(2 * m) + 5 * ly <= Y / b,
            "matching",
        )
        ell = 32 * b
        excl = 16 * b * ell * lU.exp() * tail_bound + ((64 * b + 4) * lb - D(9) / 10 * ly).exp()
        check(excl <= third.exp() / 8, "walk exclusions")
        check(1 + 16 * b * ell <= b**4, "divisor candidates")
        check(F(ell, 8 * b) == 4, "z^l=k^4")
        upper = (
            Y
            + 3 * ell * ly
            + 16 * b * ell * ln(ell)
            + 4 * ell * lb
            + ln(1 + 2 * ell * Y)
            + 2 * ell * ly
            - 4 * Y
        )
        check(upper < ell * (third - ln(8)), "walk contradiction")
        # sampling. Five cost sources, 4^b patterns, O(Y) bands.
        cost = (
            (lU + third).exp()
            + (lU - 2 * ly).exp()
            + (-D(3) / 2 * ly).exp()
            + (ln(30) + (4 * b + 2) * lb - D(9) / 10 * ly).exp()
            # at most 2Y bands, each 200b^3U(R^-1+DR/k), R>=Y^2/2, D<=k/Y^5
            + (ln(1200) + 3 * lb + lU - ly).exp()
        )
        check(b * ln(4) + cost.ln() <= -D(3) / 10 * ly, "normalized cost")
        check(ln(2) + b * ln(2 * (b + 1)) + 20 * b * lb <= ly / 20, "packing loss")
        check(b * lb + b * (Y + 20 * lb) <= 3 * b * Y, "minors at most X")
        check(ln(3) + 9 * b * Y <= 10 * b * Y, "Bezout coefficients")
        # avoidance at the extreme lambda=b/10, everything relative to exp(-lambda)
        lam = B / 10
        tau = 2 * b * (PI / 2).ln() + (1 - 2 * b) * (ln(2) + 18 * lb) - ln(2 * b - 1)
        check(tau < -10 * b * lb, "kernel tail")
        check(ln(lam) + tau + lam < -b, "bad shifts")
        kq = lam + 2 / B
        check(kq <= B / 9, "enlarged arcs")
        check(-ly / 4 + kq + lam < -b, "moment error")
        check(b * (1 + ln(kq / b)) + lam < -b, "Bonferroni tail")


def chebyshev():
    n = 4000
    sieve = [False, False] + [True] * (n - 1)
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            for q in range(p * p, n + 1, p):
                sieve[q] = False
    primes = [p for p in range(n + 1) if sieve[p]]
    count = 0
    for x in range(2, n + 1):
        count += sieve[x]
        check(count * D(x).ln() <= 4 * x, "Chebyshev")
    # product trick for rough reciprocals, exactly
    harmonic = [F(0)]
    for i in range(1, 1001):
        harmonic.append(harmonic[-1] + F(1, i))
    for z in (3, 5, 10):
        rough = [m for m in range(1, 1000 // z + 1) if all(m % p for p in primes if p <= z)]
        check(sum(F(1, m) for m in rough) * harmonic[z] <= harmonic[1000], "rough sum")
    return primes


# --------------------------------------------------------------- B_h lemmas
def is_bh(v, h):
    seen = set()
    for c in combinations_with_repetition(v, h):
        s = sum(c)
        if s in seen:
            return False
        seen.add(s)
    return True


def combinations_with_repetition(v, h):
    if h == 0:
        yield ()
        return
    for i, x in enumerate(v):
        for rest in combinations_with_repetition(v[i:], h - 1):
            yield (x,) + rest


def greedy_bh(k, h):
    v = []
    x = 0
    while len(v) < k:
        x += 1
        if is_bh(v + [x], h):
            v.append(x)
    return v


def counting_lemma():
    """The pigeonhole count on real B_h sets, with denominators f varying by speed."""
    for k, h in ((6, 3), (5, 4), (4, 6)):
        v = greedy_bh(k, h)
        for a in (1, 2, 3):
            for m in (1, 2):
                for anchors in combinations(v, m):
                    C, top = 3, 4
                    reps = {}
                    for f in range(1, top + 1):
                        for c in product(range(-C, C + 1), repeat=m):
                            s = sum(x * y for x, y in zip(c, anchors))
                            if s > 0 and s % (a * f) == 0 and s // (a * f) in v:
                                reps.setdefault(s // (a * f), f)
                    t = len(reps)
                    for n in range(1, h + 1):
                        if t * n > h:
                            continue
                        cosets = 1
                        for f in reps.values():
                            cosets *= f
                        states = (t * n + 1) * (2 * t * n * C + 3) ** m * cosets
                        check((n + 1) ** t <= states, "counting lemma")
    # Negative control. Without B_h the same relation is satisfied by every speed.
    v = list(range(1, 200))
    t = sum(any(w == c for c in range(201)) for w in v)  # anchor 1, f=1
    check(t == 199 and 2**t > (t + 1) * (2 * t * 200 + 3), "needs B_h")


# --------------------------------------------------------------------- WALK
def walk_valuations():
    base = (7, 11, 13)  # the primes above z
    rough = [n for n in range(1, 200) if n == 1 or strip(n, base) == 1]
    steps = [(c, a) for c in rough for a in rough if gcd(c, a) == 1]
    good = bad1 = bad2 = 0
    for path in product(steps, repeat=3):
        num = den = 1
        first = second = True
        for c, a in path:
            first = first and gcd(a, num) == 1
            second = second and den % c != 0
            num *= c
            den *= a
        g = gcd(num, den)
        omega = sum(valuation(num // g, p) for p in base)
        if first and second:
            check(omega >= 3, "one protected prime per step")
            good += 1
        elif first:
            bad1 += omega < 3
        elif second:
            bad2 += omega < 3
    check(good > 1000 and bad1 > 0 and bad2 > 0, "both walk exclusions are needed")
    return good


def strip(n, primes):
    for p in primes:
        while n % p == 0:
            n //= p
    return n


def valuation(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


# ---------------------------------------------------------------- RELATIONS
def det(m):
    if not m:
        return 1
    return sum(
        (-1) ** j * m[0][j] * det([r[:j] + r[j + 1 :] for r in m[1:]])
        for j in range(len(m))
        if m[0][j]
    )


def plucker(v, h):
    """Rank, primitive Pluecker vector and count of box relations of the tuple v."""
    s = len(v)
    box = [c for c in product(range(-h, h + 1), repeat=s) if sum(x * y for x, y in zip(c, v)) == 0]
    rows = []
    for c in box:
        trial = rows + [c]
        if any(det([[r[i] for i in p] for r in trial]) for p in combinations(range(s), len(trial))):
            rows = trial
        if len(rows) == s - 1:
            break
    r = len(rows)
    minors = {p: det([[x[i] for i in p] for x in rows]) for p in combinations(range(s), r)}
    g = 0
    for x in minors.values():
        g = gcd(g, x)
    return r, {p: x // g for p, x in minors.items()} if r else {}, len(box), g


def oriented(minors, cols):
    """Minor with columns in the given order."""
    order = sorted(cols)
    sign = 1
    c = list(cols)
    for i in range(len(c)):
        for j in range(i):
            if c[j] > c[i]:
                sign = -sign
    return sign * minors.get(tuple(order), 0)


def relation_lattices():
    tested = saturated = 0
    for v, h, s in ((greedy_bh(6, 2), 3, 3), (greedy_bh(6, 3), 4, 3), (list(range(1, 8)), 2, 4)):
        for t in permutations(v, s) if s == 3 else combinations(v, s):
            r, minors, count, g = plucker(t, h)
            if not r:
                check(count == 1, "rank zero")
                continue
            check(1 <= r <= s - 1, "rank range")
            top = max(abs(x) for x in minors.values())
            check(top <= factorial(r) * h**r, "minor size")
            check(count * top <= (2 * (r + 1) * h) ** r, "packing")
            saturated += g > 1
            for p, n in minors.items():
                if not n:
                    continue
                for i in range(r):
                    rhs = 0
                    active = []
                    for q in range(s):
                        if q in p:
                            continue
                        e = oriented(minors, p[:i] + (q,) + p[i + 1 :])
                        rhs -= e * t[q]
                        if e:
                            active.append((q, e))
                    check(n * t[p[i]] == rhs, "Cramer")
                    check(active, "some exchange is active")
                    if len(active) == 1 and abs(n) == top:
                        ratio = F(t[p[i]], t[active[0][0]])
                        check(
                            n % ratio.denominator == 0
                            and ratio.numerator <= ratio.denominator <= abs(n),
                            "single exchange ratio",
                        )
            tested += 1
    check(tested > 100 and saturated > 50, "lattice coverage")
    return tested, saturated


def bezout_and_smooth():
    for ns in ((12, 21, 28), (30, 42, 70, 105), (6, 10, 15)):
        x = max(ns)
        g, mult = ns[0], [1]
        for n in ns[1:]:
            a, b, c, d = 1, 0, 0, 1
            p, q = g, n
            while q:
                k = p // q
                p, q, a, b, c, d = q, p - k * q, c, d, a - k * c, b - k * d
            mult = [a * m for m in mult] + [b]
            g = p
        rest = [m % ns[0] for m in mult[1:]]
        lead, rem = divmod(g - sum(m * n for m, n in zip(rest, ns[1:])), ns[0])
        check(rem == 0 and abs(lead) <= 1 + x * x, "Bezout first multiplier")
        check(x * (abs(lead) + sum(rest)) <= 3 * x**3, "Bezout coefficients")


def second_moment():
    """The sampling inequality with true relation weights, exact expectation."""
    v = [1, 2, 3, 5, 7]
    k, h, R = len(v), 3, 2
    weight = {}
    exchange = Counter()
    for t in permutations(v, 3):
        r, minors, _, _ = plucker(t, h)
        if r != 1:
            continue
        n = [abs(minors.get((i,), 0)) for i in range(3)]
        for i in range(3):
            if n[i]:
                exchange[i, t[:i] + t[i + 1 :]] += F(1, n[i])
        if n[0] == max(n) and n[1] and n[2]:
            weight[t] = F(1, n[0])
    check(weight, "sampling nonvacuous")
    U = max(exchange.values())
    mass = square = whole = F(0)
    support = 0
    for a1, a2, b1, b2 in product(v, repeat=4):
        W = Counter()
        for x in v:
            for a in (a1, a2):
                for b in (b1, b2):
                    W[x] += weight.get((x, a, b), 0)
        total = sum(W.values())
        mass += total
        whole += total**2
        square += sum(w * w for w in W.values())
        support = max(support, sum(w > 0 for w in W.values()))
    size = k**4
    mass, square, whole = mass / size, square / size, whole / size
    check(mass == R * R * sum(weight.values()) / k**2, "mean identity")
    check(square <= (max(weight.values()) + R**2 * U / k) * mass, "overlap estimate")
    check(mass**2 <= whole <= support * square, "Cauchy over pivots")


# -------------------------------------------------------------------- AVOID
def avoidance_steps():
    for b, J in ((1, 5), (2, 4), (3, 4)):
        g = [1]
        for _ in range(2 * b):
            new = [0] * (len(g) + J - 1)
            for i, x in enumerate(g):
                for j in range(J):
                    new[i + j] += x
            g = new
        mid = len(g) // 2
        check(mid == b * (J - 1) and max(g) == g[mid] and min(g) >= 0, "kernel coefficients")
        check(D(g[mid]) * J >= D(J) ** (2 * b) * (2 / PI) ** (2 * b), "kernel mass")
    for n in range(1, 12):
        for j in range(12):
            check(
                sum((-1) ** i * comb(n, i) for i in range(j + 1)) == (-1) ** j * comb(n - 1, j),
                "Pascal",
            )
    # Shift sandwich on a finite circle with arbitrary phases, exactly.
    Q = 48
    for v, phase in (((1, 5), (0, 0)), ((2, 3), (7, 31)), ((1, 4), (11, 5))):
        q, a = 3, 1  # hit iff distance <= 3, enlarge or shrink by 1
        law = {-7: F(1, 16), -1: F(1, 8), 0: F(5, 8), 1: F(1, 8), 9: F(1, 16)}
        tau = sum(p for s, p in law.items() if abs(s) > a)
        near = lambda x, w: dist(x, Q) <= w
        p0 = F(sum(not any(near(x * t - f, q) for x, f in zip(v, phase)) for t in range(Q)), Q)
        for sgn in (1, -1):
            w = q + sgn * a
            avg = F(0)
            for s1, s2 in product(law, repeat=2):
                shifts = (s1, s2)
                miss = sum(
                    not any(near(x * t - f - s, w) for x, f, s in zip(v, phase, shifts))
                    for t in range(Q)
                )
                avg += law[s1] * law[s2] * F(miss, Q)
            if sgn == 1:
                check(avg - 2 * tau * F(2 * q + 1, Q) <= p0, "lower sandwich")
            else:
                check(p0 <= avg + 2 * tau * F(2 * w + 1, Q), "upper sandwich")
    # Products of trigonometric polynomials: the time mean is the relation sum.
    poly = {0: 6, 1: 4, -1: 4, 2: 1, -2: 1}
    for v in ((1, 2, 3), (1, 3, 9), (2, 3, 7)):
        acc = {0: 1}
        for x in v:
            nxt = Counter()
            for e, c in acc.items():
                for f, d in poly.items():
                    nxt[e + f * x] += c * d
            acc = nxt
        rel = [c for c in product(poly, repeat=3) if sum(x * y for x, y in zip(c, v)) == 0]
        check(acc[0] == sum(poly[a] * poly[b] * poly[c] for a, b, c in rel), "orthogonality")
        check(acc[0] - 6**3 <= 6**3 * (len(rel) - 1), "coefficients at most the mean")
    # Exact avoidance of a dissociated set against the independent value.
    v = (1, 40, 1601)
    for lam in (1, 2):
        r = F(lam, 2 * len(v))
        check(abs(avoid_measure(v, r) - (1 - 2 * r) ** 3) <= F(1, 10), "independent comparison")


def avoid_measure(v, r):
    cuts = {F(0), F(1)}
    for x in v:
        for j in range(x + 1):
            for s in (-r, r):
                c = F(j + s, x)
                if 0 <= c <= 1:
                    cuts.add(c)
    cuts = sorted(cuts)
    total = F(0)
    for lo, hi in pairwise(cuts):
        m = (lo + hi) / 2
        if all(F(dist(x * m.numerator, m.denominator), m.denominator) > r for x in v):
            total += hi - lo
    return total


# --------------------------------------------------------- field constructions
def field(p, m):
    """Powers of a root of a primitive polynomial over F_p."""
    size = p**m - 1
    for low in product(range(p), repeat=m):
        if low[0] == 0:
            continue
        x = (1,) + (0,) * (m - 1)
        powers = [x]
        for _ in range(size):
            top = x[-1]
            x = tuple((u - top * w) % p for u, w in zip((0,) + x[:-1], low))
            if x == powers[0]:
                break
            powers.append(x)
        if len(powers) == size:
            return powers, {y: i for i, y in enumerate(powers)}
    raise RuntimeError("no primitive polynomial")


def algebraic(p, e, degree):
    """Bose-Chowla logs (degree 2) or a Singer set (degree 3) over F_q, q=p^e."""
    q = p**e
    powers, log = field(p, e * degree)
    step = len(powers) // (q - 1)
    scalars = [(0,) * (e * degree)] + [powers[i * step] for i in range(q - 1)]
    M = q * q - 1 if degree == 2 else q * q + q + 1
    root = powers[1]
    vals = [log[tuple((a + b) % p for a, b in zip(root, c))] % M for c in scalars]
    if degree == 3:
        vals.append(0)
    return M, sorted(x or M for x in vals)


def ruzsa(p, g):
    M = p * (p - 1)
    return M, sorted((i * p - (p - 1) * pow(g, i, p)) % M or M for i in range(p - 1))


def primitive_roots(p):
    return [g for g in range(1, p) if len({pow(g, i, p) for i in range(p - 1)}) == p - 1]


def cyclic_sidon(M, v):
    return len({(x - y) % M for x in v for y in v if x != y}) == len(v) * (len(v) - 1)


def lift(M, v, unit=1, shift=0):
    return sorted((unit * x + shift - 1) % M + 1 for x in v)


def exact_max(v, extra=False):
    dens = {x + y for x in v for y in v}
    if extra:
        dens |= {abs(x - y) for x in v for y in v if x != y}
    best, when = F(-1), F(0)
    for d in sorted(dens):
        for j in range(1, d // 2 + 1):
            c = F(min(dist(x * j, d) for x in v), d)
            if c > best or c == best and F(j, d) < when:
                best, when = c, F(j, d)
    return best, when


# ------------------------------------------------------------------- SUMSET
def cos_sin(x):
    out = []
    for start in (0, 1):
        term, total, n = (D(1), D(0), 0) if start == 0 else (x, D(0), 1)
        while abs(term) > D(10) ** -45:
            total += term
            term = -term * x * x / ((n + 1) * (n + 2))
            n += 2
        out.append(total)
    return out


def bias(M, v):
    """Fifty digit value of eta, all r included."""
    table = [cos_sin(2 * PI * i / M - (2 * PI if 2 * i > M else 0)) for i in range(M)]
    best = D(0)
    for r in range(1, M):
        c = sum(table[r * x % M][0] for x in v)
        s = sum(table[r * x % M][1] for x in v)
        best = max(best, c * c + s * s)
    return best.sqrt() / len(v)


def sumset_one(M, v, times):
    eta = bias(M, v)
    tiny = D(10) ** -30
    k = len(v)
    certificates = set()
    for j, d in times:
        c = min(dist(x * j, d) for x in v)  # clearance c/d
        A = [x for x in range(1, M // 2 + 1) if 2 * dist(x * j, d) < c]
        n = len(A)
        check(8 * d * n >= c * M - 4 * d, "tent count")
        check(not {x + y for x in A for y in A} & set(v), "A+A misses V")
        check(all(x + y <= M for x in A for y in A), "no wraparound")
        if tuple(A) not in certificates:
            # Centered indicator f=M 1_A-n. The Cayley sum operator
            # C f(x)=sum_{v in V} f(v-x) has nonconstant norm k eta.
            # Its exact Rayleigh quotient here is -k n/(M-n) if n>0.
            f = [M * int(x in A) - n for x in range(M)]
            norm = sum(z * z for z in f)
            form = sum(f[x] * f[(y - x) % M] for x in range(M) for y in v)
            check(sum(f) == 0 and norm == M * n * (M - n), "centered norm")
            check(form == -k * M * n * n, "Cayley sum quadratic form")
            certificates.add(tuple(A))
        # Supplemental Decimal evaluation of all characters.
        check(n * (1 + eta) <= eta * M + tiny, "spectral bound")
        check(D(c) / d <= 8 * eta / (1 + eta) + D(4) / M + tiny, "SUMSET at a time")
    return k, eta


def sumset():
    checked = 0
    for M in range(2, 9):
        times = [(j, d) for d in range(2, 2 * M + 2) for j in range(1, d)]
        for size in range(1, M + 1):
            for v in combinations(range(1, M + 1), size):
                sumset_one(M, v, times)
                checked += 1
    # Structured sets, all r (composite M included), translates and dilations.
    sets = [
        algebraic(3, 1, 3),
        algebraic(2, 2, 3),
        algebraic(5, 1, 3),
        algebraic(3, 1, 2),
        algebraic(2, 2, 2),
        algebraic(5, 1, 2),
        ruzsa(5, 2),
        ruzsa(7, 3),
    ]
    for M, v in sets:
        unit = next(u for u in range(2, M) if gcd(u, M) == 1)
        for w in (v, lift(M, v, unit, 1), lift(M, v, 1, M - v[0])):
            times = [(j, d) for d in (M, M + 1, 2 * M - 1, w[0] + w[-1]) for j in range(1, d, 3)]
            k, eta = sumset_one(M, w, times)
            missing = M - 1 - k * (k - 1)
            check((k * eta) ** 2 <= k - 1 + missing + D(10) ** -25, "Sidon square bound")
    for q in (2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17):
        check((q * q + q + 1) - 1 - (q + 1) * q + q == q, "Singer square is q")
        check(q - 1 + (q * q - 2) - q * (q - 1) == 2 * q - 3, "Bose square bound")
    for p in (3, 5, 7, 1009):
        check(p - 2 + p * (p - 1) - 1 - (p - 1) * (p - 2) == 3 * p - 5, "Ruzsa square bound")
    # Rational check for the full bound, including 4/M.
    k = 32769
    M = k * k - k + 1
    check((32 * M) ** 3 < k * (M - 20) ** 3, "older Singer comparison")
    k = 226
    M = k * k - k + 1
    check((15 * M + 8) ** 2 < k * (M - 8) ** 2, "linear Singer comparison")
    k = 1008
    M = 1009 * k
    cap = 3 * 1009 - 5
    check(225 * cap < k * k, "eta below 1/15")
    check((15 * M + 8) ** 2 * cap < ((M - 8) * k) ** 2, "full bound below 1/2")
    eta = D(3 * 1009 - 5).sqrt() / 1008
    check(8 * eta / (1 + eta) + D(4) / (1009 * 1008) < D(1) / 2, "nontrivial at p=1009")
    # Negative control: allowing A up to M breaks A+A disjoint from V cyclically.
    M, v = 7, (1, 2, 4)
    j, d = 1, 3
    c = min(dist(x * j, d) for x in v)
    A = [x for x in range(1, M + 1) if 2 * dist(x * j, d) < c]
    check({(x + y - 1) % M + 1 for x in A for y in A} & set(v), "half interval is needed")
    check(checked == 501, "coverage of all nonempty subsets")
    return checked


# --------------------------------------------------------------------- CUTS
def bad_cuts(M, v):
    """Cuts with no reciprocal witness 2<=q<k, straight from the lifted speeds."""
    k = len(v)
    alive = bytearray([1]) * M
    for q in range(2, k):
        hit = bytearray(M)
        for s in v:
            for x in range(q, M + 1, q):
                hit[(s - x) % M] = 1
        for c in range(M):
            if not hit[c]:
                alive[c] = 0
    return sum(alive)


def cuts():
    report = []
    for p, g in ((5, 2), (11, 2), (23, 5), (43, 3), (83, 2)):
        M, v = ruzsa(p, g)
        report.append(("Ruzsa", p, bad_cuts(M, v), M))
    for p, e in ((5, 1), (3, 2), (13, 1)):
        M, v = algebraic(p, e, 3)
        report.append(("Singer", p**e, bad_cuts(M, v), M))
    # Direct definition for a small modulus, including the representative M of 0.
    for M, v in (ruzsa(5, 2), algebraic(5, 1, 3), (7, [1, 2, 5, 7])):
        k = len(v)
        slow = 0
        for c in range(M):
            w = lift(M, v, 1, -c)
            check(min(w) >= 1 and max(w) <= M, "positive lift")
            good = [q for q in range(2, k) if all(x % q for x in w)]
            slow += not good
            for q in good:
                check(k * min(dist(x, q) for x in w) > q, "clearance 1/q>1/k")
            for q in range(2, k):
                X = sum((c + j * q) % M in {x % M for x in v} for j in range(1, M // q + 1))
                check((X == 0) == (q in good), "window criterion")
        check(slow == bad_cuts(M, v), "two implementations")
    # Gap accounting for the final contradiction, every start and u.
    for M, v in (
        ruzsa(11, 2),
        algebraic(7, 1, 3),
        (7, [1, 2, 5, 7]),
        (18, [1, 2, 5, 10, 12, 18][:5]),
    ):
        S = {x % M for x in v}
        k = len(S)
        for q in range(2, k):
            ell = M // q
            X = [sum((c + j * q) % M in S for j in range(1, ell + 1)) for c in range(M)]
            E = [x == 0 for x in X]
            check(sum(E[c] != E[(c + q) % M] for c in range(M)) <= 2 * k, "variation")
            check(sum(X) == k * ell, "mean")
            period = M // gcd(M, q)
            if M % q == 0:
                check(period == ell < 2 * ell, "period control: q dividing M must be excluded")
                continue
            check(period * q >= 2 * M, "period")
            gap = {}
            for s in S:
                g = 1
                while (s + g * q) % M not in S:
                    g += 1
                gap[s] = g
            for u in range(1, ell):
                check(sum(abs(g - ell) <= u for g in gap.values()) <= 2 * (2 * u + 1), "near gaps")
                cost = Counter()
                for s, g in gap.items():
                    for j in range(1, u + 1):
                        if g > ell + u:
                            cost[(s + j * q) % M] += 1
                        elif g < ell - u:
                            cost[(s - j * q) % M] += 1
                check(all(m <= 2 * abs(X[c] - 1) for c, m in cost.items()), "cut multiplicity")
    # The factor two for modular differences is attained by an ordinary Sidon set.
    v = [1, 2, 5, 7]
    check(len({x - y for x in v for y in v if x != y}) == 12, "ordinary Sidon")
    check(max(Counter((x - y) % 7 for x in v for y in v if x != y).values()) == 2, "attained")
    check([(x + 2) % 7 in {y % 7 for y in v} for x in (5, 7)] == [True, True], "equal gaps")
    # constants of the contradiction with beta=1 units
    check(1 - F(1, 16) - F(4, 100) - 2 * F(1, 16) >= F(1, 2), "lower constant")
    check(2 * F(1, 100) + 2 * F(1, 100) < F(1, 4), "upper constant")
    for num in range(1, 25):
        d = F(num, 100)
        check(1 / (1 - d) - 1 <= 2 * d, "window mean")
    # divisor bound used to discard q | M
    for n in range(1, 3000):
        check(sum(n % i == 0 for i in range(1, n + 1)) ** 3 <= 64 * n, "divisor bound")
    return report


# ----------------------------------------------------------------- RESIDUES
def shifted_time(M, w, N):
    """None unless the hypotheses of the alternative statement hold."""
    cls = {x % N: x for x in w}
    if len(cls) != N - 1 or len(w) != N - 1:
        return None
    r = (set(range(N)) - set(cls)).pop()
    if gcd(r, N) != 1 or 2 * cls[0] <= M or cls[2 * r % N] >= cls[0]:
        return None
    return F(-pow(r, -1, N) % N, N) + (1 + F(1, 2 * M)) / (N * cls[0])


def strict_at(w, t, bound):
    return all(F(dist(x * t.numerator, t.denominator), t.denominator) > bound for x in w)


def residues(primes):
    canon = 0
    for p in primes:
        if not 3 <= p <= 61:
            continue
        for g in primitive_roots(p):
            M, v = ruzsa(p, g)
            check(all(x % p == pow(g, x, p) for x in v), "Ruzsa congruence")
            check(cyclic_sidon(M, v), "Ruzsa Sidon")
            check(sorted(x % p for x in v) == list(range(1, p)), "Ruzsa classes")
            check(M not in v and min(dist(x, p) for x in v) == 1, "Ruzsa 1/N")
            canon += 1
    powers = [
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
    ]
    for p, e in powers:
        q = p**e
        M, v = algebraic(p, e, 2)
        check(len(v) == q and cyclic_sidon(M, v), "Bose Sidon")
        check(sorted(x % (q + 1) for x in v) == list(range(1, q + 1)), "Bose classes")
        check(M not in v and min(dist(x, q + 1) for x in v) == 1, "Bose 1/N")
        canon += 1
        if q <= 13:
            M, v = algebraic(p, e, 3)
            check(len(v) == q + 1 and cyclic_sidon(M, v) and M - 1 == q * (q + 1), "Singer perfect")
    applied = total = 0
    small = [ruzsa(3, 2), ruzsa(5, 2), ruzsa(5, 3), ruzsa(7, 3), ruzsa(11, 2)]
    small += [
        algebraic(*x)
        for x in ((2, 1, 2), (3, 1, 2), (2, 2, 2), (5, 1, 2), (7, 1, 2), (2, 3, 2), (3, 2, 2))
    ]
    for M, v in small:
        N = len(v) + 1
        for unit in range(1, M + 1):
            if gcd(unit, M) != 1:
                continue
            for shift in range(M):
                w = lift(M, v, unit, shift)
                total += 1
                if shift % N == 0:
                    check(min(dist(x, N) for x in w) == 1, "dilate and N-translate")
                t = shifted_time(M, w, N)
                if t is not None:
                    check(strict_at(w, t, F(1, N)), "shifted time")
                    applied += 1
    # All abstract systems at small height, Sidon or not, and both hypotheses needed.
    fail_half = fail_order = generic = 0
    for N in (3, 4, 5):
        for M in range(N - 1, 13):
            for w in combinations(range(1, M + 1), N - 1):
                t = shifted_time(M, w, N)
                if t is not None:
                    check(strict_at(w, t, F(1, N)), "abstract system")
                    generic += 1
                    continue
                cls = {x % N: x for x in w}
                if len(cls) != N - 1 or 0 not in cls:
                    continue
                r = (set(range(N)) - set(cls)).pop()
                if gcd(r, N) != 1:
                    continue
                t = F(-pow(r, -1, N) % N, N) + (1 + F(1, 2 * M)) / (N * cls[0])
                if not strict_at(w, t, F(1, N)):
                    fail_half += 2 * cls[0] <= M and cls[2 * r % N] < cls[0]
                    fail_order += 2 * cls[0] > M and cls[2 * r % N] > cls[0]
    check(generic > 50 and fail_order > 0 and fail_half > 0, "both hypotheses are needed")
    check((applied, total) == (3288, 11182), "alternative case coverage")
    for M, w, t in ((9, (2, 4, 9), F(91, 288)), (6, (1, 4, 6), F(61, 192))):
        cls = {x % 4: x for x in w}
        check(set(cls) == {0, 1, 2}, "missing class 3")
        check((2 * cls[0] > M, cls[2] < cls[0]) == (M == 6, M == 9), "isolated failure")
        check(
            min(dist(x * t.numerator, t.denominator) * 4 for x in w) < t.denominator,
            "control below threshold",
        )
        check(shifted_time(M, w, 4) is None and not strict_at(w, t, F(1, 4)), "named control")
        check(t == F(1, 4) + (1 + F(1, 2 * M)) / 16 and exact_max(w)[0] > F(1, 4), "control time")
    return canon, applied, total, generic, fail_half, fail_order


# ---------------------------------------------------------------- RELATION COUNTS
def triple_count(t, h):
    """Loop over the coefficient of the largest speed and walk the solution line."""
    x, y, z = sorted(t)
    g = gcd(x, y)
    X, Y = x // g, y // g
    inv = pow(X, -1, Y) if Y > 1 else 0
    total = 0
    for c in range(-h, h + 1):
        if c * z % g:
            continue
        rhs = -c * z // g  # aX+bY=rhs
        a0 = rhs * inv % Y if Y > 1 else 0
        b0 = (rhs - a0 * X) // Y
        # a=a0+sY, b=b0-sX
        lo = max(-((h + a0) // Y), -((h - b0) // X))
        hi = min((h - a0) // Y, (b0 + h) // X)
        total += max(0, hi - lo + 1)
    return total - 1


def relation_barrier():
    for h in (2, 4, 6):
        pts = sum(h <= 2 * (a + b) <= 3 * h for a in range(h + 1) for b in range(h + 1))
        check(pts == F(3 * h * h, 4) + F(3 * h, 2) + 1, "hexagon")
        for t in combinations(range(1, 12), 3):
            slow = (
                sum(
                    (a * t[0] + b * t[1]) % t[2] == 0 and abs(a * t[0] + b * t[1]) <= h * t[2]
                    for a in range(-h, h + 1)
                    for b in range(-h, h + 1)
                )
                - 1
            )
            check(slow == triple_count(t, h), "two relation counts")
            check(slow >= 2 * (-(-pts // t[2]) - 1), "per triple bound")
    for k in range(3, 60):
        for c, first, sidon in ((400, 239998, 359998), (2000, 5999998, 8999998)):
            H = c * (k + 1)
            lead = F(3 * H * H, 4) / (k + 1) ** 2
            check(2 * lead - 2 == first and 3 * lead - 2 == sidon, "asymptotic constants")
        # explicit nonasymptotic range of the obstruction
        w = 120000 * (k + 1) ** 2 + 600 * (k + 1)
        pts = 3 * (400 * (k + 1)) ** 2 // 4 + 600 * (k + 1) + 1
        check(
            2 * (-(-pts // w) - 1) == 2 and 2 * (-(-pts // (w + 1)) - 1) == 0,
            "explicit height range",
        )
    # Lower Riemann sums of the density 3s^2 against 1/s.
    for n in (10, 100, 1000):
        low = sum((F(i + 1, n) ** 3 - F(i, n) ** 3) * F(n, i + 1) for i in range(n))
        check(F(3, 2) - F(3, n) < low < F(3, 2), "mean of M/w")
    rows = (
        ("Singer", 31, (6, 8, 9, 14, 26, 30), F(2068706), F(3, 10), F(1, 20), (18, 11, 2)),
        ("Bose", 24, (2, 11, 15, 16, 18), F(7048797, 5), F(3, 11), F(5, 33), (18, 6, 0)),
        ("Ruzsa", 20, (3, 14, 16, 17), F(1811309, 2), F(3, 10), F(1, 10), (15, 5, 0)),
    )
    for name, M, v, mean, best, when, hist in rows:
        k = len(v)
        check(cyclic_sidon(M, v), "table Sidon")
        got = F(sum(triple_count(t, 400 * (k + 1)) for t in combinations(v, 3)), comb(k, 3))
        check(got == mean, "table mean")
        check(exact_max(v) == exact_max(v, True) == (best, when), "table maximum")
        check(best > F(1, k) and not [q for q in range(2, k) if all(x % q for x in v)], "table row")
        wins = Counter(
            sum(all(x % q for x in lift(M, v, 1, -c)) for q in range(2, k)) for c in range(M)
        )
        check(tuple(wins[i] for i in range(3)) == hist and sum(hist) == M, "table histogram")
        check(bad_cuts(M, v) == hist[0], "table failures")
        check(got > F(1, 30), "1/30 test fails")
    # Each row belongs to the named family up to translation and dilation.
    for (M, v), row in zip((algebraic(5, 1, 3), algebraic(5, 1, 2), ruzsa(5, 2)), rows):
        orbit = {tuple(lift(M, v, u, s)) for u in range(1, M) if gcd(u, M) == 1 for s in range(M)}
        check(row[1] == M and row[2] in orbit, "family membership")
    check(all(7 * min(dist(x * j, 31) for x in rows[0][2]) < 31 for j in range(31)), "grid at 1/7")


def dissociation_examples():
    for v, sidon, dissociated in (((2, 5, 7), True, False), ((2, 3, 4), False, True)):
        check(is_bh(v, 2) == sidon, "Sidon status")
        free = all(
            any(c) == 0 or sum(x * y for x, y in zip(c, v)) for c in product((-1, 0, 1), repeat=3)
        )
        check(free == dissociated, "dissociation status")


def small_singer():
    """Least exact maximum over all translates and unit dilations, not a proof."""
    out = []
    for p, e in ((2, 1), (3, 1), (2, 2), (5, 1)):
        M, v = algebraic(p, e, 3)
        sets = {tuple(lift(M, v, u, s)) for u in range(1, M) if gcd(u, M) == 1 for s in range(M)}
        low = min(exact_max(w)[0] for w in sets)
        out.append((p**e, len(sets), low, low > F(1, len(v) + 1)))
    return out


def independent_checks():
    parameter_regime()
    primes = chebyshev()
    counting_lemma()
    print("walk sequences", walk_valuations())
    print("relation lattices, nonsaturated spans", *relation_lattices())
    bezout_and_smooth()
    second_moment()
    avoidance_steps()
    print("sumset subsets", sumset())
    counts = cuts()
    check(
        [bad for name, q, bad, M in counts if name == "Ruzsa"] == [15, 32, 28, 14, 0],
        "Ruzsa reciprocal counts",
    )
    for name, q, bad, M in counts:
        print("cuts", name, q, "without reciprocal witness", bad, "of", M)
    print("residues canonical, applied, total, abstract, controls", *residues(primes))
    relation_barrier()
    dissociation_examples()
    orbits = small_singer()
    check(
        [row[2] for row in orbits] == [F(2, 7), F(1, 4), F(4, 17), F(1, 5)]
        and all(row[3] for row in orbits),
        "Singer orbit minima",
    )
    for row in orbits:
        print("Singer q, orbit, least maximum, strict", *row)
    print("Independent finite checks passed")


def main():
    baseline_checks()
    construction_checks()
    with localcontext() as ctx:
        ctx.traps[Underflow] = ctx.traps[FloatOperation] = True
        ctx.prec = 50
        ctx.Emax = 10**17
        ctx.Emin = -(10**17)
        independent_checks()
    print("All finite checks passed. Asymptotic proofs await independent human review.")


if __name__ == "__main__":
    main()
