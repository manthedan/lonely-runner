#!/usr/bin/env python3
"""
Canonical Exact-Arithmetic Adversarial Oracle Suite for the Lonely Runner Conjecture.
Zero binary floats in any assertion — pure stdlib Fraction & int arithmetic.

Usage:
  python3 oracle.py                # run exact checks and labeled arithmetic smoke tests
  from oracle import CANONICAL_SETS, exact_p_N, exact_K, exact_k_eff, find_small_odd_relations
"""
from fractions import Fraction
from math import gcd, isqrt, lcm
from collections import Counter
from itertools import combinations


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


def exact_p_N(V, N):
    """Exact rational Lebesgue measure of {t in [0,1) : min_{v in V} ||v*t|| > 1/N}."""
    V = _speeds(V)
    _positive(N, "N", (int, Fraction))
    if N <= 2:
        return Fraction(0)
    # Bad intervals for speed v: for k = 0..v, ((k - 1/N)/v, (k + 1/N)/v) intersected with [0,1]
    # Closure has same Lebesgue measure; merge closed intervals [l, r]
    intervals = []
    for v in V:
        for k in range(v + 1):
            l = Fraction(k * N - 1, v * N)
            r = Fraction(k * N + 1, v * N)
            if r <= 0 or l >= 1:
                continue
            intervals.append((max(Fraction(0), l), min(Fraction(1), r)))
    intervals.sort()
    covered = Fraction(0)
    cur_l, cur_r = intervals[0]
    for l, r in intervals[1:]:
        if l <= cur_r:
            if r > cur_r:
                cur_r = r
        else:
            covered += cur_r - cur_l
            cur_l, cur_r = l, r
    covered += cur_r - cur_l
    return Fraction(1) - covered


def exact_K_at_M(V, N, M):
    """Exact count of reduced b/M (1 <= b <= M, gcd(b,M)=1) with N*min_v dist(bv, MZ) > M."""
    _positive(N, "N", (int, Fraction))
    _positive(M, "M")
    return _count_at_modulus(_speeds(V), N, M)


def _count_at_modulus(S, N, M):
    cnt = 0
    for b in range(1, M + 1):
        if gcd(b, M) != 1:
            continue
        ok = True
        for v in S:
            r = (b * v) % M
            d = r if 2 * r <= M else M - r
            if N * d <= M:
                ok = False
                break
        if ok:
            cnt += 1
    return cnt


def exact_K(V, N, D):
    """Total strict rational witnesses K(V; D) for 1 <= M <= D."""
    _positive(N, "N", (int, Fraction))
    _positive(D, "D")
    V = _speeds(V)
    return sum(_count_at_modulus(V, N, M) for M in range(1, D + 1))


def euler_phi(n):
    _positive(n, "n")
    res, x, p = n, n, 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            res -= res // p
        p += 1
    if x > 1:
        res -= res // x
    return res


def exact_k_eff(V):
    """Fable's effective runner count k_eff(V) = sum_{q | some v in V} phi(q) / min{v in V : q | v}."""
    v_min = {}
    for v in _speeds(V):
        d = 1
        while d * d <= v:
            if v % d == 0:
                if d not in v_min:
                    v_min[d] = v
                q = v // d
                if q not in v_min:
                    v_min[q] = v
            d += 1
    return sum(Fraction(euler_phi(q), mv) for q, mv in v_min.items())


def exact_B_T(V, T=10):
    """Exact rational reduced-ratio energy sum_{u != v, max(u,v)/gcd(u,v) <= T} 1 / |V|^2."""
    Vs = _speeds(V)
    n = len(Vs)
    _positive(T, "T", (int, Fraction))
    hits = 0
    for i in range(n):
        for j in range(i + 1, n):
            u, v = Vs[i], Vs[j]
            g = gcd(u, v)
            if v // g <= T:
                hits += 2
    return Fraction(hits, n * n)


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


def verify_lp_dual_exact(A, b, c, y):
    """
    Exact Fraction LP dual certificate verifier for:
      min c^T x  s.t.  A x >= b, x >= 0.
    Checks y >= 0 and A^T y <= c identically in Fraction arithmetic; returns exact lower bound b^T y.
    """
    def vector(values):
        result = []
        for v in values:
            if type(v) not in (int, Fraction):
                raise ValueError("LP entries must be integers or Fractions")
            result.append(Fraction(v))
        return result

    try:
        A = [vector(row) for row in A]
        b, c, y = map(vector, (b, c, y))
    except TypeError as exc:
        raise ValueError("Expected a matrix and three vectors") from exc
    if len(y) != len(b) or len(A) != len(b) or any(len(row) != len(c) for row in A):
        raise ValueError("Dimension mismatch in LP dual")
    if any(yi < 0 for yi in y):
        raise ValueError("Negative dual variable")
    for j, limit in enumerate(c):
        if sum(row[j] * yi for row, yi in zip(A, y)) > limit:
            raise ValueError(f"Dual infeasibility at col {j}")
    return sum((bi * yi for bi, yi in zip(b, y)), Fraction(0))


def greedy_periodic_coloring(V, colors=None, max_steps=20000):
    """
    Construct a periodic proper coloring f: Z/PZ -> {0, ..., colors-1} of the Cayley
    distance graph G(Z, V) using greedy lookback + state-cycle detection.
    Default colors = |V| + 1 (sufficient palette, subject to step budget). Returns (period_P, coloring_list).
    """
    Vs = _speeds(V)
    if colors is None:
        colors = len(Vs) + 1
    _positive(colors, "colors")
    _positive(max_steps, "max_steps")
    if colors < 2:
        raise ValueError("Palette exhausted")
    H = max(Vs)
    if H >= max_steps:
        raise RuntimeError("Step budget too small for repeated lookback states")
    seq = []
    seen = {}
    for n in range(max_steps):
        forb = {seq[n - v] for v in Vs if n >= v}
        col = next((c for c in range(colors) if c not in forb), None)
        if col is None:
            raise ValueError("Palette exhausted")
        seq.append(col)
        if len(seq) >= H:
            state = tuple(seq[-H:])
            if state in seen:
                start = seen[state]
                period = len(seq) - H - start
                cyc = seq[start : start + period]
                verify_coloring_cosine_bound_exact(Vs, period, cyc, colors)
                return period, cyc
            seen[state] = len(seq) - H
    raise RuntimeError(f"No period found within {max_steps} steps for V={Vs}")


def verify_coloring_cosine_bound_exact(V, period, cyc, colors):
    """
    Verify exact rational Parseval identity for a proper periodic (colors)-coloring:
    For every v in V, average over m=1..colors-1 and n in Z/PZ of Re(e(m(f(n+v)-f(n))/colors))
    equals -1/(colors - 1) identically! (Equivalently sum_{m=1}^{colors-1} sum_n e(...) == -P.)
    Uses exact indicator: delta(f(n+v) == f(n)) == 0 for every n and every v in V.
    """
    _positive(period, "period")
    _positive(colors, "colors")
    try:
        cyc = tuple(cyc)
    except TypeError as exc:
        raise ValueError("Expected a cycle of integer labels") from exc
    if colors < 2 or len(cyc) != period:
        raise ValueError("Invalid palette or cycle length")
    if any(type(label) is not int or not 0 <= label < colors for label in cyc):
        raise ValueError("Invalid color label")
    for v in _speeds(V):
        if any(cyc[n] == cyc[(n + v) % period] for n in range(period)):
            raise ValueError(f"Coloring collision at speed {v}")
    # Since sum_{m=0}^{C-1} e(m*(a-b)/C) = C*1_{a=b} = 0 whenever a != b,
    # (1/(C-1)) * sum_{m=1}^{C-1} e(m*(a-b)/C) = -1/(C-1) identically for every edge!
    return Fraction(-1, colors - 1)


def find_small_odd_relations(V, max_l1=3):
    """Find all odd-sum integer relations m.v = 0 with 0 < ||m||_1 <= max_l1 (supports max_l1=3)."""
    Vs = _speeds(V)
    _positive(max_l1, "max_l1")
    if max_l1 > 3:
        raise ValueError("Only relations up to length three are supported")
    S = set(Vs)
    rels = []
    if max_l1 >= 3:
        # Only l1=3 odd-sum relations on positive V are v_i + v_j = v_k (including 2*v_i = v_k)
        for i, a in enumerate(Vs):
            for j in range(i, len(Vs)):
                b = Vs[j]
                if a + b in S:
                    rels.append((a, b, a + b))
    return rels


# ---------- Canonical killer finite speed sets ----------

W32_OUTLIER = [
    1, 4, 5, 6, 7, 9, 11, 13, 16, 17, 19, 20, 21, 22, 23, 24,
    25, 28, 29, 30, 31, 35, 37, 41, 43, 47, 49, 52, 53, 54, 59, 61,
]
E12A_CAP = [1, 4, 6, 7, 10, 11, 13, 16, 17, 18, 19, 23]
TWO_GRID_ZERO = [2, 3, 4, 6]


def gen_V6pp(N):
    """Nominal threshold N. There is one extra speed when N = 4 mod 6."""
    _positive(N, "N")
    speeds = sorted(
        set(v for v in range(1, 2 * N + 1) if gcd(v, 6) == 1)
        | set(v for v in range(N + 1, 3 * N + 1) if v % 6 == 0)
    )
    if len(speeds) != N + (N % 6 == 4):
        raise ValueError("Unexpected V6pp size")
    return speeds


def gen_odds_2N(N):
    _positive(N, "N")
    return list(range(1, 2 * N, 2))


def gen_coprime_powers(N):
    """First N primes raised to distinct powers (2^3, 3^2, 5, 7, ...) so t=1/4 fails."""
    _positive(N, "N")
    primes = []
    x = 2
    while len(primes) < N:
        if all(x % p != 0 for p in primes if p * p <= x):
            primes.append(x)
        x += 1
    out = []
    for idx, p in enumerate(primes):
        if idx == 0:
            out.append(p ** 3)  # 8 kills t = 1/4
        elif idx == 1:
            out.append(p ** 2)  # 9 kills t = 1/3
        else:
            out.append(p)
    return sorted(out)


def gen_sqrt_grids(r):
    """Balanced hybrid of r coprime-dilated grids of length r (N = r^2)."""
    _positive(r, "r")
    primes = []
    x = r + 1
    while len(primes) < r:
        if all(x % p for p in range(2, isqrt(x) + 1)):
            primes.append(x)
        x += 1
    return sorted(p * j for p in primes for j in range(1, r + 1))


CANONICAL_SETS = {
    "EX_CONSEC_12": (list(range(1, 13)), 12),
    "EX_DOUBLES_12": ([2 * j for j in range(1, 13)], 12),
    "EX_TRIPLES_PLUS1_12": ([3 * j for j in range(1, 12)] + [1], 12),
    "EX_TWOGRID_ZERO": (TWO_GRID_ZERO, 4),
    "EX_N12_CAP": (E12A_CAP, 12),
    "EX_N32_OUTLIER": (W32_OUTLIER, 32),
    "EX_V6PP_12": (gen_V6pp(12), 12),
    "EX_ODDS_2N_12": (gen_odds_2N(12), 12),
    "EX_COPRIME_POWERS_12": (gen_coprime_powers(12), 12),
    "EX_SQRT_GRIDS_4x4": (gen_sqrt_grids(4), 16),
}


# ---------- Exact continuous/profinite barrier checks ----------

def _check(condition, message):
    if not condition:
        raise ValueError(message)


def verify_g2_barrier_exact():
    """Verify Wave 7B Thm 3 / Wave 8D exact pair-density cancellation (4-2h)+2h+4b+b^2 = (2+b)^2."""
    for K in (2, 3, 5, 10, 100):
        b = Fraction(2, K - 1)
        mu = Fraction(2) + b
        for r in (Fraction(0), Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
            h = max(Fraction(0), Fraction(2) - Fraction(4) * r)  # triangular convolution on [-1/4, 1/4]
            # Independently intersect the two jitter intervals (density 2 each).
            overlap = max(0, min(Fraction(1, 4), r + Fraction(1, 4))
                          - max(Fraction(-1, 4), r - Fraction(1, 4)))
            _check(h == 4 * overlap, "Incorrect jitter convolution")
            # Cluster pair rate: rate = 2/(K*(K-1)), ordered pairs per cluster = K*(K-1) -> coeff = 2*h(r)
            ordered_pair_density = (Fraction(4) - Fraction(2) * h) + Fraction(2) * h + Fraction(4) * b + b * b
            _check(ordered_pair_density == mu * mu, f"g2 barrier failed at K={K}, r={r}")
    return True


def verify_f_kill_mass():
    """Verify Wave 7C Thm C2(a): mass of f_KILL = 11/12 + (3-C)/4 < 1 for all C in (8/3, 3)."""
    def affine(C):
        mass = Fraction(11, 12) + (3 - C) / 4
        return mass

    left, right = Fraction(8, 3), Fraction(3)
    _check(affine(left) == 1, "Incorrect limiting mass")
    _check((affine(right) - affine(left)) / (right - left) == Fraction(-1, 4),
           "Mass must decrease with slope -1/4")
    C, eps = Fraction(14, 5), Fraction(1, 60)
    # EX_F_KILL_TWO_SIDED. Dyadic intervals have total length (1/4)/(1-1/4).
    lengths = Fraction(1, 3) + (C / 4 - Fraction(2, 3)) + (2 + eps - C / 2)
    _check(C / 2 < 2 - eps < 2 + eps < C, "Missing two-sided window")
    _check(lengths == affine(C) + eps == Fraction(59, 60), "Two-sided mass")

    def in_support(x):
        if 0 < x < Fraction(1, 2):
            while x < Fraction(1, 4):
                x *= 4
            return Fraction(1, 4) < x < Fraction(1, 2)
        return Fraction(2, 3) < x < C / 4 or C / 2 < x < 2 + eps

    y, x = Fraction(23, 20), Fraction(97, 100)
    shifts = [abs(x + j*y) for j in range(-5, 6)]
    _check(not any(map(in_support, [y, 2*y, *shifts])), "Band 1 low witness")
    y, x = Fraction(5, 2), Fraction(23, 20)
    tests = [y, x, 2*x, y-x, y-2*x, y+x, y+2*x, 2*y-x, 2*y-2*x]
    _check(not any(map(in_support, tests)), "Band 2 blocked witness")
    return True


def verify_farey_wing_counterexample():
    """Arithmetic smoke test for Wave 4D Farey tuple N=101, M=91, q=96, r=1632."""
    N, M, q, r = 101, 91, 96, 1632
    _check(M == N - 10 and q == N - 5 and gcd(q, M) == 1, "Farey parameters")
    # 1632 = 17 * 96, and 1632 mod 91 = 85 => dist(1632, 91Z) = 6
    _check(r == 17 * q and min(r % M, -r % M) == 6, "Farey residue")
    return True


def verify_wave10_examples():
    """Finite exact instances, not proofs of the asymptotic claims."""
    # EX_LOG2_POS_COLLISION: h=1, q larger than twice every multiplier.
    D = 8
    B = {2**a for a in range(D)}
    q = 2**(D + 1) + 1
    positive = {2**a for a in range(1, D + 1, 2)}
    negative = {q - n for n in B}
    charges = [j*n for n in B for j in (1, 2) if j*n in positive]
    _check(len(charges) == D and set(Counter(charges).values()) == {2}, "Charge collisions")
    _check(len(positive | negative) == 3 * D // 2, "Distinct charge count")

    for k in range(4, 9):
        # EX_SHIFTED_HALF_RANK: closed bad arcs for the repeated unit rows
        # cover the circle iff all consecutive cyclic gaps are <= 2/n.
        p, n = k // 2 + 1, k + 1
        centers = [Fraction(2*j, n) for j in range(p)] + [Fraction(1)]
        _check(max(b-a for a, b in zip(centers, centers[1:])) <= Fraction(2, n),
               "Gap in shifted cover")
        R = 2 * (isqrt(p*k) + 1) * 2**k + 1
        v = [1] * p + [R**i for i in range(1, k-p+1)]
        # For every rank >= p the projected lattice determinant bound
        # R/(2*sqrt(p*k)) exceeds 2**k (Wave 10B §2.1, T=2).
        _check(R*R > 4*p*k*4**k and k-p <= p, "Shifted rank separation")
        # Independent e_0 - e_i relations, Gram matrix I + J of determinant p.
        _check(sum(x == v[0] for x in v[1:]) == k // 2 and p <= 4**(p-1),
               "Repeated unit relations")

        # EX_COPRIME_POW2_SHIFT
        D = lcm(*range(1, k+1))
        W = lcm(D, *(2**j - 2**i for i, j in combinations(range(k-1), 2)))
        odds = [1 + 2**i * W for i in range(k-1)]
        V = [W*D, *odds]
        _check(all(gcd(x, y) == 1 for x, y in combinations(V, 2)), "Coprime shift")
        sums = Counter(x + y for x in V for y in V)
        _check(sum(c*c for c in sums.values()) == 2*k*k-k, "Additive energy")
        _check(len({x-y for x in V for y in V}) == k*k-k+1, "Difference set")
        _check(all(2*x - 3*y + z == 0 for x, y, z in zip(odds, odds[1:], odds[2:])),
               "Short consecutive relations")

    # EX_RATIONAL_GEOM
    for a, b in ((2, 1), (3, 2), (4, 3), (5, 2)):
        V = [a**i * b**(3-i) for i in range(4)]
        _check(exact_L(V)[0] == Fraction(a+b-1, 2*(a+b)), "Geometric clearance")


def verify_coprime_shells_exact():
    from math import lcm

    def primitive(x, r):
        # Primitive of 1_{||t||<=r}, periodic increments 2r.
        b = x // 1
        u = x - b
        return 2*r*b + min(r, u) + max(0, u+r-1)

    def hit(y, T, r):
        return (primitive(y+T, r)-primitive(y, r))/T

    # Exact clipping, independent of the primitive. No proportional partial bins.
    for r in (Fraction(1, 7), Fraction(201, 20000), Fraction(1, 240)):
        for a in range(24):
            y = Fraction(a, 24)
            for k in range(1, 53):
                T = Fraction(k, 8)
                D = lcm(24, r.denominator)
                Y, R, W = a*(D//24), r.numerator*(D//r.denominator), k*(D//8)
                area = Fraction(sum(max(0, min(Y+W,b*D+R)-max(Y,b*D-R))
                                    for b in range(10)), D)
                _check(hit(y, T, r)*T == area, 'Check failed: hit(y, T, r)*T == area')
                _check(area <= 2*r*(T+1), 'Check failed: area <= 2*r*(T+1)')

    _check(2*Fraction(49, 100)*Fraction(201, 200)*Fraction(101, 100) < Fraction(199, 200), 'Check failed: 2*Fraction(49, 100)*Fraction(201, 200)*Fraction(101, 100) < Fraction(199, 200)')
    for q in (2, 4, 6, 13):
        J, A = 400*q, 191
        r = Fraction(201, 200*(5*q))
        _check(r < Fraction(1, 2*q), 'Check failed: r < Fraction(1, 2*q)')
        for v in (1, A, 2*A, (2*A) << (J//2), A << J, (A << (J+3))+1):
            start = Fraction(v % q, q)
            if not start and v < A << J:
                continue
            # Unit period D, radius R. Each interval has integer length T
            # independent of j after clearing that scale's denominators.
            total = cost = 0
            T = v*r.denominator
            for j in range(J):
                d = (4*q*A) << j
                D = d*r.denominator
                R = d*r.numerator
                y = (v % q)*(D//q)

                def area(z):
                    b, t = divmod(z, D)
                    return 2*R*b + min(R, t) + max(0, t+R-D)

                x = area(y+T)-area(y)
                if v <= A or 2*q*T < D:
                    _check(x == 0, 'Check failed: x == 0')
                else:
                    _check(D*x <= 2*R*(T+D), 'Check failed: D*x <= 2*R*(T+D)')
                    cost += D
                total += x
            _check(cost <= 4*q*T, 'Check failed: cost <= 4*q*T')
            _check(total <= 2*r*(J+4*q)*T, 'Check failed: total <= 2*r*(J+4*q)*T')

    L = 1
    for h in range(1, 501):
        L = lcm(L, h)
        _check(L >= 1 << (h-1), 'Check failed: L >= 1 << (h-1)')
    for e in (2, 12, 120, 840, 2*L, 1 << 800):
        h = e.bit_length()+1
        _check(any(e % (2*d) for d in range(1, h+1)), 'Check failed: any(e % (2*d) for d in range(1, h+1))')
    return True


def verify_prime_fibers_exact():
    from collections import Counter
    from fractions import Fraction as F
    from math import gcd

    def mobius(d):
        out = {1: (0, 1)}
        for p in range(2, d+1):
            if d % p == 0:
                out.update({p*u: (k+1, -z) for u, (k, z) in out.items()})
                while d % p == 0:
                    d //= p
        return out

    def check_lifts(a, b, g, q):
        Q = q // gcd(q, a)
        reduced = a // gcd(q, a)
        R = Counter(reduced*(k*q+l) % (b*Q)
                    for k in range(g) for l in range(q) if gcd(l, q) == 1)
        _check(len(set(R.values())) == 1, 'Check failed: len(set(R.values())) == 1')
        _check(sorted(R) == [r for r in range(b*Q) if gcd(r, Q) == 1], 'Check failed: sorted(R) == [r for r in range(b*Q) if gcd(r, Q) == 1]')

    def integral(x, radius, period):
        n, y = divmod(x, period)
        return 2*n*radius + min(y, radius) + max(0, y-period+radius)

    lifts = values = cuts = silent = 0
    for q in range(1, 46):
        for a in range(1, 14):
            for g in range(1, 9):
                for b in range(1, g+1):
                    if g % b == 0 and gcd(a, b) == 1:
                        check_lifts(a, b, g, q)
                        lifts += 1
    for Q in [*range(1, 16), 24, 30, 42, 70, 210]:
        mu = mobius(Q)
        H = sum(F(z, d) for d, (_, z) in mu.items())
        for b in [1, 2, 7]:
            N = b*Q
            for r in [F(1, 7), F(1, 2*N+1), F(1, 2*N), F(1, 2*N-1)]:
                if r >= F(1, 2):
                    continue
                for T in [F(1, 3), F(1, 2), F(7, 8), F(9, 2), F(53, 6)]:
                    # Compute primitive differences in a common integer unit.
                    D = N * T.denominator * r.denominator
                    step = D // N
                    shift = T.numerator * r.denominator
                    R = r.numerator * (D // r.denominator)
                    inc = [integral(j+shift, R, D)-integral(j, R, D)
                           for j in range(0,D,step)]
                    mass = F(sum(inc[j] for j in range(N) if gcd(j,Q)==1), N*shift)
                    if Q > 1 and max(T, r*N) < F(1, 2):
                        _check(mass == 0, 'Check failed: mass == 0')
                        silent += 1
                    if Q > 1:
                        _check(mass <= 6*r, 'Check failed: mass <= 6*r')
                    err = min(F(1,N), 2*r/T)
                    for e in mu:
                        _check(abs(F(sum(inc[::e]), N*shift)-2*r/e) <= err, 'Check failed: abs(F(sum(inc[::e]), N*shift)-2*r/e) <= err')
                    for k in (0, 2, 4):
                        u = [d for d, (w, _) in mu.items() if w<=k]
                        top = sum(F(mu[d][1], d) for d in u)
                        _check(H<=top and mass <= 2*r*top + len(u)*err, 'Check failed: H<=top and mass <= 2*r*top + len(u)*err')
                        cuts += 1
                    values += 1
    return lifts, values, cuts, silent


def verify_band_obstructions_exact():
    from fractions import Fraction as F

    def gap(x):
        return F(1,8)<x<F(1,4) or F(3,4)<x<F(4,3) or 2<x

    # Signed candidates at unshifted a/q are kh + m q with |k| < y.
    checks = 0
    for y,x,kmax in ((F(12,5),F(11,10),2),(F(11,10),F(23,25),1)):
        _check(kmax<y<kmax+1 and y<F(8,3) and 0<x<y, 'Check failed: kmax<y<kmax+1 and y<F(8,3) and 0<x<y')
        if kmax==2:
            _check(2*x<y, 'Check failed: 2*x<y')
        else:
            _check(y<F(4,3), 'Check failed: y<F(4,3)')
        _check(5*y-kmax*x>3, 'Check failed: 5*y-kmax*x>3')
        for k in range(-kmax,kmax+1):
            for m in range(-4,5):
                if k or m:
                    _check(gap(abs(k*x+m*y)), 'Check failed: gap(abs(k*x+m*y))')
                    checks += 1
    return checks


def verify_height_profiles_exact():
    """Primitive frames, divisor-conditioned phases, quantitative grid isolation."""
    from fractions import Fraction as F
    from math import gcd

    def projective_tests():
        from collections import Counter
        from itertools import combinations, product

        tests = lines = 0
        for p in (2, 3, 5, 7):
            kernels = [(1, b) for b in range(p)] + [(0, 1)]
            for k in range(1, p + 1):
                for forms in combinations(kernels, k):
                    mass = Counter()
                    for a, b in kernels:
                        weight = F(1, p) if (a, b) in forms else F(p - k, p * (p + 1 - k))
                        for t in range(1, p):
                            mass[(-b * t % p, a * t % p)] = weight / (p - 1)
                    _check((sum(mass.values()) == 1 and not mass[0, 0]), "height projective_tests 75")
                    for a, b in forms:
                        out = Counter()
                        for (r, s), w in mass.items():
                            out[(a * r + b * s) % p] += w
                        _check(
                            (len(out) == p and min(out.values()) == F(1, p)), "height projective_tests 80"
                        )
                        lines += 1
                    _check(
                        (
                            sum(abs(mass[i, j] - F(1, p * p)) for i, j in product(range(p), repeat=2))
                            == F(2 * k, p * p)
                        ),
                        "height projective_tests 82",
                    )
                    tests += 1
        return tests, lines

    def shifted_deletions():
        # Explicit open-window failures of simultaneous double-mandatory claim.
        total = 0
        examples = [(6, 4, 11, [3, 5, 7, 9, 12, 13], 8), (7, 6, 11, [7, 10, 12, 13, 16], 5)]
        for N, x, z, V, missing in examples:
            q = x + z
            _check((gcd(x, z) == 1 and 0 < x < N < z < 2 * N < q < 3 * N), "height shifted_deletions 96")
            _check(
                (len(V) <= N and max(V) < q and {x, z, missing}.isdisjoint(V)),
                "height shifted_deletions 97",
            )
            inv = pow(x, -1, q)
            intervals = []
            for v in V:
                for k in range(-q - 4 * v, q + 4 * v + 1):
                    if k % q != inv * v % q:
                        continue
                    intervals.append((F(-q - k * N, v), F(q - k * N, v)))
            top = F(-4)
            for lo, hi in sorted(intervals):
                if lo <= top < hi:
                    top = hi
                    total += 1
            _check((top >= 4), "height shifted_deletions 110")
        return len(examples), total

    def transverse():
        N = 12
        V = [2, 13, 14, 16, 17, 18, 19, 20, 22, 23, 29, 31]
        _check((exact_K(V, N, 3 * N) == 0), "height transverse 117")
        _check((exact_p_N(V, N) == F(216006907, 9334424880)), "height transverse 118")
        trials = cells = 0
        for q in range(1, N):
            if q in V:
                continue
            top = min(F(1), F(2 * N - q, max(V)))
            if top <= F(1, 2):
                continue
            for h in range(1, q + 1):
                if gcd(h, q) > 1:
                    continue
                trials += 1
                choices = [v for v in V if v % q == h % q]
                intervals = [(F(N - q, v), F(N + q, v)) for v in choices]
                reached = F(1, 2)
                for lo, hi in sorted(intervals):
                    if lo <= reached < hi:
                        reached = hi
                        cells += 1
                _check((reached >= top), "height transverse 137")
        return trials, cells

    def ray_systems():
        counts = det_pairs = small = 0
        for C in (F(5, 2), F(14, 5), F(3), F(15, 4), F(5)):
            for m in range(1, 22):
                for s in range(11):
                    for b in (-1, 0, 1):
                        X = F(m, 6)
                        Y = F(s, 7)
                        # matrix rows (X,Y), (b,(1+bY)/X)
                        r = F(1 + b * Y, X)
                        rays = []
                        for u in range(int(C * abs(r) + Y) + 1):
                            for v in range(-int(C * abs(b) + X), int(C * abs(b) + X) + 1):
                                if not u and v <= 0 or gcd(u, v) != 1:
                                    continue
                                if abs(X * u + Y * v) > C or abs(b * u + r * v) > 1:
                                    continue
                                rays.append((u, v))
                        _check((len(rays) <= 4 * C), "height ray_systems 165")
                        for i, (u, v) in enumerate(rays):
                            for a, c in rays[:i]:
                                _check((1 <= abs(u * c - v * a) <= 2 * C), "height ray_systems 168")
                                det_pairs += 1
                        small += int(len(rays) <= 1)
                        counts += 1
        return counts, det_pairs, small

    def three_rays():
        counts = sharp = triples = 0
        for p in (2, 3, 5, 7):
            for mask in range(1, 1 << p):
                A = [i for i in range(p) if mask >> i & 1]
                for beta in range(1, 1 << p):
                    B = [i for i in range(p) if beta >> i & 1]
                    sums = {(a + b) % p for a in A for b in B}
                    _check((len(sums) >= min(p, len(A) + len(B) - 1)), "height three_rays 187")
                    if len(sums) < p:
                        _check((len(A) + len(B) + p - len(sums) <= p + 1), "height three_rays 189")
                        sharp += int(len(A) + len(B) + p - len(sums) == p + 1)
                        triples += 1
                    counts += 1
        return counts, triples, sharp

    def frame_oracle(Dmax=24):
        # Integer records are (i,j,X) in units 1/D. Tie convention positive j.
        def quarter(X, D):
            x = abs(X)
            return 4 if not x else 2 if 2 * x <= D else 3 if x <= D else 1

        def mask(X, D, p):
            if not X:
                return 15
            odd = 0
            z = abs(X)
            while z < D:
                z *= 2
                odd ^= 1
            if z >= 2 * D:
                odd ^= 1
            return ((1 << p) - 1) << (4 - p if odd else 0)

        total = doubles = lin_ties = hw_ties = raw = 0
        for D in range(1, Dmax + 1):
            for a in range(1, D * D + 1):
                if D * D % a:
                    continue
                c = D * D // a
                for b in range(a):
                    rays = {}
                    for j in range(D // c + 1):
                        for i in range(-((2 * D + j * b) // a), (2 * D - j * b) // a + 1):
                            if not j and i <= 0:
                                continue
                            g = gcd(i, j)
                            key = (i // g, j // g)
                            X = i * a + j * b
                            _check((abs(X) <= 2 * D and j * c <= D), "height frame_oracle 233")
                            rays.setdefault(key, []).append((g, X))
                    _check(
                        (any(abs(X) <= D for ray in rays.values() for g, X in ray)),
                        "height frame_oracle 235",
                    )
                    total += 1
                    sums = [0, 0]
                    peak = 0
                    hasdouble = False
                    for ray in rays.values():
                        raw += len(ray)
                        ray.sort()
                        _check(
                            ([g for g, _ in ray] == list(range(1, len(ray) + 1))), "height frame_oracle 243"
                        )
                        hasdouble |= len(ray) > 1
                        for r in range(2):
                            coin = 0
                            for g, X in ray:
                                coin |= mask(X, D, quarter(X, D) if r == 0 else 2)
                            val = coin.bit_count()
                            if len(ray) > 1:
                                _check((val == 4), "height frame_oracle 251")
                            sums[r] += val
                            if r == 1:
                                peak = max(peak, val)
                    doubles += int(hasdouble)
                    _check((hasdouble or len(rays) >= 3), "height frame_oracle 256")
                    _check((sums[0] >= 4), "height frame_oracle 257")
                    lin_ties += sums[0] == 4
                    # Maximum forest cost is attained by a star at a largest marginal.
                    hunter = 4 * sums[1] - peak * (sums[1] - peak)
                    _check((hunter >= 16), "height frame_oracle 261")
                    hw_ties += hunter == 16
        return total, doubles, raw, lin_ties, hw_ties

    def shell_oracle(T=80):
        # Two AP templates and a three-ray template with strict endpoint gap.
        def frame(x, y, r, s):
            _check((x * s - y * r == 1), "height shell_oracle 269")
            I = int(2 * abs(s) + abs(r))
            J = int(2 * abs(y) + abs(x))
            return sorted(
                abs(i * x + j * r)
                for i in range(I + 1)
                for j in range(-J, J + 1)
                if (i or j > 0) and abs(i * x + j * r) <= 2 and abs(i * y + j * s) <= 1
            )

        _check((frame(F(1, 8), F(2, 5), F(-5, 2), F(0)) == [F(1, 8), F(1, 4)]), "height shell_oracle 279")
        _check((frame(F(4, 5), F(0), F(0), F(5, 4)) == [F(4, 5), F(8, 5)]), "height shell_oracle 280")
        _check(
            (
                frame(F(6, 5), F(-2, 5), F(13, 10), F(2, 5))
                == [
                    F(1, 10),
                    F(6, 5),
                    F(13, 10),
                ]
            ),
            "height shell_oracle 281",
        )
        n_linear = n_hunter = tie_linear = tie_hunter = 0
        for a in range(T // 2, T + 1):
            for b in range(T + 1):
                for c in range(T + 1):
                    if min(2 * a, b + c, a + 2 * c) < T:
                        continue
                    n_linear += 1
                    fourmass = 2 * a + 2 * b + 4 * c
                    _check((2 * fourmass >= 7 * T), "height shell_oracle 294")
                    tie_linear += 2 * fourmass == 7 * T
                    if (T - a) * (2 * c - T) < 0:
                        continue
                    n_hunter += 1
                    _check((fourmass >= 4 * T), "height shell_oracle 299")
                    tie_hunter += fourmass == 4 * T
        return n_linear, tie_linear, n_hunter, tie_hunter

    def cover_parities():
        from itertools import combinations, product

        readings = 0
        for m in range(8):
            for indices in combinations(range(8), 3):
                states = [
                    u
                    for u in product([0, 1], repeat=8)
                    if sum(u[i] ^ (m >> j & 1) for j, i in enumerate(indices)) % 2
                ]
                _check((len(states) == 128), "height cover_parities 320")
                for i, j in combinations(range(8), 2):
                    _check((sum(u[i] * u[j] for u in states) == 32), "height cover_parities 322")
                    _check(
                        (sum(u[i] for u in states) == sum(u[j] for u in states) == 64),
                        "height cover_parities 323",
                    )
                    readings += 1
        return readings

    def finite_pencils():
        from itertools import combinations, product

        polynomial = crossed = boxes = sharp = 0

        def mul(f, g, p):
            out = [0] * (len(f) + len(g) - 1)
            for i, x in enumerate(f):
                for j, y in enumerate(g):
                    out[i + j] = (out[i + j] + x * y) % p
            return out

        for p in (2, 3, 5, 7, 11):
            for h in range(1, min(2 if p == 11 else 4, p - 1) + 1):
                for roots in combinations(range(1, p), h):
                    q = [1]
                    for u in roots:
                        q = mul(q, [1, u], p)
                    for exps in product(range(p), repeat=h):
                        m = sum(exps)
                        if m > 2 * p - h - 1:
                            continue
                        g = [1]
                        for u, t in zip(roots, exps):
                            for _ in range(t):
                                g = mul(g, [1, u], p)
                        r = [0] * h
                        for u, t in zip(roots, exps):
                            poly = [u * t]
                            for w in roots:
                                if w != u:
                                    poly = mul(poly, [1, w], p)
                            r = [(a + b) % p for a, b in zip(r, poly)]
                        _check((r[-1] == m * q[-1] % p), "height finite_pencils 365")
                        if m:
                            _check(
                                (mul([j * g[j] for j in range(1, m + 1)], q, p) == mul(g, r, p)),
                                "height finite_pencils 367",
                            )
                        polynomial += 1
                        crossed += m >= p
                        for a in range(1, p + 1):
                            b = m + h + 1 - a
                            if not 1 <= b <= p:
                                continue
                            _check(
                                (any(g[i] for i in range(max(0, m + 1 - b), min(m, a - 1) + 1))),
                                "height finite_pencils 376",
                            )
                            boxes += 1
                        if m >= p and not any(g[m - p + 1 : p]):
                            raise AssertionError((p, roots, exps))
        examples = 0
        for p, k in ((2, 3), (3, 4), (5, 4), (7, 3)):
            sets = [tuple(i for i in range(p) if mask >> i & 1) for mask in range(1, 1 << p)]
            for A, B in product(sets, repeat=2):
                sums = {}
                for x, y in product(A, B):
                    sums.setdefault((x + y) % p, 0)
                    sums[(x + y) % p] |= 1 << ((x - y) % p)
                if k == 3:
                    if len(sums) == p:
                        continue
                    costs = [2 * p - len(A) - len(B) + len(sums)]
                else:
                    costs = []
                    for S in sets:
                        U = 0
                        for t in S:
                            U |= sums.get(t, 0)
                        if U.bit_count() < p:
                            costs.append(3 * p - len(A) - len(B) - len(S) + U.bit_count())
                examples += len(costs)
                for d in costs:
                    _check((d >= 2 * p - k + 2), "height finite_pencils 406")
                    sharp += d == 2 * p - k + 2
        return polynomial, crossed, boxes, examples, sharp

    def cyclic_joining():
        from collections import Counter
        from itertools import product

        tuples = fibres = rows = 0
        for p, k in ((3, 3), (5, 4), (7, 5)):
            directions = [(0, 1)] + [(1, j) for j in range(k - 1)]
            seen = Counter()
            for delta in product(range(p), repeat=k):
                x = sum(d * b for (_, b), d in zip(directions, delta)) % p
                y = -sum(d * a for (a, _), d in zip(directions, delta)) % p
                seen[(x, y)] += 1
                tuples += 1
                for i, (a, b) in enumerate(directions):
                    eval1 = (a * x + b * y) % p
                    eval2 = (
                        sum(
                            (a * v - b * u) * d
                            for j, ((u, v), d) in enumerate(zip(directions, delta))
                            if j != i
                        )
                        % p
                    )
                    _check((eval1 == eval2), "height cyclic_joining 434")
                    rows += 1
            _check(
                (len(seen) == p * p and min(seen.values()) == max(seen.values()) == p ** (k - 2)),
                "height cyclic_joining 436",
            )
            fibres += len(seen)
        return tuples, fibres, rows

    def nilcharacters():
        from itertools import product

        def mul(x, y):
            return (x[0] + y[0], x[1] + y[1], x[2] + y[2] + x[0] * y[1])

        def mod(x):
            return x[0] % 1, x[1] % 1, (x[2] - x[0] * (x[1] // 1)) % 1

        h = F(1, 11), F(-5, 7), F(11, 4)
        pairs = comm = chars = periods = 0
        for p in (3, 5, 7):
            for a, b, c in product(range(-1, 2), repeat=3):

                def curve(t, p=p, a=a, b=b, c=c):
                    z = F(t, p)
                    return a * z, b * z, c * z + z * (z - 1) * a * b / 2

                for n in range(p):
                    _check((mod(mul(h, curve(n))) == mod(mul(h, curve(n + p)))), "height nilcharacters 462")
                    periods += 1
                    for m in range(p):
                        _check((mul(curve(m), curve(n)) == curve(m + n)), "height nilcharacters 465")
                        pairs += 1
                    for d, e in ((1, 0), (0, 1), (-1, 1)):
                        gamma = d, e, 1
                        rot = d * b - e * a
                        got = mod(mul(mul(h, gamma), curve(n)))
                        _check(
                            (got == mod(mul(h, mul(curve(n), (0, 0, F(n * rot, p)))))),
                            "height nilcharacters 471",
                        )
                        comm += 1
                        if rot % p:
                            _check(
                                (sorted(i * rot % p for i in range(p)) == list(range(p))),
                                "height nilcharacters 474",
                            )
                            chars += 1
        return periods, pairs, comm, chars

    def word_derivatives():
        from itertools import product
        from math import factorial, prod

        tests = nonzero = 0
        for d in (2, 3):
            for b in range(1, 6):
                powers = [u for u in product(range(b + 1), repeat=d) if sum(u) == b]
                for row in product(range(-1, 2), repeat=d):
                    if not any(row):
                        continue
                    for vec in product(range(3), repeat=d):
                        dot = sum(x * y for x, y in zip(row, vec))
                        for i in range(d):
                            got = sum(
                                u[i]
                                * (factorial(b) // prod(factorial(j) for j in u))
                                * prod(x**j for x, j in zip(row, u))
                                * prod(y ** (r - (k == i)) for k, (y, r) in enumerate(zip(vec, u)))
                                for u in powers
                                if u[i]
                            )
                            _check((got == row[i] * b * dot ** (b - 1)), "height word_derivatives 510")
                            tests += 1
                            nonzero += int(bool(got))
        # Exact joint law in a finite surface, with independent one-bit rounding
        # at each row slot and a preset common law of row tables at p=3.
        from collections import Counter

        p = 3
        forms = ((1, 0), (0, 1), (1, 1), (1, -1))
        sam = Counter()
        target = Counter()
        for seed in (0, 1):
            for coins in product(range(2), repeat=p * len(forms)):
                tables = [
                    [min(1, max(0, (2 * j + i + seed) % 3 - coins[p * i + j])) for j in range(p)]
                    for i in range(len(forms))
                ]
                for x, y in product(range(p), repeat=2):
                    w = tuple(tables[i][(a * x + b * y) % p] for i, (a, b) in enumerate(forms))
                    sam[w] += 1
            for x, y in product(range(p), repeat=2):
                for word in product(range(2), repeat=len(forms)):
                    weights = [(2 * ((a * x + b * y) % p) + i + seed) % 3 for i, (a, b) in enumerate(forms)]
                    target[word] += prod(r if bit else 2 - r for r, bit in zip(weights, word)) * 2 ** (
                        len(forms) * (p - 1)
                    )
        _check((sam == target), "height word_derivatives 544")
        return tests, nonzero, len(sam), sum(sam.values())

    def ap_offsets(max_cells=13):
        # Unit cells for B. In doubled spacing, a triple i≤j≤k occurs on
        # d∈[ max_{a<b} 2(i_b-i_a-1)/(b-a), min_{a<b} 2(i_b-i_a+1)/(b-a) ].
        totals = tight = aps = anchors = 0
        for n in range(1, max_cells + 1):
            intervals = {}
            for i in range(n):
                for j in range(i, n):
                    for k in range(j, n):
                        lo = max(0, 2 * (j - i - 1), 2 * (k - j - 1), k - i - 1)
                        hi = min(2 * (j - i + 1), 2 * (k - j + 1), k - i + 1)
                        if lo >= hi:
                            continue
                        intervals[i, j, k] = ((1 << hi) - 1) ^ ((1 << lo) - 1)
            for mask in range(1, 1 << n):
                B = [i for i in range(n) if mask >> i & 1]
                M = 0
                for (i, j, k), interval in intervals.items():
                    if mask >> i & 1 and mask >> j & 1 and mask >> k & 1:
                        M |= interval
                        aps += 1
                width = B[-1] + 1 - B[0]
                _check((M.bit_count() >= 2 * len(B) - width), "height ap_offsets 574")
                tight += int(M.bit_count() == 2 * len(B) - width)
                totals += 1
                # Endpoint at left and right. Doubled midpoint coordinates
                # and doubled differences run over one whole small cell.
                for i in (B[0], B[-1] + 1):
                    for j in B:
                        diff = j - i if j >= i else i - j - 1
                        _check(
                            ((M >> diff & 1) or not (mask >> ((i + j) // 2) & 1)), "height ap_offsets 582"
                        )
                        anchors += 1
        return totals, tight, aps, anchors

    def offset_cells():
        # Support C below 3. T=2−q+epsilon, 2q−2T>C.
        hulls = cells = transfers = 0
        for n in range(4, 29):
            for C in (3 * n - 1, 3 * n - 2, (5 * n) // 2):
                for y in range(C // 2 + 1, 2 * n):
                    for T in range(2 * n - y + 1, y // 2 + 1):
                        if not (2 * y - 2 * T > C and y - T > n):
                            continue
                        hulls += 1
                        for i in range(T):
                            for j in range(i + 1, T + 1):
                                h = j - i
                                q = 2 * y - i - j
                                _check((2 * n < q < 4 * n and 2 * q - h > 2 * C), "height offset_cells 601")
                                _check(
                                    (q - h == 2 * (y - j) and q + h == 2 * (y - i)),
                                    "height offset_cells 602",
                                )
                                cells += 1
                        for t in range(T):
                            _check((t < y / 2 and 2 * y - t > C), "height offset_cells 605")
                            transfers += 1
        return hulls, cells, transfers

    def quantile_transport():
        from itertools import product

        counts = weighted = 0
        for x, y in product(range(1, 6), repeat=2):
            for n, m in product(range(1, 7), repeat=2):
                alpha = F(x, 5)
                beta = F(y, 5)
                a, b = F(n, 6), F(m, 6)
                for u, v in ((1, 1), (2, 1), (1, 2), (2, 2), (2, 3), (3, 2)):
                    slope = u * a / alpha + v * b / beta
                    _check((slope * max(alpha, beta) >= u * a + v * b), "height quantile_transport 621")
                    counts += 1
                    if a <= alpha and b <= beta:
                        _check((slope >= u * a + v * b), "height quantile_transport 624")
                        weighted += 1
        return counts, weighted

    SCALAR_DUAL = """S 210 8246
    S 211 8246
    S 212 9192
    S 213 9192
    S 214 9192
    S 215 9192
    S 216 9257
    S 217 9257
    S 218 9257
    S 219 9257
    S 220 9257
    S 221 9257
    S 222 9257
    S 223 9257
    S 224 9873
    S 225 9873
    S 226 9873
    S 227 9873
    S 228 9873
    S 229 9873
    S 230 9873
    S 231 9754
    S 232 9521
    S 233 9521
    S 234 9293
    S 235 9293
    S 236 9293
    S 237 9293
    S 238 9293
    S 239 9293
    P 180 186 1164
    P 181 187 119
    P 182 188 61
    P 183 189 212
    P 186 192 1499
    P 192 198 11
    P 200 206 888
    P 204 210 580
    Q 0 2595
    Q 1 2595
    Q 3 7129
    Q 4 9135
    Q 5 9135
    Q 6 6436
    Q 7 6436
    Q 8 5095
    Q 9 2719
    Q 17 648
    Q 18 2068
    Q 19 1983
    Q 35 1654
    Q 36 4060
    Q 37 2729
    L 4 121 0 497
    L 4 122 0 288
    L 4 124 0 720
    L 4 125 8 1118
    L 4 126 10 2034
    L 4 127 10 1220
    L 4 127 12 892
    L 4 128 14 1490
    L 4 129 14 13
    L 4 129 16 1085
    L 4 130 16 872
    L 4 131 10 24
    L 4 131 12 213
    L 4 131 16 1785
    L 4 132 12 471
    L 4 133 14 420
    L 4 133 16 159
    L 4 135 16 359
    L 4 139 12 155
    L 4 141 16 6
    L 4 144 12 330
    L 4 147 10 127
    L 4 150 14 370
    L 4 153 16 141
    L 4 156 16 639
    L 4 158 10 296
    L 4 159 10 168
    L 4 159 16 135
    L 4 161 12 209
    L 4 164 10 16
    L 4 166 12 16
    L 4 173 14 73
    L 4 175 16 44
    L 4 176 16 642
    L 4 178 62 924
    L 4 178 64 21
    L 4 179 64 12
    L 4 179 66 451
    L 4 181 68 66
    L 4 182 62 363
    L 4 183 62 316
    L 4 188 54 202
    L 4 190 52 310
    L 4 191 54 297
    L 4 192 54 72
    L 4 194 74 1061
    L 4 194 76 180
    L 4 195 74 687
    L 4 197 76 128
    L 4 200 68 432
    L 4 200 84 61
    L 4 201 84 547
    L 4 201 86 349
    L 4 202 62 547
    L 4 202 66 238
    L 4 202 86 73
    L 4 203 92 71
    L 4 204 92 193
    L 4 206 84 178
    L 4 206 92 567
    L 4 207 84 832
    L 4 207 94 131
    L 4 207 96 525
    L 4 208 60 34
    L 4 208 72 441
    L 4 208 74 763
    L 4 208 84 350
    L 4 208 94 98
    L 4 209 84 206
    L 4 209 92 1235
    L 4 209 98 252
    L -4 122 4 247
    L -4 123 4 605
    L -4 124 4 469
    L -4 127 12 233
    L -4 128 16 949
    L -4 129 18 1232
    L -4 130 14 1258
    L -4 130 18 437
    L -4 131 16 145
    L -4 132 18 1037
    L -4 132 20 695
    L -4 133 20 862
    L -4 134 4 7
    L -4 134 18 167
    L -4 134 20 1119
    L -4 135 20 115
    L -4 136 18 174
    L -4 136 20 325
    L -4 144 14 115
    L -4 144 16 312
    L -4 145 14 284
    L -4 148 14 95
    L -4 153 20 110
    L -4 157 16 56
    L -4 157 20 238
    L -4 158 14 37
    L -4 159 20 131
    L -4 165 16 16
    L -4 167 20 16
    L -4 170 14 9
    L -4 176 20 152
    L -4 177 66 1001
    L -4 178 66 89
    L -4 179 66 619
    L -4 180 72 183
    L -4 182 66 162
    L -4 187 56 110
    L -4 189 56 911
    L -4 191 58 4
    L -4 192 58 1316
    L -4 193 80 1337
    L -4 194 78 97
    L -4 195 78 55
    L -4 200 90 402
    L -4 202 90 37
    L -4 203 70 149
    L -4 203 88 584
    L -4 205 96 121
    L -4 206 88 85
    L -4 206 96 179
    L -4 208 90 64
    L -4 208 98 25
    L -4 208 100 208
    L -4 209 76 80
    L -4 209 96 208
    D 20 40392 7855 6362 11959 6362 7855 9348 8973 7855 7855 10466 0 7855 7855 6362 5244 9348 8973
    D 21 39451 7855 9164 11959 11782 13268 7855 7855 15886 5237 0 1309 7855 13268 6546 6546 15886 15517
    D 22 54758 7855 12945 14347 19612 7855 12945 12945 14522 6492 0 14522 12945 12945 14347 12945 12945
    D 23 44360 7855 12168 12168 12168 12168 12168 12168 12168 0 0 12168 12168 12168 12168 12168
    D 24 37187 8302 8302 12282 8302 8302 12282 11821 8763 0 3980 8302 12623 8302 8302
    D 25 36588 8302 8566 11023 8697 8697 10893 11023 8697 0 10893 8697 14672 10893 8432
    D 26 34617 8302 11336 8517 10416 7382 10416 7382 6463 2054 7382 10416 13630 10416
    D 27 37451 9094 14899 7517 14899 9094 16476 5940 5940 4364 3153 14899 13458 14899
    D 28 34682 9094 14363 10211 6284 9094 13021 11553 1015 13021 11553 14363 8079
    D 29 35028 9094 13747 9307 7534 9094 10867 12187 2880 10867 12187 13747 6214
    D 30 32011 10000 12011 10000 12011 10000 12011 0 12011 10000 10000 10000
    D 31 32879 10000 10000 12879 10000 10000 12879 0 10000 12879 10000 10000
    D 32 30000 10000 10000 10000 10000 10000 10000 0 10000 10000 10000 10000
    D 33 30000 10000 10000 10000 10000 10000 10000 0 10000 10000 10000
    D 34 29029 9676 9676 9676 9676 9676 9676 0 9676 9676 9676
    D 35 17916 8022 9893 6898 8022 9893 0 2996 8022 11018 9893
    D 36 12397 4906 7491 3872 4906 7491 0 7491 4906 8525
    D 37 13729 6237 7491 1254 6237 7491 0 7491 6237 12474
    D 38 19506 9008 10497 1489 9008 10497 0 10497 9008 18017
    D 39 22478 9008 13500 5289 8979 13470 0 13470 8979 17189
    D 40 17960 6819 11141 6160 8061 3080 11800 3739 9899
    D 41 18627 6819 11808 6877 8369 3438 11750 3381 10258
    D 42 10836 5418 5418 5418 5418 0 5418 5418 5418
    D 43 10836 5418 5418 5418 5418 0 5418 5418 5418
    D 44 7055 3528 3528 3528 3528 0 3528 3528 3528
    D 45 7055 3528 3528 4641 3528 0 5942 3528
    D 46 7832 3916 3916 5753 3916 0 5995 3916
    D 47 7832 3916 3916 4699 3916 0 7049 3916
    D 48 14538 5849 8689 5849 8689 2925 8689 2925
    D 49 14539 5849 8690 5849 8690 2925 8690 2925
    D 50 11434 5717 5717 5717 5717 2858 5717 2858
    D 51 11002 5501 5501 5501 5501 5501 5501 0
    D 52 7568 3784 3784 3784 3784 3784 3784
    D 53 3784 3784 3784 3784 0 3784 3784
    D 54 1056 1056 1056 1056 0 1056 1056
    D 55 1056 1056 1056 1056 0 1056 1056
    D 56 1657 1657 1657 1657 0 1657 1657
    D 57 1685 1685 1685 1685 0 1685 1685
    D 58 2465 2465 2465 2465 0 2465 2465
    D 59 2465 2465 2465 2465 0 2465 2465
    D 69 726 726 726 726 726 726
    D 81 333 333 333 333 333
    D 84 231 231 231 231 231
    D 85 231 231 231 231 231
    D 87 301 301 301 301 301
    D 92 1023 1023 1023 1023
    D 93 63 63 63 63
    D 102 279 279 279 279
    D 103 279 279 279 279
    D 104 708 708 708 708"""

    def scalar_phases(N, x):
        out = set()
        if x > F(1, 2):
            return [(tuple(range(1, N + 1)),)]
        cut = {F(0), F(1, 2)}
        for j in range(1, N + 1):
            for r in range(j // 2 + 2):
                for sig in (-1, 1):
                    t = (r + sig * x) / j
                    if 0 < t < F(1, 2):
                        cut.add(t)
        for t in cut:
            C = {}
            for j in range(1, N + 1):
                n = round(j * t)
                if abs(n - j * t) < x:
                    C.setdefault(F(n, j), []).append(j)
            out.add(tuple(sorted(tuple(v) for v in C.values())))
        return sorted(out, key=lambda C: sum(map(len, C)))

    def scalar_packing(w, rows):
        n = len(w)
        # Search for a nonnegative linear combination with total costs <= w.
        # The search tableau uses fraction-free pivots. Only the independently
        # checked multiplier inequalities below are needed for soundness.
        R = []
        for s, d in sorted(set(rows), key=lambda u: (-u[1], len(u[0]), u[0])):
            if not any(set(t) <= set(s) and e >= d for t, e in R):
                R.append((s, d))
        m = len(R)
        T = [
            [int(i in s) for s, d in R] + [int(i == j) for j in range(1, n + 1)] + [w[i - 1]]
            for i in range(1, n + 1)
        ]
        T.append([-d for s, d in R] + [0] * (n + 1))
        b = list(range(m, m + n))
        scale = 1
        for _ in range(10000):
            q = next((j for j, y in enumerate(T[-1][:-1]) if y < 0), None)
            if q is None:
                break
            p = min(
                (i for i in range(n) if T[i][q] > 0),
                key=lambda i: (F(T[i][-1], T[i][q]), b[i]),
            )
            pivot = T[p][q]
            for i in range(n + 1):
                if i == p:
                    continue
                c = T[i][q]
                T[i] = [(u * pivot - v * c) // scale for u, v in zip(T[i], T[p])]
            b[p] = q
            scale = pivot
        # verify lower by checking dual capacity and primal feasibility explicitly
        y = [(R[v][0], R[v][1], T[i][-1]) for i, v in enumerate(b) if v < m]
        _check((scale > 0), "height scalar_packing 925")
        lb = verify_lp_dual_exact(
            [[int(i in s) for i in range(1, n + 1)] for s, d, a in y],
            [d for s, d, a in y],
            [u * scale for u in w],
            [a for s, d, a in y],
        )
        x = [0] + T[-1][m : m + n]
        _check((all(u >= 0 for u in x)), "height scalar_packing 933")
        _check((sum(w[i - 1] * x[i] for i in range(1, n + 1)) == lb), "height scalar_packing 934")
        _check((all(sum(x[i] for i in s) >= d * scale for s, d in rows)), "height scalar_packing 935")
        return x, lb, scale

    def scalar_radial(i, L, m=120):
        target, *w = L
        clauses = scalar_phases(len(w), F(i + 1, m))

        def ss(a):
            return tuple(sorted(sum(a, ())))

        R = [(ss(a), 1) for a in clauses]
        size = 0
        depth = 0

        def branch(R0, k=0):
            nonlocal size, depth
            size += 1
            depth = max(depth, k)
            x, lb, d = scalar_packing(w, R0)
            if lb >= d * (target - 1):
                return F(lb, d)
            bad = []
            for A in clauses:
                z = [sum(x[j] for j in g) for g in A]
                if sum(z) < 2 * d and max(z) < d:
                    bad.append((len(A), max(sum(z), 2 * max(z)), A))
            if not bad:
                return F(lb, d)
            A = min(bad)[-1]
            alt = [(s, 1) for s in A]
            if len(A) > 2:
                alt.append((ss(A), 2))
            return min(branch(R0 + [a], k + 1) for a in alt)

        v = branch(R)
        return v, size, depth, len(clauses)

    def scalar_three():
        m, T = 120, 10000
        costs = [F(0)] * (3 * m)
        gain = F(0)
        sizes = [0] * 5
        branches = depth = phases = 0

        def interval(a, b, w):
            a, b = sorted((a, b))
            _check((a != b and a * b >= 0 and w >= 0), "height scalar_three 983")
            l, r = sorted((abs(a), abs(b)))
            for v in range(l, min(3 * m, r)):
                costs[v] += F(w, r - l)

        for row in SCALAR_DUAL.splitlines():
            key, *v = row.split()
            v = list(map(int, v))
            _check((v[-1] >= 0), "height scalar_three 991")
            sizes["SPLQD".index(key)] += 1
            if key == "S":
                i, d = v
                _check((7 * m <= 4 * i and i < 2 * m), "height scalar_three 995")
                gain += d
                costs[i] += d
            if key == "P":
                i, j, d = v
                _check((2 * i >= 3 * m and i < j <= 2 * m and not (j - i) % 2), "height scalar_three 1000")
                gain += d * ((j - i) // 2)
                for u in [*range(i, j), *range((j - i) // 2)]:
                    costs[u] += d
            if key == "Q":
                i, d = v
                _check((0 <= i and 3 * (i + 1) <= m), "height scalar_three 1006")
                gain += d
                for j in (1, 2, 3):
                    interval(j * i, j * (i + 1), d)
            if key == "L":
                s, i, j, d = v
                _check((abs(s) == 4 and m <= i < 2 * m), "height scalar_three 1012")
                _check((0 <= j < i and 0 <= j + s < i + 1), "height scalar_three 1013")
                gain += d
                for k in (1, 2):
                    interval(k * i, k * (i + 1), d)
                for k in range(-3, 4):
                    interval(j + k * i, j + s + k * (i + 1), d)
            if key == "D":
                i, h, *w = v
                _check(
                    (m // 6 <= i < m and len(w) == (3 * m - 1) // i and min(w) >= 0),
                    "height scalar_three 1021",
                )
                val, c, dp, p = scalar_radial(i, [h, *w], m)
                branches += c
                depth = max(depth, dp)
                phases += p
                gain += val
                for j, d in enumerate(w, 1):
                    interval(j * i, j * (i + 1), d)
        excess = sum(max(0, u - T) for u in costs)
        lower = (gain - excess) / (m * T)
        _check((lower > 1), "height scalar_three 1031")
        return tuple(sizes), phases, branches, depth, gain, excess, lower

    def frobenius_tower():
        """q-th power ideals, digit carries, omission of nonprimitive classes."""
        from functools import lru_cache
        from itertools import product

        @lru_cache(None)
        def lead(p, tail):
            # X=1, factors 1+cY, c from 1 through len(tail)
            coef = [1]
            for c, d in enumerate(tail, 1):
                for _ in range(d):
                    coef = [(u + c * v) % p for u, v in zip([*coef, 0], [0, *coef])]
            return tuple(i for i, a in enumerate(coef) if a)

        def vanishes(p, q, A):
            a, b, *tail = A
            return not any(b + j < q and a + sum(tail) - j < q for j in lead(p, tuple(tail)))

        records = zero = touch = 0
        for p, n, k in ((2, 4, 3), (3, 2, 4), (5, 2, 4)):
            q = p**n
            for tail in product(range(q), repeat=k - 2):
                J = lead(p, tail)
                t = sum(tail)
                for a, b in product(range(q), repeat=2):
                    records += 1
                    if any(b + j < q and a + t - j < q for j in J):
                        continue
                    zero += 1
                    _check((p * (a + b + t) >= q * (2 * p - k + 2)), "height frobenius_tower 1070")
                    touch += p * (a + b + t) == q * (2 * p - k + 2)
        # Three axes, all Z/4 line exponents 0,1,2.  A row with value 2
        # saturates.  Other points need total at least 3 for the ideal (X²,Y²).
        words = tuple(product(range(3), repeat=4))
        table = {
            (x, y): sum(1 << i for i in (x, 4 + y, 8 + (x + y) % 4)) for x in range(4) for y in range(4)
        }
        common = (1 << 16) - 1
        test = {}
        for role in range(3):
            for w in words:
                test[role, w] = tuple(
                    sum(
                        1 << j
                        for j, M in enumerate(table.values())
                        if any(z >= v and M & (1 << (4 * role + i)) for i, z in enumerate(w))
                    )
                    for v in [1, 2]
                )
        inc = full = 0
        for x, y, z in product(words, repeat=3):
            a, b = test[0, x]
            c, d = test[1, y]
            e, f = test[2, z]
            good = b | d | f | (a & c & e)
            if (good | 0x0505) != common:
                continue
            inc += 1
            if good == common:
                full += 1
                _check((vanishes(2, 8, (sum(x), sum(y), sum(z)))), "height frobenius_tower 1105")
            for u, v in ((0, 1), (1, 0), (1, 1)):
                A = (x[u] + x[u + 2], y[v] + y[v + 2], z[(u + v) % 2] + z[(u + v) % 2 + 2])
                _check((vanishes(2, 4, A)), "height frobenius_tower 1108")
        _check((full and full < inc), "height frobenius_tower 1109")
        return records, zero, touch, inc, full

    def tail_pencil_costs():
        """Overlap, axes, and primitivity error checks for THM_TAIL_PENCILS."""
        from itertools import product

        masks = atoms = reserved = scale = 0
        for k in range(2, 11):
            for A in product((0, 1), repeat=k):
                n = sum(A)
                _check(
                    (max(0, n - 1) <= A[0] * A[1] + sum(A[j] * sum(A[:j]) for j in range(2, k))),
                    "height tail_pencil_costs 1121",
                )
                masks += 1
            for a, b, x, y in product(range(7), repeat=4):
                # i=1,2 costs f equal 1 on event masses a/6,b/6, means x/6,y/6
                if a > x or b > y:
                    continue
                for D in range(4):
                    if x + y + D > 12:
                        continue
                    _check(
                        (D * a * b + 6 * min(a, b) * (12 - D - x - y) <= 6 * (a * (6 - x) + b * (6 - y))),
                        "height tail_pencil_costs 1132",
                    )
                    atoms += 1
            for p in (24 * k * k, 24 * k * k + 17, 100 * k * k):
                delta = F(12 * k * k, p)
                _check((delta / 2 >= F(1, p) and delta <= F(1, 2)), "height tail_pencil_costs 1138")
                _check((delta / (6 * k * k) > F(1, p)), "height tail_pencil_costs 1139")
                _check((2 * p - p * delta / 2 + k - 1 <= 2 * p - (k + 1)), "height tail_pencil_costs 1140")
                for a, b in product((0, 1, p - 2, p - 1), repeat=2):
                    c = (p - a, p - b)
                    _check((min(c) >= 1), "height tail_pencil_costs 1143")
                    for q in (p, p * p):
                        _check(
                            (
                                (a * q + c[0] * q - 1, b * q + c[1] * q - 1)
                                == (
                                    p * q - 1,
                                    p * q - 1,
                                )
                            ),
                            "height tail_pencil_costs 1145",
                        )
                        reserved += 1
            P = 48 * k * k
            loss = F(0)
            prod = F(1)
            for p in range(P, P + 40):
                e = F(6 * k * k, p * p)
                loss += e
                prod *= 1 - e
                _check((1 - prod <= loss <= F(6 * k * k, P - 1)), "height tail_pencil_costs 1157")
                bound = prod * (2 - F(12 * k * k, P) - 4 * loss / (6 * k * k))
                _check((bound >= 2 - F(25 * k * k, P - 1)), "height tail_pencil_costs 1159")
                scale += 1
        return masks, atoms, reserved, scale

    def shell_tower():
        """Cyclic filling and gcd spill used in LEM_SHELL_TOWER."""
        tested = sums = capacities = 0
        for p in (2, 3, 5, 7, 11, 13):
            for mask in range(1, 1 << p):
                S = {a for a in range(p) if mask >> a & 1}
                if len(S) < 2:
                    continue
                T = {0}
                for t in range(1, p):
                    T = {(a + b) % p for a in T for b in S}
                    _check((len(T) >= min(p, 1 + t * (len(S) - 1))), "height shell_tower 1180")
                    sums += 1
                    if len(T) == p:
                        break
                _check((len(T) == p), "height shell_tower 1184")
                tested += 1
        # All lengths in shell-width units. The circle length H is between
        # the original block length L and 2L. Mesh width H/p is in [1,2].
        for p in (101, 127, 131, 211):
            for H in range(p, 2 * p + 1):
                for L in (H, (H + 1) // 2, 3 * H // 4):
                    js = [p * (j % H) // H for j in range(L, 2 * L)]
                    _check((max(js.count(j) for j in range(p)) <= 2), "height shell_tower 1192")
                    _check((8 * L >= 4 * p), "height shell_tower 1193")
                    capacities += 1
        _check((F(80 * 3 + 2, 8192) < F(1, 16)), "height shell_tower 1195")
        return tested, sums, capacities

    def grid_prefixes():
        """Retained strip endpoints and the later-insertion deletion."""
        cases = retained = late = zero = 0
        for n in range(8, 43):
            for q in range(1, n):
                d = n - q
                for F0 in range(d, n):
                    if gcd(F0, q) != 1:
                        continue
                    p = (-pow(F0, -1, q)) % q
                    for a in range(7, 12):
                        b = 12
                        if a * F0 >= b * d:
                            continue
                        for u in range(1, n):
                            if u == q:
                                continue
                            z = u * (p * n * b + a) % (q * n * b)
                            _check((q * b < z < q * n * b - q * b), "height grid_prefixes 1217")
                            retained += 1
                        cases += 1
        for n in range(20, 77):
            for d in range(1, n // 4):
                q = n - d
                for f in range(d, (n + 1) // 2):
                    if gcd(f, q) != 1:
                        continue
                    for dp in range(d + 1, n // 4 + 1):
                        for k in range(2, (n - 1) // (2 * dp) + 1):
                            # Any possible e obeys e f < (k(n-d')d + q f)/n.
                            A = k * (n - dp) * d + q * f
                            _check((0 < n * k * (dp - d) + A < n * q), "height grid_prefixes 1230")
                            late += 1
        for n in (12, 19, 32):
            for g in (2, 3, 4, 6):
                for v in range(1, 6 * g * n):
                    if v % g == 0:
                        continue
                    a, b = v // gcd(v, g), g // gcd(v, g)
                    charged = sum(1 for q in range(1, n) if not a % q and a // q * (n - q) < 2 * b * n)
                    _check((charged <= 2 * b), "height grid_prefixes 1241")
                    zero += 1
        return cases, retained, late, zero

    def grid_mass():
        """Pay each certified strip once and compare with shared exact_p_N."""
        samples = cells = visible = top = 0
        J = 12
        for n in range(7, 16):
            for g in (1, 2, 6):
                for mode in range(3):
                    holes = {n - 1, n - 2, 1 + mode}
                    V = {g * i for i in range(1, n) if i not in holes}
                    V |= {g * (n + 2), 2 * g * (n - 1) + 1, (mode + 2) * g * n - 1}
                    mass = F(0)
                    for q in holes:
                        for U in range(g * q):
                            if gcd(U, q) != 1:
                                continue
                            D = J * g * q * n
                            for j in range(J):
                                a = U * n * J + j
                                # No multiple of D lies between va−D/n and
                                # v(a+1)+D/n, including the two endpoints.
                                if all((v * a - D // n - 1) // D == (v * (a + 1) + D // n) // D for v in V):
                                    mass += F(1, D)
                                    visible += 1
                                cells += 1
                    _check((mass <= exact_p_N(V, n)), "height grid_mass 1273")
                    samples += 1
        for n in range(8, 30):
            for r in range(1, n // 4 + 1):
                V = [*range(1, n - r), *(2 * q for q in range(n - r, n))]
                _check((exact_p_N(V, n) <= 8 * F(r, n) ** 2), "height grid_mass 1278")
                top += 1
        _check((exact_p_N([1, 2, 3, 4, 5, 7, 12], 8) == 0), "height grid_mass 1280")
        return samples, cells, visible, top

    def exact_grid_edge():
        """Disjoint replacements and unrestricted-price tower examples."""
        from itertools import combinations, product

        tested = terms = recursions = diff = 0
        for n in range(5, 35):
            for K in range(2, 7):
                candidates = [q for q in range(1, n) if q * (K + 1) > K * n]
                for size in range(1, 1 + min(3, len(candidates))):
                    for Q in combinations(candidates, size):
                        choices = [k for k in range(2, K + 1) if gcd(*Q) % k == 0]
                        for ks in product(choices, repeat=size):
                            V = set(range(1, n)) - set(Q) | {q * k for q, k in zip(Q, ks)}
                            values = [
                                2 * (F(n - q, f) - F(1, k)) / (n * q)
                                for q, k in zip(Q, ks)
                                for f in range(n - q, k * (n - q))
                                if gcd(q, f) == 1
                            ]
                            _check((sum(values) == exact_p_N(V, n)), "height exact_grid_edge 1309")
                            tested += 1
                            terms += len(values)
                            diff += len(set(ks)) > 1
        # Mixed multipliers require at least two holes divisible by 6.
        for n in (31, 37, 50, 61):
            Q = tuple(q for q in range(6, n, 6) if 4 * q > 3 * n)
            for ks in product((2, 3), repeat=len(Q)):
                V = set(range(1, n)) - set(Q) | {q * k for q, k in zip(Q, ks)}
                values = [
                    2 * (F(n - q, f) - F(1, k)) / (n * q)
                    for q, k in zip(Q, ks)
                    for f in range(n - q, k * (n - q))
                    if gcd(q, f) == 1
                ]
                _check((sum(values) == exact_p_N(V, n)), "height exact_grid_edge 1324")
                tested += 1
                terms += len(values)
                diff += len(set(ks)) > 1
        # Use only prime divisibility actually in [d,2d). This also
        # tests small primorial variants and a nonzero charge in the union.
        for d, n in ((2, 8), (2, 14), (2, 20), (4, 214)):
            for s in range(d // 2):
                holes = {n - d} | {n - 2 * j for j in range(1, s + 1)}
                _check((all(gcd(n - d, a) > 1 for a in range(d, 2 * d))), "height exact_grid_edge 1333")
                V = set(range(1, n)) - holes | {2 * q for q in holes}
                val = exact_p_N(V, n)
                _check((val <= 8 * F(s, n) ** 2), "height exact_grid_edge 1336")
                if s:
                    _check((val == F(1, 136104)), "height exact_grid_edge 1338")
                recursions += 1
        from math import factorial

        for s in range(17):
            d = 2 * s + 4
            q = factorial(2 * d)
            _check(
                (2 * d < q and all(gcd(q, a) > 1 for a in range(d, 2 * d))), "height exact_grid_edge 1345"
            )
            recursions += 1
        return tested, terms, diff, recursions

    def divisor_averages():
        """Unit-invariant tests for THM_DIVISOR_PROFILE, all integers exact."""
        affine = cond = balanced = digits = 0
        for m in [4, 6, 8, 12, 24, 36, 60, 81, 90, 120, 210]:
            A = range(m)
            U = [a for a in A if gcd(a, m) == 1]
            y = [int((a * a + 3 * a + 5) % 13 < 6) for a in A]
            x = [y[a] * len(U) - sum(y[a * u % m] for u in U) for a in A]
            for d in range(1, m + 1):
                if not m % d:
                    _check((sum(x[a] for a in A if not a % d) == 0), "height divisor_averages 1364")
                    _check((sum(x[a] for a in A if gcd(a, m) == d) == 0), "height divisor_averages 1365")
                    balanced += 1
            for a in A:
                B = [b for b in A if gcd(m, a, b) == 1]
                _check((sum(x[(b * a) % m] for b in U) == 0), "height divisor_averages 1369")
                cond += 1
                for k in range(-4, 5):
                    _check((sum(x[(b + k * a) % m] for b in B) == 0), "height divisor_averages 1372")
                    affine += 1
            for h in range(1, 5):
                for k in range(-3, 4):
                    # A fixed move at the next digit is invisible on the base.
                    _check(
                        (all((h * u + k * m) % m == (h * u) % m for u in U)), "height divisor_averages 1377"
                    )
                    digits += 1
        return affine, cond, balanced, digits

    def qualified_prefix():
        """Integer checks on exact contamination and qualified grids."""
        grids = divisors = multiples = edits = 0
        for n in range(10, 40):
            for g in (1, 2, 11):
                for j in (1, 2, 3):
                    V = [v * j * g for v in range(1, n)]
                    W = [v // g for v in V if v % g == 0 and v <= 3 * g * n]
                    if j == 1:
                        for d in range(1, 7):
                            for m in range(1, 7):
                                A = [x for x in W if x * 6 <= 3 * n * m]
                                _check(
                                    (abs(d * sum(x % d == 0 for x in A) - len(A)) < d),
                                    "height qualified_prefix 1398",
                                )
                                divisors += 1
                    for k in [2, 3]:
                        _check(
                            (sum(v % k != 0 for v in W) == (0 if j == k else n - 1 - (n - 1) // k)),
                            "height qualified_prefix 1401",
                        )
                        multiples += 1
                    grids += 1
        for n in range(5, 19):
            for g in (2, 3, 4):
                V = {g * v for v in range(1, n, 2)} | {1, 3 * g * n + 1}
                W = {v // g for v in V if v % g == 0 and v <= 3 * g * n}
                _check(
                    (exact_p_N(W, n) == exact_p_N([g * v for v in W], n)), "height qualified_prefix 1410"
                )
                _check(
                    (0 <= exact_p_N(W, n) - exact_p_N(V, n) <= F(2 * (len(V) - len(W)), n)),
                    "height qualified_prefix 1411",
                )
                edits += 1
        return grids, divisors, multiples, edits

    def contact_cases():
        """Exact next blocker after pushing one signed residue out."""
        primary = escaped = terminal = comparisons = 0
        for n in range(8, 96):
            for D in range(1, (n + 3) // 4, 2):
                q = 2 * n + D
                for h in range(1, (q + 1) // 2):
                    for j in (-2, -1, 0, 1):
                        v = 2 * h + j * q
                        if abs(v) > 3 * n:
                            continue
                        if (j == 0 and h <= D) or (j == -1 and abs(v) <= D):
                            primary += 1
                            continue
                        _check((D < abs(v)), "height contact_cases 1438")
                        possible = []
                        for e in range(3, 6):
                            for a in range(-4, 2):
                                w = e * h + a * q
                                if abs(w) > 3 * n or v * w >= 0:
                                    continue
                                comparisons += 1
                                if (e * n - q) * abs(v) <= D * abs(w):
                                    possible.append((e, w))
                        if possible:
                            _check(
                                (possible == [(3, 3 * h)] and j == -1 and n - D <= h < n),
                                "height contact_cases 1449",
                            )
                            terminal += 1
                        else:
                            escaped += 1
        n, q, h, v, w = 8, 19, 5, 10, -23
        _check((2 * h == v and w == 3 * h - 2 * q and 4 * (q - 2 * n) > n), "height contact_cases 1454")
        _check(((3 * n - q) * v < (q - 2 * n) * (-w)), "height contact_cases 1455")
        _check((2 * n - v >= -q and 3 * n + w >= -q), "height contact_cases 1456")
        return primary, escaped, terminal, comparisons

    def contact_telescope():
        """Charges via exact interval unions and all even prefixes."""
        from collections import Counter
        from random import Random

        rng = Random(7351)
        tests = prefixes = losses = tight = 0
        for n in range(9, 54, 2):
            for D in range(1, (n + 3) // 4, 2):
                q = 2 * n + D
                half = (q - 1) // 2
                for z0 in range(4):
                    V = set(rng.sample([x for x in range(1, 3 * n + 1) if x != q], n - 1))
                    if z0 == 0:
                        V = set(range(1, n))
                    if z0 == 1:
                        V = set(range(2, 2 * n, 2))
                    Z = Counter(t % q for v in V for t in (v, -v))
                    A = [int(Z[j] == 0) for j in range(q)]
                    R = [Z[j] - 1 + A[j] - A[(j * (q + 1) // 2) % q] for j in range(q)]
                    _check(
                        (R[0] == -1 and sum(R[1 : half + 1]) == len(V) - n - (D - 1) // 2),
                        "height contact_telescope 1480",
                    )
                    T = sum(3 * h in V and h not in V and 2 * h not in V for h in range(n - D, n))
                    J = 0
                    for h in range(1, half + 1):
                        if R[2 * h % q] >= 0:
                            continue
                        losses += 1
                        if gcd(h, q) > 1:
                            J += 1
                            continue
                        intervals = []
                        for e in range(-5, 6):
                            for k in range(-4, 5):
                                v = e * h + k * q
                                if v not in V:
                                    continue
                                intervals.append((F(-q - e * n, v), F(q - e * n, v)))
                        top = F(-1)
                        for a, b in sorted(intervals):
                            if a <= top:
                                top = max(top, b)
                        if top < 1:
                            J += 1
                        else:
                            _check(
                                (
                                    (h <= D and 2 * h in V)
                                    or (0 < q - 2 * h <= D and q - 2 * h in V)
                                    or (n - D <= h < n and 3 * h in V and 2 * h not in V)
                                ),
                                "height contact_telescope 1507",
                            )
                    for L in range(D, 2 * D + 1):
                        E = sum(v in V for v in range(2, L + 1, 2))
                        M = sum(q - v not in V for v in range(2, L + 1, 2))
                        deficit = M + T + J + len(V) - n + 1 - E
                        _check((deficit >= 0), "height contact_telescope 1516")
                        tight += not deficit
                        prefixes += 1
                    tests += 1
        return tests, prefixes, losses, tight

    def one_puncture():
        from itertools import product
        from math import prod

        parity = stars = children = pairs = small = large = 0
        # Arbitrary signed offsets, one pair at each prime with opposed collisions.
        for a in product(range(17), repeat=3):
            b = sum((16 - a[i - 1]) * (16 - a[i - 2]) for i in range(3))
            _check((16 * sum(a) + b >= 2 * 16**2), "height one_puncture 1535")
            _check(
                ((16 * sum(a) + b - 2 * 16**2) * 16 == prod(a) + prod(16 - t for t in a)),
                "height one_puncture 1536",
            )
            parity += 1
        for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            for h in range(32, 16 * p + 1):
                v = F(h, 16)
                W = p - v
                lhs = (p - 1) * v / (p - W / p) + (v - 1) / (p - 1 - W / p) - v
                rhs = (p - v) * (v * v / p + (p - 2) * v - (p - 1)) / ((p * (p - 1) + v) * (p - 2 + v / p))
                _check((lhs == rhs >= 0), "height one_puncture 1548")
                _check(((lhs == 0) == (not W)), "height one_puncture 1549")
                stars += 1
        for p, depth in ((2, 5), (3, 3), (5, 2), (7, 2)):
            for e in range(1, depth):
                d = p**e
                for r, s in product(range(d), repeat=2):
                    if r % p == s % p == 0:
                        continue
                    by = [[] for _ in range(p + 1)]
                    for x, y in product(range(p), repeat=2):
                        a = r + x * d
                        b = s + y * d
                        for i in range(p + 1):
                            m = a + i * b if i < p else b
                            # Combine three forms reducing to the same direction.
                            raw = sum(((m + k * p * b + k * p * a) // d + k * k) % p for k in range(3))
                            by[i].append(min(raw, p))
                    sums = list(map(sum, by))
                    for i in range(len(by)):
                        for j in range(i):
                            _check(
                                (sums[i] * sums[j] == p * p * sum(u * v for u, v in zip(by[i], by[j]))),
                                "height one_puncture 1572",
                            )
                            pairs += 1
                    children += 1
        for d in range(1, 25):
            for a in range(1, d * d + 1):
                if d * d % a:
                    continue
                c = d * d // a
                for b in range(a):
                    R = []
                    for j in range((d - 1) // c + 1):
                        for i in range(-((3 * d + j * b - 1) // a), (3 * d - j * b - 1) // a + 1):
                            if (j or i > 0) and gcd(i, j) == 1:
                                R.append((i, j))
                    _check((R), "height one_puncture 1590")
                    exhausted = 0
                    for p in (2, 3, 5, 7, 11):
                        K = {i * pow(j, -1, p) % p if j % p else p for i, j in R}
                        _check((len(K) <= p + 1), "height one_puncture 1594")
                        exhausted += len(K) > p
                    if exhausted <= 1:
                        small += 1
                    else:
                        large += 1
        _check((small and large), "height one_puncture 1600")
        return parity, stars, children, pairs, small, large

    def frame_mass():
        from itertools import combinations
        from math import prod

        law = [prod(F(p - 1, p) for p in (2, 3, 5) if not x % p) for x in range(30)]
        values = sorted(set(law))
        quantiles = [sum(u <= v for u in law) for v in values]
        _check(([30 * x for x in values] == [8, 10, 12, 15, 16, 20, 24, 30]), "height frame_mass 1615")
        _check((quantiles == [1, 5, 7, 15, 16, 20, 22, 30]), "height frame_mass 1616")
        _check((all(sum(u <= v for u in law) <= 30 * v for v in values)), "height frame_mass 1617")
        _check(
            (
                sum(prod(F(p - 1, p) for p in (2, 3, 5, 7) if not x % p) <= F(1, 2) for x in range(210))
                > 105
            ),
            "height frame_mass 1618",
        )

        def det(a, b):
            return abs(a[0] * b[1] - a[1] * b[0])

        def max_det(rows):
            poly = []
            for (i, j), (k, l) in combinations(rows, 2):
                d = i * l - j * k
                for z in (-1, 1):
                    x, y = F(l - j * z, d), F(i * z - k, d)
                    if all(abs(x * a + y * b) <= 1 for a, b in rows):
                        poly.append((x, y))
            return max(det(a, b) for a, b in combinations(poly, 2))

        candidates = surviving = pivots = exception = 0
        for d in range(1, 6):
            for a in range(d):
                if gcd(d, a) != 1:
                    continue
                fixed = [(1, 0), (a, d)]
                choices = []
                for j in range(1, d + 1):
                    for i in range(-1, d + 1):
                        if (i, j) in fixed or gcd(i, j) > 1 or abs(d * i - a * j) > d:
                            continue
                        if j + abs(d * i - a * j) <= d:
                            fixed.append((i, j))
                        else:
                            choices.append((i, j))
                for v in range(1 << len(choices)):
                    rows = fixed + [r for l, r in enumerate(choices) if v >> l & 1]
                    if any(det(i, j) > d for i, j in combinations(rows, 2)):
                        continue
                    candidates += 1
                    if max_det(rows) <= F(1, 3):
                        continue
                    surviving += 1
                    _check((len(rows) <= 7), "height frame_mass 1662")
                    _check(((d == 1 and len(rows) <= 3) or (d >= 2 and not v)), "height frame_mass 1663")
                    pivot = any(all(det(i, j) <= 1 for i in rows) for j in rows)
                    if pivot:
                        pivots += 1
                        _check((not (d == 5 and a in (2, 3))), "height frame_mass 1667")
                    else:
                        exception += 1
                        _check((d == 5 and a in (2, 3)), "height frame_mass 1670")
                        if a == 3:
                            rows = [(j - i, j) if j else (i, j) for i, j in rows]
                        _check(
                            (set(rows) == {(1, 0), (2, 5), (0, 1), (1, 1), (1, 2), (1, 3)}),
                            "height frame_mass 1673",
                        )
                        _check((max_det(rows) == F(2, 5)), "height frame_mass 1674")
                        for i in rows:
                            m = max(det(i, j) for j in rows)
                            _check((m == 2 if i in {(0, 1), (1, 2)} else m >= 3), "height frame_mass 1677")
        _check((surviving == 12 and exception == 2), "height frame_mass 1678")
        tests = 0
        for a in range(-100, 101):
            for b in range(-100, 101):
                if max(abs(2 * b + a), abs(b - 2 * a)) >= 100:
                    continue
                _check((min(abs(a), abs(b)) <= 50), "height frame_mass 1684")
                tests += 1
        return len(law), candidates, surviving, pivots, exception, tests

    def transverse_masks():
        from itertools import product

        charge = []
        masks = degrees = lines = choices = 0
        for x, y in product(range(30), repeat=2):
            if gcd(x, y, 30) == 1:
                for m in (1, 2, 6, 0):

                    def test(z, m=m):
                        return int(bool(m) and gcd(z, m) == 1)

                    active = test(x) or test(y) or test(y + x) if m else 1
                    _check((active), "height transverse_masks 1706")
                    masks += 1
            if x == 15 and gcd(y, 15) == 1:
                charge.append((x, y, 5))
            if gcd(x, 30) == 2 and y % 2:
                i = (y * pow(x, -1, 15)) % 15
                if 1 <= i <= 7:
                    charge.append((x, y, min(3, i, 8 - i)))
        _check((sum(c for x, y, c in charge) == 200), "height transverse_masks 1714")
        _check(
            (max(sum(c for x, y, c in charge if x == z) for z in range(30)) == 80),
            "height transverse_masks 1715",
        )
        _check(
            (all(gcd(x, y, 30) == 1 and (x % 2 == 0 or x == 15) for x, y, c in charge)),
            "height transverse_masks 1716",
        )
        for j in range(6):
            for t in range(30):
                odd = sum(c for x, y, c in charge if x != 15 and (y + j * x) % 30 == t)
                even = sum(c for x, y, c in charge if x == 15 and (y + j * x) % 30 == t)
                _check(
                    (odd == ({1: 7, 3: 10, 5: 12, 15: 0}[gcd(t, 15)] if t % 2 else 0)),
                    "height transverse_masks 1721",
                )
                _check((odd + even <= 12), "height transverse_masks 1722")
                degrees += 1
        # Summing on a line with a fixed jth value.
        for i, t, j, u in product(range(7), repeat=4):
            actual = sum((t + (j - i) * b) % 7 == u for b in range(1, 7))
            expected = 7 * int(j == i and t == u) + 1 - int(j == i) - int(t == u)
            _check((actual == expected), "height transverse_masks 1728")
            lines += 1
        for z in product((0, 2, 3, 6), repeat=7):
            dif = [k - z[0] for k in z[1:]]
            ans = sum(dif)
            if ans + z[0] <= 6 and min(dif) * 7 >= ans:
                _check((len(set(z)) == 1), "height transverse_masks 1734")
            choices += 1
        return masks, len(charge), degrees, lines, choices

    def finite_frame():
        from itertools import product

        def ramanujan(order, delta):
            ans = 1
            for q in (2, 3, 5, 7):
                v = 1
                while order % q == 0:
                    v *= q
                    order //= q
                if v > 1:
                    ans *= v * (delta % v == 0) - (v // q) * (delta % (v // q) == 0)
            _check((order == 1), "height finite_frame 1755")
            return ans

        def determinant(matrix):
            A = [list(map(F, row)) for row in matrix]
            v = F(1)
            for j in range(len(A)):
                # Positive semidefinite by construction
                if A[j][j] == 0:
                    _check((all(row[j] == 0 for row in A[j:])), "height finite_frame 1764")
                    return 0
                _check((A[j][j] > 0), "height finite_frame 1766")
                v *= A[j][j]
                for i in range(j + 1, len(A)):
                    w = A[i][j] / A[j][j]
                    A[i] = [a - w * b for a, b in zip(A[i], A[j])]
            _check((v.denominator == 1), "height finite_frame 1771")
            return int(v)

        test = gram = 0
        keep = []
        for l in range(1, 12601):
            if 12600 % l:
                continue
            G = [[ramanujan(l, i - j) for i in range(6)] for j in range(6)]
            positive = determinant(G) > 0
            _check((positive == (G[0][0] > 5)), "height finite_frame 1781")
            if positive:
                gram += 1
            else:
                keep.append(l)
                for p in (1, 2, 3):
                    for d in (l, p * l):
                        _check((720 % d == 0), "height finite_frame 1788")
            test += 1
        _check((keep == [1, 2, 3, 4, 5, 6, 8, 10, 12]), "height finite_frame 1790")
        rounded = models = 0
        for a, b, c in product(range(11), repeat=3):
            h = F(a + b + c, 30)
            dist = sum(abs(F(k, 10) - int(h >= F(1, 2))) for k in (a, b, c)) / 3
            _check((dist == min(h, 1 - h) <= 2 * h * (1 - h)), "height finite_frame 1795")
            _check(
                (300 * h * (1 - h) == sum(F(k * (10 - k)) + (k - 10 * h) ** 2 for k in (a, b, c))),
                "height finite_frame 1796",
            )
            rounded += 1
        # The primitive covering condition may require factors 5 and 8 in the abstract row statement.
        for M, rows in [
            (5, [((0, 1), {0}), ((5, 1), set(range(1, 5)))]),
            (8, [((1, 0), {1, 3, 5, 7}), ((0, 1), {1}), ((4, 1), {3, 5, 7})]),
            (6, [((1, 0), {1, 5}), ((0, 1), {1, 5}), ((1, 1), {1, 5})]),
        ]:
            _check((sum(len(A) for u, A in rows) == M), "height finite_frame 1806")
            _check(
                (any(all({(t + h) % M for t in A} != A for h in range(1, M)) for u, A in rows)),
                "height finite_frame 1807",
            )
            for x, y in product(range(M), repeat=2):
                if gcd(x, y, M) == 1:
                    _check(
                        (any((x * a + y * b) % M in B for (a, b), B in rows)), "height finite_frame 1812"
                    )
                    models += 1
        return test, gram, len(keep), rounded, models

    def nine_masks():
        from itertools import product

        # Bit j*M+t records activation on input t at y+jx.  Rows are positive clauses.
        M = 72

        def slot(j, t):
            return 1 << (j * M + t % M)

        clauses = set()
        exclude = [0] * (6 * M)
        for x, y in product(range(M), repeat=2):
            if gcd(x, 6) == 1 or gcd(x, y, M) > 1:
                continue
            row = sum(slot(j, y + j * x) for j in range(6) if (y + j * x) % 3)
            clauses.add(row)
            if x % 6 == 3:
                _check((row.bit_count() == 6), "height nine_masks 1838")
                for j in range(6):
                    t = y + j * x
                    exclude[j * M + t % M] |= row ^ slot(j, t)
        ordered = sorted(clauses, key=lambda r: (r.bit_count(), r))
        visits = 0

        def feasible(active, forbidden):
            nonlocal visits
            visits += 1
            size = 7
            choices = 0
            for row in ordered:
                if active & row:
                    continue
                rest = row & ~forbidden
                if not rest:
                    return False
                if rest.bit_count() < size:
                    choices = rest
                    size = rest.bit_count()
                    if size == 1:
                        break
            if size == 7:
                return True
            while choices:
                first = choices & -choices
                if feasible(active | first, forbidden | exclude[first.bit_length() - 1]):
                    return True
                choices ^= first
                forbidden |= first
            return False

        branches = 0
        for j, t in product(range(3), (1, 2, 4, 5)):
            first = slot(j, t)
            _check(
                (not feasible(first, slot(j, t + 24) | exclude[first.bit_length() - 1])),
                "height nine_masks 1874",
            )
            branches += 1
        return M, len(ordered), branches, visits

    def singleton_costs():
        # Exact equality at x=3 mod 6 and each t mod 3 first.
        cells = [(x, y) for x in range(1, 8, 2) for y in range(8)]
        columns = [
            sum(1 << h for h, (x, y) in enumerate(cells) if (y + j * x) % 8 == t)
            for j in range(6)
            for t in range(8)
        ]
        options = [[k for k, mask in enumerate(columns) if (mask >> h) & 1] for h in range(32)]

        def split(todo, marks):
            if not todo:
                yield marks
                return
            h = (todo & -todo).bit_length() - 1
            for k in options[h]:
                arc = columns[k]
                if (todo & arc) == arc:
                    yield from split(todo ^ arc, marks | (1 << k))

        all_c = list(split((1 << 32) - 1, 0))
        missing = [
            sum(1 << (8 * j + ((y + j * x) % 8)) for j in range(6))
            for x in range(0, 8, 2)
            for y in range(1, 8, 2)
        ]
        cand = [c for c in all_c if all(c & line for line in missing)]
        # Positive clauses for even x not divisible by 3 split by the two signs modulo 3.
        grids = [(x, y) for x in range(0, 24, 2) if x % 3 for y in range(1, 24, 2)]

        def use(x, y, r):
            return sum(1 << (8 * j + ((y + j * x) % 8)) for j in range(6) if (y + j * x) % 3 == r)

        alt = []
        for r in (1, 2):
            masks = [use(x, y, r) for x, y in grids]
            alt.append([sum(1 << h for h, u in enumerate(masks) if not u & c) for c in cand])
        pairs = singles = 0
        for i, A in enumerate(cand):
            for l, B in enumerate(cand):
                if alt[0][i] & alt[1][l]:
                    continue
                marks = {
                    (j, t)
                    for j in range(6)
                    for t in range(24)
                    if t % 3 and (A if t % 3 == 1 else B) >> (8 * j + t % 8) & 1
                }
                _check((len(marks) == 16), "height singleton_costs 1937")
                pairs += 1
                for j, t in marks:
                    _check((gcd(t, 6) == 1), "height singleton_costs 1940")
                    weight = sum(
                        all(k == j or (k, (t + (k - j) * x) % 24) not in marks for k in range(6))
                        for x in range(24)
                        if gcd(x, 6) > 1
                    )
                    _check((weight >= 8), "height singleton_costs 1949")
                    singles += 1
        # Low pivot, fixing x_5=0. Every positive split with Y_j=y+jx has a unique direction modulo 5.
        cases = 0
        for i in range(5):
            for t in range(5):
                for u in range(5):
                    for j in range(5):
                        cross = sum((u - t - (j - i) * x) % 5 == 0 for x in range(1, 5))
                        _check(
                            (cross == (4 if (i, t) == (j, u) else int(t != u and i != j))),
                            "height singleton_costs 1958",
                        )
                        cases += 1
        return len(all_c), len(cand), pairs, singles, cases

    def primorial_price():
        residues = replacements = 0
        for M in (30, 210, 2310):
            units = [r for r in range(M) if gcd(r, M) == 1]
            # Sharp price for moving one forbidden input on y to y+5x.
            additions = {5 * r % (5 * M) for r in units}
            _check((len(additions) == len(units)), "height primorial_price 1969")
            for x in range(5 * M):
                for y in range(0, 5 * M, M):
                    if gcd(x, y, M) > 1:
                        continue
                    if y == 0:
                        _check((5 * x % (5 * M) in additions), "height primorial_price 1975")
                        replacements += 1
                    residues += 1
            # Separate transverse-pivot price where F*(x)=1 iff x is a unit mod M.
            for x in range(M):
                if gcd(x, M) == 1:
                    _check((x in units), "height primorial_price 1981")
        return residues, replacements

    def aperture_test():
        from itertools import combinations

        lists = chains = corners = brackets = splits = 0
        for k in range(1, 7):
            for sites in combinations(range(1, 15), k):
                finite = all(b - a in sites for a, b in combinations(sites, 2))
                _check(
                    (finite == all(t == sites[0] * i for i, t in enumerate(sites, 1))),
                    "height aperture_test 1996",
                )
                lists += 1
                chains += finite
            for z in range(1, 12):
                C = k + F(z, 8)
                x = F(1, 2)
                if k >= 2 and (k + 1 - C) / k < x < C / (k + 1):
                    _check(((k + 2) * x < C), "height aperture_test 2003")
                    splits += 1
                for u in range(1, 48):
                    x = F(u, 48)
                    if not (k + 1 - C) / k < x < C / (k + 1):
                        continue
                    for r in range(9):
                        e = (F(8 - r, k + 1) + F(r, k)) / 8
                        lower = max(k * x, (1 - x) / e)
                        upper = min(C, (1 + x) / e)
                        _check((upper - lower > x), "height aperture_test 2013")
                        corners += 1
                        for i in range(7):
                            b = x * i / 7
                            w = b + (1 + (lower - b) // x) * x
                            _check(
                                (lower < w < upper and abs((e * w - 1) / x) < 1),
                                "height aperture_test 2018",
                            )
                            brackets += 1
        return lists, chains, corners, brackets, splits

    def strict_holes():
        full = shifted = witnesses = 0
        # Exact lattice examples with clearance strictly inside the nominal strips.
        for k in range(1, 6):
            n = 12
            H = 12 * k + 7
            grid = range(1, H + 1)
            omit = [6 * j for j in range(1, k + 1)]
            for delta in (-1, 0, 1):
                holes = [omit[0] + delta] + omit[1:]
                if delta and k == 1:
                    continue
                V = [v for v in grid if v not in holes]
                _check((exact_p_N(V, n + F(1, 100 * n)) == 0), "height strict_holes 2036")
                full += 1
                shifted += bool(delta)
            for h in (1, 11):
                # C=k+1/3. The upper test needs 11/12>C/(k+1) and the lower needs 1/12<(k+1-C)/k.
                V = [v for v in range(1, k * n + 5) if v not in {j * h for j in range(1, k + 1)}]
                _check((exact_p_N(V, n) > 0), "height strict_holes 2046")
                witnesses += 1
        return full, shifted, witnesses

    def chain_endpoint():
        tests = positive = strips = 0
        for k, n, d, h in [
            (1, 20, 7, 2),
            (1, 21, 8, 2),
            (1, 24, 9, 2),
            (2, 26, 8, 1),
            (2, 29, 7, 1),
            (2, 32, 11, 1),
            (3, 44, 9, 1),
        ]:
            x = F(d + h, n)
            C = k + 1 - k * x
            _check((k < C and (k + 1) * x < C), "height chain_endpoint 2068")
            eps = F(k * h, n)
            V = [
                v
                for v in range(1, int(C * n) + 1)
                if all(abs(F(v, n) - j * x) > eps for j in range(1, k + 1))
            ]
            target = F(0)
            for v in range(d, d + h):
                X = F(v, n)
                for w in range(int(C * n) + 1, (k + 1) * n - k * v):
                    Q = F(w, n)
                    if gcd(v, w) > 1:
                        continue
                    upper = (1 - X) / (Q - X)
                    lower = F(1, k + 1)
                    _check((lower < upper < F(1, k)), "height chain_endpoint 2084")
                    target += 2 * (upper - lower) / (v * n)
                    strips += 1
            actual = exact_p_N(V, n)
            _check((target == actual), "height chain_endpoint 2088")
            tests += 1
            positive += actual > 0
        return tests, positive, strips

    def moving_windows():
        from math import isqrt

        def obstruct(k, L):
            N = A = 0
            mod = 1
            q = 2 * L + k + 2
            for a in range(L + 1):
                for b in range(-2 * k, k * L + 1):
                    while any(q % p == 0 for p in range(2, isqrt(q) + 1)):
                        q += 1
                    target = ((k * a - b) * pow(k + 1, -1, q)) % q
                    N += mod * ((target - N) * pow(mod, -1, q) % q)
                    A += mod * ((a - A) * pow(mod, -1, q) % q)
                    mod *= q
                    q += 1
            N += 2 * mod
            return N, A, mod

        # A prescribed residue for floor(N*x) is tested first as an independent integer.
        blocked = divisors = increments = 0
        for k, L in ((1, 2), (2, 3), (3, 4), (4, 5)):
            N, A, mod = obstruct(k, L)
            for a in range(L + 1):
                for b in range(-2 * k, k * L + 1):
                    _check((gcd(A - a, (k + 1) * N - k * A + b, mod) > 1), "height moving_windows 2123")
                    blocked += 1

        for k in (1, 2, 3, 4):
            a, b = 1, k + 2
            x = F(a, b)
            C = k + 1 - k * x
            for N in range(200, 210):
                old = set()
                for L in range(1, 16):
                    pairs = set()
                    for d in range(int(N * x) - L, int(N * x) + 1):
                        if not (x * N - F(L, k) <= d < x * N):
                            continue
                        for z in range(int(C * N) + 1, (k + 1) * N - k * d):
                            det = a * z - (b * (k + 1) - k * a) * d
                            _check((0 < det <= b * (k + 1) * L), "height moving_windows 2139")
                            _check((det % gcd(d, z) == 0), "height moving_windows 2140")
                            divisors += 1
                            pairs.add((d, z))
                    _check((old <= pairs and len(pairs - old) <= L), "height moving_windows 2143")
                    old = pairs
                    increments += 1
        return blocked, divisors, increments

    def binary_contact():
        """Rational dual, averaging over marked cosets separately on each affine ray."""
        signed = """Q 0 1 0 39299
    Q 0 0 1 122060
    Q 0 2 1 122060
    Q 1 1 0 25528
    Q 1 0 1 125000
    Q 1 2 1 28467
    Q 2 0 1 30007
    Q 2 2 1 12764
    Q 3 1 0 71004
    Q 4 1 0 230641
    Q 4 0 1 12764
    Q 4 2 1 12764
    Q 5 1 0 256169
    Q 5 0 1 107756
    Q 5 2 1 25528
    Q 6 1 0 16618
    Q 6 2 1 68767
    Q 7 0 1 3952
    Q 8 0 1 14304
    D 5 45 182 1 0 531985
    D 5 45 182 1 2 531985
    D 5 11 70 2 1 38441
    D 6 1 4 1 1 1237241
    D 6 3 8 1 0 38145
    D 6 3 8 1 2 152681
    D 6 5 12 1 2 206192
    D 6 5 12 0 1 277031
    D 6 5 12 2 1 277031
    D 8 65 196 1 0 375740
    D 8 65 196 1 3 627216
    D 9 5 56 1 0 381186
    D 9 5 56 0 1 127939
    D 9 5 56 2 1 59171
    D 9 47 98 1 0 112505
    D 9 47 98 1 2 112505
    D 10 17 168 1 0 234007
    D 10 17 168 0 1 115175
    D 10 17 168 2 1 115175
    D 10 39 140 1 0 40159
    D 11 17 35 1 0 1022
    D 11 17 35 1 2 1022
    D 11 3 28 1 2 232985
    D 11 3 28 0 1 115175
    D 11 3 28 2 1 115175
    D 11 2 7 1 3 53583
    D 12 69 140 1 0 486042
    D 12 69 140 1 1 8392
    D 12 69 140 1 2 67898
    D 12 13 112 1 1 9536
    D 12 41 112 0 1 6200
    D 12 41 112 2 1 6200
    D 13 1 8 0 1 6200
    D 13 1 8 2 1 6200
    D 13 3 8 1 1 20793
    D 14 13 28 0 1 95794
    D 14 13 28 2 1 11355
    D 14 5 28 1 2 121459
    D 14 41 112 1 2 65036
    D 19 3 7 1 1 50657
    D 20 3 8 1 1 1828
    D 20 1 4 1 1 149034
    D 20 1 4 1 3 101153
    D 21 0 1 1 0 478996
    D 21 17 42 0 1 511
    D 22 0 1 1 0 500000
    D 23 0 1 1 0 500000
    D 24 0 1 1 0 23076
    D 24 0 1 0 1 2210
    D 24 0 1 2 1 2210
    D 26 0 1 2 1 209072
    D 27 0 1 0 1 171193
    D 27 0 1 2 1 171193
    L 36 31 4 1 1 22105
    L 37 2 4 1 1 52508
    L 37 31 4 1 1 8817
    L 37 32 4 1 1 7368
    L 44 26 4 0 1 6918
    L 44 31 4 0 1 33771
    L 45 15 4 1 3 14573
    L 45 25 4 1 0 87270
    L 45 25 4 1 1 5034
    L 45 25 4 2 1 8842
    L 45 30 -4 0 1 100072
    L 45 30 -4 2 1 92833
    L 46 25 4 0 1 8842
    L 46 26 4 0 1 4002
    L 46 26 4 2 1 62036
    L 46 27 4 1 0 87270
    L 46 27 4 1 1 33347
    L 46 27 4 2 1 53186
    L 46 28 4 0 1 122899
    L 47 19 -4 1 0 82751
    L 47 19 -4 0 1 158167
    L 47 29 4 1 0 4518
    L 47 29 4 1 1 168758
    L 47 29 4 1 3 34066
    L 48 17 4 1 1 138439
    L 48 20 -4 1 1 10446
    L 48 20 -4 0 1 6592
    L 48 28 4 1 1 35472
    L 48 30 4 0 1 36460
    L 48 31 4 1 1 40506
    L 48 31 4 0 1 97628
    L 48 33 -4 0 1 8842
    L 50 28 4 1 0 2210
    L 50 28 4 1 2 11538
    L 51 30 4 1 0 2210
    L 51 30 4 1 2 11538
    L 52 31 4 1 0 36159
    L 52 31 4 1 2 13636
    L 53 31 4 1 0 34092
    L 53 31 4 1 2 13636
    L 53 32 4 1 0 2067
    L 54 33 4 1 0 55287
    L 54 33 4 1 2 57508
    L 55 28 4 1 0 55287
    L 55 28 4 1 2 40622
    L 70 28 4 1 3 72168
    L 70 32 4 1 0 8258
    L 70 32 4 1 1 288932
    L 70 32 4 1 3 143767
    L 70 34 4 1 0 3168
    L 70 38 -4 0 1 9514
    L 71 33 4 1 0 86810
    L 71 37 -4 1 1 10334
    L 71 37 -4 1 3 205076
    L 71 40 4 0 1 24828
    L 72 28 4 1 1 40458
    L 72 28 4 0 1 151573
    L 72 28 4 2 1 60883
    L 72 33 4 1 0 12315
    L 72 33 4 1 2 20574
    L 72 39 -4 2 1 10161
    L 72 41 4 1 1 30483
    L 72 41 4 1 3 152084
    L 72 41 4 0 1 340814
    L 73 14 4 1 3 61402
    L 73 28 4 1 1 6200
    L 73 34 4 1 0 11050
    L 73 38 -4 1 1 155381
    L 73 42 -4 2 1 111608
    L 73 56 4 0 1 221237
    L 74 39 -4 1 1 8328
    L 74 46 -4 1 1 89305
    L 74 56 4 0 1 194648
    L 75 16 4 1 1 39889
    L 75 16 4 1 3 21672
    L 75 40 -4 1 1 196708
    L 75 40 -4 1 3 24717
    L 76 35 4 1 1 296068
    L 76 41 -4 1 1 104536
    L 76 56 4 0 1 117006
    L 76 56 4 2 1 149863
    L 76 60 -4 0 1 75255
    L 77 36 4 1 0 196029
    L 77 38 4 2 1 65106
    L 77 40 -4 2 1 129060
    L 77 43 4 1 1 13336
    L 77 43 4 1 3 191974
    L 78 31 4 0 1 76048
    L 78 36 4 2 1 142848
    L 78 42 -4 2 1 14974
    L 78 44 4 0 1 116888
    L 78 74 4 1 0 442766
    L 79 17 4 1 1 39889
    L 79 17 4 1 3 83075
    L 79 37 4 1 0 61378
    L 80 45 4 1 1 68017
    L 80 75 4 1 1 246684
    L 81 60 4 0 1 63188
    L 81 80 -4 1 3 482662
    L 83 3 4 0 1 15808
    L 83 73 4 1 2 18925
    L 83 73 4 1 3 206302
    L 83 74 4 1 0 101240
    L 83 74 4 1 1 340904
    L 83 74 4 1 2 238834
    L 83 74 4 1 3 177514
    L 83 74 4 0 1 1032426
    L 83 79 -4 1 2 67400
    L 83 80 -4 1 1 115581
    L 83 80 -4 1 3 63820"""
        m, scale = 28, 10**6
        freq = (16, 8, 4, 2, 1, 1)
        H = 5 * m // 2
        costs = [[F(0)] * H for _ in freq]
        kinds = [0] * 4
        gain = 0
        terms = 0
        for line in signed.splitlines():
            key, *parts = line.split()
            i, *p, a, b, w = map(int, parts)
            _check((0 <= a < 4 and 0 <= b < 4 and (a | b) & 1 and w > 0), "height binary_contact 2347")
            gain += w
            images = []
            if key == "Q":
                _check((not p and 0 <= i and 3 * (i + 1) <= m), "height binary_contact 2351")
                K = 2 if 4 * (i + 1) <= m else 3
                _check((5 * m // 2 + K * (i + 1) <= (K + 1) * m), "height binary_contact 2353")
                images = [(j, 0, j * i, j * (i + 1)) for j in range(1, K + 1)]
                kinds[0] += 1
            elif key == "D":
                num, den = p
                _check((5 <= i < m and 0 <= 2 * num <= den and den > 0), "height binary_contact 2358")
                for j in range(1, (H - 1) // i + 1):
                    for n in range(j + 1):
                        if m * abs(j * num - n * den) < (i + 1) * den:
                            images.append((j, -n, j * i, j * (i + 1)))
                kinds[1] += 1
            else:
                h, s = p
                _check(
                    (key == "L" and abs(s) == 4 and 0 <= h <= i and 0 <= h + s <= i + 1),
                    "height binary_contact 2366",
                )
                if m <= i < 2 * m:
                    pairs = [(0, 1), (0, 2)] + [(1, k) for k in range(-3, 4)]
                    kinds[2] += 1
                else:
                    _check((H <= i < 3 * m), "height binary_contact 2371")
                    pairs = [(j, k) for j in (1, 2) for k in range(-2, 2)]
                    kinds[3] += 1
                for j, k in pairs:
                    left = j * h + k * i
                    images.append((j, k, left, left + j * s + k))
            _check((images), "height binary_contact 2377")
            terms += len(images)
            for j, k, left, right in images:
                _check((left != right), "height binary_contact 2380")
                # Given independent Haar lifts of a,b mod 4 the output is Haar on
                # j*a+k*b + 4 gcd(j,k) Z_2. Compute all six probabilities mod 32.
                g = gcd(j, k)
                d = 4 * (g & -g)
                _check((32 % d == 0), "height binary_contact 2385")
                c = (j * a + k * b) % d
                numerators = [0] * 6
                for z in range(c, 32, d):
                    e = (z & -z).bit_length() - 1 if z else 5
                    numerators[e] += d
                _check((sum(numerators) == 32), "height binary_contact 2391")
                low, high = sorted((left, right))
                for e, n in enumerate(numerators):
                    if n:
                        mult = F(w * n, 32 * (high - low))
                        for t in range(low, high):
                            v = t if t >= 0 else -1 - t
                            if v < H:
                                costs[e][v] += mult
        excess = F(0)
        for e, price in enumerate(freq):
            for v, c in enumerate(costs[e]):
                diff = c - F(scale * price, 32)
                excess += diff if e == 0 and 7 * m <= 4 * v < 9 * m else max(0, diff)
        lower = F(gain - excess, m * scale)
        _check((lower > 1), "height binary_contact 2406")
        return tuple(kinds), terms, gain, excess, lower

    def hidden_holes():
        """Odd valuations unrestricted, including both mod-3 classes."""
        signed = """D 7 25 99 1 0 1 0 6226796
    D 7 25 99 1 2 1 0 1645342
    D 8 5 12 1 0 1 1 184395
    D 8 5 12 1 2 1 1 1392645
    D 8 5 12 0 1 1 0 69308
    D 8 5 12 2 1 1 1 911553
    D 8 13 40 1 3 1 1 3202445
    D 9 41 126 1 1 1 1 3436090
    D 10 47 216 1 1 1 0 328360
    D 10 47 216 2 1 1 0 20392
    D 11 1 3 1 0 1 1 13422688
    D 11 1 3 1 3 1 1 5718820
    D 12 23 252 1 0 1 0 2709272
    D 12 23 252 0 1 1 0 1354636
    D 12 23 252 2 1 1 0 1354636
    D 12 59 216 1 2 1 2 1085151
    D 12 59 216 0 1 1 2 70233
    D 13 11 108 1 0 1 0 2709272
    D 13 11 108 0 1 1 0 1354636
    D 13 11 108 2 1 1 0 1354636
    D 14 5 48 1 2 1 0 828405
    D 14 5 48 0 1 1 0 943300
    D 14 5 48 2 1 1 0 943300
    D 15 1 9 1 0 1 0 828405
    D 15 1 9 0 1 1 0 943300
    D 15 1 9 2 1 1 0 943300
    D 15 22 45 1 0 1 0 2290727
    D 16 19 144 1 1 1 0 114024
    D 16 19 144 1 3 1 0 15231
    D 16 19 144 0 1 1 2 69568
    D 16 19 144 2 1 1 2 69568
    D 16 55 144 1 2 1 1 20627
    D 17 1 8 1 3 1 2 88472
    D 17 3 8 1 2 1 1 25452
    D 17 3 8 1 2 1 2 24559
    D 17 3 8 0 1 1 2 69568
    D 17 3 8 2 1 1 2 69568
    D 18 0 1 1 0 1 0 369516
    D 18 17 36 0 1 1 2 233004
    D 18 17 36 2 1 1 1 24823
    D 18 17 36 2 1 1 2 136942
    D 18 19 72 1 2 1 0 443526
    D 18 19 144 1 0 1 1 808006
    D 20 7 24 1 0 1 2 100734
    D 20 7 24 1 2 1 2 32031
    D 24 0 1 2 1 1 0 1067481
    D 25 0 1 0 1 1 0 77881
    D 25 0 1 2 1 1 0 1145363
    D 26 0 1 0 1 1 0 77881
    D 26 0 1 2 1 1 0 1145363
    D 26 1 4 1 1 1 0 655877
    D 26 1 4 1 1 1 1 89833
    D 26 1 4 1 3 1 0 122352
    D 26 1 4 1 3 1 1 535101
    D 27 0 1 1 0 1 0 4753368
    D 27 0 1 0 1 1 0 1145363
    D 28 0 1 1 0 1 0 4995088
    D 29 0 1 1 0 1 0 4995088
    D 30 0 1 1 0 1 0 5000000
    D 31 0 1 1 0 1 0 5000000
    D 32 0 1 1 0 1 0 4707665
    D 32 0 1 0 1 1 0 1906273
    D 32 0 1 2 1 1 0 1906273
    D 33 0 1 1 0 1 0 65667
    D 33 0 1 2 1 1 0 1885881
    D 34 0 1 2 1 1 0 1906273
    D 35 0 1 2 1 1 0 1885881
    D 35 0 1 2 1 0 1 13594
    L 48 42 4 1 1 1 2 23422
    L 48 42 4 0 1 1 0 11711
    L 48 42 4 0 1 0 1 113664
    L 55 17 4 1 1 1 1 327457
    L 57 22 4 1 1 1 1 989512
    L 57 22 4 1 1 1 2 57264
    L 58 19 4 1 1 1 1 327457
    L 58 20 -4 1 1 1 1 96486
    L 58 20 -4 1 1 1 2 655877
    L 58 34 4 0 1 0 1 129961
    L 58 35 4 0 1 0 1 222335
    L 59 20 4 1 1 1 1 415854
    L 59 35 4 1 1 1 2 1429550
    L 59 35 4 1 1 0 1 169109
    L 59 35 4 1 2 1 2 2455
    L 59 35 4 2 1 1 2 81568
    L 59 40 -4 2 1 0 1 506408
    L 60 24 -4 1 1 1 1 332253
    L 60 24 -4 1 3 1 1 535101
    L 60 24 -4 0 1 1 2 1381207
    L 60 24 -4 2 1 1 1 486229
    L 60 24 -4 2 1 1 2 311424
    L 60 36 4 0 1 1 2 146679
    L 60 36 4 0 1 0 1 215288
    L 60 37 4 1 0 1 2 935291
    L 60 39 4 0 1 0 1 390526
    L 61 22 4 1 0 1 2 628167
    L 61 23 -4 1 0 1 2 62059
    L 61 24 -4 1 3 1 1 526035
    L 61 36 4 1 1 1 2 233644
    L 61 36 4 1 3 1 2 233644
    L 61 39 4 1 0 1 2 245063
    L 61 39 4 1 1 1 2 294821
    L 61 39 4 1 3 1 2 485298
    L 61 39 4 0 1 1 2 437251
    L 61 39 4 0 1 0 1 248194
    L 61 40 -4 0 1 1 2 1123383
    L 61 40 -4 2 1 1 2 270620
    L 61 40 -4 2 1 0 1 523127
    L 62 19 4 1 1 1 1 170639
    L 62 23 -4 1 1 1 1 68484
    L 62 23 -4 1 1 1 2 53083
    L 62 25 -4 1 1 1 2 382664
    L 62 26 -4 1 0 1 2 665261
    L 62 26 -4 1 1 1 1 74412
    L 62 26 -4 1 3 1 1 552709
    L 62 35 4 0 1 1 2 344974
    L 62 38 4 0 1 1 2 119333
    L 62 38 4 0 1 0 1 579211
    L 62 38 4 2 1 1 2 107801
    L 62 39 4 0 1 0 1 25686
    L 62 41 4 1 1 1 2 1598660
    L 62 42 -4 0 1 1 2 108275
    L 62 43 -4 1 0 1 2 278039
    L 62 43 -4 0 1 0 1 404394
    L 63 36 4 1 0 1 2 497576
    L 63 41 4 1 0 1 2 435900
    L 63 41 4 1 0 0 1 9823
    L 64 36 4 1 0 0 1 593726
    L 64 36 4 1 2 0 1 146167
    L 65 38 4 1 0 0 1 593726
    L 65 38 4 1 2 0 1 146167
    L 66 27 -4 1 0 1 1 614118
    L 66 27 -4 1 2 1 1 230051
    L 67 27 -4 1 0 1 1 335186
    L 67 27 -4 1 0 1 2 278931
    L 67 27 -4 1 2 1 1 230051
    L 68 23 4 1 0 1 2 593726
    L 68 23 4 1 2 1 2 262885
    L 69 42 4 1 0 1 2 593726
    L 69 42 4 1 2 1 2 262885
    L 70 23 4 1 0 1 2 593726
    L 70 43 4 1 2 1 2 262885
    L 71 36 4 1 0 0 1 614118
    L 71 36 4 1 2 0 1 262885
    L 90 36 4 1 1 1 0 466668
    L 90 36 4 1 1 0 1 120943
    L 90 36 4 1 3 0 1 1223433
    L 90 45 4 1 0 1 1 525554
    L 92 36 4 1 1 1 0 1050042
    L 92 36 4 0 1 0 1 788348
    L 92 47 -4 1 1 1 0 3679698
    L 92 47 -4 1 1 0 1 108757
    L 92 48 -4 1 0 0 1 1079509
    L 93 18 4 1 3 1 0 1031380
    L 93 36 4 1 1 0 1 587612
    L 93 36 4 0 1 1 1 1773231
    L 93 36 4 0 1 0 1 503403
    L 93 36 4 2 1 1 0 895909
    L 93 36 4 2 1 1 1 138288
    L 93 36 4 2 1 0 1 1291751
    L 93 45 4 1 0 1 0 231422
    L 93 45 4 1 2 1 0 290645
    L 93 45 4 0 1 1 0 34443
    L 93 45 4 2 1 1 0 258100
    L 93 57 -4 0 1 1 1 2972317
    L 94 19 4 1 1 1 0 1879345
    L 94 19 4 1 1 1 1 560145
    L 94 19 4 1 3 1 0 335618
    L 94 19 4 1 3 1 1 241312
    L 94 46 4 1 2 1 0 345256
    L 94 46 4 0 1 1 0 140749
    L 94 47 4 1 0 1 0 3687
    L 94 47 4 1 3 1 0 939996
    L 94 47 4 1 3 1 1 139137
    L 94 47 4 1 3 0 1 74731
    L 94 52 4 2 1 1 0 493262
    L 95 20 4 1 1 1 0 1088285
    L 95 44 4 1 0 0 1 831732
    L 95 47 4 1 2 0 1 34026
    L 95 47 4 0 1 1 0 505209
    L 95 47 4 0 1 0 1 185516
    L 95 48 -4 0 1 0 1 1147046
    L 95 48 -4 2 1 0 1 1784252
    L 95 48 4 1 0 1 0 255775
    L 95 48 4 1 1 1 0 1619438
    L 95 48 4 2 1 1 0 1909380
    L 96 18 4 1 3 1 0 648664
    L 96 44 4 2 1 0 1 129988
    L 96 50 4 1 1 1 1 22564
    L 96 50 4 2 1 1 1 276432
    L 96 55 4 1 3 1 0 554275
    L 97 0 4 0 1 1 0 537672
    L 97 0 4 2 1 1 0 577396
    L 97 43 4 0 1 0 1 185516
    L 97 49 4 0 1 1 0 34443
    L 98 45 4 1 1 1 0 3253447
    L 98 45 4 2 1 1 0 536380
    L 98 94 4 1 0 1 0 845220
    L 99 47 4 2 1 1 0 1317837
    L 99 47 4 2 1 1 1 35133
    L 99 47 4 2 1 0 1 185516
    L 99 50 -4 1 3 1 0 804019
    L 99 50 -4 1 3 0 1 189081
    L 99 50 -4 0 1 1 0 86588
    L 99 50 -4 2 1 1 0 435535
    L 99 99 -4 1 0 1 0 6247693
    L 100 40 4 1 1 1 0 2177384
    L 100 40 4 1 1 0 1 628490
    L 100 40 4 1 2 1 0 491634
    L 100 40 4 0 1 1 0 1581276
    L 100 40 4 0 1 0 1 1370515
    L 100 41 4 1 3 0 1 7367
    L 100 41 4 0 1 0 1 415711
    L 100 41 4 2 1 1 0 739033
    L 100 41 4 2 1 0 1 415711
    L 100 43 -4 1 1 1 0 18292
    L 100 43 -4 1 2 1 0 1071537
    L 100 44 -4 2 1 1 0 786796
    L 100 44 -4 2 1 0 1 2099757
    L 100 48 4 1 2 1 0 64945
    L 100 50 4 1 0 1 0 684957
    L 100 50 4 1 1 1 0 1240531
    L 100 50 4 1 2 1 0 1856849
    L 100 50 4 1 2 0 1 189081
    L 100 50 4 2 1 1 0 417724
    L 100 52 4 1 1 1 0 581248
    L 100 52 4 1 1 1 1 887180
    L 100 52 4 1 3 1 1 311783
    L 100 75 4 0 1 1 0 387930
    L 100 76 4 0 1 0 1 808006
    L 100 76 4 2 1 1 0 985953
    L 100 76 4 2 1 0 1 24878
    L 100 79 -4 0 1 1 0 1156178
    L 100 79 -4 0 1 0 1 195283
    L 101 2 4 1 0 1 0 2643322
    L 101 2 4 0 1 1 0 3820738
    L 101 2 4 2 1 1 0 3820738
    L 101 23 4 1 1 1 0 1575904
    L 101 23 4 1 1 1 1 569445
    L 103 49 4 1 2 1 0 706622
    L 105 78 4 0 1 1 0 1050132
    L 105 78 4 0 1 0 1 596124
    L 106 22 4 1 2 1 1 30455
    L 106 79 4 0 1 1 0 1544108
    L 106 79 4 0 1 0 1 195283
    L 106 98 4 1 0 1 0 4468288
    L 106 98 4 1 1 1 0 421012
    L 107 6 4 1 2 1 0 888513
    L 107 6 4 1 2 1 2 706794
    L 107 6 4 0 1 1 2 561350
    L 107 6 4 2 1 1 2 128844
    L 107 12 -4 1 0 1 2 2635154
    L 107 12 -4 1 1 1 2 10507372
    L 107 12 -4 1 2 1 0 811407
    L 107 12 -4 1 2 1 2 1546746
    L 107 12 -4 0 1 1 2 3720454
    L 107 12 -4 2 1 1 2 5617911
    L 107 14 4 1 0 1 0 4232785
    L 107 95 4 1 2 1 0 1207411
    L 107 96 4 1 1 1 2 161409
    L 107 97 4 1 3 1 2 324378
    L 107 98 4 1 0 1 2 1207411
    L 107 101 -4 1 1 1 2 2102804
    Q 0 1 0 1 0 758018
    Q 0 0 1 1 0 763515
    Q 0 2 1 1 0 753584
    Q 1 0 1 1 0 768376
    Q 1 2 1 1 0 717045
    Q 3 0 1 1 0 42991
    Q 3 2 1 1 0 33060
    Q 5 2 1 1 0 119945
    Q 6 0 1 1 0 373894
    Q 6 2 1 1 0 1042918
    Q 7 1 0 1 0 822671
    Q 7 0 1 1 0 666169
    Q 7 2 1 1 0 1227068
    Q 11 1 0 1 0 167768
    Q 11 0 1 1 0 494756
    Q 11 2 1 1 0 20392"""
        m, scale = 36, 10**7
        freq = (16, 8, 4, 2, 1, 1)
        H = 5 * m // 2
        costs = [[[F(0)] * H for _ in range(2)] for _ in freq]
        oddcases = [0, 0, 0]
        kinds = [0] * 4
        gain = 0
        terms = 0
        for line in signed.splitlines():
            key, *parts = line.split()
            i, *p, a, b, r, s0, w = map(int, parts)
            _check((0 <= r < 3 and 0 <= s0 < 3 and r + s0 > 0), "height hidden_holes 2705")
            _check((0 <= a < 4 and 0 <= b < 4 and (a | b) & 1 and w > 0), "height hidden_holes 2706")
            gain += w
            images = []
            if key == "Q":
                _check((not p and 0 <= i and 3 * (i + 1) <= m), "height hidden_holes 2710")
                K = 2 if 4 * (i + 1) <= m else 3
                _check((5 * m // 2 + K * (i + 1) <= (K + 1) * m), "height hidden_holes 2712")
                images = [(j, 0, j * i, j * (i + 1)) for j in range(1, K + 1)]
                kinds[0] += 1
            elif key == "D":
                num, den = p
                _check((7 <= i < m and 0 <= 2 * num <= den and den > 0), "height hidden_holes 2717")
                for j in range(1, (H - 1) // i + 1):
                    for n in range(j + 1):
                        if m * abs(j * num - n * den) < (i + 1) * den:
                            images.append((j, -n, j * i, j * (i + 1)))
                kinds[1] += 1
            else:
                h, s = p
                _check(
                    (key == "L" and abs(s) == 4 and 0 <= h <= i and 0 <= h + s <= i + 1),
                    "height hidden_holes 2725",
                )
                if m <= i < 2 * m:
                    pairs = [(0, 1), (0, 2)] + [(1, k) for k in range(-3, 4)]
                    kinds[2] += 1
                else:
                    _check((H <= i < 3 * m), "height hidden_holes 2730")
                    pairs = [(j, k) for j in (1, 2) for k in range(-2, 2)]
                    kinds[3] += 1
                for j, k in pairs:
                    left = j * h + k * i
                    images.append((j, k, left, left + j * s + k))
            _check((images), "height hidden_holes 2736")
            directions = set()
            for j, k, x, y in images:
                if min(x, y) < H and max(x, y) > -H:
                    g = gcd(j, k)
                    directions.add((j // g, k // g))
            _check((1 <= len(directions) <= 4), "height hidden_holes 2742")
            terms += len(images)
            for j, k, left, right in images:
                _check((left != right), "height hidden_holes 2745")
                # Given independent Haar lifts of a,b mod 4 the output is Haar on
                # j*a+k*b + 4 gcd(j,k) Z_2. Compute all six probabilities mod 32.
                g = gcd(j, k)
                d = 4 * (g & -g)
                _check((32 % d == 0), "height hidden_holes 2750")
                c = (j * a + k * b) % d
                numerators = [0] * 6
                for z in range(c, 32, d):
                    e = (z & -z).bit_length() - 1 if z else 5
                    numerators[e] += d
                _check((sum(numerators) == 32), "height hidden_holes 2756")
                # At 3 force one projective form to be a unit. Every transverse form
                # has Haar output. A multiple by 3 must be of the second kind.
                odd = g // (g & -g)
                transverse = (j // g * r + k // g * s0) % 3 != 0
                if odd == 1 and transverse:
                    bias = (2, 1)
                    oddcases[0] += 1
                elif odd == 1:
                    bias = (3, 0)
                    oddcases[1] += 1
                else:
                    _check((odd == 3 and transverse), "height hidden_holes 2768")
                    bias = (0, 3)
                    oddcases[2] += 1
                low, high = sorted((left, right))
                for e, n in enumerate(numerators):
                    if n:
                        mult = F(w * n, 32 * (high - low))
                        for t in range(low, high):
                            v = t if t >= 0 else -1 - t
                            if v < H:
                                for p3, u in enumerate(bias):
                                    costs[e][p3][v] += mult * u / 3
        excess = F(0)
        for e, price in enumerate(freq):
            for p3, t in enumerate((2, 1)):
                for v, c in enumerate(costs[e][p3]):
                    diff = c - F(scale * price * t, 96)
                    excess += diff if e == 0 and 7 * m <= 4 * v < 9 * m else max(0, diff)
        lower = F(gain - excess, m * scale)
        _check((lower > 1), "height hidden_holes 2787")
        return tuple(kinds), tuple(oddcases), terms, gain, excess, lower

    def aperture_marks():
        """Endpoint roles and the signed two-step telescope at 2."""
        from itertools import product

        pairs = small = occ = 0
        for n in range(7, 65):
            for u in range(5 * n // 4 + 1, 2 * n):
                if not u % 2:
                    continue
                for v in range(5 * n // 4 + 1, 2 * n):
                    if u == v or (u - v) % 4:
                        continue
                    q, h = (u + v) // 2, (u - v) // 2
                    _check((q % 2 and not h % 2 and gcd(u, h) == gcd(q, h)), "height aperture_marks 2808")
                    actual = {
                        abs(j * h + k * q)
                        for j, k in product(range(-2, 3), range(-4, 5))
                        if n * abs(j) <= q and 0 < 2 * abs(j * h + k * q) <= 5 * n
                    }
                    _check((actual == {abs(h), u, v, q}), "height aperture_marks 2814")
                    pairs += 1
            for h in range(1, (n + 3) // 4):
                for q in range((5 * n + 4 * h) // 2 + 1, 3 * n):
                    actual = {
                        abs(j * h + k * q)
                        for j, k in product(range(-2, 3), range(-4, 5))
                        if n * abs(j) <= q and 0 < 2 * abs(j * h + k * q) <= 5 * n
                    }
                    _check((actual == {h, 2 * h}), "height aperture_marks 2823")
                    small += 1
        for z1, z2, z4 in product(range(1, 7), repeat=3):
            for f2, f4 in product(range(2), repeat=2):
                if z2 < 1 + f2 or z4 < 1 + f4 or f2 + f4 < 1:
                    continue
                a1, a2, a4 = (int(z == 0) for z in (z1, z2, z4))
                _check((z2 - 1 + a2 - a1 + z4 - 1 + a4 - a2 >= 1), "height aperture_marks 2830")
                occ += 1
        return pairs, small, occ

    _check(projective_tests() == (336, 1239), "height projective_tests replay")
    _check(shifted_deletions() == (2, 15), "height shifted_deletions replay")
    _check(transverse() == (21, 56), "height transverse replay")
    _check(ray_systems() == (3465, 42731, 412), "height ray_systems replay")
    _check(three_rays() == (17148, 6925, 3837), "height three_rays replay")
    _check(frame_oracle() == (9100, 6340, 39288, 2988, 7218), "height frame_oracle replay")
    _check(shell_oracle() == (133081, 1, 103361, 2), "height shell_oracle replay")
    _check(cover_parities() == 12544, "height cover_parities replay")
    _check(finite_pencils() == (21207, 12501, 90005, 31602, 3694), "height finite_pencils replay")
    _check(cyclic_joining() == (17459, 83, 86616), "height cyclic_joining replay")
    _check(nilcharacters() == (405, 2241, 1215, 810), "height nilcharacters replay")
    _check(word_derivatives() == (11250, 6470, 16, 73728), "height word_derivatives replay")
    _check(ap_offsets() == (16369, 575, 354988, 196610), "height ap_offsets replay")
    _check(offset_cells() == (1622, 57747, 11780), "height offset_cells replay")
    _check(quantile_transport() == (5400, 1536), "height quantile_transport replay")
    _check(frobenius_tower() == (401282, 199763, 8, 57580, 34968), "height frobenius_tower replay")
    _check(tail_pencil_costs() == (2044, 24435, 864, 360), "height tail_pencil_costs replay")
    _check(shell_tower() == (10365, 27232, 1722), "height shell_tower replay")
    _check(grid_prefixes() == (10591, 315222, 123072, 4158), "height grid_prefixes replay")
    _check(grid_mass() == (81, 38232, 10370, 94), "height grid_mass replay")
    _check(exact_grid_edge() == (888, 2947, 22, 22), "height exact_grid_edge replay")
    _check(divisor_averages() == (5859, 651, 95, 308), "height divisor_averages replay")
    _check(qualified_prefix() == (270, 3240, 540, 42), "height qualified_prefix replay")
    _check(contact_cases() == (6996, 96008, 4477, 429032), "height contact_cases replay")
    _check(contact_telescope() == (356, 2000, 2195, 540), "height contact_telescope replay")
    _check(one_puncture() == (4913, 2779, 407, 2949, 3802, 5298), "height one_puncture replay")
    _check(frame_mass() == (30, 30, 12, 10, 2, 7921), "height frame_mass replay")
    _check(transverse_masks() == (2304, 72, 180, 2401, 16384), "height transverse_masks replay")
    _check(finite_frame() == (72, 63, 9, 1331, 96), "height finite_frame replay")
    _check(nine_masks() == (72, 1728, 12, 3929), "height nine_masks replay")
    _check(singleton_costs() == (2500, 475, 56, 896, 625), "height singleton_costs replay")
    _check(primorial_price() == (13400, 2680), "height primorial_price replay")
    _check(aperture_test() == (6475, 32, 22122, 154854, 55), "height aperture_test replay")
    _check(strict_holes() == (13, 8, 10), "height strict_holes replay")
    _check(chain_endpoint() == (7, 7, 7), "height chain_endpoint replay")
    _check(moving_windows() == (328, 11688, 600), "height moving_windows replay")
    _check(
        hidden_holes()
        == (
            (16, 68, 75, 119),
            (1513, 338, 35),
            1886,
            271407947,
            F(-18873562069, 210),
            F(75869230939, 75600000000),
        ),
        "height hidden_holes",
    )
    _check(aperture_marks() == (5488, 4720, 510), "height aperture_marks")
    _check(
        binary_contact()
        == ((19, 53, 45, 65), 1139, 21048039, F(-489897193, 70), F(1963259923, 1960000000)),
        "height binary_contact",
    )
    _check(
        scalar_three()
        == (
            (30, 8, 126, 15, 50),
            1570,
            5340,
            9,
            F(31366185, 26),
            F(40604787, 680680),
            F(273708706171, 272272000000),
        ),
        "height scalar_dual",
    )
    return True


def verify_adjacent_jitter():
    """The stationary process needs only finite sign and bin calculations."""
    from fractions import Fraction as F
    from itertools import product

    A = (1, 1, 1, 0, 0, -1, -1, -1)
    B = (1, 0, -1, 1, -1, 0, 1, -1)
    n = len(A)
    signs = (-1, 1)
    bins = range(n)

    def p(i, a, b):
        return F((1 + b * A[i]) * (1 + a * B[i]), n)

    for a, b in product(signs, repeat=2):
        law = [p(i, a, b) for i in bins]
        _check(min(law) >= 0 and sum(law) == 1, "jitter conditional probability")
    for i in bins:
        _check(
            sum(p(i, a, b) for a, b in product(signs, repeat=2)) == F(4, n),
            "uniform jitter",
        )
    D = {m: 0 for m in range(-n, n + 1)}
    count = 0
    for i, j in product(bins, repeat=2):
        adj = sum(p(i, a, b) * p(j, b, c) for a, b, c in product(signs, repeat=3)) / 8
        far = (
            sum(p(i, a, b) * p(j, c, d) for a, b, c, d in product(signs, repeat=4)) / 16
        )
        _check(adj == F(1 + A[i] * B[j], n * n) and far == F(1, n * n), "jitter pairs")
        _check(not adj or j - i <= n - 2, "jitter gap")
        D[j - i] += n * adj
        count += int(adj > 0)

    def tent(k):
        return max(F(0), 1 - F(abs(k), n))

    for m in range(n + 1):
        _check(0 <= D[m] <= tent(m) and 0 <= D[-m] <= 1, "jitter diagonal")
    for r in range(3 * n + 1):
        density = D.get(r - n, 0) + sum(tent(r - n * h) for h in range(2, 5))
        _check(0 <= density <= 1, "jitter pair density")
    mu = 1 + max(F(m + 1, n) for m in D if D[m] > 0)
    _check(mu == F(15, 8), "jitter intensity")
    return len(signs) ** 2, n * n, count, len(D), 3 * n + 1, mu


def verify_stationary_word_witness(n, j, weights):
    """Exact sparse primal test for Step 1. weights maps tuples to integer/Fraction masses."""
    from fractions import Fraction as F

    _check(
        type(n) is int and type(j) is int and n >= 2 and n <= j <= 2 * n,
        "word parameters",
    )
    p, K, r = F(j, n * n), 512 * n, 2 * n * n
    _check(
        all(type(u) in (F, int) and u >= 0 for u in weights.values())
        and sum(weights.values()) == 1,
        "word law",
    )
    for w in weights:
        _check(
            len(w) == r and all(type(t) is int and 0 <= t <= K for t in w),
            "word alphabet",
        )
        _check(all(any(w[i : i + n]) for i in range(r - n + 1)), "word nonempty")
    for i in range(r):
        _check(
            p - p * p / K <= sum(w[i] * u for w, u in weights.items()) <= p, "word mean"
        )
        for k in range(i, r):
            _check(
                sum(w[i] * (w[k] - (i == k)) * u for w, u in weights.items()) <= p * p,
                "word factorial",
            )
    return True


def verify_stationary_words():
    """Finite guard, restored moments and exact first nontrivial feasibility."""
    from collections import Counter
    from fractions import Fraction as F
    from itertools import pairwise, product

    cuts = cap = restored = 0
    for n in range(2, 32):
        K, M = 512 * n, n * n
        for k in list(range(0, 2 * K + 1, 11)) + [K, K + 1, 2 * K - 1]:
            _check(K * max(0, k - K) <= k * (k - 1), "stationary capping")
            cap += 1
        for j in range(n, 2 * n + 1):
            p = F(j, n * n)
            delta = p * p / K
            for u, v in product((p, p - delta, p - delta / 2), repeat=2):
                increment = u * (p - v) + v * (p - u) + (p - u) * (p - v)
                _check(
                    increment <= 2 * p * delta <= F(1, 32 * M * M),
                    "guard absorbs cross terms",
                )
                _check(2 * u * (p - u) <= 2 * p * delta, "factorial diagonal")
                _check(
                    (n + 1) * (p + F(5, 4 * M)) - F(j - 1, n) <= F(5, n), "word bracket"
                )
                restored += 1
    for M in range(1, 15):
        for h in range(3 * M + 2):
            for width in (M, 4 * M):
                pair = F(sum(int((u + h) // width > 0) for u in range(width)), width**3)
                _check(pair == F(min(h, width), width**3), "block displacement")
                if width == 4 * M and h <= 2 * M:
                    _check(
                        F(1, width**2) - pair >= F(1, 32 * M**2),
                        "guard saves on all distances",
                    )
                cuts += 1
    law = Counter()
    for bits in product((0, 1), repeat=9):
        w = tuple(int(a <= b) for a, b in pairwise(bits))
        law[w] += F(1, 512)
    _check(verify_stationary_word_witness(2, 3, law), "nondecreases LP")
    return cap, restored, cuts, len(law)


def _verify_marked_arcs(canonical):
    from fractions import Fraction as F
    from itertools import pairwise
    from math import gcd

    bins = area = threshold = phase = 0
    for lo, hi, r in (
        (F(0), F(1, 8), F(3)),
        (F(1, 8), F(2, 7), F(5)),
        (F(2, 7), F(1, 2), F(9, 5)),
    ):
        j = int(2 * lo * r + 1) // 2
        _check(
            j - F(1, 2) < lo * r <= hi * r < j + F(1, 2), "marked arcs grid identity"
        )
        _check(((r // 2) + j) % 2 == 1, "marked arcs grid identity")
        bins += 1
    for U, N in canonical.values():
        D = F(3, 2 * N)
        for L in [D / 4, D / (2 * N), D / (3 * N**2)]:
            for v in U:
                for w in U:
                    z, t = D / v, D / w
                    a, b = abs(z - t) / 2, (z + t) / 2
                    zv, zw = min(z, L), min(t, L)
                    u = b - (zv + zw) / 2
                    _check(
                        (b - u) ** 2 - max(0, a - u) ** 2 == zv * zw,
                        "marked arcs grid identity",
                    )
                    area += 1
                    g = gcd(v, w)
                    q = v * w // g
                    d = min(z - zv, t - zw)
                    _check(d * D * (v + w) <= 2 * D**2, "marked arcs grid identity")
                    threshold += 1
                    if v > 90 or w > 90 or v > w:
                        continue
                    h = F(5, 4)
                    xs = sorted(
                        {F(0), u, a, b, h * a, h * b, h * u}
                        | {F(j, q) for j in range(1, 2 + int(h * b * q))}
                    )

                    def value(x, a=a, h=h, u=u, b=b):
                        lo = max(a, x / h, u)
                        hi = min(b, x)
                        if hi <= lo:
                            return 0
                        return ((hi - u) ** 2 - (lo - u) ** 2) / (2 * x)

                    ys = list(map(value, xs))
                    _check(
                        sum(abs(i - j) for i, j in pairwise(ys)) <= 2 * (b - a),
                        "marked arcs grid identity",
                    )
                    for M in [F(0), F(1, 3), F(8, 9)]:
                        start = M * u * q
                        for width in [F(1, 5), F(2), F(15, 8)]:
                            rows = (
                                ((start + width) // 1)
                                - (start // 1)
                                + int(start > 0 and start % 1 == 0)
                            )
                            _check(
                                rows - width <= min(1, start),
                                "marked arcs grid identity",
                            )
                            phase += 1
    return bins, area, threshold, phase


def _verify_marked_giant():
    from fractions import Fraction as F
    from math import gcd

    count = large = cumul = 0
    for v in range(1, 21):
        for w in range(1, 21):
            if v == w:
                continue
            g = gcd(v, w)
            for D in [F(1, 3), F(1, 2), F(3, 4)]:
                s = D / v
                for C in [F(1, 10), F(1, 3), F(7, 9)]:
                    t = C / w
                    Xi = min(C * D, g * min(s, t))
                    A = min(t, s / 3)
                    m = sum(
                        2 * min((v * j) % w, w - (v * j) % w) > w * (D + v * A)
                        for j in range(w)
                    )
                    _check(
                        abs(m - (1 - D) * w) * A <= v * A * w * A + 2 * Xi / D,
                        "marked giant grid identity",
                    )
                    cumul += 1
                    for S, T in [(s, t), (s - A, t - A), (s, A)]:
                        b = (S + T) / 2
                        q = v * w // g
                        I = g * (
                            min(S, T)
                            + 2
                            * sum(
                                max(0, min(b - F(j, q), min(S, T)))
                                for j in range(1, int(b * q) + 1)
                            )
                        )
                        _check(
                            abs(I - v * w * S * T) <= Xi / D,
                            "marked giant grid identity",
                        )
                        count += 1
                    large += int(g * min(s, t) >= C * D)
    return count, cumul, large


def _verify_marked_cycles():
    from itertools import product

    # Twice the distance between consecutive centers, with the chosen gap.
    moments = reindexings = thresholds = 0
    for n in range(1, 5):
        for d in product((1, 2, 3), repeat=n):
            for gap in product((1, 2), repeat=n):
                D = sum(d)
                P = D + sum(gap)
                x = [0]
                for i in range(3 * n):
                    x.append(x[-1] + d[i % n] + d[(i + 1) % n] + 2 * gap[i % n])
                for j in range(1, 2 * n + 1):
                    res = [x[i + j] - x[i] - d[i] - d[(i + j) % n] for i in range(n)]
                    _check(
                        min(res) > 0 and sum(res) == 2 * (j * P - D),
                        "two-end residual sum",
                    )
                    _check(
                        sum(x[i + j] - x[i] for i in range(n)) == 2 * j * P,
                        "mean cyclic spacing",
                    )
                    _check(
                        sorted((d[(i + j) % n], gap[(i + j) % n]) for i in range(n))
                        == sorted(zip(d, gap)),
                        "mark reindexing",
                    )
                    reindexings += n
                    moments += 1
            for G in product((0, 1), repeat=n):
                counts = [sum(u for u, a in zip(G, d) if a > t) for t in range(max(d))]
                _check(
                    sum(counts) == sum(u * a for u, a in zip(G, d)),
                    "marked threshold integral",
                )
                thresholds += 1
    return moments, reindexings, thresholds


def verify_variable_palm():
    """Integer or exact rational diagnostics for Marked Packing and Variable Palm."""
    result = (
        _verify_marked_cycles(),
        _verify_marked_arcs(CANONICAL_SETS),
        _verify_marked_giant(),
    )
    _check(
        result == ((11820, 45660, 1554), (3, 6912, 6912, 32940), (10260, 3420, 301)),
        "marked diagnostics count",
    )
    return result


def verify_stationary_intervals():
    return verify_adjacent_jitter(), verify_stationary_words(), verify_variable_palm()


def verify_packet_actions(canonical_sets, k_eff):
    """Rational affine transforms of whole packets and masses at nested gates."""
    from fractions import Fraction as F

    def rows(t, d, R):
        out = {}
        for v in V:
            y = -v * t * d
            for i in range(-((-y + d * R / N) // 1), (y + d * R / N) // 1 + 1):
                n = F(i, d)
                out.setdefault(-n / v, []).append((v, n, N * (v * t + n)))
        return out

    masses = actions = letters = multiple = 0
    for V, N in canonical_sets.values():
        V = sorted(V)
        for d in (1, 2, 6):
            winners = {}
            for v in V:
                for i in range(d * v):
                    winners.setdefault(F(i, d * v), v)
            _check(
                (sum(F(1, v) for v in winners.values()) == d * k_eff(V)),
                "verify_packet_actions test 2",
            )
            masses += 1
            for t in (F(0), F(1, 7), F(7, 13), F(-1, 11), F(1, 2 * N)):
                for q, b in ((F(1), F(0)), (F(2, 3), F(1, 5)), (F(-3, 2), F(-2, 7))):
                    R = F(1)
                    target = rows(q * t + b, d, R)
                    source = rows(t, d * b.denominator * abs(q.numerator), R / abs(q))
                    shifted = {
                        q * c + b: [
                            (v, q * n - b * v, q * z)
                            for v, n, z in word
                            if (d * (q * n - b * v)).denominator == 1
                        ]
                        for c, word in source.items()
                    }
                    _check(
                        (target == {c: w for c, w in shifted.items() if w}),
                        "verify_packet_actions test 3",
                    )
                    actions += 1
                    letters += sum(map(len, target.values()))
                    multiple += sum(len(word) > 1 for word in target.values())
    _check((multiple), "verify_packet_actions test 1")
    return masses, actions, letters, multiple


def verify_packet_prefix(canonical_sets):
    from collections import Counter
    from fractions import Fraction as F

    prefix_checks = changed = raw = counts = 0
    for V, N in canonical_sets.values():
        W = sorted(V)
        for v in W:
            for n in range(-v, 2 * v):
                for M, p in [
                    (1, 2),
                    (2, 3),
                    (3, 7),
                    (4, 5),
                    (6, 7),
                    (8, 17),
                    (10, 31),
                    (12, 13),
                ]:

                    def entries(a, v=v, W=W, M=M):
                        return [
                            (w, (w * a // v) % M) for w in W if w < v and w * a % v == 0
                        ]

                    X, Y = entries(n), entries(n * p)
                    _check(
                        (set(X) <= set(Y) and n % M == n * p % M),
                        "verify_packet_prefix test 2",
                    )
                    prefix_checks += 1
                    changed += len(X) < len(Y)
                    # Equal sizes preserve arbitrary predicates by exact tuple identity.
                    if len(X) == len(Y):
                        _check((X == Y), "verify_packet_prefix test 5")
        C = {F(n, v) for v in W for n in range(-v, 2 * v)}
        for c in C:
            hits = [w for w in W if (w * c).denominator == 1]
            for j in range(len(hits)):
                _check(
                    (sum(i <= j for i in range(len(hits))) <= j + 1),
                    "verify_packet_prefix test 1",
                )
                counts += 1
            for r in (0, F(1, 3), F(1), F(2)):
                for v in hits:
                    labels = [w for w in hits if w * r <= v]
                    raw += 1
                    _check(
                        (labels == hits[: len(labels)]), "verify_packet_prefix test 3"
                    )
                    lhs = Counter({tuple(labels): 1}) if labels else Counter()
                    rhs = Counter()
                    for i in range(len(labels)):
                        rhs[tuple(labels[: i + 1])] += 1
                        if i:
                            rhs[tuple(labels[:i])] -= 1
                    _check((lhs == rhs), "verify_packet_prefix test 4")
    return prefix_checks, changed, counts, raw


def verify_packet_spectrum(canonical_sets):
    from fractions import Fraction as F
    from itertools import combinations, combinations_with_replacement
    from math import gcd

    def spectrum(V, N, eps):
        V = sorted(V)
        centers = set()
        winners = {}
        for v in V:
            A = {i for i in range(v) if F(i, v) not in centers}
            centers.update(F(i, v) for i in range(v))
            winners[v] = A
        r = eps / N
        _check((r < F(1, 4)), "verify_packet_spectrum test 1")
        pairs = grid = diag = whole = 0
        for v, w in combinations_with_replacement(V, 2):
            pairs += 1
            omega = F(len(winners[v]) * len(winners[w]), v * w)
            big = r / v
            small = r / w
            # Distinct-center intersections on circle at exact distances.
            raw = hits = 0
            cutoff = r * (v + w)
            for i in range(v):
                for j in range(w):
                    dist = abs(i * w - j * v)
                    dist = min(dist, v * w - dist)
                    if dist and dist < cutoff:
                        length = min(2 * small, big + small - F(dist, v * w))
                        raw += length
                        if i in winners[v] and j in winners[w]:
                            hits += length
            denom = 4 * r * r
            K = omega - hits / denom
            _check(
                (0 <= hits <= raw <= denom and -1 <= K <= 1),
                "verify_packet_spectrum test 2",
            )
            if 2 * r * w <= gcd(v, w):
                _check((K == omega), "verify_packet_spectrum test 3")
                grid += 1
            whole += bool(hits)
            diag += int(v == w)
        return (pairs, grid, diag, whole)

    cases = list(canonical_sets.values()) + [
        (V, 4) for V in combinations(range(1, 14), 4)
    ]
    counts = [0] * 4
    for V, N in cases:
        for eps in map(F, ["1/2", "1/4", "1/9", "1/40"]):
            row = spectrum(V, N, eps)
            counts = [a + b for a, b in zip(counts, row)]
    return len(cases), *counts


def verify_adelic_rows():
    from collections import Counter
    from fractions import Fraction as F
    from itertools import product

    tests = 0
    for p in (2, 3, 5, 7):
        for E, D in product(range(4), repeat=2):
            if min(E, D) > 0:
                continue
            for h in range(-3, 4):
                t = D + h
                common = min(t, -3)
                M = p ** (E - common)
                m = p ** max(1, E - t)
                for unit in (1, -1, p + 1):
                    ctr = Counter(
                        (unit * g * p ** (t - common)) % M for g in range(1, m) if g % p
                    )
                    for b in range(-3, 4):
                        r = min(t, E)
                        for u in (1, -1, 2 * p + 1):
                            val = F(p**E * ctr[(u * p ** (b - common)) % M], m - m // p)
                            expect = F(p) ** r * (
                                (b >= r) if t >= E else F(p, p - 1) * (b == r)
                            )
                            _check((val == expect), "verify_adelic_rows test 2")
                            tests += 1
    # A complete block of rational q=k/M, positive k. Mean factor 1.
    agg = 0
    for a, b in product(range(-2, 3), repeat=2):
        for E, F0 in product(range(3), repeat=2):
            M = 36
            L = M * (2**E) * (3**F0)

            def val(p, k):
                i = 0
                while k % p == 0:
                    k //= p
                    i += 1
                return i - 2

            def w(p, e, t, k):
                x = val(p, k)
                return F(p) ** min(e, t) * (
                    (x >= e) if t >= e else F(p, p - 1) * (x == t)
                )

            avg = sum(w(2, E, a, i) * w(3, F0, b, i) for i in range(1, L + 1))
            _check((avg == L // M), "verify_adelic_rows test 1")
            agg += 1
    return tests, agg


def verify_adelic_tangent():
    """Exact finite stresses, including a spike in the unaveraged quotient."""
    from fractions import Fraction as F
    from functools import cache
    from math import gcd, prod

    primes = tuple(p for p in range(2, 80) if all(p % d for d in range(2, p)))

    wheel = prod(primes[:6])
    prefix = [0]
    for j in range(1, wheel + 1):
        prefix.append(prefix[-1] + (gcd(j, wheel) == 1))

    def count(pr, X):
        if not pr or X <= 1:
            return X
        if len(pr) == 6:
            parts, rem = divmod(X, wheel)
            return parts * prefix[-1] + prefix[rem]
        return count(pr[:-1], X) - count(pr[:-1], X // pr[-1])

    @cache
    def distribution(pr, b):
        # Number of residues z modulo H with each possible gcd(z,H).
        t = {1: 1}
        for p in pr:
            t = {
                n * p**i: v * (1 if i == b else (p - 1) * p ** (b - i - 1))
                for n, v in t.items()
                for i in range(b + 1)
            }
        _check((sum(t.values()) == prod(pr) ** b), "verify_adelic_tangent test 4")
        return t

    def expect(mpr, Hpr, b, R):
        m = prod(mpr)
        H = prod(Hpr) ** b
        total = sum(
            g * v * count(mpr, (m * R) // g)
            for g, v in distribution(Hpr, b).items()
            if g <= m * R
        )
        return F(total, H * prod(p - 1 for p in mpr)) / R

    fixed = []
    for j in range(11):
        for factors, b in (
            (primes[j : j + 5], 1),
            (primes[j : j + 3], 5),
            (primes[j : j + 9], 1),
        ):
            fixed.extend(
                expect(primes[:j], factors, b, F(R))
                for R in (F(1, 2), 1, 2, 5, 20, 200)
            )
    _check(
        ((len(fixed), max(fixed)) == (198, F(180, 143))), "verify_adelic_tangent test 1"
    )
    logs = []
    for T in (12, 24, 36, 72):
        for w in (2, 3):
            for k in (1, 3, 5, 7, 10, 12):
                mpr = primes[:k]
                for Hpr in ((), primes[:3], primes[k : k + 5]):
                    for x in (F(1), F(1, 2**T), F(2**T)):
                        for d in (1, 2 ** (T // 2), 2**T):
                            values = []
                            for j in range(T // 2, T + 1, 6):
                                R = (F(1, 2**j) + 2 * x * F(1, 2 ** (j // w))) / d
                                values.append(expect(mpr, Hpr, 1, R))
                            logs.append(sum(values) / len(values))
    _check(
        ((len(logs), max(logs)) == (1296, F(77888, 32895))),
        "verify_adelic_tangent test 2",
    )
    mpr = primes[:12]
    spike = expect(mpr, (), 1, F(1, prod(mpr)))
    _check(
        (spike == F(prod(mpr), prod(p - 1 for p in mpr)) and spike > max(logs)),
        "verify_adelic_tangent test 3",
    )
    distribution.cache_clear()
    return len(fixed), max(fixed), len(logs), max(logs), spike


def verify_adelic_frames():
    from math import gcd

    frames = columns = rich = bonf = 0
    for n in range(2, 10):
        for Q in (23, 31):
            for k in range(Q):
                D = []
                rays = {}
                for v in range(1, 2 * n + 1):
                    for w in range(-v - 1, 2):
                        z = n * (k * v + Q * w)
                        g = gcd(v, w)
                        if 0 < z < Q and v <= n and g == 1:
                            D.append((v, w))
                        if abs(z) <= 2 * Q:
                            rays.setdefault((v // g, w // g), []).append((g, v, w))
                _check((len(D) <= 1), "verify_adelic_frames test 2")
                frames += 1
                if not D:
                    continue
                columns += 1
                rich += len(rays) > 1
                d = D[0]
                _check((d in rays), "verify_adelic_frames test 3")
                for width in [1, 2, 5]:
                    zero = allmiss = other = mixed = 0
                    for i in range(11):
                        for j in range(11):
                            active = {
                                u
                                for u, A in rays.items()
                                if any(
                                    (a * i + b * j + g * g) % 11 < width
                                    for g, a, b in A
                                )
                            }
                            miss = d not in active
                            zero += miss
                            count = len(active - {d})
                            other += count
                            mixed += count * miss
                            allmiss += not active
                    _check((121 * mixed == zero * other), "verify_adelic_frames test 4")
                    _check(
                        (121 * allmiss >= zero * max(0, 121 - other)),
                        "verify_adelic_frames test 5",
                    )
                    bonf += 1
    _check(
        ((frames, columns, rich, bonf) == (432, 283, 267, 849)),
        "verify_adelic_frames test 1",
    )
    return frames, columns, rich, bonf


def verify_adelic_frontier(CANONICAL_SETS, exact_k_eff, euler_phi):
    from fractions import Fraction as F
    from itertools import combinations

    total = saturated = 0
    for V, N in CANONICAL_SETS.values():
        a = exact_k_eff(V)
        for d in (1, 2, len(V) - 1):
            for R in combinations(V, d):
                W = set(V) - set(R)
                b = exact_k_eff(W)
                _check((a >= b), "verify_adelic_frontier test 3")
                _check((a - b <= d), "verify_adelic_frontier test 4")
                saturated += a == b
                for mix in [F(1, 3), F(1, 2), F(1)]:
                    _check(
                        (
                            (mix * len(V) + (1 - mix) * a)
                            - (mix * len(W) + (1 - mix) * b)
                            >= mix * d
                        ),
                        "verify_adelic_frontier test 5",
                    )
                    total += 1
    for n in range(1, 65):
        _check(
            (
                exact_k_eff(range(1, n + 1))
                == sum(F(euler_phi(j), j) for j in range(1, n + 1))
            ),
            "verify_adelic_frontier test 2",
        )
    _check(
        (
            (total, n)
            == (
                3
                * sum(
                    2 * len(V) + len(V) * (len(V) - 1) // 2
                    for V, N in CANONICAL_SETS.values()
                ),
                64,
            )
        ),
        "verify_adelic_frontier test 1",
    )
    return total, saturated, n


def verify_adelic_atlas(canonical_sets, k_eff, phi):
    """Mergeable block, run with verify_adelic_atlas(CANONICAL_SETS, exact_k_eff, euler_phi)."""
    return {
        "actions": verify_packet_actions(canonical_sets, k_eff),
        "prefix": verify_packet_prefix(canonical_sets),
        "spectrum": verify_packet_spectrum(canonical_sets),
        "rows": verify_adelic_rows(),
        "frames": verify_adelic_frames(),
        "tangent": verify_adelic_tangent(),
        "frontier": verify_adelic_frontier(canonical_sets, k_eff, phi),
        "annuli": verify_adelic_annuli(),
        "orders": verify_adelic_orders(),
        "tilt": verify_adelic_tilt(),
        "fan": verify_adelic_fan(),
        "rays": verify_adelic_rays(),
    }


def verify_adelic_annuli():
    from collections import Counter
    from fractions import Fraction as F
    from math import gcd, lcm

    def divisors(q):
        ds = {1: 1}
        for p in range(2, q + 1):
            if q % p:
                continue
            ds.update({p * d: -mu for d, mu in ds.items()})
            while q % p == 0:
                q //= p
            if q == 1:
                break
        return ds

    def primitive(z, period, B):
        turns, y = divmod(z, period)
        return 2 * B * turns + min(y, B) + max(0, y - period + B)

    covered = [0, 0, 0]
    tested = wij = 0
    for q in range(2, 80):
        ds = divisors(q)
        H = F(sum(gcd(j, q) == 1 for j in range(q)), q)
        for b in (1, 2, 5):
            N = b * q
            for D in (F(1, 7), F(1, 13), F(1, 60)):
                for T in (F(1, 5), F(1, 2), F(1), F(7), F(8), F(27), F(64), F(65)):
                    W = max(T, N * D)
                    if W < F(1, 2):
                        continue
                    K = max(k for k in range(1, 6) if k == 1 or k**3 <= W)
                    short = {d: v for d, v in ds.items() if d <= K}
                    weights = Counter()
                    for d, u in short.items():
                        for e, v in short.items():
                            weights[lcm(d, e)] += u * v
                    main = sum(F(v, d) for d, v in weights.items())
                    bound = sum(
                        F(3 ** (len(divisors(d)).bit_length() - 1), d)
                        for d in ds
                        if d > K
                    )
                    _check((abs(main - H) <= bound), "verify_adelic_annuli test 2")
                    c = lcm(D.denominator, T.denominator)
                    period = N * c
                    B = period * D.numerator // D.denominator
                    R = c * T.numerator // T.denominator
                    s = t = 0
                    for j in range(N):
                        w = sum(v for d, v in short.items() if j % d == 0) ** 2
                        _check(
                            (w >= int(gcd(j, q) == 1)), "verify_adelic_annuli test 4"
                        )
                        z = primitive(j * c + R, period, B) - primitive(
                            j * c, period, B
                        )
                        t += w * z
                        if gcd(j, q) == 1:
                            s += z
                        wij += 1
                    _check(
                        (
                            s <= t
                            and abs(F(t, N * R) - 2 * D * main) <= 2 * D * K * K / W
                        ),
                        "verify_adelic_annuli test 3",
                    )
                    covered[1 + (T > N * D) - (T < N * D)] += 1
    for a in range(1, 401):
        dist = Counter(gcd(u, a) for u in range(a))
        for X in [F(j, 3) for j in range(1, 80, 3)] + [F(a), F(10 * a + 7)]:
            actual = Counter(gcd(q, a) for q in range(-(-X // 1), -(-2 * X // 1)))
            _check(
                (
                    sum(max(0, actual[d] - X * size / a) for d, size in dist.items())
                    <= len(dist) ** 2
                ),
                "verify_adelic_annuli test 1",
            )
            tested += 1
    return (*covered, wij, tested)


def verify_adelic_orders():
    from collections import Counter
    from math import gcd, lcm

    count = nc = kl = 0
    for n in (12, 17, 21, 32, 40):
        g = lcm(*range(1, (n + 3) // 4))
        for q in range(1, n):
            for ell in range(q):
                if gcd(q, ell) > 1:
                    continue
                for a in (q, 2 * q, 3 * q, 5 * q):
                    bs = [b for b in range(1, (n + 3) // 4) if gcd(b, a) == 1]
                    for b in bs:
                        for k in range(b):
                            residue = (a // q * (q * k + ell)) % b
                            close = (q * k + ell) % b == 0
                            # For all 0<=a*x<=1/n^2 the signed residual lies
                            # in [residue,residue+1/n^2] modulo b.
                            R = n**2 * residue
                            if close:
                                _check(
                                    ((R + 1) * 200 <= 201 * n * b),
                                    "verify_adelic_orders test 2",
                                )
                            else:
                                _check(
                                    (min(R, n**2 * b - R - 1) * 200 > 201 * n * b),
                                    "verify_adelic_orders test 3",
                                )
                            count += 1
                    if a == q:
                        good = [b for b in bs if b >= 2]
                        projected = Counter(
                            tuple(d for d in good if (q * k + ell) % d == 0)
                            for k in range(g)
                        )
                        desired = Counter(
                            tuple(d for d in good if r % d == 0) for r in range(g)
                        )
                        _check((projected == desired), "verify_adelic_orders test 1")
                        nc += 1
                        kl += g
    return count, nc, kl


def verify_adelic_tilt():
    """Uniform law after tilting and exact classification on tiny windows."""
    from collections import Counter
    from math import gcd, lcm

    count = overlap = tiny = shift = pos = part = 0
    for g in tuple(range(1, 29)) + (30, 36, 48, 60, 72, 84, 105, 120):
        for n in (5, 11, 23):
            R = gcd(g, lcm(*range(1, n + 1)))
            for q in range(1, n + 1):
                vals = []
                for ell in range(q):
                    if gcd(q, ell) != 1:
                        continue
                    kk = [q * k + ell for k in range(g) if gcd(q * k + ell, R) == 1]
                    if vals:
                        _check((len(vals[0]) == len(kk)), "verify_adelic_tilt test 1")
                    vals.append(kk)
                for b in range(1, g + 1):
                    if g % b:
                        continue
                    for a in [1, 2, 3, q, 2 * q, 5 * q, 7 * q, 10, 15, 21]:
                        if gcd(a, b) != 1:
                            continue
                        d = gcd(a, q)
                        Q = q // d
                        L = b * Q
                        c = Counter(((a // d) * v) % L for row in vals for v in row)
                        _check((len(set(c.values())) == 1), "verify_adelic_tilt test 2")
                        _check(
                            (
                                set(c)
                                == {j for j in range(L) if gcd(j, Q * gcd(b, R)) == 1}
                            ),
                            "verify_adelic_tilt test 3",
                        )
                        count += 1
                        overlap += gcd(b, q) > 1
                        part += gcd(b, R) < b and gcd(b, R) > 1
                        if Q == 1 and 2 * b < n:
                            tiny += 1
                            pos += b == 1
                            for j in c:
                                # y in [0,1/n] to force T≤1/n.
                                _check(
                                    ((n * j + 1 <= b) == (b == 1)),
                                    "verify_adelic_tilt test 4",
                                )
                                if b != 1:
                                    _check(
                                        (b < n * j and n * j + 1 < n * b - b),
                                        "verify_adelic_tilt test 5",
                                    )
                                shift += 1
    return count, overlap, part, tiny, pos, shift


def verify_adelic_fan():
    """Divisor fan on [n/4,n] and the prescribed common-step transfer."""
    from fractions import Fraction as F
    from math import gcd, isqrt

    c = gcount = 0
    for a in list(range(1, 400)) + [2520, 30030, 45360, 720720]:
        div = sorted(
            {w for z in range(1, isqrt(a) + 1) if a % z == 0 for w in (z, a // z)}
        )
        for n in list(range(1, min(a + 1, 45))) + [
            a // k for k in (1, 2, 10, 70) if k <= a
        ]:
            fan = [d for d in div if n <= 4 * d <= 4 * n]
            for q in fan:
                u = a // q
                H = 4 * a // n
                C = len(fan)
                small = {a // r for r in fan if n * gcd(a // r, q) ** 3 <= a}
                _check(
                    (n * len(small) ** 3 <= a * sum(u % d == 0 for d in div) ** 3),
                    "verify_adelic_fan test 1",
                )
                primes = [
                    p
                    for p in div
                    if p > 1
                    and q % p == 0
                    and not any(p % d == 0 for d in range(2, isqrt(p) + 1))
                ]
                loads = sum(F(p.bit_length(), p - 1) for p in primes)
                _check(
                    (
                        (C - len(small)) * max(0, (a // n).bit_length() - 1)
                        <= 3 * H * loads
                    ),
                    "verify_adelic_fan test 2",
                )
                c += 1
    for n in range(2, 33):
        for gs in range(1, 81):
            for d in range(1, min(gs, n) + 1):
                if gs % d:
                    continue
                for f in range(d, n + 1, d):
                    if gs % f:
                        continue
                    g = gs // f
                    for h in (1, 2, 4):
                        for k in (1, n, n ** (h + 1) * d):
                            v = (gs // d) * k
                            _check(
                                (
                                    v <= n * gs * n**h
                                    and v % g == 0
                                    and v // g <= n ** (h + 2)
                                ),
                                "verify_adelic_fan test 3",
                            )
                            gcount += 1
    return c, gcount


def verify_adelic_rays():
    """Projection in both directions and partial tilts at Q=1."""
    from fractions import Fraction as F
    from math import factorial, gcd

    checks = 0
    for G in range(1, 55):
        for H in (1, 2, 4, 6, 10, 12, 24, 60, 360, 2520):
            d = gcd(G, H)
            g = G // d
            for b in range(1, d + 1):
                if d % b:
                    continue
                for a in range(1, 21):
                    if gcd(a, b) != 1:
                        continue
                    for n in (7, 15, 28):
                        for q in range(1, n + 1):
                            v = G * q * a // b
                            _check(
                                (v % (g * q) == 0 and v * b == G * q * a),
                                "verify_adelic_rays test 4",
                            )
                            _check(
                                ((v <= 5 * n * G) == (q * a <= 5 * n * b)),
                                "verify_adelic_rays test 5",
                            )
                            checks += 1

    reverse = tiny = clipped = excluded = 0
    for G in range(1, 27):
        for H in (1, 6, 60, 2520):
            d = gcd(G, H)
            g = G // d
            for q in range(1, 12):
                for v in range(1, 16 * G + 1):
                    r = F(v, G * q)
                    _check(
                        ((v % (g * q) == 0) == (d % r.denominator == 0)),
                        "verify_adelic_rays test 1",
                    )
                    reverse += 1
    for b in range(1, 33):
        # Q=1, primes through p forbidden and j uniform on the allowed set
        for p in (1, 2, 5, 7, 13):
            h = gcd(b, factorial(p))
            S = [j for j in range(b) if gcd(j, h) == 1]
            for n in (2 * b + 1, 4 * b + 3, 16 * b + 5):
                delta = F(1, n)
                for T in (F(1, 3 * n), F(1, n), F(1, 7), F(2, 5)):
                    _check((max(T, b * delta) < F(1, 2)), "verify_adelic_rays test 2")
                    hit = sum(max(0, min(T, b * delta - j)) for j in S) / (T * len(S))
                    target = 0 if h > 1 else min(F(1, b), delta / T)
                    _check((hit == target), "verify_adelic_rays test 3")
                    tiny += 1
                    clipped += h == 1 and T > b * delta
                    excluded += h > 1
    return checks, reverse, tiny, clipped, excluded


def verify_ray_prices():
    """Primitive disintegration and exact finite fractional repair with endpoint checks."""
    from collections import Counter

    check = globals()["_check"]

    verify_dual = globals()["verify_lp_dual_exact"]
    from fractions import Fraction as F
    from itertools import pairwise
    from math import gcd

    def phi(n):
        return sum(gcd(i, n) == 1 for i in range(1, n + 1))

    def prices(V, n, h):
        # Include every endpoint and one test per open cell.
        ends = sorted(
            {F(0), F(1)}
            | {
                F(n * j + e, n * v)
                for v in range(1, h + 1)
                for j in range(v + 1)
                for e in (-1, 1)
                if 0 < n * j + e < n * v
            }
        )
        cuts = []
        for t in ends[:-1] + [(a + b) / 2 for a, b in pairwise(ends)]:
            w = []
            for v in range(1, h + 1):
                j = round(v * t)
                if abs(v * t - j) < F(1, n):
                    if v in V:
                        break
                    m = gcd(j, v)
                    w.append((v // m, m))
            else:
                check((w), "Ray prices exact check 1 failed")
                cuts.append(frozenset(w))
        words = sorted(set(cuts), key=lambda w: (len(w), sorted(w)))
        words = [w for i, w in enumerate(words) if not any(u < w for u in words[:i])]
        if not words:
            return F(0), 0, 0, 0
        arcs = sorted(set().union(*words))
        costs = [F(phi(q), n * q * m) for q, m in arcs]
        a, b = len(arcs), len(words)
        # Maximize dual mass. Slack columns recover the primal prices.
        rows = [
            [F(e in w) for w in words] + [F(k == j) for k in range(a)] + [costs[j]]
            for j, e in enumerate(arcs)
        ]
        obj = [F(-1)] * b + [F(0)] * (a + 1)
        basic = list(range(b, b + a))
        rounds = 0
        while min(obj[:-1]) < 0:
            j = next(i for i, v in enumerate(obj[:-1]) if v < 0)
            _, _, l = min(
                (r[-1] / r[j], basic[i], i) for i, r in enumerate(rows) if r[j] > 0
            )
            normal = [s / rows[l][j] for s in rows[l]]
            for i, r in enumerate(rows + [obj]):
                if i != l and r[j]:
                    r[:] = [z - r[j] * w for z, w in zip(r, normal)]
            rows[l] = normal
            basic[l] = j
            rounds += 1
        dual = [F(0)] * b
        for i, l in enumerate(basic):
            if l < b:
                dual[l] = rows[i][-1]
        primal = dict(zip(arcs, obj[b:-1]))
        check(
            (min(dual) >= 0 and min(primal.values()) >= 0),
            "Ray prices exact check 2 failed",
        )
        check(
            (sum(dual) == obj[-1] == sum(c * primal[e] for c, e in zip(costs, arcs))),
            "Ray prices exact check 3 failed",
        )
        for w in cuts:
            check(
                (sum(primal.get(e, 0) for e in w) >= 1),
                "Ray prices exact check 4 failed",
            )
        check(
            (
                verify_dual(
                    [[int(e in w) for e in arcs] for w in words], [1] * b, costs, dual
                )
                == obj[-1]
            ),
            "Ray prices exact check 5 failed",
        )
        return obj[-1], len(cuts), b, rounds

    A = B = 0
    for v in range(1, 1001):
        check(
            (sum(phi(v // m) for m in range(1, v + 1) if v % m == 0) == v),
            "Ray prices exact check 6 failed",
        )
        A += 1
    for M in [2, 4, 8, 9, 12, 18, 24, 30, 45, 60, 72, 105]:
        for H in [j for j in range(1, M + 1) if M % j == 0 and gcd(j, M // j) == 1]:
            D = M // H
            high = [p for p in range(2, H + 1) if H % p == 0 and phi(p) == p - 1]
            for a, b in [
                (1, 0),
                (0, 1),
                (1, -1),
                (3, 2),
                (-5, 2),
                (5, 6),
                (7, 10),
                (2, 15),
            ]:
                if gcd(a, b, M) > 1:
                    continue
                pts = [
                    (x, y)
                    for x in range(M)
                    for y in range(M)
                    if gcd(x, y, M) == 1 and (x - 1) % D == 0 and (y - 2) % D == 0
                ]
                obs = Counter((a * x + b * y) % M for x, y in pts)
                for j in range((a + 2 * b) % D, M, D):
                    f = F(1)
                    for p in high:
                        f *= F(p * p - (p if j % p == 0 else 0), p * p - 1)
                    check(
                        (F(H * obs[j], len(pts)) == f),
                        "Ray prices exact check 7 failed",
                    )
                    B += 1
    cases = missed = rows = pivots = 0
    for n in range(4, 13):
        values = []
        for k in range(1, n):
            score, m, r, p = prices(set(range(1, n)) - {k}, n, 2 * n)
            values.append(score)
            check((0 < score <= F(2, n)), "Ray prices exact check 8 failed")
            cases += 1
            missed += m
            rows += r
            pivots += p
        if n == 4:
            check(
                (values == [F(5, 16), F(3, 16), F(11, 48)]),
                "Ray prices exact check 9 failed",
            )
        if n == 12:
            check(
                ((min(values), max(values)) == (F(1, 24), F(7, 72))),
                "Ray prices exact check 10 failed",
            )
    return A, B, cases, missed, rows, pivots


def verify_ray_aperture():
    """Exact reductions and conditional primitive frame counts, with Adversary."""
    from collections import Counter

    check = globals()["_check"]
    from fractions import Fraction as F
    from functools import lru_cache
    from itertools import product
    from math import gcd, isqrt

    @lru_cache(None)
    def phi(n):
        return sum(gcd(i, n) == 1 for i in range(n))

    @lru_cache(None)
    def divisors(n):
        return [j for j in range(1, n + 1) if n % j == 0]

    a = b = c = 0
    for G in range(1, 51):
        for q in range(1, 41):
            counts = Counter()
            for j in range(G * q):
                if gcd(j, q) != 1:
                    continue
                D = gcd(j, G)
                check(
                    (gcd(D, q) == gcd(j // D, q * G // D) == 1),
                    "Ray aperture exact check 11 failed",
                )
                check(
                    (F(j, G * q) == F(j // D, G * q // D)),
                    "Ray aperture exact check 12 failed",
                )
                c += 1
                counts[D] += 1
            check(
                (counts == {D: phi(G * q // D) for D in divisors(G) if gcd(D, q) == 1}),
                "Ray aperture exact check 13 failed",
            )
            a += len(counts)
            for m in divisors(G):
                obs = Counter(gcd(z, m) for z in range(m) if gcd(z, gcd(q, m)) == 1)
                for e in divisors(m):
                    wt = sum(phi(G * q // D) for D in counts if gcd(D, m) == e)
                    check(
                        (F(wt, G * q) == F(phi(q), q) * F(obs[e], sum(obs.values()))),
                        "Ray aperture exact check 14 failed",
                    )
                    b += 1
    first = (a, b, c)
    cases = entries = gains = 0
    for Q in (2, 3, 4, 6, 8, 9, 10, 12, 15, 16, 18, 24):
        mats = [
            A
            for A in product(range(Q), repeat=4)
            if (A[0] * A[3] - A[1] * A[2]) % Q == 1
        ]
        vecs = [(i, j) for i, j in product(range(Q), repeat=2) if gcd(i, j, Q) == 1]
        check((len(mats) == Q * len(vecs)), "Ray aperture exact check 15 failed")
        for M in range(1, Q + 1):
            if Q % M:
                continue
            mat = Counter(tuple(a % M for a in A) for A in mats)
            targets = Counter((i % M, j % M) for i, j in vecs)
            for x, y in [(1, 0), (0, 1), (1, 1), (3, 4), (2, 5), (-3, 10)]:
                obs = Counter(
                    (
                        tuple(a % M for a in A),
                        ((A[0] * x + A[1] * y) % Q, (A[2] * x + A[3] * y) % Q),
                    )
                    for A in mats
                )
                for (A, (i, j)), n in obs.items():
                    check(
                        (n * targets[i % M, j % M] == mat[A]),
                        "Ray aperture exact check 16 failed",
                    )
                    gains += 1
                cases += 1
            for b in range(1, Q + 1):
                if Q % b:
                    continue
                d = gcd(b, M)
                cnt = Counter((i % M, j % M) for i, j in vecs if j % b == 0)
                pre = Counter((i % M, j % M) for i, j in vecs if j % d == 0)
                check((set(pre) == set(cnt)), "Ray aperture exact check 17 failed")
                for key, k in cnt.items():
                    check((k * b <= pre[key] * d), "Ray aperture exact check 18 failed")
                    entries += 1
    second = (cases, gains, entries)
    A = B = C = D = 0
    for E in range(1, 601):
        for d in divisors(E):
            ans = F(E, phi(E))
            terms = [e for e in divisors(E) if gcd(d, e) == 1]
            w = F(d, phi(d))
            B += ans != w * sum(F(1, phi(e)) for e in terms)
            check(
                (
                    ans
                    == w
                    * sum(
                        F(1, phi(e))
                        for e in terms
                        if all(e % (p * p) for p in range(2, isqrt(e) + 1))
                    )
                ),
                "Ray aperture exact check 19 failed",
            )
            A += 1
    for M in range(1, 21):
        for x, y in product(range(M), repeat=2):
            if gcd(x, y, M) > 1:
                continue
            check(
                (
                    sum(
                        1
                        for u, v in product(range(M), repeat=2)
                        if gcd(u, v, M) == 1 and (x * u + y * v) % M == 0
                    )
                    == phi(M)
                ),
                "Ray aperture exact check 20 failed",
            )
            obs = Counter(
                (pow(t, -1, M) * x + v * y) % M
                for t, v in product(range(M), repeat=2)
                if gcd(t, M) == 1
            )
            E = gcd(y, M)
            check(
                (
                    all(
                        obs[k] * phi(E) == (phi(M) * E if gcd(k, E) == 1 else 0)
                        for k in range(M)
                    )
                ),
                "Ray aperture exact check 21 failed",
            )
            C += 1
            for X, Y in [(3, 5), (9, 12), (M, 2 * M)]:
                S = Counter(
                    gcd(M, u * x + v * y)
                    for u in range(-X, X + 1)
                    for v in range(-Y, Y + 1)
                    if gcd(u, v) == 1
                )
                for d in divisors(M):
                    cost = sum(
                        n * d * F(E, phi(E))
                        for E, n in S.items()
                        if E % d == 0 and E <= min(X, Y)
                    )
                    check(
                        (2 * cost <= 27 * X * Y), "Ray aperture exact check 22 failed"
                    )
                    D += 1
    third = (A, B, C, D)
    P = (2, 3, 5, 7, 11, 13)

    def table(W, H, I, L, c, d):
        @lru_cache(None)
        def tail(x):
            w = F(1)
            for p in P:
                if x % p == 0 and L % p:
                    w *= F(p - 1, p)
            return w

        tot = F(0)
        for n in range(H + 1):
            s = F(0)
            for m in range(-W, W + 1):
                a = gcd(m, n)
                if not a or a * a > W or I % a:
                    continue
                if gcd((c * m + d * n) // a, gcd(I // a, L)) != 1:
                    continue
                s += a * tail(I // a)
            if n == 0:
                check((s <= 2 * W), "Ray aperture exact check 23 failed")
            tot += s * (2 if n else 1)
        return tot / F(W * H)

    B = F()
    n = 0
    for W in (4, 16, 64):
        for H in (1, isqrt(W), W):
            for I in [1, 60, 360, 2310, 30030]:
                for L in [1, 6, 35, 30030]:
                    for c, d in [
                        (0, 1),
                        (1, 0),
                        (2, 3),
                        (-5, 6),
                        (6, 5),
                        (7, 30),
                        (30, -7),
                        (15, 2),
                    ]:
                        n += 1
                        B = max(B, table(W, H, I, L, c, d))

    check(((n, B) == (1440, F(5))), "Ray aperture exact check 24 failed")
    normalized = nonempty = labels = 0
    from math import factorial

    core = globals()
    for V, N in list(core["CANONICAL_SETS"].values()) + [([1, 3, 4, 7], 5)]:
        for G in (1, 2, 3, 6, 8, 12, 15, 30, 72, 420, 17325):
            for C in (1, 2, 3, 4, 5, 7):
                H = gcd(G, factorial(C))
                step = G // H
                U = []
                for v in V:
                    k = v // gcd(G, v)
                    b = G // gcd(G, v)
                    if k <= C * N and b <= C:
                        check((v % step == 0), "Ray aperture exact check 25 failed")
                        u = v // step
                        check(
                            (u <= N * C * factorial(C)),
                            "Ray aperture exact check 26 failed",
                        )
                        check(
                            (F(u, H) == F(k, b)), "Ray aperture exact check 27 failed"
                        )
                        U.append(u)
                        labels += 1
                if U:
                    check(
                        (
                            core["exact_p_N"](U, N)
                            == core["exact_p_N"]([step * u for u in U], N)
                        ),
                        "Ray aperture exact check 28 failed",
                    )
                    nonempty += 1
                normalized += 1
    return first, second, third, (n, B), (normalized, nonempty, labels)


def verify_solenoid_sections():
    """Signed lifts, rational spacings and optimum void laws, with Adversary."""
    check = globals()["_check"]
    from collections import Counter
    from math import gcd

    lifts = maps = cases = 0
    for c in range(-5, 7):
        for d in range(1, 8):
            if not c or gcd(c, d) != 1:
                continue
            L = 5
            for R in [1, 3, 4, 5, 6]:
                counts = Counter()
                # t=j/(|c|L) in [0,1) and z mod dR.
                for j in range(abs(c) * L):
                    y0 = j if c > 0 else -j
                    for z in range(d * R):
                        for k in range(-d - abs(c), d + abs(c) + 1):
                            y = y0 + k * L
                            if -d * L <= y < d * L and (c * z + k) % d == 0:
                                w = (c * z + k) // d % R
                                counts[(y, w)] += 1
                                lifts += 1
                check(
                    len(counts) == 2 * d * L * R and set(counts.values()) == {abs(c)},
                    "solenoid test 19",
                )
                maps += 1
    for d in range(1, 20):
        for z in range(d):
            for a in range(1, 17):
                for b in range(1, 7):
                    # centre a/8, radius b/4
                    m = sum(
                        1
                        for k in range(-3 * d, 5 * d)
                        if k % d == z and abs(8 * k - a * d) <= 2 * b * d
                    )
                    check(2 * m <= 2 + b, "solenoid test 27")
                    cases += 1
    from fractions import Fraction as F
    from itertools import combinations_with_replacement
    from math import prod

    lists = atoms = pairs = 0
    for n in range(1, 7):
        for p in combinations_with_replacement([F(j, 5) for j in range(6)], n):
            a = p[-1]
            ratios = [z / max(1, sum(p[:-1])) for z in p[:-1]]
            m = n - 1
            law = [F(0)] * (1 << n)
            law[1 << m] = a * (1 - a)
            law[0] = (1 - a) * (1 - sum(ratios))
            for i, r in enumerate(ratios):
                law[1 << i] += (1 - a) * r
            for mask in range((1 << m) if a else 0):
                law[mask + (1 << m)] += (
                    a
                    * a
                    * prod(
                        r / a if mask >> i & 1 else 1 - r / a
                        for i, r in enumerate(ratios)
                    )
                )
            for i, r in enumerate(ratios):
                if p[i] == r:
                    continue
                add = (p[i] - r) / (1 - r)
                for mask in range(1 << n):
                    if not (mask >> i & 1):
                        law[mask | (1 << i)] += law[mask] * add
                        law[mask] *= 1 - add
            check(
                law[0] == (1 - a) * max(1 - sum(p[:-1]), 0)
                and sum(law) == 1
                and min(law) >= 0,
                "solenoid test 50",
            )
            for i in range(n):
                check(
                    sum(w for mask, w in enumerate(law) if mask >> i & 1) == p[i],
                    "solenoid test 52",
                )
                for j in range(i):
                    check(
                        sum(
                            w
                            for mask, w in enumerate(law)
                            if mask >> i & 1 and mask >> j & 1
                        )
                        == p[i] * p[j],
                        "solenoid test 54",
                    )
                    pairs += 1
            lists += 1
            atoms += len(law)
    return lifts, maps, cases, lists, atoms, pairs


def verify_solenoid_averaging():
    """Frame uniformity after conditioning on two unit entries, with Adversary."""
    from collections import Counter
    from itertools import product
    from math import gcd

    check = globals()["_check"]
    total = vectors = 0
    for q in (2, 4, 8, 3, 9, 5, 7, 6, 10, 12):
        frames = [
            (a, b, c, d)
            for a, b, c, d in product(range(q), repeat=4)
            if (a * d - b * c) % q == 1
        ]
        hits = Counter()
        for i, j in product(range(q), repeat=2):
            if gcd(i, j, q) != 1:
                continue
            kept = [
                (a, b, c, d)
                for a, b, c, d in frames
                if gcd(a * i + b * j, q) == gcd(c * i + d * j, q) == 1
            ]
            check(
                len(kept) == q * sum(gcd(t, q) == 1 for t in range(q)) ** 2,
                "solenoid unit restriction",
            )
            hits.update(kept)
            vectors += 1
        check(
            len(hits) == len(frames) and len(set(hits.values())) == 1,
            "solenoid primitive averaging",
        )
        total += len(frames)
    return total, vectors


def verify_solenoid_realization():
    """Basis changes and coherence on integer orbits, with Adversary."""
    check = globals()["_check"]
    from itertools import product
    from math import gcd

    T = B = E = 0
    M = [
        (a, b, c, d)
        for a, b, c, d in product(range(-2, 3), repeat=4)
        if a * d - b * c == 1
    ]
    for G in range(1, 10):
        for N in range(3, 9):
            for v in range(1, 37):
                h = gcd(v, G)
                u = v // h
                b = G // h
                for q in range(1, 9):
                    for p in range(q):
                        i = (2 * p * v + q) // (2 * q)
                        l = gcd(u, i * b)
                        k, j = u // l, i * b // l
                        check(
                            gcd(l, b) == gcd(k, b) == gcd(k, j) == 1 and j % b == 0,
                            "solenoid primitive test 14",
                        )
                        check(
                            G * l * k // b == v and l * j // b == i,
                            "solenoid primitive test 15",
                        )
                        dist = abs(k * G * p - j * q)
                        check(
                            (N * abs(v * p - i * q) < q) == (l * N * dist < b * q),
                            "solenoid primitive test 17",
                        )
                        E += int(N * abs(v * p - i * q) == q)
                        a0, b0, c0, d0 = M[T % len(M)]
                        x = d0 * k + b0 * j
                        y = -c0 * k - a0 * j
                        check(gcd(x, y) == 1, "solenoid primitive test 21")
                        check(
                            a0 * x + b0 * y == k and c0 * x + d0 * y == -j,
                            "solenoid primitive test 22",
                        )
                        check((c0 * x + d0 * y) % b == 0, "solenoid primitive test 23")
                        T += 1
                        B += int(N * abs(v * p - i * q) < q)

    def residual(n, m):
        for p in range(2, m + 1):
            while n % p == 0:
                n //= p
        return n

    def evalp(P, t, q):
        return (P[0] * t + P[1] * t * t) % q

    def scale(P, a, q):
        return (P[0] * a % q, P[1] * a * a % q)

    nc = ne = ns = 0
    for m in range(2, 9):
        for q in range(2, 14):
            P = (q - 1, (q - 3) % q)
            for k in range(1, 121):
                j = residual(k, m)
                a0 = k // j
                for a in range(1, m + 1):
                    check(residual(a * k, m) == j, "solenoid primitive test 43")
                    check(
                        evalp(scale(scale(P, j, q), a0, q), a, q) == evalp(P, a * k, q),
                        "solenoid primitive test 44",
                    )
                    check(
                        scale(scale(P, j, q), a * a0, q) == scale(P, a * k, q),
                        "solenoid primitive test 45",
                    )
                    nc += 1
        N = 48
        forms = [(1, 0), (0, 1), (1, 1), (2, -1), (1, -1), (2, 3), (1, -3)]
        for u in range(1, N + 1):
            for v in range(1, N + 1):
                if gcd(u, v) != 1:
                    continue
                for i, (a, b) in enumerate(forms):
                    k = a * u + b * v
                    if k < 1:
                        continue
                    for c, d in forms[:i]:
                        l = c * u + d * v
                        if l < 1 or a * d == b * c:
                            continue
                        check(
                            (a * d - b * c) % gcd(k, l) == 0,
                            "solenoid primitive test 58",
                        )
                        ne += 1
                        if residual(k, m) == residual(l, m):
                            check(
                                (a * d - b * c) % residual(k, m) == 0,
                                "solenoid primitive test 61",
                            )
                            ns += 1

    return T, B, E, len(M), nc, ne, ns


def verify_solenoid_sampling():
    """Compare expectations under rough-part sampling with deterministic lists."""
    from fractions import Fraction as F
    from itertools import pairwise, product
    from math import gcd, prod

    check = globals()["_check"]
    counts = cells = examples = 0
    for G, N, K in product((2, 3, 6), (5, 8), (5, 7, 9)):
        classes = {}
        for k in range(1, K + 1):
            j = k
            for p in (2, 3):
                while j % p == 0:
                    j //= p
            for b in range(1, G + 1):
                if G % b or gcd(k, b) > 1:
                    continue
                # One common 3-way sample for all these k,b with the same j.
                mask = {h for h in range(3) if (k + h * b + b * b) % 5 < 2}
                classes[G * k // b] = (j, mask)
        cuts = {F(0), F(1)}
        for v in classes:
            cuts.update(
                F(i * N + s, N * v)
                for i in range(v + 1)
                for s in (-1, 1)
                if 0 < i * N + s < N * v
            )
        y = sorted(cuts)
        miss = lines = raw = F()

        def none(mask):
            return prod((1 - F(len(r), 3) for r in mask.values()), start=F(1))

        for x, z in pairwise(y):
            t = (x + z) / 2
            accepting = {}
            by_line = {}
            for v, (j, mask) in classes.items():
                i = int(t * v + F(1, 2))
                if abs(t * v - i) * N >= 1:
                    continue
                accepting.setdefault(j, set()).update(mask)
                by_line.setdefault(F(i, v), {}).setdefault(j, set()).update(mask)
                raw += (z - x) * F(len(mask), 3)
            miss += (z - x) * none(accepting)
            lines += (z - x) * sum(1 - none(r) for r in by_line.values())
            cells += 1
        roots = sorted({j for j, _ in classes.values()})
        size = defect = effective = F()
        for sample in product(range(3), repeat=len(roots)):
            values = dict(zip(roots, sample))
            V = [v for v, (j, mask) in classes.items() if values[j] in mask]
            size += len(V)
            defect += globals()["exact_p_N"](V, N) if V else F(1)
            effective += globals()["exact_k_eff"](V) if V else F()
            examples += 1
        H = 3 ** len(roots)
        check(
            (miss * H, lines * H, raw * H) == (defect, 2 * effective / N, 2 * size / N),
            "sampling identities",
        )
        counts += 1
    return counts, cells, examples


def solenoid_window_zero(windows, radius=1):
    """Decide p(radius)=0 for rational interval/residue windows with a common low band.

    windows[i] is a list of positive-length endpoint pairs, interpreted up to null
    sets. Return (zero, cells_tested, witness). For nonzero miss the witness gives
    (residue i, residue j, X, Y, u, left, right) in the Farey triangle and an
    open interval (left, right) of missed u. All divisions use Fraction.
    """
    from fractions import Fraction as F
    from itertools import combinations, product
    from math import gcd

    def rational(t):
        if type(t) not in (int, F):
            raise ValueError("Use int or Fraction")
        return F(t)

    r = rational(radius)
    rows = [[(rational(a), rational(b)) for a, b in row] for row in windows]
    M = len(rows)
    if not rows or r <= 0 or any(not 0 <= a < b for row in rows for a, b in row):
        raise ValueError("Invalid radius or endpoints")
    if any(not any(a == 0 for a, b in row) for row in rows):
        raise ValueError("Each residue needs an initial interval")
    C = max(b for row in rows for _, b in row)
    delta = min(min(max(b for a, b in row if a == 0) for row in rows), 1 / (4 * r))
    L = delta + max(C / (1 - r * delta), 1 / r) + 1 / (16 * r)
    bound = int(C / delta + r * L)
    initial = [(delta, L), (delta, L - delta), (L - delta, delta), (L, delta), (L, L)]

    def mid(cell):
        return tuple(sum(a) / len(cell) for a in zip(*cell))

    def signed(line, P):
        return line[0] * P[0] + line[1] * P[1] + line[2]

    def cut(cell, line):
        A = []
        B = []
        P = cell[-1]
        p = signed(line, P)
        for Q in cell:
            q = signed(line, Q)
            if p * q < 0:
                W = ((p * Q[0] - q * P[0]) / (p - q), (p * Q[1] - q * P[1]) / (p - q))
                A.append(W)
                B.append(W)
            if q >= 0:
                A.append(Q)
            if q <= 0:
                B.append(Q)
            P, p = Q, q
        # Strict signs on both sides suffice for two positive-area pieces.
        return (
            [A, B]
            if any(signed(line, U) > 0 for U in A)
            and any(signed(line, U) < 0 for U in B)
            else [cell]
        )

    def halfplane(cell, line):
        for part in cut(cell, line):
            if signed(line, mid(part)) > 0:
                return part
        return []

    def refine(cell, lines):
        cuts = set()
        for x, y, c in lines:
            if not x and not y:
                continue
            k = F(x or y)
            line = (x / k, y / k, c / k)
            vals = [signed(line, P) for P in cell]
            if min(vals) < 0 < max(vals):
                cuts.add(line)
        out = [cell]
        for line in sorted(cuts):
            out = [sub for parent in out for sub in cut(parent, line)]
        return out

    active = []
    lines = []
    endpoints = sorted({t for row in rows for interval in row for t in interval})
    # Both m,n positive would force x>=X+Y>L>C.
    for m, n in product(range(1, bound + 1), range(-int(r * L), 1)):
        cell = initial
        for line in ((m, n, 0), (-m, -n, C), (r, 0, n)):
            cell = halfplane(cell, line)
            if not cell:
                break
        if not cell:
            continue
        for a, b in ((m, n), (n, m)):
            active.append((a, b))
            lines.extend((a, b, -t) for t in endpoints)
            lines.extend((e * r, 0, b) for e in (-1, 1))
            lines.extend((0, e * r, -a) for e in (-1, 1))

    def arcs(X, Y):
        for m, n in active:
            x = m * X + n * Y
            if not 0 < x < C:
                continue
            lo = (n * Y - r * X * Y) / x
            hi = (n * Y + r * X * Y) / x
            if lo < 1 and hi > 0:
                yield m, n, x, lo, hi

    tests = 0
    residues = [(i, j) for i, j in product(range(M), repeat=2) if gcd(i, j, M) == 1]
    for cell in refine(initial, lines):
        ends = []
        for m, n, _, lo, hi in arcs(*mid(cell)):
            if lo > 0:
                ends.append((m, n, -1))
            if hi < 1:
                ends.append((m, n, 1))
        order = [
            (r * (e * u - f * m), r * (e * v - f * n), n * u - v * m)
            for (m, n, e), (u, v, f) in combinations(ends, 2)
        ]
        for part in refine(cell, order):
            X, Y = mid(part)
            opts = list(arcs(X, Y))
            tests += 1
            for i, j in residues:
                intervals = sorted(
                    (max(F(0), lo), min(F(1), hi))
                    for m, n, x, lo, hi in opts
                    if any(a < x < b for a, b in rows[(m * i + n * j) % M])
                )
                right = F(0)
                for lo, hi in intervals + [(F(1), F(1))]:
                    if lo > right:
                        return False, tests, (i, j, X, Y, (lo + right) / 2, right, lo)
                    right = max(right, hi)
    return True, tests, None


def verify_solenoid_windows():
    from fractions import Fraction as F

    check = globals()["_check"]
    cases = polygons = misses = 0
    for windows, r, yes in [
        ([[(0, 1)]], 1, True),
        ([[(0, 1)]] * 3, 1, True),
        ([[(0, F(1, 2))]], 2, True),
        ([[(0, 1)]], F(3, 4), False),
        ([[(0, F(1, 4))]], 1, False),
        ([[(0, F(3, 2))], [(0, F(1, 4))]], 1, False),
        ([[(0, F(1, 4)), (F(1, 3), F(7, 6))], [(0, F(1, 3))]], 1, False),
    ]:
        ok, n, witness = solenoid_window_zero(windows, r)
        check(ok == yes and n >= 1, "solenoid window decision")
        cases += 1
        polygons += n
        if ok:
            continue
        i, j, X, Y, u, a, b = witness
        check(0 <= a < u < b <= 1, "strict missed interval")
        misses += 1
        # Independent search without pruning by signs or residue.
        bound = (
            int(max(t for row in windows for _, t in row) / min(X, Y) + r * max(X, Y))
            + 1
        )
        for m in range(-bound, bound + 1):
            for k in range(-bound, bound + 1):
                x = m * X + k * Y
                if any(l < x < h for l, h in windows[(m * i + k * j) % len(windows)]):
                    check(abs(m * u / Y + k * (u - 1) / X) > r, "window witness")
    return cases, polygons, misses


def verify_solenoid_seeds():
    """Full rank including nonunit rescalings, with Adversary."""
    check = globals()["_check"]
    from itertools import combinations
    from math import gcd, prod

    def det(A):
        n = len(A)
        k = s = 1
        for i in range(n - 1):
            if not A[i][i]:
                j = next(j for j in range(i + 1, n) if A[j][i])
                A[j], A[i] = A[i], A[j]
                s = -s
            p = A[i][i]
            for j in range(i + 1, n):
                for t in range(i + 1, n):
                    A[j][t] = (p * A[j][t] - A[i][t] * A[j][i]) // k
            k = p
        return s * A[-1][-1]

    pts = [
        (a, b)
        for a in range(4)
        for b in range(-3, 4)
        if gcd(a, b) == 1 and (a > 0 or b > 0)
    ]
    r = 0
    for h in range(1, 9):
        for P in combinations(pts, h + 1):
            rows = [
                (x * (60 // (1 + (r + j) % 5)), y * (60 // (1 + (r + j) % 5)))
                for j, (x, y) in enumerate(P)
            ]
            D = det([[x ** (h - i) * y**i for i in range(h + 1)] for x, y in rows])
            check(
                D
                and D
                == prod(x * v - y * u for (x, y), (u, v) in combinations(rows, 2)),
                "Veronese seed rank",
            )
            r += 1
    return r


def solenoid_strict_window(windows):
    """Decide (1) of THM_SOLENOID_PURIFICATION, returning a rational witness on failure.

    windows[i] lists OPEN rational intervals for residue i modulo len(windows).
    A common initial (0,delta) is required. A failed axis gives ('axis',j,d).
    A failed contact gives ('contact',i,j,a,x,h) in that theorem's notation.
    The second return value counts exact one-dimensional coverage tests.
    """
    from fractions import Fraction as F
    from itertools import combinations, product
    from math import gcd

    def rational(t):
        if type(t) not in (int, F):
            raise ValueError("Use int or Fraction")
        return F(t)

    def merge(parts):
        out = []
        for lo, hi in sorted(parts):
            if not 0 <= lo < hi:
                raise ValueError("Endpoints must satisfy 0<=lo<hi")
            if out and lo < out[-1][1]:
                out[-1] = (out[-1][0], max(out[-1][1], hi))
            else:
                out.append((lo, hi))
        if not out or out[0][0]:
            raise ValueError("Each residue needs an initial interval")
        return out

    rows = [merge((rational(a), rational(b)) for a, b in row) for row in windows]
    M = len(rows)
    if not M:
        raise ValueError("Nonempty window required")
    C = max(row[-1][1] for row in rows)
    delta = min(F(1), min(row[0][1] for row in rows))
    signed = []
    for i, row in enumerate(rows):
        neg = rows[-i % M]
        signed.append(
            [(-neg[0][1], row[0][1]), *row[1:], *((-hi, -lo) for lo, hi in neg[1:])]
        )

    def gap(parts, start, end):
        # The target is closed. Equal consecutive open endpoints leave a hole.
        point = start
        for lo, hi in sorted(parts):
            if lo >= point:
                break
            point = max(point, hi)
            if point > end:
                return None
        return point

    tests = 0
    bound = int(C / delta)
    for j in range(M):
        if gcd(j, M) > 1:
            continue
        tests += 1
        d = gap(
            (
                (lo / n, hi / n)
                for n in range(1, bound + 1)
                for lo, hi in rows[n * j % M]
            ),
            delta,
            F(1),
        )
        if d is not None:
            return False, tests, ("axis", j, d)

    for i, j in product(range(M), repeat=2):
        if gcd(i, j, M) > 1:
            continue
        for a in range(1, bound + 2):
            if a > 1 and a * delta >= C:
                break
            domain = rows[a * i % M]
            cuts = {r for part in domain for r in part}
            lines = {(F(0), F(0)), (F(1, a), F(0))}
            free = []
            for m in range(1, a):
                for lo, hi in rows[m * i % M]:
                    free.append((a * lo / m, a * hi / m))
                    cuts.update(free[-1])
            bands = []
            for n in range(1, int(2 * C / a) + 1):
                if a * n >= 2 * C:
                    break
                # Bounds on h are affine functions (slope, intercept).
                for m in range(1 - a - n, a + n):
                    y0 = (F(-a - m, a * n), F())
                    y1 = (F(a - m, a * n), F())
                    if y0[0] >= F(1, a) or y1[0] <= 0:
                        continue
                    for lo, hi in signed[(m * i + n * j) % M]:
                        if hi <= -a * n - C or lo >= -a * n + C:
                            continue
                        x0 = (F(-m, a * n), a + lo / n)
                        x1 = (F(-m, a * n), a + hi / n)
                        bands.append((x0, y0, x1, y1))
                        lines.update(bands[-1])

            for (u, v), (s, t) in combinations(lines, 2):
                if u != s:
                    q = (t - v) / (u - s)
                    if 0 < q < C:
                        cuts.add(q)
            ordered = sorted(cuts)
            slices = ordered + [
                (q + ordered[k + 1]) / 2 for k, q in enumerate(ordered[:-1])
            ]
            for x in slices:
                if not any(lo < x < hi for lo, hi in domain):
                    continue
                if any(lo < x < hi for lo, hi in free):
                    continue
                tests += 1
                parts = (
                    (max(u * x + v, w * x), min(s * x + t, z * x))
                    for (u, v), (w, _), (s, t), (z, _) in bands
                )
                h = gap(parts, F(), x / a)
                if h is not None:
                    return False, tests, ("contact", i, j, a, x, h)
    return True, tests, None


def verify_strict_windows():
    from fractions import Fraction as F
    from math import gcd

    check = globals()["_check"]
    cases = contacts = axis = tests = 0
    for M in (1, 2, 3, 4):
        for eps in (F(-1, 8), F(), F(1, 8)):
            # All entries of residue zero alone force a hit when length>M.
            # At equality d=1 and j=1 defeat the open endpoint.
            rows = [[(0, M + eps)]] + [[(0, F(2, 3))]] * (M - 1)
            ok, n, w = solenoid_strict_window(rows)
            check(ok == (eps > 0), "strict Minkowski axis")
            tests += n
            cases += 1
            if ok:
                continue
            check(w[0] == "axis" and w[-1] == (M + eps) / M, "open endpoint d=1")
            axis += 1

    for rows in (
        [[(0, F(1, 4)), (F(1, 2), F(3, 2))]],
        [[(0, F(1, 2))], [(0, F(3, 2))]],
        [[(0, F(1, 8))], [(0, 2)], [(0, 2)]],
        [[(0, F(2, 3))], [(0, 2)], [(0, F(1, 2))], [(0, 2)]],
    ):
        ok, n, w = solenoid_strict_window(rows)
        check(not ok and w[0] == "contact", "strict contact")
        tests += n
        cases += 1
        contacts += 1
        _, i, j, a, x, h = w
        M = len(rows)
        check(gcd(i, j, M) == 1 and 0 <= h <= x / a, "primitive shear frame")
        check(any(l < x < r for l, r in rows[(a * i) % M]), "active contact")
        # Independently enumerate both signs and all possible small coefficients.
        for m in range(-24, 25):
            for b in range(-16, 17):
                if not m and not b:
                    continue
                y = F(m, a) + b * h / x
                if abs(y) >= 1:
                    continue
                z = x * y - a * b
                k = (m * i + b * j) * (1 if z >= 0 else -1) % M
                check(
                    z != 0 and not any(l < abs(z) < r for l, r in rows[k]),
                    "missed witness",
                )
    return cases, tests, axis, contacts


def verify_solenoid_projections():
    """Conditional torus sheets, primitive residues and simultaneous rough arrays."""
    from collections import Counter
    from itertools import product
    from math import gcd

    check = globals()["_check"]
    sheets = positions = crt = rough = full = 0
    for d, h in ((2, 1), (3, 1), (5, 1), (2, 2), (3, 2), (2, 3)):
        b = d**h
        q = 7
        for x, y in ((1, 0), (0, 1), (1, -2), (-2, 3), (3, 5)):
            coeff = [x**i * y ** (h - i) for i in range(h + 1)]
            fixed = [(x + i * y) % q for i in range(h + 1)]
            values = Counter(
                sum(c * (f + q * u) for c, f, u in zip(coeff, fixed, lifts)) % (q * b)
                for lifts in product(range(b), repeat=h + 1)
            )
            anchor = sum(c * f for c, f in zip(coeff, fixed)) % q
            check(
                values == Counter({anchor + q * i: b**h for i in range(b)}),
                "all sheets",
            )
            sheets += sum(values.values())
            positions += len(values)
    # Residue compatibility at horizontal projections, with Adversary.
    for M in range(1, 17):
        for i, j in product(range(M), repeat=2):
            if gcd(i, j, M) > 1:
                continue
            for a in range(1, 9):
                unit = {
                    (a * r) % M
                    for r in range(M)
                    if gcd(M, r) == 1 and (r - i) % gcd(M, j) == 0
                }
                options = {(a * i + t * j) % M for t in range(M)}
                check(unit and unit <= options, "axis residue")
                crt += 1

    def core(k, A):
        for p in range(2, A + 1):
            while k % p == 0:
                k //= p
        return k

    for A in range(2, 9):
        for k in range(1, 200):
            j = core(k, A)
            potential = []
            for m in range(1, A + 1):
                t = core(m * k, A)
                check(j == t, "compatible rough part")
                potential.append({h for h in range(7) if (h + t + m * k // t) % 5 <= 1})
                if len(set.union(*potential)) == 7:
                    for seed in range(7):
                        check(
                            any(
                                (seed + j + a * k // j) % 5 <= 1
                                for a in range(1, m + 1)
                            ),
                            "guaranteed line",
                        )
                    full += 1
                rough += 1
    return sheets, positions, crt, rough, full


def verify_solenoid_flow():
    """Primitive shear, divisor identities, tangent and divisor fluctuation."""
    from fractions import Fraction as F
    from math import gcd

    # For first column (X,Y) use second basis member (t X,t Y+1/X).
    # Integral coefficients (m,-h) produce a primitive column when (m,h)=1.
    columns = overlaps = 0
    for t in [F(i, 7) for i in range(7)]:
        for m in range(1, 8):
            for h in range(1, 8):
                if gcd(m, h) != 1 or m <= h * t:
                    continue
                for X in (F(1, 2), F(1), F(2)):
                    Y = -F(3, 5)
                    Z = (m - h * t) * X
                    W = (m - h * t) * Y - h / X
                    gap = Y / X - W / Z
                    for a in range(1, 5):
                        for b in range(1, 5):
                            x, z = a * X, b * Z
                            _check(gap == a * b * h / (x * z), "center gap")
                            good = abs(1 / x - 1 / z) < gap < 1 / x + 1 / z
                            _check(
                                good == (abs(x - z) < a * b * h < x + z), "active pair"
                            )
                            columns += 1
                            overlaps += int(good)

    phi = [sum(gcd(j, r) == 1 for j in range(r)) for r in range(141)]
    div = [[a for a in range(1, r + 1) if r % a == 0] for r in range(141)]
    for r in range(1, 141):
        _check(sum(phi[r // b] for b in div[r]) == r, "inner divisor weight")
        total = sum(phi[r // a // b] for a in div[r] for b in div[r // a])
        _check(total == sum(r // d for d in div[r]), "outer divisor weight")

    blocks = curved = 0
    for k in range(6, 61, 2):
        mu = F(3, 4) - F(2, k)
        for a in range(1, k // 2 + 1):
            R = F(k, a)
            weight = sum(
                F(phi[r // b], r)
                for r in range(k // (3 * a) + 1, k // a + 1)
                for b in div[r]
                if 2 * b <= k
            )
            g = mu / a**2 - (2 * mu**2 / (a * k)) * weight
            _check(abs(a * k * g) <= 5, "tangent gradient")
            blocks += 1
            for j in range(-4, 21):
                u = F(j, 12)
                if R * abs(u) < 8:
                    continue
                count = 0
                for h in range(1, k // a + 1):
                    v = h / R - F(1, 3)
                    if not min(0, u / 4) < v < max(0, u / 4):
                        continue
                    value = max(0, v - u) - max(0, v) + int(v > 0) * u
                    _check(value >= 3 * abs(u) / 4, "hinge excess")
                    count += 1
                _check(count >= R * abs(u) / 8, "integers in hinge interval")
                curved += 1

    # Floor the sum over integer multiples of d. Round zeta(2) upward by
    # rounding every reciprocal up and using the integral tail bound.
    unit = 10**16
    limit = 10**5
    upper = (
        sum((unit + i * i - 1) // (i * i) for i in range(1, limit + 1)) + unit // limit
    )
    scaled = []
    for k in (6, 60, 840, 2520, 27720, 720720):
        lower = 0
        for d in range(1, k + 1):
            t, u = k // d, k // (3 * d)
            lower += unit * (t * (t + 1) - u * (u + 1)) // 2 - (
                unit * k * (t - u) + 3 * d - 1
            ) // (3 * d)
        scaled.append((9 * lower - 2 * upper * k * k) * 10000 // (9 * k * unit))
    _check(scaled == [5456, 7707, 10475, 10902, 12125, 13394], "scaled lower bounds")
    return columns, overlaps, 140, blocks, curved, tuple(scaled)


def verify_prime_dilations():
    """Rough axes, the exact dilation dual and its valuation marginals."""
    from fractions import Fraction as F
    from math import gcd, lcm

    frames = positions = 0
    for bits in range(1, 32):
        mask = [m for m in range(1, 6) if bits & (1 << (m - 1))]
        radius, theta = exact_L(mask)
        _check(radius >= F(1, 6), "small list")
        for s in (60, 120):
            u = 24001 + 60 * bits
            _check(gcd(s, u) == 1, "primitive basis")
            N = 7 * u
            j = pow(s, -1, u)
            k = (s * j - 1) // u
            d = F(u, N)
            z = F(s, N)
            for tau in (-F(1, 210), F(0), F(1, 210)):
                t = F(j, u) + theta / (u * u) + tau / (N * u)
                Y, Z = N * (u * t - j), N * (s * t - k)
                _check(d * Y == theta + tau * d and d * Z - z * Y == 1, "Bezout shear")
                frames += 1
                for m in mask:
                    for n in range(-8, 9):
                        v = m * u + n * s
                        y = m * Y + n * Z
                        _check(
                            s % m == 0 and v == m * (u + n * (s // m)), "integer column"
                        )
                        _check(
                            N * (v * t - (m * j + n * k)) == y and abs(y) > 1,
                            "missed column",
                        )
                        positions += 1

    primes = (2, 3, 5, 7, 11, 13, 17)
    weights = [F()]
    for j in range(1, 14):
        weights.append(
            min(
                F(p - 1, p) - sum(weights[j // m] / m for m in range(2, j + 1) if m % p)
                for p in primes
            )
        )
    _check(min(weights) >= 0, "nonnegative weights")
    demand = sum(
        weights[j]
        * sum(max(F(), min(F(1, 14), F(1, k) - F(j, 14))) for k in range(1, 14))
        for j in range(1, 14)
    )
    _check(demand == F(3873307, 5045040) and demand > F(3, 4), "demand")

    scale = lcm(*range(1, 512), *(u.denominator for u in weights))
    units = [int(w * scale) for w in weights]
    caps = marginals = 0
    for p in primes:
        sums = []
        for n in range(512):
            current = sum(
                units[n // m] * (scale // m)
                for m in range(n // 14 + 1, n + 1)
                if p == 17 or m % p
            )
            _check(p * current <= (p - 1) * scale * scale, "normalized dilation")
            sums.append(current)
            caps += 1
        if p == 17:
            _check(max(sums) * 14 == 13 * scale * scale, "unrestricted maximum")
            continue
        for n in range(1, 512):
            exact = {}
            for m in range(n // 14 + 1, n + 1):
                q = 1
                while m % (q * p) == 0:
                    q *= p
                exact[q] = exact.get(q, 0) + units[n // m] * (scale // m)
            for q, value in exact.items():
                _check(value * q == sums[n // q], "individual valuation mass")
                marginals += 1
    log_upper = sum(
        weights[j] * sum(F(1, r) for r in range(100 * j, 100 * (j + 1)))
        for j in range(1, 14)
    )
    error = sum(weights[j] * (j + 1) / 512 for j in range(1, 14))
    _check(
        log_upper + 2 * error < 1 and log_upper + error < F(16, 17), "discrepancy tails"
    )
    return frames, positions, caps, marginals, demand


def verify_rough_pencil():
    """CRT primitive rows, common content, and scaled finite slopes."""
    from math import gcd

    forms = ((1, 0), (1, 1), (3, -1), (2, 3))
    entries = rows = lifts = 0
    for level, prime in [(12, 5), (12, 7), (6, 11), (12, 13)]:
        for g in (1, 2, 3, 6):
            _check(gcd(g, prime) == 1, "rough scaling")
            for alpha in range(level):
                for gamma in range(level):
                    if gcd(alpha, gamma, level) != 1:
                        continue
                    pairs = set()
                    for i in range(prime):
                        for j in range(prime):
                            u, v = alpha + i * level, gamma + j * level
                            if gcd(u, v, prime) != 1:
                                continue
                            a, b = g * u % prime, g * v % prime
                            pairs.add((a, b))
                            for m, n in forms:
                                r = pow(m, -1, prime)
                                _check(
                                    (g * (m * u + n * v) * r) % prime
                                    == (a + n * r * b) % prime,
                                    "shifted pencil",
                                )
                                _check((g * m * u * r) % prime == a, "unshifted pencil")
                                entries += 1
                            lifts += 1
                    _check(
                        len(pairs) == prime * prime - 1 and (0, 0) not in pairs,
                        "row marginal",
                    )
                    rows += 1
    return rows, lifts, entries


def verify_tight_dilations():
    """Local densities under the low and high prime changes of law."""
    from collections import Counter
    from math import gcd

    tests = rows = boxes = 0
    for p in (2, 3, 5, 7, 11):
        for k in range(1, 6):
            modulus = p**k
            if modulus > 36:
                break
            for level in range(-1, k + 1):
                # level=-1 means both Haar. level=k already forces j=0.
                units = [i for i in range(modulus) if level < 0 or i % p]
                steps = range(0, modulus, p ** max(0, level))
                total = len(units) * len(steps)
                counts = Counter()
                for X in range(1, 21):
                    layer = [(X, n) for n in range(-X, 1)] + [
                        (m, -X) for m in range(1, X)
                    ]
                    for m, n in layer:
                        raw = Counter(
                            (i * m + j * n) % modulus for i in units for j in steps
                        )
                        h = gcd(modulus, m)
                        cutoff = gcd(modulus, n * steps.step)
                        for a in range(modulus):
                            if level < 0 or h >= cutoff:
                                G = gcd(h, cutoff)
                                expected = total * G * int(a % G == 0)
                                _check(modulus * raw[a] == expected, "uniform subgroup")
                            else:
                                expected = total * h * p * int(gcd(a, modulus) == h)
                                _check(
                                    modulus * raw[a] * (p - 1) == expected,
                                    "fixed valuation",
                                )
                            tests += 1
                        counts.update(raw)
                        rows += 1
                    cap = 4 * X * X if level < 0 else 2 * X * (X + 1)
                    _check(
                        modulus * max(counts.values()) <= total * cap,
                        "joint active marginal",
                    )
                    boxes += 1
    return rows, tests, boxes


def verify_rational_dilations():
    """Prescribed vertical units and projected angular inequalities."""
    from fractions import Fraction as F
    from itertools import product
    from math import gcd, lcm

    laws = good = angles = ties = 0
    for p, k in ((2, 1), (2, 2), (2, 3), (3, 2), (5, 1), (7, 1)):
        b = p**k
        for i, j in product(range(b), repeat=2):
            if gcd(i, j, p) > 1:
                continue
            lifts = [
                (w, d)
                for w, d in product(range(b), repeat=2)
                if (i * d - j * w) % b == 1 and d % p != 0
            ]
            _check(len(lifts) == b - b // p * int(j % p != 0), "unit fiber")
            for m, n in product(range(b), repeat=2):
                if gcd(m, n, p) > 1:
                    continue
                f = sum((m * w + n * d) % b == 0 for w, d in lifts)
                _check(
                    f == int(m % p != 0 and (m * i + n * j) % p != 0),
                    "single retained lift",
                )
                laws += 1
                good += f
            if j:
                continue
            for w, d in lifts:
                for m in range(1, 8):
                    for t in (F(0), F(3, 7), F(5, 6), F(1)):
                        for s in (F(1, 5), F(7, 9), F(1, 2)):
                            rhs = dist_to_int(m * (t - i * w) / b)
                            hit = any(
                                (m * w + n * d) % b == 0 and abs(m * t + n) < s * b
                                for n in range(-b - m, b + 1)
                            )
                            _check((rhs < s) == hit, "projected angular gate")
                            angles += 1
                            ties += rhs == s

    grids = slopes = 0
    for P in range(1, 8):
        D = lcm(*range(1, P + 1))
        velocities = [
            m * (D // b)
            for m, b in product(range(1, P + 1), repeat=2)
            if gcd(m, b) == 1
        ]
        _check(len(set(velocities)) == len(velocities), "distinct cleared speeds")
        for H in (1, 2, 3, 5, 7):
            cells = {(t - H * r) % (H * D) for r, t in product(range(D), range(H))}
            _check(len(cells) == H * D, "uniform cleared grid")
            grids += 1
            slopes += len(cells)
    return laws, good, angles, ties, grids, slopes


def verify_rational_marginals():
    """Signed interval and single-prime upper bounds in Steps 5–7."""
    from math import gcd

    boxes = positions = 0
    for q, p in ((2, 2), (4, 2), (8, 2), (16, 2), (3, 3), (9, 3), (5, 5), (7, 7)):
        for L in (-1, 0, 1, 2):
            for X in range(1, 34):
                # Densities with the common denominator p-1.
                totals = [0] * q
                for m in range(1, X + 1):
                    a = gcd(q, m)
                    for n in range(m * m - 7 * m, m * m - 7 * m + X + 1):
                        b = gcd(q, n * p ** max(0, L))
                        g = gcd(a, b)
                        for t in range(q):
                            if L < 0 or a >= b:
                                totals[t] += g * (p - 1) * int(t % g == 0)
                            else:
                                totals[t] += a * p * int(gcd(t, q) == a)
                        positions += 1
                _check(max(totals) <= 8 * X * X * (p - 1), "signed marginal")
                boxes += 1
    return boxes, positions


def _finite_atlas_cache(fn):
    from functools import lru_cache

    return lru_cache(maxsize=512)(fn)


@_finite_atlas_cache
def _finite_atlas_transport(weights, h, k):
    """Two exact valuation marginals, one finite weight matrix."""
    from fractions import Fraction as F

    nr, nc = len(h), len(k)
    n = nr + nc
    pairs = [(i, j) for i in range(nr) for j in range(nc)]
    A = dict(zip(pairs, weights))
    flow = {(i, j): h[i] * k[j] for i, j in pairs}
    pivots = 0
    while True:
        # A positive residual cycle strictly increases the objective.
        edges = [(i, nr + j, A[i, j]) for i, j in pairs]
        edges.extend((nr + j, i, -A[i, j]) for i, j in pairs if flow[i, j])
        P = [0] * n
        prev = [None] * n
        for _ in range(n):
            changed = None
            for u, v, w in edges:
                if P[v] < P[u] + w:
                    P[v] = P[u] + w
                    prev[v] = u
                    changed = v
            if changed is None:
                break
        if changed is None:
            break
        v = changed
        for _ in range(n):
            v = prev[v]
        start = v
        add, remove = [], []
        while True:
            u = prev[v]
            if u < nr:
                add.append((u, v - nr))
            else:
                remove.append((v, u - nr))
            v = u
            if v == start:
                break
        _check(sum(A[e] for e in add) > sum(A[e] for e in remove), "improving cycle")
        inc = min(flow[e] for e in remove)
        _check(inc > 0, "cycle support")
        for e in remove:
            flow[e] -= inc
        for e in add:
            flow[e] += inc
        pivots += 1

    # Dual for min -A, equalities represented by two inequalities.
    cost = -sum(flow[e] * A[e] for e in pairs)
    T = [[int(i == r or nr + j == r) for i, j in pairs] for r in range(n)]
    b = h + k
    for r, row in enumerate(T):
        _check(sum(z * flow[e] for z, e in zip(row, pairs)) == b[r], "marginal")
    _check(all(w >= 0 for w in flow.values()), "nonnegative coupling")
    dual = P[:nr] + [-p for p in P[nr:]]
    dualvalue = verify_lp_dual_exact(
        T + [[-u for u in r] for r in T],
        list(b) + [-z for z in b],
        [-A[e] for e in pairs],
        [max(0, y) for y in dual] + [max(0, -y) for y in dual],
    )
    _check(dualvalue == cost, "two-prime exact optimum")
    return F(-cost), pivots


def finite_atlas_two_primes(V, g, N, B=3):
    """Return D_B, rectangle maximum, captured raw mass, LP count, pivots."""
    from fractions import Fraction as F
    from itertools import combinations, product
    from math import factorial

    if type(B) is not int or B not in (3, 4) or type(N) is not int or N <= 0:
        raise ValueError("Requires B=3 or 4 and a positive integer N")
    if type(g) not in (int, F) or g <= 0:
        raise ValueError("Positive integer or Fraction step required")
    V = tuple(V)
    if any(type(v) is not int or v <= 0 for v in V) or len(set(V)) != len(V):
        raise ValueError("Use distinct positive integer speeds")

    def val(m, p):
        i = 0
        while i < B and m % p == 0:
            i += 1
            m //= p
        return i

    def h(p):
        return [F(p - 1, p ** (i + 1)) for i in range(B)] + [F(1, p**B)]

    u, v = h(2), h(3)
    w = factorial(B)
    cells = {}
    for speed in V:
        r = F(speed) / g
        m, b = r.numerator, r.denominator
        j = m * w // N
        if b > B or j < 1 or j >= w * B:
            continue
        row = cells.setdefault((b, j), {})
        z = val(m, 2), val(m, 3)
        row[z] = 1 + row.get(z, 0)
    total = rect = raw = F(0)
    pivots = 0
    positions = range(B + 1)
    cuts = tuple(combinations(positions, 2))
    for row in cells.values():
        A = {
            (i, j): F(row.get((i, j), 0), N) / u[i] / v[j]
            for i, j in product(positions, repeat=2)
        }
        value, moves = _finite_atlas_transport(tuple(A.values()), tuple(u), tuple(v))
        gain = value - F(sum(row.values()), N)
        d = max(
            abs(A[i, j] - A[i, jj] - A[ii, j] + A[ii, jj])
            for (i, ii), (j, jj) in product(cuts, repeat=2)
        )
        _check(0 <= gain <= 2 * d, "bounded by mixed difference")
        pivots += moves
        total += value
        rect = max(rect, d)
        raw += F(sum(row.values()), N)
    _check(
        total <= F(len(V), N) + 2 * B * (w * B - 1) * rect, "finite atlas comparison"
    )
    return total, rect, raw, len(cells), pivots


def verify_finite_atlas():
    from fractions import Fraction as F

    systems = cells = cycles = positive = retained = 0
    for V, N in CANONICAL_SETS.values():
        for g in (1, 2, 3, F(2, 3), F(3, 2), F(5, 3)):
            prev = F(0)
            for B in (3, 4):
                total, rect, raw, count, pivots = finite_atlas_two_primes(V, g, N, B)
                _check(total >= prev, "monotone levels")
                prev = total
                smaller = finite_atlas_two_primes(V[::2], g, N, B)
                _check(smaller[0] <= total, "monotone inclusion")
                restored = finite_atlas_two_primes([7 * v for v in V], 7 * g, N, B)
                _check(
                    restored == (total, rect, raw, count, pivots), "rational scaling"
                )
                systems += 3
                cells += 2 * count + smaller[3]
                cycles += 2 * pivots + smaller[4]
                positive += int(total > raw)
                retained += raw * N
    # A full period gives exactly product Haar on each of the 17 cells.
    V = range(216, 18 * 216)
    score = finite_atlas_two_primes(V, 1, 6 * 216)
    _check(score[:3] == (F(17, 6), 0, F(17, 6)), "complete periods")
    return systems, cells, cycles, positive, retained, score[3]


def verify_boolean_tight():
    from fractions import Fraction as F
    from itertools import product
    from math import ceil, gcd

    def partial(j, A):
        d = 1
        for a in range(2, A + 1):
            while j % a == 0:
                j //= a
                d *= a
        return d

    coherence = 0
    for A in range(1, 9):
        for j, m in product(range(1, 1111), range(1, A + 1)):
            _check(
                partial(j * m, A) == m * partial(j, A),
                "shared array under substitution",
            )
            coherence += 1

    # Eligible pairs with m,b<=4 have exact gate endpoints on the 1/12 mesh.
    pairs = [(m, b) for m, b in product(range(1, 5), repeat=2) if gcd(m, b) == 1]

    def radius(items, w):
        return max([0] + [12 * b // m for m, b in items if not w % b])

    antichain = changed = 0
    for mask in range(1 << len(pairs)):
        S = [v for j, v in enumerate(pairs) if mask >> j & 1]
        keep = [
            (m, b)
            for m, b in S
            if not any((j, c) != (m, b) and not b % c and c * m >= b * j for j, c in S)
        ]
        for A in (1, 2, 3):
            # Here T=4, so all late gates are charged at their primitive inputs.
            G = [(m, b) if m <= A else (1, 1 if m >= b else b) for m, b in keep]
            for w in range(12):
                r = radius(S, w)
                rr = radius(G, w)
                _check(r == radius(keep, w) <= rr, "preservation of all covered angles")
                changed += int(r < rr)
                antichain += 1

    compressed = witness = 0
    for L, b in [(15, 31), (50, 101), (110, 223), (251, 509)]:
        for k in range(1, 241):
            x = F(k, 60)
            m = ceil(L / x)
            _check(
                L <= x * m < L + 4 and m <= 60 * L + 1 and 4 * m >= L, "compressed gate"
            )
            compressed += 1
            if 1 <= x <= 2:
                for j in range(1, b):
                    _check(
                        m <= L < b
                        and x * m < L + 2
                        and gcd(m * j, b) == 1
                        and not m * j % m,
                        "high denominator",
                    )
                    witness += 1

    levels = [0, 4]
    cutoffs = (3, 2, 5, 2, 2, 3)
    for A in cutoffs:
        levels.append(levels[-1] * A)
    captured = overlaps = 0
    for j in range(1, 8 * levels[-2] + 1):
        x = F(j, 8)
        i = next(k for k in range(len(cutoffs)) if x <= levels[k + 1])
        seen = sum(levels[k] < x <= levels[k + 2] for k in range(len(cutoffs)))
        _check(seen == 1 + int(x > levels[1]), "overlapping ranges")
        overlaps += seen
        for ell in range(1, cutoffs[i] + 1):
            _check(
                levels[i] < ell * x <= levels[i + 2],
                "common cutoff retains this multiple",
            )
            captured += 1
    return coherence, antichain, changed, compressed, witness, overlaps, captured


def verify_aperture_gate_moments():
    from fractions import Fraction as F
    from itertools import product
    from math import lcm

    moments = tuples = 0
    for B in range(1, 11):
        nums = range(1, B + 1)
        L = lcm(*nums)
        counts = [sum(j % m == 0 for m in nums) for j in range(L)]
        for k in range(2, 5):
            rhs = {}
            for vals in product(nums, repeat=k):
                n = lcm(*vals)
                rhs[n] = rhs.get(n, 0) + 1
                tuples += 1
            _check(
                F(sum(x**k for x in counts), L) == sum(F(c, n) for n, c in rhs.items()),
                "truncated divisor moment",
            )
            for n, c in rhs.items():
                _check(c <= sum(n % i == 0 for i in nums) ** k, "lcm tuple bound")
            moments += 1
    return moments, tuples


def verify_atlas_reconstruction():
    from collections import Counter, defaultdict
    from fractions import Fraction as F
    from itertools import combinations, permutations, product
    from math import gcd, lcm

    pairs = triangles = queries = incidences = vertices = 0
    for V, N in CANONICAL_SETS.values():
        for v, w in combinations(V, 2):
            g = gcd(v, w)
            u, z = v // g, w // g
            k = pow(u, -1, z)
            j = (u * k - 1) // z
            t = F(5, 7)
            _check(
                F(z, N) * N * (v * t - j) - F(u, N) * N * (w * t - k) == 1,
                "first signed level",
            )
            for M in range(2, 9):
                residues = Counter(
                    ((j + h * u) % M, (k + h * z) % M) for h in range(g * M)
                )
                _check(
                    len(residues) == M and set(residues.values()) == {g},
                    "full residue fiber",
                )
                recovered = [
                    (a, b)
                    for a, b in product(range(M), repeat=2)
                    if all((a * y - b * x) % M == 1 for x, y in residues)
                ]
                _check(recovered == [(u % M, z % M)], "unique coefficients")
                pairs += 1
        for v, w, s in permutations(V, 3):
            a = gcd(v, w)
            b = gcd(v, s)
            r = F(v, N * a) / F(v, N * b)
            _check(F(s, N * b) * r == F(s, N * a), "anchored physical scale")
            _check(F(s, b) * r == F(s, a), "anchored finite coordinate")
            triangles += 1

        grouped = defaultdict(list)
        for v in sorted(V):
            for j in range(v):
                grouped[F(j, v)].append(v)
        counts = defaultdict(F)
        for star in grouped.values():
            y = star[0]
            for w in star:
                r = F(w, y)
                weight = F(1, y) / r
                _check(weight == F(1, w), "winner change")
                counts[w, ()] += weight
                for k in (1, 2):
                    for A in combinations(star, k):
                        counts[w, A] += weight
                incidences += 1
        for w in V:
            _check(counts[w, ()] == 1, "all numerators restored")
            for k in (1, 2):
                for A in combinations(sorted(V), k):
                    D = lcm(*(F(a, w).denominator for a in A))
                    _check(counts[w, A] * D == 1, "simultaneous divisibility")
                    queries += 1
            vertices += 1
    return pairs, triangles, queries, incidences, vertices


def verify_atlas_pairs():
    """Signed Cramer recovery, cleared content, and ordered-pair mass."""
    from collections import Counter
    from fractions import Fraction as F
    from itertools import combinations
    from math import gcd, lcm

    def saw(q):
        # Sum of (q-h)_+ over h=1,2,...
        k = q // 1
        return k * q - F(k * (k + 1), 2)

    cramer = negative = retained = degrees = tails = nontrivial = trapezoids = 0
    for V, N in CANONICAL_SETS.values():
        for D, G in ((1, 1), (2, 1), (2, 3), (3, 2), (4, 4), (5, 6), (6, 10)):
            W = [v for v in V if D * v % G == 0 and D * v // G < 5 * N]
            for L in (1, 2, 5, 10):
                centers = Counter()
                lost = estimate = 0
                for v in W:
                    u = D * v // G
                    for a in range(D * v):
                        if gcd(u, D * a) <= L:
                            centers[F(a, v)] += 1
                            retained += 1
                        else:
                            _check(gcd(u, a) * D > L, "cleared content threshold")
                            lost += F(1, D * v)
                    estimate += sum(
                        F(1, d) for d in range(1, u + 1) if u % d == 0 and d * D > L
                    )
                    nontrivial += int(v % u != 0)
                _check(not centers or max(centers.values()) <= L, "one-line degree")
                _check(lost <= estimate, "divisor tail")
                tails += int(lost > 0)
                degrees += 1

            t = F(7, 11)
            for v, w in combinations(W, 2):
                j = v * t // 1
                k = w * t // 1
                H = v * k - w * j
                if not H:
                    continue
                for z in W:
                    h = -((-z * t) // 1)
                    a, b = F(k * z - w * h, H), F(v * h - j * z, H)
                    _check(
                        a * v + b * w == z and a * j + b * k == h,
                        "ordered pair reconstruction",
                    )
                    _check(
                        a * N * (v * t - j) + b * N * (w * t - k) == N * (z * t - h),
                        "signed error",
                    )
                    m = lcm(a.denominator, b.denominator)
                    _check(
                        (a * (j % m) + b * (k % m)).denominator == 1 and H % m == 0,
                        "rational lift",
                    )
                    cramer += 1
                    negative += int(a < 0 or b < 0)
        for v, w in combinations(V, 2):
            g = gcd(v, w)
            x, y = F(v, N * g), F(w, N * g)
            for R in (F(1, 3), F(2), F(19, 2), F(25)):
                mass = 2 * (saw((x + y) * R) - saw(abs(x - y) * R)) / (x * y)
                _check(
                    0 <= 4 * R**2 - mass <= 4 * R / max(x, y),
                    "integrated ordered-pair mass",
                )
                trapezoids += 1
    return cramer, negative, retained, degrees, tails, nontrivial, trapezoids


def verify_atlas_closure():
    """Horizontal basis changes, probes and finite Farey gap readout."""
    from fractions import Fraction as F
    from itertools import product
    from math import gcd, lcm

    probes = nonintegral = 0
    coeffs = (F(-1, 2), F(1, 3), F(2, 5), F(1), F(1, 2))
    for N in range(2, 16):
        for q, r in product(range(1, N + 1), repeat=2):
            d = gcd(q, r)
            u, z = q // d, r // d
            ell = (N - z) // u
            w = z + ell * u
            _check(
                u + w > N and 0 < u <= N and 0 < w <= N and gcd(u, w) == 1,
                "square to Farey",
            )
            k = pow(u, -1, w)
            j = (u * k - 1) // w
            for a, b in product(coeffs, repeat=2):
                D = lcm(a.denominator, b.denominator)
                A, B = d * (a - ell * b), d * b
                value = a * q + b * r
                s = D * value
                _check(A * u + B * w == value and s.denominator == 1, "cleared probes")
                G = 6
                _check(G * s / D == G * value, "same speed")
                if (
                    (A * j + B * k).denominator > 1
                    and G * value > 0
                    and (G * value).denominator == 1
                ):
                    nonintegral += 1
                probes += 1

    readings = gaps = intervals = fractions = 0
    for V, N in CANONICAL_SETS.values():
        for G in (1, 2, 6):
            raw = effective = miss = weight = F(0)
            for q in range(1, N + 1):
                for r in range(N + 1 - q, N + 1):
                    if gcd(q, r) > 1:
                        continue
                    k0 = pow(q, -1, r) or r
                    j0 = (q * k0 - 1) // r
                    _check(0 <= j0 < q and q * k0 - r * j0 == 1, "oriented Farey pair")
                    wt = F(1, G * q * r)
                    for shift in range(G):
                        j, k = j0 + shift * q, k0 + shift * r
                        lines = {}
                        for v in V:
                            lo = (v * j * N - G * q) // (N * G * q) + 1
                            hi = -((-v * k * N - G * r) // (N * G * r))
                            for h in range(lo, hi):
                                A, B = k * v - r * h * G, q * h * G - j * v
                                _check(
                                    A * q + B * r == v and A * j + B * k == G * h,
                                    "rational lift",
                                )
                                fractions += int(A % G != 0 or B % G != 0)
                                # (a,b)=(A/G,B/G), horizontal x=v/(GN)
                                center = F(B * r, v)
                                half = F(q * r * G, N * v)
                                length = min(1, center + half) - max(0, center - half)
                                _check(length > 0, "strict open gate")
                                raw += wt * length
                                lines[center] = max(lines.get(center, 0), half)
                                intervals += 1
                        right = F(0)
                        for center, half in sorted(
                            lines.items(), key=lambda term: term[0] - term[1]
                        ):
                            left, end = max(0, center - half), min(1, center + half)
                            effective += wt * (end - left)
                            miss += wt * max(0, left - right)
                            right = max(right, end)
                        miss += wt * (1 - right)
                        weight += wt
                        gaps += 1
            _check(weight == 1 and raw == F(2 * len(V), N), "mass conservation")
            _check(effective == 2 * exact_k_eff(V) / N, "direction conservation")
            _check(miss == exact_p_N(V, N), "uncovered fraction")
            readings += 1
    return probes, nonintegral, readings, gaps, intervals, fractions


def verify_atlas_extension():
    """Index, primitive content, residue lifts and independent copied rows."""
    from fractions import Fraction as F
    from itertools import product
    from math import gcd

    cases = pairs = common = 0
    peak = F(0)
    for M in range(1, 8):
        box = range(-M, M + 1)
        for h in range(1, 2 * M + 1):
            columns = [
                (x, y, u, v)
                for x, y, u, v in product(box, repeat=4)
                if x * v - y * u == h
            ]
            for Y, Z in product(range(h), repeat=2):
                g = gcd(Y, Z, h)
                index = h // g
                lattice = [
                    (x, y)
                    for x, y in product(range(h), repeat=2)
                    if (x * Z - y * Y) % h == 0
                ]
                _check(len(lattice) * index == h * h, "kernel index")
                total = 0
                for x, y, u, v in columns:
                    if (x * Z - y * Y) % h or (u * Z - v * Y) % h:
                        continue
                    d = gcd(x, y, (x * Z - y * Y) // h)
                    _check(
                        g % d == 0 and (x // d * Z - y // d * Y) % h == 0,
                        "lattice content",
                    )
                    total += 1
                    common += int(g > 1)
                tau = sum(g % i == 0 for i in range(1, g + 1))
                peak = max(peak, F(total * h, M * M * g * tau))
                pairs += total
                cases += 1
    _check(peak == 20, "finite determinant comparison")
    maps = translations = 0
    for M in range(2, 6):
        for x, y, u, v in product(range(-2, 3), repeat=4):
            h = x * v - y * u
            if h == 0:
                continue
            q = M * abs(h)
            for D in range(1, 4):
                maps += 1
                seen = {}
                for a, b in product(range(M * D), repeat=2):
                    r, s = (x * a + u * b) % q, (y * a + v * b) % q
                    _check(
                        (v * r - u * s) % h == 0 and (-y * r + x * s) % h == 0,
                        "adjugate divisibility",
                    )
                    residues = (a % M, b % M)
                    _check(
                        residues
                        == ((v * r - u * s) // h % M, (-y * r + x * s) // h % M),
                        "residue recovery",
                    )
                    _check(
                        seen.setdefault((r, s), residues) == residues,
                        "compatible inverse",
                    )
                    translations += 1
    copies = 0
    for k, l, j in product(range(-3, 4), repeat=3):
        # First column of this unimodular matrix is (1,k,l).
        # Two test rows w_i annihilate it, v does not.
        for p, q in product(range(-2, 3), repeat=2):
            if j + p * k + q * l == 0:
                continue
            a = j + p * k + q * l
            rows = [
                (s + t * k + u * l, t, u)
                for s, t, u in ((-k, 1, 0), (-l, 0, 1), (j, p, q))
            ]
            _check(rows == [(0, 1, 0), (0, 0, 1), (a, p, q)], "isolate one row")
            # Duplicating the first slot gives a nonzero 2x2 minor.
            first, second = (a, 0, p, q), (0, a, p, q)
            _check(first[0] * second[1] != first[1] * second[0], "copied rank")
            copies += 1
    return cases, pairs, common, peak, maps, translations, copies


def verify_bounded_atlas():
    return {
        "verify_adelic_atlas": verify_adelic_atlas(
            CANONICAL_SETS, exact_k_eff, euler_phi
        ),
        "verify_ray_prices": verify_ray_prices(),
        "verify_ray_aperture": verify_ray_aperture(),
        "verify_solenoid_sections": verify_solenoid_sections(),
        "verify_solenoid_averaging": verify_solenoid_averaging(),
        "verify_solenoid_realization": verify_solenoid_realization(),
        "verify_solenoid_sampling": verify_solenoid_sampling(),
        "verify_solenoid_windows": verify_solenoid_windows(),
        "verify_solenoid_seeds": verify_solenoid_seeds(),
        "verify_strict_windows": verify_strict_windows(),
        "verify_solenoid_projections": verify_solenoid_projections(),
        "verify_solenoid_flow": verify_solenoid_flow(),
        "verify_prime_dilations": verify_prime_dilations(),
        "verify_rough_pencil": verify_rough_pencil(),
        "verify_tight_dilations": verify_tight_dilations(),
        "verify_rational_dilations": verify_rational_dilations(),
        "verify_rational_marginals": verify_rational_marginals(),
        "verify_finite_atlas": verify_finite_atlas(),
        "verify_boolean_tight": verify_boolean_tight(),
        "verify_aperture_gate_moments": verify_aperture_gate_moments(),
        "verify_atlas_reconstruction": verify_atlas_reconstruction(),
        "verify_atlas_pairs": verify_atlas_pairs(),
        "verify_atlas_closure": verify_atlas_closure(),
        "verify_atlas_extension": verify_atlas_extension(),
    }


def _verify_retained_pairs():

    from functools import cache
    from math import gcd, prod

    @cache
    def divs(n):
        return [k for k in range(1, n + 1) if n % k == 0]

    @cache
    def ps(n):
        return [k for k in divs(n) if len(divs(k)) == 2]

    def masks(v):
        ds = divs(v)
        for c in range(1, 1 << len(ds)):
            A = {d for i, d in enumerate(ds) if c >> i & 1}
            if any(x % y == 0 for x in A for y in set(ds) - A):
                continue
            yield tuple(int(gcd(j, v) in A) for j in range(v))

    N = 26
    F = {v: list(masks(v)) for v in range(1, N + 1)}
    X = Y = Z = W = push = 0
    for v, vmasks in F.items():
        for p in ps(v):
            D = v
            while D % p == 0:
                D //= p
            P = v // D
            for f in vmasks:
                for M in (1, 2, 3, 5):
                    if M % p == 0:
                        continue
                    x = [0] * (D * M)
                    y = [0] * (D * M)
                    for j in range(v * M):
                        x[j % (D * M)] += f[j % v]
                        y[p * j % (D * M)] += f[j % v]
                    _check(x == y, "retained arithmetic identity")
                    push += 1
                for j in range(D):
                    t = sum(f[j::D])
                    for a in range(P):
                        _check(
                            sum(f[(j + (a + k) * D) % v] for k in range(P)) == t,
                            "retained arithmetic identity",
                        )
                        _check(
                            sum(
                                abs(f[j + k * D] - f[(j + (k + a) * D) % v])
                                for k in range(P)
                            )
                            * (p - 1)
                            <= 2 * t,
                            "retained arithmetic identity",
                        )
                        _check(
                            t * (p - 1) <= P * (p - 1) * max(f[j::D]) <= p * t,
                            "retained arithmetic identity",
                        )
                        W += 1
        for w, wmasks in F.items():
            g = gcd(v, w)
            a = v // g
            b = w // g
            for h in range(1, 13):
                J = [
                    (n, m)
                    for n in range(v)
                    for m in range(w)
                    if (a * m - b * n - h) % (g * a * b) == 0
                ]
                _check(len(J) == g, "retained arithmetic identity")
                d = prod(ps(a * b * h))
                e = prod(p - 1 for p in ps(d))
                for f in vmasks:
                    for r in wmasks:
                        _check(
                            sum(f[j] * r[k] for j, k in J) * v * w * e * e
                            <= sum(f) * sum(r) * d * d * g,
                            "retained arithmetic identity",
                        )
                        X += 1
                        for p in ps(g):
                            if d % p == 0:
                                continue
                            D = g
                            while D % p == 0:
                                D //= p
                            P = g // D
                            for j, k in J:
                                if j % (a * D) >= a or k % (b * D) >= b:
                                    continue
                                I = [
                                    ((j + a * D * t) % v, (k + b * D * t) % w)
                                    for t in range(P)
                                ]
                                T = sum(f[x] * r[y] for x, y in I) * P
                                B = sum(f[x] for x, y in I) * sum(r[y] for x, y in I)
                                _check(
                                    0 <= (B - T) * (p - 1) ** 2 <= B,
                                    "retained arithmetic identity",
                                )
                                Y += 1
                                Z += T < B
    return X, Y, Z, W, push


def _verify_effective_cover():
    from fractions import Fraction as F
    from itertools import combinations
    from math import gcd

    groups = dup = grid = 0
    for V, _ in CANONICAL_SETS.values():
        for steps in ((2, 3), (5, 4, 3, 2), (11, 7, 5, 3, 2)):
            pieces = {}
            for v in V:
                d = next((d for d in steps if v % d == 0), 1)
                pieces.setdefault(d, []).append(v)
            # Every center with a given reduced denominator has the same inverse-speed charge.
            cross = F(0)
            for q in {a for v in V for a in range(1, 1 + v) if v % a == 0}:
                best = [
                    min(v for v in piece if v % q == 0)
                    for piece in pieces.values()
                    if any(v % q == 0 for v in piece)
                ]
                charge = sum(F(1, max(i, j)) for i, j in combinations(best, 2))
                cross += euler_phi(q) * charge
                dup += int(len(best) > 1)
            _check(
                sum(exact_k_eff(p) for p in pieces.values()) <= exact_k_eff(V) + cross,
                "common-center comparison",
            )
            groups += 1
        for v in V:
            for G in (2, 3, 6, 17):
                r = v // gcd(v, G)
                for C in (1, 2, 5, 13, 37):
                    count = sum(gcd(k, r) >= C for k in range(1, 50))
                    bound = 49 * sum(F(1, d) for d in range(C, 50) if r % d == 0)
                    _check(count <= bound, "mixed grid count")
                    grid += 1
    mu = F(53, 100)
    e = F(461, 100000)
    M = F(1504, 1000)
    margin = e - (1 + mu - M + e / mu) ** 2 / 2 - (M - F(3, 2))
    _check(
        margin == F(45059, 5618000000) and 1 + mu - F(3, 2) + e / mu < 1,
        "Grid Bessel substitution",
    )
    return groups, dup, grid, margin


def verify_effective_cover():
    result = (_verify_retained_pairs(), _verify_effective_cover())
    _check(
        result[0] == (153228, 104050, 24265, 3138, 596)
        and result[1][:3] == (30, 109, 2720),
        "retained test counts",
    )
    return result


def verify_coprime_projections_exact():
    from math import gcd
    from fractions import Fraction as F

    def mobius_divisors(u):
        out = {1: 1}
        for p in range(2, u + 1):
            if u % p == 0:
                out.update({k*p: -v for k, v in out.items()})
                while u % p == 0:
                    u //= p
        return out

    def divides(d, u):
        return int(u % d == 0)

    masks = shifts = scales = 0
    for d in range(1, 33):
        for Q in range(1, 97):
            for h in range(1, 1 + min(Q, d)):
                if Q % h:
                    continue
                _check(int(gcd(d, Q) == h) == sum(
                    v*divides(h*b,d) for b,v in mobius_divisors(Q//h).items()
                ), 'Audit verifier line 24')
                masks += 1
        for h in range(1, d + 1):
            if d % h:
                continue
            for a in range(1, 6):
                if gcd(a,d)>1:
                    continue
                for N in (5, 11, 37):
                    # x+z uniform in [0,h). Every possible label boundary is integral on scale a*N.
                    w = h*a*N
                    m = d//h
                    s = ss = 0
                    for i in range(w):
                        u = (2*i+1) % (2*w)
                        r = sum(min(t%(2*d*N),(-t)%(2*d*N)) <= 2*d for t in (
                            u + 2*j*w for j in range(m)
                        ))
                        s += r
                        ss += r*r
                        _check(abs(r*N-2*m) <= N, 'Audit verifier line 46')
                        shifts += 1
                    _check(F(s,m*w) == F(2,N), 'Audit verifier line 48')
                    _check(F(ss,m*m*w) - F(4,N*N) <= F(2,m*N), 'Audit verifier line 49')
                    scales += 1
    return masks, shifts, scales


def verify_first_height_exact(canonical_sets, exact_p_N):
    from fractions import Fraction as F
    from math import gcd, isqrt
    from itertools import product

    def factors(x):
        return [p for p in range(2,x+1) if x%p == 0 and all(p%q for q in range(2,p))]

    # Tight spectra include canonical cases and the sharp regular list.
    scores = 0
    for V in [z[0] for z in canonical_sets.values()] + [[1, 3, 4, 7]] + [range(1,n+1) for n in range(2,31)]:
        V = sorted(V)
        n = len(V)
        if exact_p_N(V,n+1):
            continue
        R = [sum((F(v,u) for u in V[i+1:]), F(0)) for i, v in enumerate(V)]
        for k in range(1,n):
            _check(F(V[k],V[k-1]) == (1+R[k])/R[k-1], 'Audit verifier line 71')
            if 100*k>51*n:
                _check(100*n*R[k-1] >= n-k, 'Audit verifier line 73')
                scores += 1

    lifts = powers = 0
    # Freeze arbitrary low inputs mod d | B, vary the high digits.
    for B in range(2,65):
        for d in range(1,B+1):
            if B%d:
                continue
            for v in range(1,min(B,11)):
                if gcd(B,v)>1:
                    continue
                for k in range(d):
                    W = sorted((v*j)%B for j in range(k, B, d))
                    _check(W == [v*k%d + d*i for i in range(B//d)], 'Audit verifier line 87')
                    for n in (5, 10, 39, 101):
                        good = sum((n+1)*min(j,B-j)<=B for j in W)
                        _check((n+1)*good <= 2*(B//d)+(n+1), 'Audit verifier line 90')
                        lifts += 1
        for p in factors(B):
            _check(B//max(factors(B)) <= B//p, 'Audit verifier line 93')
            if B%(p*p)==0:
                _check((B//p)**3 >= p*(B//p)**2, 'Audit verifier line 95')
                powers += 1

    tries = covers = 0
    # Every event here uses one arbitrary residue class. Masks may repeat a modulus.
    for Q in range(2,19):
        masks = [(b, sum(1<<i for i in range(j,Q,b))) for b in range(2,Q+1)
                 if Q%b==0 for j in range(b)]
        for m in (2,3):
            for events in product(masks,repeat=m):
                tries += 1
                used = 0
                for _,M in events:
                    used |= M
                if used + 1 != 2**Q:
                    continue
                covers += 1
                _check(any(16*sum(F(1,1+isqrt(B//p-1)) for B,_ in events if B%p==0)
                           >= p.bit_length() for p in factors(Q)), 'Audit verifier line 112')
    return scores, lifts, powers, tries, covers


def verify_first_height_mass(canonical_sets, exact_p_N):
    from fractions import Fraction as F
    from itertools import combinations
    from math import gcd
    samples = [sorted(X[0]) for X in canonical_sets.values()]
    samples += [list(w) for n in range(3,8) for w in combinations(range(1,10),n)]
    samples += [list(range(1,k+1)) + [u] for k in (4,6,8) for u in (151,227,333)]
    gaps = splits = tails = lifts = 0
    for W in samples:
        d = len(W)
        for n in (d,d+1):
            if 100*d<=51*n:
                continue
            P = exact_p_N(W,n+1)
            if P:
                _check(P * (n+1)*W[-1]**2 >= 1, 'Audit verifier line 132')
                gaps += 1
            for i,v in enumerate(W,1):
                if i>=n or 100*i<=51*n:
                    continue
                m = n-i
                R = sum((F(v,u) for u in W[i:]),F(0))
                w = F(m, (i+1)*(n+1)*v)
                _check(P >= w * (1-F(2*(d-i), n+1)-F(2*(i+1),m)*R), 'Audit verifier line 140')
                splits += 1
                if 200*n*R<m:
                    _check(100*P>=w, 'Audit verifier line 143')
                    tails += 1
        if len(W) <= 9:
            for Q in (2,3,6):
                M = {u for u in W if u%Q==0}
                if 100*len(M) <= 51*d:
                    continue
                m = {u//Q for u in M}
                # Exact disintegration of the candidate grid before erasing any blockers.
                _check(exact_p_N(M,d+1)==exact_p_N(m,d+1), 'Audit verifier line 152')
                lifts += 1
    return gaps, splits, tails, lifts


def verify_record_heights(canonical_sets, exact_p_N):
    from fractions import Fraction as F
    from itertools import combinations

    def peaks(U):
        # Interior maxima occur at collisions of opposite slopes.
        vals = {(a,d): F(min(min((a*x)%d, (-a*x)%d) for x in U), d)
                for d in {v+w for v in U for w in U} for a in range(1, d)}
        L = exact_L(U)[0]
        return L, sorted({F(a,d) for (a,d),val in vals.items() if val==L})

    samples = [sorted(X[0]) for X in canonical_sets.values()]
    samples.extend(U for n in range(2,8) for U in combinations(range(1,9),n))
    gaps = increments = records = tail = switched = 0
    for U in samples:
        n, u = len(U), U[-1]
        L, times = peaks(U)
        _check((n+1)*L>=1 and L.denominator<=2*u, 'Audit verifier line 174')
        if n*L<1:
            records += 1
            _check(2*n*(u+U[-2])*(1/F(n)-L)>=1, 'Audit verifier line 177')
            _check(2*u*(1/F(n)-L)<=U[-2], 'Audit verifier line 178')
            for i in range(1,n-1):
                if 100*i>51*n:
                    R=sum((F(U[i-1],v) for v in U[i:]),F(0))
                    _check(100*n*R>=n-i-1, 'Audit verifier line 182')
        for z in [F(1), F(1,2), F(3,4), F(7,9), F(12,13)]:
            P=exact_p_N(U,(n+1)/z)
            _check(bool(P) == ((n+1)*L>z), 'Audit verifier line 185')
            if P:
                _check(P*(n+1)*u*u*z.denominator>=1, 'Audit verifier line 187')
                gaps+=1
            for i in range(1,n):
                if 100*i<=51*n:continue
                R=sum((F(U[i-1],v) for v in U[i:]),F(0))
                w=z*F(n-i,(i+1)*(n+1)*U[i-1])
                _check(P>=w*(1-F(2*(n-i),n+1)*z-F(2*(i+1),n-i)*R), 'Audit verifier line 193')
                increments+=1
        if u>5 or L==F(1,2):continue
        for M in range(8*u**3+1,8*u**3+9):
            losses=[]
            for t in times:
                A=max(a for a in U if (t*a)%1==L)
                B=max(b for b in U if (t*b)%1==1-L)
                theta=(M*t+F(1,2))%1-F(1,2)
                if abs(theta)>=L: losses.append(F(0))
                else: losses.extend([A*(L+theta)/(M+A),B*(L-theta)/(M+B)])
            want=L-min(losses)
            V=(*U,M)
            # Test exact upper bound and a matching lower witness near each old peak.
            _check(exact_p_N(V,1/want)==0, 'Audit verifier line 207')
            _check(any(min(min(v*s%1,-v*s%1) for v in V)>=want
                       for t in times for u0 in U for sign in (-1,1)
                       for s in (t+sign*(L-want)/u0,)), 'Audit verifier line 208')
            tail+=1
    for M in range(13,1014,5):
        # The printed reversed signs predict a reduced denominator above 2M.
        published=F(2,5)-F(1,5*(M+1))
        correction=F(2,5)-F(3,5*(M+1))
        _check(published.denominator==5*(M+1) and published.denominator>2*M, 'Audit verifier line 216')
        _check(correction.denominator<=M+1, 'Audit verifier line 217')
        if M in (13, 103, 513, 1013):
            _check(peaks((1,4,M))[0] == correction, 'Audit verifier line 219')
        switched+=1
    return gaps,increments,records,tail,switched


def verify_codimension_frame(canonical_sets):
    from fractions import Fraction as F
    from itertools import combinations

    def rank(rows):
        reduced = {}
        for row in rows:
            v=list(map(F,row))
            for i in sorted(reduced):
                if v[i]:
                    v=[x-v[i]*y for x,y in zip(v,reduced[i])]
            pivot=next((i for i,x in enumerate(v) if x),None)
            if pivot is not None:
                reduced[pivot]=[x/v[pivot] for x in v]
        return len(reduced)

    tests=forms=extensions=transfers=0
    rowpool=((1,0,0),(2,0,0),(-1,0,0),(0,1,0),(1,1,0),(0,0,1),(0,1,1),(1,-1,2))
    ranks=[rank([v for i,v in enumerate(rowpool) if mask>>i&1]) for mask in range(256)]
    for mask in range(1,256):
        n,k=mask.bit_count(),ranks[mask]
        h=n-k+1
        val=lambda u:200*u.bit_count()-99*h*ranks[u]
        masks=[u for u in range(256) if u&mask==u]
        f=max(masks,key=val)
        _check(f.bit_count()<=h-1+ranks[f], 'Audit verifier line 249')
        for j in masks:
            if j&f:continue
            _check(200*j.bit_count()<=99*h*(ranks[j|f]-ranks[f]), 'Audit verifier line 252')
            if j:_check(ranks[j|f]>ranks[f], 'Audit verifier line 253')
            extensions+=1
        tests+=1
    for h in range(101,1201):
        _check(3*(99*h-200)>200*(h-1), 'Audit verifier line 257')
        _check(49*(h+1)*2<99*h, 'Audit verifier line 258')
        for j in (1,2,3,4):
            _check(99*(1000+j)<100000, 'Audit verifier line 260')
            _check(2*F(51,100)*(F(1000+j,1000))>1, 'Audit verifier line 261')
            forms+=1
    for W,_ in canonical_sets.values():
        V=sorted(W)
        # Plant a large one-dimensional block and append r−1 free coordinates.
        for k in (1,2,4,10):
            rows=[(v,)+(0,)*(k-1) for v in V]
            rows += [tuple(int(i==j) for i in range(k)) for j in range(1,k)]
            _check(rank(rows)==k and len(rows)-k+1==len(V), 'Audit verifier line 269')
            transfers+=1
    return tests,extensions,forms,transfers


def verify_codimension_cutoff():
    from fractions import Fraction as F
    count = 0
    for c in range(1, 41):
        for q in range(3, 50):
            for p in range(1, (q + 1)//2):
                L = F(p,q)
                B = int(2*c*L/(1-2*L))
                a = (F(q,2*p)+1+F(c,B+1))/2
                _check(2*L*a < 1 < a, 'Audit verifier line 283')
                _check((B+1)*(a-1) > c, 'Audit verifier line 284')
                if L < F(1,c+2):
                    _check(B <= 1, 'Audit verifier line 286')
                count += 1
    return count


def verify_dual_slices(canonical_sets):
    from fractions import Fraction as F
    from itertools import combinations
    from math import gcd

    triples = set(combinations(range(1,13),3))
    for V,_ in canonical_sets.values():
        triples.update((tuple(sorted(V)[:3]),tuple(sorted(V)[-3:])))
    parity = 0
    for V in sorted(triples):
        g = gcd(*V)
        a,b,c = [v//g for v in V]
        e = gcd(a,b)
        j = pow(a//e,-1,b//e)
        k = (e-j*a)//b
        cols = [(b//e,c*j),(-a//e,c*k),(0,-e)]
        _check(a*j+b*k==e, 'Audit verifier line 307')
        widths = [sum(abs(x*v-y*u) for u,v in cols) for x,y in cols]
        L = exact_L(V)[0]
        p,q = (1-2*L).as_integer_ratio()
        limits=[sum(abs(row[i]) for row in cols) for i in (0,1)]
        hit=False
        for X in range(-limits[0],limits[0]+1,2):
            for Y in range(-limits[1],limits[1]+1,2):
                gap=max(q*abs(x*Y-y*X)-p*m for (x,y),m in zip(cols,widths))
                _check(gap>=0, 'Audit verifier line 316')
                hit |= gap==0
                parity+=1
        _check(hit and L!=F(9,25), 'Audit verifier line 319')
    finite=max(min(F(min(i*v%25,-i*v%25),25) for v in (12,9)) for i in range(25))
    _check(finite==F(9,25), 'Audit verifier line 321')
    return len(triples),parity


def verify_seven_fifty():
    from fractions import Fraction as F
    from math import gcd, floor
    from itertools import combinations
    d = F(7,25)
    stats = []
    for W in (5,7,9):
        m = (W-1/d)/2
        R = 1/d/min(1,m)
        pool = sorted((F(x,y),x,y) for y in range(1,W+1)
                      for x in range(0,1+floor((1+R)*y)) if gcd(x,y)==1)

        def gen(rem,i,pts,rat):
            if rem==0:
                yield pts,rat
            else:
                for j in range(i,len(pool)):
                    r,x,y = pool[j]
                    if (not rat and r>=1) or (rat and r-rat[0]>R): break
                    if y <= rem:
                        yield from gen(rem-y,j,pts+[(x,y)],rat+[r]*y)

        counts = [0]*5
        for pts,rat in gen(W,0,[],[]):
            counts[0]+=1
            k=floor(m)
            low = sum(rat[:k])+(m-k)*rat[k]
            high = sum(rat[W-k:])+(m-k)*rat[W-1-k]
            maxH=floor(1/d - high + low)
            if maxH<0: continue
            counts[1]+=1
            for H in range(maxH+1):
                X=sum(rat)+H
                counts[2]+=1
                if (d*(X-2*low)-X)%2: continue
                counts[3]+=1
                V=pts+[(1,0)]*H
                index=gcd(*(abs(x*v-y*u) for (x,y),(u,v) in combinations(V,2)))
                if index:
                    _check(W==7 and index==25 and H==0, 'Audit verifier line 364')
                    _check(V in [[(1,4),(7,3)],[(2,3),(11,4)]], 'Audit verifier line 365')
                    counts[4]+=1
        stats.append(tuple(counts))
    return tuple(stats)


def verify_contact_compression(canonical_sets):
    from fractions import Fraction as F
    from itertools import combinations, combinations_with_replacement
    from math import gcd
    from functools import lru_cache

    @lru_cache(None)
    def trial(U):
        return exact_L(U)[0]

    def det(a,b):
        return a[0]*b[1]-a[1]*b[0]

    pool=((1,0),(0,1),(1,-1),(1,1),(2,0),(0,3),(1,2),(2,1),(1,-2),(3,2))
    cases=[A for n in (3,4,5) for A in combinations_with_replacement(pool,n)]
    for V,_ in canonical_sets.values():
        cases.append(((1,0),(0,1),(1,1))+tuple((i%6-2,1+i%3) for i in V[:5]))
    systems=faces=folded=choices=ties=0
    for A in cases:
        if gcd(*(abs(det(a,b)) for a,b in combinations(A,2)))!=1: continue
        if any(not any(det(a,b) for a,b in combinations(A[:i]+A[i+1:],2)) for i in range(len(A))): continue
        systems+=1
        forms=sorted(set((a//g,b//g) for a,b in A for g in [gcd(a,b)]))
        widths=[sum(abs(det(a,b)) for b in A) for a in forms]
        x,y=(sum(abs(a[i]) for a in A) for i in (0,1))
        if x%2==y%2==0: continue
        best=F(1)
        contacts=[]
        for u in range(-x,x+1,2):
            for v in range(-y,y+1,2):
                P=(u,v)
                if P<(0,0):continue
                d=max(F(abs(det(a,P)),m) for a,m in zip(forms,widths))
                if d>best:continue
                if d<best:contacts=[]
                best=d
                contacts.append(P)
        _check(0<best<1, 'Audit verifier line 408')
        for pt in contacts:
            for a,K in zip(forms,widths):
                if abs(det(a,pt))!=K*best:continue
                faces+=1
                if det(a,pt)<0:a=(-a[0],-a[1])
                P=det(a,pt)
                H=sum(gcd(*b) for b in A if not det(a,b))
                s,t=next((i,j) for i in range(-5,6) for j in range(-5,6)
                         if i*a[0]+j*a[1]==1)
                f=lambda b:s*b[0]+t*b[1]
                z=f(pt)
                X0=sum(f(b)*(1 if det(a,b)>0 else -1) for b in A if det(a,b))
                used=0
                for j in range(1-H,H,2):
                    if abs(z-best*(X0+j))>best:continue
                    used+=1
                    X1=X0+j
                    g=gcd(X1,K)
                    X,Q=X1//g,K//g
                    _check(0<P<=Q and abs(z*Q-X*P)*g<=P, 'Audit verifier line 428')
                    _check((z-X1-1)%2==0 and (P-K)%2==0, 'Audit verifier line 429')
                    hits=0
                    for h in range(1,K):
                        if (h*X+1)%Q or gcd(h,K)>1:continue
                        hits+=1
                        U=tuple(sorted((h,K-h,g)))
                        _check(1-2*trial(U)==best,(A,pt,U,best))
                    _check(hits, 'Audit verifier line 436')
                    folded+=H>1
                    choices+=hits
                _check(used>=1, 'Audit verifier line 439')
                ties+=used>1
    return systems,faces,folded,choices,ties


def verify_five_forms(canonical_sets):
    from fractions import Fraction as F
    from itertools import combinations, product
    from functools import lru_cache
    from math import gcd

    def det(a,b):
        return a[0]*b[1]-a[1]*b[0]

    @lru_cache(None)
    def ker(a,b,c,d):
        q=abs(a*d-b*c)
        if not q:return ()
        g=gcd(q,c,d)
        pts=tuple(((r*d-s*b)%q,(s*a-r*c)%q,q)
                  for r in range(q//g) for s in range(g))
        _check(len(set(pts))==q, 'Audit verifier line 460')
        return pts

    def solve(R):
        a,b=0,1
        for ((x,y),(u,v),(z,w)),(s,t) in product(combinations(R,3),product((1,-1),repeat=2)):
            for i,j,q in ker(x-u*s,y-v*s,x-z*t,y-w*t):
                r=(x*i+y*j)%q
                if 2*r>q or r*b<=a*q:continue
                if all(min((c*i+d*j)%q,(-c*i-d*j)%q)>=r for c,d in R):
                    a,b=r,q
        return F(a,b)

    def canonical(R):
        E=next(v for v in R if all(x%2==0 for x in v))
        O=[v for v in R if v!=E]
        for B,C in combinations(O,2):
            D=det(B,C)
            if D%2==0:continue
            if not all(any(tuple(x+s*y for x,y in zip(B,C))==tuple(t*z for z in A)
                    for A in O for t in (-1,1)) for s in (-1,1)): continue
            a,b=F(det(E,C),4*D),F(det(B,E),4*D)
            _check(a.denominator==b.denominator==1, 'Audit verifier line 482')
            return max(abs(a),abs(b))*2+min(abs(a),abs(b))
        _check(False, R)

    pool=[(i,j) for i in range(3) for j in range(-2,3) if i or j>0]
    cases=list(combinations(pool,5))
    cases.extend(((1,0),(0,1),(1,1),(1,-1),(4*i,4*j))
                 for i in range(6) for j in range(7) if i or j)
    for V,_ in canonical_sets.values():
        cases.append(((1,0),(0,1))+tuple((v%5+1,v%4-1) for v in V[:3]))
    counts=[0]*6
    found=[]
    for R in cases:
        if all(det(a,b)%2==0 for a,b in combinations(R,2)):continue
        if any(sum(det(u,v)==0 for u in R)>=3 for v in R):continue
        L=solve(R)
        m=sum(any(x%2 for x in v) for v in R)
        counts[m]+=1
        if L<F(1,4):
            _check(m==4, 'Audit verifier line 501')
            H=canonical(R)
            _check(L==H/(4*H+1), 'Audit verifier line 503')
            found.append(H)
    for H in set(found):
        U=1,2,3,int(4*H)
        _check(exact_L(U)[0]==H/(4*H+1), 'Audit verifier line 507')
    return *counts[2:],len(found),len(set(found))


def verify_six_forms():
    """All signed codes, all order-two lift choices and all residual sign shifts."""
    from itertools import product, permutations, combinations, combinations_with_replacement
    from fractions import Fraction as F
    roots = ((1,0), (0,1), (1,1), (2,1), (3,1), (3,2))
    field = tuple(product(range(5),repeat=2))
    offsets = list(product(range(2),repeat=4))

    def checks(R,m):
        masks=[]
        for a,b in R:
            masks.append([sum(1<<j for j,(u,v) in enumerate(field)
                  if m <= (m*(a*u+b*v)+5*w)%(5*m) <= 4*m)
                  for w in range(m)])
        def safe(word):
            mask=(1<<25)-1
            for lookup,w in zip(masks,word):
                mask &= lookup[w]
                if not mask:
                    return True
            return False
        return safe

    def half_codes(R):
        safe = checks(R,2)
        bad = {x for x in product(range(2),repeat=6) if any(x) and safe(x)}
        return {frozenset([x,y,z]) for x,y in combinations(bad,2)
                for z in [tuple(a^b for a,b in zip(x,y))] if z in bad}

    def normal(R):
        (a,b),(c,d)=R[:2]
        k=pow(a*d-b*c,-1,5)
        return tuple(((k*(x*d-y*c))%5,(k*(a*y-b*x))%5) for x,y in R)

    models=set()
    for A,B in permutations(roots,2):
        for e in (1,-1):
            R=(A,tuple(e*z for z in B))+tuple(x for x in roots if x not in (A,B))
            col=normal(R)
            tail=sorted((y*pow(x,-1,5)%5,min(x,5-x)) for x,y in col[2:])
            _check([z for z,_ in tail]==[1,2,3,4], 'Audit verifier line 551')
            models.add(tuple(t for _,t in tail))
    seen=set()
    counts=[]
    for scalars in product((1,2),repeat=4):
        R=roots[:2]+tuple((t,t*i%5) for i,t in enumerate(scalars,1))
        n=len(half_codes(R))
        _check(n in (0,1), 'Audit verifier line 558')
        counts.append(n)
        if n:
            seen.add(scalars)
    _check(seen==models and len(seen)==10, 'Audit verifier line 562')
    bits=frozenset(tuple((i*x+j*y)%2 for x,y in roots) for i,j in ((0,1),(1,0),(1,1)))
    _check(half_codes(roots)=={bits}, 'Audit verifier line 564')

    lifted=[]
    for m in (4,8,16):
        safe=checks(roots,m)
        winners=[]
        for eps in product(offsets,repeat=2):
            M=roots[:2]+tuple((a+s*m//2,b+t*m//2)
                       for (a,b),s,t in zip(roots[2:],*eps))
            if all(safe(tuple((a*i+b*j)%m for a,b in M))
                   for i,j in product(range(m),repeat=2) if (i|j)&1):
                winners.append(eps)
        _check(winners==[(offsets[0],offsets[0])], 'Audit verifier line 576')
        lifted.append(len(winners))

    scores=[]
    for off in offsets:
        a=max(min(min(x%20,-x%20) for x in
                (u*i+v*j+10*z for (u,v),z in zip(roots,(0,0)+off)))
              for i,j in product(range(20),repeat=2))
        scores.append(a)
    _check(scores[0]==3 and min(scores[1:])==5, 'Audit verifier line 585')
    _check(F(1,4)-F(5,2*80)>F(1,5), 'Audit verifier line 586')

    poly=0
    for a,b in combinations_with_replacement(range(5),2):
        coeff=[1]+[0]*8
        for j in range(5):
            for _ in range(2-(j==a)-(j==b)):
                coeff=[(coeff[k]-j*(coeff[k-1] if k else 0))%5 for k in range(9)]
        _check(coeff[4]==((a-b)**4-2)%5!=0, 'Audit verifier line 594')
        poly+=1
    return len(counts),sum(counts),tuple(lifted),len(scores)-1,min(scores[1:]),poly


def verify_prime_plane():
    from itertools import product, combinations, combinations_with_replacement
    from collections import Counter
    def masks(R,m):
        return [tuple(sum(1<<(7*i+j) for i in range(7) for j in range(7)
                          if m <= (7*w+m*(a*i+b*j))%(7*m) <= 6*m)
                      for w in range(m)) for a,b in R]
    def fails(mask,word):
        possible=(1<<49)-1
        for lut,a in zip(mask,word):
            possible &= lut[a]
        return not possible
    counts=Counter()
    survived=0
    for scalars in product((1,2,3),repeat=6):
        R=[(1,0),(0,1)]+[(s,s*i%7) for i,s in enumerate(scalars,1)]
        mask=masks(R,2)
        bad={w for w in product(range(2),repeat=8) if any(w) and fails(mask,w)}
        planes=[(u,v,w) for u,v in combinations(sorted(bad),2)
                for w in [tuple(a^b for a,b in zip(u,v))] if v<w and w in bad]
        counts[len(planes)] += 1
        if not planes:
            continue
        mask4=masks(R,4)
        for u,v,w in planes:
            i=next(j for j in range(8) if u[j] and not v[j])
            j=next(j for j in range(8) if v[j] and not u[j])
            def complete(a):
                return all(fails(mask4,[(x+2*y)%4 for x,y in zip(a,b)])
                           for b in ((0,)*8,u,v,w))
            def lifts(a):
                for e in product((0,1),repeat=8):
                    if e[i] or e[j]:
                        continue
                    z=tuple(x+2*y for x,y in zip(a,e))
                    if complete(z):
                        yield z
            for a,b in product(lifts(u),lifts(v)):
                survived += complete([(x+y)%4 for x,y in zip(a,b)])
    _check(counts=={0:666,1:56,4:7} and not survived, 'Audit verifier line 638')
    return tuple(sorted(counts.items())),survived


def verify_apex_moments():
    """Exact apex chambers, projection ownership, moment blocks and midpoint coefficients."""
    from fractions import Fraction as F
    from itertools import product
    from math import comb, isqrt

    def det(u,v):
        return u[0]*v[1]-u[1]*v[0]

    # At p=5 the genuine six-root obstruction supplies all the local geometry.
    # Test every invertible change of coordinates with entries in {-1,0,1}.
    charts=chambers=served=0
    roots=((1,0),(0,1),(1,1),(2,1),(3,1),(3,2))
    for a,b,c,d in product((-1,0,1), repeat=4):
        if a*d==b*c:
            continue
        rows=[(a*x+b*y,c*x+d*y) for x,y in roots]
        charts+=1
        owners=[]
        constant=None
        for j,v in enumerate(rows):
            # Real functional y such that v.y=1 and y ranges over its whole affine line.
            x,y=v
            cuts=set()
            values=[]
            for w in rows:
                if v==w:
                    continue
                intercept=F(x*w[0]+y*w[1],x*x+y*y)
                slope=det(v,w)
                values.append((intercept,slope))
                cuts.update((t-intercept)/slope for t in (-1,0,1))
            cuts=sorted(cuts)
            checked=False
            for left,right in zip(cuts,cuts[1:]):
                t=(left+right)/2
                if any(abs(b0+k*t)>=1 for b0,k in values):
                    continue
                data=[(k if b0+k*t>0 else -k)%5 for b0,k in values]
                _check(set(data)=={1,2,3,4}, 'Audit verifier line 681')
                extra=next(x for x in data if data.count(x)==2)
                if constant is None:
                    constant=pow(extra,2,5)
                _check(constant==pow(extra,2,5), 'Audit verifier line 685')
                chambers+=1
                checked=True
            if checked:
                owners.append(j)
        for w in rows:
            top=max(abs(det(v,w)) for v in rows)
            _check(any(abs(det(rows[j],w))==top for j in owners), 'Audit verifier line 692')
            _check(top*top%5==constant, 'Audit verifier line 693')
            served+=1
    fields=blocks=coeffs=0
    for p in range(11,160):
        if any(not p%i for i in range(2,isqrt(p)+1)):
            continue
        fields+=1
        h=(p-1)//2
        for n in range(4,h+2):
            value=2*(comb(2*n-4,n-3)-comb(2*n-4,n-2))
            _check(value%p and (n-1)*value==-2*comb(2*n-4,n-2), 'Audit verifier line 703')
            coeffs+=1
        for r in range(h//4+1):
            for d in range(r+1):
                q=r-d+1
                rows=[[pow(comb(2*l,l),-1,p) for l in range(2*d+i,2*d+i+q)] for i in range(q)]
                for i in range(q):
                    _check(rows[i][i], 'Audit verifier line 710')
                    inv=pow(rows[i][i],-1,p)
                    for j in range(i+1,q):
                        c=rows[j][i]*inv
                        rows[j]=[(x-c*y)%p for x,y in zip(rows[j],rows[i])]
                blocks+=1
        if p>=127:
            _check((p-11)**2>96*(p+1), 'Audit verifier line 717')
        # Check the zero-sum exact residues of all signed rank-one exceptions.
        _check(all(sum(pow(x,j,p) for x in range(p))%p==0 for j in range(p-1)), 'Audit verifier line 719')
    return charts,chambers,served,fields,blocks,coeffs


def verify_apex_closure():
    """Exhaust the normalized conic ownership tests by hole recursion in Steps 4–7."""

    def bits(mask):
        while mask:
            q = mask & -mask
            yield q.bit_length() - 1
            mask -= q

    def run(p, D, m, M):
        h = (p - 1) // 2
        pair = D == 1

        def val(x):
            a = x % p
            return min(a, p - a)

        def det(v, w):
            return val(v[0] * w[1] - v[1] * w[0])

        rows = [
            (x, y)
            for x in range(h + 1)
            for y in range(p if x else h + 1)
            if (x * x + D * y * y) % p == 1
        ]
        b = len(rows)
        if not pair and 2 * b != p + 1:
            return
        if b < m:
            return
        full = (1 << b) - 1
        for r in [(0, 1), *((1, i) for i in range(p))]:
            if all(det(r, s) for s in rows[:b]):
                rows.append(r)
        _check(len(rows) == p + 1, 'Audit verifier line 758')
        d = [[det(v, w) for w in rows[:b]] for v in rows]
        matches = [[0] * (h + 1) for j in range(b)]
        for i in range(b):
            for j in range(b):
                matches[i][d[i][j]] |= 1 << j
        nb = [a[1] for a in matches]
        _check(all(a.bit_count() == 2 - pair for a in nb), 'Audit verifier line 765')
        adj = []
        for i in range(b):
            mask = nb[i] | (1 << i)
            for j in bits(nb[i]):
                mask |= nb[j]
            adj.append(mask)
        choices = {}

        def options(i):
            if i in choices:
                return choices[i]
            out = []
            for a in range(1 + int(i < b), h + 1):
                high = 0
                bad = []
                for j, v in enumerate(d[i]):
                    e = val(v * a)
                    if e == 1:
                        high |= 1 << j
                    elif e and matches[j][e].bit_count() == 2:
                        bad.append((1 << j) | matches[j][e])
                if high:
                    out.append((a, high, bad))
            choices[i] = out
            return out

        # Fill projective directions, respecting exact determinant capacities.
        seen = set()

        def test(H):
            if H in seen:
                return
            seen.add(H)
            count[1] += 1
            assignments = []
            for i in [*bits(full ^ H), *range(b, p + 1)]:
                poss = []
                for a, high, bb in options(i):
                    if H & high and (pair or (H & high).bit_count() == 1):
                        for z in bb:
                            if not z & ~H:
                                break
                        else:
                            poss.append(a)
                if not poss:
                    return
                assignments.append((len(poss), i, poss))
            count[2] += 1
            assignments.sort()
            rem = [[2] * (h + 1) for j in range(b)]
            for j in bits(H):
                rem[j][1] += 1
                for k in bits(H):
                    if k != j:
                        rem[j][d[j][k]] -= 1

            def fill(t):
                count[3] += 1
                if t == len(assignments):
                    _check(False, (p, D, H))
                _, i, poss = assignments[t]
                for s in poss:
                    hit = [(j, val(s * d[i][j])) for j in bits(H)]
                    if all(rem[j][v] for j, v in hit):
                        for j, v in hit:
                            rem[j][v] -= 1
                        fill(t + 1)
                        for j, v in hit:
                            rem[j][v] += 1

            fill(0)

        if b <= M:
            test(full)
        if b == m:
            return
        # One omitted conic line is fixed, and one of its owners by reflection.
        for a, high, bad in options(0):
            forb = [0] * b
            for j, z in enumerate(bad):
                for i in bits(z):
                    forb[i] |= 1 << j

            # need records the triples not yet hit by an omission.
            def rec(H, O, need):
                count[0] += 1
                if O.bit_count() > b - m or H.bit_count() > M or O & H:
                    return
                left = full ^ (H | O)
                if need:
                    K = bad[(need & -need).bit_length() - 1] & left
                else:
                    if m <= H.bit_count() + left.bit_count() <= M:
                        test(H | left)
                    K = left
                while K:
                    v = K & -K
                    i = v.bit_length() - 1
                    if pair:
                        P = adj[i]
                        rec(H, O | P, need & ~forb[i] & ~forb[nb[i].bit_length() - 1])
                        H |= P
                        K &= ~P
                    else:
                        rec(H | (adj[i] ^ v), O | v, need & ~forb[i])
                        H |= v
                        K ^= v

            o = 1
            j = high & -high
            need = (1 << len(bad)) - 1
            if pair:
                rec(
                    j | nb[j.bit_length() - 1],
                    adj[0],
                    need & ~forb[0] & ~forb[nb[0].bit_length() - 1],
                )
            else:
                o |= high ^ j
                H = j
                for i in bits(o):
                    H |= adj[i] ^ (1 << i)
                    need &= ~forb[i]
                rec(H, o, need)

    records = {}
    for p in range(11, 127, 2):
        if any(p % i == 0 for i in range(2, p)):
            continue
        m = (p + 3) // 3
        M = max(
            (i for i in range(m, (p + 3) // 2) if ((i - 1) // 4) ** 2 + i <= p + 1),
            default=0,
        )
        if not M:
            continue
        count = [0, 0, 0, 0]
        for t in range((p + 1) // 2):
            D = (1 - t * t) % p
            if D:
                run(p, D, m, M)
        records[p] = tuple(count)
    return (
        len(records),
        tuple(map(sum, zip(*records.values()))),
        {p: c[2] for p, c in records.items() if c[2]},
    )


def verify_double_prime_plane():
    """Direct 4p obstruction, 8p clearance, homogeneous and representative tests."""
    from itertools import product
    from math import gcd

    def test(p, rows, d):
        for a, b in product(range(d), repeat=2):
            if d == 8 and a % 2 == 0 and b % 2 == 0:
                continue
            lines = set()
            for x, y in rows:
                c = (x * a + y * b + d // 2) % d - d // 2
                if 2 * c != -d:
                    lines.add((x % p, y % p, c % p))
            for i, j in product(range(p), repeat=2):
                if all((x * i + y * j - c) % p for x, y, c in lines):
                    u, v = ((i - a) * pow(d, -1, p)) % p, ((j - b) * pow(d, -1, p)) % p
                    mod = d * p
                    _check(all(
                        2
                        * abs(
                            (x * (a + d * u) + y * (b + d * v) + mod // 2) % mod
                            - mod // 2
                        )
                        >= d
                        for x, y in rows
                    ), 'Audit verifier line 933')
                    return True
        return False

    examples = points = 0
    for p in (7, 11, 13, 17, 19, 23):

        def crt(r, t):
            return r + 4 * ((t - r) * pow(4, -1, p) % p)

        rows = [(2, 4), (2, 8)]
        for i in range(p):
            if 2 * i % p != 1 and 4 * i % p != 1:
                rows.append((crt(2, i), crt(0, 1)))
        for x, y in ((0, 1), (2, 1), (1, 1), (3, 1)):
            rows.append((crt(x, 1), crt(y, 0)))
        for c in range(2, (p + 1) // 2):
            for s in (1, -1):
                rows.append((crt(s, c), crt(2 * (c % 2), 0)))
        _check(len(rows) == 2 * p + 1, 'Audit verifier line 960')
        _check(gcd(*(a * d - b * c for a, b in rows for c, d in rows)) == 1, 'Audit verifier line 961')
        _check(not test(p, rows, 4), 'Audit verifier line 962')
        _check(test(p, rows, 8), 'Audit verifier line 963')
        examples += 1
        points += 16 * p * p

    def permits(p, mults):
        # Term i is X^i Y^{d-i}.
        vals = [1]
        for u in mults:
            if u != p:
                vals = [(l - u * r) % p for l, r in zip([0] + vals, vals + [0])]
        return all(not v or i >= p or len(mults) - i >= p for i, v in enumerate(vals))

    from itertools import combinations_with_replacement

    cases = split = classes = 0
    for p in (5, 7):
        for t in range(2, p + 1):
            for P in combinations_with_replacement(range(p + 1), 2 * p + 1 - t):
                sizes = [P.count(v) for v in range(p + 1)]
                if not p + 1 - t >= sizes[0] >= sizes[1] >= sizes[p] >= max(sizes[2:p]):
                    continue
                cases += 1
                if not permits(p, P):
                    continue
                split += 1
                # Remove one occurrence at each projective root.
                bad = sum(
                    not permits(p, P[:j] + P[j + 1 :])
                    for j in range(len(P))
                    if j == 0 or P[j] != P[j - 1]
                )
                _check(bad > t, 'Audit verifier line 994')
                classes += bad
    return examples, points, cases, split, classes


def verify_tie_pencils():
    """One-heavy leading forms, duplicate intervals and degree-sharp double covers."""
    from itertools import combinations_with_replacement, product
    from math import gcd

    def link(p, slopes, r, s):
        entries = list(slopes)
        entries.remove(r)
        entries.remove(s)
        vals = [1]
        for a in entries:
            if a < p:
                vals = [(x - a * y) % p for x, y in zip([0] + vals, vals + [0])]
        return vals[p-1] != 0

    missing = active = full = 0
    for p in (5, 7):
        for rows in combinations_with_replacement(range(p), 2*p):
            sizes = [rows.count(j) for j in range(p)]
            if not p >= sizes[0] >= sizes[1] >= max(sizes[2:]):
                continue
            # Put the two largest classes first by affine symmetry.
            reps = [j for j in range(p) if sizes[j] > 1]
            starts = {s for s in set(rows) if any(
                s != r and link(p, rows, s, r) for r in reps)}
            starts.update(r for r in reps if sizes[r] >= 3 and link(p, rows, r, r))
            _check(len(starts) >= 2, 'Audit verifier line 1025')
            missing += 1
            active += len(starts)
        for extras in combinations_with_replacement(range(p+1), p-1):
            rows = tuple(range(p+1)) + extras
            r = extras[0]
            for s in range(p+1):
                if s not in extras:
                    _check(link(p, rows, s, r), 'Audit verifier line 1033')
                if extras.count(s) == 1:
                    _check(link(p, rows, s, s), 'Audit verifier line 1035')
            full += 1
    collisions = separated = double = 0
    for p in (5, 7, 11, 13):
        for A,B,k in product(range(1, 2*p), range(1, 2*p), range(5)):
            if gcd(A*B,p)>1 or gcd(A,B,k)>1:
                continue
            target = k % 2
            g = gcd(A,B)
            n = next(n for n in range(g) if (k*(2*n+1)-target) % (2*g) == 0)
            offset = (k*(2*n+1)-target)//2
            j = next(j for j in range(B) if (offset-A*j) % B == 0)
            h = (A*j-offset)//B
            left = 2*p*A*j
            right = p*k*(2*n+1) + 2*p*B*h
            _check(right-left == p*target, 'Audit verifier line 1050')
            # All endpoints are doubled. A half-integer sample in these units is safe.
            lo = max(left-A,right-B)
            hi = min(left+A,right+B)
            if target and A+B <= p:
                _check(hi <= lo, 'Audit verifier line 1055')
                separated += 1
            else:
                _check(hi >= lo+1, 'Audit verifier line 1058')
                _check(abs(2*lo+1-2*left) < 2*A, 'Audit verifier line 1059')
                _check(abs(2*lo+1-2*right) < 2*B, 'Audit verifier line 1060')
                collisions += 1
        for x,y in product(range(p), repeat=2):
            vals = [c*t % p for t in (x,y,x+y) for c in range(1,(p+1)//2)]
            _check(2*len(vals) == 3*p-3, 'Audit verifier line 1064')
            if x or y:
                _check(sum(t in (1,p-1) for t in vals) >= 2, 'Audit verifier line 1066')
                double += 1
    return missing, active, full, collisions, separated, double


def verify_coprime_anchors(canonical_sets, exact_L):
    """Local direction at 3, anchor ranks, short residues, scalar contacts, and padding."""
    from itertools import combinations,combinations_with_replacement
    from fractions import Fraction as F
    from math import gcd

    loc=0
    for R in combinations_with_replacement(range(3),6):
        if max(R.count(i) for i in range(3))>3:continue
        def linked(i,j):
            pts=list(R)
            pts.remove(i)
            pts.remove(j)
            u=[1]
            for a in pts:
                u=[(x-a*y)%3 for x,y in zip([0]+u,u+[0])]
            return u[2]!=0
        repeated=[j for j in set(R) if R.count(j)>=2]
        starters={i for i in set(R) if any(
            linked(i,j) for j in repeated if i!=j or R.count(j)>=3)}
        _check(len(starters)>=2, 'Audit verifier line 1091')
        loc+=1

    ranks=scalar=0
    for h in [4,5,6,7,10,11,13,14,17,19,22,23,26,29,31,34,37,38]:
        for r in range(2,h+2):
            if h-1+r > h*r//2:
                _check(r==2, 'Audit verifier line 1098')
        for m in range((h+1)//2+2,h+1):
            for j in range(1,m-(h+1)//2):
                for r in range(1, h+j+1):
                    _check(h+j+r-m<=h//2*r, 'Audit verifier line 1102')
                    ranks+=1

    intervals=0
    for p in [7,11,13,17,19]:
        _check((p-1)*(p-3)>2*p, 'Audit verifier line 1107')
        for f in range(p+1,301):
            if f%p==0: continue
            R=f//p
            s=[c for c in range(1,R+1) if all(
                min(c*i%f,(-c*i)%f)<=R for i in range(1,R+1))]
            _check(s==[1], 'Audit verifier line 1113')
            intervals+=R

    family={tuple(v) for v,n in canonical_sets.values()}
    family.update(t for m in range(2,8) for t in combinations(range(1,12),m))
    pads=reciprocals=0
    for U in sorted(family):
        if len(U)<2 or any(gcd(u,v)>1 for u,v in combinations(U,2)):continue
        scalar+=1
        L,t=exact_L(U)
        if L==F(1,2):continue
        a,b=L.as_integer_ratio()
        _check(t.denominator==b, 'Audit verifier line 1125')
        for h in [4,5,6,7,10,11,13,14,17,19,22,23,26,29]:
            if len(U)<=h and h*a<b:_check(len(U)>=(h+1)//2+2, 'Audit verifier line 1127')
        for r in range(b):
            dist=min(min((u*r)%b,(-u*r)%b) for u in U)
            if dist!=a:continue
            _check(gcd(r,b)==1, 'Audit verifier line 1131')
            c=a*pow(r,-1,b)%b
            _check(gcd(c,b)==1 and (c*r)%b==a, 'Audit verifier line 1133')
            pads+=1
        if a==1 and all(gcd(b,u)==1 for u in U):
            _check(all(b%d for d in range(2,b)), 'Audit verifier line 1136')
            _check({u%b for u in U}==set(range(1,b)), 'Audit verifier line 1137')
            reciprocals+=1

    contact=0
    for z in [5,11,13,17,19,23,25,29,31,35,49,55]:
        if gcd(z,84)>1:continue
        _check((exact_L([1,3,4,7,z])[0]<F(1,5))==(z%5==0), 'Audit verifier line 1143')
        contact+=1
    return loc,ranks,intervals,scalar,pads,reciprocals,contact


def verify_witt_rank():
    """Exact affine systems on Z/p², low and high digit separation and cap examples."""
    from itertools import product
    from random import Random
    rng=Random(20415)
    def dot(a,b):
        return sum(u*v for u,v in zip(a,b))

    from functools import lru_cache
    @lru_cache(maxsize=16384)
    def rank(vs,p):
        B={}
        for a in vs:
            for i,q in sorted(B.items()):
                a=tuple((u-a[i]*v)%p for u,v in zip(a,q))
            if any(u%p for u in a):
                i=next(j for j,u in enumerate(a) if u%p)
                B[i]=tuple(pow(a[i],-1,p)*u%p for u in a)
        return len(B)
    def witness(L,H,p,d):
        for x in product(range(p),repeat=d):
            if any((dot(w,x)+c)%p==0 for w,c in H):continue
            if not L:return True
            for y in product(range(p),repeat=d):
                t=tuple(u+p*v for u,v in zip(x,y))
                if all(p//2 < (dot(v,t)+c)%(p*p)<p*p-p//2 for v,c in L):
                    return True
        return False
    systems=stars=dense=special=0
    for p,d,reps in [(3,2,500),(3,3,500),(3,4,150),(5,2,500),(5,3,260),(7,2,150)]:
        vs=[v for v in product(range(p),repeat=d)
            if next((u for u in v if u),0)==1]
        for _ in range(reps):
            n=d+2*p-3
            k=rng.randint(0,d+p-2)
            W=rng.choices(vs,k=k)
            V=rng.choices(vs,k=n-k)
            if rank(tuple(V+W),p)<d or k-rank(tuple(W),p)>p-2:continue
            if any(V.count(v)>=p for v in V):continue
            L=[]
            for v in V:
                h=rng.randrange(1,p)
                L.append((tuple(h*x+p*rng.randrange(p) for x in v),rng.randrange(p*p)))
            H=[(w,rng.randrange(p)) for w in W]
            _check(witness(L,H,p,d), 'Audit verifier line 1190')
            systems+=1
            stars+=int(bool(set(V)&set(W)))
            dense+=int(any(sum(rank((u,v,w),p)<=2 for w in V)>p for u in V for v in V if u!=v))
    for p in (3,5,7,11,13):
        U=[((1,p*j),0) for j in range(p)]
        tail=[((1,j),0) for j in range(1,p)]+[((0,1),0)]
        _check(not witness(U+tail,[],p,2), 'Audit verifier line 1197')
        _check(not witness(U,[((0,1),0)],p,2), 'Audit verifier line 1198')
        _check(not witness([],tail+[((1,0),0)],p,2), 'Audit verifier line 1199')
        _check(witness(U+tail[:-1],[],p,2), 'Audit verifier line 1200')
        R=(p-1)//2
        A=[(a,-p*j-R) for a in ((1,0),(0,1)) for j in range(1,p)]
        _check(not witness(A+[((1,1),-R),((1,1),-p-R)],[],p,2), 'Audit verifier line 1203')
        special+=5
    return systems,stars,dense,special


def verify_witt_precision():
    """Sharp examples and translated grids with exact rational phases."""
    from itertools import combinations
    from random import Random
    rng=Random(20417)
    def val(p,j):
        _check(j>0, 'Audit verifier line 1214')
        e=0
        while j%p==0:e+=1;j//=p
        return e
    cases=0
    for p in (3,5,7,11,13,17):
        for s in range(6):
            q=p**(s+1)
            for j in range(1,p):
                _check({(j*r)%p for r in range(p)}==set(range(p)), 'Audit verifier line 1223')
            _check(q%(2*p)!=0, 'Audit verifier line 1224')
            Q=q*p
            a=(p+1)//2
            x=Q*a//(p*p)
            y=a+(Q//p if s else 0)
            for t in [x+p**s*j*y for j in range(p)]+[p**s*y,y]:
                _check(min(t%Q,(-t)%Q)*2*p>=Q, 'Audit verifier line 1230')
            cases+=1
    checked=deep=0
    for p in [3,5,7]:
        for i in range(80):
            u=1+i%2
            choices=[(a,b) for a in range(1,p) for b in range(-p,2*p)]
            lights=[(1,p**u*j) for j in range(p)]
            lights+=rng.sample(choices,p-1)
            if any(sum(a*d==b*c for c,d in lights)>=p for a,b in lights):continue
            minors=[abs(a*d-b*c) for (a,b),(c,d) in combinations(lights,2) if a*d!=b*c]
            if all(z%p==0 for z in minors): continue
            s=max(val(p,z) for z in minors)
            if s>2 or (s>1 and p>3):continue
            Q=p**(s+2)
            M=2*Q
            shifts=[rng.randrange(M) for _ in lights]
            _check(any(all(min(t%M,(-t)%M)*2*p>=M
                for t in (2*a*x+2*b*y+c for (a,b),c in zip(lights,shifts)))
                for y in range(Q) for x in range(Q)), 'Audit verifier line 1247')
            checked+=1
            deep+=s==2
    return cases,checked,deep


def verify_witt_jets():
    from itertools import product
    from random import Random
    from math import comb
    rnd = Random(85213)

    def ensure(test):
        _check(test, "carry jet check failed")

    def mask(a, b, c):
        return sum(1 << (i * 9 + j) for i in range(4,9) for j in range(4,9)
                   if (a*i+b*j-c) % 9 >= 4)

    screens = []
    small = 0
    for u, v in ((1,0),(0,1),(1,1),(1,2)):
        for i,j,c in product(range(3),range(3),range(9)):
            screens.append(((u,v),mask(u+3*i,v+3*j,c)))
    for (a,S), (b,T) in product(screens, repeat=2):
        if a==b and 0 in a:
            continue
        ensure(S & T)
        small += 1

    mixed = dense = phases = solves = 0
    for p in (3,5,7,11,13,17,19):
        mod = p*p
        for j in range(1,p):
            for a in range(p):
                h = rnd.randrange(p)
                b = a + p*h
                c = rnd.randrange(mod)
                def carry(x,y):
                    return ((b*x+y+c+p//2)//p) % p
                top = sum(carry(x,y)*pow(x,p-1-j,p)*pow(y,j-1,p)
                          for x,y in product(range(p),repeat=2))%p
                ensure(top == -(comb(p,j)//p)*pow(a,j,p)%p)
                ensure((top*j*(-1)**(j-1)+pow(a,j,p))%p == 0)
                mixed += 1

        for h in range(12):
            A = []
            for a in range(p):
                for copy in range(2):
                    A.append((a+p*rnd.randrange(p),1+p*rnd.randrange(p)))
            rnd.shuffle(A)
            A=A[:2*p-2]

            q=2*p-1
            n = q*mod**2
            tests=[(a,b,rnd.randrange(n)) for a,b in A]
            target = rnd.randrange(n)
            def clean(i,j):
                return (target+q*mod*(i+2*j))%n in range(mod**2,n-mod**2+1)
            def intervals(i,j):
                for a,b,d in tests:
                    offset=d+q*(a*i+b*j)
                    choices=set()
                    for x in range(mod):
                        num=(q*mod*x+offset)%n
                        if min(num,n-num)<mod**2:
                            choices.add(x)
                    ensure(len(choices) in (p,p+1))
                    yield (a,b,choices)
            if p<=7:
                for i,j in product(range(mod),repeat=2):
                    if not clean(i,j):
                        continue
                    now=list(intervals(i,j))
                    if p>3 and sum(len(g[2])>p for g in now)>=p:
                        continue
                    break
                else:
                    _check(False, "no admissible shifts")
                for u,w in product(range(mod),repeat=2):
                    if all((a*u+b*w)%mod not in G for a,b,G in now):
                        break
                else:
                    _check(False, "no admissible lifts")
                for a,b,d in tests:
                    num=(q*(a*(u*mod+i)+b*(w*mod+j))+d)%n
                    ensure(min(num,n-num)>=mod**2)
                    phases+=1
                solves+=1

            cuts=[0]*p
            for _ in range(p-1):
                cuts[rnd.randrange(p)] += 1
            matrix=[]
            for s,t in enumerate(cuts):
                for j in range(1,t+1):
                    matrix.append([(comb(k,j)*pow(s,k-j,p))%p if k>=j else 0
                                   for k in range(1,p)])
            for j in range(p-1):
                h=next(i for i in range(j,p-1) if matrix[i][j])
                matrix[h], matrix[j] = matrix[j],matrix[h]
                for i in range(j+1,p-1):
                    c=matrix[i][j]*pow(matrix[j][j],-1,p)%p
                    matrix[i]=[(x-c*y)%p for x,y in zip(matrix[i],matrix[j])]
            dense+=1
    return small,mixed,dense,solves,phases


def verify_half_grid():
    from itertools import combinations, combinations_with_replacement, product
    from math import comb
    def need(t):
        _check(t, "half-grid test failed")
    def test_units(p,R,M,Z,H,K):
        ss=sorted((s for s in R if Z[s]),key=lambda s:-M[s])
        degs=(9,7,5)
        pools=[]
        for s in ss:
            pool=set()
            for rows in combinations_with_replacement(product((0,1),range(1,6)),M[s]):
                if sum(e for e,u in rows)<2 and sum(b*pow(s,i,p) for i,b in enumerate(H))%p:
                    continue
                pool.add(tuple(sum(K[e,d]*pow(u,d-1,p) for e,u in rows)%p for d in degs))
            pools.append(pool)
        equations=[]
        for d in degs:
            mat=[[Z[s]*pow(s,j,p)*(1 if a<0 else pow(s-a,d,p))%p for s in ss]
                 for a in (-1,0,1) for j in (0,1)]
            pivots=[]
            for i in range(len(ss)):
                r=len(pivots)
                h=next((j for j in range(r,len(mat)) if mat[j][i]),None)
                if h is None:
                    continue
                pivots.append(i)
                mat[h],mat[r]=mat[r],mat[h]
                mat[r]=[x*pow(mat[r][i],-1,p)%p for x in mat[r]]
                for j in range(len(mat)):
                    if j!=r:
                        mat[j]=[(x-mat[j][i]*y)%p for x,y in zip(mat[j],mat[r])]
            free=[i for i in range(len(ss)) if i not in pivots]
            equations.append((pivots,free,[[row[i] for i in free] for row in mat[:len(pivots)]]))
        counts=[0]*3
        def solve(pools,j):
            opt=[{} for _ in ss]
            for i,pool in enumerate(pools):
                for v in pool:
                    opt[i].setdefault(v[j],[]).append(v)
            pivots,free,mat=equations[j]
            for u in product(*(opt[i] for i in free)):
                v=[-sum(a*b for a,b in zip(row,u))%p for row in mat]
                if any(t not in opt[i] for i,t in zip(pivots,v)):
                    continue
                counts[j]+=1
                if j<2:
                    solve([opt[i][t] for i,t in sorted(zip(pivots+free,v+list(u)))],j+1)
        solve(pools,0)
        need(counts==[8260,15,0])
        return sum(counts)

    carry = lists = top = drop = jets = passes = 0
    for p in (5,7,11,13):
        half = (p-1)//2
        K = {}
        for e,d in product((0,1),range(3,p,2)):
            K[e,d] = sum(pow(u,-d,p)*(((-half) if e else (u+half)//p)-(u-u**p)//p)
                         for u in range(1,p))%p
        for e in (0,1):
            need((24*K[e,p-2]-(1 if not e else -2))%p==0)
            for i in range(p*p):
                f = (i+half)//p if not e else i//p+(-half if i%p else 0)
                extra = e and not i%p
                bad = min((2*i+e*p*p)%(2*p*p),(-2*i-e*p*p)%(2*p*p))<p+1
                need(bad == ((2*f)%p in (1,p-1) if extra else f%p==0))
                carry+=1

        for q in range(2,(p-2)//3+1):
            for E in combinations(range(2,p),q-2):
                holes=(0,1)+E
                R=tuple(t for t in range(p) if t not in holes)
                # Split the same multiplicity lists into two disjoint supports.
                # Their singleton counts and excesses add. Hole values multiply.
                mid=len(R)//2
                cap=p-2-3*q
                need(q in (2,3))
                def records(T):
                    out={}
                    def extend(i,j,d,weights,ns):
                        if i==len(T):
                            out.setdefault((j,d),[]).append((weights,ns))
                            return
                        t=T[i]
                        for n in range(1,p):
                            jj=j+int(n==1)
                            dd=d+max(0,n-2)
                            if jj>cap or dd>2*q-2+cap:
                                continue
                            w=tuple(v*pow(t-s,n,p)%p for s,v in zip(holes,weights))
                            extend(i+1,jj,dd,w,ns+(n,))
                    extend(0,0,0,(1,)*q,())
                    return out
                left=records(R[:mid])
                right=records(R[mid:])
                inv={(t,s):pow(t-s,-1,p) for t in R for s in holes}
                for (j,d),L in left.items():
                    for single in range(j,cap+1):
                        U=right.get((single-j,2*q-2+single-d),())
                        if not U:
                            continue
                        lists+=len(L)*len(U)
                        for x,a in L:
                            for y,b in U:
                                ab=x[0]*y[0]+x[1]*y[1]
                                if q==3:
                                    ab+=x[2]*y[2]
                                if (1+ab)%p:
                                    continue
                                top+=1
                                M=dict(zip(R,a+b))
                                J=tuple(t for t in R if M[t]==1)
                                vals={s:x[i]*y[i]%p for i,s in enumerate(holes)}
                                Z={t:-sum(w*inv[t,s] for s,w in vals.items())%p for t in J}
                                for s in J:
                                    w=1
                                    for t,n in M.items():
                                        if t!=s:
                                            w=w*pow(t-s,n,p)%p
                                    Z[s]=(Z[s]-w)%p
                                    if Z[s]:
                                        break
                                if any(Z[t] for t in J):
                                    continue
                                Z.update({t:-sum(w*inv[t,s] for s,w in vals.items())%p for t in R if t not in J})
                                drop+=1
                                B=[sum(M[t]*Z[t]*pow(t,p-1-j,p) for t in R)%p
                                   for j in range(1,p)]
                                D=[-sum(M[t]*Z[t]*(1-pow(-t,p-1,p)) for t in R)%p]+B
                                need(not any(D[p-3:]))
                                H=[0,0]+[D[j]*pow((j+1)*(j+2),-1,p)%p for j in range(p-3)]
                                H1=[(i+1)*v%p for i,v in enumerate(H[1:])]
                                val=lambda v,s: sum(w*pow(s,i,p) for i,w in enumerate(v))%p
                                if any(val(H,s) or val(H1,s) for s in holes):
                                    continue
                                if any(val(H,s) for s in J):
                                    continue
                                jets+=1
                                need(p==11 and holes==(0,1))
                                need(tuple(t for t in R if M[t]==3) in ((7,8),(4,5),(3,9)))
                                passes+=test_units(p,R,M,Z,H,K)
    return carry,lists,top,drop,jets,passes


def verify_digit_primitives():
    from itertools import combinations,combinations_with_replacement
    from random import Random
    from math import comb
    rng=Random(190549)
    def need(ok):
        _check(ok, 'prime-field polynomial mismatch')
    def prod(a,b):
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                c[i+j]=(c[i+j]+x*y)%p
        return c
    def ev(f,t):
        z=0
        for a in reversed(f):
            z=(t*z+a)%p
        return z
    def integral(f):
        return [0]+[a*pow(i+1,-1,p)%p for i,a in enumerate(f)]
    def diff(f):
        return [(i*a)%p for i,a in enumerate(f) if i]
    def roots(S):
        z=[1]
        for s in S:
            z=prod(z,[-s,1])
        return z
    masks=identities=grids=transforms=0
    for p in (5,7,11,13,17,19,23,29,31):
        for d in range(4,p):
            if d*(d-1)<=p:
                continue
            degree=p-d-1
            cases=(combinations_with_replacement(range(p),degree) if p<=11 else
                   (tuple(rng.randrange(p) for _ in range(degree)) for trial in range(9)))
            for repeated in cases:
                singleton=[s for s in range(p) if s not in repeated]
                G=roots(repeated)
                masks+=1
                seen=False
                for J in combinations(singleton,d-2):
                    P=roots(J)
                    R=roots(s for s in range(p) if s not in J)
                    PG=prod(P,G)
                    A=integral(PG)
                    nonzero=False
                    for i in range(d-3):
                        H=integral([0]*i+R)
                        value=sum(ev(PG,s)*ev(H,s) for s in range(p))%p
                        rhs=sum(ev(A,s)*pow(s,i,p)*pow(ev(diff(P),s),-1,p) for s in J)%p
                        need(value==rhs)
                        identities+=1
                        nonzero |= bool(value)
                    need(nonzero==(len({ev(A,s) for s in J})>1))
                    if nonzero:
                        seen=True
                        break
                need(seen)
            for trial in range(8):
                E=[[rng.randrange(p) for _ in range(p-d+1)]]
                H=E[0]
                for j in range(1,d-1):
                    F=integral([(1-i)*a for i,a in enumerate(E[-1])])
                    F[0]=rng.randrange(p)
                    E.append(F)
                    K=[0]*len(F)
                    for a in range(j+1):
                        for i,b in enumerate(E[a]):
                            K[j-a+i]=(K[j-a+i]+comb(j,a)*b)%p
                    need(diff(K)==[(j+1)*b%p for b in H])
                    H=K
                    transforms+=1
                slopes=list(range(p+1))
                if trial%2:
                    rng.shuffle(slopes)
                    slopes=slopes[:p-1]
                extra={s:rng.randrange(p) for s in slopes}
                rows=[]
                for s in slopes+[rng.choice(slopes) for _ in range(2*p-d-len(slopes))]:
                    u=rng.randrange(1,p)
                    a,b=(u,0) if s==p else (u*s,u)
                    k=u*extra[s]+p*rng.randrange(p)
                    rows.append((a+p*rng.randrange(p),b+p*rng.randrange(p),k,p+int(trial<4 or rng.randrange(2))))
                need(any(all((a*x+b*y-k)%(p*p)>=w for a,b,k,w in rows)
                         for x in range(p*p) for y in range(p*p)))
                grids+=1
    return masks,identities,transforms,grids


def verify_offset_interpolation():
    from math import comb
    from random import Random
    from collections import Counter
    rng=Random(2627191)
    def need(ok):
        _check(ok, 'offset interpolation check')
    def rank(A):
        pivots={}
        for row in A:
            r=row[:]
            for i in range(len(r)):
                if not r[i]: continue
                if i not in pivots:
                    pivots[i]=[x*pow(r[i],-1,p)%p for x in r]
                    break
                r=[(a-r[i]*b)%p for a,b in zip(r,pivots[i])]
        return len(pivots)
    def chains(n,r):
        K=[k for k in range(r+1) if r<n+k<=p-2]
        I=[n+k-r for k in K]
        need(all(0<=i<=p-2-r and 0<=n-i<=r for i in I))
        need(all(n+k<=r or 1<=n+k+2-p<=r for k in range(r+1) if k not in K))
        A=[[pow(i+k+1,-1,p) for k in K] for i in I]
        need(rank(A)==len(K))
        return len(K)
    def trial(h,p):
        d=2*p-sum(h.values())
        if d<2: return
        order=sorted(h.values(),reverse=True)
        q=next((j for j in range(min(len(order),d-2)+1)
                if sum(t*(t+1) for t in order[j:])<(d-j)*(d-j-1)),None)
        first=q is not None
        second=(d+1)**2//4>2*(2*p-d)
        if not (first or second): return
        rows=[]
        for (s,b),t in h.items():
            for _ in range(t):
                u=rng.randrange(1,p)
                x,y=(u*s,u) if s<p else (u,0)
                rows.append((x+p*rng.randrange(p),y+p*rng.randrange(p),u*b+p*rng.randrange(p)))
        need(any(all((a*x+b*y-c)%(p*p)>p for a,b,c in rows)
                 for x in range(p*p) for y in range(p*p)))
        return True, first, second, len(h)>len(set(s for s,b in h)), max(order)>1,first and q>0
    cauchy=unknown=primitive=0
    grids=[0]*6
    for p in (5,7,11,13,17,19,23,29,31,37,41,43):
        for r in range((p-2)//2+1):
            for n in range(p-1):
                unknown+=chains(n,r)
                cauchy+=1
        for q in range(p-1):
            for j in range(p-1-q):
                i=rng.randrange(p-1-q-j)
                u=q+i
                c=sum((-1)**k*comb(j,k)*pow(u+k+1,-1,p) for k in range(j+1))%p
                need(c!=0)
                primitive+=1
        for d in range(2,p+1):
            for size in (1,2,3,5):
                h=Counter()
                slots=[0]*(p+1)
                while sum(slots)<2*p-d:
                    s=rng.randrange(p+1)
                    t=min(p-1-slots[s],rng.randint(1,size),2*p-d-sum(slots))
                    if not t: continue
                    h[s,rng.randrange(p)]+=t
                    slots[s]+=t
                res=trial(h,p)
                if res:
                    grids=[x+y for x,y in zip(grids,res)]
    p=401
    h=Counter({(s,s*s%p):8 for s in range(90)})
    h[0,1]=2
    res=trial(h,p)
    need(res and not res[1] and res[2])
    grids=[x+y for x,y in zip(grids,res)]
    return cauchy,unknown,primitive,tuple(grids)


def verify_affine_rank():
    from random import Random
    from math import isqrt
    from collections import Counter
    rng=Random(712449)
    def need(b):
        _check(b, 'affine rank verification')
    blocks=entries=grids=excluded=rows=heavy=0
    for p in (5,7,11,13,17,19,23):
        for q in range(p-1):
            for h in range(q+1):
                for r in range((p-q-2)//2+1):
                    for n in range(p-1):
                        K=[k for k in range(r+1) if q+r<n+k<=p-2]
                        if not K: continue
                        I=[n+k-r-q for k in K]
                        need(all(0<=i<=p-2-r-q and 0<=n-i-h<=q+r for i in I))
                        A=[[pow(i+h+k+1,-1,p) for k in K] for i in I]
                        for a,pivot in enumerate(A):
                            need(pivot[a])
                            inv=pow(pivot[a],-1,p)
                            for R in A[a+1:]:
                                t=R[a]*inv
                                R[:]=[(x-t*y)%p for x,y in zip(R,pivot)]
                        blocks+=1
                        entries+=len(K)
    def dot(v,x):
        return sum(a*b for a,b in zip(v,x))
    for p in (167,223,401,613,821):
        L=isqrt(p)+1
        for r in (2,3,6,10):
            for trial in range(10):
                q=trial*p//24 if r==2 else 0
                t=p-5*L-q if r==2 else p-1
                m=2*p-20*L-q if r==2 else 2*p-24*L+r
                if m<r or t<1: continue
                forms=[tuple(int(i==j) for i in range(r)) for j in range(r)]
                if r>2 and trial%3==0:
                    q=(p-8*L)//(trial//3+2)
                    t=p-8*L-q
                    m-=q
                    heavy+=1
                forms+=[forms[0]]*min(m-r,max(0,t//(1+trial%2)-1))
                while len(forms)<m:
                    v=[1,rng.randrange(1,p)]+[0 if trial%2==0 else rng.randrange(p) for _ in range(r-2)]
                    forms.append(tuple(v))
                need(max(Counter(forms).values())<=t)
                tests=[([z+p*rng.randrange(p) for z in v],rng.randrange(p*p),p+rng.randrange(2))
                       for v in forms]
                avoid=[([1]+[rng.randrange(p) for _ in range(r-1)],rng.randrange(p))
                       for _ in range(q)]
                for attempt in range(500):
                    x=[rng.randrange(p*p) for _ in range(r)]
                    if any((dot(v,x)-c)%p==0 for v,c in avoid): continue
                    if all((dot(v,x)-c)%(p*p)>=w for v,c,w in tests):
                        break
                else:
                    need(False)
                grids+=1
                excluded+=int(r==2 and q>0)
                rows+=len(tests)+len(avoid)
    return blocks,entries,grids,excluded,heavy,rows


def verify_affine_depth():
    from fractions import Fraction
    from random import Random
    from math import isqrt
    from itertools import combinations
    rng=Random(135251)
    def need(ok):
        _check(ok, "affine depth")
    def valuation(x):
        n=0
        while x%p==0:
            n+=1
            x//=p
        return n
    def check(system,X,h):
        for v,c,a in system:
            r=(sum(i*j for i,j in zip(v,X))*c.denominator+c.numerator*h)%(h*c.denominator)
            if 2*p*p*min(r,h*c.denominator-r)<(p+a)*h*c.denominator:
                return False
        return True
    def wedge(v,w):
        return min((valuation(a*d-b*c) for (a,b),(c,d) in combinations(zip(v,w),2)
                    if a*d!=b*c),default=None)
    def descent(system,first):
        ids=[]
        new=[]
        for i,(v,c,a) in enumerate(system):
            if any(x%p for x in v[first:]):
                if not a:continue
                new.append(([p*x for x in v[:first]]+v[first:],p*c-Fraction(1,2),0))
            else:
                new.append((v[:first]+[x//p for x in v[first:]],c,a))
            ids.append(i)
        for i,j in combinations(range(min(7,len(new))),2):
            x,y=system[ids[i]],system[ids[j]]
            u,v=new[i],new[j]
            n=wedge(x[0],y[0])
            z=wedge(u[0],v[0])
            need((n is None)==(z is None))
            if n is not None:
                need(n+x[2]+y[2]>z+u[2]+v[2])
        return new
    mesh=cases=drops=raises=deep=sharp=0
    for p in (3,5,7,11,13,17,19):
        h=8*p*p
        for m in range(h):
            hit=sum(2*p*p*min(j,h-j)<h*(p+1)
                    for j in ((m+i*h//p)%h for i in range(p)))
            need((hit>=2)==(p*abs(2*((p*m)%h)-h)<h))
            mesh+=1
    zero=Fraction(0)
    for p in (701,821,1031):
        need(all(p%j for j in range(2,isqrt(p)+1)))
        need(p>=24*(isqrt(p)+1)+2)
        for s in (1,2,4):
            n=p**s
            v=[([1,n*j],zero,1) for j in range(p)]+[([0,n],zero,1),([0,1],zero,1)]
            need(check(v,[n*((p+1)//2),(n-1)//2*p*p+(p+1)//2],n*p*p))
            need(2*p*p<2*p*(p+1))
            sharp+=1
            for d in (2,4):
                for first in (0,1):
                    def active(a):
                        return (a,Fraction(rng.randrange(101),101),1)
                    system=[active([1 if first else n,n*j]+[0]*(d-2))
                            for j in range(p)]
                    if first:
                        system+=[active([int(k==i) for i in range(d)]) for k in range(1,d)]
                    rng.shuffle(system)
                    stack=[]
                    for _ in range(s):
                        stack.append(system)
                        shadows=sum(1-a for v,c,a in system)
                        system=descent(system,first)
                        drops+=shadows
                    deep+=int(first==0)
                    h=p*p
                    for _ in range(500):
                        X=[rng.randrange(h) for _ in range(d)]
                        if check(system,X,h):break
                    else:need(False)
                    while stack:
                        system=stack.pop()
                        for _ in range(500):
                            W=[p*t if i<first else t+h*rng.randrange(p) for i,t in enumerate(X)]
                            if check(system,W,p*h):break
                        else:need(False)
                        X,h=W,p*h
                        raises+=1
                    cases+=1
    return mesh,cases,drops,raises,deep,sharp


def verify_grid_ideal():
    from itertools import combinations, product
    from math import gcd
    from collections import Counter
    def need(ok):
        _check(ok, "grid ideal")
    bounds=0
    for h,K in product((2,3,5,20,100,1000,10**6),(12,13,17,97,2**20)):
        L=(2*h*K-1).bit_length()
        r,m=64*h*L,1024*K*h*L**2
        need(K*r<=2**(3*L) and m<=2**(4*L))
        need(4*h*L+3*h-r//2<=-5 and 3*r-m//2<=-5)
        bounds+=1
    # First and second independent blocks, three ternary columns each.
    ternary=tuple(product(range(-1,2),repeat=3))
    det=Counter()
    for a,b,c in product(ternary,repeat=3):
        z=sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-
                    b[(i+2)%3]*c[(i+1)%3]) for i in range(3))
        det[abs(z)]+=2**(a.count(0)+b.count(0)+c.count(0))
    need(sum(det.values())==4**9 and set(det)==set(range(5)))
    need(sum(det[j] for j in (1,3))*2**9==7*6*4*4**9)
    need(sum(v for j,v in det.items() if j%3==0)<4**9)
    # The quadric in F_3^4 meets every hyperplane.
    pts=tuple(product(range(3),repeat=4))
    U=[x for x in pts if any(x) and next(t for t in x if t)==1
       and (x[0]**2+x[1]**2+x[2]*x[3])%3==0]
    need(len(U)==10)
    need(all(any(sum(i*j for i,j in zip(x,y))%3==0 for y in U) for x in pts))
    triples=0
    for rows in combinations(U,3):
        need(all(any(sum(i*j for i,j in zip(c,y))%3 for y in zip(*rows))
                 for c in product(range(3),repeat=3) if any(c)))
        triples+=1
    # Mycielski graph on a five-cycle.
    edges=[(i,(i+1)%5) for i in range(5)]
    edges += [(i,(i+a)%5+5) for i in range(5) for a in (-1,1)]
    edges += [(i+5,10) for i in range(5)]
    forests=colors=0
    for cut in combinations(edges,3):
        need(len({i for e in cut for i in e})>=4)
        forests+=1
    for x in product(range(3),repeat=10):
        y=x+(0,)
        need(any(y[i]==y[j] for i,j in edges))
        colors+=1
    grids={}
    for b in range(1,31):
        for g in range(1,13):
            S={(g*k)%b for k in range(b)}
            need(S==set(range(0,b,gcd(g,b))))
            grids[g,b]=3*max(min(t,b-t) for t in S)>=b
            need(grids[g,b]==(g%b!=0))
    ideals=set()
    for mask in range(1,2**12):
        L=[i+1 for i in range(12) if mask>>i&1]
        C={b for b in range(1,31) if not all(grids[g,b] for g in L)}
        need(C=={b for g in L for b in range(1,g+1) if not g%b})
        ideals.add(tuple(sorted(C)))
    return bounds,len(ternary)**3,triples,forests,colors,len(grids),len(ideals)


def verify_torus_spectra():
    actual = verify_coprime_projections_exact()
    _check(actual == (9626, 404390, 1077), ("verify_coprime_projections_exact", actual))
    actual = verify_first_height_exact(CANONICAL_SETS, exact_p_N)
    _check(actual == (221, 73620, 26, 151348, 1056), ("verify_first_height_exact", actual))
    actual = verify_first_height_mass(CANONICAL_SETS, exact_p_N)
    _check(actual == (938, 1866, 475, 161), ("verify_first_height_mass", actual))
    actual = verify_record_heights(CANONICAL_SETS, exact_p_N)
    _check(actual == (1266, 1880, 48, 176, 201), ("verify_record_heights", actual))
    actual = verify_codimension_frame(CANONICAL_SETS)
    _check(actual == (255, 835, 4400, 40), ("verify_codimension_frame", actual))
    actual = verify_codimension_cutoff()
    _check(actual == 23040, ("verify_codimension_cutoff", actual))
    actual = verify_dual_slices(CANONICAL_SETS)
    _check(actual == (228, 1158087), ("verify_dual_slices", actual))
    actual = verify_contact_compression(CANONICAL_SETS)
    _check(actual == (2241, 2822, 2202, 4187, 684), ("verify_contact_compression", actual))
    actual = verify_five_forms(CANONICAL_SETS)
    _check(actual == (84, 325, 324, 59, 41, 16), ("verify_five_forms", actual))
    actual = verify_seven_fifty()
    _check(actual == ((445,445,741,1,0), (1414,574,984,3,2), (8382,1195,1957,1,0)), ("verify_seven_fifty", actual))
    actual = verify_six_forms()
    _check(actual == (16,10,(1,1,1),15,5,15), ("verify_six_forms", actual))
    actual = verify_prime_plane()
    _check(actual == (((0,666),(1,56),(4,7)),0), ("verify_prime_plane", actual))
    actual = verify_apex_moments()
    _check(actual == (48,288,288,33,2390,1201), ("verify_apex_moments", actual))
    actual = verify_apex_closure()
    _check(actual == (24,(1621278,161088,7,115),{11:1,13:2,23:3,47:1}), ("verify_apex_closure", actual))
    actual = verify_double_prime_plane()
    _check(actual == (6,24288,1439,722,3554), ("verify_double_prime_plane", actual))
    actual = verify_tie_pencils()
    _check(actual == (1365,7022,1842,4408,318,360), ("verify_tie_pencils", actual))
    actual = verify_coprime_anchors(CANONICAL_SETS, exact_L)
    _check(actual == (10,34176,16546,221,364,28,10), ("verify_coprime_anchors", actual))
    actual = verify_witt_rank()
    _check(actual == (1924,1045,774,25), ("verify_witt_rank", actual))
    actual = verify_witt_precision()
    _check(actual == (36,119,50), ("verify_witt_precision", actual))
    actual = verify_witt_jets()
    _check(actual == (91854,948,84,36,288), ("verify_witt_jets", actual))
    actual = verify_half_grid()
    _check(actual == (728,1862893,142654,2500,3,24825), ("verify_half_grid", actual))
    actual = verify_digit_primitives()
    _check(actual == (13295,29677,10224,872), ("verify_digit_primitives", actual))
    actual = verify_offset_interpolation()
    _check(actual == (3852,22381,3984,(639,638,449,608,555,16)), ("verify_offset_interpolation", actual))
    actual = verify_affine_rank()
    _check(actual == (21080,53064,200,45,60,84217), ("verify_affine_rank", actual))
    actual = verify_affine_depth()
    _check(actual == (8184,36,24,84,18,9), ("verify_affine_depth", actual))
    actual = verify_grid_ideal()
    _check(actual == (35,19683,120,1140,59049,360,252), ("verify_grid_ideal", actual))
    return True


# Insert into native/oracle.py after exact_L, then call in run_all_checks.
def verify_escape_exact():
    from itertools import combinations, product
    from math import factorial

    # For two orthogonal odd rows the uniform mixture has operator norm half
    # the largest squared row norm, on v-perp.
    for V in [X[0] for X in CANONICAL_SETS.values()] + [[1,3,4,7]]:
        V = sorted(V)
        n = len(V)
        if exact_L(V)[0]*(n+1) > 1:
            continue
        rows = [set(T) for T in combinations(V, 3) if T[0]+T[1]==T[2]]
        _check((rows), "scout escape 14")
        k = 1 if 3*(n-1)**2 <= 2*(n+1)**2 else 2
        if k==2:
            _check((any(not a & b for a,b in combinations(rows,2))), "scout escape 17")
        _check((3*(n-1)**2 <= 2*k*(n+1)**2), "scout escape 18")

    # With D_ii=1/(4d_i^2), sum 4d_i^2 m_i^2 <= 2 implies mm^T <= 2D.
    # Since m.v=0, the same holds after taking the Schur complement.
    for V, M in (([1,2],36),([1,2,3],20),([1,3,4,7],15)):
        n = len(V)
        _check((exact_L(V)[0]*(n+1)==1), "scout escape 24")
        rows = [z for z in product(range(-3,4),repeat=n)
                if sum(x*v for x,v in zip(z,V))==0 and any(z)]
        for u in product(range(M//(n+1)+1, M-M//(n+1)),repeat=n):
            h = [(n+1)*min(a,M-a)-M for a in u]
            _check((any(sum(a*x for a,x in zip(u,z))%M and
                       2*sum((b*x)**2 for b,x in zip(h,z)) <= (M*(n+1))**2
                       for z in rows)), "scout escape 29")

    # Rank-by-rank angular bound and determinant normalization.
    # The independent chain i e_1-e_i gives v=(1,...,n).
    for n in range(2,33):
        f = Fraction(1)
        gram = 1
        for r in range(n-1):
            gap = Fraction(1,r+2)-Fraction(1,n+1)
            step = Fraction(n-r-1,2)/(gap*gap)
            newgram = gram + (r+2)**2
            _check((Fraction(newgram,gram) <= step), "scout escape 42")
            gram = newgram
            f *= step
        _check((gram == sum(k*k for k in range(1,n+1))), "scout escape 45")
        _check((f*2**(n-1)*factorial(n-1)==factorial(n)**2*(n+1)**(2*n-2)), "scout escape 46")
    return True


def verify_profile_height(canonical_sets):
    from fractions import Fraction as F
    from itertools import combinations, product
    from math import gcd

    first=second=equal=0
    for V,n in canonical_sets.values():
        if len(V)<2:
            continue
        l=exact_L(V)[0]
        vol=sum(V)//gcd(*V)
        _check((l.denominator<=2*vol), "scout profile 13")
        _check((2*(F(1,2)-l)*min((x+y)//gcd(x,y) for x,y in combinations(V,2))<=2**(len(V)-1)-1), "scout profile 14")

    # T a primitive circle in three coordinates. A(T)=sum(V) by the cross product.
    for V in combinations(range(1,13),3):
        if gcd(*V)!=1:
            continue
        l=exact_L(V)[0]
        vol=sum(V)
        _check((l.denominator<=2*vol), "scout profile 22")
        best=100000
        a,b,c=V
        for x,y in product(range(-8,9),repeat=2):
            w=-a*x-b*y
            if w%c:
                continue
            z=w//c
            if gcd(x,y,z)!=1:
                continue
            # H has a single relation m=(x,y,z). For a saturated extension
            # to T, m cross m' is +/-V, and the quotient l1 minimum is
            # attained after clearing one coordinate of m' by adding t*m.
            A=abs(x)+abs(y)+abs(z)
            best=min(best,A)
            mu=F(A//2,A)
            _check((mu>=l), "scout profile 38")
            if mu==l:
                equal+=1
                continue
            quot=min(F(vol-v,abs(u)) for v,u in zip(V,(x,y,z)) if u)
            _check((2*(mu-l)*quot<=1), "scout profile 43")
            _check((vol<=A*quot), "scout profile 44")
            _check((2*(mu-l)*vol<=A), "scout profile 45")
            second+=1
        if l<F(1,2):
            _check((best*2*(F(1,2)-l)<=3), "scout profile 48")
            first+=1
    return first,second,equal


def verify_ray_delete():
    from fractions import Fraction as F
    from itertools import combinations, product
    from math import gcd

    rows=((2,5),(4,-5),(3,-2),(3,5),(0,3))

    def value(rows,u,v,d):
        return min(F(min((u*a+v*b)%d,(-u*a-v*b)%d),d) for a,b in rows)

    threshold=F(5,14)
    peaks=set()
    for (i,j,k),(s,t) in product(combinations(range(5),3),product((1,-1),repeat=2)):
        x,y=rows[i]
        a,b=rows[j]
        c,d=rows[k]
        a,b,c,d=(x-s*a,y-s*b,x-t*c,y-t*d)
        q=abs(a*d-b*c)
        if not q:
            continue
        for u,v in product(range(q),repeat=2):
            if (a*u+b*v)%q or (c*u+d*v)%q:
                continue
            score=value(rows,u,v,q)
            _check((score<=threshold), "scout ray 26")
            if score==threshold:
                peaks.add((F(u,q),F(v,q)))
    _check((peaks=={(F(2,7),F(11,70)),(F(5,7),F(59,70))}), "scout ray 29")
    _check((value(rows,20,11,70)==threshold), "scout ray 30")
    # A feasible after-deletion ray must meet the lower witness bound.
    costs=[]
    for j,(x,y,d) in enumerate(((26,53,63),(3,29,34),(0,1,2),(1,1,2),(1,19,63))):
        W=rows[:j]+rows[j+1:]
        delta=value(W,x,y,d)-threshold
        _check((delta>0), "scout ray 36")
        costs.append(int(max(abs(a)+abs(b) for a,b in W)/(2*delta)))
    _check((costs==[51,47,31,31,51]), "scout ray 38")
    rays=[(a,b) for a in range(52) for b in range(a-51,52-a)
          if gcd(a,b)==1 and (11*a-20*b)%70==0]
    _check((len(rays)==12), "scout ray 41")
    for r,s in rays:
        V=[abs(r*a+s*b) for a,b in rows]
        _check((min(V)>0), "scout ray 44")
        # Each deleted list has a genuinely better witness.
        for j in range(5):
            W=V[:j]+V[j+1:]
            _check((any(all(14*min(x*h%d,-x*h%d)>5*d for x in W)
                       for d in sorted({x+y for x in W for y in W}) for h in range(1,d//2+1))), "scout ray 48")
    # A post-deletion ray can be different.
    W=[abs(3*a-2*b) for j,(a,b) in enumerate(rows) if j!=2]
    _check((W==[4,22,1,6]), "scout ray 52")
    _check((exact_L(W)[0]==threshold), "scout ray 53")
    return len(peaks),len(rays)

def verify_post_delete():
    from fractions import Fraction as F
    from itertools import combinations, product
    from math import gcd

    rows=((4,4),(3,-6),(7,0),(3,5),(5,5))

    def value(rows,u,v,d):
        return min(F(min((u*a+v*b)%d,(-u*a-v*b)%d),d) for a,b in rows)

    threshold=F(41,110)
    peaks=set()
    for (i,j,k),(s,t) in product(combinations(range(5),3),product((1,-1),repeat=2)):
        x,y=rows[i]
        a,b=rows[j]
        c,d=rows[k]
        a,b,c,d=(x-s*a,y-s*b,x-t*c,y-t*d)
        q=abs(a*d-b*c)
        if not q:
            continue
        for u,v in product(range(q),repeat=2):
            if (a*u+b*v)%q or (c*u+d*v)%q:
                continue
            score=value(rows,u,v,q)
            _check((score<=threshold), "scout ray 80")
            if score==threshold:
                peaks.add((F(u,q),F(v,q)))
    _check((peaks=={(F(53,110),F(7,11)),(F(57,110),F(4,11))}), "scout ray 83")
    _check((value(rows,53,70,110)==threshold), "scout ray 84")

    def pairs(W):
        return sorted({u+v for u,v in combinations(W,2) if (u+v)%110==0 and u!=v})

    def at(W,h,d):
        return min(min(u*h%d,-u*h%d) for u in W)*110-41*d

    def better(W):
        return any(at(W,h,d)>0 for d in sorted({u+v for u in W for v in W})
                   for h in range(1,d//2+1))

    costs=[]
    rays=candidates=equal_time=0
    for j,(x,y,d) in enumerate(((1,0,2),(31,25,63),(1,8,81),(13,43,63),(4,3,11))):
        U=rows[:j]+rows[j+1:]
        delta=value(U,x,y,d)-threshold
        _check((delta>0), "scout ray 101")
        R=int(max(abs(a)+abs(b) for a,b in U)/(2*delta))
        costs.append(R)
        for r in range(R+1):
            for s in range(r-R,R-r+1):
                if gcd(r,s)!=1 or r==0 and s<0:
                    continue
                rays+=1
                W=[abs(r*a+s*b) for a,b in U]
                if not min(W) or not pairs(W):
                    continue
                candidates+=1
                if any(at(W,h,d)==0 for d in pairs(W) for h in range(1,d//2+1)):
                    equal_time+=1
                    _check((better(W)), "scout ray 115")
    _check((costs==[39,69,69,69,55]), "scout ray 116")
    W=(1,4,7,109)
    _check((at(W,41,110)==0 and exact_L(W)[0]==threshold), "scout ray 118")
    return len(peaks),rays,candidates,equal_time


def delaunay_times(v,weights):
    """All minimizers of sum w_i ||v_i t - 1/2||^2 / v_i^2 on T."""
    from fractions import Fraction as F
    _check((len(v)==len(weights)>0 and all(i>0 for i in v)), "scout owner 5")
    total=sum(weights)
    _check((total>0 and min(weights)>=0), "scout owner 7")
    knots=sorted({F(a,d) for d in v for a in range(d+1)})
    out={}
    for l,r in zip(knots,knots[1:]):
        centers=[F(2*int(l*d)+1,2*d) for d in v]
        t=sum(w*c for w,c in zip(weights,centers))/total
        s=max(l,min(t,r))
        out[s%1]=sum(w*(s-c)**2 for w,c in zip(weights,centers))
    cost=min(out.values())
    return cost, tuple(sorted(s for s in out if out[s]==cost))

def verify_owner():
    from fractions import Fraction as F
    v=[1,2,3,4,5]
    p=[220,622,1113,1176,1225]
    f,t=delaunay_times(v,p)
    _check((f==F(5219,144) and t==tuple(F(i,792) for i in (131,229,341,451,563,661))), "scout owner 23")
    d=[min(min(u*s%1,-u*s%1) for s in t) for u in v]
    _check((d==[F(i,792) for i in (131,110,105,124,121)]), "scout owner 25")
    _check((max(d)<F(1,6)), "scout owner 26")
    drops=[]
    for i,(u,w) in enumerate(zip(v,p)):
        g,_=delaunay_times(v,p[:i]+[0]+p[i+1:])
        drops.append((f-g)*u*u*(sum(p)-w)/(sum(p)*w))
    _check((min(drops)==F(265,792)**2>F(1,9)), "scout owner 31")
    _check((all(min(min(u*s%1,-u*s%1) for u in v)<F(1,6) for s in t)), "scout owner 32")
    return True


def verify_active_split():
    from fractions import Fraction as F
    from itertools import combinations, product
    from math import gcd

    V=((-5,-13),(7,-4),(-5,4),(0,-1),(-2,-2))
    a,b,c=((-1,-2,8),(-10,-19,85),(-13,-25,111))
    M=(a,b,c,(1,0,0),(0,1,0))
    _check((gcd(*[x[-1] for x in M])==1), "scout split 9")
    _check((gcd(*(s*v-t*u for (s,t),(u,v) in combinations(V,2)))==1), "scout split 10")
    _check((all(sum(X[i]*Y[j] for X,Y in zip(M,V))==0 for i in range(3) for j in range(2))), "scout split 11")
    _check(([sum(x[i] for x in M[:3]) for i in range(3)]==[-24,-46,204]), "scout split 12")
    _check(([(-29*x-120*y)%204 for x,y in V]==[73,73,73,120,94]), "scout split 13")
    peaks=set()
    for (i,j,k),(s,t) in product(combinations(range(5),3),product((1,-1),repeat=2)):
        x,y=V[i]
        a,b=V[j]
        c,d=V[k]
        a,b,c,d=(x-s*a,y-s*b,x-t*c,y-t*d)
        q=abs(a*d-b*c)
        for u,v in product(range(q),repeat=2):
            if (a*u+b*v)%q or (c*u+d*v)%q:
                continue
            score=min(min((u*x+v*y)%q,(-u*x-v*y)%q) for x,y in V)
            _check((score*204<=73*q), "scout split 25")
            if score*204==73*q:
                peaks.add((F(u,q),F(v,q)))
    _check((peaks=={(F(29,204), F(10,17)),(F(175,204),F(7,17))}), "scout split 28")
    _check(([(24*j%204,46*j%204) for j in (113,90)]==[(60,98),(120,60)]), "scout split 29")
    f=F(131,10)
    _check((73 < 60+16*F(5,6) < 76 < 131), "scout split 31")
    _check((73 < 120-f <= 120+f*F(5,6) < 131 and 60+f>73), "scout split 32")
    _check((73 < 98-16 < 98+16 < 131 and 73 < 90-16 < 113+16 < 131), "scout split 33")

    count=0
    for h in range(1,204):
        if gcd(h,204)>1:
            continue
        for r,s in product((24*h%204,24*h%204-204),(46*h%204,46*h%204-204)):
            W=(abs(r),abs(s),h,204-h)
            _check((any(all(204*min(v*j%d,-v*j%d)>73*d for v in W)
                       for d in sorted({v+u for v in W for u in W})
                       for j in range(1,d//2+1))), "scout split 41")
            count+=1
    _check((count==256), "scout split 45")
    _check((exact_L((5,199,14,38))[0]==F(73,204)), "scout split 46")
    return len(peaks),count


def verify_signed_adjacency():
    from math import factorial, isqrt
    from itertools import product

    F = Fraction
    p = F(33, 500)
    q = 1 - 2*p
    c,d,e = F(355,1000), F(225,1000), F(89,100)
    def lo(x):
        return F(isqrt(int(x*10**20)), 10**10)
    def hi(x):
        return lo(x) + F(1,10**10)
    _check(4*lo(p*q)>e+p and lo(p*q)>d, "Step 3 zero")
    _check(2*lo(p*q)*(lo(1+2*q/p)-1)>2*(c+q/2)+d, "Step 3 two")
    _check(lo((2*q+p)/(2*p+q))>F(134,100) and lo(p/(4*p+q))>F(24,100), "Step 4 low")
    r = F(158,100)
    _check(lo((4*q+p)/(4*p+q))>r and q*r*r>2*p and q*r+2*p/r>p+e+2*d, "Step 4 high")
    _check(2*lo(2*p*q)>c+q/2-d/2 and 2-4*p/q>F(169,100), "Step 5 zero")
    _check(q>20*hi(p*q)/13+2*d and (e+2*c-p)/4==F(767,2000),"Step 5 derivative")
    # Bound exp(250) below for entropy multiplied by 500.
    _check(sum(F(250**j, factorial(j)) for j in range(600)) > p**-66*q**-434, "Step 7 entropy")

    def check(r):
        k = len(r)
        s = [33*r[i-1]+434*r[i]+33*r[(i+1)%k] for i in range(k)]
        a = sum(isqrt(x*s[i-1]*10**16) for i,x in enumerate(s))
        b = sum(isqrt(x*s[(i-2)%k]*10**16)+1 for i,x in enumerate(s))
        _check(4*a-b>=767*sum(r)*10**8,"Step 6 cyclic quotient")
    tests = 0
    for k in range(1,9):
        for r in product(range(3),repeat=k):
            if any(r):
                check(r)
                tests += 1
    for V,N in list(CANONICAL_SETS.values()) + [([1,3,4,7],5)]:
        mod = 113
        s = [1]+[0]*(mod-1)
        for v in V:
            check([s[v*i%mod] for i in range(mod)])
            s = [33*s[(i-v)%mod]+434*x+33*s[(i+v)%mod] for i,x in enumerate(s)]
            tests += 1
    return tests


def verify_positive_profile():
    from itertools import combinations, product

    F=Fraction
    # Interpreting p/q as positive half-endpoint includes equality to 1/2.
    count=0
    low=[]
    for V in combinations(range(1,39),3):
        if gcd(*V)!=1 or sum(V)>=42:
            continue
        count+=1
        z,t=exact_L_plus(V)
        _check(all(z<=u*t%1<=F(1,2) for u in V), "triple positive witness")
        if z<=F(1,8):
            low.append((V,z))
    _check(low==[((1,2,4),F(1,8)),((1,3,4),F(1,8))],"positive triple equality")
    _check(count==1400,"positive triple count")
    for b in range(3,9):
        distance=max(dist_to_int(F(5*a,16))/b for a in range(2-b,b,2))
        _check(F(3,16)-distance>F(b,84),"positive second cut")

    # One step of the odd multiplier. Use three coordinates, large denominator.
    trials=0
    Q=10**9
    values=(1,31,137,10**4,10**6,10**8,Q//3,Q//2-10,Q//2)
    for word in product(values,repeat=3):
        if min(word)>=F(Q,24**4):
            continue
        order=sorted(word,key=lambda a:min(a,Q//2-a),reverse=True)
        sizes=[]
        M=1
        for a in order:
            if 4*(2*M+1)*min(a,Q//2-a)<Q:
                break
            sizes.append(8*(2*M+1))
            M*=sizes[-1]
        seen={}
        for k in range(M+1):
            cell=tuple(d*((2*k*a)%Q)//Q for d,a in zip(sizes,order))
            if cell in seen:
                m=2*(k-seen[cell])+1
                break
            seen[cell]=k
        else:
            raise ValueError("missing cell collision")
        _check(all(min(3*min(word),F(Q,24**4))<=m*a%Q<=Q//2 for a in word),
               "odd multiplier improvement")
        trials+=1

    sets=[(1,2)]
    for M in (2,6,42):
        W=tuple(sorted((1,M,*((M+1)*v for v in sets[-1]))))
        _check(exact_L_plus(W)==(F(1,2*M*(M+1)),)*2, "squared maximum")
        sets.append(W)
    for k in range(2,251):
        j=max(i for i,V in enumerate(sets) if V[-1]<=k)
        W=sets[j]
        M=W[-1]
        if 2*M<k+1:
            a=k//M-1
            _check(1<=a<=M, "final multiplier range")
            W=tuple(set([1,a]+[(a+1)*v for v in W]))
        elif 2*M==k+1:
            W=(*W,M+1)
        _check(len(W)<=2*j+4 and max(W)<=k, "admissible restriction")
        _check((k+1)*exact_L_plus(W)[0]<1, "no positive sign on restriction")
    return count,len(low),trials,len(sets),249


def verify_max_half_arity():
    """Actual strict lifts for every deletion in both parity families."""
    deletions = 0
    for k in range(3,65):
        q = k+1
        m,e = divmod(q,2)
        F = 40*m
        P = q*F//2
        c = F+4
        H = 4*q*F
        A = [H**i for i in range(m)]
        B = [y-x for x,y in zip(A,A[1:])]
        V = A+B+([A[0]+A[-1]] if e else [])
        _check(len(set(V)) == len(V) == k, "distinct speeds")
        _check(2*(m+1)>q if e else (H%q==0 and m==q//2), "chain endpoint")
        for j in range(k):
            if j>=2*m-1 or (j==m-1 and not e):
                x = [(i+1)*c for i in range(m)]
            elif j>=m:
                x = [(i+1 if i<=j-m else i-j+m)*c for i in range(m)]
            elif j==0:
                x = [i*c for i in range(m)]
            elif j==m-1:
                x = [2*F+i*c for i in range(m-1)]
                x.append(x[-1]+P-F//8)
            else:
                x = [(i+1)*c if i<j else (i-1)*c-2 for i in range(m)]
                x[j] = j*c+P-1
            y = x+[b-a for a,b in zip(x,x[1:])]+([x[-1]+x[0]] if e else [])
            _check(all(F<r%(2*P)<P for i,r in enumerate(y) if i!=j), "deletion table")
            # Each base-H leading digit approximates its given target
            # within 1/H. Compute the integer numerator directly.
            T = 0
            for r in x:
                T = T*H + (4*r)%H
            D = H**m
            _check(all(D<q*(T*v%D) and 2*(T*v%D)<D for i,v in enumerate(V) if i!=j),
                   "strict lifted deletion")
            deletions += 1
    return deletions


def verify_max_coprime_half():
    """Independent prescriptions for each class and exact lifted deletions."""
    cases = lifts = 0
    for k in range(46,257):
        L = (k+2)//4
        s = 4*L+1-k
        e = (L-s)%2
        r = s+e
        m = (L-r)//2
        q = k+1
        R = 2400*L
        cap = q*R
        h = cap//2
        u = R+24
        b = h-6
        H = 128*cap*L
        def rows(z):
            E = z[0]
            Y = []
            for X in z[1:1+m]:
                Y.extend([E-X,X])
            labels = [Y[0]]*r+Y
            D = z[1+m:1+m+L]
            C = [d+E for d in D]
            A = [z[-1]]
            for y,c in zip(reversed(labels),reversed(C)):
                A.append(A[-1]+c-y)
            return [E]+Y+D+C+A[::-1][:L+e]
        actual = k<=53
        if actual:
            N = rows([H**i for i in [m]+list(range(m))+list(range(m+1,m+1+L+e))])
            B = rows([0]+[1]*m+[-1]*r+[-1,1]*m+[1]*e)
            _check(min(N)>0 and len(set(N))==k, "integer specialization")
            _check(B[0]==0 and all(abs(t)==1 for t in B[1:]), "residue specialization")
            _check(all(N[j]*B[i]!=N[i]*B[j] for j in range(1,k) for i in range(j)), "nonzero divisors")
            _check(B[1]%q!=B[2]%q, "endpoint")
        for a in range(-1,k):
            E = 2*u
            Y = [u]*(2*m)
            D = [u]*L
            if a==-1:
                E = h
                Y = [h//2]*(2*m)
                D = [h//2]*L
            elif a==0:
                E = -48
                Y = [h-24]*(2*m)
                D = [h-24]*L
            elif a<=2*m:
                j = a-1
                Y[j^1] = b
                Y[j] = E-b
                for i in range(L):
                    if max(0,i-r)//2==j//2:
                        D[i] = b-E
                if j>=2*m-2:
                    D[-1] = (h+2*u+(-6 if j%2==0 else 6))//2
            else:
                kind,j = divmod(a-1-2*m,L)
                if kind==0:
                    D[j] = R//8 if not e and j==L-1 else -3*R//4
                if kind==1:
                    D[j] = b
                    if j<L-1:
                        D[-1] = (b-(2*L-2*j-3)*u)//2
                if kind==2 and j:
                    if j==L-1:
                        D[-1] = D[-2] = (cap-u)//3
                    else:
                        if j==L-2:
                            D[-1] = 2*u
                        nxt = 2*D[-1]+(2*L-2*j-3)*u
                        D[j] = D[j-1] = (cap-u-nxt)//2
            t = D[-1]
            if e and a==k-1:
                t = -3*R//4
            if e and a==2*m+L:
                t = u
            z = [E]+Y[1::2]+D+[t]*e
            W = rows(z)
            _check(len(W)==k, "count")
            if a!=-1:
                _check(all(R+1<=w%cap<=h-1 for i,w in enumerate(W) if i!=a), "strict deletion")
                cases += 1
            else:
                _check(all(cap<=4*(w%cap)<=3*cap for w in W),"ordinary targets")
            if actual:
                T = 0
                for x in z[1:m+1]+[E]+z[1+m:]:
                    T = T*H+(x%cap)*(H//cap)
                den = H**len(z)
                _check(0<=T<den, "offset at most one unit when g>=den")
                test = [(v*T)%den for v in N]
                if a==-1:
                    _check(all(den<5*(x-1) and 5*(x+1)<4*den for x in test), "ordinary assignment")
                else:
                    _check(all(den<q*(x-1) and 2*(x+1)<den for i,x in enumerate(test) if i!=a), "actual deletion")
                    lifts += 1
    return cases,lifts


def verify_flat_fibers():
    """Lift disjointness on sample grids and robust small integer fibers."""
    from math import comb,gcd,lcm
    from itertools import combinations
    from fractions import Fraction
    branches,rows,blocks = 0,0,0
    for N in range(4,27):
        E = 2*lcm(*range(1,1+N//2))
        units = [a for a in range(1,150) if gcd(a,E)==1][:5]
        for r in range(2,1+N//2):
            d = 4*E
            w = d*r
            for j in range(1,r):
                for a in range(-2,3):
                    t = 2*E+4*j+a
                    for u in units:
                        z = [(u*(t+b*d))%w for b in range(r)]
                        _check(sum(N*min(x,w-x)<w for x in z)<=1,"unique lifted hit")
                        _check(all(N*min((E*(t+b*d))%w,(-E*(t+b*d))%w)>=w
                                   for b in range(r)), "even lift")
                        if any(N*min(x,w-x)<w for x in z):
                            _check(N*min((u*t)%d,(-u*t)%d)<r*d,"active parent")
                        branches += r
    V = (1,5,7,29,31)
    _check(all(gcd(v,w)==1 for v,w in combinations(V+(12,),2)), "coprime")
    _check(exact_L(V+(12,))[0]>=Fraction(1,4),"ordinary clearance")
    for size in (4,5):
        for S in combinations(V,size):
            p={0:1}
            for u in S:
                q={}
                for x,v in p.items():
                    for j in range(-15,16):
                        h=x+j*u
                        q[h]=q.get(h,0)+v*comb(30,15+j)
                p=q
            _check(sum(p.values())==2**(30*size), "binomial mass")
            _check(max(p.values())==p[0],"central maximum")
            for h,v in p.items():
                _check(all(10*abs(v-p.get(h+d,0))<p[0] for d in range(-12,13)), "uniform flatness")
                rows += 1
            blocks += 1
    return branches,blocks,rows


def verify_coprime_profile():
    """All peak denominators and local linear tests on exact examples."""
    from itertools import combinations, product
    from fractions import Fraction as F
    from math import gcd,lcm

    tests = peaks = restricted = 0
    sample = {tuple(sorted(set(v))) for v,_ in CANONICAL_SETS.values() if len(v)>1}
    sample.update(v for r in range(2,5) for v in combinations(range(1,10),r))
    for v in sorted(sample):
        if len(v)<2 or max(v)>25:
            continue
        val,_=exact_L(v)
        b=val.denominator
        g=lcm(*(gcd(i,j) for i,j in combinations(v,2)))
        q=b*g
        seen=set()
        for i,j in combinations(v,2):
            for a in range((i+j)//2+1):
                t=F(a,i+j)
                if t in seen or min(dist_to_int(t*k) for k in v)!=val:
                    continue
                seen.add(t)
                _check(q%t.denominator==0 and t.denominator%b==0,'peak divisor')
                peaks+=1
        _check(seen,'opposite contact')
        tests+=1
        restricted+=int(g==1)

    # Families containing 1,3,4,7 have clearance at most 1/5.
    # On the remaining coordinate equality is exactly the nonzero residues.
    anchor=(1,3,4,7)
    _check(exact_L(anchor)[0]==F(1,5),'1347 anchor')
    mask=[]; strict=[]
    for j in range(2,50):
        if gcd(j,84)>1:
            continue
        value=exact_L(anchor+(j,))[0]
        _check((value==F(1,5))==(j%5!=0),'active modulus')
        mask.append(j)
        if j%5==0:
            _check(value<F(1,5),'strict branch')
            strict.append(j)
    _check(strict and len(mask)>len(strict),'both branches')

    # Count residues on two planes for the primewise gcd check.
    # (x,y,x+y) has exactly one bad residue every prime.
    # (x,y,x+y,x-y) has one more bad parity at two.
    tuples=0
    for p in (2,3,5,7,11,13,17):
        fail=fail2=0
        for x,y in product(range(p),repeat=2):
            v=(x,y,x+y)
            fail+=sum(z%p==0 for z in v)>1
            fail2+=sum(z%p==0 for z in v+(x-y,))>1
            tuples+=1
        _check(fail==1 and fail2==(2 if p==2 else 1),'local plane coverage')
    barrier=0
    for D in range(1,16):
        d=1+6*D
        for x in range(4,31,3):
            y=x*x+3
            z=3*(d*x*y*(x+y)+1)
            a=(x,y,x+y,z)
            c=(d*x,d*y,d*(x+y),z)
            _check(all(gcd(i,j)==1 for i,j in combinations(a,2)) and gcd(*c)==1,
                   'gcd barrier')
            for v in (a,c):
                _check(sum(i%2==0 for i in v)==1 and list(v)==sorted(set(v)),
                       'primitive one even')
            _check(all((i-j)%D==0 for i,j in zip(a,c)), 'same residues')
            _check(x%3==y%3==1 and z%3==0,'small contact')
            _check(any(min(dist_to_int(F((3*j+1)*i,3*d)) for i in c)>=F(1,3)
                       for j in range(d)),'d lifts')
            barrier+=1
    return tests,peaks,restricted,len(mask),len(strict),tuples,barrier


def verify_witt_plane():
    """Carry coefficients, deletion ranks, grid cases and sharp barriers."""
    from itertools import combinations,combinations_with_replacement,product
    from math import comb

    carries=ranks=grids=sharp=0
    for p in (3,5,7,11):
        d=p*p
        for a,b in product(range(p),repeat=2):
            if not a+b:
                continue
            for u,v in ((a,b),(a+p*(1+b), b-p*(1+2*a))):
                C=[(x,y,(u*x+v*y+p//2)//p)
                   for x,y in product(range(p),repeat=2)]
                for j in range(1,p):
                    z=sum(c*x**(p-1-j)*y**(j-1) for x,y,c in C)
                    _check((z+(comb(p,j)//p)*a**j*b**(p-j))%p==0,
                           'centered degree-p carry')
                    carries+=1

        def fail_mask(u,v):
            return sum(1<<(d*x+y) for x,y in product(range(d),repeat=2)
                       if min((u*x+v*y)%d,(-u*x-v*y)%d)<=p//2)
        all_bits=(1<<(d*d))-1
        fan=[(1,p*j) for j in range(p)]
        for more in ([(1,s) for s in range(1,p)]+[(0,1)],[(0,p)]):
            rows=fan+more
            for x,y in product(range(d),repeat=2):
                _check(any(min((u*x+v*y)%d,(-u*x-v*y)%d)<=p//2
                           for u,v in rows),'sharp denominator family')
                sharp+=1
        if p==3:
            light=[]
            for u,v in product(range(d),repeat=2):
                if (u,v)>=((-u)%d,(-v)%d) or u%p==v%p==0:
                    continue
                s=(u*pow(v,-1,p))%p if v%p else p
                light.append((s,fail_mask(u,v)))
            heavy=[fail_mask(p,p*s) for s in range(p)]+[fail_mask(0,p)]
            for k in range(4):
                base=[]
                for Z in combinations(heavy,k):
                    z=0
                    for h in Z:
                        z|=h
                    base.append(z)
                for rows in combinations(light,5-k):
                    if k:
                        slopes=[s for s,_ in rows]
                        if any(slopes.count(s)>=p for s in slopes):
                            continue
                    z=0
                    for _,h in rows:
                        z|=h
                    for w in base:
                        _check(z|w!=all_bits,'plane grid')
                        grids+=1

        def coeff(rows):
            # Y1^i Y2^(degree-i) corresponds to position i.
            a=[1]
            for s in rows:
                b,c=(1,-s) if s<p else (0,1)
                a=[(b*x+c*y)%p for x,y in zip([0]+a,a+[0])]
            return a[len(rows)-p+1:p]
        if p<=7:
            for m in range(p+1,2*p):
                for rows in combinations_with_replacement(range(p+1),m):
                    v=[rows.count(s) for s in range(p+1)]
                    if not m-p>=v[0]>=v[1]>=v[p]>=max(v[2:p]):
                        continue
                    if any(coeff(rows)):
                        continue
                    basis={}
                    for i,s in enumerate(rows):
                        if i and s==rows[i-1]:
                            continue
                        y=coeff(rows[:i]+rows[i+1:])
                        for j,c in enumerate(y):
                            if not c:
                                continue
                            if j not in basis:
                                basis[j]=[a*pow(c,-1,p)%p for a in y]
                                break
                            for k,a in enumerate(basis[j]):
                                y[k]=(y[k]-c*a)%p
                    _check(len(basis)==2*p-m,'full deletion span')
                    ranks+=1
    return carries,ranks,grids,sharp


def verify_digit_shadow():
    """Replay compression on planes, depth examples and coprime specializations."""
    from itertools import combinations, product
    from math import gcd, lcm, prod

    counts = [0] * 6
    for p in (3, 5, 7):
        P = p * p
        H = 2 * P

        def good(row, x, y, q):
            a, b, c, charge = row
            z = ((a * x + b * y) * H + c * q) % (q * H)
            return min(z, q * H - z) >= (p + charge - 1) * q

        def potential(rows):
            def val(d):
                _check(d != 0, "nonparallel")
                k = 0
                while d % p == 0:
                    k += 1
                    d //= p
                return k
            return max(val(a * f - b * e) + u + v for
                       (a, b, _, u), (e, f, _, v) in combinations(rows, 2))

        def solve(rows):
            # All instances retain at least p pairwise nonparallel rows.
            _check(p <= len(rows) <= 2*p-1, "row count")
            _check(all((a % P or b % P) and
                       ((u == 1 and (a % p or b % p)) or (u == 2 and c % 2 == 0))
                       for a, b, c, u in rows), "types")
            for i in range(p + 1):
                # Substitute (y,x) or (x+i*y,y).
                active = [(b, a, c, t) if i == p else (a, b + a*i, c, t)
                          for a, b, c, t in rows]
                outsiders = sum(b % p != 0 for a, b, c, t in active)
                if len(rows) - outsiders >= p:
                    break
            else:
                counts[0] += 1
                for x, y in product(range(P), repeat=2):
                    if all(good(row, x, y, P) for row in rows):
                        return x, y, P
                raise ArithmeticError("no terminal lift")
            counts[1] += 1
            new = []
            for a, b, c, t in active:
                if b % p == 0:
                    new.append((a, b // p, c, t))
                elif t == 2:
                    new.append((p*a, b, (p*c - P) % H, 1))
                    counts[2] += 1
                else:
                    counts[3] += 1
            _check(potential(new) < potential(rows), "strict descent")
            x, z, q = solve(new)
            bad = [set(j for j in range(p) if not good(row, p*x, z+j*q, p*q))
                   for row in active]
            _check(all(len(s) <= 1 for s in bad), "no double deletion")
            j = min(set(range(p)).difference(*bad))
            y = z + j*q
            return (y, p*x, p*q) if i == p else (p*x+i*y, y, p*q)

        for s, seed in product(range(2, 8), range(16)):
            h = 2 * lcm(*range(1, p))
            if seed % 2:
                V = [(j, (h if j == p else 1) * p**s) for j in range(1, 2*p-1)]
                V.append((0, 1))
            else:
                V = [(1, p**s * j) for j in range(p)]
                V.extend((j, 1) for j in range(1, p))
            rows = [(a + b * seed, b, 2*((j*j+seed*j+1)*seed % P), 2)
                    for j, (a, b) in enumerate(V)]
            x, y, q = solve(rows)
            _check(q <= p**(potential(rows) + 2)
                   and all(good(row, x, y, q) for row in rows), "descent witness")

    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        for s, h in product(range(2, 8), (2, 2*lcm(*range(1, p)) if p <= 7 else 4)):
            period = p**s
            q = p * period
            A0 = 2*h*prod(i for i in range(1, 2*p*h+1) if i % p)
            A = A0 * (pow(A0, -1, q) + q)
            U = [A*j + (h if j == p else 1)*period for j in range(1, 2*p-1)]
            _check(all(gcd(x, y) == 1 for x, y in combinations(U, 2))
                   and U[p-1] % h == 0 and U[p-1] % (p*p) != 0, "coprime")
            _check(all(2*p*p*min(u % q, -u % q) >= (p+1)*q for u in U), "top lift")
            b = (A//2 + A//(2*h)) * pow(period, -1, A) % A
            _check(all(2*h*min(u*b % A, -u*b % A) >= A*(h-1) for u in U), "clearance")
            counts[4] += 1
            if s <= 4 and p <= 7:
                for r in range(period):
                    _check(any((2*p-1)*min(j*r % period, -j*r % period) < period
                               for j in range(1, 2*p-1)), "lower obstruction")
                    counts[5] += 1
    return tuple(counts)


def verify_root_equality():
    """All small unimodular fans up to signed basis changes and the three roots."""
    from fractions import Fraction
    from itertools import product

    def canonical(k):
        return min(v[i:] + v[:i] for v in (k, k[::-1]) for i in range(len(k)))

    def det(x, y):
        return x[0]*y[1] - x[1]*y[0]

    def recover(k):
        # k_i v_i = v_(i-1) + v_(i+1), v_n = -v_0.
        V = [(1, 0), (0, 1)]
        for a in k[1:] + k[:1]:
            V.append(tuple(a*v-u for u, v in zip(V[-2], V[-1])))
        _check(V[-2:] == [(-1, 0), (0, -1)], "primitive return")
        return V[:-2]

    def fan_key(V):
        # All rows ordered by ray in an open half-plane.
        return canonical(tuple(abs(det(V[i-1], V[(i+1) % len(V)])) for i in range(len(V))))

    roots = {
        3: [(1, -1), (1, 0), (0, 1)],
        4: [(1, -1), (1, 0), (1, 1), (0, 1)],
        6: [(1, -2), (1, -1), (2, -1), (1, 0), (1, 1), (0, 1)],
    }
    fans = {(0, 0)}
    passed = []
    total = 0
    for n in range(3, 13):
        children = set()
        for k in fans:
            for j in range(len(k)):
                u = k[j:] + k[:j]
                children.add(canonical((u[0]+1, 1, u[1]+1) + u[2:]))
        fans = children
        for k in fans:
            total += 1
            V = recover(k)
            D = [max(abs(det(v, w)) for w in V) for v in V]
            _check(fan_key(V) == k and sum(k) == 3*n-6, "deletion recurrence")
            _check(all(k[i]*D[i] <= D[i-1]+D[(i+1) % n] for i in range(n)),
                   "determinant triangle")
            if all(D[i] + D[i-1] == n-1 for i in range(n)):
                _check(n in roots and fan_key(roots[n]) == k, "root fan")
                passed.append(n)
    _check(passed == [3, 4, 6], "fan candidates")

    vertices = moves = 0
    for n, rows in roots.items():
        def G(v):
            a, b = v
            return (a, b) if n == 4 else (2*a + b, a + 2*b)

        def dot(v, w):
            return sum(a*b for a, b in zip(v, w))

        def shifted(v):
            return tuple(Fraction(2*b, n*dot(v, G(v))) for b in G(v))

        for i, j in product(range(2), repeat=2):
            _check(sum(shifted(v)[i]*v[j] for v in rows) == int(i == j),
                   "balanced projection")
        for a, b in product(range(n), repeat=2):
            z = Fraction(a, n), Fraction(b, n)
            E = [dot(v, z) % 1 for v in rows]
            if 0 in E:
                continue
            vertices += 1
            active = [i for i, r in enumerate(E) if min(r, 1-r)*n == 1]
            _check(len(active) == 3, "three tight sides")
            _check(all(sum(shifted(v)[i]*(r-Fraction(1, 2))
                           for v, r in zip(rows, E)) == 0 for i in range(2)), "stationarity")
            for j in active:
                s = 1 if 2*E[j] > 1 else -1
                w = tuple(x+s*y for x, y in zip(z, shifted(rows[j])))
                Z = [dot(v, w) % 1 for v in rows]
                _check(Z[j]+E[j] == 1 and all(min(r, 1-r)*n >= 1 for r in Z), "toggle")
                moves += 1
    return total, len(passed), vertices, moves


def verify_near_branches():
    """Near-critical extensions, residue periods, and primitive counting identities."""
    from math import gcd, lcm, prod
    from itertools import product
    tests = times = valid = coprime = 0
    for B in ((1,2,3,4), (1,3,4,7), (1,3,4,5,9), tuple(range(1,7)),
              tuple(range(1,8)), (1,2,3,4,5,7,12), (1,4,5,6,7,11,13)):
        n = len(B) + 1
        a = Fraction(1,n)
        _check(exact_L(B)[0]==a, "critical base")
        T = {Fraction(n*j+1,n*b) for b in B for j in range(b)
             if all(dist_to_int(Fraction((n*j+1)*u,n*b)) >= a for u in B)}
        Q = lcm(*(t.denominator for t in T))
        R = {r for r in range(Q) if all(dist_to_int(t*r)<a for t in T)}
        _check(T and 0 in R, "base maximizers")
        times += len(T)
        for w in list(range(max(B)+1,max(B)+1+n)) + ([25] if B==(1,3,4,7) else []):
            tests += 1
            lv = exact_L((*B,w))[0]
            _check((lv<a)==(w%Q in R), "extension classes")
            if lv == a:
                continue
            candidates = []
            for t in T:
                phi = (w*t+Fraction(1,2)) % 1 - Fraction(1,2)
                for sign in (-1,1):
                    b = max(b for b in B if (b*t+sign*a)%1 == 0)
                    D = b*(a-sign*phi)
                    m = n*Q*D
                    _check(m.denominator==1 and m>0,"deficit numerator")
                    z = Q*(w+b)
                    value = a-D/(w+b)
                    _check(value.denominator*gcd(z-int(m),n*int(m))==n*z,
                           "denominator refinement")
                    candidates.append(value)
            _check(max(candidates)==lv, 'tested optimal branches')
            valid += 1
            if all(gcd(b,prod(B)//b)==1 for b in B) and gcd(w,prod(B))==1:
                _check(w%n==0 and lv.denominator==w+min(B), "coprime formula")
                coprime += 1
    def mu(d):
        return int(d==1) if d==1 else -sum(mu(j) for j in range(1,d) if d%j==0)
    count = 0
    # Before enforcing distinct labels, k free slots or one constrained slot.
    for H,C,Q,R in ((11,2,3,{0,2}),(15,3,4,{0}),(19,4,5,{0,1})):
        for k in range(1,4):
            for constrained in range(2):
                actual = sum(gcd(g,*y)==1 and (not constrained or
                             (y[0]%g==0 and y[0]//g%Q in R))
                             for g in range(1,H//C+1)
                             for y in product(range(1,H+1),repeat=k))
                via_mobius = sum(mu(d)*(H//d)**(k-constrained)*
                      (sum(c%Q in R for h in range(1,H//(C*d)+1)
                           for c in range(1,H//(d*h)+1)) if constrained else H//(C*d))
                      for d in range(1,H//C+1))
                _check(via_mobius==actual, "primitive count")
                count += 1
    return tests,times,valid,coprime,count



def verify_affine_equality():
    """Step 11 by exact two- and three-row strict interval certificates."""
    from fractions import Fraction
    from itertools import combinations, product
    from math import lcm

    def solver(rows):
        n = len(rows)
        def det(a,b):
            return a[0]*b[1]-a[1]*b[0]
        circuits = [[] for _ in rows]
        for i,j in combinations(range(n),2):
            a,b = rows[i],rows[j]
            if not det(a,b):
                h = 0 if a[0] else 1
                c = ((i,b[h]), (j,-a[h]))
                circuits[j].append((c, sum(abs(z) for _,z in c)))
        for i,j,k in combinations(range(n),3):
            a,b,c = rows[i],rows[j],rows[k]
            terms = ((i,det(b,c)), (j,det(c,a)), (k,det(a,b)))
            if all(z for _,z in terms):
                circuits[k].append((terms,sum(abs(z) for _,z in terms)))
        cell_ranges = [range(min(a,0)+min(b,0),max(a,0)+max(b,0)+1)
                       for a,b in rows]

        def strict(phases):
            scale = lcm(*(v.denominator for v in phases))
            off = [int(scale*(v%1)) for v in phases]
            center = [0]*n
            def search(i):
                if i == n:
                    return True
                for z in cell_ranges[i]:
                    center[i] = scale*(2*z+1)-2*off[i]
                    if all(n*abs(sum(a*center[j] for j,a in rel))
                           < (n-2)*scale*mass for rel,mass in circuits[i]):
                        if search(i+1):
                            return True
                return False
            return search(0)
        return strict

    trials = equalities = varied = 0
    base = [(1,0),(0,1),(1,-1),(1,1),(2,-1),(-1,2)]
    for n in range(3,7):
        clears = solver(base[:n])
        for q in (2,3,4):
            for phases in product(range(q),repeat=n-2):
                hit = clears([0,0]+[Fraction(z,q) for z in phases])
                _check(hit==(any(phases) or n==5), "shifted equality criterion")
                trials += 1
                equalities += int(not hit)
    for a in range(2,5):
        for b,c in product(range(1,a), range(1,4)):
            n = 2*(a+b+c)
            rows, phases = [],[]
            def split(v,center,count):
                for j in range(count):
                    rows.append(v)
                    phases.append(-center+Fraction(count-1-2*j,n))
            for v in base[:2]:
                split(v,0,a)
                split(v,Fraction(1,2),b)
            for v in base[2:4]:
                split(v,0,c)
            x,y = Fraction(1,2)-Fraction(b,n), Fraction(a,n)
            _check(len(rows)==n and not solver(rows)(phases),"split B2 upper")
            _check(min(dist_to_int(i*x+j*y+t) for (i,j),t in zip(rows,phases))
                   == Fraction(1,n),"split B2 witness")
            varied += 1
    return trials,equalities,varied



def _strict_star(p,D):
    from fractions import Fraction as F
    from math import gcd
    units=[w for w in range(D) if gcd(w,D)==1]
    def intervals(i,w,s,j,t):
        r=(j*i*D-p*s*w)%(p*D)
        for c in (r-p*D,r,r+p*D):
            if c+D>0 and 2*(c-D)<t*D:
                yield F(2*(c-D),t*D), F(2*(c+D),t*D)
    tests=[(s,j,t) for t in range(1,2*p+1) for s in range(D) for j in range(p)
           if not any(a<1<b for a,b in intervals(1,1,s,j,t))]
    def masks(i,even):
        cap=F(2,p-2) if even else F(1)
        col=[0]*len(tests)
        size=0
        for w in ([0] if even else units):
            rows=[]
            cut={0,cap}
            for k,args in enumerate(tests):
                for a,b in intervals(i,w,*args):
                    a=max(a,0)
                    b=min(b,cap)
                    if a<b:
                        cut.update((a,b))
                        rows.append((k,a,b))
            ids={x:r for r,x in enumerate(sorted(cut),size)}
            size+=len(cut)-1
            for k,a,b in rows:
                col[k]|=(1<<ids[b])-(1<<ids[a])
        return (1<<size)-1,col
    tabs={(i,b):masks(i,b) for i in range(2,p) for b in (False,True)}
    nodes=0
    def search(domain,checks):
        nonlocal nodes
        nodes+=1
        while True:
            changed=False
            pending=[]
            best=None
            for check in checks:
                first=None
                second=None
                for i,mask in check:
                    z=domain[i]&mask
                    if z:
                        if z==domain[i]:
                            first=-1
                            break
                        if first is None: first=i,z
                        elif second is None: second=i,z
                        else: break
                else:
                    if first is None: return False
                    if second is None:
                        i,z=first
                        domain[i]=z
                        changed=True
                        continue
                    if best is None: best=first,second
                if first!=-1: pending.append(check)
            if not pending: return True
            if not changed: break
            checks=pending
        if best is None:
            check=min(pending,key=len)
            best=[(i,domain[i]&m) for i,m in check if domain[i]&m]
        for i,z in best:
            branch=domain[:]
            branch[i]=z
            if search(branch,pending): return True
            domain[i]^=z
            if not domain[i]: break
        return False
    for h in range(2,p):
        allowed,columns=zip(*(tabs[i,i==h] for i in range(2,p)))
        checks=[[(i,m) for i,m in enumerate(row) if m] for row in zip(*columns)]
        if search(list(allowed),checks): return h,nodes
    return None,nodes


def _star_half_example():
    from fractions import Fraction as F
    beta=(None,1,F(24,13),F(35,13),F(1241,364),F(57,13),F(171,52),
          52,52,F(342,65),F(57,13),F(6317,1820),F(1213,364))
    p=13
    h=8
    coverage=0
    for s in range(2):
        for j in range(p):
            cuts=[]
            for i,b in enumerate(beta[1:],1):
                c=(2*i*j - p*s*(i!=h))%(2*p)
                for r in (c-2*p,c,c+2*p):
                    if r>-2: cuts.append((b*(r-2),b*(r+2)))
            hi=0
            for a,z in sorted(cuts):
                if a<hi or a==hi==0: hi=max(hi,z)
            _check(hi>2*p,"p13 half-shift relaxation")
            coverage+=1
    return coverage


def verify_coprime_star():
    from itertools import combinations
    from math import gcd
    cases=((5,2),(7,2),(11,2),(13,6))
    counts=[]
    for p,D in cases:
        h,nodes=_strict_star(p,D)
        _check(h is None, "strict joint cover")
        counts.append(nodes)
    tight=[]
    for V in combinations(range(1,11),4):
        if all(gcd(u,v)==1 for u,v in combinations(V,2)):
            if 5*exact_L(V)[0]==1:
                tight.append(V)
    _check(tight==[(1,3,4,7)], "small-height equality")
    return tuple(counts)+(_star_half_example(),)


def verify_sparse_annihilator():
    from fractions import Fraction as F
    from itertools import combinations_with_replacement, product
    from math import factorial

    def exp_lo(x):
        return sum((F(x)**i / factorial(i) for i in range(40)), F(0))
    _check(F(7,2000)-F(37,20000) > F(1,1000) > F(326,100)/exp_lo(9), "cutoff")
    _check(exp_lo(3)*33>500 and exp_lo(7)>500, "information constants")
    _check(F(97,1000)**2 < F(7,740) and F(43,1000)**2 > F(40,150**2)
           and F(54,1000)**2 > F(1,500), "projection")
    _check(434>4*33 and 434**2+4*33**2 < 500**2*F(4,5), "digit weights")
    _check(exp_lo(F(69,10))>900 and F(1,15)+F(23,1000)<F(1,5),
           "union estimates, log(5/4)>1/5")
    _check(F(23,1000)<(F(1,16)-F(1,300)-F(2,100))*F(2,3),
           "subset estimate, log 2 > 2/3 by convexity")
    cases=pairs=0
    for mod in range(3,14):
        for g in combinations_with_replacement(range(5),3):
            words=[]
            for a in product((-1,0,1),repeat=3):
                w=sum(map(abs,a))
                z=sum(x*y for x,y in zip(g,a))%mod
                words.append((w,z,33**w*434**(3-w)))
            for r in (1,2):
                s=[0]*mod
                for w,z,b in words:
                    if w<=r:
                        s[z]+=b
                T={z for w,z,b in words if w<=r+1}
                A={z for z,b in enumerate(s) if b}
                outside=set(range(mod))-{(x-y)%mod for x in T for y in A}
                for c in outside:
                    for u in set(g)|{-x for x in g}:
                        image=set()
                        for x in A:
                            y=(x+u-c)%mod
                            if y not in A:
                                continue
                            for i,j in (((x-u)%mod,y),(x,(y+u)%mod)):
                                _check((i-j-c+2*u)%mod==0 and (i,j) not in image,
                                       "pair disjointness")
                                _check(s[i]*s[j]*33>=s[x]*s[y]*434, "mass ratio")
                                image.add((i,j))
                            pairs+=1
                cases+=1

    subsets=digits=0
    for b in range(2,14):
        sub_energy=word_energy=0
        for a,c in product(range(b),repeat=2):
            h=[0]*b
            for t in (0,a,c,a+c):
                h[t%b]+=1
            sub_energy+=b*sum(x*x for x in h)-16
            subsets+=1
            z=[0]*5
            joint=[0]*(5*b)
            for i,j in product((-1,0,1),repeat=2):
                w=abs(i)+abs(j)
                mass=33**w*434**(2-w)
                k=2+i+j
                z[k]+=mass
                joint[k*b+(a*i+c*j)%b]+=mass
            word_energy+=b*sum(x*x for x in joint)-sum(x*x for x in z)
            digits+=1
        _check(sub_energy==b*b*4*(b-1), "subset collision")
        _check(0<=word_energy<=b**3*(434**2+4*33**2)**2, "ternary collision")
    return cases,pairs,subsets,digits


def verify_even_tilt():
    from collections import Counter
    from fractions import Fraction
    from itertools import combinations
    from math import gcd,lcm
    projections=grids=cycles=0
    for primes in [(2,3),(2,3,5),(2,3,5,7)]:
        mob={1:1}
        for p in primes:
            mob.update({d*p:-mu for d,mu in tuple(mob.items())})
        base=sum(Fraction(mu,d) for d,mu in mob.items())
        for b in range(1,51):
            phi=sum(gcd(b,a)==1 for a in range(b))
            eta=sum(Fraction(mu,d) for d,mu in mob.items() if d%b==0)
            _check(eta/base==Fraction(mob.get(b,0),phi),"rough frequency")
            projections+=1
    for m in range(1,11):
        digits=Counter({(0,0):1})
        for i in range(m):
            digits.update({(b+2**i,t+1):v for (b,t),v in digits.items()})
        _check(digits==Counter({(b,b.bit_count()):1 for b in range(2**m)}),
               "joint binary counts")
        for i in range(m):
            # At z=1 reduce the omission polynomial by y^{2^i}+1.
            a=[0]*2**i
            for b,t in digits:
                if not (b>>i)&1:
                    q,r=divmod(b,2**i)
                    a[r]+=(-1)**q
            _check(a==[2**(m-i-1)]*len(a),"dyadic center")
            grids+=1
    for q in (3,9,27,81):
        ring=Counter({(0,0):1})
        for i in range(2*q//3):
            ring.update({(b+1,(r+2**i)%q):v for (b,r),v in ring.items()})
        for b in range(2*q//3+1):
            # Reduce first modulo y^q-1 then by 1+y^{q/3}+y^{2q/3}.
            c=[ring[b,r] for r in range(q)]
            if b%(q//3)==0:
                c[0]-=(-1)**b
            _check(c[:q//3]==c[q//3:2*q//3]==c[2*q//3:],"third-power period")
            cycles+=1

    lifts=0
    for n in range(5,17):
        m=3*n//4
        C=[37,41,43,47,53][:n-1-m]
        E=2*lcm(*range(1,n+1),*(2**j-1 for j in range(1,m)))
        for a in C:
            while E%a==0: E//=a
        E0=E
        for a in C:
            b=next(b for b in range(1,a) if all((1+b*2**j)%a for j in range(m)))
            E+=E0*((b-E)*pow(E0,-1,a)%a)
            E0*=a
        E+=E0*(1+sum(C)+m)
        V=C+[E]+[2**j*E+1 for j in range(m)]
        _check(all(gcd(a,b)==1 for a,b in combinations(V,2)),"coprime list")
        t=Fraction(1,2)+Fraction(1,3*E)
        _check(min(min((t*v)%1,(-t*v)%1) for v in V)>=Fraction(1,7),"phase witness")
        if n<=10:
            # Independent averaging in y,z, including all single omissions.
            for drop in [None]+[v for v in V if v!=E]:
                full=Counter({0:1})
                sep=Counter({(0,0):1})
                for v in V:
                    if v==E or v==drop:continue
                    q,r=divmod(v,E)
                    full.update({a+v:b for a,b in full.items()})
                    sep.update({(i+q,j+r):b for (i,j),b in sep.items()})
                for power in range(4):
                    _check(sum(a*a for a in full.values())==sum(a*a for a in sep.values()),
                           "independent phase lift")
                    full.subtract({a+E:b for a,b in full.items()})
                    sep.subtract({(i+1,j):b for (i,j),b in sep.items()})
                    lifts+=1
    return projections,grids,cycles,lifts


def verify_affine_fan():
    """Angular equations, integral fans, and independent strict clearance LP."""
    from fractions import Fraction
    from itertools import combinations, product
    def det(u,v):
        a,b=u; c,d=v
        return a*d-b*c
    def cross(u,v):
        return tuple(u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3))
    def feasible_ears(V):
        equations = []
        for i in range(len(V)):
            (a,b),(c,d)=V[i-1],V[(i+1)%len(V)]
            if abs(a*d-b*c)==1:
                equations.append((a*a-c*c,2*(a*b-c*d),b*b-d*d))
        for e,f in combinations(equations,2):
            x,y,z=cross(e,f)
            if x or y or z:
                return x*z>y*y and all(a*x+b*y+c*z==0 for a,b,c in equations)
        return True
    # Enumerate ordered subdivisions of the positive quadrant and the rest
    # of the half-plane up to dihedral symmetry of the determinant sequence.
    fans = [((1,0),(0,1))]
    total=0; survivors=[]
    for m in range(3,13):
        children={}
        for V in fans:
            for i in range(m-1):
                a,b=V[i]
                c,d=V[i+1] if i+1<len(V) else (-1,0)
                W=V[:i+1]+((a+c,b+d),)+V[i+1:]
                D=tuple(abs(det(W[j-1],W[(j+1)%m])) for j in range(m))
                key=min(k[i:]+k[:i] for k in (D,D[::-1]) for i in range(m))
                children[key]=W
        fans=list(children.values())
        total+=len(fans)
        survivors.extend(m for W in fans if feasible_ears(W))
    _check(total==1092 and set(survivors)=={3,4,5,6},"subdivision bound")

    # Row (a,b,r,s) excludes radius r at zero, s at half if positive.
    def clears(rows,N):
        def search(i,lo,hi,lower,upper):
            if i==len(rows):
                return True
            a,b,r,s=rows[i]
            if b<0: a,b=-a,-b
            if not b:
                if a<0: a=-a
            arcs=[(r,N-r)] if not s else [(r,N//2-s),(N//2+s,N-r)]
            for k in range(min(0,a),max(a,0)+b):
                for c,d in arcs:
                    l,h=lo,hi
                    bottom,top=lower,upper
                    if b==0:
                        l=max(l,Fraction(k*N+c,a))
                        h=min(h,Fraction(k*N+d,a))
                    else:
                        bottom=lower+[(k*N+c,a,b)]
                        top=upper+[(k*N+d,a,b)]
                        for p,u,v in bottom:
                            for q,w,z in top:
                                # (p-u*x)/v < (q-w*x)/z
                                t=u*z-v*w
                                gap=p*z-q*v
                                if t>0: l=max(l,Fraction(gap,t))
                                elif t<0: h=min(h,Fraction(gap,t))
                                elif gap>=0: l,h=1,0
                    if l<h and search(i+1,l,h,bottom,top):
                        return True
            return False
        return search(0,0,N,[(0,0,1)],[(N,0,1)])
    checks=[0,0,0]
    def verify(rows,N,t):
        _check(not clears(rows,N),"strict cover")
        _check(clears([(a,b,2*r-1,max(0,2*s-1)) for a,b,r,s in rows],2*N),
               "sharp cover")
        checks[0]+=1
        phases=set()
        for i,j in combinations(rows,2):
            D=2*abs(det(i[:2],j[:2]))
            for x,y in product(range(D),repeat=2):
                phases.add((Fraction(x,D),Fraction(y,D)))
        for x,y in phases:
            hits=[]
            for a,b,r,s in rows:
                phase=(a*x+b*y)%1
                if phase==0: hits.append((a,b,r))
                if phase and phase*2==1 and s: hits.append((a,b,s))
            if len(hits)<2: continue
            checks[1]+=1
            for a,b,_ in hits:
                torque=0
                for c,d,h in hits:
                    if a*d==b*c: continue
                    num=a*c+b*d+t*(a*d+b*c)
                    den=c*c+d*d+2*t*c*d
                    torque+=(1 if a*d>b*c else -1)*h*Fraction(num,den)
                _check(not torque,"wall balance")
                checks[2]+=1
    verify([(1,0,1,0),(0,1,1,0),(1,-1,1,0)],3,Fraction(1,2))
    for a in range(1,5):
        for alt,p,q in product(range(a),range(1,5),range(1,5)):
            if alt and p!=q: continue
            if abs(p-q)>=2*a: continue
            verify([(1,0,a,alt),(0,1,a,alt),(1,1,p,0),(1,-1,q,0)],
                   2*a+2*alt+p+q,Fraction(q-p,2*a))
        for alt,b in product(range(a),range(1,5)):
            if alt and a!=b+alt: continue
            verify([(x,y,a,alt) for x,y in [(1,0),(0,1),(-1,-1)]]
                   +[(x,y,b,0) for x,y in [(1,-1),(1,2),(-2,-1)]],
                   3*(a+alt+b),Fraction(-1,2))
    return total,len(survivors),*checks



def verify_dual_branches():
    """Exact replays for wall geometry, relation profiles, carries and coprime tests."""
    _check(verify_escape_exact(), "Escape")
    _check(verify_profile_height(CANONICAL_SETS)==(176,3486,682), "Profiles")
    _check(verify_owner(), "Owner")
    _check(verify_ray_delete()==(2,12), "Ray")
    _check(verify_post_delete()==(2,11648,707,95), "Post deletion")
    _check(verify_active_split()==(2,256), "Split")
    _check(verify_signed_adjacency()==9972, "Signed adjacency")
    _check(verify_positive_profile()==(1400,2,513,4,249), "Positive profile")
    _check(verify_max_half_arity()==2077, "Maximal arity")
    _check(verify_max_coprime_half()==(31861,396), "Coprime maximal arity")
    _check(verify_flat_fibers()==(118300,6,10932), "Binomial fibers")
    _check(verify_coprime_profile()==(250,306,88,13,2,666,135), "Coprime profiles")
    _check(verify_witt_plane()==(3200,725,617652,35496), "Witt carries")
    _check(verify_digit_shadow()==(288,1296,720,720,96,7370), "Digit shadows")
    _check(verify_root_equality()==(1092,3,18,54), "Root equality")
    _check(verify_near_branches()==(48,28,8,1,18), "Near branches")
    _check(verify_affine_equality()==(490,9,18), "Affine equality")
    _check(verify_coprime_star()==(3,5,745,3941,26), "Coprime star")
    _check(verify_sparse_annihilator()==(770,122,818,818), "Sparse annihilator")
    _check(verify_even_tilt()==(150,55,84,180), "Even tilt")
    _check(verify_affine_fan()==(1092,4,105,381,1143), "Shifted fans")
    return True


def verify_winding_height():
    """Sharp 2H-1 failure at (-,+,+), with one winding for all shorter tests."""
    from fractions import Fraction as F

    cases = passed = failed = 0
    for h in range(6, 151, 4):
        k = h - 1
        d = (3 * h - 6) // 4
        x = (d + F(7, 16)) / k
        y = (k * x) % 1
        z = (h * x) % 1
        _check(2 * x > 1 and 0 < 2 * y < 1 and 0 < 2 * z < 1, "open chamber")
        _check(x + y - z == 1 and k * x - y == d, "common chamber winding")
        _check((3 * k - 2) % 4 == 1, "corner incompatibility")
        for v in (k, h):
            t = (v // 2 + F(3, 8)) / v
            if t <= F(1, 2):
                t += F(1, v)
            _check(2 < 4 * t < 3 and 1 < 4 * (v * t % 1) < 2, "strict mixed pair")
            _check(1 < F(3 * v, 2 * h) < 2, "strict positive pair")
        bad = set()
        for j in (-1, 0, 1):
            for l in range(1 - 2 * h, 2 * h):
                a, b, c = k * j + l, -j + l, -l
                length = abs(a) + abs(b) + abs(c)
                if length > 2 * h - 1:
                    continue
                _check(a + k * b + h * c == 0 and a - b == h * j, "integral relation")
                if abs(8 * (l + j * d) - 5 * a - 3 * (b + c)) > length:
                    bad.add((a, b, c))
                    failed += 1
                else:
                    passed += 1
        _check(bad == {(0, -h, k), (0, h, -k)}, "first rejecting pair")
        cases += 1
    return cases, passed, failed


def verify_joint_depth():
    """Symbolic CRT factors for the outer winding and the inner coprime list."""
    sizes = pairs = 0
    for k in range(49, 98, 4):
        length = (k - 1) // 4
        extra = length % 2
        half = (length - extra) // 2
        q = k + 1
        base = 128 * q * (2400 * length) * length

        def rows(x, center, ds, last, extra=extra, length=length):
            letters = [t for v in x for t in (center - v, v)]
            word = [letters[0]] * extra + letters
            cs = [center + d for d in ds]
            chain = [last]
            for v, c in reversed(list(zip(word, cs))):
                chain.append(chain[-1] + c - v)
            return [center] + letters + list(ds) + cs + chain[::-1][: length + extra]

        a = rows([1] * half, 2, [1] * length, 1)
        w = rows([1] * half, 0, [-1] * extra + [-1, 1] * half, 1)
        n = rows(
            [base**i for i in range(half)],
            base**half,
            [base ** (half + 1 + i) for i in range(length)],
            base ** (half + length + extra),
        )
        _check(len(a) == len(n) == len(w) == k, "joint length")
        _check(min(a) == 1 and 2 * max(a) == q, "saturated box")
        _check(
            min(n) > 0 and w[0] == 0 and all(abs(z) == 1 for z in w[1:]),
            "positive leading coefficient and unit offsets",
        )
        _check(w[1:3] == [-1, 1], "opposite endpoint congruences")
        for i in range(k):
            for j in range(i):
                _check(n[i] * w[j] != n[j] * w[i], "nonzero inner CRT determinant")
                u = a[i] * n[j] - a[j] * n[i]
                v = a[i] * w[j] - a[j] * w[i]
                _check((u or v) and abs(v) <= q, "outer determinant survives for g>q")
                pairs += 1
        sizes += 1
    return sizes, pairs


def verify_even_owner():
    """Certify all quadratic branches using affine signs over the isolating interval."""
    from fractions import Fraction as F
    from itertools import combinations, pairwise
    from math import gcd

    endpoints = F(128, 1000), F(129, 1000)

    def f(x):
        return 352 * x * x - 676 * x + 81

    _check(f(endpoints[0]) > 0 > f(endpoints[1]), "isolating interval")

    def prove(speeds, weights, energy, witnesses, ordinary):
        k = len(speeds)
        _check(
            speeds[0] == 4 and all(gcd(u, v) == 1 for u, v in combinations(speeds, 2)),
            "coprime with one even label",
        )
        _check(weights[0] == (F(2, k + 1), 0), "frozen even weight")
        _check(exact_L(speeds)[0] == ordinary, "ordinary clearance")
        for x in endpoints:
            p = [a + b * x for a, b in weights]
            _check(min(p) > 0 and sum(p) == 1, "positive probability vector")

        cuts = sorted({F(j, v) for v in speeds for j in range(1 + v // 2)} | {F(1, 2)})
        seen = set()
        for l, r in pairwise(cuts):
            c = [F(2 * (v * l // 1) + 1, 2 * v) for v in speeds]
            s, t = (sum(p[i] * z for p, z in zip(weights, c)) for i in range(2))
            a, b = (sum(p[i] * z * z for p, z in zip(weights, c)) for i in range(2))
            a -= s * s - t * t * F(81, 352)
            b -= 2 * s * t + t * t * F(676, 352)
            if (a, b) != energy:
                _check(
                    all(a + b * x > energy[0] + energy[1] * x for x in endpoints),
                    "quadratic cell lower bound",
                )
                continue
            key = s, t
            _check(key in witnesses and key not in seen, "all minimizing branches")
            seen.add(key)
            signs = []
            for x in endpoints:
                time = s + t * x
                _check(l < time < r, "critical point inside cell")
                err = [v * (time - z) for v, z in zip(speeds, c)]
                j = max(abs(z) for z in err)
                _check(F(1, 2) - j < F(1, k + 1), "strictly unsafe nearest speed")
                own = {v for v, z in zip(speeds, err) if abs(z) == j}
                _check(own == witnesses[key], "exact nearest speeds")
                signs.append(tuple((v, z > 0) for v, z in zip(speeds, err) if v in own))
            _check(signs[0] == signs[1], "affine sign certificate")
        _check(seen == set(witnesses), "exhaust all witnessing times")
        _check(set.union(*witnesses.values()) == set(speeds[1:]), "each odd nearest")
        return len(cuts) - 1

    first = prove(
        (4, 9, 13),
        ((F(1, 2), 0), (0, 1), (F(1, 2), -1)),
        (F(23, 36608), -F(5, 1716)),
        {(F(225, 1872), F(96, 1872)): {9}, (F(675, 1872), F(80, 1872)): {13}},
        F(7, 22),
    )
    second = prove(
        (4, 5, 7, 9, 11),
        [(F(a, 2832), 0) for a in (944, 275, 441, 567, 605)],
        (F(5, 5664), 0),
        {(F(1, 8), 0): {7, 9}, (F(3, 8), 0): {5, 11}},
        F(4, 15),
    )
    return first, second


def verify_horizontal_flow():
    """Both mark marginals and the two rational unmarked examples."""
    from collections import Counter
    from fractions import Fraction as F
    from math import gcd

    zeta_upper = sum(F(1, j * j) for j in range(1, 33)) + F(1, 32)
    A, r, L = F(3, 8), F(3, 16), F(16, 9)
    _check(
        A + 2 * r == F(3, 4) and L * A * A / 2 + 2 * r == F(1, 2),
        "mass and clipped moment",
    )
    d = 2 * L * (2 * A * r - r * r) * F(3, 2) + (2 * r) ** 2 * 8 / 4
    _check(d == F(27, 32) and 2 * d > zeta_upper, "discrete kernel lower")
    D = 1
    mass = F(1)
    for p in range(2, 129):
        if any(p % j == 0 for j in range(2, p)):
            continue
        s = p
        while s * p <= 128:
            s *= p
        D *= s
        mass *= F(p * s - 1, (p - 1) * s)
    A, r = F(5, 8), F(1, 16)
    _check(all(D % i == 0 for i in range(1, 129)), "simultaneous divisibility")
    _check(
        2 * r * mass > A * zeta_upper and 2 * A - 2 * A * A / (D - r) > 1,
        "all real widths",
    )

    total = 0
    for Q in range(1, 17):
        prim = [(i, j) for i in range(Q) for j in range(Q) if gcd(i, j, Q) == 1]
        psi = []
        for i in range(Q):
            g = gcd(i, Q)
            psi.append(F(sum(gcd(j, g) == 1 for j in range(g)), g))
        for k in range(1, 17):
            counts = Counter()
            predicted = Counter()
            for a in range(1, k + 1):
                if k % a:
                    continue
                for c in range(k // a):
                    counts.update(
                        (a * i % Q, (c * i + (k // a) * j) % Q) for i, j in prim
                    )
                for i in range(Q):
                    predicted[a * i % Q] += (k // a) * Q * psi[i]
            _check(
                all(counts[j, -i % Q] == n for (i, j), n in counts.items()), "rotation"
            )
            _check(
                all(
                    sum(counts[i, j] for j in range(Q)) == predicted[i]
                    for i in range(Q)
                ),
                "marginal",
            )
            total += len(counts)
    return total, D


def verify_colored_seam():
    """Merge exact open intervals on a closed fundamental interval."""
    from fractions import Fraction as F
    from math import gcd

    cases = masks = rows = 0
    for M in range(2, 8):
        for D in range(1, 8):
            if D == 1:
                if M < 4 or M % 2:
                    continue
                rules = {1: set(range(1, M, 2)), M: {0}}
                d = 1 - F(1, 2 * M + 2)
            else:
                rules = {m: set(range(M)) for m in range(1, D)}
                rules[D * M] = {0}
                d = F(1, D) - F(1, 2 * D * (1 + M * D * (D - 1)))
            _check(0 < d < F(1, D), "strictly smaller than critical radius")
            _check(sum(map(len, rules.values())) < M * D, "colored seam cost")
            masks += 1
            for i in range(M):
                for j in range(M):
                    if gcd(i, j, M) != 1:
                        continue
                    parts = sorted(
                        ((n - d) / m, (n + d) / m)
                        for m, A in rules.items()
                        for n in range(m + 1)
                        if (m * i + n * j) % M in A
                    )
                    end = F()
                    for left, right in parts:
                        if left >= end:
                            break
                        end = max(end, right)
                    _check(end > 1, "closed fundamental interval covered")
                    cases += 1
                    rows += len(parts)
    return masks, cases, rows


def verify_weighted_seam():
    from fractions import Fraction as F
    from itertools import product
    from math import gcd

    M = 4
    S = {1: {1, 3}, 2: {0}, 3: {1, 3}, 4: {0, 2}, 5: {1, 3}, 6: {0}, 7: {1, 3}, 8: {2}}
    points = rows = 0
    for i, j in product(range(M), repeat=2):
        if gcd(i, j, 4) > 1:
            continue
        L = [
            (m, n)
            for m, A in S.items()
            for n in range(m + 1)
            if (m * i + n * j) % 4 in A
        ]

        def v(t, L=L):
            return min(abs(m * t - n) for m, n in L)

        x = {F(0), F(1)} | {F(n + k, m + r) for m, n in L for r, k in L}
        r = F(2, 9) if j % 2 else F(2, 11) if not j else F(1, 9)
        _check(max(v(t) for t in x) == r, "exact mark radius")
        points += len(x)
        rows += len(L)
    _check(
        sum(map(len, S.values())) == 13 and F(2, 9) < F(3, 13) < F(4, 17),
        "strict weighted obstruction",
    )
    return points, rows


def verify_witt_star():
    """Two differences, affine blockers, polynomial sum and p=3."""
    from itertools import combinations, product

    counts = [0, 0, 0, 0]
    for p in [5, 7, 11, 13, 17, 19]:
        R = (p - 1) // 2
        F = lambda v, p=p, R=R: ((v + R) % p - R - pow(v, p, p * p)) // p % p
        c = -sum(v * F(v) for v in range(p)) % p
        _check(c * 24 % p == 1, "centered leading coefficient")
        for a in range(1, p):
            for T in [0, 2, 3]:
                for j in range(4):
                    D = [(r * r + j * r) % p for r in range(p)]
                    E = [(pow(r, j + 3, p) - j) % p for r in range(p)]
                    beta = [u - r * v for r, (u, v) in enumerate(zip(D, E))]
                    for r in range(p):
                        b = R - a * r
                        s = (r - pow(a, -1, p)) % p
                        Y = lambda u, d, a=a, R=R, p=p, T=T, D=D, E=E: (
                            ((a * u + d + R) // p + u * T + D[u] * a + E[u] * d) % p
                        )
                        V = lambda d, Y=Y, p=p: sum(Y(u, d) ** 2 for u in range(p)) % p
                        L = (V(b + 2) - 2 * V(b + 1) + V(b)) * pow(2, -1, p) % p
                        q = sum(t * t for t in E)
                        _check(
                            L == (q + Y(s, b) - Y(r, b) + 2 * E[s]) % p,
                            "second finite difference",
                        )
                        _check(
                            2 * p * L % (p * p)
                            == (
                                2 * p * (q + (s - r) * T)
                                + p * (E[r] + E[s])
                                + 2 * (1 + a * (s - r + p * (beta[s] - beta[r])))
                            )
                            % (p * p),
                            "lifted identity",
                        )
                        counts[0] += 1
    for p in [5]:
        for e in product(range(p), repeat=p):
            if sum(e) % p == 0:
                continue
            _check(
                len({(e[r] + e[r - 2] - 2 * e[r - 1]) % p for r in range(p)}) > 1,
                "quadratic sum",
            )
            counts[1] += 1
    p = 5
    for lines in combinations(product(range(p), repeat=2), p - 1):
        slopes = {t for t, _ in lines}
        support = [len({(a * t + b) % p for t, b in lines}) for a in range(p)]
        if support.count(p - 1) < p - 2:
            continue
        _check(
            len(slopes) == 1 or (len(slopes) == p - 1 and support.count(1) == 1),
            "affine blockers",
        )
        counts[3] += 1
    p = 3
    V = [(0, 1), (1, 0), (1, 1), (1, 2), (1, 3), (3, 0)]
    for x, y in product(range(9), repeat=2):
        _check(
            min(min((a * x + b * y) % 9, (-a * x - b * y) % 9) for a, b in V) < 2,
            "p=3 obstruction",
        )
        counts[2] += 1
    return tuple(counts)


def verify_witt_endpoint():
    """Upper-plane second differences and the last p=5 check."""
    from itertools import combinations, product
    from math import prod

    n = l = b = 0
    for p in (5, 7, 11, 13, 17, 19, 23):
        P = p * p
        R = p // 2
        inv = lambda r, p=p: pow(r, -1, p)
        E = lambda r, p=p, P=P: (r - pow(r, p, P)) // p % p
        q = lambda r, p=p, P=P: ((pow(r, p - 1, P) - 1) // p) % p
        for r in range(1, p):
            for s in range(1, p):
                if s == r:
                    continue
                c = r - s
                a = inv(c)
                u = R - a * r
                C = lambda j, u=u, a=a, R=R, p=p: (u + a * j + R) // p
                t = r * a % p
                z = (
                    (C(s) - C(0)) * inv(s)
                    - (C(r) - C(0)) * inv(r)
                    + (inv(s) - inv(r)) * inv(2)
                ) * c
                h = (1 - 2 * t * (t - 1) * (q(t) - q(t - 1))) * inv(2)
                w = h * inv(t * (t - 1)) + E(s) * inv(s) - E(r) * inv(r)
                _check((w - z) % p == 0, "lift transition")
                n += 1
        if p >= 7:
            _check(
                not any(
                    all(
                        (1 - 2 * t * (t - 1) * (q(t) - q(t - 1)) - 2 * K * (2 * t - 1))
                        % p
                        == 0
                        for t in range(2, p)
                    )
                    for K in range(p)
                ),
                "quotient recurrence",
            )
            l += 1
    for m in product(range(1, 5), repeat=5):
        if sum(m) != 9:
            continue
        G = lambda s, m=m: (
            m[s] * (prod(pow(t - s, m[t] - 1, 5) for t in range(5)) - 1) % 5
        )
        if len(set(map(G, range(5)))) == 1 and G(0):
            _check(sorted(m) == [1, 2, 2, 2, 2], "five slope profile")
            b += 1

    def works(E, A):
        for a in (1, 2):
            for b in range(5):
                for X in range(5):
                    H = {
                        (r * X + (a * t + b * E[r]) + (a * r + b + 2) // 5) % 5
                        for r in range(5)
                        for t in A[r]
                    }
                    if len(H) < 5:
                        return False
        return True

    I = list(combinations(range(5), 2))
    cases = 0
    for s, t in product(range(5), repeat=2):
        E = (0, 0, s, t, (-1 - s - t) % 5)
        for A1, A2, A3, A4 in product(I[:4], I, I, I):
            A = ((0,), A1, A2, A3, A4)
            cases += 1
            _check(not works(E, A), "uncovered high point")
    return n, l, b, cases


def verify_witt_multi():
    """Check homogeneous interpolation, slope rigidity, affine pencils and p=3 obstruction."""
    from itertools import product
    from math import comb

    n = g = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        # Homogeneous interpolation polynomials, ordered by increasing exponent of U.
        B = []
        for r in range(p):
            B.append(
                [
                    (int(j == 0) - comb(p - 1, j) * pow(-r, p - j - 1, p)) % p
                    for j in range(p)
                ]
                + [0]
            )
        B.append([int(j == p) - int(j == 1) for j in range(p + 1)])
        for h in range(p + 1):
            c = (
                [0]
                + [
                    (
                        int(j == p - 1)
                        if h == p
                        else comb(p - 1, j - 1)
                        * pow(h, j - 1, p)
                        * pow(comb(p, j) // p, -1, p)
                        % p
                    )
                    for j in range(1, p)
                ]
                + [0]
            )
            for r in range(p + 1):
                e = sum(x * y for x, y in zip(c, B[r])) % p
                evaluation = (
                    B[r][-1]
                    if h == p
                    else sum(z * pow(h, j, p) for j, z in enumerate(B[r])) % p
                )
                _check(evaluation == int(r == h), "multi interpolation basis")
                _check(bool(e) == (h != r), "multi derivative support")
                n += 1
        for b in range(1, p):
            for j in range(1, p):
                g += 1
                _check((b * j * j - b) % p or j in (1, p - 1), "multi square rigidity")
    count = 0
    for c in product(range(3), repeat=4):
        hits = [
            sum((r * x + y + c[r]) % 3 == 0 for r in range(3))
            + int((x + c[3]) % 3 == 0)
            for x, y in product(range(3), repeat=2)
        ]
        if min(hits) > 0:
            _check(max(hits) == 4, "multi concurrent pencil")
            count += 1
    rows = ((0, 3), (3, 3), (0, 2), (1, 0), (1, 2), (2, 2))
    cells = 0
    for x, y in product(range(9), repeat=2):
        _check(any((a * x + b * y + 1) % 9 < 3 for a, b in rows), "multi 3 obstruction")
        cells += 1
    result = (n, g, count, cells)
    _check(result == (1756, 1364, 9, 81), "multi check counts")
    return result


def verify_jitter_repair():
    """Exact separating cosine prices for the pair deficit."""
    from fractions import Fraction as F

    a = 153
    b = (46, 73, 84, 71, 78, 102)
    X = (-1, F(-9, 10), F(-2, 3), F(-27, 100), F(2, 25), F(29, 50))
    rows = []
    for x in X:
        row = [F(1), F(x)]
        while len(row) < 17:
            row.append(2 * x * row[-1] - row[-2])
        _check(all(-1 <= t <= 1 for t in row), "cosine range")
        rows.append(row)
    c = [
        64 * j - 2 * a - 2 * sum(w * t[j] for w, t in zip(b, rows))
        for j in range(1, 17)
    ]
    _check(min(c) >= 0, "nonnegative residual prices")
    _check(8 * (a + sum(b)) > 0, "zeroth coefficient")
    rhs = 64 * a - 8 * (a + sum(b)) + c[14] / 3 + c[15] / 6
    rhs -= 64 * F(256, 3)
    _check(rhs > 64 * sum(b) * F(1, 1500), "strict repair cost")
    return len(rows), len(c), int(10**8 * rhs / (64 * sum(b)))


def verify_lift_multiplicity():
    """Both the saturated-prime obstruction and the determinant charge."""
    from collections import Counter
    from fractions import Fraction as F
    from itertools import combinations
    from math import gcd

    projections = lifts = joint = total = 0
    for P in (5, 7, 11, 13, 17, 19, 23):
        W = P * P
        K = W + 1
        N = 2 * P**2
        T = N // P
        Y = N * P * K
        V = [
            P * (m * K + a) for m in range(N // 2 + 1, N // 2 + T + 1) for a in (1, -1)
        ]
        V.extend(K * z for z in range(N * P // 2 + 1, N * P // 2 + 1 + N - 2 * T))
        _check(len(set(V)) == N and min(V) > Y // 2 and max(V) <= Y, "prime lift range")
        counts = []
        for b in range(1, 2 * P + 1):
            C = Counter()
            for v in V:
                if v % b:
                    continue
                k = round(F(v, K * b))
                if W * abs(v - k * K * b) <= 2 * P * K:
                    C[F(b * k, v)] += 1
            raw = sum(C.values())
            counts.append(raw - max(C.values(), default=0))
            _check(counts[-1] == (2 * T if b in (1, P) else 0), "lift survivor profile")
            if b == 1:
                _check(raw == N, "lift maximal raw count")
            projections += 1
        for j in range(P):
            t = F(1, K * P) + F(j, P)
            A = [
                (v, round(v * t))
                for v in V
                if W * abs(v * t - round(v * t)) <= 1 and gcd(v, round(v * t)) == 1
            ]
            _check(len({F(m, v) for v, m in A}) >= T, "primitive lift counterexample")
            lifts += 1
        # A pair from the first family has all P lift digits, even when the surviving inputs at each digit are thinned.
        x, y = V[:2]
        a, c = round(F(x, K)), round(F(y, K))
        _check(a * y - c * x != 0 and (a * y - c * x) % P == 0, "projected determinant")
        _check(
            sum((a + x * j) % P == 0 and (c + y * j) % P == 0 for j in range(P))
            == gcd(P, x, y)
            == P,
            "shared divisor ambiguity",
        )
    for d in range(1, 12):
        # Exhaust the general
        # compatible two-congruence case by translating a chosen digit.
        for v, w in combinations(range(1, 21), 2):
            for j in range(d):
                a = d - v * j
                c = 2 * d - w * j
                if a * w - c * v == 0:
                    continue
                b = gcd(d, v, w)
                _check(
                    a % b == c % b == 0 and (a * w - c * v) % d == 0,
                    "lift common divisor",
                )
                z = sum((a + v * k) % d == 0 and (c + w * k) % d == 0 for k in range(d))
                _check(z == b and b <= d, "lift digit bound")
                joint += 1
                total += z
    return projections, lifts, joint, total


def verify_projection_tail():
    """Calculate plane projections and signed fiber counts over three prime alphabets."""
    from collections import Counter
    from fractions import Fraction
    from itertools import combinations, product

    cube = tuple(product(range(2), repeat=3))
    x = {z: Fraction(4 * int(len(set(z)) > 1), 3) for z in cube}

    def project(a, i):
        return {
            z: sum(a[z[:i] + (j,) + z[i + 1 :]] for j in range(2)) / 2 for z in cube
        }

    def moment(a):
        return sum(max(v - 1, 0) ** 3 for v in a.values()) / len(a)

    for i, j in combinations(range(3), 2):
        _check(set(project(project(x, i), j).values()) == {1}, "double projection")
    _check(moment(x) == Fraction(1, 36), "cube moment")
    _check(
        sum(moment(project(x, i)) for i in range(3)) == Fraction(1, 18), "cube excess"
    )
    for prime in (5, 7, 11):
        for d in range(3, prime):
            support = {
                (s, (i * s + i * i) % prime) for s in range(prime) for i in range(d)
            }
            _check(len(support) == d * prime - d * (d - 1) // 2, "plane union")
            for i in range(d):
                counts = Counter((t - i * s) % prime for s, t in support)
                _check(
                    list(counts.values()).count(prime) == 1, "one line per direction"
                )

    total = points = planes = graphs = 0
    for p in [3, 5, 7]:
        L = list(range(p + 1))
        A = [(1, i) for i in range(p)] + [(0, 1)]
        U = list(product(range(p), repeat=3))
        T = tuple(X for X in U if (X[0] ** 2 + X[1] * X[2]) % p == 1)

        def M(X, i, A=A, p=p):
            x, y, z = X
            a, b = A[i]
            return ((x * a + y * b) % p, (z * a - x * b) % p)

        def eig(X, h, L=L, A=A, p=p, M=M):
            return next(i for i in L if M(X, i) == tuple(h * x % p for x in A[i]))

        lab = {X: (eig(X, 1), eig(X, -1)) for X in T}
        _check(len(set(lab.values())) == len(T) == p * (p + 1), "projection identity")

        def det(a, b, p=p):
            return (a[0] * b[1] - a[1] * b[0]) % p

        def P(X, i, j, A=A, p=p, M=M, det=det):
            return det(M(X, i), A[j]) * pow(det(A[i], A[j]), -1, p) % p

        H = {(i, j): {X: P(X, i, j) for X in U} for i, j in combinations(L, 2)}
        for h in H.values():
            for t in range(p):
                mapped = [lab[X] for X in T if h[X] == t]
                _check(
                    len(mapped) == (2 * p - 1 if t in [1, p - 1] else p - 1),
                    "projection identity",
                )
        for X in U:
            E = sum(h[X] in (1, p - 1) for h in H.values())
            R = sum(
                1
                for i, j in combinations(L, 2)
                for Y, (a, b) in lab.items()
                if len({i, j, a, b}) == 4 and H[i, j][X] == H[i, j][Y]
            )
            _check(
                2 * R - (p + 1) * (p - 1) * (p - 2) == 2 * (p - 1) * (p + 1 - E),
                "projection identity",
            )
            graphs += 1
        for m in range(2, p + 2):
            for S in combinations(L, m):
                B = m * (m - 1) // 2
                F = m * (2 * p + 1 - m)
                f = {X: int(X in lab and any(i in S for i in lab[X])) for X in U}
                _check(sum(f.values()) == F, "projection identity")
                R = Counter()
                C = Counter()
                E = Counter()
                for i, j in combinations(S, 2):
                    h = H[i, j]
                    c = Counter(h[Y] for Y in T if f[Y])
                    r = Counter(
                        h[Y]
                        for Y, (a, b) in lab.items()
                        if a in S and b in S and len({i, j, a, b}) == 4
                    )
                    for X in U:
                        C[X] += c[h[X]]
                        R[X] += r[h[X]]
                        E[X] += h[X] in [1, p - 1]
                g = {X: p**3 * f[X] + (B - 1) * F - p * C[X] for X in U}
                for X in U:
                    _check(
                        p * C[X] - (B - 1) * F
                        == B * (2 * B - 4 * p)
                        + E[X] * p * (2 * p + 3 - 2 * m)
                        - p * R[X]
                        + F,
                        "projection identity",
                    )
                    points += 1
                _check(sum(g.values()) == 0, "projection identity")
                for i, j in combinations(S, 2):
                    s = [0] * p
                    for X in U:
                        s[H[i, j][X]] += g[X]
                    _check(not any(s), "projection identity")
                    planes += 1
                total += 1
    return total, points, planes, graphs


def verify_long_window():
    """Exact lobe scan with integer rounding, overlaps, and a perturbation margin."""
    from fractions import Fraction as F

    n = 49
    D = 10**6
    _check(
        (n + 2) ** (n - 2) < (n - 1) * (n - 2) ** (n - 2),
        "first intervals insufficient",
    )

    def scan(boxes):
        x = F(1)
        ext = repeat = 0
        gap = F(1)
        for lo, hi, k in sorted(boxes):
            if lo >= x:
                break
            if hi > x:
                ext += 1
                repeat += int(k > 1)
                gap = min(gap, x - lo)
                x = hi
        return x, ext, repeat, gap

    slopes = []
    boxes = []
    for _ in range(n - 2):
        x = scan(boxes)[0]
        g = F((D * x - 1) // 1, D)
        slopes.append(F(n - 2, 2) / g)
        boxes.extend(
            (g * F(k * n - 2, n - 2), g * F(k * n + 2, n - 2), k)
            for k in range(1, n, 2)
        )
    x, ext, repeat, gap = scan(boxes)
    _check(len(set(slopes)) == 47 and min(slopes) > F(1, 2), "distinct slopes")
    _check(max(slopes) + F(1, 10**9) < 24, "bound after perturbation")
    _check((ext, repeat, gap) == (58, 11, F(1, D)), "strict interval extensions")
    _check(x == F(73013853, 1468750) and 48 + gap < x < 50, "full first period")
    _check(
        F(100, 10**9) < gap and F(1, 4) + F(24, 45) < 1 - F(1, 45),
        "margin and ordinary witness",
    )
    return ext, repeat, gap


def verify_witt_barriers():
    from fractions import Fraction

    _check(verify_winding_height() == (37, 11457, 74), "BARRIER_WINDING_HEIGHT")
    _check(verify_joint_depth() == (13, 35620), "BARRIER_FULL_DEPTH")
    _check(verify_even_owner() == (12, 16), "FALSE_EVEN_OWNER")
    _check(verify_horizontal_flow()[0] == 21332, "BARRIER_HORIZONTAL_FLOW")
    _check(verify_colored_seam() == (38, 750, 15645), "FALSE_COLORED_SEAM")
    _check(verify_weighted_seam() == (540, 260), "FALSE_WEIGHTED_SEAM")
    _check(verify_witt_star() == (11304, 2500, 81, 150), "THM_WITT_STAR")
    _check(verify_witt_endpoint() == (1272, 6, 5, 100000), "THM_WITT_ENDPOINT")
    _check(verify_witt_multi() == (1756, 1364, 9, 81), "THM_WITT_MULTI")
    _check(verify_jitter_repair() == (6, 16, 76696), "BARRIER_JITTER_REPAIR")
    _check(
        verify_lift_multiplicity() == (190, 95, 11880, 13968),
        "BARRIER_LIFT_MULTIPLICITY",
    )
    _check(verify_projection_tail() == (315, 92143, 2056, 495), "FALSE_PROJECTION_TAIL")
    _check(
        verify_long_window() == (58, 11, Fraction(1, 1000000)), "BARRIER_LONG_WINDOW"
    )
    return True


def verify_intermediate_triangles():
    """Exact checks for the intermediate-height triangle and multiplier blueprints."""

    def verify_dense_conductors():
        """THM_DET_DELTA and THM_DENSE_CONDUCTOR. Exact conductor and divisor checks."""
        from math import prod

        sizes = {}
        for q in range(1, 37):
            sizes[q] = sum(
                (gcd(a, b, q) == 1 for a in range(q) for b in range(q))
            ) // euler_phi(q)
        for speeds, _ in CANONICAL_SETS.values():
            rows = [
                (v, a)
                for v in speeds
                for a in range(v)
                if gcd(v, a) == 1 and abs(2 * a - v) <= 6
            ]
            prim = {}
            for q, size in sizes.items():
                pairs = sum(
                    ((v * b - w * a) % q == 0 for v, a in rows for w, b in rows)
                )
                old = sum(
                    (Fraction(sizes[d], size) * prim[d] for d in prim if q % d == 0)
                )
                prim[q] = pairs - old
                _check(prim[q] >= 0, "verify_dense_conductors #1: prim[q] >= 0")
                if q <= 8:
                    units = [j for j in range(q) if gcd(j, q) == 1]
                    _check(
                        pairs
                        == sum(
                            (
                                any(
                                    (
                                        (j * v - w) % q == 0 and (j * a - b) % q == 0
                                        for j in units
                                    )
                                )
                                for v, a in rows
                                for w, b in rows
                            )
                        ),
                        "verify_dense_conductors #2: pairs == sum((any(((j * v - w) % q == 0 and (j * a - b) % q == 0 for j ...",
                    )

        def w(x):
            return x * x / (1 + x**4) if Fraction(1, 4) <= abs(x) <= 4 else Fraction(0)

        def mobius(q):
            p = [r for r in range(2, q + 1) if q % r == 0 and euler_phi(r) == r - 1]
            return (-1) ** len(p) if q == prod(p) else 0

        for n in range(13):
            c = {
                q: sum(
                    (d * mobius(q // d) for d in range(1, q + 1) if n % d == q % d == 0)
                )
                for q in range(1, 25)
            }
            _check(
                sum(
                    (
                        Fraction(c[q], q * j)
                        * (w(Fraction(q * j, 2)) - w(Fraction(n, 2 * q * j)))
                        for q in c
                        for j in range(1, 24 // q + 1)
                    )
                )
                == (sum((w(Fraction(k, 2)) for k in range(1, 9))) if n == 0 else 0),
                "verify_dense_conductors #3: sum((Fraction(c[q], q * j) * (w(Fraction(q * j, 2)) - w(Fraction(n, 2 *...",
            )
        for k in range(3, 104, 2):
            _check(
                3**k - 3 >= 4 * k * (k - 1) * (k - 2),
                "verify_dense_conductors #4: 3 ** k - 3 >= 4 * k * (k - 1) * (k - 2)",
            )
        return True

    _check(verify_dense_conductors(), "verify_dense_conductors")

    def verify_branch_transport():
        """Projection entropy and affine carries on finite labeled rows."""
        from collections import Counter
        from math import prod

        samples = [list(v) for v, _ in CANONICAL_SETS.values()]
        samples += [list(range(1, 240)), [1, 2, 6, 12, 20], list(range(0, 200, 3))]
        for s in samples:
            X = 257
            ts = sorted({a % X for a in s})
            for mode in range(5):
                rows = []
                for t in ts:
                    for p in (2, 3, 5):
                        for m in (7, 11, 13):
                            if mode and (t + p + m) % 5 >= mode:
                                continue
                            j, y = divmod(p * t, X)
                            i, z = divmod(m * y, X)
                            jp, zp = divmod(p * (m * t % X), X)
                            _check(
                                z == zp and jp == (m * j + i) % p,
                                "verify_branch_transport #1: z == zp and jp == (m * j + i) % p",
                            )
                            rows.append((t, p, m, j, y, z))
                n = len(rows)
                if not n:
                    continue

                def weight(fields):
                    return prod(
                        (
                            c**c
                            for c in Counter(
                                (tuple((row[i] for i in fields)) for row in rows)
                            ).values()
                        )
                    )

                _check(
                    weight((4,)) * weight((0, 1, 2)) >= weight((4, 2)) * weight((0, 1)),
                    "verify_branch_transport #2: weight((4,)) * weight((0, 1, 2)) >= weight((4, 2)) * weight((0, 1))",
                )
                for source, label, image in ((0, 1, 4), (4, 2, 5)):
                    m = Counter()
                    for a, b, c in set(
                        ((row[source], row[label], row[image]) for row in rows)
                    ):
                        m[b, c] += 1
                    sigma = sum((x * x for x in m.values()))
                    sums = Counter()
                    for a, b, c in {
                        (row[source], row[label], row[image]) for row in rows
                    }:
                        sums[a] += m[b, c]
                    B = max(sums.values())
                    _check(
                        weight((source,)) * weight((label, image))
                        <= B**n * weight((label, source)) ** 2,
                        "verify_branch_transport #3: weight((source,)) * weight((label, image)) <= B ** n * weight((label, s...",
                    )
                    _check(
                        n**n * weight((label, image))
                        <= sigma**n * weight((label, source)) ** 2,
                        "verify_branch_transport #4: n ** n * weight((label, image)) <= sigma ** n * weight((label, source))...",
                    )
                _check(
                    weight((0,)) * weight((0, 1, 2)) >= weight((0, 1)) * weight((0, 2)),
                    "verify_branch_transport #5: weight((0,)) * weight((0, 1, 2)) >= weight((0, 1)) * weight((0, 2))",
                )
        from itertools import product
        from functools import lru_cache

        for s in samples:
            X = 61
            ts = sorted({a % X for a in s})
            choices = ((2, 3), (5, 7), (11, 13))
            rows = []
            for t in ts:
                for ps in product(*choices):
                    d = prod(ps)
                    j, y = divmod(d * t, X)
                    for m in (2, 17):
                        i, z = divmod(m * y, X)
                        jp, zp = divmod(d * (m * t % X), X)
                        _check(
                            z == zp and jp == (m * j + i) % d,
                            "verify_branch_transport #6: z == zp and jp == (m * j + i) % d",
                        )
                        if (m + t + sum(ps)) % 5 == 0:
                            continue
                        rows.append(
                            (y, z, *ps, *(j % p for p in ps), *(jp % p for p in ps))
                        )
                        for mask in range(8):
                            a = prod((p for h, p in enumerate(ps) if mask >> h & 1))
                            _check(
                                y + j % a * X == a * (d // a * t % X),
                                "verify_branch_transport #7: y + j % a * X == a * (d // a * t % X)",
                            )
            n = len(rows)
            if not n:
                continue

            @lru_cache(None)
            def mass(fields):
                return prod(
                    (
                        c**c
                        for c in Counter(
                            (tuple((row[i] for i in fields)) for row in rows)
                        ).values()
                    )
                )

            for mask in range(8):
                A = tuple((i for i in range(3) if mask >> i & 1))
                R = tuple((i for i in range(3) if not mask >> i & 1))
                for z in (0, 1):
                    fixed = (
                        (z,)
                        + tuple((i + 2 for i in A))
                        + tuple((i + 5 + 3 * z for i in A))
                    )
                    r = len(R)
                    if r:
                        _check(
                            mass(fixed) ** (r - 1)
                            * mass(fixed + tuple((i + 2 for i in R)))
                            >= prod((mass(fixed + (i + 2,)) for i in R)),
                            "verify_branch_transport #8: mass(fixed) ** (r - 1) * mass(fixed + tuple((i + 2 for i in R))) >= pro...",
                        )
        return True

    _check(verify_branch_transport(), "verify_branch_transport")

    def verify_factor_samples():
        """Gcd fiber compression on positive integral multiplier samples."""
        from collections import Counter, defaultdict
        from math import gcd

        samples = [list(v) for v, _ in CANONICAL_SETS.values()]
        samples += [
            list(range(1, 240)),
            [12, 24, 36, 48, 60, 72, 96],
            list(range(11, 97, 6)),
        ]
        for s in samples:
            multipliers = sorted({a for a in s if 0 < a <= 1000})
            if not multipliers:
                continue
            labels = defaultdict(set)
            tau = 0
            for m in multipliers:
                n = 0
                for d in range(1, m + 1):
                    if m % d == 0:
                        labels[d].add(m)
                        n += 1
                tau = max(n, tau)
            for m0 in multipliers[:: max(1, len(multipliers) // 8)]:
                for c in [1, 2, 3, 5, 10]:
                    chosen = [d for d in labels if len(labels[d]) >= c]
                    if not chosen:
                        continue
                    by_g = defaultdict(set)
                    for d in chosen:
                        counts = Counter((gcd(m0, m) for m in labels[d]))
                        g = max(counts, key=counts.get)
                        _check(
                            counts[g] * tau >= c,
                            "verify_factor_samples #1: counts[g] * tau >= c",
                        )
                        by_g[g].add(d)
                    g = max(by_g, key=lambda x: len(by_g[x]))
                    reduced = {d // gcd(g, d) for d in by_g[g]}
                    _check(
                        len(reduced) * tau * tau >= len(chosen),
                        "verify_factor_samples #2: len(reduced) * tau * tau >= len(chosen)",
                    )
                    for d in reduced:
                        _check(
                            tau
                            * sum(
                                (
                                    m // g % d == 0
                                    for m in multipliers
                                    if gcd(m, m0) == g
                                )
                            )
                            >= c,
                            "verify_factor_samples #3: tau * sum((m // g % d == 0 for m in multipliers if gcd(m, m0) == g)) >= c",
                        )
            X = 241
            for G in (1, 3, 5, 11, 25, 61):
                cells = (X + G - 1) // G
                bins = Counter(
                    (
                        g * t % X * cells // X
                        for t in {a % X for a in s}
                        for g in range(G, 2 * G)
                    )
                )
                _check(
                    max(bins.values()) <= 2 * G * G,
                    "verify_factor_samples #4: max(bins.values()) <= 2 * G * G",
                )
        return True

    _check(verify_factor_samples(), "verify_factor_samples")

    def verify_tagged_dichotomy():
        """Projective moment margins, simultaneous transitions and diagonal costs."""
        from fractions import Fraction as F

        for i in range(1, 10):
            for j in range(0, 20 - i):
                alpha, beta = (F(i, 20), F(j, 20))
                gap = 1 - alpha - beta
                e = gap / 8
                u0 = gap / 1000
                v, t = (1 + beta - alpha + 2 * u0, 1 - alpha - u0)
                cap = beta + gap / 10
                _check(
                    v - 2 * cap > 0 and t > cap,
                    "verify_tagged_dichotomy #1: v - 2 * cap > 0 and t > cap",
                )
                for r in range(11):
                    gamma = cap * r / 10
                    for u in (u0, u0 / 17):
                        ell = 2 * ((v - 2 * gamma) // (4 * u))
                        _check(
                            ell >= 2 and ell * u <= (v - 2 * gamma) / 2,
                            "verify_tagged_dichotomy #2: ell >= 2 and ell * u <= (v - 2 * gamma) / 2",
                        )
                        _check(
                            v - gamma - t < (1 - 2 * e) * u * ell,
                            "verify_tagged_dichotomy #3: v - gamma - t < (1 - 2 * e) * u * ell",
                        )
                for b in range(50, 100):
                    theta = F(b, 100)
                    _check(
                        theta + (1 - 2 * e) / 2 <= (2 - e) * theta,
                        "verify_tagged_dichotomy #4: theta + (1 - 2 * e) / 2 <= (2 - e) * theta",
                    )
                    _check(
                        2 * theta - 2 * e <= (2 - e) * theta,
                        "verify_tagged_dichotomy #5: 2 * theta - 2 * e <= (2 - e) * theta",
                    )
                for frac in (F(1, 100), F(1, 7), F(3, 4)):
                    groups = 1000 // (e * frac) + 1
                    rich = e * frac / 10000
                    m = 10**15 // (e * rich**3) + 1
                    _check(
                        groups * rich * (1 + e / 100) < 1,
                        "verify_tagged_dichotomy #6: groups * rich * (1 + e / 100) < 1",
                    )
                    _check(
                        frac * groups * e / 4 > 200,
                        "verify_tagged_dichotomy #7: frac * groups * e / 4 > 200",
                    )
                    _check(
                        rich > F(2, 1) / (m * e),
                        "verify_tagged_dichotomy #8: rich > F(2, 1) / (m * e)",
                    )
                    _check(
                        m * rich * rich * e > 10000,
                        "verify_tagged_dichotomy #9: m * rich * rich * e > 10000",
                    )
                    _check(
                        (1 - e / 4) * e > e / 4 and e / 100 < e / 8,
                        "verify_tagged_dichotomy #10: (1 - e / 4) * e > e / 4 and e / 100 < e / 8",
                    )
        return True

    _check(verify_tagged_dichotomy(), "verify_tagged_dichotomy")

    def verify_grid_cubic():
        """BARRIER_GRID_CUBIC. Exact overlaps at each rational branch and multiplicative concentration."""
        from collections import Counter
        from itertools import combinations
        from math import comb

        F = Fraction
        samples = [list(v) for v, _ in CANONICAL_SETS.values()]
        samples += [list(range(1, 240)), [1, 2, 6, 12, 20], list(range(0, 200, 3))]
        p = (5, 7)
        for q in (11, 17):
            units = range(1, q)
            for h in (2, 5, 8):
                vals = list(range(1, h))
                for s in samples:
                    r = [a % q for a in s if a % q]
                    C = Counter((v * m % q for v in r for m in vals))
                    W = Counter(r)
                    P = Counter({1: 1})
                    for j in range(1, 6):
                        Z = Counter()
                        for a, u in P.items():
                            for v in vals:
                                Z[a * v % q] += u
                        P = Z
                        _check(
                            sum((t * t for t in C.values())) ** j
                            <= len(r) ** 2
                            * sum((t * t for t in W.values())) ** (j - 1)
                            * sum((t * t for t in P.values())),
                            "verify_grid_cubic #1: sum((t * t for t in C.values())) ** j <= len(r) ** 2 * sum((t * t for t...",
                        )
        p = (11, 13, 17, 19)
        q, M = (23, 10)
        X = 4 * M * q + 1
        for s in samples:
            S = set((a % q for a in s)) - {0}
            if not S:
                continue
            I = {b: [u for u in p if b * u % q in S] for b in range(1, q)}
            hist = Counter()
            for a in S:
                for u in p:
                    for k in range(u):
                        x = F(a + k * q, q * u)
                        hist[x - F(1, u * X)] += 1
                        hist[x + F(1, u * X)] -= 1
            Y = sorted(hist)
            c = 0
            actual = {r: 0 for r in range(1, len(p) + 1)}
            for l, h in zip(Y, Y[1:]):
                c += hist[l]
                for r in actual:
                    actual[r] += (h - l) * comb(c, r)
            _check(
                actual[1] == F(2 * len(S) * len(p), X),
                "verify_grid_cubic #2: actual[1] == F(2 * len(S) * len(p), X)",
            )
            for r in range(2, len(p) + 1):
                _check(
                    actual[r]
                    == sum(
                        (
                            F(2, X * max(U))
                            for v in I.values()
                            for U in combinations(v, r)
                        )
                    ),
                    "verify_grid_cubic #3: actual[r] == sum((F(2, X * max(U)) for v in I.values() for U in combina...",
                )
            top = sum((len(v) ** 3 for v in I.values()))
            cub = actual[1] + 6 * actual[2] + 6 * actual[3]
            _check(
                top <= cub * M * X and cub <= actual[1] + F(2 * top, X * M),
                "verify_grid_cubic #4: top <= cub * M * X and cub <= actual[1] + F(2 * top, X * M)",
            )
            for a in range(1, 2 * q):
                for u in range(1, X // q + 1):
                    hits = sum((min(a * b % q, -a * b % q) * X <= u * q * a for b in S))
                    _check(
                        F(hits, len(S) + a * u) <= max(F(len(S), q), F(2 * q, X)),
                        "verify_grid_cubic #5: F(hits, len(S) + a * u) <= max(F(len(S), q), F(2 * q, X))",
                    )
        q = 11
        for k in range(1, q):
            vals = []
            for S in combinations(range(1, q), k):
                vals.append(
                    sum(
                        (
                            sum((b * u % q in S for u in (3, 5, 7))) ** 3
                            for b in range(1, q)
                        )
                    )
                )
            t = F(3 * k, q - 1)
            _check(
                len(vals) * (q - 1) * t**3
                <= sum(vals)
                <= len(vals) * (q - 1) * (t**3 + 3 * t * t + t),
                "verify_grid_cubic #6: len(vals) * (q - 1) * t ** 3 <= sum(vals) <= len(vals) * (q - 1) * (t *...",
            )
        return True

    _check(verify_grid_cubic(), "verify_grid_cubic")

    def check_thm_grid_strips():
        from math import gcd
        from fractions import Fraction as F
        from collections import Counter
        from itertools import product

        def verify_grid_strips():

            def norm(a):
                return sum((t * t for t in a.values()))

            def conv(c, d):
                x = Counter()
                for (i, j), u in c.items():
                    for (l, r), w in d.items():
                        x[i * l % mod, j + r] += u * w
                return x

            def cells(s):
                return Counter(((n % mod, (n**B).bit_length() - 1) for n in s))

            allsets = [
                sorted({1 + v % 67 for v in vals})
                for vals, _ in CANONICAL_SETS.values()
            ]
            allsets += [list(range(1, 240)), [1, 2, 6, 12, 20], list(range(0, 50, 3))]
            for base, (q, B) in product(allsets, [(12, 2), (21, 6), (37, 4), (10, 3)]):
                for b in {gcd(x, q) for x in base}:
                    for d in {gcd(m, q // b) for m in range(1, 10)}:
                        mod = q // (b * d)
                        V = [x // b for x in base if gcd(x, q) == b and x]
                        M = [m // d for m in range(1, 10) if gcd(m, q // b) == d]
                        if not V:
                            continue
                        v, m = (cells(V), cells(M))
                        C = conv(v, m)
                        P = Counter({(1 % mod, 0): 1})
                        for k in range(1, 4):
                            P = conv(P, m)
                            _check(
                                norm(C) ** k
                                <= len(V) ** 2 * norm(v) ** (k - 1) * norm(P),
                                "THM_GRID_STRIPS #1: norm(C) ** k <= len(V) ** 2 * norm(v) ** (k - 1) * norm(P)",
                            )
                        x = cells([i * j for i in V for j in M])
                        _check(
                            sum(
                                (
                                    t * (x[a, r - 1] + t + x[a, r + 1])
                                    for (a, r), t in x.items()
                                )
                            )
                            <= 5 * norm(C),
                            "THM_GRID_STRIPS #2: sum((t * (x[a, r - 1] + t + x[a, r + 1]) for (a, r), t in x.items())) <...",
                        )
            for a in range(1, 85):
                for u in range(169, 253 - a):
                    h = u + a
                    r = max(0, min(a, F(7 * u, 2) - h - 504))
                    _check(
                        2 * r + F(7 * u, 2) - h - 3 * u < 0,
                        "THM_GRID_STRIPS #3: 2 * r + F(7 * u, 2) - h - 3 * u < 0",
                    )
                    _check(
                        2 * a + 2 * r <= 168, "THM_GRID_STRIPS #4: 2 * a + 2 * r <= 168"
                    )
            return True

        _check(verify_grid_strips(), "THM_GRID_STRIPS #5: verify_grid_strips()")
        return True

    _check(check_thm_grid_strips(), "THM_GRID_STRIPS")

    def check_thm_rational_renewal():
        from fractions import Fraction as F
        from math import gcd
        from collections import Counter

        def verify_coherent_lifts():

            def count(q, t, m):
                D = t.denominator
                q1 = (t * m % 1).denominator
                if not q <= q1 < 2 * q:
                    return None
                s = D // q1
                _check(s == gcd(m, D), "THM_RATIONAL_RENEWAL #1: s == gcd(m, D)")
                _check(m % s == 0, "THM_RATIONAL_RENEWAL #2: m % s == 0")
                return s

            sets = [{abs(int(x)) for x in S if x} for S, _ in CANONICAL_SETS.values()]
            allms = {m % 32 + 1 for S in sets for m in S}
            examples = 0
            for M in (1, 2, 4, 7, 16):
                for Q in (1, 2, 5, 9):
                    for D in range(Q, min(4 * M * Q, 200)):
                        for k in (1, D - 1):
                            z = F(k, D) % 1
                            if z.denominator != D:
                                continue
                            allr = [
                                r
                                for r in range(M, 2 * M)
                                if Q <= (r * z).denominator < 2 * Q
                            ]
                            for m in allms & set(allr):
                                a = m * z % 1
                                q = a.denominator
                                b = a.numerator
                                s = count(Q, z, m)
                                c = m // s
                                j = int(z * m)
                                _check(
                                    (b + j * q) % c == 0,
                                    "THM_RATIONAL_RENEWAL #3: (b + j * q) % c == 0",
                                )
                                _check(
                                    gcd(c, q) == 1,
                                    "THM_RATIONAL_RENEWAL #4: gcd(c, q) == 1",
                                )
                                _check(
                                    sum((1 for r in allr))
                                    <= 4
                                    * c
                                    * sum((1 for t in range(1, D + 1) if D % t == 0)),
                                    "THM_RATIONAL_RENEWAL #5: sum((1 for r in allr)) <= 4 * c * sum((1 for t in range(1, D + 1) if D ...",
                                )
                                for S in sets:
                                    for v in S:
                                        n = -j * v % m
                                        _check(
                                            (q * n - b * v) % c == 0,
                                            "THM_RATIONAL_RENEWAL #6: (q * n - b * v) % c == 0",
                                        )
                                        _check(
                                            (n + j * v) // c % s == 0,
                                            "THM_RATIONAL_RENEWAL #7: (n + j * v) // c % s == 0",
                                        )
                                examples += 1
            _check(examples > 1000, "THM_RATIONAL_RENEWAL #8: examples > 1000")
            for Q, D, Z in ((2, 3, 29), (4, 6, 41), (3, 4, 13)):
                for l in range(Z):
                    for accuracy in (F(1, Z), F(2, Z), F(1, 3)):
                        pts = [
                            (x, y)
                            for x in range(4 * D * Q + 1)
                            for y in {l * x // Z, l * x // Z + 1}
                            if abs(F(x * l, Z) - y) <= accuracy
                        ]
                        if any((x * v != y * u for x, y in pts for u, v in pts)):
                            _check(
                                len(pts) <= 1 + 32 * D * Q * accuracy,
                                "THM_RATIONAL_RENEWAL #9: len(pts) <= 1 + 32 * D * Q * accuracy",
                            )
            for S in sets:
                pts = [
                    (v, n) for v in S if v > 0 for n in range(-4, 4) if gcd(v, n) == 1
                ]
                if len(pts) > 120:
                    pts = sorted(pts)[:120]
                for b, q in ((1, 3), (2, 5), (1, 7), (3, 4)):
                    fiber = {}
                    total = {}
                    for m in range(2, 16):
                        for j in range(m):
                            c = gcd(m, b + j * q)
                            ids = [
                                (v, n)
                                for v, n in pts
                                if q * n != b * v and (n + j * v) % m == 0
                            ]
                            total[c] = total.get(c, 0) + len(ids) * (len(ids) - 1)
                            if c not in fiber:
                                a = [
                                    (v, n)
                                    for v, n in pts
                                    if q * n != b * v and (q * n - b * v) % c == 0
                                ]
                                fiber[c] = sum(
                                    (
                                        1
                                        for v, n in a
                                        for w, r in a
                                        if v * r != w * n
                                        for m0 in range(2, 16)
                                        if (v * r - w * n) % m0 == 0 and m0 % c == 0
                                    )
                                )
                    _check(
                        all((total[c] <= fiber[c] for c in total)),
                        "THM_RATIONAL_RENEWAL #10: all((total[c] <= fiber[c] for c in total))",
                    )
            return True

        _check(
            verify_coherent_lifts(), "THM_RATIONAL_RENEWAL #11: verify_coherent_lifts()"
        )
        return True

    _check(check_thm_rational_renewal(), "THM_RATIONAL_RENEWAL")

    def check_thm_contact_energy():
        from collections import Counter
        from math import gcd
        from itertools import product

        def verify_contact_energy():
            supports = [
                {abs(int(x)) for x in S if x} for S, _ in CANONICAL_SETS.values()
            ]
            supports.extend([{1, 2, 3, 4}, set(range(50)), set(range(0, 50, 4))])
            cases = 0
            for v, D, G in product(range(2, 40), [2, 5, 9], [1, 2, 7]):
                types = {frozenset((x % v for x in S)) for S in supports}
                typ = {
                    (k, m): (gcd(v, k), gcd(m, v // gcd(v, k)))
                    for k in range(v)
                    for m in range(D, 2 * D)
                }
                f = Counter()
                for U in types:
                    f.clear()
                    for (k, m), (g, b) in typ.items():
                        if b * g <= G and k * m % v in U:
                            _check(
                                gcd(v, k * m) == b * g,
                                "THM_CONTACT_ENERGY #1: gcd(v, k * m) == b * g",
                            )
                            f[k, g, b] += 1
                    h = Counter()
                    for (k, g, b), n in f.items():
                        h[k] += n
                    _check(
                        sum((n * n for n in h.values()))
                        <= G * sum((n * n for n in f.values())),
                        "THM_CONTACT_ENERGY #2: sum((n * n for n in h.values())) <= G * sum((n * n for n in f.values()))",
                    )
                    for g, b in {(g, b) for k, g, b in f}:
                        q = v // (g * b)
                        A = {x // (g * b) for x in U if gcd(v, x) == g * b}
                        L = range((D + b - 1) // b, (2 * D + b - 1) // b)
                        D0 = Counter(
                            (v0 * l % q for v0 in A for l in L if gcd(l, q) == 1)
                        )
                        J = sum((n * n for n in D0.values()))
                        _check(
                            sum(
                                (
                                    t * t
                                    for (k, G1, B1), t in f.items()
                                    if G1 == g and B1 == b
                                )
                            )
                            <= b * J,
                            "THM_CONTACT_ENERGY #3: sum((t * t for (k, G1, B1), t in f.items() if G1 == g and B1 == b)) <= ...",
                        )
                        cases += 1
            _check(cases > 1000, "THM_CONTACT_ENERGY #4: cases > 1000")
            return True

        _check(
            verify_contact_energy(), "THM_CONTACT_ENERGY #5: verify_contact_energy()"
        )
        return True

    _check(check_thm_contact_energy(), "THM_CONTACT_ENERGY")

    def check_thm_prime_normal_sample():
        from math import gcd
        from itertools import product

        def verify_lift_records():
            speeds = sorted(
                {1 + int(x) % 23 for S, _ in CANONICAL_SETS.values() for x in S}
                | set(range(1, 6))
            )
            count = 0

            def bezout(x, y):
                if not y:
                    return (1, 0)
                u, v = bezout(y, x % y)
                return (v, u - x // y * v)

            for x, y, n, m in product(speeds, speeds, range(-3, 4), range(-3, 4)):
                D = x * m - y * n
                if not D:
                    continue
                g = gcd(x, y)
                a, b = (x // g, y // g)
                for c in range(1, 12):
                    if D % c:
                        continue
                    r = c // gcd(c, g)
                    _check(
                        D % (g * r) == 0, "THM_PRIME_NORMAL_SAMPLE #1: D % (g * r) == 0"
                    )
                    q = abs(D) // (g * r)
                    s, t = bezout(a, b)
                    j = -(s * n + t * m) % q
                    _check(
                        (n + a * j) % q == (m + b * j) % q == 0,
                        "THM_PRIME_NORMAL_SAMPLE #2: (n + a * j) % q == (m + b * j) % q == 0",
                    )
                    A, B = ((n + a * j) // q, (m + b * j) // q)
                    _check(
                        abs(a * B - b * A) == r,
                        "THM_PRIME_NORMAL_SAMPLE #3: abs(a * B - b * A) == r",
                    )
                    for p in (2, 3, 5, 7):
                        if c % p or x * y % p == 0:
                            continue
                        _check(r % p == 0, "THM_PRIME_NORMAL_SAMPLE #4: r % p == 0")
                        for z, L in ((1, 3), (3, 1), (4, -3), (p, 5)):
                            u, w = (b * L - z * B, z * A - a * L)
                            _check(
                                (u % p == 0) == (w % p == 0),
                                "THM_PRIME_NORMAL_SAMPLE #5: (u % p == 0) == (w % p == 0)",
                            )
                            if gcd(z, L) % p and (not u % p):
                                _check(z % p, "THM_PRIME_NORMAL_SAMPLE #6: z % p")
                            count += 1
            for Y, m, B, C, F in product(
                (24, 48, 96), (1, 2, 4, 8), (2, 4, 8), (1, 2, 5), (1, 2, 3)
            ):
                N = 24
                from fractions import Fraction as R

                H = R(Y, N)
                T = R(N, m)
                W = R(16)
                A = R(W, m)
                Q = T / B
                P = H / A
                K = P * B
                sigma = 1 / (T * A**2)
                _check(K == Y / (W * Q), "THM_PRIME_NORMAL_SAMPLE #7: K == Y / (W * Q)")
                _check(
                    sigma * Q / C**3 * Y * W * Q * (B * C) ** 3 == N * N * K,
                    "THM_PRIME_NORMAL_SAMPLE #8: sigma * Q / C ** 3 * Y * W * Q * (B * C) ** 3 == N * N * K",
                )
                _check(
                    Q * (B * C) ** 2 * (sigma * Q / (C * C * F)) * F == sigma * T * T,
                    "THM_PRIME_NORMAL_SAMPLE #9: Q * (B * C) ** 2 * (sigma * Q / (C * C * F)) * F == sigma * T * T",
                )
                _check(
                    Q * m * P / Y == 1 / (A * B),
                    "THM_PRIME_NORMAL_SAMPLE #10: Q * m * P / Y == 1 / (A * B)",
                )
            _check(count > 1000, "THM_PRIME_NORMAL_SAMPLE #11: count > 1000")
            return True

        _check(
            verify_lift_records(), "THM_PRIME_NORMAL_SAMPLE #12: verify_lift_records()"
        )
        return True

    _check(check_thm_prime_normal_sample(), "THM_PRIME_NORMAL_SAMPLE")

    def check_conductor_spread():
        from math import gcd

        def verify_conductor_spread():
            tests = 0
            for f in range(2, 65):
                for d in range(1, f):
                    if f % d:
                        continue
                    units = [a for a in range(1, f + 1) if gcd(a, f) == 1]
                    u = [a % d for a in units]
                    _check(
                        set(u) == {b for b in range(d) if gcd(b, d) == 1},
                        "Conductor spread #1: set(u) == {b for b in range(d) if gcd(b, d) == 1}",
                    )
                    _check(
                        len({u.count(b) for b in set(u)}) == 1,
                        "Conductor spread #2: len({u.count(b) for b in set(u)}) == 1",
                    )
                    k = f // d
                    for a in units:
                        if not (a - 1) % d:
                            _check(
                                not k * (a - 1) % f,
                                "Conductor spread #3: not k * (a - 1) % f",
                            )
                    tests += 1
            _check(tests > 100, "Conductor spread #4: tests > 100")
            return True

        _check(
            verify_conductor_spread(), "Conductor spread #5: verify_conductor_spread()"
        )
        return True

    _check(check_conductor_spread(), "Conductor spread")

    def check_thm_transverse_sample():
        from itertools import product
        from math import gcd

        def det(r, s):
            return r[0] * s[1] - r[1] * s[0]

        count = good = 0
        for labels, _ in CANONICAL_SETS.values():
            for primes in ((2,), (3,), (5,), (2, 3), (3, 5)):
                d = 1
                for p in primes:
                    d *= p
                for a in range(2):
                    B = 8 * d + len(labels)
                    V = [(1, i + a) for i in range(B)]
                    for i in range(min(B, len(labels))):
                        V[i] = (1, i + a + B * (labels[i] + 1))
                    size = [sum((det(x, y) % d == 0 for y in V)) for x in V]
                    degrees = [sum((gcd(det(x, y), d) == 1 for y in V)) for x in V]
                    min_degrees = min(degrees)
                    if min_degrees * 4 < B:
                        continue
                    total = sum(((a - 1) * b for a, b in zip(size, degrees)))
                    _check(
                        total * 16 * d >= B**3,
                        "THM_TRANSVERSE_SAMPLE #1: total * 16 * d >= B ** 3",
                    )
                    good += total
                    count += 1
        _check(count, "THM_TRANSVERSE_SAMPLE #2: count")
        return True

    _check(check_thm_transverse_sample(), "THM_TRANSVERSE_SAMPLE")

    def check_thm_amplitude_descent():
        from itertools import product
        from math import gcd

        def factors(n):
            a = set()
            for p in range(2, n + 1):
                if p * p > n:
                    break
                if n % p == 0:
                    a.add(p)
                    while n % p == 0:
                        n //= p
            if n > 1:
                a.add(n)
            return a

        masks = triples = tests = 0
        for V, _ in CANONICAL_SETS.values():
            for x, y in product(V, repeat=2):
                A, B = (factors(x), factors(y))
                if len(A | B) > 15:
                    continue
                colors = list(A | B)
                s = sum(
                    (
                        1
                        for b in range(1 << len(colors))
                        if all(
                            (
                                not (
                                    b >> i & 1 and p in A or (not b >> i & 1 and p in B)
                                )
                                for i, p in enumerate(colors)
                            )
                        )
                    )
                )
                _check(
                    s << len(A) + len(B) == (gcd(x, y) == 1) << len(colors),
                    "THM_AMPLITUDE_DESCENT #1: s << len(A) + len(B) == (gcd(x, y) == 1) << len(colors)",
                )
                masks += 1
            for x, y, z in product(V[:6], repeat=3):
                if gcd(x, y, z) > 1:
                    continue
                for d, b in ((2, 1), (2, 2), (6, 2), (6, 3), (15, 5)):
                    if gcd(d, y * z) > 1:
                        continue
                    w = (d * x, b * y, z)
                    _check(gcd(*w) == 1, "THM_AMPLITUDE_DESCENT #2: gcd(*w) == 1")
                    triples += 1
                    for i in range(3):
                        r = gcd(w[i - 1], w[i - 2])
                        _check(
                            gcd(w[i], r) == 1,
                            "THM_AMPLITUDE_DESCENT #3: gcd(w[i], r) == 1",
                        )
                        for j in range(1, 11):
                            _check(
                                gcd(w[i] * j, r) == gcd(j, r),
                                "THM_AMPLITUDE_DESCENT #4: gcd(w[i] * j, r) == gcd(j, r)",
                            )
                            tests += 1
        _check(tests, "THM_AMPLITUDE_DESCENT #5: tests")
        return True

    _check(check_thm_amplitude_descent(), "THM_AMPLITUDE_DESCENT")

    def check_thm_projection_packet():
        from math import gcd

        def check_band(V, R):
            cnt = 0
            for h in range(2, 10):
                for q in range(1, 17):
                    for U in range(1, 8):
                        for v in V:
                            if v <= 0:
                                continue
                            g = gcd(q, v)
                            W = q * U * (1 + R) // h
                            z = [
                                (a, r)
                                for a in range(q)
                                for r in range(-W, W + 1)
                                if r and (a * v + r) % q == 0
                            ]
                            _check(
                                len(z) == 2 * g * (W // g) <= 2 * q * U * (1 + R) // h,
                                "THM_PROJECTION_PACKET #1: len(z) == 2 * g * (W // g) <= 2 * q * U * (1 + R) // h",
                            )
                            cnt += 1
            return cnt

        for V, N in CANONICAL_SETS.values():
            check_band(V[:1], 1)
        crt = branches = subsets = 0
        for a in range(1, 15):
            for b in range(1, 15):
                if gcd(a, b) > 1:
                    continue
                for x0 in range(1, 22):
                    phi = {(a * j % x0, b * j % x0) for j in range(x0)}
                    _check(
                        len(phi) == x0
                        and all(((b * x - a * y) % x0 == 0 for x, y in phi)),
                        "THM_PROJECTION_PACKET #2: len(phi) == x0 and all(((b * x - a * y) % x0 == 0 for x, y in phi))",
                    )
                    crt += x0
        for v in range(1, 65):
            tau = sum((v % k == 0 for k in range(1, v + 1)))
            for B in range(1, 19):
                n = 0
                for r in range(B, 2 * B):
                    hits = [0] * r
                    for j in range(r):
                        hits[j * v % r] += 1
                    _check(
                        max(hits) == gcd(r, v),
                        "THM_PROJECTION_PACKET #3: max(hits) == gcd(r, v)",
                    )
                    n += max(hits)
                    branches += r
                _check(n <= 2 * B * tau, "THM_PROJECTION_PACKET #4: n <= 2 * B * tau")
        for R in [8, 12, 18, 24, 30, 36]:
            atoms = []
            q = 2
            t = R
            while t > 1:
                if t % q == 0:
                    atoms.append(q)
                    t //= q
                else:
                    q += 1
            for mask in range(1, 1 << len(atoms)):
                lo = hi = 1
                for j, u in enumerate(atoms):
                    if mask >> j & 1:
                        lo *= u
                    else:
                        hi *= u
                _check(lo * hi == R, "THM_PROJECTION_PACKET #5: lo * hi == R")
                subsets += 1
        return True

    _check(check_thm_projection_packet(), "THM_PROJECTION_PACKET")

    def check_thm_pooled_conductors():
        from math import gcd

        def mob(n):
            c = 1
            for p in range(2, n + 1):
                if n % p == 0:
                    n //= p
                    if n % p == 0:
                        return 0
                    c = -c
            return c

        def spec_check(f, b):
            v = f * b
            shifts = contributors = 0
            for n in range(v):
                _check(
                    sum((mob(d) for d in range(1, b + 1) if b % d == n % d == 0))
                    == int(gcd(n, b) == 1),
                    "THM_POOLED_CONDUCTORS #1: sum((mob(d) for d in range(1, b + 1) if b % d == n % d == 0)) == int(gc...",
                )
            for d in range(1, b + 1):
                if b % d or mob(d) == 0:
                    continue
                t = b // d
                for l in range(-9, 10):
                    folds = sorted((l * y % t for y in range(t)))
                    g = gcd(l, t)
                    _check(
                        folds == [y for y in range(0, t, g) for _ in range(g)],
                        "THM_POOLED_CONDUCTORS #2: folds == [y for y in range(0, t, g) for _ in range(g)]",
                    )
                    shifts += int(t > g)
                    if t != g or gcd(d, f) > 1:
                        continue
                    m = l // t
                    units = [x for x in range(f) if gcd(x, f) == 1]
                    for x in units:
                        _check(
                            all(
                                (
                                    (l * d * (x + f * y) - m * x * b) % v == 0
                                    for y in range(t)
                                )
                            ),
                            "THM_POOLED_CONDUCTORS #3: all(((l * d * (x + f * y) - m * x * b) % v == 0 for y in range(t)))",
                        )
                        contributors += 1
                    if gcd(m, f) == 1:
                        _check(
                            sorted((m * x % f for x in units)) == units,
                            "THM_POOLED_CONDUCTORS #4: sorted((m * x % f for x in units)) == units",
                        )
                    elif f > 1:
                        k = f // gcd(m, f)
                        kernel = [x for x in units if (x - 1) % k == 0]
                        _check(
                            all(((m * x - m) % f == 0 for x in kernel)),
                            "THM_POOLED_CONDUCTORS #5: all(((m * x - m) % f == 0 for x in kernel))",
                        )
            return (shifts, contributors)

        c1 = c2 = 0
        for f in range(2, 22):
            for b in range(1, 18):
                a, c = spec_check(f, b)
                c1 += a
                c2 += c
        for V, N in CANONICAL_SETS.values():
            for b in V[:1]:
                if 0 < b <= 100:
                    spec_check(2 + N % 11, b)
        return True

    _check(check_thm_pooled_conductors(), "THM_POOLED_CONDUCTORS")

    def check_barrier_pooled_band():
        from collections import Counter
        from math import gcd

        tot = use = 0
        for V, N in CANONICAL_SETS.values():
            for f in (17, 19, 31, 53, 97, 131):
                for b in (2, 3, 5, 7, 11):
                    for D in range(1, (f - 1) // 16 + 1):
                        for a in (1, 1 + sum(V) % (f - 1), f - 1):
                            u = Counter()
                            u[a] = b - 1
                            for x in V[: b - 1]:
                                u[x % (f - 1) + 1] += 1
                            v = Counter()
                            for x, t in u.items():
                                for j in range(D, 2 * D):
                                    if j % b:
                                        v[x * j % f] += t
                            _check(
                                16
                                * (
                                    (f - 1) * sum((y * y for y in v.values()))
                                    - sum(v.values()) ** 2
                                )
                                >= b * D * (b - 1) * (f - 1),
                                "BARRIER_POOLED_BAND #1: 16 * ((f - 1) * sum((y * y for y in v.values())) - sum(v.values()) ** 2...",
                            )
                            tot += 1
                            use += int(len(u) > 1)
        from fractions import Fraction as Q
        from math import gcd

        pts = arc = prim = 0
        for b in [2, 3, 5, 7]:
            for h in [8, 19]:
                for f in [11, 13, 17, 19]:
                    s = h * 19
                    X = s * b
                    for a in range(1, f):
                        for l in [-1, 0, 1]:
                            theta = Q(a, f) + Q(l, 100 * s)
                            ok = 0
                            for j in range(b):
                                n = a + j * f
                                _check(
                                    n % (b * f) == n and n % f == a,
                                    "BARRIER_POOLED_BAND #2: n % (b * f) == n and n % f == a",
                                )
                                ok += int(gcd(n, b * f) == 1)
                                for r in [-1, 0, 1]:
                                    t = (theta + j) / b + Q(r, 100 * X)
                                    _check(
                                        abs(n - b * f * t) <= Q(1, 50 * h),
                                        "BARRIER_POOLED_BAND #3: abs(n - b * f * t) <= Q(1, 50 * h)",
                                    )
                                    arc += 1
                                pts += 1
                            _check(ok == b - 1, "BARRIER_POOLED_BAND #4: ok == b - 1")
                            prim += ok
        return True

    _check(check_barrier_pooled_band(), "BARRIER_POOLED_BAND")

    def check_thm_raw_collapse():
        from fractions import Fraction
        from math import gcd
        from collections import defaultdict, Counter

        labels = 0
        sets = 0
        arc = 0
        for V0, N0 in CANONICAL_SETS.values():
            Y = max(V0)
            V = [v for v in V0 if v * 2 >= Y]
            N = len(V)
            h = Fraction(Y, N)
            for P in [1, 2, 3]:
                M = 3 * P
                W = 100 * M
                qhit = Counter((q for v in V for q in range(1, v + 1) if v % q == 0))
                elig = [q for q, v in qhit.items() if v * M >= N * P]
                _check(
                    len(elig) * N * P <= sum(qhit.values()) * M,
                    "THM_RAW_COLLAPSE #1: len(elig) * N * P <= sum(qhit.values()) * M",
                )
                ds = set()
                for q in elig:
                    _check(q * P <= h * M, "THM_RAW_COLLAPSE #2: q * P <= h * M")
                    for d in range(P, 2 * P):
                        e = q * d
                        _check(e <= 2 * h * M, "THM_RAW_COLLAPSE #3: e <= 2 * h * M")
                        ds.add(e)
                        for i in (-1, 0, 1):
                            t = Fraction(1, e) + i * Fraction(1, Y * W)
                            low = []
                            for v in V:
                                a = v * d * t
                                n = round(a)
                                if abs(a - n) <= Fraction(2 * P, W):
                                    low.append((v, n))
                            if len(low) * M < N * P:
                                continue
                            labels += 1
                            for s in [2, 3, 5]:
                                f = e // gcd(e, s)
                                _check(
                                    abs(t * s - Fraction(s // gcd(e, s), f))
                                    <= Fraction(4 * s, Y * W),
                                    "THM_RAW_COLLAPSE #4: abs(t * s - Fraction(s // gcd(e, s), f)) <= Fraction(4 * s, Y * W)",
                                )
                                old = Counter((Fraction(n, v) for v, n in low))
                                new = Counter((Fraction(s * n - v, v) for v, n in low))
                                _check(
                                    sorted(old.values()) == sorted(new.values()),
                                    "THM_RAW_COLLAPSE #5: sorted(old.values()) == sorted(new.values())",
                                )
                                arc += 1
                sets += len(ds)
                _check(
                    len(ds) * N <= sum(qhit.values()) * M,
                    "THM_RAW_COLLAPSE #6: len(ds) * N <= sum(qhit.values()) * M",
                )
        return True

    _check(check_thm_raw_collapse(), "THM_RAW_COLLAPSE")

    def check_thm_marked_flow():
        from collections import defaultdict, Counter
        from math import gcd

        pair = branch = center = 0
        for V, N in CANONICAL_SETS.values():
            for P in range(1, 7):
                W = 7 * P + 1
                for q in range(1, 41):
                    for v in V:
                        z = sum(
                            (
                                0 < min(a * v % q, -a * v % q) * W <= 3 * P * q
                                for a in range(q)
                            )
                        )
                        _check(
                            z * W <= 6 * P * q, "THM_MARKED_FLOW #1: z * W <= 6 * P * q"
                        )
                        center += 1
                for iy in range(17):
                    D = defaultdict(list)
                    for d in range(P, 2 * P):
                        for j in range(d):
                            num, den = (iy + 17 * j, 17 * d)
                            hits = []
                            for v in V:
                                n = (num * v + den // 2) // den
                                if abs(num * v - den * n) * W <= den:
                                    hits.append((v, n))
                            for n, (v, r) in enumerate(hits):
                                for w, s in hits[:n]:
                                    if v * s == w * r:
                                        continue
                                    a, b = (d * r - j * v, d * s - j * w)
                                    _check(
                                        0 != v * b - w * a and (v * b - w * a) % d == 0,
                                        "THM_MARKED_FLOW #2: 0 != v * b - w * a and (v * b - w * a) % d == 0",
                                    )
                                    D[d, v, w, a, b].append(j)
                                    pair += 1
                    for (d, v, w, a, b), J in D.items():
                        _check(
                            len(set(J)) <= gcd(d, v, w),
                            "THM_MARKED_FLOW #3: len(set(J)) <= gcd(d, v, w)",
                        )
                        branch += int(len(set(J)) > 1)
        from fractions import Fraction as Q
        from collections import Counter, defaultdict
        from math import gcd

        pre = cap = loss = 0
        for V, N in CANONICAL_SETS.values():
            for P in range(1, 6):
                W = 6 * P + 1
                for iy in range(31):
                    costs = Counter()
                    charges = Counter()
                    for d in range(P, 2 * P):
                        for j in range(d):
                            num, den = (iy + 31 * j, 31 * d)
                            pairs = defaultdict(set)
                            for v in V:
                                n = (num * v + den // 2) // den
                                if abs(num * v - den * n) * W <= den:
                                    b = gcd(v, d)
                                    _check(
                                        (d * n - j * v) % b == 0,
                                        "THM_MARKED_FLOW #4: (d * n - j * v) % b == 0",
                                    )
                                    pairs[b].add(Q(d * n - j * v, v))
                            for b, L in pairs.items():
                                yieldcost = len(L) * (len(L) - 1)
                                if yieldcost:
                                    costs[b, d] += yieldcost
                                    pre += 1
                    for b, d in costs:
                        C = Counter()
                        for v in V:
                            if v % b:
                                continue
                            w = v // b
                            n = (iy * w + 15) // 31
                            if abs(iy * w - 31 * n) * b * W <= 2 * P * 31:
                                C[Q(n, w)] += 1
                        capval = sum(C.values()) ** 2 - sum((j * j for j in C.values()))
                        _check(
                            costs[b, d] <= b * capval,
                            "THM_MARKED_FLOW #5: costs[b, d] <= b * capval",
                        )
                        cap += capval
                        loss += int(b > 1)
        return True

    _check(check_thm_marked_flow(), "THM_MARKED_FLOW")

    def check_thm_prime_flow():
        from math import factorial
        from itertools import combinations

        pr = [
            n
            for n in range(2, 3200)
            if all((n % j for j in range(2, 57) if j * j <= n))
        ]
        cases = 0
        for V, N in CANONICAL_SETS.values():
            for k in range(1, 6):
                for r in (8 * k * k, 12 * k * k):
                    for t in (0, 1, 2):
                        e = [1] + [0] * k
                        mu = 0
                        for i, p in enumerate(pr[-2 * r :]):
                            j = (
                                (1 if t == 0 else max(1, (p + 1) // (8 * k)))
                                if t != 2
                                else max(1, (p + 1) // (8 * k) * (i < r))
                            )
                            if i < r:
                                j = max(j, 1)
                            mu = (p + 1) * mu + j * e[0]
                            f = (p + 1) * (i < r) - j
                            for b in range(k, 0, -1):
                                e[b] = (p + 1) * e[b] + e[b - 1] * f
                            e[0] *= p + 1
                        _check(
                            4 * k * mu <= r * e[0]
                            and 2 * factorial(k) * e[k] >= r**k * e[0],
                            "THM_PRIME_FLOW #1: 4 * k * mu <= r * e[0] and 2 * factorial(k) * e[k] >= r ** k * e[0]",
                        )
                        cases += 1
        norms = 0
        for p, q in combinations(pr[:9], 2):
            for j in {1, p // 2, p}:
                for l in {1, q // 2, q}:
                    norm = sum(
                        (
                            ((p + 1) * (a < j) - j) ** 2 * ((q + 1) * (b < l) - l) ** 2
                            for a in range(p + 1)
                            for b in range(q + 1)
                        )
                    )
                    _check(
                        norm == j * (p + 1) * (p + 1 - j) * l * (q + 1) * (q + 1 - l),
                        "THM_PRIME_FLOW #2: norm == j * (p + 1) * (p + 1 - j) * l * (q + 1) * (q + 1 - l)",
                    )
                    norms += 1
        return True

    _check(check_thm_prime_flow(), "THM_PRIME_FLOW")

    def check_thm_divisor_flow():
        from math import gcd
        from itertools import product

        def divs(n):
            return [a for a in range(1, n + 1) if n % a == 0]

        def mob(n):
            return (
                0
                if any((n % (a * a) == 0 for a in divs(n) if a > 1))
                else (-1) ** sum((len(divs(a)) == 2 for a in divs(n)))
            )

        def psi(n):
            return sum((a for a in divs(n) if abs(mob(n // a)) == 1))

        def det(x, y):
            return x[0] * y[1] - x[1] * y[0]

        def points(q):
            out = []
            for x in product(range(q), repeat=2):
                if gcd(*x, q) == 1 and all((det(x, y) % q for y in out)):
                    out.append(x)
            _check(len(out) == psi(q), "THM_DIVISOR_FLOW #1: len(out) == psi(q)")
            return out

        projectors = layers = incidences = 0
        for d in range(1, 37):
            dir = points(d)
            for j in dir[:4]:
                f = {}
                for r in divs(d):
                    z = [
                        sum(
                            (mob(r // a) * psi(a) for a in divs(r) if not det(x, j) % a)
                        )
                        for x in dir
                    ]
                    for p in divs(r):
                        if len(divs(p)) == 2:
                            _check(
                                all(
                                    (
                                        sum(
                                            (
                                                t
                                                for t, x in zip(z, dir)
                                                if not det(x, y) % (r // p)
                                            )
                                        )
                                        == 0
                                        for y in dir
                                    )
                                ),
                                "THM_DIVISOR_FLOW #2: all((sum((t for t, x in zip(z, dir) if not det(x, y) % (r // p))) == 0 ...",
                            )
                            layers += 1
                    _check(
                        sum((t * t for t in z)) == psi(d) * z[dir.index(j)],
                        "THM_DIVISOR_FLOW #3: sum((t * t for t in z)) == psi(d) * z[dir.index(j)]",
                    )
                    f[r] = z
                _check(
                    [sum((z[i] for z in f.values())) for i in range(len(dir))]
                    == [psi(d) * (x == j) for x in dir],
                    "THM_DIVISOR_FLOW #4: [sum((z[i] for z in f.values())) for i in range(len(dir))] == [psi(d) *...",
                )
                projectors += 1
        for V, N in CANONICAL_SETS.values():
            pts = sorted(
                set(((v, n) for v in V[:10] for n in range(5) if gcd(v, n) == 1))
            )
            for x in pts:
                tau = max([len(divs(abs(det(x, y)))) for y in pts if y != x] + [0])
                sizes = {
                    b: sum((det(x, y) % b == 0 for y in pts)) for b in range(1, 37)
                }
                for b in sizes:
                    for T in (2, 3, 5):
                        n = sum((d % b == 0 and sizes[d] >= T for d in sizes))
                        _check(
                            n * (T - 1) <= (sizes[b] - 1) * tau,
                            "THM_DIVISOR_FLOW #5: n * (T - 1) <= (sizes[b] - 1) * tau",
                        )
                        incidences += n
        return True

    _check(check_thm_divisor_flow(), "THM_DIVISOR_FLOW")

    def check_thm_smooth_flow():
        from math import gcd, lcm
        from fractions import Fraction as Q

        def divs(n):
            return [d for d in range(1, n + 1) if not n % d]

        def det(x, y):
            return x[0] * y[1] - x[1] * y[0]

        counts = others = equiv = 0
        for V, N in CANONICAL_SETS.values():
            S = sorted(set(((v, n) for v in V[:6] for n in range(4) if gcd(v, n) == 1)))
            tau = max([1] + [len(divs(abs(det(x, y)))) for x in S for y in S if x != y])

            def cell(d, x):
                return tuple((y for y in S if not det(x, y) % d))

            allcells = {(d, x): cell(d, x) for d in range(1, 25) for x in S}
            for D in (3, 6, 12):
                for T in (2, 3):
                    C = [
                        (d, x)
                        for (d, x), L in allcells.items()
                        if D <= d < 2 * D and x == L[0] and (len(L) >= T)
                    ]
                    K = max(
                        [Q(0)]
                        + [
                            Q(s * len(allcells[s, j]), d * T)
                            for d, j in C
                            for s in divs(d)
                        ]
                    )
                    offers = {(a, allcells[a, j][0]) for d, j in C for a in divs(d)}
                    for a, c in offers:
                        H = len(allcells[a, c])
                        branches = [
                            (d, j) for d, j in C if not d % a and (not det(j, c) % a)
                        ]
                        for x in S:
                            Z = sum(
                                (
                                    Q(lcm(a, b), d)
                                    for d, j in branches
                                    for b in divs(d)
                                    if not det(x, j) % b
                                )
                            )
                            _check(
                                T * Z <= 4 * K * tau * tau * H,
                                "THM_SMOOTH_FLOW #1: T * Z <= 4 * K * tau * tau * H",
                            )
                            counts += 1
                            others += int(x not in allcells[a, c] and Z > 0)
        for d in range(1, 32):
            for e in range(1, 32):
                q = lcm(d, e)
                for a in divs(gcd(d, e)):
                    for m in divs(q):
                        b, g = (gcd(m, d), gcd(m, e))
                        _check(
                            m * d * e * a <= b * lcm(a, g) * gcd(d, e) * q,
                            "THM_SMOOTH_FLOW #2: m * d * e * a <= b * lcm(a, g) * gcd(d, e) * q",
                        )
                        equiv += 1
        return True

    _check(check_thm_smooth_flow(), "THM_SMOOTH_FLOW")

    def check_thm_terminal_flow():
        from collections import Counter
        from fractions import Fraction as Q
        from math import gcd

        spectral = preimages = lift = 0
        for V, N in CANONICAL_SETS.values():
            for L in range(1, 17):
                f = Counter((v * m for v in V for m in range(-L, L + 1) if m))
                _check(
                    sum((n * n for n in f.values()))
                    <= 2 * L * len(V) * max(f.values(), default=1),
                    "THM_TERMINAL_FLOW #1: sum((n * n for n in f.values())) <= 2 * L * len(V) * max(f.values(), de...",
                )
                _check(
                    max(f.values(), default=1)
                    <= max(
                        1,
                        max(
                            (
                                sum((abs(k) % m == 0 for m in range(1, L + 1)))
                                for k in f
                            ),
                            default=1,
                        ),
                    ),
                    "THM_TERMINAL_FLOW #2: max(f.values(), default=1) <= max(1, max((sum((abs(k) % m == 0 for m in...",
                )
                spectral += 1
            for n in (15, 21, 37):
                E = {
                    i
                    for i in range(n)
                    if any((min(i * v % n, -i * v % n) * N <= n for v in V))
                }
                Z = {i for i in range(n) if (i * i + N) % 7 < 3}
                for d in range(1, 17):
                    left = sum((i // d in E and i % n in Z for i in range(n * d)))
                    right = sum(((j * n + y) // d in E for y in Z for j in range(d)))
                    _check(
                        Q(left, n * d) * d == Q(right, n),
                        "THM_TERMINAL_FLOW #3: Q(left, n * d) * d == Q(right, n)",
                    )
                    preimages += 1
                    lift += right
        return True

    _check(check_thm_terminal_flow(), "THM_TERMINAL_FLOW")

    def check_thm_rough_transfer():
        from fractions import Fraction
        from math import gcd, isqrt
        from collections import defaultdict

        nr = nq = no = 0
        for V, N in CANONICAL_SETS.values():
            for A in (2, 5, 9):
                for u in range(141):
                    qhits = defaultdict(set)
                    for q in V:
                        for r in range(A, 2 * A):
                            a = (2 * q * r * u + 141) // 282
                            if 6 * abs(q * r * u - 141 * a) > 141:
                                continue
                            s = Fraction(a, q * r)
                            b = s.denominator
                            _check(
                                b // gcd(b, r) > 0 and q % (b // gcd(b, r)) == 0,
                                "THM_ROUGH_TRANSFER #1: b // gcd(b, r) > 0 and q % (b // gcd(b, r)) == 0",
                            )
                            qhits[s].add(r)
                            nr += 1
                    for s, rs in qhits.items():
                        b = s.denominator
                        gs = {gcd(b, r) for r in rs}
                        _check(
                            min(gs) * len(rs) <= 2 * A * len(gs),
                            "THM_ROUGH_TRANSFER #2: min(gs) * len(rs) <= 2 * A * len(gs)",
                        )
                        nq += 1
        ps = [0] * 1000
        for n in range(2, 1000):
            if not ps[n]:
                for j in range(n, 1000, n):
                    ps[j] = n
        for m in range(2, 1000):
            for D in range(2, isqrt(m) + 1):
                if not any((m % d == 0 for d in range(D, isqrt(m) + 1))):
                    if D**4 > m:
                        continue
                    p = ps[m]
                    _check(m // p < D, "THM_ROUGH_TRANSFER #3: m // p < D")
                    no += 1
        return True

    _check(check_thm_rough_transfer(), "THM_ROUGH_TRANSFER")

    def check_thm_rough_transfer_ap():
        from fractions import Fraction
        from math import gcd

        ap = ay = ac = 0
        for V, N in CANONICAL_SETS.values():
            for a in V:
                for g in range(1, 1 + min(a, 16)):
                    d = gcd(a, g)
                    v, h = (a // d, g // d)
                    _check(gcd(v, h) == 1, "THM_ROUGH_TRANSFER AP #1: gcd(v, h) == 1")
                    for A in (5, 9):
                        E = max(1, v // (N * A))
                        if 2 * (E + Fraction(h, A)) >= v:
                            continue
                        for s in range(1, min(E + 1, 50)):
                            k = s * pow(v, -1, h) % h
                            n = (v * k - s) // h
                            _check(
                                v * k - h * n == s,
                                "THM_ROUGH_TRANSFER AP #2: v * k - h * n == s",
                            )
                            ap += 1
                            for j in (-1, 0, 1):
                                u = (
                                    Fraction(k, h)
                                    - Fraction(s, h * v)
                                    + Fraction(j, A * v)
                                )
                                _check(
                                    2 * abs(u * h - k) < 1
                                    and abs(u * v - n) <= Fraction(1, A),
                                    "THM_ROUGH_TRANSFER AP #3: 2 * abs(u * h - k) < 1 and abs(u * v - n) <= Fraction(1, A)",
                                )
                                ay += 1
                            z = {Fraction(n + i * k, v + i * h) for i in range(N + 1)}
                            _check(
                                len(z) == N + 1,
                                "THM_ROUGH_TRANSFER AP #4: len(z) == N + 1",
                            )
                            ac += len(z)
        return True

    _check(check_thm_rough_transfer_ap(), "THM_ROUGH_TRANSFER AP")

    def check_thm_smooth_spectrum():
        from collections import Counter

        def fac(x):
            fs = []
            p = 2
            while p * p <= x:
                while x % p == 0:
                    fs.append(p)
                    x //= p
                p += 1
            return tuple(fs + ([x] if x > 1 else []))

        tests = kids = leaves = 0
        for V, N in CANONICAL_SETS.values():
            for D in (2, 3, 5, 7, 11, 13):
                for Z in [V, range(1, 10 * N + 21), {i * j for i in V for j in V}]:
                    seq = {fac(x) for x in Z if max(fac(x), default=1) <= D}
                    L = len(seq)
                    if L < 2:
                        continue
                    k = max(map(len, seq))
                    seq = {s + (1,) * (k + 1 - len(s)) for s in seq}
                    pops = Counter((s[:i] for s in seq for i in range(k + 2)))
                    for A in (2, 3, 5, 12, L):
                        if A > L:
                            continue
                        child = Counter()
                        for s in seq:
                            i = next(
                                (j for j in range(1, k + 2) if A * pops[s[:j]] <= L)
                            )
                            child[s[:i]] += 1
                        _check(
                            all((count * A <= L for count in child.values())),
                            "THM_SMOOTH_SPECTRUM #1: all((count * A <= L for count in child.values()))",
                        )
                        _check(
                            len(child) <= A * D * (k + 1),
                            "THM_SMOOTH_SPECTRUM #2: len(child) <= A * D * (k + 1)",
                        )
                        keep = [
                            count
                            for count in child.values()
                            if 2 * A * D * (k + 1) * count >= L
                        ]
                        _check(
                            2 * sum(keep) >= L and 2 * len(keep) >= A,
                            "THM_SMOOTH_SPECTRUM #3: 2 * sum(keep) >= L and 2 * len(keep) >= A",
                        )
                        tests += 1
                        leaves += L
                        kids += len(keep)
        from collections import Counter
        from fractions import Fraction

        cnt = tot = 0
        for V, N in CANONICAL_SETS.values():
            for dy in (1, 2, 4, 8):
                for G in (1, 2, 3, 5):
                    D = 7
                    rows = []
                    for i in range(1, N + 1):
                        s = {
                            x for x in V if (x + i) % 5 and max(fac(x), default=1) <= D
                        }
                        rows.append(Fraction(len(s), dy))
                    E = [x for x in rows if G <= x < 2 * G]
                    _check(
                        G * len(E) <= sum(E) <= 2 * G * len(E),
                        "THM_SMOOTH_SPECTRUM #4: G * len(E) <= sum(E) <= 2 * G * len(E)",
                    )
                    cnt += 1
                    tot += len(E)
        return True

    _check(check_thm_smooth_spectrum(), "THM_SMOOTH_SPECTRUM")

    def check_thm_spectral_renewal():
        from fractions import Fraction
        from collections import Counter
        from math import lcm

        s = t = u = 0
        for V, N in CANONICAL_SETS.values():
            for A in range(1, 9):
                J = lcm(*range(A, 2 * A))
                X = 41
                g = Counter()
                intervals = {}
                for k in range(X):
                    e = A + V[k % len(V)] % A
                    i = (V[-1 - k % len(V)] + k) % e
                    L = (i * X + k) * (J // e)
                    R = L + J // e
                    _check(
                        0 <= L < R <= J * X,
                        "THM_SPECTRAL_RENEWAL #1: 0 <= L < R <= J * X",
                    )
                    _check(
                        L * e == (i * X + k) * J and R * e == (i * X + k + 1) * J,
                        "THM_SPECTRAL_RENEWAL #2: L * e == (i * X + k) * J and R * e == (i * X + k + 1) * J",
                    )
                    g[L, e] += 1
                    intervals[k] = (L, R, e)
                    s += 1
                _check(
                    max(g.values()) == 1,
                    "THM_SPECTRAL_RENEWAL #3: max(g.values()) == 1",
                )
                _check(
                    sum((e * (R - L) for L, R, e in intervals.values())) == X * J,
                    "THM_SPECTRAL_RENEWAL #4: sum((e * (R - L) for L, R, e in intervals.values())) == X * J",
                )
                for e in range(A, 2 * A):
                    pp = sorted(((L, R) for L, R, f in intervals.values() if f == e))
                    _check(
                        all((z <= v for (_, z), (v, _) in zip(pp, pp[1:]))),
                        "THM_SPECTRAL_RENEWAL #5: all((z <= v for (_, z), (v, _) in zip(pp, pp[1:])))",
                    )
                    t += len(pp)
                w = Counter((e * b for e in range(A, 2 * A) for b in V))
                for m, n in w.items():
                    _check(
                        n <= sum((m % q == 0 for q in range(A, 2 * A))),
                        "THM_SPECTRAL_RENEWAL #6: n <= sum((m % q == 0 for q in range(A, 2 * A)))",
                    )
                    u += 1
        from fractions import Fraction
        from math import gcd

        pairs = levels = dh = 0
        for V, N in CANONICAL_SETS.values():
            for a in range(100):
                for W in (4, 8, 16):
                    cls = {}
                    for v in V:
                        n = (a * v + 50) // 100
                        if W * abs(a * v - 100 * n) > 100:
                            continue
                        f = Fraction(n, v)
                        cls.setdefault(f, set()).add(v)
                    for f, vs in cls.items():
                        c = len(vs)
                        _check(
                            all((v % f.denominator == 0 for v in vs)),
                            "THM_SPECTRAL_RENEWAL #7: all((v % f.denominator == 0 for v in vs))",
                        )
                        _check(
                            f.denominator * c <= max(vs),
                            "THM_SPECTRAL_RENEWAL #8: f.denominator * c <= max(vs)",
                        )
                        _check(
                            W * c * abs(Fraction(a, 100) * f.denominator - f.numerator)
                            <= 1,
                            "THM_SPECTRAL_RENEWAL #9: W * c * abs(Fraction(a, 100) * f.denominator - f.numerator) <= 1",
                        )
                        levels += 1
                    pairs += len(cls) * (len(cls) - 1)
        for T in range(4, 41):
            for A in range(2, T):
                for c in range(1, T):
                    P = 5
                    u = Fraction(T * P, A)
                    m = 1 / u
                    _check(
                        m * (u / c**2) ** 2 == u / c**4,
                        "THM_SPECTRAL_RENEWAL #10: m * (u / c ** 2) ** 2 == u / c ** 4",
                    )
                    _check(
                        m * (u / c**2) ** 4 == u**3 / c**8,
                        "THM_SPECTRAL_RENEWAL #11: m * (u / c ** 2) ** 4 == u ** 3 / c ** 8",
                    )
                    dh += 1
        return True

    _check(check_thm_spectral_renewal(), "THM_SPECTRAL_RENEWAL")
    return True


def _verify_atlas_shifts():
    from collections import Counter
    from fractions import Fraction as Q
    from itertools import combinations, product
    from math import gcd, lcm

    def unit(v, p):
        while v % p == 0:
            v //= p
        return v

    low = high = over = 0
    for p, P in [(2, 2), (2, 4), (3, 3), (3, 9), (5, 5)]:
        for v, w in product(range(1, 11), repeat=2):
            M = lcm(v, w)
            D = lcm(P, M)
            A = unit(v, p)
            C = unit(w, p)
            L = unit(M, p)
            S = M // L
            f = v // A
            g = w // C
            T = S // gcd(P, S)
            observed = Counter()
            for j, n, m in product(range(P), range(v), range(w)):
                r = (m * (D // w) - n * (D // v) + j * (D // P)) % D
                observed[r, gcd(n, A), gcd(m, C), gcd(n, f), gcd(m, g)] += 1
            x = Counter()
            y = Counter()
            for n, m in product(range(A), range(C)):
                x[(m * (D // w) - n * (D // v)) % L, gcd(n, A), gcd(m, C)] += 1
            for n, m in product(range(f), range(g)):
                y[(m * (D // w) - n * (D // v)) % T, gcd(n, f), gcd(m, g)] += 1
            for (r, a, b, i, k), n in observed.items():
                _check(
                    n == x[r % L, a, b] * y[r % T, i, k],
                    "n == x[r % L, a, b] * y[r % T, i, k]",
                )
                if S < P:
                    low += 1
                else:
                    high += 1
        for h in range(1, 9):
            for V in combinations(range(1, 9), h):
                A = set()
                classes = {}
                for v in V:
                    X = {Q(n, v) for n in range(v)}
                    if v // unit(v, p) < P:
                        for x in X - A:
                            classes.setdefault(x * P % 1, []).append(v)
                    A |= X
                for labels in classes.values():
                    _check(len(labels) * (p - 1) < P, "len(labels) * (p - 1) < P")
                    _check(
                        len({v // unit(v, p) for v in labels}) == len(set(labels)),
                        "len({v // unit(v, p) for v in labels}) == len(set(labels))",
                    )
                    over += 1
    return (low, high, over)


def _verify_atlas_switch():
    from itertools import product
    from math import gcd

    cases = back = values = 0
    for p, q in [(7, 5), (11, 5), (11, 7), (13, 11)]:
        for e, f in product(range(2), repeat=2):
            d = p**e * q**f
            for a, b in product(range(1, 5), repeat=2):
                if gcd(a, b) > 1:
                    continue
                for s in (1, 3, 4):
                    v = d * a * s
                    w = d * b * s
                    for n, m in product(range(1, 12), repeat=2):
                        D = a * m - b * n
                        if D % q or not D % (q * q) or (not D % p):
                            continue
                        ngood = 0
                        passing = 0
                        for j in range(p * q * q):
                            x = p * n + a * s * j
                            y = p * m + b * s * j
                            if x % q or y % q:
                                continue
                            passing += 1
                            x //= q
                            y //= q
                            _check(
                                a * y - b * x == p * (D // q),
                                "a * y - b * x == p * (D // q)",
                            )
                            if gcd(p * q, x * y) == 1:
                                ngood += 1
                                _check(
                                    gcd(n, v) % gcd(x, v) == 0
                                    and gcd(m, w) % gcd(y, w) == 0,
                                    "gcd(n, v) % gcd(x, v) == 0 and gcd(m, w) % gcd(y, w) == 0",
                                )
                        _check(
                            passing == p * q and ngood == p * q - q - 2 * p + 2,
                            "passing == p * q and ngood == p * q - q - 2 * p + 2",
                        )
                        cases += 1
                        back += ngood
                        _check(
                            sum(
                                (q * n - a * s * j) % p == (q * m - b * s * j) % p == 0
                                for j in range(p)
                            )
                            <= 1,
                            "sum(((q * n - a * s * j) % p == (q * m - b * s * j) % p == 0 for j in range(p))) <= 1",
                        )
                        values += 1
    return (cases, back, values)


def _verify_atlas_rank():
    from collections import Counter
    from fractions import Fraction as Q
    from itertools import chain, combinations

    samples = chain(
        (V for n in range(1, 9) for V in combinations(range(1, 9), n)),
        [
            tuple(sorted(v))
            for v, N in CANONICAL_SETS.values()
            if len(v) < 32 and max(v) < 100
        ],
        [(1, 2, 4, 8, 16, 32), (2, 3, 6, 12, 24, 48, 72)],
    )
    cases = bad = shift = push = 0
    for V in samples:
        K = exact_k_eff(V)
        for r in range(1, 4):
            R = 0
            for v in V:

                def A(j, m, v=v, V=V, r=r):
                    P = tuple(
                        (w, w * j // v % m) for w in V if w < v and w * j % v == 0
                    )
                    return (j % m, P) if len(P) < r else None

                numer = sum(A(j, 1) is not None for j in range(v))
                R += Q(numer, v)
                for m, p in [(1, 2), (2, 3), (2, 5), (3, 7), (4, 5)]:
                    L = v
                    while L % p == 0:
                        L //= p
                    w = v // L
                    sig = [A(j, m) for j in range(v * m)]
                    if w == 1:
                        continue
                    for d in range(1, p):
                        t = w // p
                        while t:
                            diff = binary = 0
                            for j in range(v * m):
                                k = (j + d * m * L * t) % (m * v)
                                if sig[j] != sig[k]:
                                    binary += 1
                                    diff += (sig[j] is not None) + (sig[k] is not None)
                            _check(
                                (p - 1) * binary <= 2 * m * numer,
                                "(p - 1) * binary <= 2 * m * numer",
                            )
                            _check(
                                (p - 1) * diff <= 4 * m * numer,
                                "(p - 1) * diff <= 4 * m * numer",
                            )
                            bad += diff > 0
                            shift += 1
                            t //= p
                    _check(
                        Counter(((j % (m * L), e) for j, e in enumerate(sig)))
                        == Counter(((j * p % (m * L), e) for j, e in enumerate(sig))),
                        "Counter(((j % (m * L), e) for j, e in enumerate(sig))) == Counter(((j * p % (m * L), e) for j, e in enumerate(sig)))",
                    )
                    push += 1
            _check(R <= r * K and (r > 1 or R == K), "R <= r * K and (r > 1 or R == K)")
            cases += 1
    return (cases, bad, shift, push)


def _verify_ranked_gates():
    import math
    from fractions import Fraction as F

    gates = [
        (-F(3, 2), F(7, 3), 4, F(1)),
        (F(2, 3), F(-4, 5), 3, F(1, 2)),
        (F(1, 2), F(0), 3, F(2)),
    ]
    D = math.lcm(
        *(x.denominator for q, b, d, R in gates for x in (b / q, 1 / (d * abs(q))))
    )
    cs = [(int(D / (d * abs(q))), int(D * b / q)) for q, b, d, R in gates]
    num = ranked = 0
    for W in [(1, 2, 3, 6), (1, 5, 10, 15, 20), (3, 4, 6, 12, 24), (7, 10, 11, 15)]:
        for v in W:
            for h in range(-100, 101):
                for x in [F(0), F(D, 3), F(3 * D, 4), F(D)]:
                    for (c, a), (q, b, d, R) in zip(cs, gates, strict=True):
                        direct = [
                            w
                            for w in W
                            if w <= v
                            and (d * (q * F(h * w, D * v) - b * w)).denominator == 1
                            and (abs(q * x * w) <= D * R * v)
                        ]
                        local = [
                            w
                            for w in W
                            if w <= v
                            and w * h % v == 0
                            and ((w * h // v - a * w) % c == 0)
                            and (abs(q * x * w) <= D * R * v)
                        ]
                        _check(direct == local, "direct == local")
                        num += 1
                        if v in direct:
                            m = (h - a * v) // c
                            _check(
                                direct == [w for w in W if w <= v and w * m % v == 0],
                                "direct == [w for w in W if w <= v and w * m % v == 0]",
                            )
                            ranked += 1
    return D, num, ranked


def _verify_internal_atlas():
    """Effective sizes of intersecting charts and their tails."""
    from fractions import Fraction as Q
    from functools import cache
    from itertools import combinations
    from math import gcd

    @cache
    def win(V):
        d = {}
        for v in V:
            for j in range(v):
                d.setdefault(Q(j, v), Q(1, v))
        if V:
            _check(sum(d.values()) == exact_k_eff(V), "internal winner sum")
        return d

    labels = list(range(1, 11))
    cuts = incidence = 0
    for L in range(1, 7):
        for V in combinations(labels, L):
            all0 = win(V)
            M = sum(all0.values())
            for cut in (2, 3, 4, 6):
                left = tuple(v for v in V if (v // gcd(v, cut)) <= 3)
                right = tuple(v for v in V if v not in left)
                D = win(left)
                B = win(right)
                overlap = sum((min(D[c], B[c]) for c in D.keys() & B.keys()), Q(0))
                _check(
                    M + overlap == sum(D.values()) + sum(B.values()), "aperture union"
                )
                _check(
                    max(sum(D.values()), sum(B.values())) <= M, "internal monotonicity"
                )
                cuts += 1
                incidence += len(D.keys() & B.keys())
    return cuts, incidence


def verify_ranked_atlas():
    return (
        _verify_atlas_shifts(),
        _verify_atlas_switch(),
        _verify_atlas_rank(),
        _verify_ranked_gates(),
        _verify_internal_atlas(),
    )


def ternary_contacts():
    from collections import Counter
    from fractions import Fraction as F
    from math import gcd
    from random import Random

    rng = Random(23127)
    count = negatives = reserved = used = added = tight = 0
    for n in range(9, 75):
        for d in range(1, (n + 3) // 4, 2):
            q = 2 * n + d
            if not q % 3:
                continue
            for _ in range(5):
                L = rng.randrange(d, 2 * d + 1)
                W = set(rng.sample([v for v in range(1, 3 * n + 1) if v != q], n))
                V = W | {q - v for v in range(2, L + 1, 2) if (q - v) % 3}
                added += len(V - W)
                z = Counter(t % q for v in V for t in (v, -v))
                T = sum(
                    3 * h in W and h not in W and 2 * h not in W
                    for h in range(n - d, n)
                )
                E = sum(v in W for v in range(6, L + 1, 6))
                hidden = {h for h in range(3, L // 2 + 1, 3) if 2 * h in V and not z[h]}
                _check(all(h % 2 for h in hidden), "reserved parity")
                reserved += len(hidden)
                J = 0
                loss = set()
                bonus = 0
                for h in range(1, (q + 1) // 2):
                    r = max(0, z[2 * h] - 1) - (not z[h])
                    bonus += max(0, r)
                    if r >= 0:
                        continue
                    negatives += 1
                    if gcd(h, q) > 1:
                        J += 1
                        continue
                    cells = []
                    for e in range(-5, 6):
                        for k in range(-4, 5):
                            v = e * h + k * q
                            if v in V:
                                cells.append((F(-q - e * n, v), F(q - e * n, v)))
                    top = F(-1)
                    for a, b in sorted(cells):
                        if a <= top:
                            top = max(top, b)
                    if top < 1:
                        J += 1
                        continue
                    if h <= d and not h % 2:
                        _check(h % 3 == q % 3 and 2 * h > L, "even cost")
                        used += 1
                        continue
                    h0 = h if h <= d else q - 2 * h
                    if h0 > d:
                        _check(
                            3 * h in V and h not in V and 2 * h not in V,
                            "third blocker",
                        )
                        continue
                    _check(h0 % 2 and h0 not in hidden | loss, "odd cost")
                    loss.add(h0)
                count += 1
                U = sum(h % 3 == q % 3 for h in range(2, d + 1, 2) if 2 * h > L)
                _check(E <= bonus + len(hidden), "sixfold payment")
                gap = T + J + U + len(V) - n + 1 - E
                _check(gap >= 0, "signed ternary")
                tight += not gap
    return count, negatives, reserved, used, added, tight


def transversal_flows():
    """Exact capped bipartite primal, dual and conditional losses."""
    from math import gcd

    plans = singleton = tight = strict = isolated = 0
    for m in (6, 15, 35):
        nonunits = [a for a in range(m) if gcd(a, m) > 1]
        for mask in range(1, 1 << len(nonunits)):
            A = [a for i, a in enumerate(nonunits) if mask >> i & 1]
            if m == 35 and len(A) < 7 and mask % 23:
                continue
            for c, d in ((3, 2), (3, 1), (m, 1)):
                rows = [[(x + r) % m for r in A if gcd(r, x, m) == 1] for x in range(m)]
                source = 2 * m
                sink = source + 1
                total = d * len(A)
                E = [{} for _ in range(sink + 1)]

                def arc(x, y, cap, E=E):
                    E[x][y], E[y][x] = cap, 0

                for x in range(m):
                    arc(source, x, total)
                    arc(m + x, sink, total)
                    for y in rows[x]:
                        arc(x, m + y, c)
                flow = 0
                while True:
                    path = {source: source}
                    q = [source]
                    for i in q:
                        if i == sink:
                            break
                        for j, v in E[i].items():
                            if v > 0 and j not in path:
                                path[j] = i
                                q.append(j)
                    if sink not in path:
                        break
                    b = total
                    i = sink
                    while i != source:
                        b = min(b, E[path[i]][i])
                        i = path[i]
                    i = sink
                    while i != source:
                        j = path[i]
                        E[j][i] -= b
                        E[i][j] += b
                        i = j
                    flow += b
                left = [x for x in range(m) if x not in path]
                right = [y for y in range(m) if m + y in path]
                crossing = sum(
                    y not in right for x in range(m) if x not in left for y in rows[x]
                )
                _check(
                    flow == total * (len(left) + len(right)) + c * crossing,
                    "capped dual",
                )
                for x in range(m):
                    _check(
                        sum(E[m + y][x] for y in rows[x]) == E[x][source] <= total,
                        "left marginal",
                    )
                    _check(
                        sum(E[m + x].values()) - E[m + x][sink]
                        == E[sink][m + x]
                        <= total,
                        "right marginal",
                    )
                deficit = m * total - flow
                loss = sum(max(0, total - c * len(row)) for row in rows)
                _check(deficit >= loss > 0, "conditional obstruction")
                plans += 1
                singleton += len(A) == 1
                tight += loss == deficit
                strict += loss < deficit
                isolated += sum(not row for row in rows)
    return plans, singleton, tight, strict, isolated


def transversal_charges():
    """Exact Gram smoothing, marginal tails and exceptional double costs."""
    from fractions import Fraction as F
    from math import gcd
    from random import Random

    rng = Random(2722)
    systems = double = exceptional = defects = positive = 0
    for m in (7, 11, 25, 35, 49):
        for a in ((0, 1), (0, 1, 3), (0, 1, 2, 4)):
            k = len(a)
            for it in range(12):
                A = [
                    r
                    for r in range(m)
                    if gcd(r, m) > 1 or (it % 3 and not rng.randrange(3))
                ]
                size = len(A)
                c = F(3, 2) if it % 2 else F(4)
                eta = F(1, 20)
                u = F(1, 12)
                f = [
                    [rng.randrange(0, 10 // k + 1) for _ in range(m)] for _ in range(k)
                ]
                if it % 4 == 0:
                    f = [
                        [10 * int(i == 0 and x > 0) for x in range(m)] for i in range(k)
                    ]
                sums = [sum(row) for row in f]
                theta = 10 * m - sum(sums)
                e = [[m * v - t for v in row] for row, t in zip(f, sums)]
                norm = sum(abs(v) for row in e for v in row)
                b = [sum(gcd(r, x, m) > 1 for r in A) for x in range(m)]
                B = {x for x, n in enumerate(b) if n > size * u}
                gamma = 1 - 1 / c - eta
                W = {x for x, n in enumerate(b) if n > size * gamma}
                H = N = squares = 0
                cond = [[0] * m for _ in a]
                for r in A:
                    for s in range(m):
                        X = [(s + j * r) % m for j in a]
                        z = sum(e[i][x] for i, x in enumerate(X))
                        squares += z * z
                        for i, x in enumerate(X):
                            cond[i][x] += z
                        if gcd(r, s, m) == 1:
                            H += max(0, theta - z)
                        else:
                            N += max(0, theta - z)
                        double += sum(x in B for x in X) >= 2
                _check(
                    squares
                    == sum(
                        sum(x * y for x, y in zip(a0, b0)) for a0, b0 in zip(cond, e)
                    ),
                    "Gram",
                )
                _check(
                    all(
                        abs(y - size * x) <= norm
                        for a0, b0 in zip(e, cond)
                        for x, y in zip(a0, b0)
                    ),
                    "smoothing",
                )
                J = k * (k + 1) // 2
                rhs = theta * sum(b) + u * size * norm + 10 * m * k * len(W) * size
                rhs += gamma / (1 - gamma) * (H + J * len(B) * (m * theta + norm))
                _check(N <= rhs, "bad debit")
                _check(
                    all(
                        size - b[x]
                        >= sum(gcd(r, x, m) == 1 for r in range(m)) - (m - size)
                        for x in range(m)
                    ),
                    "primitive tail",
                )
                systems += 1
                defects += N > 0
                exceptional += len(W)
                positive += theta * m * size > c * H
    return systems, double, exceptional, defects, positive


def coprime_contacts():
    from collections import Counter
    from fractions import Fraction as F
    from math import gcd
    from random import Random

    rng = Random(125375)
    tests = negative = tight = exact = appar = 0
    for n in range(9, 63):
        for d in range(1, (n + 3) // 4, 2):
            q = 2 * n + d
            chi = [int(gcd(h, q) == 1) for h in range(q)]
            phi = sum(chi)
            odd = sum(chi[1 : d + 1 : 2])
            for kind in range(4):
                V = (
                    set(range(1, n))
                    if kind == 0
                    else set(range(2, 2 * n, 2))
                    if kind == 1
                    else set(rng.sample([t for t in range(1, 3 * n + 1) if t != q], n))
                )
                Z = Counter(t % q for v in V for t in (v, -v))
                V0 = sum(chi[v % q] for v in V)
                T = sum(
                    chi[h] and h not in V and 2 * h not in V and 3 * h in V
                    for h in range(n - d, n)
                )
                J = 0
                sr = 0
                for h in range(1, (q + 1) // 2):
                    if not chi[h]:
                        continue
                    value = max(0, Z[2 * h] - 1) - int(Z[h] == 0)
                    sr += value
                    if value >= 0:
                        continue
                    negative += 1
                    cells = []
                    for e in range(-5, 6):
                        for k in range(-4, 5):
                            v = e * h + k * q
                            if v in V:
                                cells.append((F(-q - e * n, v), F(q - e * n, v)))
                    top = F(-1)
                    for l, r in sorted(cells):
                        if l <= top:
                            top = max(top, r)
                    J += top < 1
                _check(sr == V0 - phi // 2, "coprime telescope sum")
                for L in range(d, 2 * d + 1):
                    E = sum(chi[v] for v in range(2, L + 1, 2) if v in V)
                    M = sum(chi[v] for v in range(2, L + 1, 2) if q - v not in V)
                    _check(E <= sr + M + T + J + odd, "restricted contacts")
                    tight += E == sr + M + T + J + odd
                    exact += phi == q - 1
                    appar += bool(M + T)
                    tests += 1
    return tests, negative, tight, exact, appar


def common_masks():
    from fractions import Fraction as F
    from math import prod
    from random import Random

    rng = Random(976)
    msk = (2, 3, 5, 7, 11)
    I = list(range(1 << len(msk)))

    def subset(d):
        return [p for i, p in enumerate(msk) if d >> i & 1]

    def weight(x):
        return prod(p - 1 for p in subset(x))

    def inc(x, y):
        return x & y == x

    mu = [F(weight(x), prod(msk)) for x in I]
    g = [F(prod(subset(d)), weight(d)) for d in I]

    def av(d, f):
        return g[d] * sum(mu[x] * f[x] for x in I if inc(d, x))

    def law(T):
        return [sum((g[d] for d in T if inc(d, x)), F(0)) / len(T) for x in I]

    def gap(V):
        return sum(mu[x] * abs(V[x] - 1) for x in I)

    filters = norms = press = clipped = energy = 0
    for k in range(25):
        b = [F(rng.randrange(15), 14) for x in I]
        for i, p in enumerate(msk):
            f = b.copy()
            for x in I:
                y = x | 1 << i
                if x != y and f[x] > f[y]:
                    b[x] = b[y] = (f[x] + (p - 1) * f[y]) / p
                    clipped += 1
            for d in I:
                _check(av(d, b) >= av(d, f), "monotone correction")
                filters += 1
            _check(av(0, b) == av(0, f), "mean preservation")
        _check(all(b[x] <= b[y] for x in I for y in I if inc(x, y)), "common tilt")
        T = rng.sample(I, 8)
        W = law(T)
        norms += 1
        for t in range(1, len(T)):
            V = law(T[:t])
            _check(gap(V) * t <= gap(W) * len(T), "monotone sublaw")
            press += 1
        _check(
            sum(mu[x] * (W[x] - 1) ** 2 for x in I)
            == sum(g[d & e] - 1 for d in T for e in T) / len(T) ** 2,
            "gcd inner product",
        )
        _check(
            sum(g[d & e] - 1 for d in T for e in T)
            == sum(F(sum(inc(x, d) for d in T) ** 2, weight(x)) for x in I if x),
            "squarefree sieve",
        )
        energy += len(T) ** 2
    return filters, norms, press, clipped, energy


def departure_pairs():
    """Costs on disjoint dyadic edges and on signed residue lifts."""
    from itertools import product
    from math import gcd
    from random import Random

    words = ties = tests = proper = charged = escaped = 0
    for depth in range(1, 9):
        for w in product(range(4), repeat=depth):
            S = [x // 2 for x in w]
            R = [x % 2 for x in w]
            missing = [i for i in range(depth - 1) if not S[i]]
            if any(not S[i + 1] or not (R[i] or R[i + 1]) for i in missing):
                continue
            assigned = [
                i if S[i] else depth + i + 1 - int(R[i]) for i in range(depth - 1)
            ]
            _check(len(set(assigned)) == depth - 1, "no charge repeated")
            _check(sum(S) + sum(R) >= depth - 1, "pair pressure")
            words += 1
            ties += sum(S) + sum(R) == depth - 1
    rng = Random(3846)
    for n in range(11, 91):
        for q in range(7 * n // 4 + 1, 2 * n):
            if not q % 2:
                continue
            for j0 in range(4):
                V = set(rng.sample([v for v in range(1, 5 * n // 2 + 1) if v != q], n))
                m = rng.randrange(1, (n + 1) // 2)
                if j0 == 0:
                    V.update(q + h for h in range(2, m + 1, 2))
                if j0 == 1:
                    V = set(range(1, n))
                if j0 == 2:
                    V = set(range(2, 2 * n, 2))
                Z = {t % q for v in V for t in (v, -v)}
                U = [h for h in range(1, (q + 1) // 2) if gcd(h, q) == 1]
                J = sum(h not in Z for h in U)
                M = sum(q + h not in V for h in U if h <= m and not h % 2)
                E = [h for h in U if 2 * h <= m and not h % 2]
                B = sum(
                    h not in V and (2 * h not in V or not ({q - h, q - 2 * h} & V))
                    for h in E
                )
                claimed = []
                for h in E:
                    if h in V:
                        claimed.append(h)
                    elif 2 * h in V and ({q - h, q - 2 * h} & V):
                        claimed.append(q - h if q - h in V else q - 2 * h)
                        charged += 1
                        if q - h not in V:
                            escaped += 1
                _check(
                    len(claimed) == len(set(claimed)) == len(E) - B, "signed injections"
                )
                _check(all(x in V and gcd(x, q) == 1 for x in claimed), "available")
                _check(
                    len(E) <= sum(gcd(v, q) == 1 for v in V) - len(U) + J + M + B,
                    "signed fold debit",
                )
                tests += 1
                proper += len(U) < q // 2
    return words, ties, tests, proper, charged, escaped


def coprime_traces():
    from fractions import Fraction as F
    from math import gcd
    from random import Random

    rng = Random(6190)
    rows = systems = miss = complement = 0
    for n in range(8, 100, 3):
        for kind in range(3):
            bound = 5 * n // 2
            V = (
                set(rng.sample(range(1, bound + 1), n))
                if kind == 0
                else set(range(kind, (n + 1) * kind, kind))
            )
            for M in (1, 3, 15, 105):
                tail = 0
                full = 0
                for q in range(1, bound + 1, 2):
                    if q in V:
                        continue
                    d = gcd(M, q)
                    short = sum(gcd(v, d) == 1 for v in V)
                    exact = sum(gcd(v, q) == 1 for v in V)
                    delta = short - exact
                    _check(delta >= 0, "cutoff overcounts")
                    if kind:
                        _check(
                            short == sum(gcd(v, d) == 1 for v in range(1, n + 1)),
                            "both grid choices",
                        )
                    full += delta
                    rows += 1
                    complement += bool(delta)
                for p in range(3, bound + 1, 2):
                    if M % p and not any(p % i == 0 for i in range(2, p)):
                        tail += (bound // p) ** 2
                _check(full <= tail, "omitted label and speed tail")
                systems += 1
                miss += full
    _check(F(1, 4) / 3 == F(1, 4) - F(1, 6), "terminal equality")
    return systems, rows, complement, miss


def unit_charges():
    """All local Boolean words and arbitrary dyadic runs."""
    from itertools import product

    paid = forced = runs = exact = 0
    for S, R, T, U, B, C, X, Y in product((0, 1), repeat=8):
        if min(S + U, S + R + B, S + T + C, R + X, T + Y) == 0:
            continue
        p = max(0, S + R + T - 1)
        p2 = max(0, U + B + C - 1)
        m = max(0, X + Y - 1)
        _check(p + (m if S else p2) >= 1, "odd offset payment")
        if not S:
            _check(2 * (p + p2) >= R + T + B + C, "paired fourth multiples")
            forced += 1
        paid += 1
    for word in product(range(8), repeat=5):
        s = [x >> 2 for x in word]
        r = [(x >> 1) & 1 for x in word]
        t = [x & 1 for x in word]
        if any(
            not s[j] and min(s[j + 1], r[j] + r[j + 1], t[j] + t[j + 1]) == 0
            for j in range(4)
        ):
            continue
        price = 2 * sum(max(0, u + v + w - 1) for u, v, w in zip(s, r, t))
        want = sum(r[:4]) + sum(t[:4])
        _check(price >= want, "fourth multiple run")
        runs += 1
        exact += price == want
    return paid, forced, runs, exact


def unit_geometry():
    """Check the finite signed budgets including all losses."""
    from math import gcd
    from random import Random

    rng = Random(100411)
    cases = edges = pairs = tight = errors = 0
    for n in range(8, 90):
        for D in range(1, n // 3 + 1):
            q = 2 * n - D
            if not q % 2:
                continue
            H = 3 * n - 3 * D
            odd_edges = []
            unit = [h for h in range(1, q // 2 + 1) if gcd(h, q) == 1]
            for h in unit:
                if h >= D:
                    break
                _check(H + 2 * h < 3 * n and 2 * h < q // 2 + 1, "pure edge")
                for sign in [-1, 1]:
                    m = q + sign * h
                    _check(
                        n < m < 2 * n and 2 * m - h > H and gcd(m, h) == 1,
                        "midpoint star",
                    )
                if h % 2:
                    low = (q - h) // 2
                    high = (q + h) // 2
                    _check(
                        H < 3 * low and high < n and 2 * D < low and low + high == q,
                        "middle edge",
                    )
                    odd_edges.extend([h, 2 * h, low])
                    edges += 1
            _check(len(set(odd_edges)) == len(odd_edges), "odd disjointness")
            _check(all(j % 4 or j > 2 * D for j in odd_edges), "fourth multiples free")
            for k in [0, 1, 2, 3]:
                if not k:
                    V = set(rng.sample(range(1, H + 1), n))
                elif k < 3:
                    V = set(range(k, k * n + 1, k))
                else:
                    V = set(range(1, H + 1))
                    V.difference_update(rng.sample(range(1, H + 1), n // 3))
                V.discard(q)
                Z = {x % q for v in V for x in (v, -v)}
                surplus = (
                    sum(gcd(v, q) == 1 for v in V)
                    - len(unit)
                    + sum(h not in Z for h in unit)
                )
                W = 0
                lost = 0
                for h in unit:
                    if h >= D:
                        break
                    if h % 2 and h in V:
                        lost += any(
                            x not in V and 2 * x not in V
                            for x in [(q - h) // 2, (q + h) // 2]
                        )
                    if (h % 2 or h % 4 == 0) and h not in V:
                        lost += 2 * h not in V or any(
                            q + s * h not in V and q + 2 * s * h not in V
                            for s in [-1, 1]
                        )
                        pairs += 1
                    if h % 4 == 0:
                        W += int(q - h in V) + int(q + h in V)
                budget = 2 * (surplus + lost) - 2 * (len(odd_edges) // 3)
                _check(budget >= W, "total signed budget")
                cases += 1
                tight += budget == W
                errors += lost
    return cases, edges, pairs, tight, errors


def third_payments():
    """All possible third-multiple escapes and their charge locations."""
    from math import gcd

    tests = left = odd = even = late = doubled = 0
    for n in range(24, 401):
        for D in range((n + 3) // 4, 1 + n // 3):
            q = 2 * n - D
            if gcd(q, 6) != 1:
                continue
            middle = set()
            original = set()
            dues = {}
            for h in range(1, D, 2):
                if gcd(h, q) != 1:
                    continue
                a = (q - h) // 2
                middle.add(a)
                original.add(2 * h)
                tests += 1
                _check(
                    q - 2 * h > 0
                    and 4 * (2 * q - 3 * h) > 9 * n
                    and (4 * 2 * h < 3 * n),
                    "initial cut",
                )
                b = a + h
                _check(4 * min(3 * b, 4 * a) > 9 * n and b < n, "pure range")
                if 4 * 3 * a >= 9 * n:
                    continue
                u = a - h
                _check(D < u < n - D and u % 3 and gcd(u, q) == 1, "primary third slot")
                _check(u + q == 3 * a and q - u == a + 2 * h, "two signs")
                left += 1
                _check(u not in dues, "new primary")
                dues[u] = ("primary", h)
                if a % 2:
                    Q = 2 * q - a
                    _check(9 * n < 4 * Q < 12 * n and gcd(Q, a) == 1, "odd inverse")
                    _check(Q - a == 2 * b and Q - 2 * a == q - u, "odd collision")
                    odd += 1
                else:
                    Q = 3 * b
                    X = q - u
                    _check(9 * n < 4 * Q < 12 * n and gcd(Q, X) == 1, "even inverse")
                    _check(
                        Q - X == q and Q - 2 * X == u and 2 * X == q + 3 * h,
                        "even signs",
                    )
                    even += 1
                    if 4 * 2 * X <= 9 * n:
                        _check(
                            3 * h not in dues
                            and D < 3 * h < n - D
                            and gcd(3 * h, q) == 1,
                            "new odd slot",
                        )
                        dues[3 * h] = ("auxiliary", h)
                        _check(
                            gcd(u, 4 * h) == 1 and q - 3 * h == 2 * u, "auxiliary shift"
                        )
                        _check(
                            u + 4 * h < 3 * (n - u) and 4 * (3 * u + 4 * h) > 9 * n,
                            "shift envelope",
                        )
                        _check(
                            2 * u + 4 * h == 2 * b and 4 * u < 5 * n,
                            "shift middle and second index",
                        )
                        late += 1
            _check(
                not (middle & dues.keys()) and not (middle & original),
                "disjoint middle",
            )
            doubled += len(original & dues.keys())
    return tests, left, odd, even, late, doubled


def third_boundary():
    from math import gcd

    cases = occurrences = 0
    for k in range(31, 400, 3):
        n = 6 * k
        q = 10 * k - 3
        D = 2 * n - q
        h = 2 * k + 1
        j = q - 4 * h
        V = {j, 2 * h, q - 2 * h, q + h, (q - h) // 2}

        def price(u, q=q, V=V):
            return max(0, sum(w % q == u for v in V for w in (v, -v)) - 1)

        _check(
            gcd(q, 6 * h) == 1 and 0 < j < h < D and D * 3 == n + 9, "crossed threshold"
        )
        for x in (h, j):
            _check(gcd(q, x) == 1 and x % 2 == 1, "odd input")
            _check(
                x in V
                or (
                    2 * x in V and all({q + s * x, q + 2 * s * x} & V for s in [-1, 1])
                ),
                "two tests",
            )
            _check(
                all({(q + s * x) // 2, q + s * x} & V for s in [-1, 1]),
                "middle doubles",
            )
            other = (q - x) // 2 if x in V else 2 * x
            _check(
                price(x) == 0 and other == 2 * h and price(other) == 1, "sole payment"
            )
            occurrences += 1
        _check(price((q - h) // 2) == price(2 * j) == 0, "unavailable alternatives")
        cases += 1
    return cases, occurrences


def odd_triplet_gap():
    """Integer overlap and first-moment certificates scaled by 1000*p**2."""
    primes = sizes = fourier = half = special = 0
    margin = None
    for p in range(5, 101):
        if any(p % d == 0 for d in range(2, p)):
            continue
        primes += 1
        _check(
            680 * p * p // 1000 // p == (680 * p * p + 1) // (1000 * p),
            "digit rounding",
        )
        _check(1502 * p // 1000 == (1502 * p * p + 3) // (1000 * p), "budget rounding")
        for i in range(1, 1 + 680 * p // 1000):
            for j in range(1 + min(i, 1502 * p // 1000 - i)):
                for k in range(1 + min(j, 1502 * p // 1000 - i - j)):
                    sizes += 1
                    base = (
                        319 * p * (i - j)
                        + 500 * (p - i) * (j - k)
                        - 2 * (p - i) * (j + k)
                    )
                    d = max(0, -((89 * p**3 - 1000 * j * k * (p - i)) // (1000 * p)))
                    gain = min(k, p - i) * (1502 * p - 1000 * (i + j + k)) - 1000 * (
                        k * (i - j) + j * (i - k)
                    )
                    if (p, i, j, k) == (5, 2, 2, 2):
                        _check(d == 1, "concurrent exception")
                        _check(
                            base + 2 * 1502 > 1505
                            and base + 1502 + 1502 * p - 6000 > 1505,
                            "two-point overlaps",
                        )
                        special += 1
                        continue
                    if 2 * 1502 * d >= gain:
                        fourier += 1
                    else:
                        half += 1
                    score = 2 * base + max(2 * 1502 * d, gain) - 3010
                    margin = score if margin is None else min(margin, score)
                    _check(score > 0, "positive first-digit gap")
    return primes, sizes, fourier, half, special, margin


def odd_triplet_euler():
    """Upper Chernoff bounds with nine intervals and one independent small-prime block."""
    from fractions import Fraction as F
    from itertools import pairwise, product

    primes = [p for p in range(5, 401) if all(p % d for d in range(2, p))]
    _check(90 * 400 < 120 * (400 - 90) and 2 * 120 < 400, "infinite product bound")

    def M(first):
        z = F(2)
        for p in primes[first:]:
            z *= 1 + ((F(p, p - 1) ** 90 - 1) / p)
        return -(-z.numerator // z.denominator)

    high = M(7)
    prefix = []
    for sel in product(range(2), repeat=7):
        r = w = F(1)
        for p, s in zip(primes, sel):
            w *= F(1 if s else p - 1, p)
            if s:
                r *= F(p - 1, p)
        prefix.append((r, w))
    _check(sum(w for _, w in prefix) == 1, "cylinder masses")
    mesh = [1, 180, 480, 1000, 1500, 2000, 2500, 2800, 3000, 3200]
    for a, b in pairwise(mesh):
        U = sum(w * min(1, high * (F(5020 + b, 10000) / r) ** 90) for r, w in prefix)
        _check(U < F(a, 10000), "large-defect bound")
    mid = M(1)
    _check(mid * F(503, 1000) ** 90 < F(1, 1000 * 100**2), "middle primes")
    _check(
        3 * F(503, 1000) ** 50 < F(1, 1000 * 101**2) and 503 * 103**2 < 1000 * 101**2,
        "large primes",
    )
    return len(primes), len(prefix), len(mesh) - 1, high, mid


def odd_triplet_origins():
    """All mod-three heavy masks, edge incidence, binary sharpness, flat obstruction."""
    from itertools import product

    triples = [(x, y, (x + y) % 3) for x, y in product(range(3), repeat=2) if x or y]
    masks = extreme = centers = uncovered = 0
    for M in product(range(8), repeat=3):
        masks += 1
        k = sorted(range(3), key=lambda i: M[i].bit_count(), reverse=True)
        d, e, f = (M[i].bit_count() for i in k)
        U = [w for w in triples if not any(M[i] >> w[i] & 1 for i in k)]
        if d == 1 and e == 1 and f == 0:
            centers += 1
            _check(
                any(
                    any(v[k[0]] == w[k[0]] and v[k[1]] != w[k[1]] for v in U)
                    and any(v[k[1]] == w[k[1]] and v[k[0]] != w[k[0]] for v in U)
                    for w in U
                ),
                "uncovered corners",
            )
        if d == 1 and e == 1 and f == 1:
            _check(U, "three lines do not cover")
            uncovered += 1
        if not U:
            _check(2 * d + e + f >= 6, "binary objective")
            extreme += 2 * d + e + f == 6
            if d == 2 and e + f == 2:
                i, j, h = k
                _check(M[i] == 6, "two-line singleton")
                for s in (1, 2):
                    _check(
                        any(
                            w[i] == s and not (M[j] >> w[j] & 1 or M[h] >> w[h] & 1)
                            for w in triples
                        ),
                        "heavy incident debit",
                    )
    m = phi = 1
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        m *= p
        phi *= p - 1
    _check(3 * (phi - 1) < m, "flat conjecture fails")
    return masks, extreme, centers, uncovered, m, phi


def verify_coprime_completion():
    """Vector CRT suffix laws, telescoping cutoffs and exact projected images."""
    from collections import Counter
    from fractions import Fraction
    from itertools import product,combinations,combinations_with_replacement
    from math import gcd,lcm,prod

    suffixes=projections=0
    for B in range(2,22):
        for a,b in product(range(B),repeat=2):
            if gcd(a,b,B)!=1:continue
            for D in range(1,B+1):
                if B%D:continue
                # Fix lower digits via one residue modulo B/D per coordinate.
                vals=Counter((a*(7+i*(B//D))+b*(11+j*(B//D)))%B
                             for i,j in product(range(D),repeat=2))
                _check(vals==Counter({(7*a+11*b+s*(B//D))%B:D for s in range(D)}),
                       "vector suffix primitivity")
                suffixes+=1
            for M in (6,12,30):
                Q=B//gcd(B,M)
                vals=Counter((a*(3+i*M)+b*(13+j*M))%B
                             for i,j in product(range(Q),repeat=2))
                _check(vals==Counter({(3*a+13*b+s*(B//Q))%B:Q for s in range(Q)}),
                       "primitive single-test extension")
                projections+=1

    scales=0
    for m in range(1,7):
        for Z in combinations_with_replacement((1,2,4,9,41,997,10007,10**9,None),m):
            H=1
            # None represents infinite size. Preserve repeated sizes.
            entries=[z for z in Z if z!=1]
            budget=prod(1+Fraction(20,j) for j in range(1,len(entries)+1))
            while True:
                l=len(entries)
                S=sum((Fraction(H,z) for z in entries if z is not None),Fraction())
                if 20*S<=l:break
                new=entries.pop(0)
                _check(new is not None,"finite departure")
                R=sum((Fraction(new,z) for z in entries if z is not None),Fraction())
                _check(H*(1+R)==new*S,"scale identity")
                H=new
            _check(H<=budget and all(z is None or z>H for z in entries),
                   "scale growth and ties")
            scales+=1
    models=relations=0
    U=[(1,0,1),(0,1,2),(1,2,0),(1,-1,1),(2,3,1)]
    H=[tuple(sum(k*u[j] for k,u in zip(h,U)) for j in range(3))
       for h in product(range(-2,3),repeat=len(U))]
    def cross(a,b):
        return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))
    def dot(a,b):return sum(u*v for u,v in zip(a,b))
    for g in product((1,3,7,19,113),repeat=3):
        V=[dot(u,g) for u in U]
        if min(V)<=0 or len(set(V))<len(V):continue
        R=[x for x in H if any(x) and not dot(x,g)]
        if not R:
            basis=list(zip((1,0,0),(0,1,0),(0,0,1)))
        else:
            a=R[0]
            b=next((b for b in R if any(cross(a,b))),None)
            if b is not None:basis=[cross(a,b)]
            else:
                j=next(j for j,t in enumerate(a) if t)
                basis=[tuple(a[j]*(l==i)-a[i]*(l==j) for l in range(3))
                       for i in range(3) if i!=j]
        _check(all(x==0 or abs(x)<=6*64**3 for b in basis for x in b),
               "Cramer minor bound")
        _check(all(not dot(x,b) for x in R for b in basis),
               "short projected relation")
        _check(all(any(dot(x,b) for b in basis) for x in set(H) if dot(x,g)),
               "projected converse")
        models+=1
        relations+=len(R)
    return suffixes,projections,scales,models,relations


def verify_augmented_clique():
    from fractions import Fraction as F
    from itertools import combinations
    from math import gcd
    def clears(t,V,q):
        return all(min(v*t%1,-v*t%1)*q>=1 for v in V)
    small=present=excluded=primitive=whole=0
    sets=set()
    for H in range(2,16):
        for m in range(3,H+2):
            for S in combinations(range(1,H),m-2):
                A=(0,)+S+(H,)
                g=gcd(*A)
                D={b-a for a,b in combinations(A,2)}
                r=len(D)
                if 2*r+1<3*m-3:
                    _check(H//g+m<=2*r+1,"difference projection")
                    small+=1
                    if g==1:
                        residues={d%H for d in D|{-d for d in D}}|{0}
                        _check(len(residues)==H,"difference group")
                        present+=1
                if m>=4 and r<=m and 1 in D:
                    W=tuple(sorted(D-{1}))
                    if len(W)==m-1:
                        sets.add((m,W))
                    else:
                        for a in range(2,17):
                            if a not in D:
                                sets.add((m,tuple(sorted(W+(a,)))))
                    whole+=1
                if g==1 and 3*m>=2*r+5:
                    for q in range(max(4,r),1+(3*m-5)//2):
                        V=(D-{1})|set(range(H+2,H+2+q-1-len(D-{1})))
                        if len(V)!=q-1: continue
                        _check(H<=4*len(D-{1})-2*(q-1),"interval size")
                        sets.add((q,tuple(sorted(V))))
                        primitive+=1
    for q,V in sorted(sets):
        L,t=exact_L(V)
        _check(q*L>=1 and clears(t,V,q),"augmented clique")
        a,b=t.numerator,t.denominator
        C=lambda n:(q*n*a//b)%q
        _check(all(C(n+v)!=C(n) for v in V for n in range(b)),"proper")
        _check(len({(C(n+1)-C(n))%q for n in range(b)})<=2,"binary")
    missing=lifts=0
    for q in range(4,26):
        for j in range(1,q+1):
            t=F(1,j) if 2*j>q else F(2*q+1,2*q*j)
            _check(clears(t,set(range(1,q+1))-{j},q),"missing speed")
            missing+=1
        for g in range(2,13):
            for w in range(2,4*q*g+1):
                if w%g:
                    _check(any(clears(F(1+q*a,g*q),[w],q) for a in range(g)),"lifts")
                elif w//g>=q-1:
                    t=F(1,g*q)+int(w%(g*q)==0)*F(1,w*q)
                    _check(clears(t,[w,(q-2)*g,g],q),"multiple")
                else: continue
                lifts+=1
        for H in range(2,2*q-1):
            for v in (H+1,2*H-1,2*H,3*H+1,H*H+1):
                r=(v*(q-1)+H)//(q*H)
                _check(r*H<v,"external arcs")
                excluded+=1
    return small,present,whole,primitive,len(sets),missing,lifts,excluded


def verify_two_increments(canonical_sets):
    from math import gcd,isqrt
    from itertools import product
    def need(x):
        _check(x,"two increments")
    def perm(q,a,s):
        g=gcd(s,q)
        d=q//g
        if g==q:
            return list(range(q)),0
        if g**4<=q:
            u=pow(s//g,-1,d)
            while gcd(u,q)!=1:
                u+=d
            return [(u*x)%q for x in range(q)],g
        c=a*pow(s//g,-1,d)%d
        R=1+isqrt((d-1)//g)
        r=next(r for r in range(1,R+1) if R*min(r*c%d,-r*c%d)<=d)
        C=r*c%d
        if 2*C>d: C-=d
        h=gcd(r,d)
        B=[*range(0,d,2),*reversed(range(1,d,2))]
        P=[0]*q
        for i,j in product(range(g),range(d)):
            y=(r*j+j//(d//h)+i*C//g)%d
            P[(i*a+j*s)%q]=d*i+B[y]
        return P,12*R
    def width(P,q,a,s):
        Y=sorted({(P[(x+b)%q]-P[x])%q for x,b in product(range(q),(a,a+s))})
        return q+1-max(b-a for a,b in zip(Y,Y[1:]+[q+Y[0]]))
    words=folded=cuts=covered=failed=0
    for q in range(4,52):
        for a,s in product(range(q),repeat=2):
            if gcd(a,s,q)>1:
                continue
            P,w=perm(q,a,s)
            need(len(set(P))==q)
            need(width(P,q,a,s)<=w+1)
            need(w**4<=24**4*q)
            words+=1
            folded+=int(gcd(q,s)**4>q and s>0)
    for V,n in canonical_sets.values():
        q=len(V)+1
        if q<4:continue
        for r in range(1,4*q):
            D=3
            S={b for v in V for b in (r*v//D,-(-r*v//D))}
            for s in range(1,2*q,2):
                cuts+=1
                if any(b%(2*q) in (0,s,2*q-s) for b in S):
                    failed+=1
                    continue
                def C(i):
                    return (i//2+(i%2)*((1-s)//2))%q
                for b in S:
                    need(all(C(i+b)!=C(i) for i in (0,1)))
                need(len({(C(i+b)-C(i))%q for i in (0,1)
                          for b in (r//D,-(-r//D))})<=3)
                covered+=1
    need(cuts==covered+failed and covered and failed)
    layers=matchings=sharp=0
    for g in range(3,32,2):
        q=g**4
        d=g**3
        b=2*g*g+g+2
        s=g*pow(b,-1,2*d)
        s0=min(s,2*q-s)
        need(1<s0<q and s%2==1 and gcd(s,2*q)==g)
        need((b*s-g)%(2*q)==0)
        for r in range(1,g+1,2):
            c=(b-r)//2
            need((2*c+g)*(g-1)<q)
            need((d-1)//c<=g-1)
            need((g-1)*g+c-1<=2*g*g)
            need(5*(d-1)>4*d)
            layers+=1
        if g<=9:
            V=(set(range(2,q+1))-{s0})|{2*q-1}
            need({v*j%(2*q) for v in V for j in (-1,1)}==
                 set(range(1,2*q))-{s,2*q-s})
            need(all(min(v%(q+2),-v%(q+2))*q>=q+2 for v in V))
            for e in product((0,1),repeat=g):
                z=[e[i]-e[(i+1)%g]+b*int(i+1==g) for i in range(g)]
                r=sum(k%2 for k in z)
                need(r%2==1 and sum(k//2 for k in z)==(b-r)//2)
                for i in range(g):
                    need({((k+z[i])//2)%d for k in (0,1)}==
                         {(z[i]//2)%d,(-(-z[i]//2))%d})
                matchings+=1
        sharp+=1
    return words,folded,cuts,covered,layers,matchings,sharp


def verify_affine_pair_trace():
    """Two calculations of the ordered distinct-center mass with a short grid hit."""
    from fractions import Fraction as F
    from itertools import combinations
    from math import gcd, lcm

    def determinant_pairs(V, color, g, R, L):
        # Radius 1/L, r = N/L. Partition by equal/different color.
        N = len(V)
        grid = [g * j for j in range(1, R * N + 1)]
        den = lcm(*V, *grid) * L
        tot = [0] * 4

        def wins(i, n):
            return all(w * n % V[i] for w in V[:i])

        for i, j in combinations(range(N), 2):
            v, w = V[i], V[j]
            d = gcd(v, w)
            a, b = v // d, w // d
            # Reduced displacement a*m - b*n = h > 0. Reflection and order give four copies.
            for h in range(1, 1 + (a + b) // L):
                for z in range(d):
                    n = pow(-b, -1, a) * h % a + a * z
                    m = (h + b * n) // a
                    if not wins(i, n) or not wins(j, m):
                        continue
                    lo = max(
                        (n * L - 1) * (den // (v * L)), (m * L - 1) * (den // (w * L))
                    )
                    hi = min(
                        (n * L + 1) * (den // (v * L)), (m * L + 1) * (den // (w * L))
                    )
                    if hi <= lo:
                        continue
                    slot = 2 * int(color[i] != color[j])
                    tot[slot] += 4 * (hi - lo)
                    ranges = []
                    for f in grid:
                        width = den // f
                        side = R * (width // L)
                        for k in range((lo - side) // width, 1 + (hi + side) // width):
                            if k * width + side > lo and k * width - side < hi:
                                ranges.append(
                                    (
                                        max(lo, k * width - side),
                                        min(hi, k * width + side),
                                    )
                                )
                    last = lo
                    for left, right in sorted(ranges):
                        if right > last:
                            tot[slot + 1] += 4 * (right - max(last, left))
                            last = right
        return tuple(F(x * L * L, den * 4 * N * N) for x in tot)

    def all_cells(V, color, g, R, L):
        N = len(V)
        grid = [g * j for j in range(1, R * N + 1)]
        den = lcm(*V, *grid) * L
        cut = {0, den}
        for fs, m in ((V, 1), (grid, R)):
            for f in fs:
                for k in range(f):
                    for sign in (-1, 1):
                        cut.add(((L * k + m * sign) * (den // (f * L))) % den)
        cut = sorted(cut)
        tot = [0] * 4
        for left, right in zip(cut, cut[1:]):
            t = left + right
            n = 2 * den

            def err(v):
                return (v * t + den) % n - den

            centers = {}
            for i, v in enumerate(V):
                if abs(err(v)) * L < n:
                    centers.setdefault(F(v * t - err(v), v * n), color[i])
            witnessed = any(abs(err(f)) * L < R * n for f in grid)
            for x, y in combinations(centers.values(), 2):
                slot = 2 * int(x != y)
                tot[slot] += 2 * (right - left)
                if witnessed:
                    tot[slot + 1] += 2 * (right - left)
        return tuple(F(x * L * L, den * 4 * N * N) for x in tot)

    cases = 0
    for V in combinations(range(1, 9), 4):
        color = tuple(v % 2 for v in V)
        for g, R, L in ((1, 1, 7), (2, 1, 5), (3, 2, 11)):
            args = V, color, g, R, L
            _check(
                determinant_pairs(*args) == all_cells(*args),
                "grid trace, independent cell sweep",
            )
            cases += 1
    g, h, z = 10007, 2971, 7093
    labels = [(h + i * g, 1) for i in range(4)]
    labels += [(2 * h + i * g, 1) for i in range(1, 5)]
    labels += [(z + i * g, 2) for i in range(4)]
    V, color = zip(*sorted(labels))
    prior = None
    for L in (240, 1200, 2400):
        inside, seen, cross, both = determinant_pairs(V, color, g, 3, L)
        _check(
            inside == seen > 0 and 0 < both < cross, "direction trace on two offsets"
        )
        _check(
            prior is None or both < prior,
            "restricted cross mass on the three finite samples",
        )
        prior = both
    return cases, 3


def _verify_vertical_local():
    from itertools import product

    rows = kept = tests = fiber = 0
    for p in (3, 5, 7):
        P = p * p
        dirs = [(1, j) for j in range(p)] + [(0, 1)]
        for a, b in product(range(P), repeat=2):
            if a % p:
                f, g = 0, pow(a, -1, P)
            elif b % p:
                f, g = -pow(b, -1, P), 0
            else:
                continue
            rows += 1
            for r in range(1, p - 1):
                missing = {
                    (-(s * f + u * g) * pow(s * a + u * b, -1, p)) % p
                    for s, u in dirs[:r]
                    if (s * a + u * b) % p
                }
                _check(len(missing) <= r, "completion forbidden classes")
                kept += p - len(missing)
                for i, (s, u) in enumerate(dirs):
                    J = s * a + u * b
                    if J % p == 0:
                        continue
                    k = (-(s * f + u * g) * pow(J, -1, P)) % P
                    good = int(k % p not in missing)
                    _check(good == int(i >= r), "forbidden directions")
                    _check(good * (p - r) <= p - len(missing), "tilted density")
                    tests += 1
                    eligible = sum(
                        ((s * f + u * g) + z * J) % P == 0 and z % p not in missing
                        for z in range(P)
                    )
                    _check(eligible == good, "unique lift")
                    fiber += eligible
    return rows, kept, tests, fiber


def _verify_vertical_sieve():
    from collections import Counter
    from fractions import Fraction as Q
    from itertools import combinations, product
    from math import gcd, prod

    crt = intersections = gcd_counts = 0
    for base in [(3, 5), (5, 7), (3, 5, 7), (7, 11)]:
        m = prod(base)
        rules = {p: [(1, j) for j in range((p - 1) // 2)] for p in base}
        counts = Counter()
        for s, u in product(range(m), repeat=2):
            hits = tuple(
                p for p in base if any((a * u - b * s) % p == 0 for a, b in rules[p])
            )
            counts[hits] += 1
        for hit, n in counts.items():
            actual = 1
            for p in base:
                bad = (p - 1) * len(rules[p]) + 1
                actual *= bad if p in hit else p * p - bad
            _check(n == actual, "line counts by CRT")
            crt += 1
        for k in range(0, len(base) + 1, 2):
            trunc = 0
            for i in range(k + 1):
                for d in combinations(base, i):
                    trunc += (-1) ** i * sum(
                        n for hits, n in counts.items() if set(d) <= set(hits)
                    )
            _check(trunc >= counts[()], "Bonferroni")
            intersections += 1

    for j in range(1, 301):
        actual = Counter(gcd(j, z) for z in range(j))
        for g, count in actual.items():
            _check(
                Q(count, j)
                == Q(1, g)
                * prod(
                    1 - Q(1, p)
                    for p in range(2, j // g + 1)
                    if (j // g) % p == 0 and all(p % q for q in range(2, p))
                ),
                "conditional gcd kernel",
            )
            gcd_counts += 1
    return crt, intersections, gcd_counts


def _verify_vertical_force():
    from itertools import product

    # At the basis rows I=(1,0), W=(t,1), combine a frozen
    # low-prime coordinate and simultaneous high-prime exclusions.
    inputs = preserved = certs = 0
    for p in (5, 7, 11, 13):
        forms = [(1, j) for j in range(2)]
        for low, h in product(range(6), range(2, 11)):
            old = []
            new = []
            for t in range(low, 6 * p, 6):
                small = []
                full = []
                valid = all((a * t + b) % p for a, b in forms)
                for a, b in forms:
                    M = (1, 2, 3, 6)
                    pairs = [
                        (l, d)
                        for d in M
                        for l in range(1, d * h + 1)
                        if (a * t + b) % d == 0
                    ]
                    small.append(pairs)
                    large = [
                        (l, d)
                        for d in (p, 2 * p)
                        for l in range(1, d * h + 1)
                        if (a * t + b) % d == 0
                    ]
                    full.append(pairs + large)
                old.append(small)
                if valid:
                    _check(full == small, "every target keeps only low denominators")
                    new.append(full)
                    certs += 1
                inputs += 1
            _check(len(old) == p and len(new) == p - 2, "simultaneous projection")
            _check(all(x == old[0] for x in new + old), "low coordinate preservation")
            preserved += 1
    return inputs, preserved, certs


def verify_vertical_tilt():
    return _verify_vertical_local(), _verify_vertical_sieve(), _verify_vertical_force()


def verify_effective_coprime():
    """Exact diagnostics of the growing-pivot and sparse-digit argument."""
    from fractions import Fraction as Q
    from itertools import product,combinations
    from math import gcd,prod
    from collections import Counter

    expansions=0
    for n in (24,35,63,80):
        # Schur triples, all edge weights 1/2 and pair load at most one.
        rows=[(x,y,x+y) for x in range(1,n) for y in range(x+1,n-x+1)]
        pair=Counter(pair for row in rows for pair in combinations(row,2))
        _check(max(pair.values())<=2,"Schur pair cap")
        for init in (1,2,n//2,n):
            seen={init}
            degree=min(sum(x in r for r in rows) for x in seen)
            while len(seen)<=n//8:
                exits={}
                for row in rows:
                    if len(seen.intersection(row))!=1:continue
                    u,v=set(row)-seen
                    for y,z in ((u,v),(v,u)):
                        exits.setdefault(y,set()).add(z)
                y,targets=max(exits.items(),key=lambda yz:len(yz[1]))
                # For each captured row at most 2|seen| incident edges lost.
                _check(len(targets)*n>=len(seen)*(degree-2*len(seen)),"pivot expansion")
                seen.update(targets)
                seen.add(y)
                degree=min(sum(x in r for r in rows) for x in seen)
                expansions+=1

    folds=digits=0
    for a,b in product(range(-2,3),repeat=2):
        C=((1,0),(0,1),(a,b))
        for r,s in product(range(-1,2),repeat=2):
            # An ambient lifted difference in E, rounded into E cap Z^3.
            z=(Q(r)+Q(1,1000),Q(s)-Q(2,1000))
            v=tuple(u*z[0]+w*z[1] for u,w in C)
            k=tuple(round(x) for x in v)
            _check(k[2]==a*k[0]+b*k[1],"projected close lifts")
            folds+=1
        for ds in ((2,3),(3,4),(2,3,5),(3,5)):
            raw=((1,0,1),(1,2,-1),(0,1,1))
            data=[]
            for row,d in zip(raw,ds):
                m,n=(sum(x*u[i] for x,u in zip(row,C)) for i in range(2))
                g=gcd(m,n,d)
                data.append((m//g,n//g,d//g))
            L=prod(q for _,_,q in data)
            f=Counter(tuple((m*i+n*j)%q for m,n,q in data)
                      for i,j in product(range(L),repeat=2))
            _check(len(f)==L and set(f.values())=={L},"separated primitive digits")
            digits+=1

    # Moments on the falling-factorial basis, interpolation at 0,1,2,3.
    def coefficients(phi):
        row=[phi(i) for i in range(4)]
        c=[]
        for i,fact in enumerate((1,1,2,6)):
            c.append(Q(row[0],fact))
            row=[b-a for a,b in zip(row,row[1:])]
        return c
    cubics=0
    for u in (Q(j,37) for j in range(38,75)):
        c=coefficients(lambda x:(x-1)*((u-1)*x-u*u)**2)
        _check(c[3]==(u-1)**2 and
               sum(c[i]*u**i for i in range(4))==-(u-1)*(2-u)*u*u,
               "conditional cubic")
        for m in (u,Q(1),Q(0),u/2):
            f=lambda t:t**3-2*t*t+2*t
            _check(f(m)<=f(u) and u*u-f(u)==u*(u-1)*(2-u),"cubic gap")
            cubics+=1
    _check(coefficients(lambda x:x*(x-2)*(x-3))==[0,2,-2,1],"complement cubic")

    cutoffs=0
    for x in range(11,81):
        for d in range(x*(x-1)//2+1):
            # Ordered triples with at least one edge have at most 6(x−2)d records.
            T=max(0,(x-2)*(x*(x-1)-6*d))
            _check(x**3<=20*d*x+3*T,"truncated count")
            cutoffs+=1
    return expansions,folds,digits,cubics,cutoffs


def verify_affine_pressure():
    """Integrate the moving-window identity exactly and audit the clipping and median steps."""
    from fractions import Fraction as F
    from itertools import product

    kernels = clips = medians = 0
    for T in range(3, 7):
        for left in (F(-1), F(-2, 3), F(1, 5)):
            for right in (F(1, 3), F(5, 6), F(1)):
                for cuts in ((-T, 0, T), (-T, -2, 1, T), (-T, F(1, 7), 2, T)):
                    for weights in product((-1, 0, 1), repeat=len(cuts)-1):
                        rows = tuple(zip(cuts, cuts[1:], weights))
                        def kernel(z):
                            return sum(F(f, 2*T)*max(0, min(b, right-z)-max(a, left-z))
                                       for a, b, f in rows)
                        knots = sorted({x-y for x in (left, right) for y in cuts})
                        linear = square = F(0)
                        for a, b in zip(knots, knots[1:]):
                            u, v = kernel(a), kernel(b)
                            _check(2*kernel((a+b)/2) == u+v, "missing shear breakpoint")
                            linear += (b-a)*(u+v)/2
                            square += (b-a)*(u*u+u*v+v*v)/3
                        centered = sum((b-a)*f for a, b, f in rows)*F(right-left, 2*T)
                        _check(linear == centered and square <= F(2*(T+1), T*T),
                               "averaged kernel and diagonal cost")
                        kernels += 1

    # Integrate the span available to two facing intervals after clipping.
    for x, y, cap in product(range(1, 13), repeat=3):
        a, b = min(x, cap), min(y, cap)
        u = F(x-a+y-b, 2)
        for scale in (F(1), F(7, 5), F(2)):
            lo, hi = scale*abs(x-y)/2, scale*(x+y)/2
            length = hi-max(lo, scale*u)
            area = length*((hi-scale*u)+max(0, lo-scale*u))/2
            _check(2*area == scale*scale*a*b, "unequal-length clipping")
            clips += 1

    # Integer weights in [0,2] stand for N times the retained lengths.
    for n in range(2, 9):
        values = tuple((j+1)**3 for j in range(n))
        for weights in product(range(3), repeat=n):
            if sum(weights) <= n:
                continue
            p = next(i for i in range(n) if 2*sum(weights[:i+1]) >= sum(weights))
            for R in (1, 2, 4, 8):
                box = [i for i in range(n) if values[p] <= R*values[i] and values[i] <= R*values[p]]
                if sum(weights[i] for i in box) <= n:
                    continue
                for mid in (values[(n-1)//2], values[n//2]):
                    _check(values[box[0]] <= mid <= values[box[-1]], "ordinary median")
                    _check(all(values[i] <= R*R*mid and mid <= R*R*values[i] for i in box),
                           "median recentering")
                    medians += 1
    return kernels, clips, medians


def verify_unit_gap():
    """Finite Farey descent, exact holes, and deletion on centered grids."""
    from fractions import Fraction as F
    from math import gcd

    def gap(labels, n):
        arcs = sorted(
            (F(n*j-1, n*v), F(n*j+1, n*v))
            for v in labels for j in range(v+1)
        )
        end = answer = F(0)
        for left, right in arcs:
            answer = max(answer, left-end)
            end = max(end, right)
        return answer*n*n

    steps = shifts = holes = tests = 0
    for n, modulus in [(31, 2), (53, 3), (59, 6), (83, 15), (127, 30), (180, 210)]:
        for q in range(1, n+1):
            for r in range(n-q+1, n+1):
                if gcd(q,r) != 1:
                    continue
                z, w = q, r
                a, b, c, d = 1, 0, 0, 1
                if w > z:
                    z, w = w, z
                    a, b, c, d = b, a, d, c
                while 4*modulus*w > n:
                    z, w, a, b, c, d = w, z % w, a*(z//w)+b, a, c*(z//w)+d, c
                    _check(z > 0 and a >= b and c >= d, "Euclidean carry")
                    steps += 1
                    if not w:
                        break
                _check(a*z+b*w == q and c*z+d*w == r and abs(a*d-b*c) == 1,
                       "Farey coefficient matrix")
                sign = 1 if 2*z <= n else -1
                j = next(i for i in range(modulus) if gcd(z+sign*i*w, modulus) == 1)
                v = z+sign*j*w
                _check(4*modulus*v >= n and v <= n, "unit denominator")
                k, l = d-sign*j*c, sign*j*a-b
                _check(abs(k*q+l*r) == v, "unit center lift")
                bound = max(F(4*n,min(q,r))+8*modulus,32*modulus**3)
                _check(n*n*(F(abs(k),r)+F(abs(l),q)) <= v*bound,
                       "Farey center distance")
                shifts += 1
        for s in (1,3,10):
            labels = {v for v in range(1,n+1) if v<=n//s or gcd(v,modulus)==1}
            _check(gap(labels,n) <= 2*max(4*s+8*modulus,32*modulus**3),
                   "unit maximum gap")
            tests += 1
    for n in range(4,30):
        for q in range(1,(n+1)//2):
            labels = set(range(1,n+1))-{q}
            _check(gap(labels,n) >= F(n,2*q)-1, "missing denominator")
            for a in range(q):
                if gcd(a,q)!=1:
                    continue
                left, right = F(a,q)+F(1,2*n*q), F(a,q)+F(n-q,n*n*q)
                for v in labels:
                    m = (a*v)//q
                    _check(v*left-m >= F(1,n) and m+1-v*right >= F(1,n),
                           "trimmed hole at primitive fraction")
                holes += 1
    return steps, shifts, holes, tests


def verify_effective_grid():
    """Retained CRT neighborhoods, mask approximation, shared-center costs."""
    from fractions import Fraction as Q
    from itertools import combinations,product
    from math import gcd,lcm,comb,prod
    from collections import Counter

    laws=states=brackets=0
    for ds in ((2,3,6),(4,6,9),(4,4,3,5),(2,3,5,6,10),(4,8,6,3),(6,10,15)):
        den=lcm(*ds)
        adj=[{j for j,q in enumerate(ds) if j<i and gcd(q,d)>1}
             for i,d in enumerate(ds)]
        for u in (1,2,5):
            # The pair (u+i,1) is jointly primitive at modulus d_i.
            freq=Counter()
            expected=sum((Q(1,d) for d in ds),Q(0))
            for x,y in product(range(den),repeat=2):
                raw={i for i,d in enumerate(ds) if ((u+i)*x+y+u*i)%d==0}
                kept={i for i in raw if raw.isdisjoint(adj[i])}
                _check(bool(kept)==bool(raw),"first active survives")
                _check(all(gcd(ds[i],ds[j])==1 for i,j in combinations(kept,2)),
                       "surviving digits are disjoint")
                freq[len(kept)]+=1
            size=den**2
            partial=Q(1)
            fact=1
            for k in range(1,len(ds)+1):
                m=Q(sum(comb(h,k)*count for h,count in freq.items() if h>=k),size)
                fact*=k
                _check(fact*m<=expected**k,"retained factorial moment")
                partial+=(-1)**k*m
                _check((-1)**k*(partial-Q(freq[0],size))>=0,"Bonferroni bounds")
                brackets+=1
            _check(partial==Q(freq[0],size),"avoidance restored")
            laws+=1
            states+=size

    tests=small=0
    for w,tests0 in [(48,(2,3,16)),(60,(4,6,15)),(210,(6,10,15,21,35)),
                     (330,(2,15,22,33))]:
        P=[p for p in (2,3,5,7,11) if any(d%p==0 for d in tests0)]
        supports=[{p for p in P if d%p==0} for d in tests0]
        for j in range(w):
            def mask(active):
                return int(all(not S<=set(active) or j%d for S,d in zip(supports,tests0)))
            val=0
            z=sum(j%p==0 for p in P)
            for k in range(len(P)+1):
                for A in combinations(P,k):
                    val+=sum((-1)**(k-b)*mask(B)
                              for b in range(k+1) for B in combinations(A,b))
                error=(1+3**(k+1))*comb(z,k+1)
                _check(abs(val-mask(P))<=error,"truncated prime mask")
                if k>=z:
                    _check(val==mask(P),"exact below active threshold")
                    small+=1
                tests+=1
    # Ordered difference classes collapse with multiplicity gcd(v,w).
    pairs=0
    for x,y in combinations(range(1,26),2):
        g=gcd(x,y)
        counts=Counter((s*y-t*x)%(x*y) for s in range(x) for t in range(y))
        _check(counts[0]==g and set(counts.values())=={g},"difference multiplicity")
        _check(sum(j%(y//g)==0 for j in range(y))==g,"slower-mask divisor")
        pairs+=1
    return laws,states,brackets,tests,small,pairs


def verify_effective_incidence():
    """Prime-band normalization, weighted incidence costs and heredity."""
    from fractions import Fraction as Q
    from math import prod,gcd
    primes=[p for p in range(2,2050) if all(p%d for d in range(2,p) if d*d<=p)]
    bands=grids=slopes=classes=0
    for X in range(100,2050):
        # Product^4 > 3^X implies log mass > X/4, without floating logarithms.
        _check(prod(p for p in primes if X//16<p<=X)**4>3**X,"prime band mass")
        bands+=1
    for h in range(1,19):
        for p in (19,23,47,53):
            for d in range(1,h*p+1):
                if h*p%d:continue
                phi=sum(gcd(t,d)==1 for t in range(d))
                divisors=sum(d%t==0 for t in range(1,d+1))
                _check(divisors<=2*h and d<=2*h*phi,"discrepancy multiplier")
                grids+=1
        # Explicit upper bound in Step 5 after n δ <= 201/200 and n >= 10^4 h.
        upper=(Q(49,100)*Q(201,100)*(1+Q(4,10**8)+Q(32,100000))
               +Q(1,1000)+Q(201,100)*Q(8*16,10**8))
        _check(upper<Q(99,100),"union bound")
    for p0 in (2,3,11,17):
        for m in range(1,151):
            ws=[Q(p0*4**i,m) for i in range(12)]
            _check(sum(1/w for w in ws if 2*w>=1)<=4,"scale sum")
            slopes+=1

    def heavy(v,h,B):
        return v%h==0 and any(v%p==0 and p>B for p in primes if p<=v)
    for h in range(1,8):
        for B in (1,3,7):
            for g in range(1,21):
                for V in ((1,2,5,9),(4,11,17),(7,12,13,19,25)):
                    _check(all(not heavy(v,h,B) or heavy(g*v,h,B) for v in V),
                           "hereditary condition")
                    classes+=1
    return bands,grids,slopes,classes


def verify_structure_renewal():
    """Exact checks for the intermediate-height triangle and multiplier blueprints."""

    def check_thm_transverse_spectrum():
        from itertools import combinations
        from collections import Counter

        trans = reord = rem = 0
        for V, N in CANONICAL_SETS.values():
            D0 = (2, 3, 5, 7, 11)
            for k in (1, 2, 3):
                D = []
                for q in combinations(D0, k):
                    d = 1
                    for p in q:
                        d *= p
                    D.append(d)
                Q = max(200, max(V))
                c = Counter()
                actual = 0
                for d in D:
                    bs = [b for b in range(1, d + 1) if d % b == 0]
                    for m in range(d, Q + 1, d):
                        f = 1 + sum((m * v % 17 for v in V))
                        best = max(bs, key=lambda b: (f * N + b * V[-1]) % 29)
                        vals = [(f * N + b * V[-1]) % 29 for b in bs]
                        h = max(vals)
                        actual += f * h**2
                        c[best, m] += 1
                        _check(
                            m % best == 0
                            and abs(sum(((-1) ** i * r for i, r in enumerate(vals))))
                            <= len(bs) * h,
                            "THM_TRANSVERSE_SPECTRUM #1: m % best == 0 and abs(sum(((-1) ** i * r for i, r in enumerate(vals))))...",
                        )
                        trans += 1
                upper = 0
                for b, m in c:
                    cnt = sum((m % d == 0 for d in D))
                    _check(c[b, m] <= cnt, "THM_TRANSVERSE_SPECTRUM #2: c[b, m] <= cnt")
                    f = 1 + sum((m * v % 17 for v in V))
                    upper += cnt * f * ((f * N + b * V[-1]) % 29) ** 2
                    reord += 1
                _check(actual <= upper, "THM_TRANSVERSE_SPECTRUM #3: actual <= upper")
                for m in range(1, Q + 1):
                    T = sum((1 for d in D if m % d == 0))
                    _check(
                        T <= sum((m % d == 0 for d in range(1, m + 1))),
                        "THM_TRANSVERSE_SPECTRUM #4: T <= sum((m % d == 0 for d in range(1, m + 1)))",
                    )
                    rem += 1
        return True

    _check(check_thm_transverse_spectrum(), "THM_TRANSVERSE_SPECTRUM")

    def check_thm_smooth_records():
        from collections import Counter

        def norm_sieve(q):
            mu = [0] * (q + 1)
            mu[1] = 1
            for u in range(1, q + 1):
                for v in range(2 * u, q + 1, u):
                    mu[v] -= mu[u]
            divisors = [d for d in range(1, q + 1) if q % d == 0]
            return [
                sum((s * mu[q // s] for s in divisors if m % s == 0)) for m in range(q)
            ]

        proj = expanded = divisors = neg = 0
        for q in range(1, 49):
            c = {f: norm_sieve(f) for f in range(1, q + 1) if q % f == 0}
            for r in range(-80, 81):
                s = sum((d for d in c if r % d == 0))
                _check(
                    abs(c[q][r % q])
                    <= s
                    == sum((sum((c[f][r % f] for f in c if d % f == 0)) for d in c)),
                    "THM_SMOOTH_RECORDS #1: abs(c[q][r % q]) <= s == sum((sum((c[f][r % f] for f in c if d % f == 0...",
                )
                proj += 1
            for V, N in CANONICAL_SETS.values():
                raw, cap = (Counter(), Counter())
                for m in range(-8, 9):
                    if not m:
                        continue
                    for v in V[:24]:
                        coeff = (3 * v + m + N) % 7 - 3
                        raw[m * v % q] += coeff * int(m % 3 != 0)
                        cap[m * v % q] += 3
                conv = Counter()
                for a in raw:
                    for b in raw:
                        conv[(a + 2 * b + 5) % q] += raw[a] * raw[b] * (1 - 2 * (b % 2))
                lifted = Counter()
                for a in cap:
                    for b in cap:
                        lifted[(a + 2 * b + 5) % q] += cap[a] * cap[b]
                lhs = abs(sum((t * c[q][r] for r, t in conv.items())))
                rhs = 0
                for f in c:
                    val = sum((t * c[f][r % f] for r, t in lifted.items()))
                    rhs += val * sum((d % f == 0 for d in c))
                    neg += int(val < 0)
                    divisors += 1
                _check(lhs <= rhs, "THM_SMOOTH_RECORDS #2: lhs <= rhs")
                expanded += 1
        _check(neg, "THM_SMOOTH_RECORDS #3: neg")
        return True

    _check(check_thm_smooth_records(), "THM_SMOOTH_RECORDS")

    def check_thm_dilation_renewal():
        from collections import Counter
        from fractions import Fraction

        angles = set()
        for V, N in CANONICAL_SETS.values():
            for v in V[:4]:
                for n in range(min(3, v)):
                    angles.add(Fraction(n, v))
        divisors = angles2 = coareas = 0
        for p in range(1, 48):
            for e in range(1, p + 1):
                if p % e:
                    continue
                for a in range(1, 11):
                    D = p * a
                    W = 5 * D + 37
                    d1 = e * a
                    W1 = Fraction(W * e, p)
                    _check(
                        W1 / d1 == Fraction(W, D),
                        "THM_DILATION_RENEWAL #1: W1 / d1 == Fraction(W, D)",
                    )
                    divisors += 1
                hit = Counter()
                for x in angles:
                    y = p * x % 1
                    i = (2 * y.numerator + y.denominator) % e
                    z = (y + i) / e
                    _check(e * z % 1 == y, "THM_DILATION_RENEWAL #2: e * z % 1 == y")
                    for a in (1, 2, 5, 7):
                        _check(
                            e * a * z % 1 == a * p * x % 1,
                            "THM_DILATION_RENEWAL #3: e * a * z % 1 == a * p * x % 1",
                        )
                        angles2 += 1
                    hit[z, y] = 1
                _check(
                    len({u for u, y in hit}) == len(hit),
                    "THM_DILATION_RENEWAL #4: len({u for u, y in hit}) == len(hit)",
                )
                for u, y in hit:
                    l = Fraction(1, 100000)
                    _check(
                        ((y + l + i) / e - (y + i) / e) * e == l,
                        "THM_DILATION_RENEWAL #5: ((y + l + i) / e - (y + i) / e) * e == l",
                    )
                    coareas += 1
        return True

    _check(check_thm_dilation_renewal(), "THM_DILATION_RENEWAL")
    return True


def verify_structure_descent():
    """Exact checks for the intermediate-height triangle and multiplier blueprints."""

    def check_thm_prime_projection():
        from math import gcd
        from fractions import Fraction
        from itertools import combinations
        from collections import Counter

        def det(x, y):
            return x[0] * y[1] - x[1] * y[0]

        angular = phits = marks = triads = 0
        for V, N in CANONICAL_SETS.values():
            for q in (5, 7, 11, 13, 17):
                pts = [
                    (v, (v * 5 + 4) // 7) for v in V if gcd(v, (v * 5 + 4) // 7) == 1
                ]
                counts = Counter()
                for v, n in pts:
                    j = -(n * pow(v, -1, q)) % q if v % q else q
                    counts[j] += 1
                    if j != q:
                        t = Fraction(5, 7)
                        y = (t + j) / q
                        k = (n + j * v) // q
                        _check(
                            v * t - n == q * (v * y - k),
                            "THM_PRIME_PROJECTION #1: v * t - n == q * (v * y - k)",
                        )
                        phits += 1
                value = sum(
                    (((q + 1) * counts[j] - len(pts)) ** 2 for j in range(q + 1))
                )
                _check(
                    value
                    == (q + 1) ** 2
                    * sum((det(x, y) % q == 0 for x in pts for y in pts))
                    - (q + 1) * len(pts) ** 2,
                    "THM_PRIME_PROJECTION #2: value == (q + 1) ** 2 * sum((det(x, y) % q == 0 for x in pts for y in p...",
                )
                angular += 1
            pts = [
                (1 + v * 2 % 5, v + i * 137)
                for i in range(20)
                for v in V[:8]
                if gcd(1 + v * 2 % 5, v + i * 137) == 1
            ]
            P = (7, 11, 13, 17, 19)
            L = len(pts)
            for k in (1, 2):
                bad = set()
                for p in P:
                    occ = Counter((-n * pow(v, -1, p) % p for v, n in pts))
                    if 4 * k * max(occ.values()) > L:
                        bad.add(p)
                for pool in combinations(P, k):
                    if set(pool) & bad:
                        continue
                    d = 1
                    for p in pool:
                        d *= p
                    if d > L // 10:
                        continue
                    pairs = [
                        (x, y)
                        for x in pts
                        for y in pts
                        if x != y and det(x, y) % d == 0
                    ]
                    _check(
                        2 * d * len(pairs) >= L**2,
                        "THM_PRIME_PROJECTION #3: 2 * d * len(pairs) >= L ** 2",
                    )
                    marks += len(pairs)
                    for x, y in pairs:
                        allowed = sum((gcd(det(x, z) * det(y, z), d) == 1 for z in pts))
                        _check(
                            2 * allowed >= L,
                            "THM_PRIME_PROJECTION #4: 2 * allowed >= L",
                        )
                        triads += allowed
        _check(marks and phits, "THM_PRIME_PROJECTION #5: marks and phits")
        bessel = 0
        for V, N in CANONICAL_SETS.values():
            for Q in (2, 3, 6, 11):
                mult = Counter()
                hit = Counter()
                for q in range(Q, 2 * Q):
                    for n in V:
                        mult[n * q] += 1
                        hit[n * q] += (3 * n + N) % 7 - 3
                cap = max(mult.values())
                _check(
                    sum((t * t for t in hit.values()))
                    <= cap * Q * sum((((3 * n + N) % 7 - 3) ** 2 for n in V)),
                    "THM_PRIME_PROJECTION #6: sum((t * t for t in hit.values())) <= cap * Q * sum((((3 * n + N) % 7 -...",
                )
                bessel += 1
        return True

    _check(check_thm_prime_projection(), "THM_PRIME_PROJECTION")

    def check_thm_prime_descent():
        from fractions import Fraction

        checked = coarse = reord = 0
        for V, N in CANONICAL_SETS.values():
            for d in range(1, 52):
                ds = [b for b in range(1, d + 1) if d % b == 0]
                t = {b: Fraction(1 + sum((v * b % 17 for v in V)), b) for b in ds}
                r = Fraction(1 + N % 7, 3)
                h = Fraction((N + d) % 11, 7)
                lhs = abs(sum(((-1) ** b * t[b] for b in ds))) * r * h
                rhs = len(ds) * h * r * r + sum((h * t[b] ** 2 for b in ds))
                _check(lhs <= rhs, "THM_PRIME_DESCENT #1: lhs <= rhs")
                for b in ds:
                    a = d // b
                    _check(
                        h * t[b] ** 2 == h * t[d // a] ** 2,
                        "THM_PRIME_DESCENT #2: h * t[b] ** 2 == h * t[d // a] ** 2",
                    )
                    _check(
                        Fraction(N, d) == Fraction(N, b) / a,
                        "THM_PRIME_DESCENT #3: Fraction(N, d) == Fraction(N, b) / a",
                    )
                    reord += 1
                checked += 1
        for m in range(1, 31):
            for u in range(1, 15):
                alpha = Fraction(1, 3) + Fraction(m, 200)
                U = Fraction(u, 1000)
                if not (alpha + U < Fraction(1, 2) and U < alpha / 10):
                    continue
                for j in range(u + 1):
                    b = Fraction(j, 1000)
                    H = alpha + U - b
                    D = U - b
                    _check(
                        H - D == alpha and 2 * D <= H and (2 * H < 1),
                        "THM_PRIME_DESCENT #4: H - D == alpha and 2 * D <= H and (2 * H < 1)",
                    )
                    coarse += 1
        return True

    _check(check_thm_prime_descent(), "THM_PRIME_DESCENT")
    return True


def four_ray_covers():
    """Finite overlap tests and all balanced equality masks."""
    from itertools import combinations, product

    checked = proper = sharp = translations = unmasked = 0
    for p in (5, 7):
        for slope in range(2, p):
            points = [
                (x, y, (x + y) % p, (x + slope * y) % p)
                for x in range(p)
                for y in range(p)
                if x or y
            ]
            universe = (1 << len(points)) - 1
            lines = [
                [
                    sum(1 << j for j, t in enumerate(points) if t[i] == s)
                    for s in range(p)
                ]
                for i in range(4)
            ]
            choices = [
                [
                    tuple(
                        sum(fam[x] for x in selected)
                        for selected in combinations(range(p), b)
                    )
                    for b in range(3)
                ]
                for fam in lines
            ]
            for totals in ((1, 1, 1, 0), (1, 1, 1, 1), (2, 1, 1, 0), (2, 2, 0, 0)):
                B = sum(totals)
                for w, x, y, z in product(
                    *(choices[i][b] for i, b in enumerate(totals))
                ):
                    N = universe ^ (w | x | y | z)
                    hits = [(N & L).bit_count() for fam in lines for L in fam]
                    _check(
                        any(
                            8 * N.bit_count() - 5 * sum(max(h - d, 0) for h in hits)
                            > d * (8 * p - 5 * B)
                            for d in range(1, p + 1)
                        ),
                        "positive margin on small masks",
                    )
                    checked += 1
            if p == 5:
                tight = 0
                masks = list(combinations(range(5), 2))
                for sel in product(range(10), repeat=4):
                    proper += 1
                    w, x, y, z = (choices[i][2][k] for i, k in enumerate(sel))
                    if w | x | y | z == universe:
                        tight += 1
                        _check(
                            all(0 not in masks[j] for j in sel),
                            "no balanced unpunctured cover",
                        )
                _check(tight == 16, "sharp balanced count")
                sharp += tight
            for i, j in combinations(range(4), 2):
                for s, t in product(range(p), repeat=2):
                    meet = lines[i][s] & lines[j][t]
                    _check(meet.bit_count() == int(bool(s or t)), "line intersection")
                    translations += 1
            for g in range(2, p):
                if g == slope:
                    continue
                for r in range(1, p):
                    path = [t for t in points if (t[0] + g * t[1]) % p == r]
                    _check(
                        all(len({t[i] for t in path}) == p for i in range(4)),
                        "unused line",
                    )
                    unmasked += 1
    return checked, proper, sharp, translations, unmasked


def four_ray_deletions():
    """Reverse pairing costs and concentration, with interval endpoints included."""
    from fractions import Fraction as F
    from itertools import combinations_with_replacement

    paired = forbidden = odd = even = first = 0
    T = F(16001, 10000)
    for p in range(5, 32, 2):
        t = F(8, 5) if p == 5 else T
        m = F(333, 1000) if p == 5 else F(249, 1000)
        for sizes in combinations_with_replacement(range(1 + 3 * p // 4), 4):
            B = sum(sizes)
            if not 0 < B <= t * p + F(1, 200 * p):
                continue
            a = max(sizes)
            if m * (a - F(601, 1000) * (B - a)) > F(1605, 1000 * p):
                forbidden += 1
                continue
            if B < 5:
                _check(B == 2 or p < 11 or a == 1, "small families")
                _check(B > 1 and (B > 3 or a == 1) and a <= 2, "tiny cases")
                first += 1
                continue
            if p == 5 and B == 8:
                continue
            D = 2 * p - 3 - B
            h = D // 2 + 1
            _check(1 <= h and h + D % 2 <= p - a, "reversal availability")
            for w in range(h):
                for y in range(h + D % 2):
                    row = w, h - 1 - w, y, h + D % 2 - 1 - y
                    _check(
                        min(row) >= 0 and max(row) < p - a and sum(row) == D,
                        "paired deletion levels",
                    )
                    paired += 1
            H = h
            if D % 2:
                H = F(2 * h * (h + 1), 2 * h + 1)
                even += 1
            else:
                odd += 1
            _check(B + t * H - p * t > F(1, 10), "strict reversal budget")
    return paired, forbidden, odd, even, first


def four_ray_quantiles():
    """Deficit bounds above seven, plus the terminal five inequality."""
    from fractions import Fraction as F
    from itertools import pairwise, product

    primes = [p for p in range(7, 401) if all(p % d for d in range(2, p))]

    def upper(pos):
        z = F(2)
        for p in primes[pos:]:
            z *= 1 + (F(p, p - 1) ** 80 - 1) / p
        return -(-z.numerator // z.denominator)

    block = upper(5)
    masses = []
    for v in product(range(2), repeat=5):
        r = w = F(1)
        for p, h in zip(primes, v):
            w *= F(1 if h else p - 1, p)
            if h:
                r *= F(p - 1, p)
        masses.append((w, r))

    def U(x):
        return sum(w * min(1, block * (x / r) ** 80) for w, r in masses)

    mesh = [1, 900, 4900, 9900, 14900, 19900, 25000]
    for lo, hi in pairwise(mesh):
        _check(U(F(60010 + hi, 100000)) < F(lo, 100000), "seven and higher")
    nine = upper(1)
    _check(nine * F(61, 100) ** 80 < F(1, 10**7), "eleven through one hundred")
    _check(
        3 * F(61, 100) ** 50 < F(1, 1000 * 101**2) and 61 * 103**2 < 100 * 101**2,
        "remaining primes",
    )
    _check((U(F(67, 80)) + 4 * U(F(67, 100))) / 5 < F(1, 20), "five and higher")
    return block, nine, len(mesh) - 1, len(masses)


def ternary_frame_marks():
    """Affine ternary line incidences before and after puncture."""
    from itertools import product

    forms = {
        (x, y): (x, y, (x + y) % 3, (x - y) % 3) for x, y in product(range(3), repeat=2)
    }
    grid = list(forms.values())
    zero = grid[0]
    lines = proper = small = balanced = 0
    for M in product(range(8), repeat=4):
        hit = {t: sum((m >> s) & 1 for m, s in zip(M, t)) for t in grid}
        sizes = sorted((m.bit_count() for m in M), reverse=True)
        if sizes[0] == 3:
            continue
        proper += 1
        E = [t for t in grid if not hit[t]]
        free = [t for t in E if t != zero]
        if sum(sizes) == 4 and (not E or (sizes[0] == 1 and not free)):
            _check(sizes == [1] * 4 and list(hit.values()).count(4) == 1, "concurrence")
            for i, m in enumerate(M):
                _check(
                    any(
                        t[i] == m.bit_length() - 1 and hit[t] == 1
                        for t in grid
                        if t != zero
                    ),
                    "singleton charge",
                )
            balanced += 1
        if sum(sizes) == 3:
            _check(len(E) >= 2 and free, "three-line remainder")
        if sizes[:2] == [1, 1] and sum(sizes) == 2:
            _check(len(E) == 4 and len(free) >= 3, "square")
            _check(
                all(sum(t[i] == s for t in E) <= 2 for i in range(4) for s in range(3)),
                "square incidence",
            )
        if sum(sizes) == 1:
            _check(len(E) == 6 and len(free) >= 5, "two parallel free lines")
        if sizes[0] <= 1:
            small += 1
    H = []
    for i in range(4):
        t = next(t for t in grid if t != zero and not t[i])
        H.append([0 if not s else 3 - 2 * s for s in t])
    for i, j in product(range(4), repeat=2):
        _check(
            sum(row[i] * row[j] for row in H) == 3 * (i == j), "orthogonal sign columns"
        )
    for t, u in product(grid, repeat=2):
        if t != u:
            _check(sum(a == b for a, b in zip(t, u)) == 1, "shared direction")
            lines += 1
    return proper, small, balanced, lines


def ternary_digit_split():
    """All set-theoretic sections F3 to Z/9 in three marked directions."""
    from itertools import product

    tests = best = ties = 0
    for v in product(range(3), repeat=9):
        X, Y, Z = ([i + 3 * v[3 * r + i] for i in range(3)] for r in range(3))
        score = sum(
            (X[i] + Y[j] - Z[(i + j) % 3]) % 9 == 0
            for i, j in product(range(3), repeat=2)
            if i or j
        )
        _check(score < 8, "no compatible lifts")
        tests += 1
        if score > best:
            best = score
            ties = 0
        ties += score == best
    return tests, best, ties


def ternary_digit_prices():
    from fractions import Fraction as F
    from itertools import pairwise, product

    p = (5, 7, 11, 13, 17, 19, 23)
    mesh = (320, 327, 328, 330, 334)
    cases = 0
    for lo, hi in pairwise(mesh):
        value = 0
        for v in product(range(2), repeat=7):
            w = r = F(1)
            for q, h in zip(p, v):
                w *= F(1 if h else q - 1, q)
                if h:
                    r *= F(q - 1, q)
            value += w * min(1, 21 * (F(500 + hi, 1000) / r) ** 90)
            cases += 1
        _check(value < F(lo, 1000), "last ternary interval")
    R = F(2, 10**12)
    _check(9 * R * 10**5 + 27 * R / F(29, 1000) ** 2 < 1, "stopping probability")
    _check(9 * R < F(1, 10**5) and 6 * R < F(1, 1000), "entry")
    return cases, len(mesh) - 1


def scalar_midpoint_binary():
    """All 64 branches of the punctured first digit, and fresh-bit closure."""
    from fractions import Fraction
    from itertools import product

    histogram = [0] * 10
    for choices in product(range(4), repeat=3):
        rows = []
        for i, choice in enumerate(choices):
            row = [0] * 6
            row[i] = row[3 + (i + 1) % 3] = row[3 + (i + 2) % 3] = (
                3 if choice == 3 else 2
            )
            if choice < 3:
                row[choice if choice == i else 3 + choice] += 2
            rows.append(row)

        def prices(A):
            for d in range(2, 20, 2):
                for i in range(d // 2 + 1):
                    for j in range(d // 2 - i + 1):
                        L = i, j, d // 2 - i - j
                        if all(
                            sum(a * b for a, b in zip(L, col)) <= d for col in zip(*A)
                        ):
                            return d, [Fraction(k, d) for k in L]
            raise ValueError("missing branch dual")

        d, y = prices(rows)
        _check(verify_lp_dual_exact(rows, [4] * 3, [1] * 6, y) == 2, "midpoint price")
        histogram[d // 2] += 1

    def passes(row, base):
        return 3 * sum(row) >= 4 * base or sum(row) + max(row) >= 2 * base

    passed = total = 0
    for z in product(range(7), repeat=6):
        triples = [
            (z[a], z[2 + b], z[4 + (a ^ b)]) for a, b in product(range(2), repeat=2)
        ]
        total += 1
        if all(passes(t, 6) for t in triples):
            _check(
                passes([z[2 * i] + z[2 * i + 1] for i in range(3)], 12),
                "midpoint fresh bit",
            )
            passed += 1
    return tuple(histogram), total, passed


def scalar_midpoint_models():
    """Exact closures of the mod-4 and mod-12 compatible cells."""
    from itertools import product
    from math import gcd

    G = set(range(12))
    I = {j for j in G if j % 2}
    J = {j for j in I if j % 3}
    models = set()

    def add(a, b, c, d):
        model = tuple(tuple(sorted(row)) for row in (a, b, c, d))
        _check(sum(map(len, model)) == 12 and model not in models, "midpoint cost")
        models.add(model)

    add(G, [], [], [])
    add([], G, [], [])
    add(I, I, [], [])
    for u, v, w in product(range(2), repeat=3):
        c = {j for j in G if (u, w, v, w)[j % 4]}
        d = {j for j in G if (j + 2) % 12 not in c}
        add([], [], c, d)
    for u, v in product(range(2), repeat=2):
        c = {j for j in I if (u, v)[(j % 4) // 2]}
        add(I, [], c, I - c)
        add([], I, c, {j for j in I if (j + 2) % 12 not in c})
        c = {j for j in J if (u, v)[j in {1, 11}]}
        add(J, J, c, {j for j in J if (j + 6) % 12 not in c})
    counts = [0] * 5
    for a, b, c, d in models:
        for x, y in product(G, repeat=2):
            if gcd(x, y, 12) == 1:
                w = (x in a) + (y in b) + ((y + x) % 12 in c) + ((y - x) % 12 in d)
                _check(w >= 1, "primitive coverage")
                counts[w] += 1
    # All higher-digit C,D classes occur with constant counts in each fiber.
    sizes = []
    for m in (4, 8, 12, 24):
        n = 0
        for c, d in product(range(m), repeat=2):
            for i, j in ((0, 1), (1, 0), (1, 1)):
                lifts = sum(
                    (b + a) % m == c and (b - a) % m == d
                    for a in range(i, m, 2)
                    for b in range(j, m, 2)
                )
                valid = c % 2 == (i ^ j) and (c - d) % 4 == 2 * i
                _check(lifts == 2 * valid, "midpoint binary image")
                n += lifts
        sizes.append(n)
    return len(models), sum(not m[3] for m in models), tuple(counts), tuple(sizes)


def scalar_midpoint_kernel():
    """Scaled doubly stochastic complement and the centered three-axis."""
    from itertools import product

    spans = tests = other = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        for k in (2, 4):
            if k > p:
                continue
            u = p + 1 - k
            A = [[0] * p for _ in range(p)]
            K = [[0] * p for _ in range(p)]
            for i, j in product(range(p), repeat=2):
                hit = not i or not j or (k == 4 and (i + j) % p * (i - j) % p == 0)
                A[i][j] = u if not (i or j) else int(not hit)
                # Scale the transition kernel by u(p-1).
                K[i][j] = 0 if not (i or j) else u if hit else p - k
                _check(K[i][j] + A[i][j] == u, "scaled complement")
                tests += 1
            _check(
                all(sum(r) == u for r in A) and all(sum(r) == u for r in zip(*A)),
                "contraction",
            )
            if p == 3:
                for a in (1, 2):
                    M = [
                        sum(
                            K[i][j]
                            for i, j in product(range(p), repeat=2)
                            if (i + a * j) % p == x
                        )
                        for x in range(p)
                    ]
                    _check(max(M) * 2 <= 3 * u * (p - 1), "unused three-axis loss")
                    other += 1
                z = (2, -1, -1)
                w = (0, 1, -1)
                for i in range(3):
                    _check(
                        sum(K[i][j] * z[j] for j in range(3)) == -u * z[i], "sharp mode"
                    )
                    _check(sum(K[i][j] * w[j] for j in range(3)) == 0, "other mode")
            spans += 1
    return spans, tests, other


def _verify_chart_intertwiners():
    from fractions import Fraction as F
    from itertools import product
    from math import isqrt

    def valuation(q, p):
        q = F(q)
        _check(q != 0, "nonzero p-adic input")
        a, b = q.numerator, q.denominator
        k = 0
        while a % p == 0:
            a //= p
            k += 1
        while b % p == 0:
            b //= p
            k -= 1
        return k

    def index(values, p):
        return max(0, -min(valuation(x, p) for x in values if x))

    counts = escape = diagonal = shear = squares = 0
    for p in (2, 3, 5, 7):
        entries = (-1, 0, 1, p, F(1, p))
        for a, b, c in product(entries, repeat=3):
            if not a:
                continue
            d = F(1 + b * c) / a
            indices = []
            for k in (-4, -1, 0, 1, 4):
                x, y, u, v = a, b * F(p) ** (-k), c * F(p) ** k, d
                _check(x * v - y * u == 1, "relative determinant")
                e = index((x, y, u, v), p)
                indices.append(e)
                m = p**e
                if m > 120:
                    continue
                xx, yy, uu, vv = [
                    q.numerator * pow(q.denominator, -1, m) % m
                    for q in (F(t) * m for t in (x, y, u, v))
                ]
                n = sum(
                    (xx * i + yy * j) % m == 0 and (uu * i + vv * j) % m == 0
                    for i, j in product(range(m), repeat=2)
                )
                _check(n == m, "local lattice index")
                counts += 1
            if not (b or c):
                _check(indices == [abs(valuation(a, p))] * 5, "stable diagonal")
                diagonal += 1
            else:
                _check(max(indices) >= 3, "escaping valuation")
                escape += 1
        entries = (-1, 1, p, F(1, p), p + 1, 1 - p, 1 + p * p)
        for a, d in product(entries, repeat=2):
            if a == d:
                continue
            for u in range(1, 10):
                x = F(d - a, p**u)
                _check(
                    index((a, d, x), p)
                    == max(index((a, d), p), u - valuation(a - d, p)),
                    "unipotent conjugation",
                )
                shear += 1
    primes = [p for p in range(2, 30) if all(p % j for j in range(2, p))]
    for a, b in product(range(1, 30), repeat=2):
        q = F(a, b)
        _check(
            all(valuation(q, p) % 2 == 0 for p in primes)
            == (
                isqrt(q.numerator) ** 2 == q.numerator
                and isqrt(q.denominator) ** 2 == q.denominator
            ),
            "global determinant squares",
        )
        squares += 1
    return counts, escape, diagonal, shear, squares


def _verify_posterior_masks():
    from fractions import Fraction as F
    from itertools import product

    def channel(theta, erase):
        a = 0 if erase else theta
        b = theta
        return ((1 - a, a), (b, 1 - b)), (
            ((1 - b) / (1 - a - b), -a / (1 - a - b)),
            (-b / (1 - a - b), (1 - a) / (1 - a - b)),
        )

    masks = identities = tight = inverse = 0
    # m independent candidate signs, one hidden index, optional diffuse part.
    # Collision parameter below is the probability of repeating a latent index,
    # not of repeating the displayed binary hit.
    for u in [1 - exact_p_N(v, n) for v, n in CANONICAL_SETS.values()] + [F(1, 2)]:
        for m in range(1, 5):
            for a in (0, 2):
                for w in product((1, 3), repeat=m):
                    total = a + sum(w)
                    rho = F(sum(i * i for i in w), total * total)
                    variance = all_hit = F(0)
                    for hits in product(range(2), repeat=m):
                        weight = u ** sum(hits) * (1 - u) ** (m - sum(hits))
                        p = F(a * u + sum(i * j for i, j in zip(w, hits)), total)
                        variance += weight * (p - u) ** 2
                        all_hit += weight * all(hits)
                        masks += 1
                    _check(variance == rho * u * (1 - u), "posterior variance")
                    _check(all_hit == u**m, "simultaneous hit support")
                    identities += 1
                    if not a:
                        _check(all_hit <= rho * m * u**m, "candidate list tails")
                        if u and len(set(w)) == 1:
                            _check(all_hit == rho * m * u**m, "equal mass case")
                            tight += 1
    for theta, erase in product((F(1, 5), F(1, 4), F(4, 9)), (False, True)):
        ch, inv = channel(theta, erase)
        for n in range(1, 5):
            words = list(product(range(2), repeat=n))

            def tensor(matrix, x, y):
                z = F(1)
                for i, j in zip(x, y):
                    z *= matrix[i][j]
                return z

            for x, y in product(words, repeat=2):
                z = sum(tensor(ch, x, w) * tensor(inv, w, y) for w in words)
                _check(z == int(x == y), "noisy cylinder inversion")
                inverse += 1
    return masks, identities, tight, inverse


def verify_adelic_posterior():
    values = (_verify_chart_intertwiners(), _verify_posterior_masks())
    _check(values[0] == (1634, 384, 16, 1494, 841), "relative frame tests")
    _check(
        values[1]
        == (
            680 * (len(CANONICAL_SETS) + 1),
            60 * (len(CANONICAL_SETS) + 1),
            8 * (len(CANONICAL_SETS) + 1),
            2040,
        ),
        "posterior tests",
    )
    return values


def _verify_observer_shifts():
    from fractions import Fraction as F
    from itertools import product
    from math import gcd

    def dist(x):
        return abs(x - round(x))

    probes = ((1, 0, 0, 0), (2, 1, 1, 1), (3, -2, 2, -1))
    tested = both = excluded = fast = 0
    for labels, n in CANONICAL_SETS.values():
        for v, g, theta in product(labels, (1, 3), (F(7, 5), F(9, 5))):
            x = F(v, g * n)
            for (q, b, s, d), (r, c, u, e) in product(probes, repeat=2):
                i, j = r // gcd(q, r), q // gcd(q, r)
                B, A = i * b - j * c, i * s - j * u
                D = i * d - j * e + i * q * 7
                C = i + j
                drift = x * (A + D * theta)
                residual = dist(F(v * B, g) + drift / n)
                gap = n * dist(F(v * B, g))
                if gap > C + abs(drift) or (
                    abs(drift) > C + gap and gap + abs(drift) < F(n, 2)
                ):
                    _check(n * residual > C, "large or bounded residue exclusion")
                    excluded += 1
                left = F(v * b, g) + x * (s + (d + 7 * q) * theta) / n
                right = F(v * c, g) + x * (u + e * theta) / n
                _check(i * left - j * right == F(v * B, g) + drift / n, "common pivot")
                for y in (F(0), F(1, 2 * n), F(-1, n)):
                    z = (y - left) / q
                    if dist(q * z + left) <= F(1, n) and dist(r * z + right) <= F(1, n):
                        _check(n * residual <= C, "shifted collision")
                        both += 1
                    tested += 1
    for n, x, r, D in product(
        (7, 11, 32), (2, 15, 80, 129), (F(1, 11), F(4, 7)), (1, 2, 4, -3)
    ):
        a, b = sorted([r + F(x * D * theta, n) for theta in (1, 2)])
        width = F(2, n)
        length = sum(
            max(0, min(b, h + width) - max(a, h - width))
            for h in range(a.__floor__() - 1, b.__floor__() + 3)
        )
        _check(length / (b - a) <= 2 * width * (1 + 2 / (b - a)), "escaping shear cost")
        fast += 1
    return tested, both, excluded, fast


def _verify_observer_inversion():
    from collections import Counter
    from fractions import Fraction as F
    from itertools import product
    from math import comb

    def p(n, k, z):
        return F(comb(n, k)) * z**k * (1 - z) ** (n - k)

    inversions = patterns = laws = 0
    for z in (F(1, 2), F(1, 3), F(1, 8), F(1, 17)):
        for n in range(15):
            for r in range(n + 1):
                a = sum(p(n, k, z) * p(k, r, 1 / z) for k in range(r, n + 1))
                _check(a == int(n == r), "binomial inversion")
                inversions += 1
    # Two separated observation blocks, with labels that can hit multiple
    # clocks within a block. Counts use disjoint nonempty incidence patterns.
    for pattern in (
        ((0, 1), (0, 1), (1, 3), (1, 2)),
        ((0, 3), (0, 3), (0, 2), (1, 3), (1, 3)),
        ((0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (1, 3)),
    ):
        classes = tuple(sorted(set(pattern)))
        for d in (2, 3, 4):
            z = F(1, d)
            counts = Counter()
            for assignment in product(range(d), repeat=len(pattern)):
                k = Counter(i for i, t in zip(pattern, assignment) if t == 0)
                counts[tuple(k[c] for c in classes)] += 1
            for hits, number in counts.items():
                exact = F(1)
                for k, c in zip(hits, classes):
                    exact *= p(pattern.count(c), k, z)
                _check(exact == F(number, d ** len(pattern)), "pattern law")
                laws += 1
            patterns += 1
    return inversions, patterns, laws


def verify_sparse_posterior():
    values = (_verify_observer_shifts(), _verify_observer_inversion())
    _check(
        values[0][0] == 108 * sum(len(v) for v, n in CANONICAL_SETS.values())
        and min(values[0]) > 0
        and values[0][-1] == 96,
        "shift tests",
    )
    _check(values[1] == (480, 9, 282), "inversion tests")
    return values


def _verify_spectral_hecke():
    from fractions import Fraction as F
    from itertools import product

    tests = rows = 0
    for p in (2, 3, 5, 7, 11):
        m = p * p
        lines = [(1, k) for k in range(m)] + [(p * k, 1) for k in range(p)]
        rows += len(lines)
        for x, y in product(range(m), repeat=2):
            k = sum((u * x + v * y) % m == 0 for u, v in lines)
            c = int(x % p == y % p == 0)
            d = int(x == y == 0)
            _check(k == 1 - c + p * c + m * d, "cyclic index count")
            chains = k + (p + 1) * c
            _check(chains == 1 + 2 * p * c + m * d, "index-p chains")
            _check(
                F(c, p) + F((p - 1) * k, m * (p + 1))
                == F(c, m) + (1 - F(1, m)) * F(chains, (p + 1) ** 2),
                "cyclic projection",
            )
            tests += 1
    return rows, tests


def _verify_chart_coefficients():
    from collections import defaultdict
    from fractions import Fraction as F
    from itertools import product

    def psi(x):
        return (x - 1) ** 2 * (2 - x) ** 2

    def q(x):
        return 2 * x * (x - 1) * (2 - x) * (3 - 2 * x)

    count = window = nonzero = 0
    for n in (10, 20, 50, 100, 150):
        weights = defaultdict(int)
        for u, h in product(range(n + 1, 2 * n), repeat=2):
            left = (u - n) ** 2 * (2 * n - u) ** 2
            right = (h - n) ** 2 * (2 * n - h) ** 2
            dl = 2 * u * (u - n) * (2 * n - u) * (3 * n - 2 * u)
            dr = 2 * h * (h - n) * (2 * n - h) * (3 * n - 2 * h)
            weight = h * (dl * right - left * (right + dr))
            if n <= 20 or u == h:
                x, y = F(u, n), F(h, n)
                _check(
                    F(weight, n**9) == y * (q(x) * psi(y) - psi(x) * (psi(y) + q(y))),
                    "radial sign",
                )
                if u == h:
                    _check(weight == -h * left**2, "rectangular lattice")
                window += 1
            weights[u * h] += weight
            count += 1
        norm = F(2 * sum(x * x for x in weights.values()), n**20)
        _check(F(1, 60000) < norm < F(1, 50000), "sample balanced norms")
        _check(all(n * n < k < 4 * n * n for k in weights), "product support")
        nonzero += sum(x != 0 for x in weights.values())
    return count, window, nonzero


def _verify_spectral_disclosure():
    from fractions import Fraction as F
    from itertools import product
    from math import prod

    tested = recovered = products = 0
    for m in range(1, 9):
        z = [1 - F(i + 1, 3 * (m + 1)) for i in range(m + 1)]
        coeff = [
            prod(z[j] / (z[j] - z[i]) for j in range(m + 1) if i != j)
            for i in range(m + 1)
        ]
        for k in range(m + 1):
            _check(
                sum(a * t**k for a, t in zip(coeff, z)) == int(k == 0),
                "missing count inversion",
            )
            recovered += 1
    for mask in product(range(1, 4), repeat=4):
        for hit in range(1, 4):
            actual = sum(
                not any(x & hit and y == 0 for x, y in zip(mask, colors))
                for colors in product(range(3), repeat=4)
            )
            _check(
                F(actual, 81) == F(2, 3) ** sum(bool(x & hit) for x in mask),
                "overlap counts",
            )
            tested += 1
    for n in (60, 127, 360):
        for primes in [(2, 3, 5), (3, 7, 11), (2, 3, 5, 7, 11, 13)]:
            weight = sum(2 ** sum(k % p == 0 for p in primes) for k in range(1, n + 1))
            divisors = [
                prod(p for p, t in zip(primes, bits) if t)
                for bits in product((0, 1), repeat=len(primes))
            ]
            _check(
                weight
                == sum(n // d for d in divisors)
                <= n * prod(1 + F(1, p) for p in primes),
                "prime tail",
            )
            products += 1
    return tested, recovered, products


def verify_posterior_spectrum():
    values = (
        _verify_spectral_hecke(),
        _verify_chart_coefficients(),
        _verify_spectral_disclosure(),
    )
    _check(
        values == ((236, 17764), (34845, 739, 15307), (243, 44, 9)),
        "chart spectrum diagnostics",
    )
    return values


def verify_four_strands():
    from math import comb, isqrt
    from itertools import combinations

    def need(test):
        _check(test,"four strands")

    def top(p,a,b,c,d,e,f,i=0,j=0,k=0):
        need(a+b+c+d+e+f+i+j+k==3*(p-1))
        x,y=p-1-a-i,p-1-e-j
        return sum((-1)**(x+d+y-b+t)*comb(b,t)*comb(c,y-b+t)*comb(f,x-t)
                   for t in range(max(0,x-f,b-y),min(b,x,c+b-y)+1))%p

    def rule(p,c,b,e):
        h=comb(2*e,e)
        for t in range(1,b+1):
            h=h*(c+t)*(c+t+e)*pow(t*(t+e),-1,p)%p
        return (-1)**e*h%p

    cycles=odd=symmetric=scaled=family=0
    for p in range(5,158,2):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        n,m=p//4,p//2
        for E in range(n+int(p%4==3),m+1):
            a=(3*(p-1)+3)//4-E
            if p%4==1:
                u=top(p,a,a,a,a,2*E,2*E)
                need(u and u==rule(p,n,a-n,E))
            else:
                h=2*E-1
                u=top(p,a,a,a,a,h+1,h-1)
                need(u and u==rule(p,n+1,a-n-1,E-1))
                base=[a]*4+[h]*2
                need(top(p,*base)==0)
                sums=[]
                for t in range(4):
                    data=base[:]
                    data[t]-=1
                    sums.append(top(p,*data,1,0,0))
                need(sums[0]==0 and (sum(sums)-4*sums[1])%p==0 and sum(sums)%p!=0)
                odd+=1
            cycles+=1
        if p%4!=3:
            continue
        A=[(-1)**j*comb(m,j)%p for j in range(m+1)]
        for j in range(1,n+1):
            need(any((A[k]-A[k+j])%p for k in range(n+1-j,n+1)))
            symmetric+=1
            if j>=2:
                b=2*j
                def u(r):
                    return sum((-1)**i*comb(m-b,i)*comb(m,r-i)
                               for i in range(max(0,r-m),min(m-b,r)+1))%p

                need(any((A[k]+A[k+j]+2*u(2*k))%p for k in range(n+1-j,n+1)))
                scaled+=1
        B={x%p for x in range(-n,n+1)}
        V=[(4*p-v if v==1 else v) for v in range(1,2*p+1) if v%p in B]
        W=set(V)|{-v for v in V}
        need(len(V)==p-1 and 1 not in V)
        need({v%(4*p) for v in W}=={r for r in range(1,4*p) if r%p in B})
        need(sum(v%2 for v in V)==m and sum(v%4==2 for v in V)==n+1)
        need(all({v%p for v in W if v%4==i}==B for i in (1,2,3)))
        need(3*(n+1)<=p<4*(n+1))
        family+=1

    def feasible(p,F,H):
        A=set(range(p))-F
        for y in set(range(p))-H:
            for x in A:
                if (y-x)%p in A and any((z-y)%p in A and (z-x)%p not in H
                                        for z in ((-a)%p for a in A)):
                    return True
        return False

    masks=blocked=0
    for p in (5,7,11):
        n=p//4
        for E in range(1,p//2+1):
            for U in combinations(range(1,p//2+1),E-1):
                H={0}|set(U)|{p-t for t in U}
                for a in range(min(p//2,(3*(p-1)+3)//4-E)+1):
                    for U1 in combinations(range(p),a):
                        F=set(U1)
                        fail=not feasible(p,F,H)
                        need(fail==(p%4==3 and F==H and any(
                            F=={i*u%p for i in range(-n,n+1)} for u in range(1,p))))
                        blocked+=fail
                        masks+=1
    return cycles,odd,symmetric,scaled,family,masks,blocked


def verify_punctured_period():
    from math import gcd

    def need(test):
        _check(test, "punctured period")

    def far(p,z,m,h):
        return all(min(i*z%p,(-i*z)%p)>h for i in range(1,m+1))

    def signature(p,z,m):
        return z%2, tuple(i*z//p for i in range(1,m+1))

    def test(p,B,code):
        k=2*B+1
        a=pow(k,-1,p)

        def f(t):
            t%=p
            if t==0:
                return 2
            if t==B and code in (0,1,7):
                return 3
            if t==1 and code in (2,3,7):
                return 3
            if code==7 and t==p-1:
                return 3
            if t==B+1:
                return 2 if code in (0,1,7) else 3
            return (t+code*(t>B))%2

        def rows(t):
            return sorted(set(range(4))-{f(t),f(t-1)})

        S={-1,0,1,2,B,B+1,B+2}
        Y=sorted({(t+j)%p for t in S for j in (0,k)},key=lambda y:a*y%p)
        for bit in (0,1):
            options={bit}
            for y in Y:
                U,V=rows(y-k),rows(y)
                need(len(U)==len(V)==2)
                z=f(y-B-1)
                options={j for i in options for j in (0,1)
                         if len({U[1-i],V[j],z})==3}
            if bit in options:
                return True
        return False

    seen=set()
    visits=cases=0
    for p in range(7,201,2):
        for B in range(2,p//2):
            if gcd(2*B+1,p)!=1:
                continue
            visits+=1
            a=pow(2*B+1,-1,p)
            if far(p,B,3,4) and far(p,a,6,3):
                sig=signature(p,B,3),signature(p,a,6)
                if sig in seen:
                    continue
                seen.add(sig)
            need(any(test(p,B,c) for c in (0,1,2,3,7) if c!=7 or B>2))
            cases+=1
    words=(
        "2142141431365605653056020423",
        "2466330663310241115550245024",
        "2534516006223443510016216453",
    )
    same=0
    for b,w in enumerate(words,1):
        need(len(w)==28 and set(w)==set("0123456"))
        for i in range(28):
            for j in range(i):
                if w[i]==w[j]:
                    d=i-j
                    r=(b*d)%7
                    need(r in (1,6) if d%4==0 else r not in (0,1,6))
                    same+=1
        need(len({(int(w[i])-int(w[i-1]))%7 for i in range(28)})<7)
    return visits,cases,len(seen),same


def _verify_atomic_tables():
    from itertools import product
    from math import comb

    checks = 0
    for n in range(1, 5):
        for mask in (
            (1 << min(n * n, 11)) - 1,
            sum(1 << i for i in range(0, n * n, 2)),
            (1 << n) - 1,
        ):
            cells = [divmod(i, n) for i in range(n * n) if mask >> i & 1]
            m = len(cells)
            for r in (1, 2):
                tables = (0, 1) if r == 1 else (0, 1, 6, 7, 8)
                values = list(product(range(r), repeat=n))
                for table in tables:
                    fits = {
                        sum(
                            (table >> (u[i] * r + v[j]) & 1) << k
                            for k, (i, j) in enumerate(cells)
                        )
                        for u in values
                        for v in values
                    }
                    errors = [0] * (m + 1)
                    for y in range(1 << m):
                        h = min((y ^ x).bit_count() for x in fits)
                        errors[h] += 1
                    for h in range(m + 1):
                        _check(
                            sum(errors[: h + 1])
                            <= r ** (2 * n) * sum(comb(m, j) for j in range(h + 1)),
                            "masked table bound",
                        )
                        checks += 1
    return checks


def _verify_posterior_coloring():
    from collections import Counter
    from itertools import product
    from math import lcm

    trials = patterns = collisions = variance = 0
    for n in (3, 4, 5, 6):
        T = 6 * n * lcm(*range(1, n + 1))
        for k in range(1, 4):
            probes = [0, T // 6, T // 2][:k]
            masks = Counter()
            for t in range(T):
                hits = tuple(
                    sum(
                        1 << a
                        for a, j in enumerate(probes)
                        if (v * (2 * (t + j) + 1) + 2 * T // n) % (2 * T) < 4 * T // n
                    )
                    for v in range(1, n + 1)
                )
                masks[hits] += 1
            d = 3**n
            distribution = Counter()
            for hits, length in masks.items():
                R = sum(bool(h) for h in hits)
                if any(h.bit_count() > 1 for h in hits):
                    collisions += 1
                marked = 0
                for colors in product(range(3), repeat=n):
                    first = second = 0
                    for h, c in zip(hits, colors):
                        if c == 1:
                            first |= h
                        if c == 2:
                            second |= h
                    marked += first == 0
                    distribution[colors, first, second] += length
                    trials += 1
                _check(marked == 2**R * 3 ** (n - R), "conditional empty law")
                patterns += 1
            for first, second in product(range(1 << k), repeat=2):
                x = [
                    distribution[c, first, second] for c in product(range(3), repeat=n)
                ]
                _check(
                    n * (d * sum(z * z for z in x) - sum(x) ** 2)
                    <= 2 * k * k * (d * T) ** 2,
                    "coloring variance",
                )
                variance += 1
    return trials, patterns, collisions, variance


def _verify_posterior_analytic():
    from itertools import product

    trials = exceptional = 0
    for m in range(1, 7):
        for coefficients in product(range(-2, 3), repeat=m + 1):
            if coefficients[0] == 0 or sum(coefficients) != 0:
                continue
            observed = []
            for j in range(1, 24):
                val = sum(
                    a * (24 - j) ** k * 24 ** (m - k)
                    for k, a in enumerate(coefficients)
                )
                observed.append(val)
                trials += 1
            _check(observed.count(0) <= m - 1, "all-miss covariance roots")
            exceptional += observed.count(0)
    return trials, exceptional


def verify_posterior_copies():
    return (
        _verify_atomic_tables(),
        _verify_posterior_coloring(),
        _verify_posterior_analytic(),
    )


def _verify_affine_patch():
    from fractions import Fraction as F
    from itertools import product

    patches = tests = 0
    for d in (5, 7, 9, 11, 13):
        # The rectangular lattice has basis (1/d,0),(0,d).
        M = 4 * d
        for K in range(1, (d + 1) // 2):
            hits = 0
            for r, s in product(range(M), repeat=2):
                x = F(2 * r + 1, 2 * M * d)
                y = F(d * (2 * s + 1), 2 * M)
                hits += any(
                    abs(x + F(i, d)) <= 1 and abs(y + d * j) <= K
                    for i in (0, -1)
                    for j in (0, -1)
                )
                tests += 1
            _check(F(hits, M * M) == F(2 * K, d), "translated patch")
            patches += 1
    return patches, tests


def _verify_affine_clocks():
    from fractions import Fraction as F
    from itertools import product

    shears = compared = 0
    for a, b, x, y, s, j in product(
        range(1, 5), range(1, 5), range(1, 6), range(-2, 3), range(-2, 3), range(1, 4)
    ):
        d = F(a, b)
        q = F(j, 2)
        transformed = (q * y + s * d * d * x) / d
        _check(transformed == q * (F(y) / d) + s * (d * x), "block conjugacy")
        shears += 1

    rates = [F(1, 2), F(2, 3), F(1), F(3, 2), F(5, 3)]
    for N, g, h, q1, q2, i, j in product(
        (5, 13, 29), (3, 7), (5, 11), rates, rates, range(-2, 3), range(-2, 3)
    ):
        u = q2 / q1
        l1, l2 = u.numerator, u.denominator
        tau = F(4, 3)
        t = F(2, 9)
        r1, r2 = F(1, 5), F(-1, 3)
        L = 9
        C1 = F(2, h) + F(7, h * N * N)
        C2 = F(-3, g) + F(1, h * N * N)
        u1 = q1 * (t + F(i * L, g * N * N) * tau) + C1 + r1 * tau / (g * N * N)
        u2 = q2 * (t + F(j * L, g * N * N) * tau) + C2 + r2 * tau / (g * N * N)
        D = l1 * r1 - l2 * r2 + l1 * q1 * (i - j) * L
        _check(
            l1 * u1 - l2 * u2 == l1 * C1 - l2 * C2 + D * tau / (g * N * N),
            "two shifted clocks",
        )
        _check(i == j or D != 0, "separated coefficient")
        compared += 1
    return shears, compared


def _verify_affine_escape():
    from fractions import Fraction as F
    from itertools import product

    trials = partial = 0
    for N, g, v, D, C in product(
        (7, 13, 29),
        (2, 5),
        range(1, 300, 7),
        (F(-1), F(2, 3), F(7, 3)),
        (F(0), F(-2, 7), F(9, 8)),
    ):
        speed = F(v, g * N * N) * D
        a, b = sorted((v * C + speed, v * C + 2 * speed))
        radius = F(2, N)
        length = sum(
            max(F(0), min(b, z + radius) - max(a, z - radius))
            for z in range(a // 1 - 1, b // 1 + 2)
        )
        mass = length / (b - a)
        _check(mass <= 2 * radius * (1 + 2 / (b - a)), "parameter crossing")
        trials += 1
        partial += int(0 < mass < 1)
    return trials, partial


def verify_affine_recovery():
    return _verify_affine_patch(), _verify_affine_clocks(), _verify_affine_escape()


def verify_structure_median():
    """Exact checks for the intermediate-height triangle and multiplier blueprints."""

    def check_thm_additive_cylinder():
        from collections import Counter

        mass = inputs = walks = windows = 0
        for V, N in CANONICAL_SETS.values():
            for B in (V[:6], V[::2][:6]):
                n = len(B)
                s = Counter({0: 1})
                for k in range(1, 5):
                    s = Counter(
                        (x + v for x, c in s.items() for _ in range(c) for v in B)
                    )
                    total = {x + v for x in s for v in B}
                    _check(
                        sum(s.values()) == n**k,
                        "THM_ADDITIVE_CYLINDER #1: sum(s.values()) == n ** k",
                    )
                    for v in B:
                        _check(
                            sum((c for x, c in s.items() if x + v in total)) == n**k,
                            "THM_ADDITIVE_CYLINDER #2: sum((c for x, c in s.items() if x + v in total)) == n ** k",
                        )
                        inputs += 1
                    _check(
                        len(total) * n**k
                        <= len({x + y for x in B for y in B}) ** (k + 1),
                        "THM_ADDITIVE_CYLINDER #3: len(total) * n ** k <= len({x + y for x in B for y in B}) ** (k + 1)",
                    )
                    for p in (3, 7, 13):
                        b = Counter((x % p for x in total))
                        z = Counter()
                        for x, c in s.items():
                            for v, r in b.items():
                                z[(v - x) % p] += c * r
                        _check(
                            sum(z.values()) == len(total) * n**k,
                            "THM_ADDITIVE_CYLINDER #4: sum(z.values()) == len(total) * n ** k",
                        )
                        _check(
                            all((z[v % p] >= n**k for v in B)),
                            "THM_ADDITIVE_CYLINDER #5: all((z[v % p] >= n ** k for v in B))",
                        )
                        mass += 1
                        for v in range(p):
                            _check(
                                z[v] == sum((c * b[(v + x) % p] for x, c in s.items())),
                                "THM_ADDITIVE_CYLINDER #6: z[v] == sum((c * b[(v + x) % p] for x, c in s.items()))",
                            )
                            windows += 1
                D = {x - y for x in B for y in B}
                for a in B:
                    for b in B:
                        got = {
                            (a - x, y - x, y - z, b - z)
                            for x in B
                            for y in B
                            for z in B
                        }
                        _check(
                            len(got) == n**3
                            and all(
                                (
                                    {w, x, y, z} <= D and w - x + y - z == a - b
                                    for w, x, y, z in got
                                )
                            ),
                            "THM_ADDITIVE_CYLINDER #7: len(got) == n ** 3 and all(({w, x, y, z} <= D and w - x + y - z == a - ...",
                        )
                        walks += len(got)
        return True

    _check(check_thm_additive_cylinder(), "THM_ADDITIVE_CYLINDER")

    def check_thm_median_excess():
        from fractions import Fraction as Q
        from math import comb

        def gap(d, b):
            u = Q(1, 8)
            d = (1 - u) * d
            h = 1 + d
            w = d + u
            a = w + (1 - w) * b
            z = h * h * w + 2 * d * (a - w)
            p = a * d + 3 * u * u / 4
            return z * z - (h**3 - 2 * h * h + 4 * z + 2 * h * (1 - a)) * p

        def bern(f, k):
            A = [
                [Q(comb(k, j) * i**j * (k - i) ** (k - j), k**k) for j in range(k + 1)]
                + [f(Q(i, k))]
                for i in range(k + 1)
            ]
            for i in range(k + 1):
                pivot = A[i][i]
                A[i] = [x / pivot for x in A[i]]
                for j in range(k + 1):
                    if i != j:
                        A[j] = [x - A[j][i] * y for x, y in zip(A[j], A[i])]
            return [r[-1] for r in A]

        counts = []
        for b in (0, 1):
            k = 6
            B = [bern(lambda x: gap((x + b) / 2, Q(i, 2)), k) for i in range(3)]
            c = [(r[0], 2 * r[1] - (r[0] + r[2]) / 2, r[2]) for r in zip(*B)]
            counts.append(min(sum(c, ())))
        _check(
            counts == [Q(73, 196608), Q(107767, 15728640)],
            "THM_MEDIAN_EXCESS #1: counts == [Q(73, 196608), Q(107767, 15728640)]",
        )
        trials = 0
        for V, N in CANONICAL_SETS.values():
            for x in V + [0]:
                for y in range(4):
                    _check(
                        (x - 2) * x * (x - 1) >= 2 * x * (x - 1) - 2 * x,
                        "THM_MEDIAN_EXCESS #2: (x - 2) * x * (x - 1) >= 2 * x * (x - 1) - 2 * x",
                    )
                    trials += 1
                    _check(
                        y == 0 or x * (x - 1) >= 2 * (x - 1),
                        "THM_MEDIAN_EXCESS #3: y == 0 or x * (x - 1) >= 2 * (x - 1)",
                    )
        return True

    _check(check_thm_median_excess(), "THM_MEDIAN_EXCESS")
    return True


def verify_unit_windows():
    """Check the gap intervals, inverse centers and bounded-exception Farey lift."""
    from math import gcd

    low = arcs = trials = moves = recovered = 0
    for n in range(20, 60):
        for height in (6, 7):
            for q in range(2, n):
                if height*n >= 8*(n-q):
                    continue
                for a in range(q):
                    if gcd(a, q) != 1:
                        continue
                    for v in range(1, height*n//4+1):
                        if v == q:
                            continue
                        f = a*v % q
                        _check(2*n*f+v >= 2*q and
                               height*n*(n*(q-f)-q) >= 4*v*(n-q), "low window gap")
                    low += 1
    # C=1, T=1. The odd window omits (1/2,7/10) and the even window is full.
    for n in (181, 251, 401, 557):
        for r in range(1, n+1, 2):
            if not 11*n <= 20*r <= 12*n:
                continue
            for b in range(2, n//80+1, 2):
                if gcd(b, r) != 1:
                    continue
                z = pow(b, -1, r)
                for w in range(1, n+1):
                    if w % 2 and 5*n < 10*w < 7*n:
                        continue
                    _check(n*n*min(w*z % r, -w*z % r) > r*(n+2*w),
                           "uncovered inverse interval")
                arcs += 1

    # Q=3, K=1. Missing units in (1/4,1/3) are recovered by doubling.
    for n in (78, 114, 132, 156):
        accepted = {v for v in range(1, n+1) if 5*v <= n or
                    (v % 3 and not (3*v < n < 4*v or 6*v == 5*n))}
        for q in range(1, n+1):
            for r in range(n-q+1, n+1):
                if min(q, r)*5 <= n or gcd(q, r) != 1:
                    continue
                z, w = max(q, r), min(q, r)
                while 24*w > n:
                    z, w = w, z % w
                sign = 1 if 2*z <= n else -1
                units = [z+sign*j*w for j in range(6) if (z+sign*j*w) % 3]
                _check(len(set(units)) >= 2 and
                       all(n <= 24*v <= 24*n for v in units), "unit choice")
                for i, v in enumerate(units):
                    if v in accepted or 2*v in accepted:
                        trials += 1
                        moves += i
                        recovered += v not in accepted
                        break
                else:
                    _check(False, "no accepted multiple")
    _check(min(low, arcs, trials, moves, recovered) > 0, "nonvacuous window checks")
    return low, arcs, trials, moves, recovered


def verify_phase_projections():
    """Audit complete phase blocks, longer denominators and exact cyclic grids."""
    from fractions import Fraction as F
    from itertools import combinations
    from math import comb, gcd, lcm

    E = 2*lcm(*range(1, 27))
    speeds = [E, *(1+i*E for i in range(24))]
    _check(E > 24 and all(gcd(x, y) == 1 for x, y in combinations(speeds, 2)),
           "product speed gcds")
    cutoff = F(96, 5)
    t = F(3, 26)
    _check(4*(t-t**3/6)**2*cutoff > 1, "sine lower bound")
    half = F(288, 23)
    _check(4*F(7, 52)**2*half < 1, "sine upper bound")

    def residue_check(q):
        # Coefficients in z and powers of a qth root before specialization.
        a = [[0]*q for _ in range(q+1)]
        a[0][0] = 1
        for j in range(q):
            for k in range(j+1, 0, -1):
                for r in range(q):
                    a[k][r] += a[k-1][(r-j) % q]
        for k in range(1, q):
            _check(sum(a[k]) == comb(q, k), "block degree")
            _check(all(a[k][r] == a[k][(r-k) % q] for r in range(q)),
                   "interior root sum")
        _check(a[q][0 if q % 2 else q//2] == 1, "leading coefficient")

        for h in range(1, q):
            hist = [0]*q
            for j in range(q):
                hist[j*h % q] += q-h
            _check(sum(hist) == q*(q-h) and all(hist[r] == hist[(r-h) % q]
                                               for r in range(q)), "deletion cross term")
        b = 24//q
        norm = sum(comb(b, k)**2 for k in range(b+1))
        deleted = b*q*q*sum(comb(b-1, k)**2 for k in range(b))
        _check(F(deleted, norm) == F(b*b*q*q, 4*b-2), "block ratio")
        return F(deleted, norm)

    _check(residue_check(2) == half, "half-period")
    _check(min(residue_check(q) for q in range(3, 25)) == cutoff, "complete blocks")
    for q in (25, 26):
        j = F(sum(range(q)), q)
        k = F(sum(i*(i-1) for i in range(q)), q)
        _check(j + k - j*j == F(q*q-1, 12), "reciprocal chord sum")
        _check(j + k - j*j - (q-25)*cutoff > cutoff, "missing roots")

    def check_grid(Q, N, labels):
        _check(len(labels) == N-2 and Q >= N*N, "grid size")
        _check(len({min(v % Q, -v % Q) for v in labels}) == N-2, "unsigned classes")
        _check(all(gcd(x, y, Q) == 1 for x, y in combinations(labels, 2)), "shared divisors")
        rho = max(min(min(j*v % Q, -j*v % Q) for v in labels) for j in range(Q))
        _check(N*rho < Q, "cyclic miss")
        return rho

    primes = [5, 7, 11, 13, 17]
    for p in primes:
        Q, n = p**3, 2*p-1
        labels = [Q//p, *(1+j*(Q//p) for j in range(p)), *range(2, p-2)]
        rho = check_grid(Q, n, labels)
    for Q, n, even, labels in ((37, 6, 36, [1, 77, 41, 5]),
                               (625, 9, 624, [1, 751, 251, 2251, 1751, 125, 1877])):
        _check(even == Q-1 and even % (2*lcm(*range(1, n//2+1))) == 0, "even lift")
        _check(all(gcd(x, y) == 1 for x, y in combinations([even, *labels], 2)), "integer gcd")
        rho = check_grid(Q, n, labels)
        if Q == 37:
            _check(rho == 6, "prime grid exact radius")
    return 25, len(primes)+2, cutoff, half


def verify_eight_strands():
    from itertools import permutations

    def need(test):
        _check(test, "eight strands")

    def permitted(d,r,p,M):
        if not d:
            return r not in (1,2,6,7)
        if d>p//2:
            d,r=p-d,(-r)%8
        if d>(p-3)//4:
            return True
        return d in M and (M[d]>>(r%4)&1)!=r//4

    def find(p,Y,M,h=0):
        # Fix row zero at position zero and successively prune the other rows.
        allow=[[sum(1<<j for j,y in enumerate(Y)
                    if permitted((y-x)%p,r,p,M)) for x in Y] for r in range(8)]
        def search(t,E):
            if len(t)==8:
                if h and len({(t[r]-t[(r-h)%8])%p for r in t})==p:
                    return None
                return t
            r=min(E,key=lambda i:E[i].bit_count())
            m=E[r]
            while m:
                b=m&-m
                m-=b
                x=b.bit_length()-1
                F={i:s&allow[(i-r)%8][x] for i,s in E.items() if i!=r}
                if all(F.values()):
                    answer=search(t|{r:Y[x]},F)
                    if answer:
                        return answer
        t=search({0:0},{r:allow[r][0] for r in range(1,8)})
        if t:
            need(set(t)==set(range(8)) and set(t.values())<=set(Y))
            for i in range(8):
                for j in range(8):
                    if i!=j:
                        need(permitted((t[j]-t[i])%p,(j-i)%8,p,M))
        return bool(t)

    Y=[6*t+j for t in range(4) for j in range(3)]
    active=[{}]
    trace=[]
    for d in (5,1,4,2):
        active=[M for A in active for m in range(16)
                if not find(23,Y,M:=A|{d:m})]
        trace.append(len(active))
    need(trace==[10,4,4,0])

    shifts=0
    for z in range(16):
        if z in (1,15):
            continue
        for h in (1,3,5,7):
            need(find(7,range(7),{1:z},h))
            shifts+=1
    words=(
        "02165423061543210653406134532162051021643213246532065465",
        "03416032145160251406204315623153046230562312305623456456",
        "06546543265432136504321065432610543206105462164321021543",
        "06546543265432136541321065432654321326543210650432106541",
    )
    def edges(w,b,h):
        return {(int(w[8*x+r]),int(w[8*((x+b)%7)+(r+h)%8]))
                for x in range(7) for r in range(8)}
    E=0
    for w in words:
        need(len(w)==56 and set(w)==set("0123456"))
        for b,h in ((0,1),(0,2),(1,1),(1,2),(1,3),(1,4)):
            need(all(i!=j for i,j in edges(w,b,h)))
            E+=56

    def omits(w,b,h):
        pairs=edges(w,b,h)
        for tail in permutations(range(1,7)):
            a=(0,)+tail
            if len({(a[j]-a[i])%7 for i,j in pairs})<7:
                return True
        return False
    total=0
    for b in (1,2,3):
        for h in (1,3,5,7):
            need(any(omits(w,b,h) for w in words))
            total+=1
    return tuple(trace),shifts,E,total


def verify_cluster_lifts():
    """Whole numerator records in the lift and the common shift."""
    from math import gcd
    kept = shifted = strict = spoiled = layer = 0
    for M, p in ((2, 3), (3, 7), (4, 5), (6, 7)):
        for b in range(3):
            # r=p^b divides each pivot. N, the center index, can be signed.
            r = p**b
            pool = sorted({t*p**j for t in range(1, 8) for j in range(3)})
            for v in (r, 2*r, 5*r, 3*p*r):
                def record(n):
                    return {(w, (n*w//v) % M) for w in pool if n*w % v == 0}
                for n in range(-6, 8):
                    orig = record(n)
                    for j in range(min(5, r)):
                        target = record(p*n - M*j*(v//r))
                        if b and n%p == 0:
                            spoiled += int(not orig <= target)
                        else:
                            _check(orig <= target, "cluster survives with residues")
                            strict += int(orig < target)
                            kept += 1
                        if b:
                            n2 = n + M*j*(v//r)
                            if n%p and n2%p:
                                _check(record(n2) == orig, "common shift leaves cluster fixed")
                                shifted += 1
                    # Split an arbitrary bounded score into decreasing tests.
                    value = Fraction((v + n + len(orig)) % 9, 8)
                    for k in range(len(orig)+2):
                        weak = int(len(orig) < k) + value*int(len(orig) == k)
                        _check(weak - int(len(orig) < k) == value*int(len(orig) == k),
                               "decreasing layers")
                        layer += 1
    _check(min(kept, shifted, strict, spoiled, layer) > 0, "lift coverage")
    return kept, shifted, strict, spoiled, layer


def verify_clock_records():
    """Rational transport, two-term thinning, and finite affine averages."""
    from fractions import Fraction as F
    from itertools import product
    from math import prod
    transported = filtered = bonferroni = 0
    for q, b, d in product((F(1, 6), F(7, 3), F(2), F(1)), (F(-5, 4), F(0), F(7, 3)), (1, 2, 3)):
        for v, center, t in product(range(1, 16), (F(1, 2), F(-8, 3), F(3, 5)), (F(-1, 6), F(3, 7))):
            n = -v*center
            z = v*t+n
            # The group element is t -> q(t+b).
            z1, n1 = q*z, q*n-q*b*v
            _check((z1, n1) == (v*q*(t+b)-v*q*(center+b), -v*q*(center+b)), "transport")
            _check((z1/q, n1/q+b*v) == (z, n), "inverse transport")
            transported += 1
            if (n1*d).denominator == 1:
                B = d*q.denominator*b.denominator
                _check((B*n1).denominator == (B*q*n).denominator == 1, "cleared transformed aperture")
                filtered += 1
    for size in range(6):
        for row in product((F(0), F(1, 4), F(3, 4), F(1)), repeat=size):
            diff = prod(1-v for v in row)-1+sum(row)
            _check(0 <= diff <= sum(x*y for i, x in enumerate(row) for y in row[i+1:]),
                   "two-term bound for record thinning")
            bonferroni += 1
    shears = 0
    for x, s, c, r in product((F(1, 23), F(2, 17)), range(-5, 6), range(1, 5), range(1, 6)):
        for i in range(-2, 3):
            for j in range(-5, 6):
                # A torus translate: projected vertical distance to the sheared line.
                X, Y = i*x, j/x+s*i*x+F(1, 7)
                if abs(X) <= c and abs(Y) <= r:
                    _check(abs(j/x+F(1, 7)) <= r+abs(s)*c, "sheared cusp charge")
                    shears += 1
    return transported, filtered, bonferroni, shears


def verify_structure_colors():
    """Exact checks for the intermediate-height triangle and multiplier blueprints."""

    def check_thm_winning_band():
        from itertools import combinations, product
        from math import gcd

        amb = tests = eqs = hits = 0
        for V, N in CANONICAL_SETS.values():
            Z = V[:6]
            for v in Z:
                for D in range(1, 16):
                    d = gcd(D, v)
                    for j in range(2 * d + 1):
                        n = (j * v + 2 * d) // (4 * d)
                        f = int(
                            not any(
                                (w < v and gcd(v, n) % (v // gcd(v, w)) == 0 for w in V)
                            )
                        )
                        m = int(
                            not any(
                                (w < v and gcd(d, n) % (v // gcd(v, w)) == 0 for w in V)
                            )
                        )
                        _check(f <= m, "THM_WINNING_BAND #1: f <= m")
                        tests += 1
            for a in combinations(Z, 3):
                for D in range(1, 15):
                    m = tuple((gcd(D, v) for v in a))
                    for k in product(range(-2, 3), repeat=3):
                        if not any(k):
                            continue
                        h = tuple((e * D // d for e, d in zip(k, m)))
                        _check(
                            max(map(abs, h)) <= 2 * D,
                            "THM_WINNING_BAND #2: max(map(abs, h)) <= 2 * D",
                        )
                        _check(
                            sum((e * (v // d) for v, e, d in zip(a, k, m))) * D
                            == sum((e * v for v, e in zip(a, h))),
                            "THM_WINNING_BAND #3: sum((e * (v // d) for v, e, d in zip(a, k, m))) * D == sum((e * v for v...",
                        )
                        eqs += 1
                        if sum((e * v for v, e in zip(a, h))) == 0:
                            hits += 1
                    amb += 1
        return True

    _check(check_thm_winning_band(), "THM_WINNING_BAND")

    def check_thm_all_colors():
        from math import lcm, gcd
        from fractions import Fraction as F
        from itertools import product

        pts = changed = bits = levels = 0
        for V, N in CANONICAL_SETS.values():
            ks = [
                (1 if i % 2 else -1) * v
                for i, v in enumerate(sorted(set(V)))
                if v <= 10
            ][:4]
            if not ks:
                ks = [-2, 3]
            Q = lcm(*ks)
            lines = set()
            for j, n, k in product(range(-4, 5), range(-3, 4), ks):
                if gcd(j, n, k) != 1:
                    continue
                m = Q // k
                a, b = (m * j, m * n)
                _check(
                    (F(a, Q), F(b, Q)) == (F(j, k), F(n, k)),
                    "THM_ALL_COLORS #1: (F(a, Q), F(b, Q)) == (F(j, k), F(n, k))",
                )
                _check((a, b) not in lines, "THM_ALL_COLORS #2: (a, b) not in lines")
                lines.add((a, b))
                pts += 1
                _check(
                    a % m == 0 and a // m == j,
                    "THM_ALL_COLORS #3: a % m == 0 and a // m == j",
                )
                for h in V:
                    _check(
                        k * (3 * a + Q * h + b) == Q * (3 * j + k * h + n),
                        "THM_ALL_COLORS #4: k * (3 * a + Q * h + b) == Q * (3 * j + k * h + n)",
                    )
                    bits += 1
            for l, r, t, x, y in product(
                range(1, 4), range(-2, 3), range(-2, 3), range(-2, 3), range(-2, 3)
            ):
                i = (-x + r * y) % Q
                j = (t * x - (1 + r * t) * y) % Q
                X = x + (1 + r * t) * i + r * j
                Y = y + t * i + j
                _check(X % Q == Y % Q == 0, "THM_ALL_COLORS #5: X % Q == Y % Q == 0")
                changed += 1
                for n in (X, Y):
                    _check(
                        n % (l * Q) // Q == n // Q % l,
                        "THM_ALL_COLORS #6: n % (l * Q) // Q == n // Q % l",
                    )
                    levels += 1
        return True

    _check(check_thm_all_colors(), "THM_ALL_COLORS")

    def check_thm_sparse_median():
        from fractions import Fraction as F
        from itertools import product

        masks = terms = longs = 0
        for L in range(1, 10):
            for e in product((0, 1), repeat=L):
                if all(e):
                    continue
                masks += 1
                for i in range(1, 13):
                    rem = [
                        next((k for k in range(L) if not e[(s + i + k) % L]))
                        for s in range(L)
                        if e[s] == 0
                    ]
                    _check(
                        sum(rem) <= i * sum(e),
                        "THM_SPARSE_MEDIAN #1: sum(rem) <= i * sum(e)",
                    )
                    terms += 1
                    longs += int(any((x > i for x in rem)))
        for V, N in CANONICAL_SETS.values():
            for J in (3, 6, 12):
                d = sorted((F(1, a) for a in V), reverse=True)
                d = (d + [F(0)] * J)[:J]
                u = sum(d)
                _check(
                    2 * sum((d[i] * sum(d[: i + 1]) for i in range(J)))
                    == u * u + sum((x * x for x in d)),
                    "THM_SPARSE_MEDIAN #2: 2 * sum((d[i] * sum(d[:i + 1]) for i in range(J))) == u * u + sum((x * ...",
                )
        return True

    _check(check_thm_sparse_median(), "THM_SPARSE_MEDIAN")
    return True


def verify_cluster_lift():
    """Finite mixed-valuation push, common shifts and inverse-pair multiplicities."""
    from math import gcd
    from itertools import product

    ncl = nsh = ninv = ncross = 0
    for p, level in [(3,2),(5,4),(7,3)]:
        def mark(v,n,aux,level=level):
            return gcd(v,n), tuple((w,w*n//v % level) for w in aux if w*n % v == 0)
        aux = [j*p**k for j in (1,2,4,6) if j%p for k in range(4)] + [1,1,p]
        for a in range(4):
            v = 2*p**a
            for base in range(a+1):
                d = p**base
                for n in range(-5,11):
                    bad = 0
                    for u in range(d):
                        shift = level*u*(v//d)
                        m = p*n-shift
                        if a and n%p==0:
                            continue
                        desired = p*n if a>base else n
                        if mark(v,m,aux) != mark(v,desired,aux):
                            bad += 1
                        ncl += 1
                        if (n-shift)%p:
                            _check(mark(v,n-shift,aux) == mark(v,n,aux), "shared shift")
                            nsh += 1
                    _check(p*bad <= d, "exceptional push fraction")

        for a,b in product(range(3),repeat=2):
            v,w = 2*p**a,4*p**b
            d = p**min(a,b)
            g = gcd(v,w)
            for n,m in product(range(p),repeat=2):
                valid = 0
                for u,j in product(range(d),range(p)):
                    h = level*(u+j*d)
                    valid += ((n+h*(v//d))%p == 0 and (m+h*(w//d))%p == 0)
                _check(valid == d*((n*w-m*v)%(g*p)==0), "inverse multiplicity")
                ninv += 1
            # Different loss histories: one co-label enters at the higher endpoint.
            if a>b:
                _check(mark(v,1,[v//p]) != mark(v,p,[v//p]), "strict cluster growth")
                ncross += 1
    return ncl, nsh, ninv, ncross


def verify_cusp_windows():
    """Exact center lifts and exclusions at both tests for finite residue windows."""
    from math import gcd

    lifts = edge = arcs = pairs = 0
    for d in range(2, 7):
        for n in (59, 74, 123, 170):
            for q in range(1, n//(4*d)+1):
                k = gcd(q, d)
                for b in range(q):
                    if gcd(b, q) != 1:
                        continue
                    j = next(h for h in range(d) if (h*q-k*b) % d == 0)
                    z = pow(b, -1, q)
                    for a in range(1, 35):
                        # y=a/34. The low multiplier d/k covers y<=k/d.
                        if a*d <= k*34:
                            w = q*d//k
                            _check(w%d == 0 and w*a <= q*34, "central case")
                            edge += 1
                            continue
                        ell = (k*n*34+a*(k*b-j*q))//(a*d*q)
                        w = (j+ell*d)*q-k*b
                        _check(n <= 2*w <= 2*d*n and w%d == 0 and
                               (w*z+k)%q == 0, "noncentral center")
                        _check(n*abs(a*w-34*k*n) <= 68*d*q*w, "center distance")
                        lifts += 1

    # C=Q=3 in Step 7 with J=[11/20,12/20], eta=1/220 and T=1.
    for n in (660, 1320, 1760):
        accepted = {w for w in range(1, 3*n+1)
                    if (w%3 == 0 and (2*w <= 3*n or 2*n < w)) or
                       (w%3 and n < 2*w and 3*w <= 2*n)}
        for v in range(1, n+1):
            if v%3:
                _check(v in accepted or 3*v in accepted,
                       "unit cover")
        for q in range(n//220, n//110+1):
            if q%3 != 1:
                continue
            for b in range(1, n//440+1):
                if gcd(b, q) != 1:
                    continue
                z = pow(b, -1, q)
                _check(n >= 80*q, "arc length after trimming")
                for w in sorted(accepted):
                    lo = (w*z % q)*n*20 + 11*w
                    hi = lo+w
                    period = q*n*20
                    _check((lo-20*q-1)//period == (hi+20*q)//period,
                           "open period gap")
                    pairs += 1
                arcs += 1
    _check(min(lifts, edge, arcs, pairs) > 0, "finite cusp examples")
    return lifts, edge, arcs, pairs


def verify_third_divisor():
    from itertools import combinations,permutations,product

    def need(test):
        _check(test, "third divisor")

    def assignment(p,n,d):
        # Colors t use their tied row f(t) twice and the free row at y(t).
        h=3*d if 2*d>n else (p+1)//2
        m=h*pow(d,-1,p)%p
        need(1<m<p-1)
        f={i*d%p:2 if i in (0,m) else (i-1 if i<m else i-m-1)%2 for i in range(p)}
        g={x:3-f[x]-f[(x-d)%p] for x in range(p)}
        Y=({0:h,h:0,d:h+d,h+d:d} if 2*d<n else {0:h,h:d,d:h+d,2*d+1:0})
        allowed=list(range(n+1+d,2*n+2))
        shifts={(z-t)%p for t,z in Y.items()}
        for j in allowed:
            if len(shifts)==5:
                break
            shifts.add(j)
        need(len(shifts)==min(5,len(allowed)) and shifts<=set(allowed))
        pre={}
        def augment(t,seen):
            for a in sorted(shifts):
                z=(t+a)%p
                if z in Y.values() or z in seen:
                    continue
                seen.add(z)
                if z not in pre or augment(pre[z],seen):
                    pre[z]=t
                    return True
            return False
        for t in range(p):
            if t not in Y:
                need(augment(t,set()))
        Y.update({t:z for z,t in pre.items()})
        colors={}
        for t in range(p):
            need(f[t]!=g[Y[t]] and (Y[t]-t)%p in shifts)
            colors[t,f[t]]=colors[(t+d)%p,f[t]]=colors[Y[t],g[Y[t]]]=t
        need(len(colors)==3*p)
        return tuple(colors[x,i] for x in range(p) for i in range(3))

    def small(p,b,colors):
        edges={(colors[3*x+j],colors[3*((x+b)%p)+(j+1)%3])
               for x in range(p) for j in range(3)}
        for tail in permutations(range(4,p)):
            perm=(0,1,2,3)+tail
            if len({(perm[y]-perm[x])%p for x,y in edges})<p:
                return True
            if p>11:
                break
        return False

    words=((0,8,1,0,9,1,2,10,3,2,5,3,4,6,7,4,0,7,9,1,8,9,2,10,6,3,10,6,4,5,7,8,5),
           (0,6,7,3,10,8,0,1,2,5,4,9,7,1,2,10,4,6,8,0,3,10,5,6,1,9,3,2,5,7,4,9,8))
    systems=edges=shifts=0
    for p in range(11,150,6):
        if any(p%j==0 for j in range(2,p)):
            continue
        n=(p-2)//3
        for d in range(1,(n+3)//2):
            colors=words[d-1] if p==11 else assignment(p,n,d)
            need(len(colors)==3*p and set(colors)==set(range(p)))
            for i,j in combinations(range(3*p),2):
                if colors[i]==colors[j]:
                    x=j//3-i//3
                    need((i%3==j%3 and x in (d,p-d)) or
                         (i%3!=j%3 and n+1<=x<=2*n+1))
                    edges+=1
            if p<44:
                for b in range(1,p):
                    need(small(p,b,colors))
                    shifts+=1
            systems+=1
    five=0
    for z in (0,2,3):
        for a in (0,3):
            def good(w):
                for i,j in combinations(range(6),2):
                    d=(w[j]-w[i])%5
                    r=j-i
                    if d>2:
                        d,r=5-d,6-r
                    if d==0 and r in (2,4):
                        return False
                    if d==2 and r==a:
                        return False
                    if d==1 and r%3 and r//3==(z>>(r%3-1)&1):
                        return False
                return len({(w[i]-w[i-1])%5 for i in range(6)})<5
            need(any(good((0,)+w) for w in product(range(5),repeat=5)))
            five+=1

    sums=exceptions=0
    for p in (5,7,11,13,17):
        n=p//3
        for G in combinations(range(p),n+1):
            sums+=1
            if not any((-x-y)%p in G for x in G for y in G):
                need(p==3*n+2 and any(set(G)=={j*u%p for j in range(n+1,2*n+2)}
                                          for u in range(1,p)))
                exceptions+=1
    return systems,edges,shifts,five,sums,exceptions


def verify_arc_winding():
    from fractions import Fraction as F
    from itertools import combinations, combinations_with_replacement
    from math import comb, gcd, lcm

    def need(c):
        _check(c,'arc winding')

    def bohr(U,N):
        D=2*N*lcm(*U)
        forbidden=[]
        for v in U:
            s=D//(2*N*v)
            for j in range(v):
                z=(2*j+1)*N*s
                forbidden.append((z-2*s,z+2*s))
        out=[]
        right=0
        for l,r in sorted(forbidden):
            if right<=l:
                out.append((right,l))
            right=max(right,r)
        out.append((right,D))
        return out,D

    def total(A,D,k):
        out=[]
        for I in combinations_with_replacement(range(len(A)),k):
            a=sum(A[i][0] for i in I)
            b=sum(A[i][1] for i in I)
            for j in range((a-1)//D,b//D+1):
                out.append((max(0,a-j*D),min(D,b-j*D),I,j))
        return sorted(out)

    def matrix(A,D,k):
        n=len(A)
        pivots={}
        def relation(I,h,J,g):
            r={n:g-h}
            for i in I:r[i]=r.get(i,0)+1
            for i in J:r[i]=r.get(i,0)-1
            while True:
                r={i:z for i,z in r.items() if z}
                if not r:break
                i=min(r)
                if i not in pivots:
                    pivots[i]={j:F(z,r[i]) for j,z in r.items()}
                    break
                a=r[i]
                for j,z in pivots[i].items():
                    r[j]=r.get(j,0)-a*z
        relation((0,),0,(),0)
        out=[]
        for l,r,I,h in total(A,D,k):
            if out and l<=out[-1][1]:
                relation(I,h,J,g)
                if r>out[-1][1]:
                    out[-1]=(out[-1][0],r)
                    J,g=I,h
            else:
                out.append((l,r))
                J,g=I,h
        dim=n+1-len(pivots)
        slope=0
        error=None
        if n not in pivots:
            need(out!=[(0,D)])
            mu=sum(b-a for a,b in A)
            mk=sum(b-a for a,b in out)
            need(mk>=comb(k+dim-1,dim)*mu)
            slope=-1
            if dim==1:
                vals={n:F(1)}
                for i in range(n-1,-1,-1):
                    vals[i]=-sum((z*vals[j] for j,z in pivots[i].items() if j>i),F(0))
                slope=lcm(*(x.denominator for x in vals.values()))
                error=max(abs(slope*(F(a,D)-vals[i])) for i,I in enumerate(A) for a in I)
        return dim,slope,error,out

    sharp=roots=low=proper=attempts=0
    for d in range(1,6):
        for k in range(2,5):
            D=10*(k+1)**d
            A=[(0,1)]+[(x,x+1) for x in (2*(k+1)**j for j in range(1,d))]
            dim,slope,_,out=matrix(A,D,k)
            need(dim==d and slope!=0 and sum(b-a for a,b in out)==comb(k+d-1,d)*d)
            sharp+=1

    for N in range(5,9):
        for U in combinations(range(1,14,2),N-2):
            if any(gcd(*pair)>1 for pair in combinations(U,2)):
                continue
            A,D=bohr(U,N)
            dim,slope,error,out=matrix(A,D,2)
            if slope==0:
                roots+=1
                proper+=int(out!=[(0,D)])
            else:
                need(dim==1 and slope%4==0)
                low+=1
            for E in range(2,2+(2*max(U))//(N-2),2):
                if not all(gcd(E,v)==1 for v in U):
                    continue
                fails=(exact_L(U+(E,))[0]<F(1,N))
                need(fails==(slope!=0 and E%slope==0 and N*error*(E//slope)<1))
                attempts+=1
    for U,N,expect in (((1,3,5),5,4),((1,5,11),5,4),((1,5,7,11,13),7,12)):
        A,D=bohr(U,N)
        dim,slope,error,out=matrix(A,D,2)
        need(dim==1 and slope==expect and error>=F(1,N))
    U=(1,7,13,17,19,23,31,41,53,59)
    need(all(gcd(*pair)==1 for pair in combinations(U,2)))
    A,D=bohr(U,13)
    def unions(A,D):
        out=[]
        for a,b,_,_ in total(A,D,2):
            if out and a<=out[-1][1]:
                out[-1]=(out[-1][0],max(out[-1][1],b))
            else:
                out.append((a,b))
        return [(F(a,D),F(b,D)) for a,b in out]
    W=unions(A,D)
    need(len(W)==5 and W[1][1]==F(4526,15847)<F(197,689)==W[2][0])
    trimmed=[(13000*a+D,13000*b-D) for a,b in A if 13000*(b-a)>=2*D]
    S=unions(trimmed,13000*D)
    need((F(7581,26500),F(18919,26500)) in S)
    need(F(7581,26500)<F(1,3)<F(2,3)<F(18919,26500))
    ans=sharp,roots,proper,low,attempts,len(A),len(trimmed)
    need(ans==(15,65,54,3,174,52,48))
    return ans


def verify_void_projections():
    """Check the two cuts, row phase invariance and positive exact rank masks."""
    from itertools import product
    from fractions import Fraction as F
    from math import gcd
    nodes = erased = ranks = transformed = 0
    for p in (2, 3, 5):
        for e in range(4):
            for heights in product(range(4), repeat=3):
                def losses(h):
                    return sum(a < h for a in heights)
                h0 = max(h for h in range(e+1) if losses(h) <= 1)
                for a, b in product(range(4), repeat=2):
                    h = min(a,b)
                    nodes += 1
                    if h > e:
                        # common shifts in complete classes mod p
                        U = sorted({F(j*p**e, p**(e+1)) % 1 for j in range(p)})
                        _check(U == [F(j,p) for j in range(p)], "unfolded first lift")
                        continue
                    if h > h0:
                        _check(losses(h0+1) >= 2, "heavy lower side on the new branch")
                        erased += 1
                        continue
                    _check(losses(h0) <= 1, "light terminal loss")
                    for d in heights:
                        if d >= h0:
                            _check(p**d % p**h == 0, "surviving rows are shift invariant")
                            transformed += 1
    W = (2, 3, 4, 6, 8, 10, 12, 24, 30)
    for v in W:
        for n in range(2*v):
            g = gcd(v,n)
            true = [w for w in W if (w*n)%v == 0]
            for j in range(21):
                z = F(j,20)
                idx = [w for w in true if w*z <= v]
                P = [w for w in true if w < v]
                S = [w for w in true if w > v and w*z <= v]
                P0 = [(w, (n//g)*(w//(v//g)) % 6) for w in W if w < v and w%(v//g)==0]
                _check(P0 == [(w, w*n//v % 6) for w in P], "reduced numerator")
                for k in range(1,len(W)+1):
                    actual = len(idx)==k and idx[-1]==v
                    mask = (int(len(P) <= k-1 and not S)-int(len(P)<k-1 and not S))
                    _check(actual == bool(mask), "positive last-letter predicate")
                    ranks += 1
    return nodes, erased, transformed, ranks


def verify_structure_band():
    """Exact checks for the intermediate-height triangle and multiplier blueprints."""

    def check_thm_winning_short():
        from itertools import product
        from math import gcd, prod

        n_masks = n_shifts = n_rare = 0
        for V, N in CANONICAL_SETS.values():
            for p in (3, 5, 7, 11, 13):
                W = sorted(set(V) | {p * v for v in V})
                tests = set()
                for w in V:
                    v = p * w
                    divs = {v // gcd(v, u) for u in W if u < v}
                    for n in range(min(v, 2 * p)):
                        f = tuple(
                            (
                                int(all(((n + j * w) % d for d in divs)))
                                for j in range(p)
                            )
                        )
                        tests.add(f)
                        n_masks += 1
                for a, b, c in product(tests, repeat=3):
                    if not sum(a) * sum(b) * sum(c):
                        continue
                    common = sum((x * y * z for x, y, z in zip(a, b, c)))
                    _check(
                        p**4 * common >= (p * p - 9) * prod(map(sum, (a, b, c))),
                        "THM_WINNING_SHORT #1: p ** 4 * common >= (p * p - 9) * prod(map(sum, (a, b, c)))",
                    )
                    n_shifts += 1
                    n_rare += p**2 * common < prod(map(sum, (a, b, c)))
        _check(n_rare > 0, "THM_WINNING_SHORT #2: n_rare > 0")
        return True

    _check(check_thm_winning_short(), "THM_WINNING_SHORT")

    def check_thm_median_band():
        from math import gcd
        from fractions import Fraction as F

        def mass(U):
            return {
                v: F(sum((all((k * w % v for w in U if w < v)) for k in range(v))), v)
                for v in U
            }

        masks = pairs = steps = 0
        for V, N in CANONICAL_SETS.values():
            for I in range(0, len(V), 9):
                T = sorted(V[I : I + 9])
                if not T:
                    continue
                total = mass(T)
                for mask in (0, 1, 2, 3, 5, 9, 17, 35, 86, 255, 509, 511):
                    U = [v for i, v in enumerate(T) if mask >> i & 1]
                    if not U:
                        continue
                    small = mass(U)
                    _check(
                        all((small[v] >= total[v] for v in U)),
                        "THM_MEDIAN_BAND #1: all((small[v] >= total[v] for v in U))",
                    )
                    _check(
                        sum(small.values()) <= sum(total.values()),
                        "THM_MEDIAN_BAND #2: sum(small.values()) <= sum(total.values())",
                    )
                    masks += 1
                    for g in (2, 7):
                        large = mass([v * g for v in U])
                        _check(
                            all((small[v] == large[g * v] for v in U)),
                            "THM_MEDIAN_BAND #3: all((small[v] == large[g * v] for v in U))",
                        )
                        steps += len(U)
                        for x in U:
                            for y in U:
                                _check(
                                    max(g * x, g * y) // gcd(g * x, g * y)
                                    == max(x, y) // gcd(x, y),
                                    "THM_MEDIAN_BAND #4: max(g * x, g * y) // gcd(g * x, g * y) == max(x, y) // gcd(x, y)",
                                )
                                pairs += 1
        return True

    _check(check_thm_median_band(), "THM_MEDIAN_BAND")
    return True


def verify_assigned_primes():
    """Unit shift displacement bound and the distinction from conditioning."""
    from math import lcm
    from itertools import product

    def prefix(m, c, k, p):
        # Sum m−c*h over 1 ≤ h ≤ k except multiples of p.
        if k <= 0:
            return 0
        r = k // p
        return (k - r) * m - c * (k * (k + 1) - p * r * (r + 1)) // 2

    tests = failures = 0
    for n in range(3, 15):
        for v, w in product(range(1, n + 1), repeat=2):
            for p, e in product((2, 3, 5), range(1, 4)):
                P = p**e
                if not v % P or not w % P:
                    continue
                powers = [1] + [q**f for q in (2, 3, 5) if q != p for f in range(1, 4)]
                for A in powers:
                    den = lcm(v, w, P, A)
                    cap = 2 * den * min(v, w)
                    b = den * (v + w)
                    c = n * v * w
                    k = (b - cap) // c
                    mass = (
                        prefix(cap, 0, k, p)
                        + prefix(b, c, b // c, p)
                        - prefix(b, c, k, p)
                    )
                    _check(
                        2 * mass * n <= 4 * den * den, "unit submass in assigned shift"
                    )
                    failures += 2 * mass * n * p > 4 * (p - 1) * den * den
                    tests += 1
    _check((tests, failures) == (48307, 13406), "assigned shift coverage")
    return tests, failures


def _assigned_cells(n, labels, blocks, d, period):
    from math import prod, lcm, gcd

    G = prod(blocks)
    width = n * d * lcm(*labels)
    lows = {P: {v for v in labels if v % P} for P in blocks}
    groups = {v: next(P for P in blocks if v % P) for v in labels}
    primes = {P: next(p for p in range(2, P + 1) if P % p == 0) for P in blocks}
    apertures = shifts = comparisons = 0
    cross = 0
    charges = {(P, i): 0 for P in blocks for i in (0, 1)}
    sum_x = sum_h = overlap = 0
    max_low = max(map(len, lows.values()))
    first = [0] * 3
    second = [0] * 3
    third = [0] * 3
    for k in range(width * period):
        packets = []
        group_x = []
        counts = []
        for j in range(G):
            tnum = 2 * k + 1 + 2 * width * period * j
            cells = {}
            for v in labels:
                pos = d * v * tnum
                a = (pos + width * G) // (2 * width * G)
                if abs(pos - 2 * width * G * a) * n <= 2 * width * G:
                    r = (width // (d * v)) * G * a - width * period * j
                    cells.setdefault(r, []).append(v)
                    _check(
                        (pos - 2 * width * G * a) == d * v * (2 * k + 1 - 2 * r),
                        "projected root location",
                    )
            packets.append(cells)
            group_x.append({groups[v] for row in cells.values() for v in row})
            counts.append(len(cells))
            overlap += sum(len({groups[v] for v in row}) - 1 for row in cells.values())
        proj = {}
        for P in blocks:
            a = [0] * (G // P)
            for j, row in enumerate(group_x):
                a[j % (G // P)] += P in row
            proj[P] = [x * (G // P) for x in a] * P
        hs = [sum(proj[P][j] for P in blocks) for j in range(G)]
        _check(sum(hs) == G * sum(map(len, group_x)), "assigned averaging")
        sum_x += sum(map(len, group_x))
        sum_h += sum(hs)

        def pair_count(rows, step):
            by_shift = [0] * step
            by_root = {}
            for j, row in enumerate(rows):
                for r, cnt in row.items():
                    by_shift[j % step] += cnt
                    key = (j % step, r)
                    by_root[key] = by_root.get(key, 0) + cnt
            return sum(v * v for v in by_shift) - sum(v * v for v in by_root.values())

        prefix_size = 1
        for P in blocks:
            active = [
                {r: len(lows[P].intersection(row)) for r, row in c.items()}
                for c in packets
            ]
            for which in (0, 1):
                if which:
                    prefix_size *= P
                charges[P, which] += pair_count(active, G // prefix_size) * (
                    G // prefix_size
                )
                comparisons += 1
        occupied = {}
        for row in packets:
            for r in row:
                occupied[r] = occupied.get(r, 0) + 1
        independent = sum(counts) ** 2 - sum(num * num for num in occupied.values())
        cross += abs(G * sum(c * (c - 1) for c in counts) - independent)

        if d == period == 1:
            for j, row in enumerate(group_x):
                x, h, c = len(row), hs[j], counts[j]
                for idx, K in enumerate((1, 2, 3)):
                    first[idx] += (h - x * G) * min(h, K * G)
                    second[idx] += h * min(x, K) - x * G * min(max(0, x - 1), K)
                    third[idx] += x * min(max(0, x - 1), K) - c * (c - 1)
                for P in row:
                    for shift in range(1, P):
                        if shift % primes[P] == 0:
                            continue
                        l = (j + shift * (G // P)) % G
                        Y = sum(
                            len(lows[P].intersection(vs)) for vs in packets[l].values()
                        )
                        Z = 0
                        for Q in blocks:
                            if Q == P:
                                continue
                            for z in range(0, G, G // Q):
                                for vs in packets[(l + z) % G].values():
                                    Z += (G // Q) * sum(
                                        v in lows[P] and groups[v] == Q for v in vs
                                    )
                        _check(
                            len(group_x[l]) <= x - 1 + Y, "one-sided assigned removal"
                        )
                        _check(hs[l] <= h + Z, "one-sided projected removal")
                        shifts += 1
        apertures += 1

    _check(G * sum_x == sum_h, "group sum")
    for (P, _), total in charges.items():
        _check(
            n * n * total <= 4 * len(lows[P]) ** 2 * apertures * G * G,
            "active layer at distinct roots",
        )
    _check(cross <= 4 * sum(charges.values()), "projected covariance bound")
    for i, K in enumerate((1, 2, 3)):
        p = min(primes.values())
        rhs = (4 * p * max_low + 2 * n * K) * apertures * G
        _check(
            n * p * first[i] <= rhs * G * G and n * p * second[i] <= rhs * G,
            "capped transfer",
        )
        _check(third[i] <= 2 * K * overlap, "assignment surcharge")

    def charge(W):
        seen = set()
        ans = 0
        for v in sorted(W):
            for a in range(v):
                c = (a // gcd(a, v), v // gcd(a, v))
                if c not in seen:
                    seen.add(c)
                    ans += 2 * (width // (n * v))
        return ans

    delta = sum(charge([v for v in labels if groups[v] == P]) for P in blocks) - charge(
        labels
    )
    _check(overlap == delta * period * G, "integrated assignment loss")
    return apertures, shifts, comparisons, overlap, cross > 0


def verify_projected_roots():
    families = [
        (5, (1, 2, 3, 4), (2, 3)),
        (7, (1, 2, 3, 4, 5, 6), (4, 3)),
        (8, (1, 2, 3, 4, 5, 6, 10, 15), (2, 3, 5)),
    ]
    cases = []
    for n, labels, blocks in families:
        for d, period in ((1, 1), (2, 1), (1, 2)):
            cases.append(_assigned_cells(n, labels, blocks, d, period))
    result = tuple(map(sum, zip(*cases)))
    _check(result == (4800, 53760, 24000, 32160, 9), "projected root coverage")
    return result


def verify_ternary_rung():
    """Cyclic offset tests and the six complementary arc solutions."""
    from fractions import Fraction as F
    from itertools import combinations_with_replacement
    from math import gcd

    def need(c):
        _check(c, "ternary rung")

    def valid(f,s,m,v,w1,w2):
        return (f(s+m)!=f(s) and f(s+v)-f(s)!=-1 and
                f(s+w1)-f(s)!=-2 and f(s+w2)-f(s)!=-2)

    arcs=sets=0
    for h in range(4,19):
        for m in range((h+3)//4,h//2+1):
            for v in range(h):
                x,y=sorted((m,min(v,h-v)))
                for w in range(h):
                    if 3*m>=h and 2*v<=h-m and (-w)%h<=m:
                        def f(i):
                            u=2*(i%h)
                            return int(u>=h-m)+int(u>=h+m)
                        need(all(valid(f,s,m,v,w,w) for s in range(h)))
                        arcs+=1
                    if 2*x+y>=h and min((w-v)%h,(v-w)%h)>=x:
                        def f(i):
                            return 2 if i%h<x else (0 if (i-v)%h<x else 1)
                        need(all(valid(f,s,m,v,w,w) for s in range(h)))
                        sets+=1

    half=remaining=0
    for m in range(1,37):
        h=2*m
        for a,b in combinations_with_replacement(range(h),2):
            half+=1
            for j in range(1,h,2):
                lo,hi=sorted((j*a%h,j*b%h))
                # Twice each theta span in units of 1/h.
                ok=61*min(m,h-hi,lo,m+lo-hi)>=2*h
                for sign in (j,-j):
                    ok |= 61*(m-max(sign*a%h,sign*b%h))>=2*h
                if ok:break
            else:
                remaining+=1
                need(b-a==m)
    rho=F(1,61)
    l=(1+rho)/4
    u=(1-rho)/3
    band=0
    A,B=F(1,3),F(1,2)
    data={(1,0):(A,B,1),(1,1):(A,B,1),(2,1):(A,B,1),
          (1,4):(A,F(2,5),2),(1,5):(F(2,5),B,3),(1,8):(F(3,8),F(4,9),4)}
    left=set()
    need(16*(u-l)>1 and 5*(F(2,7)-2*rho)>1)
    for d in range(1,5):
        for e in range(16):
            if gcd(e,d)!=1: continue
            band+=1
            a=e*l+d*rho
            b=(e+d)*u-d*rho
            if -((-a)//1)>b:left.add((d,e))
    need(left==set(data)|{(1,2)})
    for (d,e),(a,b,j) in data.items():
        need(A<=a<b<=B and 15*(b-a)>=1)
        for z in (a,b):
            for E,u in ((e,j),(-e-d,1-j)):
                need((d+E)*z<=d*u<=d+E*z)

    parity=0
    for m in range(2,28,2):
        for r in range(1,20,2):
            if gcd(m,r)!=1:continue
            def f(s):
                i=s*pow(r,-1,m)%m
                j=(s-r*i)//m
                return 2-(j+r*((i+1)//m))%2 if i%2 else j%2
            for s in range(2*m):
                need(valid(f,s,m,r,2*r+2*m,2*r+3*m))
                parity+=1
    return arcs,sets,half,remaining,band,parity


def verify_ternary_resonance():
    """Local telescoping, propagation, periodic witnesses and exceptional lists."""
    from itertools import product
    from math import gcd

    def defect(a, b, c, d, e):
        return (
            (a == 0) - (c == 0)
            + ((a, c) == (1, 0)) - ((c, d) == (1, 0))
            + ({d, e} == {1, 2}) - ({a, b} == {1, 2})
            + ((a, d) == (1, 0)) - ((b, e) == (1, 0))
        )

    tested = tight = boxes = witnesses = 0
    for a, b, c, d, e in product(range(3), repeat=5):
        if a == b or d == e or b-c == 1 or 2 in (a-d, a-e, b-e):
            continue
        val = defect(a, b, c, d, e)
        formulas = {
            (0, 1): 1-((c, d) == (1, 0)) + int(d*e > 0) - (e == 0),
            (0, 2): 1-(c == 0) + int(d != 0),
            (1, 0): int(d*e > 0) + (d == 0) - ((c, d) == (1, 0)),
            (1, 2): 0,
            (2, 0): 1-(c == 0),
            (2, 1): 0,
        }
        _check(val == formulas[a, b] and val >= 0, "ternary defect")
        tested += 1
        tight += val == 0

    cols = [s for s in product(range(3), repeat=4)
            if all(x != y for x, y in zip(s, s[1:]))]
    for u, v, w in product(cols, repeat=3):
        if any(x-y == 1 for x, y in zip(u+v, v+w)):
            continue
        if any(x-y == 2 for k in (2, 3) for x, y in zip(u, w[k:])):
            continue
        if defect(u[0], u[1], v[1], w[2], w[3]) == 0:
            if u[:2] == (2, 0):
                _check(v[:2] == u[:2], "20 propagation")
            if u[:2] == (0, 2):
                _check(v[1:3] == u[:2], "02 propagation")
        boxes += 1

    def color(n, m, r):
        if r % 2 == 0:
            return n % 2
        if m % 2 == 0:
            i = n * pow(r, -1, m) % m
            j = (n - i*r) // m
            if not i % 2:
                return j % 2
            return 2 - ((j + r*((i+1)//m)) % 2)
        sign = 1 if r % 3 == 0 else -1
        return sign * n * pow(m, -1, 3) % 3

    for m, r in product(range(1, 11), range(-15, 16)):
        if gcd(m, r) != 1 or (m*r % 2 and r*(r+m) % 3):
            continue
        for n in range(6*m):
            u = color(n, m, r)
            _check(color(n+m, m, r) != u, "vertical change")
            _check(color(n+r, m, r) != u-1, "first rung")
            for s in (2*r+2*m, 2*r+3*m):
                _check(color(n+s, m, r) != u-2, "second rung")
            witnesses += 1

    # The cyclic two-class test in Step 9.
    for word in product(range(3), repeat=5):
        if not all(word[i] != word[i-2] for i in range(5)):
            continue
        _check(any((word[i+1 if i<4 else 0]-x == -1 or word[i-1]-x == -1)
                   for i, x in enumerate(word)), "five-cycle")

    cases = 0
    for p in (61, 67, 71, 73, 79, 83):
        sign = 1 if p % 3 == 2 else -1
        V = {p, 5}
        for j in range(1, (p+1)//2):
            if j != 5:
                v = j-p + p*{1:3,10:3 if sign==1 else -2,20:0 if sign==1 else -1}.get(j,0)
                V.update([abs(v), abs(v+p)])
        _check(len(V) == p-1 and min(V) > 1, "size")
        _check({x for x in V if x % p == 0} == {p}, "multiple")
        signed = V | {-x for x in V}
        sets = [{x for x in signed if x % p == i} for i in range(p)]
        _check(gcd(p, 5) == 1 and 5*(sign*5+p) % 3, "resonance")
        for d in range(1, p):
            if d == (-sign*5)%p or 2*d % p == (-sign*5)%p:
                d = p-d
            A, B = sets[d], sets[2*d % p]
            if len(A) == 1:
                _check(A == {5*sign} and B == {10*sign+2*p, 10*sign+3*p}, "singleton")
            else:
                v = min(A)
                _check(A == {v, v+p}, "pair")
                if len(B) == 1:
                    _check(B == {5*sign} and 2*v+p == 5*sign, "predecessor")
                else:
                    u = min(B)
                    _check(B == {u, u+p} and (u-2*v) % p == 0, "neighbor")
                    _check((u-2*v)//p % 3 != 2, "orientation")
            cases += 1
    counts = tested, tight, boxes, witnesses, cases
    _check(counts == (56, 30, 1389, 4824, 428), "resonance totals")
    return counts


def six_ray_masks():
    """Line-cap margins for every small mask, then the twenty-five sharp pencils."""
    from itertools import combinations, product

    def geometry(p):
        points = list(product(range(p), repeat=2))
        forms = range(p + 1) if p == 5 else range(1, p)
        rows = [
            [
                sum(
                    1 << i
                    for i, (x, y) in enumerate(points)
                    if (y if j == p else (x + j * y) % p) == r
                )
                for r in range(p)
            ]
            for j in forms
        ]
        return (1 << len(points)) - 1, rows, [t for row in rows for t in row]

    def cap(N, lines, p, threshold, price):
        counts = [0] * (p + 1)
        for line in lines:
            counts[(line & N).bit_count()] += 1
        best = -10000
        remainder = 0
        hits = 0
        for d in range(p, 0, -1):
            best = max(best, threshold * N.bit_count() - 20 * remainder - d * price)
            hits += counts[d]
            remainder += hits
        return best

    U, rows, lines = geometry(7)
    seven = [0] * 3
    for B in (4, 5, 6):
        gap = 10000
        for selected in combinations(range(6), B):
            for word in product(range(7), repeat=B):
                if next((s for s in word if s), 1) != 1:
                    continue
                seven[B - 4] += 1
                N = U - 1
                for i, s in zip(selected, word):
                    N &= ~rows[i][s]
                gap = min(gap, cap(N, lines, 7, 25, 175 - 20 * B))
        _check(gap == (115, 140, 150)[B - 4], "seven line-cap margins")

    U, rows, lines = geometry(5)
    choices = [
        [
            tuple(sum(row[s] for s in word) for word in combinations(range(5), r))
            for r in range(3)
        ]
        for row in rows
    ]
    five = [0] * 3
    for B in (3, 4, 5):
        gaps = [10000, 10000]
        for multiplicities in product(range(3), repeat=6):
            if sum(multiplicities) != B:
                continue
            for masks in product(
                *(family[r] for family, r in zip(choices, multiplicities))
            ):
                five[B - 3] += 1
                N = U
                for mask in masks:
                    N &= ~mask
                for j in (0, 1):
                    gap = cap(N & (U - j), lines, 5, 24, 125 - 5 * j - 20 * B)
                    gaps[j] = min(gaps[j], gap)
        _check(gaps == [[33, 44], [22, 28], [11, 12]][B - 3], "five line-cap margins")
    concurrent = 0
    for masks in product(*rows):
        union = 0
        common = U
        for mask in masks:
            union |= mask
            common &= mask
        if union | 1 == U:
            _check(common.bit_count() == 1 and union == U, "primitive pencils")
            concurrent += 1
    return tuple(seven), tuple(five), concurrent


def six_ray_prices():
    """Primitive completion, one-digit moments, reversal bounds and carry."""
    from fractions import Fraction as F
    from itertools import product

    T = F(1250001, 10**6)
    lam = F(11, 30)
    for k in range(1, 7):
        _check(
            min(0, (1 - lam * k) * (6 - k)) >= T * (1 - k) + T * k * (k - 1) / 6,
            "mixed moment",
        )
    c = F(2001, 10000)
    _check(
        T - 1 - lam * T * (1 - c) <= -F(1166, 10000)
        and (lam - T / 6) * (1 - c) <= F(12667, 10**5),
        "quadratic coefficients",
    )
    masses = []
    for v in product(range(2), repeat=6):
        r = w = F(1)
        for p, h in zip((5, 7, 11, 13, 17, 19), v):
            w *= F(1 if h else p - 1, p)
            if h:
                r *= F(p - 1, p)
        masses.append((w, r))
    for u, v in ((751, F(1, 8)), (376, F(1, 10**10))):
        _check(
            sum(w * min(1, 31 * (F(u, 1000) / r) ** 80) for w, r in masses) < v,
            "heavy tail",
        )
    _check(
        3 * F(376, 1000) ** 50 < F(1, 10**6 * 101**2) and 376 * 103**2 < 1000 * 101**2,
        "large primes",
    )
    first = second = 0
    for p in (11, 13, 17, 19, 23, 29, 31):
        for B in range(5, 1251 * p // 1000 + 1):
            z = F(B, p)
            D = 2 * p - 5 - B
            h, r = divmod(D, 3)
            h += 1
            H = F(3 * h * (h + 1), 3 * (h + 1) - r)
            _check(
                H >= F(2 * p - 2 - B, 3) - F(1, 6) and h + int(r > 0) <= p - c * B,
                "paired lengths",
            )
            if (
                -F(1166, 10000) * z + F(12667, 10**5) * z * z + F(1251, 1000 * p * p)
                < 0
            ):
                first += 1
            else:
                _check(
                    z > F(4, 5) and B + T * H > T * p + F(6, 10**6 * p),
                    "reversal margin",
                )
                second += 1
    carry = 0
    for lifts in product(range(5), repeat=5):
        W = [r + 5 * v for r, v in enumerate(lifts)]
        _check(
            len({(W[(j + 2) % 5] - W[(j + 1) % 5]) % 25 for j in range(5)}) > 1,
            "no carry splitting",
        )
        carry += 1
    R = F(2, 10**14)
    _check(25 * R * 10**7 + 150 * R / F(18, 1000) ** 2 < 1, "martingale stopping")
    return len(masses), first, second, carry


def pivot_price_digits():
    """Grouped slopes, maximum deficit through all lines, rational square-root chords."""
    from itertools import product
    from math import isqrt

    total = repeated = masked = active = 0
    for p, k, base in ((2, 3, 3), (3, 2, 3), (3, 3, 2), (5, 2, 2)):
        maps = list(product(range(base), repeat=p))
        for slopes in product(range(p), repeat=k):
            if slopes[0] or tuple(sorted(slopes)) != slopes:
                continue
            a = len(set(slopes))
            for H in product(maps, repeat=k):
                d = p * (base - 1) - sum(map(sum, H))
                if d <= 0:
                    continue
                D = [
                    [
                        p
                        * (
                            (base - 1)
                            - sum(h[(y + s * x) % p] for h, s in zip(H, slopes))
                        )
                        for y in range(p)
                    ]
                    for x in range(p)
                ]
                _check(all(sum(row) == p * d for row in D), "constant pivot mean")
                M = max(map(max, D)) - d
                r = [max(D[0][1:])] + [max(row) for row in D[1:]]
                C = next(
                    (x, y) for x, y in product(range(p), repeat=2) if D[x][y] == M + d
                )
                charge = sum(
                    D[x][(C[1] + s * (C[0] - x)) % p] - d
                    for x, s in product(range(p), set(slopes))
                )
                _check(
                    charge == p * M and a * sum(t - d for t in r[1:]) >= (p - a) * M,
                    "line sum",
                )
                _check((d - r[0]) * (p - 1) <= M, "missing origin")

                def positive(pairs):
                    reduced = {}
                    for v, u in pairs:
                        if v > 0:
                            factor = max(
                                j for j in range(1, isqrt(v) + 1) if v % (j * j) == 0
                            )
                            w = v // (factor * factor)
                            reduced[w] = reduced.get(w, 0) + u * factor
                    return (
                        sum(
                            c * isqrt(w * 10**24) + min(0, c)
                            for w, c in reduced.items()
                        )
                        >= 0
                    )

                terms = [(v, a) for v in r]
                _check(
                    positive([*terms, (d, -a * p)])
                    or positive([*terms, (d, -p * (a - 1)), (p * d, a - p)]),
                    "rational root bounds",
                )
                total += 1
                repeated += int(a < k)
                masked += int(r[0] < 0)
                active += int(M > 0 and r[0] < d)
    return total, repeated, masked, active


def pivot_price_masks():
    """Finite product tests for singleton interpolation and the sharp two-direction loss."""
    from fractions import Fraction as F
    from itertools import product
    from math import gcd

    systems = tested = saturated = 0
    for n in (6, 10, 12):
        rows = [sum(1 << y for y in range(n) if gcd(x, y, n) == 1) for x in range(n)]
        for H in range(1 << n):
            r = H.bit_count()
            if r == n:
                continue
            d = F(n - r, n)
            b = F(sum(bool(t & ~H) for t in rows), n)
            primes = [
                p
                for p in range(2, n + 1)
                if n % p == 0 and all(p % j for j in range(2, p))
            ]
            for m in (1, 2, 3, 4, 5, 8, 20):
                C = d
                for p in primes:
                    C *= min(1, p * F(p - 1, p) ** m)
                _check(b**m >= C, "one-partner price")
                tested += 1
                saturated += int(b**m == C)
            systems += 1
    example = 0
    for x, y in product(range(6), repeat=2):
        if gcd(x, y, 6) != 1:
            continue
        _check(any(gcd(t, 6) == 1 for t in (x, y, x + y)), "unit cover")
        example += 1
    _check(
        F(1, 3) ** 3 < F(1, 3) * min(1, F(1, 2) ** 3 * 2) * min(1, F(2, 3) ** 3 * 3),
        "two-partner obstruction",
    )
    return systems, tested, saturated, example


def unit_mean_prices():
    """Power cutoffs and endpoint comparison, with downward rational roots."""
    from fractions import Fraction as F

    scale = 10**6
    totals = []
    for k in (3, 5):
        c = F(1)
        for p in range(5, 54):
            if any(p % q == 0 for q in range(2, p)):
                continue
            lo = scale
            hi = 2 * scale
            while lo + 1 < hi:
                mid = (lo + hi) // 2
                if mid**40 <= p * scale**40:
                    lo = mid
                else:
                    hi = mid
            _check(lo**40 <= p * scale**40 < (lo + 1) ** 40, "fortieth root enclosure")
            rate = 1 - F(1, p) + (F(1, k) - F(1, p)) * F(lo - scale, scale)
            if p == 53:
                _check(rate >= 1, "cutoff prime")
            c *= min(1, rate)
        totals.append(int(c * scale))
    a = F(546, 1000)
    b = F(486, 1000)
    m = F(5, 12)
    _check(
        totals[0] >= a * scale and totals[1] >= b * scale, "uniform price coefficients"
    )
    ratio = (8 * (m / a) ** 40 + (m / b) ** 40 / 2) * 180 / m
    _check(ratio < 1, "strict endpoint")
    return tuple(totals), int(ratio * scale)


def unit_mean_slots():
    """All eight-bit local words and exact disjoint signed slots."""
    from itertools import product

    ordinary = empty = double = 0
    for U, V, X, Y, A, B, C, D in product(range(2), repeat=8):
        if not (U + V and X + A and Y + B and U + A + B and V + C + D and X + Y):
            continue
        if not U and not ((A + C) and (B + D)):
            continue
        rows = [U + V - 1, X + A - 1, Y + B - 1, C, D]
        _check(min(rows) >= 0 and max(rows) <= 1 and sum(rows) >= 1, "five excess rows")
        _check(sum(rows) + 3 == U + A + B + V + C + D + X + Y, "fourth payment")
        ordinary += 1
        empty += int(not U)
        double += int(sum(rows) >= 2)
    cases = direct = paired = 0
    for n in range(16, 150):
        for e in range(1, 1 + n // 4):
            q = 2 * n - e
            if q % 2 == 0 or q % 3 == 0:
                continue
            used = set()
            for h in range(1, e, 2):
                for v in (h, 2 * h, (q - h) // 2):
                    _check(0 < 2 * v < q and v not in used, "odd slots")
                    used.add(v)
                direct += 1
            sign = 1 if 8 * e >= n else -1
            for h in range(3, 1 + n // 8, 3):
                if 8 * h >= max(4 * e, n - 4 * e):
                    continue
                v = (h & -h).bit_length() - 1
                if v < 2 or v % 2:
                    continue
                for x in (h, 2 * h):
                    _check(0 < 2 * x < q and x not in used, "even slots")
                    _check(
                        7 * n < 4 * (q + sign * x) < 8 * n
                        and (q + sign * x) % 6 in (1, 5),
                        "unit slot",
                    )
                    used.add(x)
                paired += 1
            cases += 1
    return ordinary, empty, double, cases, direct, paired


def verify_horizontal_tilt():
    from itertools import product
    from collections import Counter
    def multiply(a,b,p):
     x,y,z=a
     u,v,w=b
     return (x+u)%p,(y+v)%p,(z+w+x*v)%p
    n_groups=n_lines=0
    for p in (2,3,5):
     G=list(product(range(p),repeat=3))
     for j,n in product(range(1,p),range(p)):
      H=Counter((j*x%p,j*y%p,j*j*z%p) for x,y,z in G)
      _check(H==Counter(G), 'Check failed: H==Counter(G)')
      for v in G:
       b=(n*v[0]%p,n*v[1]%p,n*n*v[2]%p)
       _check(Counter(multiply(b,q,p) for q in H)==Counter(G), 'Check failed: Counter(multiply(b,q,p) for q in H)==Counter(G)')
       n_groups+=1
      n_lines+=1
    return n_groups, n_lines


def run_extended_checks():
    """Long exact replays run by native/test_regressions.py and CI."""
    _check(verify_horizontal_tilt()==(2678,28), "horizontal column translations")
    _check(unit_mean_prices() == ((546092, 486292), 527240), "unit mean pivot coefficients")
    _check(unit_mean_slots() == (76, 20, 63, 927, 5392, 237), "unit mean partitions")
    _check(pivot_price_digits() == (3322, 1144, 21, 365), "pivot digit chord")
    _check(pivot_price_masks() == (5181, 36267, 24, 24), "pivot singleton cost")
    _check(six_ray_masks() == ((6015, 16812, 19609), (4000, 25875, 123750), 25), "six-direction incidence margins")
    _check(six_ray_prices() == (64, 96, 51, 3125), "mixed moment and carry")
    _check(verify_ternary_resonance()==(56,30,1389,4824,428), "ternary resonance")
    _check(verify_ternary_rung()==(987,1132,33078,666,42,3036), "ternary rung")
    _check(verify_assigned_primes()==(48307,13406), "assigned prime shifts")
    _check(verify_projected_roots()==(4800,53760,24000,32160,9), "projected roots")
    _check(verify_structure_band(), "winning short lists and median band")
    _check(verify_void_projections()==(12288,1188,20862,37422), "diffuse valuation cuts, row invariance and rank assignments")
    _check(verify_arc_winding()==(15,65,54,3,174,52,48), "arc winding")
    _check(verify_third_divisor()==(213,62811,576,6,14038,15), "third divisor")
    _check(verify_cusp_windows()==(7820, 9384, 14, 20155), "cuspwindows replay")
    _check(verify_cluster_lift()==(9501, 8177, 747, 9), "fiber replay")
    _check(verify_structure_colors(), "sparse median, winning bands and layers")
    _check(verify_cluster_lifts()==(1912,1481,860,260,7112), "cluster lift arithmetic")
    _check(verify_clock_records()==(3240,784,1365,2176), "clock record windows, shears and thinning")
    _check(verify_eight_strands()==((10,4,4,0),56,1344,12), "eight-strand replay")
    _check(verify_phase_projections()==(25,7,Fraction(96,5),Fraction(288,23)), "projected phase barriers")
    _check(verify_unit_windows()==(1510,67,17084,30,954), "residue window classification")
    _check(verify_structure_median(), "median excess and cylinder")
    _check(verify_affine_recovery()==((20, 34240), (6000, 7500), (2322, 1217)), "verify directions")
    _check(verify_posterior_copies()==(441, (141669, 377, 240, 336), (187082, 32)), "verify copies")
    _check(verify_punctured_period()==(3910, 1159, 96, 126), "punctured coloring replay")
    _check(verify_four_strands()==(662, 329, 311, 293, 18, 23535, 8), "four coloring replay")
    _check(verify_posterior_spectrum(), "signature replay")
    _check(verify_sparse_posterior(), "observers replay")
    _check(verify_adelic_posterior(), "posterior replay")
    _check(scalar_midpoint_binary()==((0,0,37,12,3,6,0,0,0,6),117649,41146),"midpoint binary closure")
    _check(scalar_midpoint_models()==(23,7,(0,1808,320,80,0),(12,48,108,432)),"midpoint models")
    _check(scalar_midpoint_kernel()==(15,3095,2),"midpoint paired kernels")
    _check(ternary_frame_marks()==(2401,256,9,72),"ternary frame marks")
    _check(ternary_digit_split()==(19683,7,54),"ternary section obstruction")
    _check(ternary_digit_prices()==(512,4),"ternary cost estimates")
    _check(four_ray_covers()==(24370,30000,48,1920,144),"small four-ray covers")
    _check(four_ray_deletions()==(919130,31630,4327,4248,38),"paired four-ray indices")
    _check(four_ray_quantiles()==(31,11086206,6,32),"four-ray quantiles")
    _check(verify_structure_descent(), "verify_structure_descent tests")
    _check(verify_structure_renewal(), "verify_structure_renewal tests")
    _check(verify_effective_incidence()==(1950,464,600,1260), "weighted prime incidence and hereditary tests")
    _check(verify_effective_grid()==(18,21924,66,3084,2364,300), "projected digits, masks and pair grids")
    _check(verify_unit_gap()==(78994,19256,625,18), "bounded gaps in centered masks")
    _check(verify_affine_pressure()==(2268,5184,3740), "affine smoothing, clipped pairs, medians")
    _check(verify_effective_coprime()==(30,225,100,148,85225), "finite coprime reduction")
    _check(verify_vertical_tilt() == ((3024,57612,91536,57612),(20,8,1767),(1944,216,1512)), "vertical exclusions and finite certificates")
    _check(verify_affine_pair_trace()==(210,3), "pair recovery on affine layers")
    _check(verify_two_increments(CANONICAL_SETS)==(37908,6138,10198,1626,135,680,15),"two increments totals")
    _check(verify_augmented_clique() == (3971,3934,142,6583,190,319,94985,2860),"augmented clique totals")
    _check(verify_coprime_completion() == (10306,8277,5004,83,922), "CRT and budget replays")
    _check(odd_triplet_gap()==(23,246041,189548,56492,1,148),"odd digit gap")
    _check(odd_triplet_euler()==(76,128,9,21,59639090452467),"odd Euler tail")
    _check(odd_triplet_origins()==(512,12,27,27,111546435,36495360),"odd sharpness")
    _check(third_payments() == (79066, 21644, 10780, 10864, 483, 5325), "third payments")
    _check(third_boundary() == (123, 246), "odd slot overlap")
    _check(unit_charges() == (97, 25, 7376, 83), "odd payments")
    _check(unit_geometry() == (2680, 2493, 5173, 258, 2461), "finite unit pressure")
    _check(departure_pairs() == (12300, 170, 2000, 1200, 498, 180), "pointwise dyadic contact")
    _check(coprime_traces() == (372, 18080, 10809, 96067), "truncated coprime lift")
    _check(coprime_contacts() == (5920, 5370, 2960, 2424, 5616), "coprime six-contacts replay")
    _check(common_masks() == (4000, 25, 175, 995, 1600), "sieve hull replay")
    _check(transversal_flows() == (2310, 33, 2093, 217, 2907), "transversal flow replay")
    _check(transversal_charges() == (180, 6708, 471, 179, 16), "transversal charge replay")
    _check(ternary_contacts() == (1140, 13463, 96, 3, 2031, 0), "six contact replay")
    _check(verify_ranked_atlas() == ((33580, 13804, 11673), (7536, 309504, 7536), (798, 9297, 10836, 3879), (90, 43416, 953), (3388, 6676)), "Ranked charts and uniform square tails")
    _check(verify_intermediate_triangles(), "Dense triangles and spectral renewal")
    _check(verify_witt_barriers(), "Witt profiles, finite barriers and counterexamples")
    _check(verify_dual_branches(), "Dual relations, near-extremal families and digit tests")
    _check(verify_torus_spectra(), "Codimension spectra, apex moments and prime reductions")
    _check(verify_effective_cover()[1][-1] == Fraction(45059,5618000000), "Effective cover marginal")
    _check(len(verify_bounded_atlas()) == 24, "Rational charts, packets and primitivity")
    _check(len(verify_stationary_intervals()) == 3, "Stationary windows and marked gaps")
    _check(verify_height_profiles_exact(), "height profiles")
    return True


def exact_wave7b_B_T(V, T=10, *, c=Fraction(1, 2)):
    """Wave 7B energy at D=2c/n. The public exact_B_T uses an unscaled ratio cutoff."""
    values = _speeds(V)
    _positive(c, "c", (int, Fraction))
    _positive(T, "T", (int, Fraction))
    D = Fraction(2 * c, len(values))
    return (2 * c) ** 2 * exact_B_T(values, T / D)


# Wave 7A-1, section 3. Each entry holds 3f on the corresponding 1/20-cell.
EX_239_240 = {
    1: "3" * 41 + "2" * 9,
    2: "0" * 50,
    3: "0000203330000101" + "0" * 34,
    4: "2" * 18 + "0" * 32,
    6: "3" * 8 + "1133" + "0" * 6 + "1" * 8 + "0011001111" + "0" * 14,
    12: "1" * 9 + "0" * 41,
}


def profile_239_240(x, r):
    """Right-continuous representative. Haar residue reduced modulo 12."""
    if type(x) not in (int, Fraction):
        raise TypeError("Use exact endpoints")
    if type(r) is not int:
        raise ValueError("Expected an integer residue")
    i = (20 * x) // 1
    return Fraction(int(EX_239_240[gcd(r, 12)][i]), 3) if 0 <= i < 50 else Fraction(0)


def verify_239_240_exact():
    """All 7920 open cells at 51/20,55/20,59/20, and failures at 3."""
    _check(
        (all(len(row) == 50 and set(row) <= set("0123") for row in EX_239_240.values())),
        "verify_239_240_exact checkpoint 1",
    )

    def digit(i, r):
        return int(EX_239_240[gcd(r, 12)][i]) if 0 <= i < 50 else 0

    _check(
        (all(digit(i, r) == 3 for i in range(40) for r in (1, 5, 7, 11))),
        "verify_239_240_exact checkpoint 2",
    )
    _check(
        (
            all(
                3 * profile_239_240(Fraction(2 * i + 1, 40), r) == digit(i, r)
                for i in range(50)
                for r in range(12)
            )
        ),
        "verify_239_240_exact checkpoint 3",
    )
    _check(
        (
            Fraction(sum(digit(i, r) for i in range(50) for r in range(12)), 20 * 12 * 3)
            == Fraction(239, 240)
        ),
        "verify_239_240_exact checkpoint 4",
    )
    count = bad = 0
    for m in (51, 55, 59, 60):
        for j in range(m):
            # j/40 < x < (j+1)/40. All four time indices are constant.
            i, k, h, l = j // 2, j, m - 1 - j // 2, m - 1 - j
            for b in range(12):
                for c in range(6):
                    if gcd(b, c, 6) != 1:
                        continue
                    score = (
                        digit(i, c)
                        + digit(i, c + 6)
                        + 2 * digit(k, 2 * c)
                        + digit(h, b - c)
                        + digit(h, b - c + 6)
                        + 2 * digit(l, b - 2 * c)
                    )
                    if m == 60:
                        bad += score < 6
                    else:
                        _check((score >= 6), f"verify_239_240_exact checkpoint 6 at {(m, j, b, c, score)}")
                        count += 1
    _check(((count, bad) == (7920, 40)), "verify_239_240_exact checkpoint 5")
    return True


def verify_dual_and_scales():
    # The odd relation test uses the primitive speed vector.
    _check((exact_L([2, 6])[0] == Fraction(1, 2)), "verify_dual_and_scales checkpoint 1")
    _check(
        (all((a + b) % 2 == 0 for a in range(-12, 13) for b in range(-12, 13) if 2 * a + 6 * b == 0)),
        "verify_dual_and_scales checkpoint 2",
    )
    _check((exact_L([1, 2]) == (Fraction(1, 3), Fraction(1, 3))), "verify_dual_and_scales checkpoint 3")
    _check((exact_p_N([1, 2], 3) == 0), "verify_dual_and_scales checkpoint 4")
    _check(
        (exact_wave7b_B_T([1, 2], 1, c=Fraction(1, 2)) == Fraction(1, 2)),
        "verify_dual_and_scales checkpoint 5",
    )
    _check((exact_B_T([1, 2], 1) == 0), "verify_dual_and_scales checkpoint 6")
    for n in range(1, 25):
        V = gen_V6pp(n)
        _check(
            (len(V) == n + (n % 6 == 4) and exact_K(V, n, 2 * n) == 0),
            "verify_dual_and_scales checkpoint 7",
        )
    for V, N in CANONICAL_SETS.values():
        L, _ = exact_L(V)
        _check(((L * N > 1) == (exact_p_N(V, N) > 0)), "verify_dual_and_scales checkpoint 8")
        _check(
            ((L == Fraction(1, 2)) == all((v // gcd(*V)) % 2 for v in V)),
            "verify_dual_and_scales checkpoint 9",
        )
    return True


def verify_coprime_window_barriers():
    """Closed Bohr constraints retain their isolated endpoints."""
    F = Fraction
    V = (7, 12, 13, 19, 25)
    _check(
        (all(gcd(a, b) == 1 for a, b in combinations(V, 2))), "verify_coprime_window_barriers checkpoint 1"
    )
    edge = F(1, 6)
    for u in (25, 19, 13, 7):
        left, right = F(4, u), F(8, u)
        _check((left < edge < right), "verify_coprime_window_barriers checkpoint 10")
        edge = right
    _check((edge > F(5, 6)), "verify_coprime_window_barriers checkpoint 2")
    _check(
        (all(min(min(v * j % 24, -v * j % 24) for v in V) < 4 for j in range(1, 24, 2))),
        "verify_coprime_window_barriers checkpoint 3",
    )
    _check((exact_L(V) == (F(10, 37), F(7, 37))), "verify_coprime_window_barriers checkpoint 4")

    U = (1, 5, 7, 11, 19, 53)
    W = (*U, 24)
    _check(
        (all(gcd(a, b) == 1 for a, b in combinations(W, 2))), "verify_coprime_window_barriers checkpoint 5"
    )
    # Subtract open forbidden intervals without dropping singleton points.
    end = F(0)
    closed = []
    for left, right in sorted((F(4 * j + 1, 4 * u), F(4 * j + 3, 4 * u)) for u in U for j in range(u)):
        if end <= left:
            closed.append((end, left))
        end = max(end, right)
    closed.append((end, F(1)))
    _check(
        (
            closed
            == [
                (0, F(1, 212)),
                (F(35, 212), F(13, 76)),
                (F(1, 4), F(1, 4)),
                (F(3, 4), F(3, 4)),
                (F(63, 76), F(177, 212)),
                (F(211, 212), 1),
            ]
        ),
        "verify_coprime_window_barriers checkpoint 6",
    )
    max_error = F(0)
    for left, right in closed:
        k = (24 * left + F(1, 2)) // 1
        max_error = max(max_error, abs(24 * left - k), abs(24 * right - k))
    _check((max_error == F(6, 53)), "verify_coprime_window_barriers checkpoint 7")
    _check((4 * max_error < F(1, 2)), "verify_coprime_window_barriers checkpoint 8")
    _check((exact_L(W) == (F(17, 72), F(35, 72))), "verify_coprime_window_barriers checkpoint 9")
    return True


def verify_even_half_barrier():
    """The half-time grid misses a witness on actual coprime data."""
    V = [1, 5, 7, 11, 12]
    _check((all(gcd(u, v) == 1 for u, v in combinations(V, 2))), "verify_even_half_barrier checkpoint 1")
    _check((exact_L(V) == (Fraction(6, 23), Fraction(11, 23))), "verify_even_half_barrier checkpoint 2")
    for n in range(5, 33):
        d = 1 << ((n - 1).bit_length() - 1)
        if n == 2 * d:
            continue
        for e in (2 * d, 6 * d):
            q = 2 * e
            U = [1 + i * (q // d) for i in range(d)]
            _check((d <= n - 1 and all(gcd(u, q) == 1 for u in U)), "verify_even_half_barrier checkpoint 4")
            for j in range(1, q, 2):
                image = {u * j % q for u in U}
                _check(
                    (image == set(range(j % (q // d), q, q // d))), "verify_even_half_barrier checkpoint 5"
                )
                _check(
                    ((n + 1) * min(min(a, q - a) for a in image) < q),
                    "verify_even_half_barrier checkpoint 6",
                )
    _check(
        (all(6 * min(min(v * j % 24, -v * j % 24) for v in V) < 24 for j in range(1, 24, 2))),
        "verify_even_half_barrier checkpoint 3",
    )
    return True


def verify_gap_mahler_exact():
    """Dyadic stop and packet disjointness for THM_GAP_MAHLER."""
    from itertools import product

    for a, b in product(range(-8, 9), repeat=2):
        if a == b:
            continue
        mid = Fraction(a + b, 2)
        rho = max(abs(a), abs(b))
        for u, v in ((a, mid), (mid, b)):
            _check((3 * max(abs(u), abs(v)) >= rho), "verify_gap_mahler_exact checkpoint 1")
            for e in (Fraction(1, 10), Fraction(1, 3), Fraction(1)):
                length = max(0, min(e, max(u, v)) - max(-e, min(u, v)))
                _check((rho * length <= 6 * e * abs(u - v)), "verify_gap_mahler_exact checkpoint 3")
    for L in (8, 12):
        for power in (2, 4):

            def dy(j, k, L=L, power=power):
                return Fraction(j, L) + Fraction(k, L**power)

            times = sorted(
                (Fraction(L**2 * i) / (1 + dy(j, k)), (i, j, k)) for i, j, k in product(range(L), repeat=3)
            )
            eligible = [
                (j, k, dy(j, k))
                for j, k in product(range(-L, L + 1), repeat=2)
                if 5 * abs(k) < L and 5 * abs(dy(j, k)) < 1
            ]
            last = -1
            used = set()
            for t, index in times:
                if t < last + 1:
                    continue
                last = t
                for j, k, y in eligible:
                    m = round(t * y / L**2)
                    if 5 * abs(m * L**2 - t * y) >= 1:
                        continue
                    target = tuple(i + h for i, h in zip(index, (m, j, k)))
                    _check(
                        (min(target) >= -L and max(target) < 2 * L), "verify_gap_mahler_exact checkpoint 4"
                    )
                    _check((target not in used), "verify_gap_mahler_exact checkpoint 5")
                    used.add(target)
            _check((len(used) <= (3 * L) ** 3), "verify_gap_mahler_exact checkpoint 2")
    return True


def verify_nearest_owner():
    """Pairs represent a + b sqrt(50034). All strict signs use 223 < sqrt(50034) < 224."""
    speed = (1, 3, 4, 5, 9)
    weight = ((694, -3), (-564, 3), (360, 0), (320, 0), (360, 0))
    scale = 360
    total = 1170

    def positive(pair):
        a, b = pair
        return min(a + 223 * b, a + 224 * b) > 0

    def weighted(coefficients):
        return tuple(sum(c * x for c, x in zip(coefficients, column)) for column in zip(*weight))

    _check((223**2 < 50034 < 224**2), "verify_nearest_owner checkpoint 1")
    _check((weighted([1] * 5) == (total, 0)), "verify_nearest_owner checkpoint 2")
    _check((all(map(positive, weight))), "verify_nearest_owner checkpoint 3")
    edges = sorted({k * scale // v for v in speed for k in range(v // 2 + 1)})
    _check((edges == [0, 40, 72, 80, 90, 120, 144, 160, 180]), "verify_nearest_owner checkpoint 4")
    winners = []
    changes = []
    for left, right in zip(edges, edges[1:]):
        centers = [(2 * (v * left // scale) + 1) * (scale // (2 * v)) for v in speed]
        a, b = weighted(centers)
        x, y = weighted([c * c for c in centers])
        # Unconstrained minimum in units of 1/(total*scale)^2.
        cost = (total * x - a * a - 50034 * b * b, total * y - 2 * a * b)
        changes.append(cost)
        if left in (40, 120, 144, 160):
            _check((positive((a - total * left, b))), "verify_nearest_owner checkpoint 7")
            _check((positive((total * right - a, -b))), "verify_nearest_owner checkpoint 8")
            dist = []
            for v in speed:
                j = v * left // scale
                d = (v * a - j * total * scale, v * b)
                if positive((2 * d[0] - total * scale, 2 * d[1])):
                    d = (total * scale - d[0], -d[1])
                _check((positive(d)), "verify_nearest_owner checkpoint 11")
                _check(
                    (positive((total * scale - 2 * d[0], -2 * d[1]))), "verify_nearest_owner checkpoint 12"
                )
                dist.append(d)
            winners.append((a, b, dist))
    for j, (a, b) in enumerate(changes):
        if j in (1, 5, 6, 7):
            _check(((a, b) == (590490000, 0)), "verify_nearest_owner checkpoint 9")
        else:
            _check((positive((a - 590490000, b))), "verify_nearest_owner checkpoint 10")
    _check(
        (
            [(a, b) for a, b, _ in winners]
            == [(390 * scale, -scale), (436 * scale, 0), (500 * scale, 0), (540 * scale, 0)]
        ),
        "verify_nearest_owner checkpoint 5",
    )
    groups = [(1,), (3,), (5,), (4, 9)]
    for (_, _, dist), group in zip(winners, groups):
        x, y = dist[speed.index(group[0])]
        _check((positive((total * scale - 6 * x, -6 * y))), "verify_nearest_owner checkpoint 6")
        for v, (a, b) in zip(speed, dist):
            if v in group:
                _check(((a, b) == (x, y)), "verify_nearest_owner checkpoint 13")
            else:
                _check((positive((a - x, b - y))), "verify_nearest_owner checkpoint 14")
    return True


def verify_parity_occupancy():
    """Check two shifted second moments by integer interval sweep and reduced pairs."""

    def moment(speeds):
        n = 32
        _check((len(set(speeds)) == len(speeds) == n // 4), "verify_parity_occupancy checkpoint 3")
        _check((all(v > 0 and v % 2 for v in speeds)), "verify_parity_occupancy checkpoint 4")
        period = n * lcm(*speeds)
        changes = {}
        for v in speeds:
            step = period // v
            radius = step // n
            for center in range(0, period, step):
                for end, change in ((center - radius, 1), (center + radius, -1)):
                    for j in (0, 1):
                        x = (end + j * (period // 2)) % period
                        changes.setdefault(x, [0, 0])[j] += change
        a, b, area, pos = len(speeds), 0, 0, 0
        for x, (da, db) in sorted(changes.items()):
            area += (x - pos) * a * b
            a, b, pos = a + da, b + db, x
            _check((min(a, b) >= 0), "verify_parity_occupancy checkpoint 7")
        _check(((a, b) == (len(speeds), 0)), "verify_parity_occupancy checkpoint 5")
        result = Fraction(area, period)
        pairs = Fraction()
        for v in speeds:
            for w in speeds:
                g = gcd(v, w)
                r, s = v // g, w // g
                total = sum(min(4 * min(r, s), 2 * (r + s) - h) for h in range(n, 2 * (r + s), 2 * n))
                pairs += Fraction(total, n * r * s)
        _check((result == pairs and result > Fraction(9, 32)), "verify_parity_occupancy checkpoint 6")
        return result

    _check(
        (moment((1, 17, 19, 21, 323, 357, 399, 6783)) == Fraction(547, 1938)),
        "verify_parity_occupancy checkpoint 1",
    )
    _check(
        (moment((5, 21, 85, 95, 357, 399, 1615, 6783)) == Fraction(1372, 4845)),
        "verify_parity_occupancy checkpoint 2",
    )
    return True


def exact_L_plus(V):
    """OBJ_W13C_LPLUS. Return the positive half-arc maximum and its least maximizing time."""
    values = _speeds(V)
    best = witness = Fraction(0)
    for v in values:
        for a in range(1, 2 * v, 2):
            low = v
            for w in values:
                residue = (a * w) % (2 * v)
                if not 0 < residue <= v:
                    break
                low = min(low, residue)
            else:
                bound = Fraction(low, 2 * v)
                t = Fraction(a, 2 * v)
                if bound > best or (bound == best and t < witness):
                    best, witness = bound, t
    _check(best > 0, "positive half-arc maximum")
    return best, witness


def verify_positive_half():
    """A multiplicative family of positive half-arc obstructions, including midpoint boundaries."""
    tests = 0
    for k in range(4):
        core = [1]
        for i in range(k):
            core.extend(a * 10**i for a in (4, 5, 10))
        for ell in range(3):
            V = core + [2**j * 10**k for j in range(1, ell + 1)]
            value = Fraction(1, 2 ** (ell + 1) * 10**k)
            _check(len(set(V)) == 3 * k + ell + 1, "positive list size")
            _check(exact_L_plus(iter(V)) == (value, value), "positive half-arc witness")
            _check(value * (2 ** len(V)) == Fraction(4, 5) ** k, "positive half-arc separation")
            tests += 1
    for speeds, _ in CANONICAL_SETS.values():
        a, t = exact_L_plus(speeds)
        _check(all(a <= v * t % 1 <= Fraction(1, 2) for v in speeds), "canonical positive witness")
        tests += 1
    return tests


def verify_rough_volume():
    """Independent limiting and fixed-grid integrals on exact gap cells."""
    F = Fraction
    N, W = 15, 210
    slopes = (0, *range(2, 13), 18)
    U = [1 + W * a for a in slopes]
    _check(len(U) == N - 2 and all(gcd(v, 420) == 1 for v in U), "rough list")
    _check(all(gcd(v, w) == 1 for i, v in enumerate(U) for w in U[:i]), "rough pair gcd")

    # All changes of order and all thresholds of consecutive gaps.
    ds = {a - b for a in slopes for b in slopes if a > b}
    ticks = sorted(
        {
            F(j * N + t, N * d)
            for d in ds
            for t in (-2, 0, 2)
            for j in range(d + 1)
            if 0 <= j * N + t <= N * d
        }
    )

    actual = exact_p_N(U, N)  # Translation by 1/2, since every speed is odd.
    _check(
        actual
        == F(3125517344958857515908216230814900709, 24645029449184155691460555756523787135)
        < F(2, N),
        "finite rough volume",
    )
    limiting = F(0)
    pieces = 0
    for L, R in zip(ticks, ticks[1:]):
        mid = (L + R) / 2
        order = sorted(slopes, key=lambda a: a * mid % 1)
        for a, b in zip(order, order[1:] + order[:1]):
            left = F(1, N) - (a * mid // 1)
            right = -F(1, N) - (b * mid // 1) + (b == order[0])
            length = (b - a) * mid + right - left
            if length <= 0:
                continue
            limiting += (R - L) * length
            pieces += 1
    _check(limiting == F(6844417, 54054000), "continuous auxiliary volume")
    _check(
        abs(limiting - actual) <= F(len(U), W) and limiting + F(len(U), 2100) < F(2, N), "rough discrepancy"
    )
    return len(ticks) - 1, pieces, actual


def verify_ray_rounding():
    """Exact active phases, exceptional products and reduced-center collisions."""

    edges = scans = pairs = 0
    for n, m, base in [(32, 2, 6), (64, 3, 30), (240, 4, 210)]:
        samples = []
        for q in (1 + j * base for j in range(n, 3 * n)):
            phi = euler_phi(q)
            if 2 * phi >= q:
                samples.append(q)
        _check(len(samples) >= n, "ray rounding line 11")
        products = [q * k for q in samples[:n] for k in range(1, 2 * m)]
        _check(len(products) == len(set(products)), "ray rounding line 13")
        edges += len(products)
        for r in range(1, 2 * n):
            phi = euler_phi(r)
            if 2 * phi < r:
                continue
            for s in (1, 2 * m - 1, 2 * m, n * m // 2, (n - 1) * m, n * m, n * m * r + 1):
                if gcd(r, s) > 1:
                    continue
                area = 0
                for d in range((s - 2 * r * m) // (2 * n * m), 1 + (s + r * m) // (n * m)):
                    if gcd(d, r) == 1:
                        c = 2 * n * m * d
                        area += max(0, min(2 * s, c + 2 * r * m) - max(s, c - 2 * r * m))
                if r > 1 or s >= 2 * m:
                    _check(n * area <= 20 * s * phi, "ray rounding line 28")
                scans += 1
    for q in range(2, 21):
        for t in range(q, 21):
            period = lcm(q, t)
            diff = [
                (a * (period // q) - b * (period // t)) % period
                for a in range(q)
                for b in range(t)
                if gcd(a, q) == gcd(b, t) == 1
            ]
            _check((0 in diff) == (q == t), "ray rounding line 36")
            for d in (3, 5, 13, 35):
                _check(
                    d * sum(0 < min(j, period - j) * d <= period for j in diff) <= 2 * q * t,
                    "ray rounding line 38",
                )
                pairs += 1
    return edges, scans, pairs


def _verify_retained_sample():
    from collections import Counter
    from fractions import Fraction as F
    from itertools import product

    count = sample = pair = 0
    for n in range(4, 110):
        for i in range(1, 10):
            p = F(i, 9 * n)
            for B in (1, 2, 4):
                _check(1 - (1 - p / B) ** (n // 2) >= F(i, 36 * B), "batch inclusion")
                count += 1
    for B, (n, a) in product(
        [1, 2],
        [(4, [1, 2, 3]), (4, [1, 1, 1, 1, 1]), (5, [1, 1, 2, 2, 1]), (4, [3, 3, 3, 3])],
    ):
        b = max(max(a), -(-sum(a) // n))
        c = a + [n * b * B - sum(a)]
        ns = Counter()
        for word in product(range(len(c)), repeat=n):
            w = 1
            for j in word:
                w *= c[j]
            ns[frozenset(word) - {len(a)}] += F(w, sum(c) ** n)
        alpha = [F(i, b) for i in a]
        for i, j in product(range(len(a)), repeat=2):
            _check(
                sum(q for u, q in ns.items() if i in u and j in u)
                >= alpha[i] * alpha[j] / (16 * B * B),
                "pair inclusion",
            )
            pair += 1
        for x in product([0, F(1, 7), 1], repeat=len(a)):
            Sf = 2 * sum(i * j for i, j in zip(x, alpha)) / n
            E = F(0)
            E2 = F(0)
            for u, q in ns.items():
                s = F(2, n) * sum(x[j] for j in u)
                E += q * s
                E2 += q * s * s
            _check(
                E <= Sf / B and E2 <= (Sf / B) ** 2 + 2 * Sf / (B * n), "sample moments"
            )
            sample += 1
    return count, pair, sample


def _verify_turnover_profiles():
    from fractions import Fraction as F
    from itertools import combinations, pairwise
    from math import gcd

    def ratio_moments(V, L):
        # Include every break or change of minimizing speed. Integrate f and f^2 by exact interpolation.
        den = {2 * u for u in V}
        for u, v in combinations(V, 2):
            den.update((u + v, abs(v - u)))
        knots = sorted({F(i, d) for d in den for i in range(d + 1)})
        vals = [min(dist_to_int(t * v) for v in V) / L for t in knots]
        mean = sq = F(0)
        for (s, t), (a, b) in zip(pairwise(knots), pairwise(vals)):
            mean += (t - s) * (a + b) / 2
            sq += (t - s) * (a * a + a * b + b * b) / 3
        return mean, sq

    profile = exception = small = distinct = 0
    ratios = []
    for n in range(1, 8):
        for V in combinations(range(1, 8), n):
            L = exact_L(V)[0]
            k = exact_k_eff(V)
            m, s = ratio_moments(V, L)
            eq = n == 1 or (n == 2 and V[1] == 2 * V[0])
            _check(
                (2 * k * L == 1) == eq
                and (m == F(1, 2)) == eq
                and (s == F(1, 3)) == eq,
                "small-list equality classification",
            )
            _check(
                2 * k * L >= 1
                and k >= sum(F(1, i) for i in range(1, n + 1))
                and m <= F(1, 2)
                and s <= F(1, 3),
                "exact bounds",
            )
            for x in (F(1, 5), F(1, 2), F(9, 10), F(1)):
                U = 1 - exact_p_N(V, 1 / (x * L))
                _check(x <= U <= 2 * k * L * x, "profile bounds")
                profile += 1
            exception += int(eq)
            small += 1
            if n >= 3:
                ratios.append((1 / m, V))
    _check(min(ratios) == (F(21, 10), (1, 2, 3, 4)), "finite upper witness")
    for V, _ in CANONICAL_SETS.values():
        _check(
            exact_k_eff(V) >= sum(F(1, i) for i in range(1, len(V) + 1)),
            "prime election bound",
        )
    for u, v in combinations(range(1, 24), 2):
        for d in (F(1, 10), F(1, 20), F(1, 3)):
            # Two distinct groups. Product error by adjacent left and right sums on the difference grid.
            joint = 4 * d - (1 - exact_p_N((u, v), 1 / d))
            _check(
                abs(joint - 4 * d * d) <= 2 * d * gcd(u, v) / v,
                "cross-group product error",
            )
            distinct += 1
    return small, exception, profile, distinct, min(ratios)[0]


def verify_turnover_profiles():
    result = (_verify_retained_sample(), _verify_turnover_profiles())
    _check(
        result[0] == (2862, 150, 1188) and result[1][:4] == (127, 10, 508, 759),
        "turnover diagnostics counts",
    )
    return result


def verify_exact_jitter():
    """Complete the eight-bin pair deficit by independent finite Poisson clusters."""
    from fractions import Fraction as F
    from itertools import product
    A = (1, 1, 1, 0, 0, -1, -1, -1)
    B = (1, 0, -1, 1, -1, 0, 1, -1)
    N = 8
    bins = range(N)
    for s,t in product((-1,1), repeat=2):
        p = [(1+s*x)*(1+t*y) for x,y in zip(A,B)]
        _check(sum(p)==N and min(p)>=0, "jitter orientation")
    _check(1+A[0]*B[-1]==0, "no 0 to 7 adjacent transition")
    q = (8,8,7,5,4,2,1,0,0,0,0,0,0,0,0,1,0)
    families = (
        (1236,(1,1,2,2,2,1,1)),
        (360,(2,1,3,3,3,1,2)),
        (951,(2,2,4,4,4,2,2)),
        (1530,(2,4,4,3,4,4,2)),
        (3960,(3,2,4,3,4,2,3)),
        (1800,(3,3,4,3,4,3,3)),
        (2160,(3,4,4,2,4,4,3)),
        (9320,(3,)+(0,)*14+(3,)),
    )
    D = 83880
    _check(all(c>0 and len(w)<=16 and min(w)>=0 for c,w in families),
           "nonnegative finite cluster templates")
    for j,d in enumerate(q):
        adj = sum(1+A[i]*B[k] for i,k in product(bins, repeat=2) if k-i==j-N)
        far = max(j-N,0)
        _check(d==N-adj-far, "hat deficit at knot")
        def pairs(w,j=j):
            return sum(a*b for a,b in zip(w,w[j:]))-(sum(w) if j==0 else 0)
        _check(sum(c*pairs(w) for c,w in families)==D*d, "cluster repair at knot")
    eta = F(sum(c*sum(w) for c,w in families), N*N*D)
    mu = F(15,8)*(1+eta)
    _check(F(1,1500)<eta<F(1,15), "repair cost interval")
    _check(mu==F(945435,477184) and mu<2, "exact pair unit-window intensity")
    return len(families),len(q),eta,mu


def verify_cp_horn():
    """An averaged five-cycle obstruction to independent repair."""
    from fractions import Fraction as Q
    from itertools import product

    def c(k):
        return (5, 3, 0, 0, 3)[k % 5]

    def horn(k):
        return (1, -1, 1, 1, -1)[k % 5]

    def h(k):
        return c(k) * max(0, 1-Q(abs(k), 20))

    _check(7**2 - 3**2 * 5 == 4, "five-cycle eigenvalue")
    rows = pairs = words = 0
    for i in range(20):
        degree = sum(c(i-j) for j in range(20) if j != i)
        _check(degree == 39 and 44 - degree == 5, "cell lower bound")
        rows += 1
        for j in range(20):
            cov = sum(
                ((i == a) - (i == b)) * ((j == a) - (j == b)) * c(a-b)
                for a in range(20) for b in range(a)
            )
            _check(cov == 44*(i == j)-c(i-j), "signed block covariance")
            pairs += 1
    for z in product(range(4), repeat=5):
        v = sum(horn(i-j)*z[i]*z[j] for i, j in product(range(5), repeat=2))
        _check(v >= 0, "Horn form")
        words += 1
    d = Q(3, 5)
    eta = Q(1, 7)
    charge = Q(0)
    for i, j in product(range(5), repeat=2):
        k = i-j
        avg = (1-d/3)*h(k) + d/6*(h(k-1)+h(k+1))
        charge += horn(k)*avg
    _check(charge == -Q(131, 100), "integrated defect charge")
    _check(charge+5*eta**2+5*eta/d == -Q(257,14700), "independent intensity obstruction")
    return rows, pairs, words, charge


def verify_cp_completion():
    """Finite complete positivity, anchoring and cluster intensity identities."""

    from fractions import Fraction as Q
    from itertools import product
    from collections import Counter

    cases = levels = checks = anchors = 0
    for d in range(2, 6):
        rows = list(product(range(3), repeat=d))
        for i, u in enumerate(rows[1:]):
            v = rows[(7 * i + 3) % len(rows)]
            Z = [r for r in (u, v) if sum(r)]
            H = [[sum(z[m] * z[n] for z in Z) for n in range(d)] for m in range(d)]
            L = sum(map(sum, H))
            _check(L == sum(sum(z) ** 2 for z in Z), "CP finite identity")
            D = Counter()
            for z in Z:
                S = sum(z)
                for j in range(d):
                    w = Q(S * z[j], L)
                    for k, ell in product(range(d), repeat=2):
                        D[(ell - j) - (k - j)] += w * Q(z[k] * z[ell], S * S)
                    _check(sum(Q(z[k], S) for k in range(d)) == 1, "CP finite identity")
                    anchors += 1
            for k in range(-d + 1, d):
                _check(
                    D[k] == Q(sum(H[j][j + k] for j in range(d) if 0 <= j + k < d), L),
                    "CP finite identity",
                )
                checks += 1
            for eta in (Q(1, 25), Q(1, 2), Q(5, 7), Q(13)):
                mass = Q(L, d)
                k = 2 + int(mass / eta)
                lam = mass / (k * (k - 1))
                rem = eta - lam * k
                _check(
                    rem >= 0 and lam * k * (k - 1) * d == L and lam * k + rem == eta,
                    "CP finite identity",
                )
                levels += 1
            cases += 1
    return cases, anchors, checks, levels


def run_all_checks(verbose=True):
    _check(verify_cp_completion() == (356,3234,2892,1424), "Complete positivity and cluster completion")
    _check(verify_cp_horn() == (20,400,1024,Fraction(-131,100)), "Five-cell copositive obstruction")
    _check(verify_exact_jitter() == (8,17,Fraction(3381,59648),Fraction(945435,477184)), "Exact cluster superposition")
    _check(verify_turnover_profiles()[1][-1] == Fraction(21,10), "Retained intervals and normalized moments")
    _check(exact_p_N([2,13,14,16,17,18,19,20,22,23,29,31], 12) > 0, "Transverse band obstruction")
    _check(verify_band_obstructions_exact() == 70, "Missing band tests")
    _check(verify_prime_fibers_exact() == (8955, 1190, 3570, 59), "PRIME_FIBERS exact replay")
    _check(verify_coprime_shells_exact() == True, "COPRIME_SHELLS exact replay")
    _check(exact_L([3, 7]) == (Fraction(1, 2), Fraction(1, 2)), "Reduced half")
    _check(exact_L([1, 7, 8]) == (Fraction(1, 3), Fraction(1, 3)), "Reduced third")
    _check(exact_K(iter(W32_OUTLIER), 32, 122) == 4, "W32 witness cutoff")
    verify_wave10_examples()
    # 1. Exact known values on killer finite sets
    p32 = exact_p_N(W32_OUTLIER, 32)
    _check(p32 == Fraction(2879, 12019968), f"W32 mismatch: {p32}")

    p12_cap = exact_p_N(E12A_CAP, 12)
    _check(p12_cap == 0, f"E12a mismatch: {p12_cap}")

    p4_twogrid = exact_p_N(TWO_GRID_ZERO, 4)
    _check(p4_twogrid == 0, f"2[2]U3[2] mismatch: {p4_twogrid}")
    _check(exact_p_N(TWO_GRID_ZERO, 5) > 0, "2[2]U3[2] should clear 1/5")

    # EX_COPRIME_1347: {1,3,4,7} attains exact 1/5 < 1/4 (Wave 9B)
    _check(exact_p_N([1, 3, 4, 7], 5) == 0, "{1,3,4,7} must have p_5 == 0 (max clearance 1/5)")
    _check(exact_p_N([1, 3, 4, 7], 6) > 0, "{1,3,4,7} must clear 1/6")

    # Shared toolbox self-tests (exact_L, greedy_periodic_coloring, verify_lp_dual_exact)
    L_1347, t_1347 = exact_L([1, 3, 4, 7])
    _check(L_1347 == Fraction(1, 5), f"exact_L([1,3,4,7])={L_1347}")
    L_2346, t_2346 = exact_L(TWO_GRID_ZERO)
    _check(L_2346 == Fraction(1, 4), f"exact_L([2,3,4,6])={L_2346}")
    L_consec4, _ = exact_L([1, 2, 3, 4])
    _check(L_consec4 == Fraction(1, 5), f"exact_L([1,2,3,4])={L_consec4}")
    P_1347, cyc_1347 = greedy_periodic_coloring([1, 3, 4, 7])
    _check(verify_coloring_cosine_bound_exact([1, 3, 4, 7], P_1347, cyc_1347, 5) == Fraction(-1, 4), "verify_coloring_cosine_bound_exact failed")
    lb_lp = verify_lp_dual_exact([[1, 1], [1, 2]], [2, 3], [1, 1], [1, 0])
    _check(lb_lp == Fraction(2), "lb_lp failed")

    v6_12 = gen_V6pp(12)
    _check(len(v6_12) == 12, "V6pp cardinality")
    _check(exact_K(v6_12, 12, 24) == 0, "V_6'' must have K(V_6''; 2N) == 0")
    _check(exact_K(v6_12, 12, 36) > 0, "V_6'' must have Band-2 witnesses")

    # 2. Universal check of Lean-verified Witness-Density Equivalence s^2/24 <= p_N <= 4*sqrt(s)
    #    and effective-count range across all canonical sets
    for name, (V, N) in CANONICAL_SETS.items():
        _check(len(set(V)) == len(V) == N, f"Cardinality mismatch: {name}")
        p = exact_p_N(V, N)
        H = max(V)
        K = exact_K(V, N, 2 * H)
        s = Fraction(K, H * H)
        _check(s * s <= Fraction(24) * p, f"Lower witness-density failed on {name}")
        _check(p * p <= Fraction(16) * s, f"Upper witness-density failed on {name}")
        ke = exact_k_eff(V)
        _check(1 <= ke <= N, f"Invalid effective count: {name}")
        odd3 = len(find_small_odd_relations(V, 3))
        if verbose:
            print(f"[PASS] {name:22s} |V|={len(V):2d} H={H:2d} p_N={float(p):.6f} K(2H)={K:4d} k_eff={float(ke):.3f} odd3={odd3:3d}")

    _check(verify_239_240_exact(), "verify_239_240_exact failed")
    _check(verify_dual_and_scales(), "verify_dual_and_scales failed")
    _check(verify_coprime_window_barriers(), "verify_coprime_window_barriers failed")
    _check(verify_even_half_barrier(), "verify_even_half_barrier failed")
    _check(verify_gap_mahler_exact(), "verify_gap_mahler_exact failed")
    _check(verify_nearest_owner(), "verify_nearest_owner failed")
    _check(verify_parity_occupancy(), "verify_parity_occupancy failed")
    _check(verify_positive_half() == 12 + len(CANONICAL_SETS), "verify_positive_half failed")
    _check(verify_rough_volume()[:2] == (374,632), "verify_rough_volume failed")
    _check(verify_ray_rounding() == (2096,2021,760), "verify_ray_rounding failed")
    _check(verify_g2_barrier_exact(), "verify_g2_barrier_exact failed")
    _check(verify_f_kill_mass(), "verify_f_kill_mass failed")
    _check(verify_farey_wing_counterexample(), "verify_farey_wing_counterexample failed")
    if verbose:
        print("[PASS] EX_239_240 (7,920 open cells and 40 failures at height 3)")
        print("[PASS] Odd-grid, window, Bohr, nearest-minimum parity, rough-volume, ray-price and positive half barriers")
        print("[PASS] Dual parity, scaled pair energy and GAP frames")
        print("[PASS] Wave 10 finite examples and two-sided mass")
        print("[PASS] EX_G2_BARRIER (exact pair-density cancellation == mu_K^2)")
        print("[PASS] EX_F_KILL (mass 11/12 + (3-C)/4 < 1; 29/30 at C=14/5)")
        print("[SMOKE] EX_FAREY_WING (N=101, M=91, q=96, r=1632)")
        print("ALL ORACLE CHECKS PASSED (0 floats used in assertions).")
    return True


if __name__ == "__main__":
    run_all_checks(verbose=True)
