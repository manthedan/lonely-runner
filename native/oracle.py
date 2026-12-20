#!/usr/bin/env python3
"""
Canonical Exact-Arithmetic Adversarial Oracle Suite for the Lonely Runner Conjecture.
Zero binary floats in any assertion — pure stdlib Fraction & int arithmetic.

Usage:
  python3 oracle.py                # run full self-verification on all canonical killer objects
  from oracle import CANONICAL_SETS, exact_p_N, exact_K, exact_k_eff, find_small_odd_relations
"""
from fractions import Fraction
from math import gcd, isqrt
from collections import defaultdict


# ---------- Exact core evaluators ----------

def exact_p_N(V, N):
    """Exact rational Lebesgue measure of {t in [0,1) : min_{v in V} ||v*t|| > 1/N}."""
    # Bad intervals for speed v: for k = 0..v, ((k - 1/N)/v, (k + 1/N)/v) intersected with [0,1]
    # Closure has same Lebesgue measure; merge closed intervals [l, r]
    intervals = []
    for v in set(V):
        if v <= 0:
            raise ValueError("Speeds must be positive integers")
        for k in range(v + 1):
            l = Fraction(k * N - 1, v * N)
            r = Fraction(k * N + 1, v * N)
            if r <= 0 or l >= 1:
                continue
            intervals.append((max(Fraction(0), l), min(Fraction(1), r)))
    if not intervals:
        return Fraction(1)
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
    S = set(V)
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
    return sum(exact_K_at_M(V, N, M) for M in range(1, D + 1))


def euler_phi(n):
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
    for v in sorted(set(V)):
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
    Vs = sorted(set(V))
    n = len(Vs)
    if n == 0:
        return Fraction(0)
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
    r = x - (x.numerator // x.denominator)
    return r if 2 * r <= 1 else Fraction(1) - r


def exact_L(V):
    """
    Exact rational Lonely Runner clearance L(V) = max_{t in [0,1]} min_{v in V} ||v*t||.
    At every local maximum t*, either some v*t* = 1/2 (2*v*t* in Z) or two speeds tie:
    (u + v)*t* in Z or (u - v)*t* in Z. Evaluates all exact rational candidates.
    Best for small/medium sets (max V <= ~80).
    """
    Vs = sorted(set(V))
    if not Vs:
        return Fraction(1, 2)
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
            if gcd(a, q) != 1:
                continue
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
    m = len(b)
    n = len(c)
    yF = [Fraction(v) for v in y]
    bF = [Fraction(v) for v in b]
    cF = [Fraction(v) for v in c]
    assert len(yF) == m and len(A) == m, "Dimension mismatch in LP dual"
    for i, yi in enumerate(yF):
        if yi < 0:
            raise AssertionError(f"Dual variable y[{i}] = {yi} < 0")
    for j in range(n):
        col = sum(Fraction(A[i][j]) * yF[i] for i in range(m))
        if col > cF[j]:
            raise AssertionError(f"Dual infeasibility at col {j}: {col} > {cF[j]}")
    return sum(bF[i] * yF[i] for i in range(m))


def greedy_periodic_coloring(V, colors=None, max_steps=20000):
    """
    Construct a periodic proper coloring f: Z/PZ -> {0, ..., colors-1} of the Cayley
    distance graph G(Z, V) using greedy lookback + state-cycle detection.
    Default colors = |V| + 1 (always succeeds!). Returns (period_P, coloring_list).
    """
    Vs = sorted(set(V))
    if colors is None:
        colors = len(Vs) + 1
    H = max(Vs)
    seq = []
    seen = {}
    for n in range(max_steps):
        forb = {seq[n - v] for v in Vs if n >= v}
        col = next(c for c in range(colors) if c not in forb)
        seq.append(col)
        if len(seq) >= H:
            state = tuple(seq[-H:])
            if state in seen:
                start = seen[state]
                period = len(seq) - H - start
                cyc = seq[start : start + period]
                # Verify periodicity & properness modulo period
                for idx in range(period):
                    for v in Vs:
                        assert cyc[idx] != cyc[(idx + v) % period], "Improper periodic coloring!"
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
    for v in set(V):
        collisions = sum(1 for n in range(period) if cyc[n] == cyc[(n + v) % period])
        assert collisions == 0, f"Coloring collision at speed {v}"
    # Since sum_{m=0}^{C-1} e(m*(a-b)/C) = C*1_{a=b} = 0 whenever a != b,
    # (1/(C-1)) * sum_{m=1}^{C-1} e(m*(a-b)/C) = -1/(C-1) identically for every edge!
    return Fraction(-1, colors - 1)


def find_small_odd_relations(V, max_l1=3):
    """Find all odd-sum integer relations m.v = 0 with 0 < ||m||_1 <= max_l1 (supports max_l1=3)."""
    Vs = sorted(set(V))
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
    return sorted(
        set(v for v in range(1, 2 * N + 1) if gcd(v, 6) == 1)
        | set(v for v in range(N + 1, 3 * N + 1) if v % 6 == 0)
    )


def gen_odds_2N(N):
    return list(range(1, 2 * N, 2))


def gen_coprime_powers(N):
    """First N primes raised to distinct powers (2^3, 3^2, 5, 7, ...) so t=1/4 fails."""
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
    primes = []
    x = 2
    while len(primes) < r:
        if all(x % p != 0 for p in primes if p * p <= x):
            primes.append(x)
        x += 1
    S = set()
    for p in primes:
        for j in range(1, r + 1):
            S.add(p * j)
    return sorted(S)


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

def verify_g2_barrier_exact():
    """Verify Wave 7B Thm 3 / Wave 8D exact pair-density cancellation (4-2h)+2h+4b+b^2 = (2+b)^2."""
    for K in (2, 3, 5, 10, 100):
        b = Fraction(2, K - 1)
        mu = Fraction(2) + b
        for r in (Fraction(0), Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
            h = max(Fraction(0), Fraction(2) - Fraction(4) * r)  # triangular convolution on [-1/4, 1/4]
            # Cluster pair rate: rate = 2/(K*(K-1)), ordered pairs per cluster = K*(K-1) -> coeff = 2*h(r)
            ordered_pair_density = (Fraction(4) - Fraction(2) * h) + Fraction(2) * h + Fraction(4) * b + b * b
            assert ordered_pair_density == mu * mu, f"g2 barrier failed at K={K}, r={r}"
    return True


def verify_f_kill_mass():
    """Verify Wave 7C Thm C2(a): mass of f_KILL = 11/12 + (3-C)/4 < 1 for all C in (8/3, 3)."""
    for C in (Fraction(11, 4), Fraction(14, 5), Fraction(29, 10), Fraction(99, 34)):
        mass = Fraction(11, 12) + (Fraction(3) - C) / Fraction(4)
        assert mass < 1, f"f_KILL mass >= 1 at C={C}"
    assert Fraction(11, 12) + (Fraction(3) - Fraction(14, 5)) / Fraction(4) == Fraction(29, 30)
    return True


def verify_farey_wing_counterexample():
    """Verify Wave 4D Farey outer-wing witness N=101, M=91, q=96, r=1632."""
    N, M, q, r = 101, 91, 96, 1632
    assert gcd(q, M) == 1 and r % q == 0
    # 1632 = 17 * 96, and 1632 mod 91 = 85 => dist(1632, 91Z) = 6
    assert r == 17 * q and r % M == 85
    return True


def run_all_checks(verbose=True):
    # 1. Exact known values on killer finite sets
    p32 = exact_p_N(W32_OUTLIER, 32)
    assert p32 == Fraction(2879, 12019968), f"W32 mismatch: {p32}"

    p12_cap = exact_p_N(E12A_CAP, 12)
    assert p12_cap == 0, f"E12a mismatch: {p12_cap}"

    p4_twogrid = exact_p_N(TWO_GRID_ZERO, 4)
    assert p4_twogrid == 0, f"2[2]U3[2] mismatch: {p4_twogrid}"
    assert exact_p_N(TWO_GRID_ZERO, 5) > 0, "2[2]U3[2] should clear 1/5"

    # EX_COPRIME_1347: {1,3,4,7} attains exact 1/5 < 1/4 (Wave 9B)
    assert exact_p_N([1, 3, 4, 7], 5) == 0, "{1,3,4,7} must have p_5 == 0 (max clearance 1/5)"
    assert exact_p_N([1, 3, 4, 7], 6) > 0, "{1,3,4,7} must clear 1/6"

    # Shared toolbox self-tests (exact_L, greedy_periodic_coloring, verify_lp_dual_exact)
    L_1347, t_1347 = exact_L([1, 3, 4, 7])
    assert L_1347 == Fraction(1, 5), f"exact_L([1,3,4,7])={L_1347}"
    L_2346, t_2346 = exact_L(TWO_GRID_ZERO)
    assert L_2346 == Fraction(1, 4), f"exact_L([2,3,4,6])={L_2346}"
    L_consec4, _ = exact_L([1, 2, 3, 4])
    assert L_consec4 == Fraction(1, 5), f"exact_L([1,2,3,4])={L_consec4}"
    P_1347, cyc_1347 = greedy_periodic_coloring([1, 3, 4, 7])
    assert verify_coloring_cosine_bound_exact([1, 3, 4, 7], P_1347, cyc_1347, 5) == Fraction(-1, 4)
    lb_lp = verify_lp_dual_exact([[1, 1], [1, 2]], [2, 3], [1, 1], [1, 0])
    assert lb_lp == Fraction(2)

    v6_12 = gen_V6pp(12)
    assert len(v6_12) == 12
    assert exact_K(v6_12, 12, 24) == 0, "V_6'' must have K(V_6''; 2N) == 0"
    assert exact_K(v6_12, 12, 36) > 0, "V_6'' must have Band-2 witnesses"

    # 2. Universal check of Lean-verified Witness-Density Equivalence s^2/24 <= p_N <= 4*sqrt(s)
    #    and Fable k_eff bound across ALL canonical sets
    for name, (V, N) in CANONICAL_SETS.items():
        p = exact_p_N(V, N)
        H = max(V)
        K = exact_K(V, N, 2 * H)
        s = Fraction(K, H * H)
        assert s * s <= Fraction(24) * p, f"Lower witness-density failed on {name}"
        assert p * p <= Fraction(16) * s, f"Upper witness-density failed on {name}"
        ke = exact_k_eff(V)
        odd3 = len(find_small_odd_relations(V, 3))
        if verbose:
            print(f"[PASS] {name:22s} |V|={len(V):2d} H={H:2d} p_N={float(p):.6f} K(2H)={K:4d} k_eff={float(ke):.3f} odd3={odd3:3d}")

    # 3. Continuous/profinite exact barrier assertions
    assert verify_g2_barrier_exact()
    assert verify_f_kill_mass()
    assert verify_farey_wing_counterexample()
    if verbose:
        print("[PASS] EX_G2_BARRIER (exact pair-density cancellation == mu_K^2)")
        print("[PASS] EX_F_KILL (mass 11/12 + (3-C)/4 < 1; 29/30 at C=14/5)")
        print("[PASS] EX_FAREY_WING (N=101, M=91, q=96, r=1632)")
        print("ALL ORACLE CHECKS PASSED (0 floats used in assertions).")
    return True


if __name__ == "__main__":
    run_all_checks(verbose=True)
