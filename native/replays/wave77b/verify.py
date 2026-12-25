"""Exact checks for Wave 77B: conditional Poisson transference for G and R.

Every quantity is an exact Fraction or int. The limit statements (fiber law, AP3 law)
are proved in blueprint.md. This replay tests the finite identities, the explicit error
bounds at concrete heights, the exact limit values and the moment certificates.
"""
try:
    import oracle
except ModuleNotFoundError as error:
    if error.name != "oracle":
        raise
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle

from fractions import Fraction

ZERO = Fraction(0)
ONE = Fraction(1)


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def lcm_of(values):
    out = 1
    for v in values:
        out = out * v // gcd(out, v)
    return out


def floor_q(x):
    x = Fraction(x)
    return x.numerator // x.denominator


def ceil_q(x):
    x = Fraction(x)
    return -((-x.numerator) // x.denominator)


def frac_q(x) -> Fraction:
    return Fraction(x) - floor_q(x)


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


# ---------- arcs of clearance sets ----------

def subtract(arcs, r, N):
    """Closed arcs of (union of arcs) minus H_r, H_r = {t : ||r t|| < 1/N}."""
    out = []
    for low, high in arcs:
        first = ceil_q(low * r - Fraction(1, N))
        last = floor_q(high * r + Fraction(1, N))
        cur = low
        for a in range(first, last + 1):
            hit_low = Fraction(a * N - 1, N * r)
            hit_high = Fraction(a * N + 1, N * r)
            if hit_high <= cur:
                continue
            if hit_low > cur:
                out.append((cur, min(hit_low, high)))
            cur = max(cur, hit_high)
            if cur >= high:
                break
        if cur < high:
            out.append((cur, high))
    return [(lo, hi) for lo, hi in out if hi > lo]


def clear_arcs(V, N):
    arcs = [(ZERO, ONE)]
    for v in sorted(set(V)):
        arcs = subtract(arcs, v, N)
    return arcs


def measure(arcs) -> Fraction:
    return sum((hi - lo for lo, hi in arcs), ZERO)


def boundary_count(arcs):
    """I(Omega): zero for the whole circle, else the number of closed arcs."""
    return 0 if arcs == [(ZERO, ONE)] else len(arcs)


def phi(y, N) -> Fraction:
    """1-periodic primitive of 1[||u||<1/N] - 2/N vanishing at 0."""
    z = frac_q(y)
    w = Fraction(1, N)
    return min(z, w) + max(ZERO, z - 1 + w) - 2 * w * z


def beta(arcs, r, N) -> Fraction:
    """Exact boundary defect: sum over arcs of Phi_r(b) - Phi_r(a), Phi_r(x)=phi(rx)/r."""
    total = ZERO
    for lo, hi in arcs:
        total += Fraction(phi(r * hi, N) - phi(r * lo, N), r)
    return total


def osc(r, N) -> Fraction:
    return Fraction(2, N * r) * (1 - Fraction(2, N))


def hit_distribution(arcs, R, N):
    """Exact measure of {t in arcs : exactly x speeds of R hit}, for x = 0..|R|."""
    dist = [ZERO] * (len(R) + 1)
    for low, high in arcs:
        events = []
        for r in R:
            first = ceil_q(low * r - Fraction(1, N))
            last = floor_q(high * r + Fraction(1, N))
            for a in range(first, last + 1):
                s = max(low, Fraction(a * N - 1, N * r))
                e = min(high, Fraction(a * N + 1, N * r))
                if s < e:
                    events.append((s, 1))
                    events.append((e, -1))
        events.sort()
        level, cur = 0, low
        for pos, delta in events:
            dist[level] += pos - cur
            cur = pos
            level += delta
        check(level == 0, "sweep imbalance")
        dist[0] += high - cur
    return dist


def binom(x, j):
    out = 1
    for i in range(j):
        out = out * (x - i) // (i + 1)
    return out


def reduced_ratio_zero(R, G, T):
    """B_T(R|G)=0: no pair with an element of R has max/gcd <= T."""
    pool = sorted(set(R) | set(G))
    for r in R:
        for v in pool:
            if v != r and max(r, v) // gcd(r, v) <= T:
                return False
    return True


# ---------- fiber densities ----------

def rho(shapes, t, N) -> Fraction:
    """mu{theta : ||s theta + d t|| >= 1/N for every shape (s,d)}."""
    pieces = []
    for s, d in shapes:
        length = Fraction(2, N * s)
        for a in range(s):
            lo = frac_q(Fraction(a, s) - Fraction(d, s) * t - Fraction(1, N * s))
            if lo + length <= 1:
                pieces.append((lo, lo + length))
            else:
                pieces.append((lo, ONE))
                pieces.append((ZERO, lo + length - 1))
    pieces.sort()
    covered = ZERO
    cur_lo, cur_hi = pieces[0]
    for lo, hi in pieces[1:]:
        if lo <= cur_hi:
            cur_hi = max(cur_hi, hi)
        else:
            covered += cur_hi - cur_lo
            cur_lo, cur_hi = lo, hi
    covered += cur_hi - cur_lo
    return 1 - covered


def breakpoints(shapes, N):
    cuts = set()
    for s, d in shapes:
        for s2, d2 in shapes:
            kappa = Fraction(d, s) - Fraction(d2, s2)
            if kappa <= 0:
                continue
            for a in range(s):
                for a2 in range(s2):
                    for e in (-1, 1):
                        for e2 in (-1, 1):
                            c0 = Fraction(a * N + e, N * s) - Fraction(a2 * N + e2, N * s2)
                            for z in range(floor_q(c0 - kappa) - 1, ceil_q(c0) + 2):
                                t = (c0 - z) / kappa
                                if 0 < t < 1:
                                    cuts.add(t)
    return cuts


def fiber_integral(arcs, blocks, N) -> Fraction:
    """Exact integral over arcs of the product of block fiber densities (Simpson)."""
    # Each density is piecewise affine, so Simpson integrates up to three factors.
    if len(blocks) > 3:
        raise RuntimeError("fiber product exceeds cubic degree")
    cuts = set()
    for shapes in blocks:
        cuts |= breakpoints(shapes, N)
    cuts = sorted(cuts)

    def value(t):
        out = ONE
        for shapes in blocks:
            out *= rho(shapes, t, N)
        return out

    total = ZERO
    for low, high in arcs:
        pts = [low] + [c for c in cuts if low < c < high] + [high]
        for x, y in zip(pts, pts[1:]):
            total += Fraction(y - x, 6) * (value(x) + 4 * value(Fraction(x + y, 2)) + value(y))
    return total


def ap_shapes(k, L):
    return [(1, j * L) for j in range(k)]


def p_with(arcs, speeds, N) -> Fraction:
    for v in speeds:
        arcs = subtract(arcs, v, N)
    return measure(arcs)


# ---------- Part I: peeling identity ----------

def peeling():
    tested = 0
    for N in range(3, 31):
        for m in range(0, 5):
            G = list(range(1, m + 1))
            arcs = clear_arcs(G, N)
            I = boundary_count(arcs)
            check(I <= sum(G), "arc count exceeds the sum of G")
            for r in sorted({1, 2, m + 1, N + 1, N * N + 1, 2 * N * N - 1}):
                b = beta(arcs, r, N)
                check(measure(subtract(arcs, r, N))
                      == (1 - Fraction(2, N)) * measure(arcs) - b, "peeling identity")
                check(abs(b) <= I * osc(r, N), "boundary bound")
                tested += 1
    # Equality family: G={1}, r = -1 mod N attains the bound; r = +1 mod N the reverse.
    for N in range(3, 31):
        base = clear_arcs([1], N)
        for r, sign in ((2 * N * N - 1, -1), (N * N + N - 1, -1), (2 * N * N + 1, 1)):
            p = measure(subtract(base, r, N))
            check(p == (1 - Fraction(2, N)) ** 2 + sign * osc(r, N), "equality family")
            if N <= 9:
                check(p == oracle.exact_p_N([1, r], N), "oracle cross-check")
    # k-step identity with consecutive primes above N^2.
    for N, m in ((7, 2), (10, 3), (13, 4)):
        G = list(range(1, m + 1))
        arcs = clear_arcs(G, N)
        pG = measure(arcs)
        R = [p for p in range(N * N, 2 * N * N) if is_prime(p)][:4]
        q = 1 - Fraction(2, N)
        cur, defects = arcs, []
        for r in R:
            defects.append(beta(cur, r, N))
            cur = subtract(cur, r, N)
        k = len(R)
        check(measure(cur) == q ** k * pG - sum(q ** (k - 1 - j) * defects[j] for j in range(k)),
              "k-step identity")
    # Lacunary corollary with eps = 1/2.
    for N, m, k in ((10, 3, 4), (20, 4, 3)):
        G = list(range(1, m + 1))
        arcs = clear_arcs(G, N)
        eps = Fraction(1, 2)
        P = measure(arcs)
        budget = sum(G)
        chain = []
        for _ in range(k):
            r = max(ceil_q(Fraction(2 * budget, N) / (eps * P)), (chain[-1] if chain else max(G)) + 1)
            chain.append(r)
            budget += r
            P = P * (1 - eps) * (1 - Fraction(2, N))
        check(p_with(arcs, chain, N) >= P, "lacunary transference")
    return tested


# ---------- Part II: naive Poisson screen at zero relative energy ----------

def naive_screen():
    single_total = single_bad = 0
    worst = None
    for N in range(6, 31):
        for m in range(1, N // 2):
            G = list(range(1, m + 1))
            L = lcm_of(G)
            arcs = clear_arcs(G, N)
            pG = measure(arcs)
            check(pG > 0, "positive grid clearance")
            for r in range(N * N, N * N + 12):
                if gcd(r, L) != 1:
                    continue
                check(reduced_ratio_zero([r], G, N * N - 1), "zero relative energy")
                single_total += 1
                ratio = measure(subtract(arcs, r, N)) / (pG * (1 - Fraction(2, N)))
                if ratio < 1:
                    single_bad += 1
                    if worst is None or ratio < worst[0]:
                        worst = (ratio, N, m, r)
    check((single_total, single_bad) == (896, 231), "single-speed screen counts")
    check(worst == (Fraction(40, 41), 6, 2, 41), "single-speed worst case")
    prime_total = prime_bad = 0
    worst_p = None
    for N in (8, 10, 12, 14):
        primes = [p for p in range(N * N, 3 * N * N) if is_prime(p)][:N]
        for m in range(1, N // 2):
            G = list(range(1, m + 1))
            arcs = clear_arcs(G, N)
            pG = measure(arcs)
            cur = arcs
            for k in range(1, N - m - 1):
                cur = subtract(cur, primes[k - 1], N)
                check(reduced_ratio_zero(primes[:k], G, N * N - 1), "zero relative energy")
                prime_total += 1
                ratio = measure(cur) / (pG * (1 - Fraction(2, N)) ** k)
                if ratio < 1:
                    prime_bad += 1
                    if worst_p is None or ratio < worst_p[0]:
                        worst_p = (ratio, N, m, k)
    check((prime_total, prime_bad) == (120, 103), "prime screen counts")
    check(worst_p[1:] == (10, 4, 4) and worst_p[0] < Fraction(4, 5), "prime screen worst case")
    return single_total, single_bad, prime_total, prime_bad, worst_p[0]


def adjacent_pair():
    """Pair kernel K_N(d|G) and the adjacent pair {M, M+1} over G={1}."""
    kernels = 0
    for N in range(4, 21):
        w = Fraction(2, N)
        for m in range(1, 5):
            arcs = clear_arcs(list(range(1, m + 1)), N)
            pG = measure(arcs)
            I = boundary_count(arcs)
            for d in range(1, 6):
                lim = fiber_integral(arcs, [[(1, 0), (1, d)]], N)
                check(abs(lim - pG * (1 - w) ** 2) <= Fraction(4 * I, N * N * d), "kernel bound")
                kernels += 1
    for N in range(4, 31):
        arcs = clear_arcs([1], N)
        pG = measure(arcs)
        w = Fraction(2, N)
        lim = fiber_integral(arcs, [[(1, 0), (1, 1)]], N)
        check(lim == pG * (1 - w) ** 2 - Fraction(3 * N - 8, N ** 3), "adjacent pair law")
        if N in (4, 8, 30):
            M = max(N * N, floor_q(Fraction(7 * N ** 3, 3 * N - 8)) + 1)
            check(reduced_ratio_zero([M, M + 1], [1], M - 1), "zero relative energy")
            p = p_with(arcs, [M, M + 1], N)
            check(abs(p - lim) <= Fraction(7, M) and p < pG * (1 - w) ** 2, "adjacent pair at height")
    return kernels


# ---------- Part III: fiber law at concrete heights ----------

def fiber_law():
    cases = ((8, [1], 1, 5, Fraction(1, 12), (101, 1001)),
             (12, [1, 2], 2, 8, Fraction(1049, 10080), (1001, 5003)),
             (10, [1, 2, 3], 6, 5, Fraction(3, 20), (1001, 5003)),
             (12, [1, 2, 3], 6, 6, Fraction(127, 720), (1001, 5003)))
    for N, G, L, k, expected, heights in cases:
        arcs = clear_arcs(G, N)
        shapes = ap_shapes(k, L)
        lim = fiber_integral(arcs, [shapes], N)
        check(lim == expected, "fiber limit value")
        D = sum(abs(d) for _, d in shapes)
        I = boundary_count(arcs)
        pois = measure(arcs) * (1 - Fraction(2, N)) ** k
        check(lim < pois, "persistent violation of naive Poisson")
        for M in heights:
            p = p_with(arcs, [s * M + d for s, d in shapes], N)
            check(abs(p - lim) <= Fraction(5 * D + 2 * I, M), "fiber error bound")
            check(p < pois, "violation at finite height")
    # Dilated block (d=0): exact product when N lcm(G) divides M.
    N, G, S = 10, [1, 2, 3], [1, 2, 3, 4]
    arcs = clear_arcs(G, N)
    prod = measure(arcs) * oracle.exact_p_N(S, N)
    for M in (420, 601, 660):
        p = p_with(arcs, [M * s for s in S], N)
        if M % (N * lcm_of(G)) == 0:
            check(p == prod, "exact dilated product")
        check(abs(p - prod) <= Fraction(2 * boundary_count(arcs), M), "dilated bound")
    # Mixed shape with distinct leading coefficients.
    N, G, shapes = 9, [1, 2], [(1, 0), (2, 1), (3, -1)]
    arcs = clear_arcs(G, N)
    lim = fiber_integral(arcs, [shapes], N)
    for M in (401, 1201):
        p = p_with(arcs, [s * M + d for s, d in shapes], N)
        check(abs(p - lim) <= Fraction(5 * 2 + 2 * boundary_count(arcs), M), "mixed fiber bound")
    # Two scales: product of fiber densities.
    N, G = 8, [1, 2]
    arcs = clear_arcs(G, N)
    b1, b2, M1, M2 = [(1, 0), (1, 1)], [(1, 0), (1, 2)], 101, 20011
    lim = fiber_integral(arcs, [b1, b2], N)
    R1 = [M1, M1 + 1]
    p = p_with(arcs, R1 + [M2, M2 + 2], N)
    bound = Fraction(5 * 1 + 2 * 2 + 2 * sum(G), M1) + Fraction(5 * 2 + 2 * (sum(G) + sum(R1)), M2)
    check(abs(p - lim) <= bound, "two-scale fiber bound")
    return lim


# ---------- Part IV: the AP3 law ----------

def ap3():
    for N in range(6, 31):
        whole = [(ZERO, ONE)]
        q = 1 - Fraction(2, N)
        e3 = 1 - Fraction(6, N) + Fraction(10, N * N)
        for L in (1, 2, 5):
            check(fiber_integral(whole, [ap_shapes(2, L)], N) == q ** 2, "Poisson pairs")
            check(fiber_integral(whole, [ap_shapes(3, L)], N) == e3, "AP3 closed form")
        check(q ** 3 - e3 == Fraction(2, N * N) * (1 - Fraction(4, N)), "AP3 defect")
        check(Fraction((N - 2) * (N - 4), N * N) < e3, "AP3 above the pair floor")
    # Conditioned on a grid with N lcm(G) | 2L: exact product with p_N(G).
    for N, G in ((8, [1, 2]), (10, [1, 2]), (12, [1, 2, 3]), (30, [1, 2, 3])):
        arcs = clear_arcs(G, N)
        pG = measure(arcs)
        step = N * lcm_of(G)
        L = step // 2 if step % 2 == 0 else step
        w = Fraction(2, N)
        e3 = 1 - Fraction(6, N) + Fraction(10, N * N)
        check(fiber_integral(arcs, [ap_shapes(3, L)], N) == pG * e3, "conditioned AP3 law")
        for j in (1, 2):
            pair = [(1, 0), (1, j * L)]
            check(fiber_integral(arcs, [pair], N) == pG * (1 - w) ** 2, "conditioned pairs")
    # Arbitrary grids: |integral - p_G E rho_3| <= I/(2L), so L > I/(2 gap) forces the deficit.
    for N, G in ((8, [1, 2]), (10, [1, 2, 3]), (12, [1, 2, 3, 4])):
        arcs = clear_arcs(G, N)
        pG = measure(arcs)
        I = boundary_count(arcs)
        e3 = 1 - Fraction(6, N) + Fraction(10, N * N)
        gap = pG * Fraction(2, N * N) * (1 - Fraction(4, N))
        L = floor_q(Fraction(I) / (2 * gap)) + 1
        for ell in (1, 2, 3, 5, 7, L):
            check(abs(fiber_integral(arcs, [ap_shapes(3, ell)], N) - pG * e3) <= Fraction(I, 2 * ell),
                  "generic progression bound")
        check(fiber_integral(arcs, [ap_shapes(3, L)], N) < pG * (1 - Fraction(2, N)) ** 3,
              "deficit for every grid")
    above = clear_arcs([1, 2], 8)
    check(fiber_integral(above, [ap_shapes(3, 5)], 8) == Fraction(171, 640)
          and fiber_integral(above, [ap_shapes(3, 7)], 8) == Fraction(239, 896)
          and Fraction(171, 640) > Fraction(135, 512) and Fraction(239, 896) > Fraction(135, 512),
          "small steps above Poisson")
    # One explicit height beyond the certified onset.
    N, G, L = 8, [1, 2], 8
    arcs = clear_arcs(G, N)
    pG = measure(arcs)
    lim = pG * Fraction(13, 32)
    pois = pG * Fraction(27, 64)
    onset = ceil_q(Fraction(15 * L + 2 * sum(G)) / (pois - lim))
    M = onset + 1 - onset % 2
    R = [M, M + L, M + 2 * L]
    check(M >= N * N and reduced_ratio_zero(R, G, M // 2 - 1), "zero relative energy")
    p = p_with(arcs, R, N)
    check(abs(p - lim) <= Fraction(15 * L + 2 * sum(G), M) and p < pois, "AP3 at height")
    single = {r: p_with(arcs, [r], N) / pG for r in R}
    kappa1 = sum(1 - single[r] - Fraction(2, N) for r in R)
    kappa2 = ZERO
    for pair in ((R[0], R[1]), (R[0], R[2]), (R[1], R[2])):
        pp = p_with(arcs, list(pair), N)
        check(abs(pp - pG * Fraction(9, 16)) <= Fraction(10 * L + 2 * sum(G), M), "pairs at height")
        kappa2 += 1 - single[pair[0]] - single[pair[1]] + pp / pG - Fraction(4, N*N)
    if kappa1 - Fraction(2, 3) * kappa2 == 0:
        raise RuntimeError("expected nonzero analytic defect at finite AP3 height")
    # Long progression at N=30: true law about 0.854 of Poisson.
    e15 = fiber_integral([(ZERO, ONE)], [ap_shapes(15, 1)], 30)
    check(e15 == Fraction(136673, 450450), "AP15 value")
    check(e15 < Fraction(6, 7) * Fraction(14, 15) ** 15, "AP15 deficit")
    return M, p


# ---------- Part V: relative Kwerel transference and the pair ceiling ----------

def kwerel():
    instances = []
    for N, m in ((10, 2), (12, 3), (16, 3)):
        G = list(range(1, m + 1))
        primes = [p for p in range(N * N, 2 * N * N) if is_prime(p)][:N // 2 + 2]
        instances.append((N, G, primes))
        instances.append((N, G, [N * N + 1 + j * lcm_of(G) for j in range(N // 2 + 2)]))
    instances.append((8, [1], [225, 226]))
    for N, G, R in instances:
        arcs = clear_arcs(G, N)
        pG = measure(arcs)
        n = len(R)
        dist = hit_distribution(arcs, R, N)
        check(sum(dist) == pG and dist[0] == p_with(arcs, R, N), "hit distribution")
        S = [sum((binom(x, j) * dist[x] for x in range(n + 1)), ZERO) / pG for j in range(4)]
        kappa1 = S[1] - Fraction(2 * n, N)
        kappa2 = S[2] - binom(n, 2) * Fraction(4, N * N)
        B = kappa1 - Fraction(2, n) * kappa2
        floor = Fraction((N - 2) * (N + 2 - 2 * n), N * N)
        check(1 - S[1] + Fraction(2, n) * S[2] == floor - B, "relative energy identity")
        check(dist[0] >= pG * (floor - B), "relative Kwerel bound")
        check(dist[0] >= pG * (1 - S[1] + S[2] - S[3]), "Bonferroni three")
        check(dist[0] <= pG * (1 - S[1] + S[2]), "Bonferroni two")
    # Exact moment LP with Poisson pair data.
    for N in range(3, 31):
        for n in range(1, 2 * N + 1):
            lam = Fraction(2 * n, N)
            mu2 = Fraction(4 * n * (n - 1), N * N)
            xs = list(range(n + 1))
            if 2 * n < N + 2:
                law = {1: lam}
                if n >= 2:
                    law[n] = mu2 / (n * (n - 1))
                    law[1] = lam - n * law[n]
                law[0] = 1 - sum(law.values())
                check(min(law.values()) >= 0 and law[0] == Fraction((N - 2) * (N + 2 - 2 * n), N * N),
                      "primal law")
                check(sum(x * v for x, v in law.items()) == lam
                      and sum(x * (x - 1) * v for x, v in law.items()) == mu2, "primal moments")
                A = [[1] * (n + 1), [-1] * (n + 1), xs, [-x for x in xs],
                     [x * (x - 1) for x in xs], [-x * (x - 1) for x in xs]]
                b = [1, -1, lam, -lam, mu2, -mu2]
                c = [1] + [0] * n
                y = [1, 0, 0, 1, Fraction(1, n), 0]
                check(oracle.verify_lp_dual_exact(A, b, c, y) == law[0], "dual certificate")
            else:
                a = floor_q(lam)
                f = lam - a
                low_law = {a: 1 - f, a + 1: f}
                high_law = {1: 1 - (lam - 1) / (n - 1), n: (lam - 1) / (n - 1)}
                low = sum(x * (x - 1) * v for x, v in low_law.items())
                high = sum(x * (x - 1) * v for x, v in high_law.items())
                check(low <= mu2 <= high, "pair data inside the zero-clearance range")
                s = ONE if high == low else (high - mu2) / (high - low)
                law = {}
                for part, weight in ((low_law, s), (high_law, 1 - s)):
                    for x, v in part.items():
                        law[x] = law.get(x, ZERO) + weight * v
                check(min(law.values()) >= 0 and 0 not in law and sum(law.values()) == 1,
                      "zero-clearance law")
                check(sum(x * v for x, v in law.items()) == lam
                      and sum(x * (x - 1) * v for x, v in law.items()) == mu2, "law moments")
        # Pair data buy at most one speed over the first-moment threshold N/2.
        check(sum(1 for n in range(1, 2 * N) if N <= 2 * n < N + 2) == 1, "one extra speed")
        # Degree three with Poisson data reaches 3N/4.
        w = Fraction(2, N)
        for n in range(1, (3 * N) // 4 + 1):
            check(1 - n * w + binom(n, 2) * w ** 2 - binom(n, 3) * w ** 3 > 0, "Bonferroni ladder")
    # Each W76C upper cap permits a tail above the pair ceiling for N >= 6.
    for theta in (Fraction(809, 1000), Fraction(1601, 2000), Fraction(159, 200), Fraction(15061, 20000)):
        # For odd N the first excluded integer is (N+3)/2, for even (N+2)/2.
        check(6 * (2 * theta - 1) >= 3, "largest allowed tail exceeds pair ceiling")
    return True


# ---------- Part VI: isolation grid plus lacunary tail ----------

def isolation_tail():
    n = 12
    V = [g for g in range(1, n) if g not in (5, 7)]
    arcs = clear_arcs(V, n)
    P = measure(arcs)
    check(P == Fraction(1633, 11880), "isolation grid clearance")
    eps = Fraction(1, 2)
    budget, chain = sum(V), []
    for _ in range(4):
        r = max(ceil_q(Fraction(2 * budget, n) / (eps * P)), (chain[-1] if chain else max(V)) + 1)
        chain.append(r)
        budget += r
        P = P * (1 - eps) * (1 - Fraction(2, n))
    check(len(V) + len(chain) > n and p_with(arcs, chain, n) >= P > 0, "tail beyond n speeds")
    return chain


def main():
    tested = peeling()
    screen = naive_screen()
    kernels = adjacent_pair()
    two_scale = fiber_law()
    M, p = ap3()
    kwerel()
    chain = isolation_tail()
    if (M, p) != (12903, Fraction(1092822764723, 4304368775454)):
        raise RuntimeError("AP3 height or clearance")
    if two_scale != Fraction(43, 256):
        raise RuntimeError("two-scale limit")
    if chain != [131, 1077, 17628, 633250]:
        raise RuntimeError("isolation chain")
    if screen[4] != Fraction(42568021875, 54355924672):
        raise RuntimeError("worst prime ratio")
    grid = clear_arcs([1], 8)
    mixed = fiber_integral(grid, [[(1, 0), (2, 1)]], 8)
    if mixed != Fraction(13, 32) or mixed / measure(grid) != Fraction(13, 24):
        raise RuntimeError("mixed leading coefficients")
    print(f"peeling identities: {tested}")
    print(f"single-speed screen: {screen[1]}/{screen[0]} violate; primes: {screen[3]}/{screen[2]}")
    print(f"prime worst ratio {screen[4]}")
    print(f"pair kernel bounds: {kernels}")
    print(f"two-scale limit {two_scale}")
    print(f"AP3 height {M}: p={p}")
    print(f"isolation tail {chain}")
    print("WAVE 77B VERIFY PASS")


if __name__ == "__main__":
    main()
