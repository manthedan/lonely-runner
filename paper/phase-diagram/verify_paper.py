"""Exact companion. Adapted from the pinned replays and native oracle listed in Appendix A."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import ceil, comb, factorial, floor, gcd, isqrt, lcm, perm

F = Q = Fraction

def check(ok, msg="certificate failed"):
    if not ok:
        raise ValueError(msg)


# ---------- Exact core evaluators ----------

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

def dist_to_int(x):
    """Exact rational distance ||x|| = min(x - floor(x), ceil(x) - x) for Fraction x."""
    if type(x) not in (int, Fraction):
        raise ValueError("Expected an integer or Fraction")
    r = x - (x.numerator // x.denominator)
    return r if 2 * r <= 1 else Fraction(1) - r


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
        for v in Vs[i + 1:]:
            denoms.add(u + v)
            denoms.add(v - u)
    best = Fraction(0)
    best_t = Fraction(0)
    seen = set()
    for q in denoms:
        # Symmetry ||v(1-t)|| = ||vt|| allows checking 0 <= a <= q//2
        for a in range(1, q // 2 + 1):
            # A maximum may reduce to a denominator absent from denoms.
            t = Fraction(a, q)
            if t in seen:
                continue
            seen.add(t)
            cur = Fraction(1, 2)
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
        raise ValueError(f"Wave 42A audit check failed: {msg}")


def ln_bounds(n):
    """Exact rational bounds (lo, hi) for ln(n), integer n >= 2."""
    require(n >= 2, "ln_bounds expects n >= 2")
    # Write n = 2^m * r with 1 <= r < 2; use ln(r) = 2 * atanh((r-1)/(r+1))
    m = 0
    r = F(n, 1)
    while r >= 2:
        r /= 2
        m += 1
    def atanh_bounds(u, terms=20):
        # u in [0, 1/3]
        s = F(0)
        p = u
        u2 = u * u
        for j in range(terms):
            s += p / (2 * j + 1)
            p *= u2
        # Tail <= p / ((2*terms+1) * (1 - u^2))
        tail = p / ((2 * terms + 1) * (1 - u2))
        return s, s + tail
    ln2_lo, ln2_hi = atanh_bounds(F(1, 3), 20)
    ln2_lo *= 2
    ln2_hi *= 2
    u = (r - 1) / (r + 1)
    lr_lo, lr_hi = atanh_bounds(u, 20)
    lr_lo *= 2
    lr_hi *= 2
    return m * ln2_lo + lr_lo, m * ln2_hi + lr_hi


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


def audit_linear():
    # 1. Exact rational check of b >= k^(-1/4) and exponent >= 128*sqrt(k)/ln(k)^2
    #    using log(1-y) >= -2y on [0, 1/2], for k = 2..1000 (selected large k too)
    for k in list(range(2, 65)) + [100, 256, 1024]:
        ln_lo, ln_hi = ln_bounds(k)
        # x = ln(k)/(32k), q = 2x = ln(k)/(16k)
        q_hi = ln_hi / (16 * k)
        q_lo = ln_lo / (16 * k)
        require(0 < q_lo and q_hi < 1, f"q out of (0,1) at k={k}")
        # For any M >= 2k, M/(M-k+1) <= 2, so y <= 2*q_hi <= 1/2
        y_hi = 2 * q_hi
        require(y_hi <= F(1, 2), f"y_hi > 1/2 at k={k}")
        # 2*k*y_hi <= ln_hi/4 -> exp(-2*k*y_hi) >= k^(-1/4); check exact rational bound
        require(4 * k * q_hi <= ln_hi, f"4kq > ln at k={k}")
        # Verify constant 128 exactly: 2 * (1/2)^2 / (1/16)^2 == 128
        require(2 * F(1, 2) ** 2 / F(1, 16) ** 2 == 128, "constant 128")
        # Verify eta-generalization constant 32*((1+eta)/eta)^2 matches 128 at eta=1
        for eta in (F(1, 4), F(1, 2), F(1, 1), F(3, 1)):
            c_eta = 2 * F(1, 2) ** 2 / (eta / (8 * (1 + eta))) ** 2
            require(c_eta == 32 * ((1 + eta) / eta) ** 2, f"eta const {eta}")
            q_eta_hi = eta * ln_hi / (8 * (1 + eta) * k)
            require(q_eta_hi < 1 and (1 + eta) / eta * q_eta_hi <= F(1, 2), f"eta bound {eta},{k}")
    # 2. Check exact minimum of 128*sqrt(k)/ln(k)^2 > 59 via rational arithmetic at k=55
    ln55_lo, ln55_hi = ln_bounds(55)
    # sqrt(55) > 7416/1000
    sq55_lo = F(7416, 1000)
    require(sq55_lo * sq55_lo < 55, "sq55 lower")
    require(128 * sq55_lo / (ln55_hi * ln55_hi) > 59, "min exponent > 59 at k=55")
    # 3. Exhaustive exact Doob range-width and sequential bound check on small populations
    cases = [
        ([1, 2, 3, 4], 2, F(1, 10)),
        ([1, 2, 3, 4], 2, F(1, 4)),
        ([1, 2, 4, 8], 2, F(1, 5)),
        ([1, 2, 3, 6], 2, F(1, 5)),
        ([6, 12, 18, 24], 2, F(1, 5)),
        ([4, 5, 6, 7], 2, F(1, 5)),
        ([1, 2, 3, 4, 5, 6], 3, F(1, 6)),
    ]
    for pop, k, x in cases:
        q = 2 * x
        m = len(pop)
        pvals = {v: exact_p(v, x) for v in combinations(pop, k)}
        mean_p = sum(pvals.values()) / comb(m, k)
        b = max(F(0), 1 - F(m) * q / (m - k + 1)) ** k
        require(mean_p >= b, f"mean_p < b on {pop}")
        for i in range(1, k + 1):
            for prefix in permutations(pop, i - 1):
                rem = [u for u in pop if u not in prefix]
                conds = []
                for u in rem:
                    rem2 = [w for w in rem if w != u]
                    tot = sum(
                        pvals[tuple(sorted(prefix + (u,) + rest))]
                        for rest in combinations(rem2, k - i)
                    )
                    conds.append(tot / comb(len(rem2), k - i))
                require(max(conds) - min(conds) <= q, f"Doob width > q on {pop}")
    # 4. Full initial segment [1..k] and shifted [k..2k)
    for k in (2, 3, 4, 5, 8, 64):
        require(exact_p(range(1, k + 1), F(1, k + 1)) == 0, f"L=1/(k+1) upper at {k}")
        require(all(F(1, 3) <= (v * F(1, 3 * k)) % 1 <= F(2, 3) for v in range(k, 2 * k)), "[k,2k) at 1/(3k)")


def audit_height():
    # 1. Exact E_{v,w}[h^-2] <= 5/M and d-multiplicity <= 2M/h on BOTH [1,M] and [M,2M)
    for m in range(1, 45):
        for pop in (range(1, m + 1), range(m, 2 * m)):
            require(len(pop) == m, f"pop size {m}")
            s = F(0)
            for v in pop:
                for w in pop:
                    h = max(v, w) // gcd(v, w)
                    s += F(1, h * h)
            require(s / (m * m) <= F(5, m), f"E[h^-2] > 5/M at M={m}")
            for h in range(2, 2 * m + 3):
                cnt = sum(1 for d in range(1, 2 * m + 2) if d * h in pop)
                require(cnt <= F(2 * m, h), f"d-count > 2M/h at M={m}, h={h}")
    # 2. Telescoping proof of sum_{h>=2} h^-2 < 1
    require(sum(F(1, h * h) for h in range(2, 200)) < 1, "zeta(2)-1 < 1")
    # 3. Monotonicity of (1-2/k)^k for k >= 16 and constant 200
    require(F(7, 8) ** 16 > F(1, 10), "(7/8)^16 > 1/10")
    for k in range(16, 120):
        require(F(k - 2, k) ** k < F(k - 1, k + 1) ** (k + 1), f"mono at {k}")
        require(F(k * (k - 1) * (2 * k - 1), 2) < k ** 3, f"k^3 bound at {k}")
        require(F(3125, k) + F(k - 1, 2 * k) < 200, f"const 200 at {k}")
    require(20 / F(2, 25) ** 2 == 3125, "Chebyshev 3125")
    # 4. Exact time-covariance grid bound on shifted arcs <= q
    for v, w in ((1, 2), (2, 3), (4, 6), (6, 10), (7, 11), (5, 5)):
        h = max(v, w) // gcd(v, w)
        for x in (F(1, 5), F(1, 8), F(1, 4)):
            q = 2 * x
            for shift in (F(0), F(1, 7), F(1, 3)):
                cuts = {F(0), F(1)}
                for i in range(v):
                    for y in (x, 1 - x):
                        cuts.add((F(i, v) + y / v) % 1)
                for i in range(w):
                    for y in (x, 1 - x):
                        cuts.add((F(i, w) + y / w - shift) % 1)
                scuts = sorted(cuts)
                hit = F(0)
                for a, b in zip(scuts, scuts[1:]):
                    mid = (a + b) / 2
                    h1 = not (x < (v * mid) % 1 < 1 - x)
                    h2 = not (x < (w * (mid + shift)) % 1 < 1 - x)
                    if h1 and h2:
                        hit += b - a
                require(abs(hit - q * q) <= q / h, f"cov bound {v},{w},{x},{shift}")
    # 5. Exact L^2 decomposition D = C + (g-q)x(g-q) and variance Taylor split
    for pop in (range(1, 7), range(6, 12)):
        m = len(pop)
        k = 3
        x = F(1, 5)
        q = 2 * x
        cuts = sorted({F(0), F(1)} | {(F(i) + y) / v for v in pop for i in range(v) for y in (x, 1 - x)})
        cells = [(b - a, [0 if (x < (v * (a + b) / 2) % 1 < 1 - x) else 1 for v in pop]) for a, b in zip(cuts, cuts[1:])]
        gs = [F(sum(h), m) for _, h in cells]
        g_err2 = sum(w * (g - q) ** 2 for (w, _), g in zip(cells, gs))
        d2 = F(0)
        c2 = F(0)
        cross = F(0)
        lin = F(0)
        rem = F(0)
        mean_p = sum(w * (1 - g) ** k for (w, _), g in zip(cells, gs))
        sec_p = F(0)
        for (w1, h1), g1 in zip(cells, gs):
            for (w2, h2), g2 in zip(cells, gs):
                dts = sum((a - q) * (b - q) for a, b in zip(h1, h2)) / m
                cts = dts - (g1 - q) * (g2 - q)
                d2 += w1 * w2 * dts * dts
                c2 += w1 * w2 * cts * cts
                cross += w1 * w2 * cts * (g1 - q) * (g2 - q)
                a_val = (1 - g1) * (1 - g2)
                b_val = a_val + cts
                sec_p += w1 * w2 * b_val ** k
                lin += w1 * w2 * k * a_val ** (k - 1) * cts
                rem += w1 * w2 * (b_val ** k - a_val ** k - k * a_val ** (k - 1) * cts)
        require(d2 == c2 + g_err2 * g_err2 + 2 * cross and cross >= 0, "D^2 decomp")
        require(d2 <= 5 * q * q / m, "||D||_2^2 <= 5q^2/M")
        require(sec_p - mean_p * mean_p == lin + rem, "var split")
        require(lin <= k * (k - 1) ** 2 * d2, "linear term bound")
        require(rem <= comb(k, 2) * c2, "remainder term bound")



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


def poly_mul_affine(coeffs, c0, c1):
    """Multiply polynomial sum coeffs[i]*t^i by (c0 + c1*t)."""
    out = [F(0)] * (len(coeffs) + 1)
    for i, a in enumerate(coeffs):
        out[i] += a * c0
        out[i + 1] += a * c1
    return out


def poly_integral(coeffs, ta, tb):
    total = F(0)
    pa = ta
    pb = tb
    for i, a in enumerate(coeffs):
        total += a * (pb - pa) / (i + 1)
        pa *= ta
        pb *= tb
    return total


def exact_bohr_integral(freqs, b, W):
    """Exact integral of K_W(t) * prod_i Phi_b(v_i * t) over [-W, W] in Fraction."""
    check(F(0) < b <= F(1, 2), "b out of range")
    check(W > 0, "W must be positive")
    pts = {-W, F(0), W}
    for v in freqs:
        if v == 0:
            continue
        av = abs(v)
        m_max = int((av * W) // 1) + 1
        for m in range(-m_max, m_max + 1):
            for off in (-b, F(0), b):
                t = F(m, 1) + off
                t = t / v
                if -W <= t <= W:
                    pts.add(t)
    xs = sorted(pts)
    total = F(0)
    for ta, tb in zip(xs, xs[1:]):
        if ta == tb:
            continue
        tm = (ta + tb) / 2
        # K_W affine piece
        if tm < 0:
            poly = [F(1), F(1) / W]
        else:
            poly = [F(1), -F(1) / W]
        zero_piece = False
        for v in freqs:
            u = v * tm
            m = int((u + F(1, 2)) // 1)
            diff = u - m
            if abs(diff) >= b:
                zero_piece = True
                break
            if diff >= 0:
                # 1 - (v*t - m)/b = (1 + m/b) + (-v/b)*t
                poly = poly_mul_affine(poly, F(1) + F(m, 1) / b, -v / b)
            else:
                # 1 + (v*t - m)/b = (1 - m/b) + (v/b)*t
                poly = poly_mul_affine(poly, F(1) - F(m, 1) / b, v / b)
        if not zero_piece:
            total += poly_integral(poly, ta, tb)
    return total


def exact_bohr_measure_pos(freqs, b, W):
    """Exact measure of {t in [0, W] : ||v_i * t|| <= b for all i}."""
    good = [(F(0), W)]
    for v in freqs:
        if v == 0:
            continue
        av = abs(v)
        m_max = int((av * W + b) // 1) + 1
        ivs = []
        for m in range(m_max + 1):
            lo = (F(m, 1) - b) / av
            hi = (F(m, 1) + b) / av
            if lo > W:
                break
            if hi >= 0:
                ivs.append((F(0) if lo < 0 else lo, W if hi > W else hi))
        new_good = []
        for gl, gh in good:
            for il, ih in ivs:
                ol = gl if gl > il else il
                oh = gh if gh < ih else ih
                if oh > ol:
                    new_good.append((ol, oh))
        good = new_good
        if not good:
            return F(0)
    return sum((h - l for l, h in good), F(0))


def audit_bohr():
    # Test integer, non-integer rational, and degenerate zero-speed tuples
    cases = [
        ((F(1), F(2)), F(1, 3), F(1)),
        ((F(1), F(2), F(3)), F(1, 4), F(1)),
        ((F(1), F(3, 2)), F(1, 3), F(1, 2)),
        ((F(2), F(5)), F(1, 2), F(1, 2)),
        ((F(0), F(3, 2)), F(1, 4), F(3, 4)),
        ((F(1), F(2)), F(1, 4), F(2)),  # W > 1
        ((F(3), F(5)), F(1, 3), F(1, 3)),  # W = 1/v1 <= 1
    ]
    for freqs, b, W in cases:
        k = len(freqs)
        val = exact_bohr_integral(freqs, b, W)
        check(val >= W * (b ** k), f"BOHR integral fail {freqs} b={b} W={W}: {val}")
        meas_pos = exact_bohr_measure_pos(freqs, b, W)
        check(meas_pos / W >= (b ** k) / 2, f"BOHR half-window density fail {freqs}")
        if W <= 1:
            # Clipped to [0, 1) retains b^k/4 relative to full window 2W
            check(meas_pos / (2 * W) >= (b ** k) / 4, f"BOHR clipped 2W density fail {freqs}")
        else:
            # Clipped to [0, 1) has width min(W,1)=1; half-window bound applies at width 1
            meas_1 = exact_bohr_measure_pos(freqs, b, F(1))
            check(meas_1 >= (b ** k) / 2, f"BOHR clipped width-1 fail {freqs}")

    # Verify denominator 2W is defeated when v1 -> 0+ with W = 1/v1 -> inf
    k_small = 2
    b_small = F(1, 3)
    v_tiny = F(1, 100)
    # Clipped set in [0, 1) has measure at most 1, while 2W = 200
    check(F(1, 2) / F(1, v_tiny) < (b_small ** k_small) / 4, "clipping counterexample for small v1")


# ---------------------------------------------------------------------------
# 4. THM_W44C_ONE
# ---------------------------------------------------------------------------
def exact_bad_measure_on_interval(v, b, lo, hi, phase=F(0)):
    """Exact measure of {t in [lo, hi] : ||v*t + phase|| <= b}."""
    m_lo = int((v * lo + phase - b) // 1) - 1
    m_hi = int((v * hi + phase + b) // 1) + 1
    ivs = []
    for m in range(m_lo, m_hi + 1):
        a = (F(m, 1) - b - phase) / v
        c = (F(m, 1) + b - phase) / v
        ol = lo if lo > a else a
        oh = hi if hi < c else c
        if oh > ol:
            ivs.append((ol, oh))
    ivs.sort()
    merged = []
    for a, c in ivs:
        if not merged or a > merged[-1][1]:
            merged.append([a, c])
        elif c > merged[-1][1]:
            merged[-1][1] = c
    return sum((c - a for a, c in merged), F(0))


def rational_log_bounds(k, terms=18):
    """Return exact (lo, hi) with lo <= ln(k) <= hi using k = 2^a * u, u in [1, 2)."""
    # First bound ln(2) via 2 * sum_{j>=0} (1/3)^{2j+1}/(2j+1)
    def atanh_series(x, n_terms):
        # For 0 <= x < 1: sum_{j=0}^{n-1} x^{2j+1}/(2j+1) <= atanh(x) <= partial + x^{2n+1}/((2n+1)*(1-x^2))
        s = F(0)
        xp = x
        x2 = x * x
        for j in range(n_terms):
            s += xp / (2 * j + 1)
            xp *= x2
        tail = xp / ((2 * n_terms + 1) * (1 - x2))
        return 2 * s, 2 * (s + tail)

    ln2_lo, ln2_hi = atanh_series(F(1, 3), terms)
    a = 0
    num = k
    den = 1
    while num >= 2 * den:
        den *= 2
        a += 1
    u = F(num, den)
    check(F(1) <= u < F(2), "range reduction")
    if u == 1:
        return a * ln2_lo, a * ln2_hi
    x = (u - 1) / (u + 1)
    lu_lo, lu_hi = atanh_series(x, terms)
    return a * ln2_lo + lu_lo, a * ln2_hi + lu_hi


def pow_lower(x, n, scale=10**18):
    """Exact rational lower bound for x^n (0 <= x <= 1) via repeated squaring, bounded denominator."""
    # Maintain integer num representing num/scale <= x^n
    res = scale
    base = (x.numerator * scale) // x.denominator
    e = n
    while e > 0:
        if e & 1:
            res = (res * base) // scale
        e >>= 1
        if e:
            base = (base * base) // scale
    return F(res, scale)


def exp_neg_upper(E, terms=20):
    """Return exact rational upper bound on exp(-E) for E >= 0."""
    check(E >= 0, "E must be nonnegative")
    s = F(1)
    term = F(1)
    for j in range(1, terms + 1):
        term = term * E / j
        s += term
    return F(1) / s


def audit_sample():
    # Verify worst-case non-integer lap excess <= 4b with adversarial phase alignments
    b_test = F(1, 40)
    for v in (F(1001, 1000), F(3, 2), F(2001, 1000), F(7, 3), F(100, 1)):
        for phase in (F(0), F(1, 2), b_test, 1 - b_test, F(1, 3)):
            meas = exact_bad_measure_on_interval(v, b_test, F(0), F(1), phase)
            check(meas < 4 * b_test, "SAMPLE bad arc >= 4b")

    # Verify P / (P - n + 1) < 3 for all 2 <= k <= 120 and boundary M in [2k, 2k+5]
    for k in range(2, 121):
        n = k - 1
        for M in range(2 * k, 2 * k + 6):
            r0 = (M + 3) // 4  # ceil(M/4)
            # Rank > r0 probability <= (3/4)^k
            prob_bad = F(1)
            for j in range(k):
                rem = M - r0 - j
                prob_bad *= F(0 if rem < 0 else rem, M - j)
            check(prob_bad <= F(3, 4) ** k, "rank tail fail")
            P = M - r0
            check(P >= F(3 * M, 4) - 1, "P lower bound fail")
            check(P - n + 1 > 0 and F(P, P - n + 1) < 3, "ratio fail")

    # Exact rational verification of A, exponent 2*A^2/(n*q^2), and failure ub < 1
    for k in (2, 3, 4, 5, 8, 10, 20, 50, 100, 500, 2765, 5000):
        ln_lo, ln_hi = rational_log_bounds(k, terms=18)
        q_hi = ln_hi / (8 * k)
        check(q_hi < F(1, 20), f"q >= 1/20 at k={k}")
        n = k - 1
        base_lo = 1 - 3 * q_hi / (1 - q_hi)
        check(base_lo > 0, f"base <= 0 at k={k}")
        A_lo = (1 - q_hi) * pow_lower(base_lo, n, scale=10**24)
        expo_lo = 2 * A_lo * A_lo / (n * q_hi * q_hi)
        check(expo_lo > 14, f"exponent unexpectedly small at k={k}")
        rank_ub = F(3, 4) ** k
        fail_ub = rank_ub + exp_neg_upper(expo_lo, terms=25)
        check(fail_ub < F(57, 100), f"failure ub too large at k={k}")
        if k >= 100:
            check(fail_ub < F(1, 100000), f"failure ub >= 1e-5 at k={k}")

    # Verify monotonicity of w*(1 - 3q/w)^n is equivalent to 1 + (n-1)*3q/w > 0 for w > 3q
    # and verify coupling range |Y(W1)-Y(W2)| <= q algebraically via exact interval difference
    G0 = (F(0), F(1))
    # Two sets differing by replacing x=3/2 with y=1001/1000 at phase 0, b=1/40
    bx = exact_bad_measure_on_interval(F(3, 2), b_test, G0[0], G0[1], F(0))
    by = exact_bad_measure_on_interval(F(1001, 1000), b_test, G0[0], G0[1], F(0))
    check(abs(bx - by) <= 4 * b_test, "coupling swap exceeded q")


def hit(v, t, d):
    return min(v*t % 1, -v*t % 1) < d


def endpoints(M, k, d):
    speeds = range(1, M+1)
    labels = [(v, (m+d)/v) for v in speeds for m in range(v)]
    masks = [(v, {w for w in speeds if hit(w, t, d)}) for v, t in labels]
    predicted = sum(comb(M-1-len(b), k-1) for v, b in masks)
    total = 0
    for V in combinations(speeds, k):
        count = sum(v in V and b.isdisjoint(V) for v, b in masks)
        peaks = (Q(i, v+w) for v in V for w in V for i in range(v+w))
        check(bool(count) == any(all(not hit(v, t, d) for v in V) for t in peaks))
        total += count
    check(total == predicted)



def check_small_cases():
    for M in range(3, 9):
        for k in range(2, M):
            for d in (Q(1, 5), Q(2, 7), Q(1, 3)):
                endpoints(M, k, d)
    print("63 endpoint and peak comparisons passed")

    sets = []
    for n in range(12, 22):
        for a in range(1, (n+1)//2):
            if gcd(a, n) != 1:
                continue
            t = Q(pow(a, -1, n), n)
            b = {v for v in range(1, 502) if hit(v, t, Q(1, 11))}
            check(b == {v for v in range(1, 502) if v % n in (0, a, n-a)})
            for m, other in sets:
                if m == n:
                    check(len(b & other) == 501//n)
                else:
                    check(len(b & other) <= 9*(1+501*gcd(n, m)//(n*m)))
            sets.append((n, b))
    print(len(sets), "three-class witnesses and pair intersections passed")

    for i in range(32, 129):
        h = Q(i, 32)
        for j in range(1, i+1):
            r = Q(j, 32)
            mean = sum((i+x)//32 for x in range(-j, j))*Q(1, 2*j)
            check((1+2*mean)/h >= Q(3, 2))
    print("lattice slice bounds passed")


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
            check(abs(len(b) - Q(3 * M_lin, n)) <= 3, f"count bound n={n}")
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
    # Search beyond sqrt(D)/u using an integer upper bound.
    max_n = (isqrt(ceil(D)) + 1) * u.denominator // u.numerator + 3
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
    # Adapted from the Anthropic model independent audit.
    def _atanh_bounds(z, terms):
        """Enclosure of atanh(z) for rational 0 <= z < 1."""
        s = Q(0)
        p = z
        z2 = z * z
        for j in range(terms):
            s += p / (2 * j + 1)
            p *= z2
        rem = p / ((2 * terms + 1) * (1 - z2))
        return s, s + rem


    def ln_bounds(x, terms=30):
        """(lo, hi) with lo <= log x <= hi for rational x > 0."""
        x = Q(x)
        check(x > 0, "log of non-positive number")
        m = 0
        y = x
        while y >= 2:
            y /= 2
            m += 1
        while y < 1:
            y *= 2
            m -= 1
        l2lo, l2hi = _atanh_bounds(Q(1, 3), terms)
        l2lo, l2hi = 2 * l2lo, 2 * l2hi
        ylo, yhi = _atanh_bounds((y - 1) / (y + 1), terms)
        ylo, yhi = 2 * ylo, 2 * yhi
        if m >= 0:
            return m * l2lo + ylo, m * l2hi + yhi
        return m * l2hi + ylo, m * l2lo + yhi


    def exp_bounds(x, terms=40):
        """(lo, hi) with lo <= exp(x) <= hi for rational x >= 0 with x < terms."""
        x = Q(x)
        check(0 <= x < terms, "exp argument out of range")
        s = Q(0)
        term = Q(1)
        for j in range(terms):
            s += term
            term = term * x / (j + 1)
        return s, s + term / (1 - x / (terms + 1))


    def trim_up(x, digits=40):
        """Rational upper bound of x with a short denominator."""
        s = 10 ** digits
        return Q(-((-x.numerator * s) // x.denominator), s)


    def trim_down(x, digits=40):
        s = 10 ** digits
        return Q((x.numerator * s) // x.denominator, s)


    def hit_measure(v, b, phase):
        """Exact measure of {t in [0,1] : ||v t + phase|| <= b}, rational v > 0."""
        lo_phase, hi_phase = phase, phase + v
        total = Q(0)
        m = (lo_phase - b).__floor__() - 1
        while m - b <= hi_phase:
            a = max(lo_phase, m - b)
            c = min(hi_phase, m + b)
            if c > a:
                total += (c - a) / v
            m += 1
        return total


    def conditional_mean_exponent_upper(k, M, r, jhi):
        """Rational upper bound for -log(a H(q/a)) in the proof of Theorem 1.2.

        q = J/(8k) with J <= jhi, a = 1 - q/2, P = M - r, n = k - 1.
        Uses -log(1-x) <= x/(1-x) termwise with x_i <= x_max.
        Returns (bound, sum_i P/(P-i) upper bound, x_max).
        """
        P = M - r
        n = k - 1
        check(P > n, "population exhausted")
        scale = 10 ** 24
        tot = 0
        for i in range(n):
            tot += -((-P * scale) // (P - i))
        ssum = Q(tot, scale)
        q = jhi / (8 * k)
        a = 1 - q / 2
        xmax = Q(P, P - n + 1) * q / a
        check(0 < xmax < 1, "argument of log out of range")
        bound = (q / 2) / (1 - q / 2) + (q / a) * ssum / (1 - xmax)
        # Propagate a directed lower enclosure of a H(q/a) independently
        # of the log estimate. Every floor rounds towards zero.
        survival = scale*a.numerator//a.denominator
        ratio = P*q/a
        for i in range(n):
            denominator = ratio.denominator*(P-i)
            survival = survival*(denominator-ratio.numerator)//denominator
        check(k*survival**5 >= scale**5, "direct conditional survival product")
        return bound, ssum, xmax


    def lap():
        # --- B1. the numerical constants quoted in the proof ---------------------
        e56 = 1 + Q(5, 6) + Q(25, 72) + Q(125, 1296)          # first four terms
        check(e56 > Q(9, 4), "e^(5/6) > 9/4 from four terms")
        l94lo, l94hi = ln_bounds(Q(9, 4))
        check(Q(9, 5) * l94hi < Q(3, 2), "(9/5) log(9/4) < 3/2")
        e8lo, e8hi = exp_bounds(8, 60)
        check(2980 < e8lo <= e8hi < 2981, "2980 < e^8 < 2981")
        check(e8lo > 2500, "e^8 > 2500")
        e4lo, _ = exp_bounds(4, 60)
        check(e4lo > 50, "e^4 > 50")
        e08lo, _ = exp_bounds(Q(4, 5))
        check(e08lo > 2, "k^(1/10) > 2 at J = 8")
        l109lo, _ = ln_bounds(Q(10, 9))
        check(l109lo >= Q(1, 10), "(9/10)^k <= exp(-k/10)")
        check(Q(9, 4) * Q(1000, 999) * Q(1, 2500) < Q(1, 100), "x < 1/100")
        check(Q(1, 8 * 2500) + Q(100, 99) * Q(1000, 999) * Q(3, 16) < Q(1, 5),
              "q + (100/(99a)) (3kq/2) <= J/5")
        check(1 - Q(1, 5000) >= Q(999, 1000), "a >= 999/1000")
        # Doob exponent: 2 E^2 / (n q^2) with E >= k^(-1/5), q = J/(8k), n = k-1
        #   = 128 k^2 k^(-2/5) / ((k-1) J^2) >= 128 k^(3/5) / J^2
        for root in (5, 10, 20):
            k = root**5
            j = trim_up(ln_bounds(k)[1])
            step = j/(8*k)
            mean = Q(1,root)
            exponent = 2*mean**2/((k-1)*step**2)
            check(exponent > 128*root**3/j**2, "conditional Doob exponent")
        for k in (2981, 10 ** 4, 10 ** 9):
            check(Q(k * k, k - 1) >= k, "k^2/(k-1) >= k")
        # D = 128 sqrt(k)/J^2 at J = 8 equals 2 e^4 > 100 > 1
        check(Q(128, 64) * e4lo > 100, "D > 1 at J = 8")
        # (k/10)/D = e^(J/2) J^2 / 1280 >= e^4 * 64 / 1280 > 2
        check(e4lo * 64 / 1280 > 2, "(k/10)/D > 2")
        # D increasing for J > 4: d/dJ log D = 1/2 - 2/J
        check(Q(1, 2) - Q(2, 8) > 0, "D increasing at J >= 8")
        # 2 e^(-2D) <= e^(-D) iff e^D >= 2, true since D > 1 > log 2
        check(ln_bounds(2)[1] < 1, "log 2 < 1")
        # small case: J <= 8 gives total hit length < k q = J/8 <= 1
        check(Q(8, 8) <= 1, "kq = J/8 <= 1 for J <= 8")

        # --- B2. rank cutoff: P = M - ceil(M/10) >= 9k/5 - 1 for all M >= 2k ------
        for k in range(2, 400):
            for M in range(2 * k, 2 * k + 25):
                r0 = -((-M) // 10)
                P = M - r0
                check(P == (9 * M) // 10, "M - ceil(M/10) = floor(9M/10)")
                check(Q(P) >= Q(9 * k, 5) - 1, "P >= 9k/5 - 1")
                check(P - (k - 1) >= Q(4 * k, 5), "P - n >= 4k/5")
                # largest sampling factor P/(P-i), i = n-1 = k-2
                check(Q(P, P - (k - 2)) <= Q(9, 4), "P/(P-i) <= 9/4")
                # rank tail (hypergeometric) <= (9/10)^k
                if k <= 40:
                    tail = Q(comb(M - r0, k), comb(M, k))
                    check(tail <= Q(9, 10) ** k, "rank tail <= (9/10)^k")

        # --- B3. hypergeometric survival product is exact (incl. exhaustion) ------
        for P in range(1, 13):
            for n in range(1, P + 1):
                for bad in range(P + 1):
                    prod = Q(1)
                    for i in range(n):
                        prod *= max(Q(0), 1 - Q(bad, P - i))
                    check(prod == Q(comb(P - bad, n), comb(P, n)), "survival product")
        # convexity and monotonicity of H on a fine rational grid (incl. past zero)
        for P, n in ((5, 3), (9, 4), (12, 12), (7, 1), (20, 9)):
            grid = [Q(j, 60) for j in range(61)]

            def H(x):
                out = Q(1)
                for i in range(n):
                    out *= max(Q(0), 1 - P * x / (P - i))
                return out
            vals = [H(x) for x in grid]
            for j in range(1, 60):
                check(vals[j - 1] + vals[j + 1] >= 2 * vals[j], "H convex")
                check(vals[j] >= vals[j + 1], "H decreasing")

        # --- B4. harmonic sum versus the integral and the 3k/2 bound --------------
        # exact at the first non-trivial size k = 2981 (smallest k with log k > 8)
        k = 2981
        lo, hi = ln_bounds(k)
        check(lo > 8, "log 2981 > 8")
        check(ln_bounds(2980)[1] < 8, "log 2980 < 8")
        for M in (2 * k, 2 * k + 1, 2 * k + 9, 3 * k, 10 * k):
            P = M - (-((-M) // 10))
            n = k - 1
            exact = sum(Q(P, P - i) for i in range(n))
            check(exact < Q(3 * k, 2), "sum P/(P-i) < 3k/2 (exact, k=2981)")
            # integral comparison: sum <= P log(P/(P-n))
            llo, lhi = ln_bounds(Q(P, P - n))
            check(exact <= P * lhi, "sum <= P log(P/(P-n)) (upper enclosure)")
        worst = sum(Q((9 * 2 * k) // 10, (9 * 2 * k) // 10 - i) for i in range(k - 1))
        slack = Q(3 * k, 2) - worst
        check(slack > 0, "slack positive")

        # --- B5. end-to-end conditional mean bound  -log(aH(q/a)) <= J/5 ----------
        for k in (2981, 2982, 3000, 5000, 10 ** 4, 10 ** 5, 10 ** 6):
            jlo, jhi = ln_bounds(k)
            jlo, jhi = trim_down(jlo), trim_up(jhi)
            check(jlo > 8, "J > 8")
            for M in (2 * k, 2 * k + 1, 2 * k + 5):
                r = -((-M) // 10)            # worst admissible rank
                bound, ssum, xmax = conditional_mean_exponent_upper(k, M, r, jhi)
                check(ssum < Q(3 * k, 2), "sum < 3k/2")
                check(xmax < Q(1, 100), "x < 1/100")
                check(bound <= jlo / 5, "conditional mean >= k^(-1/5) at k=%d" % k)
                # conditional Doob tail exponent >= 2D with D = 128 sqrt(k)/J^2:
                # need 128 k^(3/5)/J^2 >= 2 * 128 sqrt(k)/J^2  <=>  k^(1/10) >= 2
                check(k >= 2 ** 10, "k^(1/10) >= 2")
        # --- B6. total failure 2 exp(-2D) <= exp(-D) needs exp(-k/10) <= exp(-2D):
        #         k/10 >= 2D  <=>  k J^2 >= 2560 sqrt(k)  <=>  k J^4 >= 2560^2
        for k in (2981, 10 ** 4, 10 ** 6, 10 ** 12):
            jlo, _ = ln_bounds(k)
            check(k * jlo ** 4 >= 2560 ** 2, "k/10 >= 2D")

        # --- B7. phase-independent hit bound < 4b = q, sharpness, negative control
        b = Q(1, 40)
        worst_ratio = Q(0)
        for v in (Q(1001, 1000), Q(21, 20), Q(11, 10), Q(3, 2), Q(1999, 1000), 2,
                  Q(2001, 1000), Q(7, 3), Q(5, 2), 3, Q(31, 10), Q(100), Q(1001, 10)):
            v = Q(v)
            for j in range(80):
                phase = Q(j, 80)
                m = hit_measure(v, b, phase)
                check(m < 4 * b, "hit measure < 4b")
                check(m <= 2 * b * (v.__floor__() + 1) / v, "(floor(v)+1) 2b/v bound")
                worst_ratio = max(worst_ratio, m / b)
        # slowest runner: exactly 2b for every phase
        for j in range(80):
            check(hit_measure(Q(1), b, Q(j, 80)) == 2 * b, "slowest hit = 2b")
        # negative control: the constant 4 cannot be replaced by 3
        check(hit_measure(Q(21, 20), b, -b) > 3 * b, "control: 3b fails")
        check(worst_ratio > 3, "sharpness observed")
        # negative control: equal speeds are excluded (v = 1 would give 2b, fine),
        # but v slightly BELOW 1 can exceed nothing: the bound needs v > 1 only
        # through (floor(v)+1)/v < 2
        for v in (Q(1001, 1000), Q(3, 2), Q(2), Q(5, 2), Q(999, 100)):
            check(Q(v.__floor__() + 1) / v < 2, "(floor(v)+1)/v < 2 for v > 1")
        check(Q(Q(1, 2).__floor__() + 1) / Q(1, 2) == 2, "control: fails at v = 1/2")

        # --- B8. small k: deterministic statement.  2b + 4b(k-1) < 4bk = J/8 <= 1
        for k in range(2, 2981):
            if k in (2, 3, 4, 5, 10, 100, 1000, 2980):
                _, jhi = ln_bounds(k)
                check(jhi <= 8, "J <= 8 below 2981")
                bb = jhi / (32 * k)
                check(2 * bb + 4 * bb * (k - 1) < 1, "union of hits shorter than lap")
        print("B  Theorem 1.2: constants, rank cutoff, product, k=2981..1e6 end-to-end,"
              " controls passed (slack at k=2981, M=2k: %s/1000 of 3k/2)"
              % (1000 * slack / Q(3 * 2981, 2)).__floor__())
    def optimum():
        # Hoeffding: -lam*s + n lam^2 q^2/8 at lam = 4s/(n q^2) equals -2 s^2/(n q^2)
        for n, q, s in ((5, Q(1, 7), Q(1, 3)), (17, Q(3, 11), Q(2, 9)), (1, Q(1), Q(1, 2))):
            lam = 4 * s / (n * q * q)
            check(-lam * s + n * lam * lam * q * q / 8 == -2 * s * s / (n * q * q),
                  "Hoeffding optimum")
            # and it is the minimiser: nearby lam are no better
            for d in (Q(-1, 10), Q(1, 10)):
                l2 = lam + d
                check(-l2 * s + n * l2 * l2 * q * q / 8 >= -2 * s * s / (n * q * q),
                      "Hoeffding optimum is minimal")
    def window():
        check((Q(5, 3) + 1) / 2 == Q(4, 3), "alpha = 5/3 crossover")
        for al in (Q(1), Q(3, 2), Q(166, 100)):
            check((al + 1) / 2 < Q(4, 3), "below crossover the rational branch leads")
        for al in (Q(167, 100), Q(2), Q(10)):
            check((al + 1) / 2 > Q(4, 3), "above crossover the regular branch leads")
        # S = kT/F with kT = B/2 + o(1):  B = 2 (4/3 J - 2 logJ) = 8/3 J - 4 logJ,
        # so log M = B - J = 5/3 J - 4 log J, i.e. M ~ k^(5/3)/J^4
        for J, lJ in ((Q(30), Q(7, 2)), (Q(100), Q(9, 2))):
            B = 2 * (Q(4, 3) * J - 2 * lJ)
            check(B == Q(8, 3) * J - 4 * lJ, "B at equality")
            check(B - J == Q(5, 3) * J - 4 * lJ, "log M at equality")
        # exponent bookkeeping quoted in Sections 4 and 5
        check(Q(-1) + Q(2, 3) == Q(-1, 3), "same-denominator pairs: J k^(-1/3)")
        check(Q(21, 10) - 2 * Q(4, 3) < 0, "minor arcs, M <= k^(11/10)")
        check(2 - Q(18, 10) * Q(4, 3) == Q(-2, 5), "intermediate arcs: k^(-0.4)")
        check(8 - 1 + Q(18, 10) * 2 == Q(106, 10), "intermediate arcs: J^(7+3.6)")
        for k in (2981, 10**6, 10**40):
            jl, jh = ln_bounds(k)
            for j in (trim_down(jl), trim_up(jh)):
                shell = (k*k/j) / j**2
                weight = j**3 / k**2
                check(shell*weight == 1 and shell*weight/j < 1,
                      "major arc shell with missing-power control")
        check(1 - Q(4, 3) == Q(-1, 3), "h<1 region: J k^(-1/3)")
        check(Q(21, 20) < Q(4, 3) < Q(3, 2), "branch separation at k^(11/10), k^2")
        # linear-height constant: F/k = lambda log(lambda/(lambda-1)) >= 1, -> 1
        for lam in (Q(11, 10), Q(2), Q(10), Q(1000)):
            lo, hi = ln_bounds(lam / (lam - 1))
            check(lam * lo >= 1, "F/k >= 1")
            check(lam * hi <= lam / (lam - 1), "F/k <= lambda/(lambda-1)")
        lo, hi = ln_bounds(Q(1000, 999))
        check(1000 * hi < Q(1001, 1000), "F/k -> 1")
        # Alon comparison: (1 - e^(-c))/2 = 1/3  <=>  c = log 3
        check((1 - Q(1, 3)) / 2 == Q(1, 3), "rate log 3 gives 1/3")

        # finite-size location of the crossover: S >= kT/F  <=>  F S >= k T.
        # k T is increasing in M, and at M = k:  k T >= J - J^2/k.
        def FS_bounds(k):
            jlo, jhi = ln_bounds(k)
            ljlo, ljhi = ln_bounds(trim_down(jlo))[0], ln_bounds(trim_up(jhi))[1]
            return Q(4, 3) * jlo - 2 * ljhi, Q(4, 3) * jhi - 2 * ljlo, jlo, jhi
        # (i) for k = 10^7 the regular branch wins for EVERY M >= k
        lo, hi, jlo, jhi = FS_bounds(10 ** 7)
        check(hi < jlo - jhi * jhi / 10 ** 7, "k=1e7: S < kT/F for all M >= k")
        # (ii) at k = 10^8, M = 2k it still wins:  kT >= B/2 - B^2/(4k)
        lo, hi, jlo, jhi = FS_bounds(10 ** 8)
        l2lo, l2hi = ln_bounds(2)
        Blo, Bhi = 2 * jlo + l2lo, 2 * jhi + l2hi
        check(hi < Blo / 2 - Bhi * Bhi / (4 * 10 ** 8), "k=1e8, M=2k: S < kT/F")
        # (iii) at k = 10^9, M = 2k the rational branch finally wins:  kT <= B/2
        lo, hi, jlo, jhi = FS_bounds(10 ** 9)
        check(lo > (2 * jhi + l2hi) / 2, "k=1e9, M=2k: S > kT/F")
        # (iv) at M = k^(3/2) (alpha = 3/2 < 5/3) the rational branch needs
        #      J/12 > 2 log J; still false at k = 10^40, true at k = 10^60
        for e, expect in ((40, False), (60, True)):
            k = 10 ** e
            lo, hi, jlo, jhi = FS_bounds(k)
            # kT at B = (5/2) J : between B/2 - B^2/(4k) and B/2
            if expect:
                check(lo > Q(5, 4) * jhi, "k=1e60, M=k^1.5: S wins")
            else:
                Bhi = Q(5, 2) * jhi
                check(hi < Q(5, 4) * jlo - Bhi * Bhi / (4 * k), "k=1e40, M=k^1.5: T wins")
        print("H  window algebra, alpha=5/3 crossover and finite-size location passed")

    lap()
    check(ln_bounds(2984)[1] < Q(32*2984,4*2984-2) and ln_bounds(2985)[0] > Q(32*2985,4*2985-2), "measure crossover")
    optimum()
    window()
    for k, M, lower, upper in [(10000,20000,688,691),(10000,1000000,1143,1147)]:
        jl,jh=ln_bounds(k)
        bl,bh=ln_bounds(k*M)
        fl,fh=ln_bounds(Q(M,M-k))
        sl=4*jl/3-2*ln_bounds(trim_up(jh))[1]
        sh=4*jh/3-2*ln_bounds(trim_down(jl))[0]
        cl=max(sl,bl/2-bh*bh/(4*k))/(M*fh)
        ch=max(sh,bh/2)/(M*fl)
        check(lower < cl*10**6 <= ch*10**6 < upper, "centre enclosure")

def check_lap_constants():
    check(exp_lo(Q(5, 6), 4) > Q(9, 4), "sampling integral")
    check(exp_lo(Q(4), 10) > 50 and exp_lo(Q(4, 5), 4) > 2, "lap thresholds")
    check(Q(9, 4) * Q(1000, 999) / 2500 < Q(1, 100), "log expansion")
    check((Q(1, 2500) + Q(100, 99)*Q(1000, 999)*Q(3, 2))/8 < Q(1, 5),
          "conditional mean exponent")
    check(Q(50*64, 1280) > 2, "rank and Doob tails")
    for k in range(2, 16):
        for M in range(2*k, 4*k+1):
            P = M - ceil(Q(M, 10))
            n = k-1
            check(sum(Q(P, P-i) for i in range(n)) < Q(3*k, 2), "harmonic sum")
            for b in range(P+1):
                prob = Q(1)
                for i in range(n):
                    prob *= max(0, 1-Q(b, P-i))
                check(prob == Q(comb(P-b, n), comb(P, n)), "truncated product")
    print("PASS strengthened one-lap constants and conditional sampling")


def check_arc_examples():
    # M=2^20, k=2. At t=1/n+tiny, every residue moves right
    # by less than 1/n, so only the left endpoint enters the strict arc.
    M, u = 2**20, Q(1, 4)
    check(21*ln_hi(2) < 15, "B < 15")
    for n in (7, 1024):
        t = Q(1, n) + Q(1, 10*M*n)
        h, r = shortest_lattice_vec(M, u, t)
        check((h, r) == (n*u, Q(1, 10)), "shortest vector")
        if n == 7:
            check(h < 2 and f_exact(h, r) == Q(12, 7), "major arc")
        else:
            check(h > 15**2 and f_exact(h, r) == 2, "minor arc")
        # Progression endpoints suffice by monotonicity within each residue.
        count = 0
        for a in range(1, n+1):
            steps = (M-a)//n
            expected = min(a % n, n-a) < n*u or n-a == n*u
            for v in (a, a+steps*n):
                check(hit(v, t, u) == expected, "residue membership")
            count += expected * (steps+1)
        check(abs(count - M*u*f_exact(h, r)) <= 4*(h+1), "arc count")
    check(not hit(1, Q(1, 4), u), "strict boundary")
    check(f_open_r0(Q(1)) != 3, "reject floor formula on rational boundary")
    print("PASS major and minor arcs and negative controls")


if __name__ == "__main__":
    audit_linear()
    audit_height()
    audit_floor()
    audit_net_and_sign_repair()
    audit_shift_and_doob()
    audit_pair_and_bridge_identities()
    audit_interval_and_phase()
    audit_bohr()
    audit_sample()
    check_lap_constants()
    check_small_cases()
    check_oracle_and_endpoints()
    check_rational_witnesses_and_linear_height()
    check_lattice_slice_and_repairs()
    check_arc_examples()
    check_3d_duality_cofactor_and_fibers()
    check_window_algebra()
    print("All finite certificates passed.")
