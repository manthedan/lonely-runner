"""Wave 77D. Exact countable-chart collapse, threshold window, dilation void gap
and the injection barrier for the effective-cover constant."""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError as exc:
    if exc.name != "oracle":
        raise
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(ok, *context):
    if not ok:
        raise AssertionError(context)


MU = F(53, 100)
E0 = F(461, 10**5)
C_OLD = F(188, 125)
C_DIL = F(16049, 10000)
TARGET = F(81, 50)
HALF = F(1, 2)


def exp_floor(x: F, terms=28) -> F:
    """Taylor partial sum, a lower bound for exp(x) at x >= 0."""
    total, term = F(0), F(1)
    for k in range(terms):
        total += term
        term = term * x / F(k + 1)
    return total


def exp_neg_upper(x: F) -> F:
    """Upper bound for exp(-x) at x >= 0."""
    return 1 / exp_floor(x)


def four_power_floor(base: F, a, b):
    """base >= 4^(-a/b) for base > 0 and integers a >= 0, b > 0."""
    return base ** b * 4 ** a >= 1


def controls():
    check(oracle.exact_L([1, 3, 4, 7]) == (F(1, 5), F(1, 5)))
    for n in (5, 9, 14):
        check(oracle.exact_k_eff(list(range(1, n)))
              == sum(F(oracle.euler_phi(q), q) for q in range(1, n)))
    tested = 0
    for name, (V, N) in sorted(oracle.CANONICAL_SETS.items()):
        V = sorted(set(V))
        pV = oracle.exact_p_N(V, N)
        for size in (1, 2):
            for U in combinations(V[:8], size):
                U = list(U)
                pU = oracle.exact_p_N(U, N)
                # Union bound behind EC(c) => SP(c).
                check(pU >= 1 - F(2 * len(U), N), name, U)
                # Void budget: a remainder misses at most where V misses or S hits.
                rest = [v for v in V if v not in U]
                if rest:
                    check(oracle.exact_p_N(rest, N) <= pV + 1 - pU, name, U)
                tested += 1
    check(tested > 100)
    print(f"Oracle controls passed: {tested} union and void-budget cases")


def shepp():
    # 1-x >= 4^(-x) on [0,1/2], equality at both ends, false just above 1/2.
    for b in range(1, 61):
        for a in range(0, b // 2 + 1):
            check(four_power_floor(1 - F(a, b), a, b), a, b)
    check((1 - HALF) ** 2 * 4 == 1)
    for a, b in ((3, 5), (11, 20), (51, 100)):
        check(not four_power_floor(1 - F(a, b), a, b), a, b)
    # Product collapse on every family of up to four factors p=1-a/12.
    families = 0
    for size in (1, 2, 3, 4):
        for word in product(range(1, 12), repeat=size):
            if size == 4 and sum(word) % 5:
                continue
            p = [1 - F(a, 12) for a in word]
            heavy = [i for i in range(size) if p[i] < HALF]
            light = [i for i in range(size) if p[i] >= HALF]
            s = sum(F(a, 12) for a in word)
            check(len(heavy) < 2 * s)
            light_product = F(1)
            for i in light:
                light_product *= p[i]
            check(four_power_floor(light_product, sum(word[i] for i in light), 12))
            total = F(1)
            for value in p:
                total *= value
            heavy_product = F(1)
            for i in heavy:
                heavy_product *= p[i]
            check(total == light_product * heavy_product)
            families += 1
    # Heavy counts: |H| < 2*sum(1-p) <= 4 M_C.
    check(max(h for h in range(10) if F(h, 2) < 2 * F(1)) == 3)
    check(max(h for h in range(10) if F(h, 2) < 2 * HALF) == 1)
    # One heavy chart: light misses sum below 2 M_C - 1/2 < 1/2, and 4^(-1/2) = 1/2.
    check(HALF ** 2 * 4 == 1 and F(1, 4) * 4 == 1)
    # Light strip 1-2x >= 4^(-4x)/2 fails on [483/1000, 1/2] on cells of 1/1000.
    for k in range(483, 500):
        lhs = F(1000 - 2 * k, 500)
        check(lhs ** 250 * 4 ** (k + 1) < 1, k)
    check(F(36, 500) ** 250 * 4 ** 482 > 1)
    print(f"Countable-chart collapse passed: {families} factor families, strip cut 483/1000")


def anchor_ok(m, q):
    P = 1 - q
    return m - 1 >= HALF * P * P


def packing_ok(m, q):
    P = 1 - q
    b = m - MU
    if not 0 < b < 1:
        return True
    return m - 1 >= b * P - HALF * b * b + (m - 1) * E0 / MU


def threshold():
    check(C_OLD == F(1504, 1000) and 2 * C_OLD - 3 == F(1, 125))
    check(F(9, 100) ** 2 > 2 * C_OLD - 3)
    grid = [F(j, 24) for j in range(25)]
    for P in grid:
        check(1 + HALF * P * P + (1 - P) == F(3, 2) + HALF * (1 - P) ** 2)
        for b in grid:
            check(b * P - HALF * b * b <= HALF * P * P)
    s = 2 * C_DIL - 3
    check(s == F(2098, 10000))
    check(F(4581, 10000) ** 2 > s > F(4580, 10000) ** 2)
    P = F(5419, 10000)
    check(1 + HALF * P * P > F(114, 100))
    dil = [F(41, 100) * m + F(132761, 10**6) * m * m for m in (C_DIL, F(16050, 10000))]
    check(dil[0] < 1 < dil[1])
    # Step 8 of THM_EFFECTIVE_COVER: concave bound, positive at both ends of [3/2,1.504].
    def gap(M):
        return E0 - HALF * (1 + MU - M + E0 / MU) ** 2 - (M - F(3, 2))
    check(gap(F(3, 2)) > 0 and gap(C_OLD) > 0 and gap(F(15041, 10000)) < 0)
    print("Threshold window passed: q<4581/10000, P>5419/10000, m>114/100 at 16049/10000")


def face_law(cost: F, miss: F, K):
    hit = 1 - miss
    on = {1: (2 - cost) * hit, 2: (cost - 1) * hit}
    tail = (cost * cost - 2 * hit * (cost - 1)) / miss
    aK = tail / F(K * (K - 1))
    a1 = cost - K * aK
    off = {0: (1 - a1 - aK) * miss, 1: a1 * miss, K: aK * miss}
    return on, off


def law_moments(law):
    total = sum(law.values())
    mean = sum(k * w for k, w in law.items())
    fact = sum(k * (k - 1) * w for k, w in law.items())
    return total, mean, fact


def barrier():
    # EX_W77D_FACE_GAP: the Step 8 system with all single-gate count constraints.
    m, q = F(14941, 10000), F(1, 100)
    P = 1 - q
    check(anchor_ok(m, q) and packing_ok(m, q) and q > 0 and m >= 1)
    check(C_OLD < m + q == F(15041, 10000))
    b = m - MU
    check(b == F(9641, 10000) and HALF * P * P == F(9801, 20000) < m - 1)
    check(m - 1 - (b * P - HALF * b * b + (m - 1) * E0 / MU) > F(8, 10**5))
    on, off = face_law(m, q, 85)
    check(min(on.values()) >= 0 and min(off.values()) >= 0)
    t_on, mean_on, fact_on = law_moments(on)
    t_off, mean_off, fact_off = law_moments(off)
    check(t_on == P and t_off == q and t_on + t_off == 1)
    check(mean_on == m * P and mean_off == m * q)
    check(fact_on + fact_off == m * m)
    variance = fact_on + fact_off + m - m * m
    check(variance == m and min(on) >= 1)
    check(face_law(m, q, 84)[1][1] < 0)
    law = {k: on.get(k, 0) + off.get(k, 0) for k in set(on) | set(off)}
    for j in range(1, 90):
        check((j - m) * P <= sum((j - k) * w for k, w in law.items() if 1 <= k < j), j)
    # EX_W77D_POISSON_VOID: Poisson remainder in the dilation class, coupling dropped.
    m, q = F(63, 50), F(2837, 10000)
    P = 1 - q
    upper = exp_neg_upper(m)
    check(upper <= q and anchor_ok(m, q) and packing_ok(m, q))
    check(P == F(7163, 10000) and F(7163**2, 2 * 10**8) < F(26, 100) and m - MU == F(73, 100))
    check(m + q == F(15437, 10000) < C_DIL)
    check((3 - m) * P > (2 * m + HALF * m * m) * upper)
    # Count inequality on all sub-laws rho <= pi supported on k >= 1.
    cases = 0
    for weights in product(range(4), repeat=5):
        if sum(weights) != 3:
            continue
        pi = [F(w, 3) for w in weights]
        for cut in product(range(3), repeat=4):
            rho = [F(0)] + [pi[k] * F(cut[k - 1], 2) for k in range(1, 5)]
            mass = sum(rho)
            if not mass:
                continue
            mean = sum(k * rho[k] for k in range(5)) / F(mass)
            check(mean >= 1)
            for j in range(1, 7):
                check((j - mean) * mass <= sum((j - k) * pi[k] for k in range(1, min(j, 5))))
            cases += 1
    # Poisson marginal with the coupling: m+q >= 81/50 on cells of 1/2000.
    cells = 0
    for i in range(2000, 3240):
        lo, hi = F(i, 2000), F(i + 1, 2000)
        slack = lo - (TARGET - 1)
        root_ok = 2 * (hi - 1) <= slack * slack
        walk_ok = exp_neg_upper(lo) * (2 * hi + HALF * hi * hi) <= slack * (3 - hi)
        check(root_ok or walk_ok, i)
        cells += 1
    check(TARGET > C_DIL)
    # Exact-pair and packet thresholds against 16049/10000.
    check(F(19, 12) < C_DIL and F(8195, 5184) < C_DIL)
    check(F(15061, 10000) < F(159, 100) < C_DIL < F(809, 500) < F(13, 8))
    print(f"Injection barrier passed: {cases} count sub-laws, {cells} Poisson cells")


def regressions():
    # EX_W32A_SHEAR finite members: chart g[2N/5], block N^2+1+g[3N/5], g=N.
    for N in (10, 15, 20, 25):
        S = [N * j for j in range(1, 2 * N // 5 + 1)]
        W = [N * N + 1 + N * j for j in range(1, 3 * N // 5 + 1)]
        pS, pW = oracle.exact_p_N(S, N), oracle.exact_p_N(W, N)
        pV = oracle.exact_p_N(S + W, N)
        check(1 - pS <= F(2 * len(S), N))
        check(pW <= pV + 1 - pS)
        # Joint void is below half the product: no independent-layer lower bound.
        check(2 * pV < pS * pW, N)
    # EX_W35A_ADELIC_LATTICE_ND, n=2 frames, unit window, strip width m.
    for m in (F(5, 4), C_DIL, F(19, 10)):
        floor = m.numerator // m.denominator
        frac = m - floor
        # Identity frame: X = number of columns, mean m, factorial moment deficit.
        check(floor * (1 - frac) + (floor + 1) * frac == m)
        if floor == 1:
            check(2 * frac == 2 * (m - 1) < m * m)
        # Cusp frame diag(L,1/L), L>m: void given the frame is 1-m/L > 0.
        for L in (2 * m, 3 * m, m + 1):
            check(1 - m / F(L) > 0)
    print("Shear and adelic lattice screens passed")


def main():
    controls()
    shepp()
    threshold()
    barrier()
    regressions()
    print("Wave 77D exact replay passed")


if __name__ == "__main__":
    main()
