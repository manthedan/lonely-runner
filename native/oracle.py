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
                area = sum(max(0, min(y+T, b+r)-max(y, b-r)) for b in range(10))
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

    def integral(x, radius):
        n = x//1
        y = x-n
        return 2*n*radius + min(y, radius) + max(0, y-1+radius)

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
                    shift = T/N
                    inc = [(integral(F(j,N)+shift, r)-integral(F(j,N), r))/shift
                           for j in range(N)]
                    mass = sum(inc[j] for j in range(N) if gcd(j, Q) == 1)/N
                    if Q > 1 and max(T, r*N) < F(1, 2):
                        _check(mass == 0, 'Check failed: mass == 0')
                        silent += 1
                    if Q > 1:
                        _check(mass <= 6*r, 'Check failed: mass <= 6*r')
                    err = min(F(1,N), 2*r/T)
                    for e in mu:
                        _check(abs(sum(inc[::e])/N-2*r/e) <= err, 'Check failed: abs(sum(inc[::e])/N-2*r/e) <= err')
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


def run_all_checks(verbose=True):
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

    # EX_239_240: only the reported mass and cell count are available.
    # A mass below one contradicts a proposed strict lower bound of one
    # conditional on feasibility. Cell lengths need not be equal.
    mass = Fraction(239, 240)
    _check(1 - mass == Fraction(1, 240) > 0, "Partial-bin mass deficit")
    _check(verify_g2_barrier_exact(), "verify_g2_barrier_exact failed")
    _check(verify_f_kill_mass(), "verify_f_kill_mass failed")
    _check(verify_farey_wing_counterexample(), "verify_farey_wing_counterexample failed")
    if verbose:
        print("[SMOKE] EX_239_240 (mass deficit only, no interval-cell replay)")
        print("[PASS] Wave 10 finite examples and two-sided mass")
        print("[PASS] EX_G2_BARRIER (exact pair-density cancellation == mu_K^2)")
        print("[PASS] EX_F_KILL (mass 11/12 + (3-C)/4 < 1; 29/30 at C=14/5)")
        print("[SMOKE] EX_FAREY_WING (N=101, M=91, q=96, r=1632)")
        print("ALL ORACLE CHECKS PASSED (0 floats used in assertions).")
    return True


if __name__ == "__main__":
    run_all_checks(verbose=True)
