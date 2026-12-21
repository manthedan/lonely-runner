"""Wave 43B independent exact adversarial audit verifier for Wave 42D.

Reuses native/oracle.py (exact_L, dist_to_int) unmodified.
Zero binary floats, zero float()/eval()/exec(), zero assert statements, -OB-safe.
"""
from fractions import Fraction as F
from itertools import combinations
from math import ceil, comb, factorial, gcd, lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
for _cand in (HERE.parents[1], HERE.parent / "repo_ref" / "native"):
    if (_cand / "oracle.py").is_file():
        if str(_cand) not in sys.path:
            sys.path.insert(0, str(_cand))
        break
else:
    raise RuntimeError("Could not locate native/oracle.py")

from oracle import dist_to_int, exact_L  # noqa: E402


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def exp_lo(x, terms=40):
    """Exact rational lower bound for exp(x), x >= 0."""
    check(x >= 0, ("exp_lo requires x >= 0", x))
    total = F(0)
    term = F(1)
    for n in range(terms):
        total += term
        term = term * x / (n + 1)
    return total


def exp_hi(x, terms=40):
    """Exact rational upper bound for exp(x), x >= 0 (requires x < terms/2)."""
    check(x >= 0 and 2 * x < terms, ("exp_hi domain", x, terms))
    total = F(0)
    term = F(1)
    for n in range(terms):
        total += term
        term = term * x / (n + 1)
    # Remainder <= term * sum_{j>=0} (x / (terms+1))^j = term / (1 - x/(terms+1))
    ratio = x / (terms + 1)
    check(ratio < 1, ("exp_hi ratio", ratio))
    return total + term / (1 - ratio)


def exp_neg_hi(x, terms=50):
    """Exact rational upper bound for exp(-x) = 1/exp(x), x >= 0."""
    return F(1) / exp_lo(x, terms=terms)


def exp_neg_lo(x, terms=50):
    """Exact rational lower bound for exp(-x) = 1/exp(x), x >= 0."""
    return F(1) / exp_hi(x, terms=max(terms, int(ceil(2 * x)) + 5))


def ln_lo(x, terms=40):
    """Exact rational lower bound for ln(x), x > 0."""
    check(x > 0, ("ln_lo domain", x))
    # Reduce x = 2^m * u with 1 <= u < 2, then use u = (1+t)/(1-t), t = (u-1)/(u+1) in [0, 1/3).
    m = 0
    u = F(x)
    while u >= 2:
        u /= 2
        m += 1
    while u < 1:
        u *= 2
        m -= 1
    # ln(2) = 2 * sum_{j>=0} (1/3)^(2j+1) / (2j+1)
    t2 = F(1, 3)
    ln2_lo = F(0)
    ln2_hi = F(0)
    p = t2
    for j in range(terms):
        ln2_lo += p / (2 * j + 1)
        p *= t2 * t2
    ln2_hi = ln2_lo + p / ((2 * terms + 1) * (1 - t2 * t2))
    ln2_lo *= 2
    ln2_hi *= 2
    t = (u - 1) / (u + 1)
    p = t
    lnu_lo = F(0)
    for j in range(terms):
        lnu_lo += p / (2 * j + 1)
        p *= t * t
    lnu_lo *= 2
    return (m * ln2_lo if m >= 0 else m * ln2_hi) + lnu_lo


def ln_hi(x, terms=40):
    """Exact rational upper bound for ln(x), x > 0."""
    check(x > 0, ("ln_hi domain", x))
    m = 0
    u = F(x)
    while u >= 2:
        u /= 2
        m += 1
    while u < 1:
        u *= 2
        m -= 1
    t2 = F(1, 3)
    ln2_lo = F(0)
    p = t2
    for j in range(terms):
        ln2_lo += p / (2 * j + 1)
        p *= t2 * t2
    ln2_hi = (ln2_lo + p / ((2 * terms + 1) * (1 - t2 * t2))) * 2
    ln2_lo *= 2
    t = (u - 1) / (u + 1)
    p = t
    lnu_lo = F(0)
    for j in range(terms):
        lnu_lo += p / (2 * j + 1)
        p *= t * t
    lnu_hi = (lnu_lo + p / ((2 * terms + 1) * (1 - t * t))) * 2
    return (m * ln2_hi if m >= 0 else m * ln2_lo) + lnu_hi


def audit_floor():
    # Strict floor, partition bound, and equality at t = gamma = 1/d.
    for m in range(1, 31):
        for d in range(2, 19):
            for n in range(1, d // 2 + 1):
                gamma = F(n, d)
                b = ceil((m + 1) * gamma) - 1
                check(b >= ceil(F(m + 1, ceil(1 / gamma))) - 1, ("partition", m, gamma))
                for mult in (1, 3):
                    den = d * mult
                    for j in range(den):
                        t = F(j, den)
                        strict_hits = sum(dist_to_int(v * t) < gamma for v in range(1, m + 1))
                        check(strict_hits >= b, ("floor", m, gamma, t, strict_hits, b))
                        if n == 1 and j == mult:
                            check(strict_hits == b == m // d, ("equality", m, d, strict_hits, b))
    # Closed-hit non-doubling at t = 1/d, gamma = 1/d - 1/(100d), d >= 3.
    for d in range(3, 17):
        gamma = F(1, d) - F(1, 100 * d)
        for m in range(1, 41):
            closed_hits = sum(dist_to_int(F(v, d)) <= gamma for v in range(1, m + 1))
            check(closed_hits == m // d and closed_hits <= m * F(1, d), ("closed-nondouble", d, m))
    # Explicit maximizing half-open arc witness including coincidences.
    for t in (F(1, 2), F(1, 3), F(2, 5), F(3, 7)):
        for gamma in (F(1, 6), F(1, 4), F(1, 2)):
            for m in range(1, 19):
                xs = [(j * t) % 1 for j in range(m + 1)]
                best = []
                for x0 in xs:
                    # Half-open arc [x0, x0 + gamma) mod 1
                    hit = [j for j, x in enumerate(xs) if (x - x0) % 1 < gamma]
                    if len(hit) > len(best):
                        best = hit
                b = ceil((m + 1) * gamma) - 1
                check(len(best) >= b + 1, ("arc-max", t, gamma, m))
                j0 = best[0]
                diffs = [j - j0 for j in best[1:]]
                check(len(diffs) == len(set(diffs)), ("distinct-diffs", diffs))
                check(all(1 <= v <= m and dist_to_int(v * t) < gamma for v in diffs),
                      ("strict-diff", t, gamma, m, diffs))
    print("PASS audit_floor: strict floor, closed non-doubling, explicit arc witnesses")


def audit_net_and_sign_repair():
    # Exact oracle_L continuous feasibility vs net bound.
    for m in range(4, 11):
        for k in range(2, m // 2 + 1):
            samples = list(combinations(range(1, m + 1), k))
            S = sum(F(1, m - i) for i in range(k))
            check(S >= F(k, m) + F(k * (k - 1), 2 * m * m), ("S-bound", m, k))
            for delta in (F(1, 5), F(1, 3), F(1, 2)):
                gamma = delta - F(1, 12)
                T = ceil(m / (2 * (delta - gamma)))
                b = ceil((m + 1) * gamma) - 1
                check(F(m, 2 * T) <= delta - gamma, ("lip", m, T))
                wins = [
                    set(v for v in range(1, m + 1) if dist_to_int(F(j * v, T)) >= gamma)
                    for j in range(T)
                ]
                count = 0
                for V in samples:
                    L_val, _ = exact_L(V)
                    if L_val >= delta:
                        check(any(W.issuperset(V) for W in wins), ("net-cover", V, delta, L_val))
                        count += 1
                total = sum(comb(len(W), k) for W in wins)
                check(count <= total <= T * comb(m - b, k), ("net-count", m, k, delta))
                ratio = F(comb(m - b, k), len(samples))
                check(ratio <= exp_neg_hi(b * S), ("hyp-exp", m, k, b, ratio))
    # Adversarial counterexample showing why naive (M*gamma-1)*S >= (M*gamma-1)*k/M flips sign.
    k0, m0, delta0 = 10, 20, F(101, 1000)
    gamma0 = delta0 - F(1, k0)
    S0 = sum(F(1, m0 - i) for i in range(k0))
    check(k0 * delta0 <= F(3, 2) and m0 * gamma0 - 1 < 0, ("sign-witness-hyp",))
    check((m0 * gamma0 - 1) * S0 < (m0 * gamma0 - 1) * F(k0, m0), ("sign-flip-confirmed",))
    # Repaired split holds unconditionally for all k>=2, M>=2k, 1/k < delta <= 1/2.
    for k in (2, 3, 5, 10, 20, 50):
        for m in (2 * k, 2 * k + 1, 5 * k, k * k):
            for eps in (F(1, 1000), F(1, 100), F(1, 10), F(1, 4)):
                delta = F(1, k) + eps
                if delta > F(1, 2):
                    continue
                gamma = delta - F(1, k)
                T = ceil(m / (2 * (delta - gamma)))
                check(T <= m * k, ("T-le-Mk", m, k))
                b = ceil((m + 1) * gamma) - 1
                S = sum(F(1, m - i) for i in range(k))
                if k * delta <= F(3, 2):
                    check(b * S >= 0 >= k * delta - F(3, 2), ("branch-low", k, m, delta))
                else:
                    check(m * gamma - 1 > 0, ("branch-high-pos", k, m, delta))
                    check(b * S >= (m * gamma - 1) * S >= (m * gamma - 1) * F(k, m) >= k * delta - F(3, 2),
                          ("branch-high", k, m, delta))
    print("PASS audit_net_and_sign_repair: exact_L net cover and sign-split repair")


def audit_shift_and_doob():
    # Exact check of log(1-y) >= -2y <=> exp(-2y) <= 1-y on [0, 1/2].
    for num in range(0, 21):
        y = F(num, 40)
        check(exp_neg_hi(2 * y, terms=35) <= 1 - y, ("log-ineq", y))
    # Exact check of constants in THM_W42D_SHIFT and THM_W42D_PHASE.
    check(F(2, 4) * 16 * 16 == 128, "const-128")
    check(12 * 32 == 384, "const-384")
    # Exact filtration-level Doob range width check on shifted arbitrary speeds.
    speeds = (2, 3, 5, 6, 10, 15)
    shifts = (F(0), F(1, 12), F(1, 4), F(5, 12), F(7, 12), F(11, 12))
    m = len(speeds)
    for q in (F(1, 6), F(1, 2)):
        N = 12 * lcm(*speeds)
        rows = [
            [int(dist_to_int(F(v * (2 * j + 1), 2 * N) + a) <= q / 2) for j in range(N)]
            for v, a in zip(speeds, shifts)
        ]
        for v, row in zip(speeds, rows):
            check(sum(row) == N * q, ("marginal", v, q))
        cols = list(zip(*rows))
        k = 3
        P = {
            V: F(sum(all(not col[i] for i in V) for col in cols), N)
            for V in combinations(range(m), k)
        }
        A = F(m, m - k + 1)
        check(sum(P.values()) >= len(P) * max(F(0), 1 - A * q) ** k, ("jensen", q))
        # Check conditional Doob range width <= q at every depth j = 1, 2, 3.
        for prefix_len in range(k):
            for prefix in combinations(range(m), prefix_len):
                pset = set(prefix)
                rem = [u for u in range(m) if u not in pset]
                fvals = []
                for u in rem:
                    rest = [w for w in rem if w != u]
                    tail_sets = list(combinations(rest, k - prefix_len - 1))
                    avg = sum(P[tuple(sorted(prefix + (u,) + S))] for S in tail_sets) / len(tail_sets)
                    fvals.append(avg)
                check(max(fvals) - min(fvals) <= q, ("doob-width", q, prefix, max(fvals) - min(fvals)))
    print("PASS audit_shift_and_doob: exact filtration Doob width <= q and log/constant bounds")


def audit_pair_and_bridge_identities():
    # Adversarial populations: interval, geometric, smooth, shifted interval, primes.
    populations = [
        ("interval", tuple(range(1, 13))),
        ("geometric", tuple(2 ** i for i in range(12))),
        ("smooth", (1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 36)),
        ("shifted_ap", tuple(50 + i for i in range(12))),
        ("primes", (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)),
    ]
    for name, speeds in populations:
        m = len(speeds)
        H_lo = 1 + ln_lo(m)
        H_hi = 1 + ln_hi(m)
        # Harmonic sum bound H_m <= 1 + ln(m).
        H_m = sum(F(1, h) for h in range(1, m + 1))
        check(H_m <= H_lo, ("harmonic-ln", name, m))
        check(2 * H_m + F(1, m) <= 3 * H_lo, ("harmonic-3H", name, m))
        for q in (F(1, 10), F(1, 3), F(1, 2), F(5, 6)):
            s2 = F(0)
            s1 = F(0)
            for u in speeds:
                for v in speeds:
                    g = gcd(u, v)
                    h = max(u // g, v // g)
                    s2 += (q / h) ** 2
                    s1 += q / h
            check(s2 / (m * m) <= 3 * H_lo * q * q / m, ("pair-D2", name, q))
            check((s1 / (m * m)) ** 2 <= 3 * H_lo * q * q / m, ("pair-var", name, q))
    # Height-counting bound on [1, M] for M <= 40.
    for m in range(1, 41):
        H_lo = 1 + ln_lo(m)
        total_inv_h = F(0)
        for u in range(1, m + 1):
            for v in range(1, m + 1):
                g = gcd(u, v)
                total_inv_h += F(1, max(u // g, v // g))
        check(total_inv_h <= 2 * m * H_lo, ("interval-height-count", m))
    # Exact Bridge identity, good/bad split, and anti-diagonal s = -t resonance absorption.
    for label, speeds, shifts in [
        ("unshifted_interval", (1, 2, 3, 4, 5, 6), (F(0),) * 6),
        ("shifted_mixed", (1, 2, 3, 5, 6), (F(0), F(1, 12), F(1, 6), F(1, 4), F(1, 3))),
    ]:
        m = len(speeds)
        q = F(1, 2)
        w = 1 - q
        H_lo = 1 + ln_lo(m)
        H_hi = 1 + ln_hi(m)
        z = F(1, 12)
        k = 2
        N = 12 * lcm(*speeds)
        rows = [
            [int(dist_to_int(F(v * (2 * j + 1), 2 * N) + a) <= q / 2) for j in range(N)]
            for v, a in zip(speeds, shifts)
        ]
        cols = list(zip(*rows))
        gs = [F(sum(col), m) for col in cols]
        good_idx = [j for j in range(N) if abs(gs[j] - q) <= z]
        m_meas = F(len(good_idx), N)
        var_g = sum((g - q) ** 2 for g in gs) / N
        check((1 - m_meas) * z * z <= var_g, ("chebyshev-G", label))
        ex = F(0)
        ex2 = F(0)
        bad_pairs = 0
        for j in good_idx:
            A = cols[j]
            ex += (1 - gs[j]) ** k
            for l in good_idx:
                B = cols[l]
                ov = F(sum(x * y for x, y in zip(A, B)), m)
                D = ov - q * (gs[j] + gs[l]) + q * q
                f_ts = F(sum((1 - x) * (1 - y) for x, y in zip(A, B)), m)
                check(f_ts == w * w - w * (gs[j] + gs[l] - 2 * q) + D, ("bridge-id", label))
                if abs(D) <= z:
                    check(f_ts <= w * w + 3 * z, ("bridge-good", label))
                else:
                    # Includes diagonal j == l and anti-diagonal t_l == 1 - t_j!
                    check(f_ts <= 1 - gs[j] <= w + z, ("bridge-bad", label))
                    bad_pairs += 1
                ex2 += f_ts ** k
        ex /= N
        ex2 /= N * N
        check(ex >= m_meas * (w - z) ** k, ("bridge-EX", label))
        d2 = F(0)
        for u, rA in zip(speeds, rows):
            for v, rB in zip(speeds, rows):
                R = F(sum(x * y for x, y in zip(rA, rB)), N) - q * q
                d2 += R * R
        d2 /= m * m
        check(F(bad_pairs, N * N) * z * z <= d2, ("bridge-markov", label))
        check(ex2 <= (w * w + 3 * z) ** k + (d2 / (z * z)) * (w + z) ** k, ("bridge-EX2", label))
        if label == "unshifted_interval":
            # Confirm anti-diagonal symmetry actually occurs on unshifted [1, M].
            j_test = 1
            j_anti = N - 1 - j_test
            check(cols[j_test] == cols[j_anti], ("anti-diagonal-symmetry",))
    print("PASS audit_pair_and_bridge_identities: adversarial pairs, resonances, bridge split")


def audit_interval_and_phase():
    # Exact check: e^2 < 8 => ln(8) > 2 > 3/2.
    check(exp_hi(F(2), terms=30) < 8, "e^2 < 8")
    # Exact check: e^46 > 46^12 and e^45 < 45^12.
    check(12 * ln_hi(46, terms=35) < 46, "46^12 < e^46")
    check(12 * ln_lo(45, terms=35) > 45, "45^12 > e^45")
    # Exact check: 1 - e^{-y} >= y/2 on [0, 1].
    for num in range(0, 21):
        y = F(num, 20)
        check(1 - exp_neg_hi(y, terms=35) >= y / 2, ("exp-linear-floor", y))
    # Exact check: (1 - e^{-1/2})/2 > 1/7 > 1/384.
    check((1 - exp_neg_hi(F(1, 2), terms=35)) / 2 > F(1, 7) > F(1, 384), "tail-const")
    # Exact check of THM_W42D_INTERVAL prefactor <= 64k/M and exponent >= (k/(16M)) ln N.
    for k in (5, 6, 10, 20, 50, 100):
        for m in (2 * k, 2 * k + 1, 5 * k, k * k):
            N = m * k
            lnN_lo = ln_lo(N, terms=35)
            lnN_hi = ln_hi(N, terms=35)
            if lnN_hi / k > F(1, 2):
                continue
            H_hi = 1 + ln_hi(m, terms=35)
            q_lo = 2 * (lnN_lo - 1) / k
            check(q_lo > 0, ("interval-q-pos", k, m))
            check(32 * H_hi / (m * q_lo) <= F(64 * k, m), ("interval-prefactor", k, m))
            check((lnN_lo - F(3, 2)) * F(k - 1, 2 * m) >= F(k, 16 * m) * lnN_hi,
                  ("interval-exponent", k, m))
    # Exact check of intermediate regime H/q <= 4k when ln(M) >= 4 (use M >= 55 since ln(55) > 4).
    check(ln_lo(55, terms=35) > 4, "ln(55) > 4")
    for m in (55, 100, 1000, 100000):
        lnM_lo = ln_lo(m, terms=35)
        lnM_hi = ln_hi(m, terms=35)
        H_hi = 1 + lnM_hi
        # q = ((1+eps)*lnM - 2)/k >= (lnM - 2)/k >= lnM / (2k)
        check(H_hi / ((lnM_lo - 2) / 1) <= 4, ("intermediate-H-over-q", m))
    # Exact oracle_L check of linear-height counterexample [M, 2M) winning at t = 1/(3M).
    for m in (4, 6, 10, 14):
        pop = tuple(range(m, 2 * m))
        t_w = F(1, 3 * m)
        check(all(dist_to_int(v * t_w) >= F(1, 3) for v in pop), ("linear-ce-time", m))
        for V in combinations(pop, min(3, m)):
            L_val, _ = exact_L(V)
            check(L_val >= F(1, 3), ("linear-ce-L", m, V, L_val))
    print("PASS audit_interval_and_phase: exact log/exp thresholds, prefactors, [M,2M) witness")


if __name__ == "__main__":
    audit_floor()
    audit_net_and_sign_repair()
    audit_shift_and_doob()
    audit_pair_and_bridge_identities()
    audit_interval_and_phase()
    print("ALL WAVE 43B ADVERSARIAL CHECKS PASSED")
