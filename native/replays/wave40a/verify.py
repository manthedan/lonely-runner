"""Wave 40A independent exact verifier for Wave 37A Phase 2.

Stdlib-only + native/oracle.py, -OB-safe (zero asserts), zero binary floats.
Verifies all 5 claims + OBJ_W37A_SHORT_RELATIONS, adversarial small-k &
pair-relation checks, the 108-weight three-window certificate, the pairwise
coprime B_5 construction, and the quadratic-height random threshold bounds.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, gcd, prod
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(
    0,
    str(
        next(
            p
            for p in (root.parent.parent, root.parent / "repo_ref/native")
            if (p / "oracle.py").is_file()
        )
    ),
)
from oracle import exact_L, exact_p_N, verify_lp_dual_exact


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def as_frac(x):
    return x[0] if isinstance(x, tuple) else x


def cubic_P(j):
    return (j - 1) * (j - 4) * (3 * j - 13)


def burst_T(j):
    return (j - 1) * (j - 4) + 2 if j >= 5 else 0


def pair_r3_contribution(V, R):
    k = len(V)
    total = 0
    for v, w in combinations(sorted(V), 2):
        h = max(v, w) // gcd(v, w)
        total += (k - 2) * 2 * (R // h)
    return total


def full_r3_small(V, R):
    """Exact R_3(V) by brute force for small R (incl. zero coordinates)."""
    total = 0
    for v, w, z in combinations(sorted(V), 3):
        for a in range(-R, R + 1):
            for b in range(-R, R + 1):
                if a == 0 and b == 0:
                    continue
                rem = -(a * v + b * w)
                if rem % z == 0:
                    c = rem // z
                    if abs(c) <= R:
                        total += 1
    return total


def audit_cubic_and_short_triples():
    # 1. Exact falling-factorial expansion & pointwise lower bound for P(j)
    for j in range(25):
        rhs = 3 * j * (j - 1) * (j - 2) - 19 * j * (j - 1) + 52 * j - 52
        require(cubic_P(j) == rhs, f"P(j) expansion mismatch at j={j}")
        lb = 8 * int(j not in (1, 4)) - 60 * int(j == 0)
        require(cubic_P(j) >= lb, f"P(j) bound failed at j={j}")
    # Tightness at j in {0, 1, 3, 4, 5}, strict growth margin at j >= 6
    for j in (0, 1, 3, 4, 5):
        require(cubic_P(j) == 8 * int(j not in (1, 4)) - 60 * int(j == 0), f"tightness {j}")
    require(cubic_P(2) == 14 and cubic_P(6) == 50, "P(2), P(6) values")

    # 2. Exact Step 2 difference inequality for nonnegative integers a, b, e
    for a, b, e in product(range(9), repeat=3):
        h_sum = int((a + e) not in (1, 4)) + int((b + e) not in (1, 4))
        d = abs(a - b)
        mid = d * (3 - d)
        rhs = 2 * (a + b) - a * (a - 1) - b * (b - 1) - 4 * a * b
        require(2 * h_sum >= mid >= rhs, f"diff bound failed at {(a, b, e)}")

    # 3. Negative controls for THM_W37A_CUBIC
    # (a) Non-integer A = B = 1/2 breaks D(3-D) >= 2(A+B)-(A)_2-(B)_2-4AB
    a_bad = b_bad = F(1, 2)
    d_bad = abs(a_bad - b_bad)
    rhs_bad = 2 * (a_bad + b_bad) - a_bad * (a_bad - 1) - b_bad * (b_bad - 1) - 4 * a_bad * b_bad
    require(d_bad * (3 - d_bad) < rhs_bad, "non-integer control should fail")
    # (b) j = 0 breaks T(j) = (j-1)(j-4) + 2*1_{j not in {1,4}}
    require(burst_T(0) == 0 and (0 - 1) * (0 - 4) + 2 == 6, "j=0 correction check")
    # (c) Single-time {1: 2/3, 4: 1/3} law has m=2, E(X)_2=4, E(X)_3=8 < 76/9, E[P(X)]=0
    m1 = F(2, 3) * 1 + F(1, 3) * 4
    m2 = F(2, 3) * 0 + F(1, 3) * 12
    m3 = F(2, 3) * 0 + F(1, 3) * 24
    ep_14 = F(2, 3) * cubic_P(1) + F(1, 3) * cubic_P(4)
    require((m1, m2, m3, ep_14) == (2, 4, 8, 0), "{1,4} law moments")
    require(F(76, 9) == 8 + F(4, 9) and m3 < F(76, 9), "cubic third-moment threshold")
    # Check process consequence arithmetic at m=2, u=1/3, E(A)_2=E(B)_2=E(AB)=1/9
    u = F(1, 3)
    ep_min = 8 * u - 2 * (u * u + u * u + 4 * u * u)
    require(ep_min == F(4, 3), "process E[P(X)] lower bound")
    require((ep_min + 19 * 4 - 52 * 2 + 52) / 3 == F(76, 9), "76/9 derivation")

    # 4. Steps 3-4: shift average, arc length < 1/2, pair error epsilon
    for N in (5, 6, 7, 10, 100):
        k = N - 1
        require(F(2, N) < F(1, 2), f"2/N < 1/2 failed at N={N}")
        require(F(2 * k, N) * (1 - F(2, N)) > F(1, 3), f"shift avg failed at N={N}")
    err = F(181, 180000)
    require(F(2, 2000) * (1 + F(1, 180)) == err, "epsilon identity")

    # 5. Steps 5-6: Fejer-squared normalization, tail bound, majorant mean
    for M in range(1, 31):
        c_m = M * M + 2 * sum(j * j for j in range(1, M))
        require(c_m == F(2 * M**3 + M, 3), f"C_M failed at M={M}")
        require(c_m > F(2 * M**3, 3), f"C_M lower bound failed at M={M}")
    require(F(1, 16 * 4**3) == F(1, 1024), "tail bound at M*delta=4")
    require(F(1, 5) + F(1, 1250) < F(1, 2), "majorant arc non-wrapping")
    r = F(251, 250) * F(1024, 1023)
    bound_e3 = 8 * r**3 * F(31, 30)
    require(bound_e3 < F(8391, 1000), "E(X)_3 coefficient bound")

    # 6. Step 7: cubic polynomial in s = 1/N in [0, 1/5] and exact LP dual
    for s in (F(0), F(1, 10), F(1, 7), F(1, 5)):
        q_lhs = (
            25173 * (1 - s) * (1 - 2 * s) * (1 - 3 * s)
            - 76000 * (1 - s) * (1 - 2 * s)
            + 104000 * (1 - s)
            - 52000
        )
        q_rhs = 1173 - 27038 * s + 124903 * s**2 - 151038 * s**3
        require(q_lhs == q_rhs, f"q(s) mismatch at s={s}")
    require(124903 < 5 * 27038, "linear loss dominates on [0, 1/5]")
    # Variables: (p_N, E[P(X)] + 52) >= 0
    rhs = [F(4, 3) - 12 * err + 52, -52 - F(1173, 1000) - 19 * err]
    lb = verify_lp_dual_exact([[60, 1], [0, -1]], rhs, [1, 0], [F(1, 60), F(1, 60)])
    require(lb == F(23249, 10800000) and lb > F(1, 500), "exact LP dual p_N bound")
    margin = lb - F(1, 500)

    # 7. Exact scaling invariance of OBJ_W37A_SHORT_RELATIONS (small R)
    v_base = [2, 3, 5, 11]
    v_scaled = [7 * x for x in v_base]
    require(full_r3_small(v_base, 4) == full_r3_small(v_scaled, 4), "scaling invariance")

    # 8. Small-k adversarial oracle checks (incl. a=0 pair-relation probe)
    probes = [
        ([1, 3, 4, 7], False),
        ([1, 2, 3, 4], False),
        ([1, 2, 3, 4, 5], False),
        ([1, 2, 10007, 20014], True),
    ]
    for V, expect_strict in probes:
        k = len(V)
        N = k + 1
        R = 2000 * N
        pair_r = pair_r3_contribution(V, R)
        thresh = F(comb(k, 3), 30)
        require(pair_r > thresh, f"{V} unexpectedly satisfied R_3 threshold")
        p_n = as_frac(exact_p_N(V, N))
        L_val = as_frac(exact_L(V))
        require((L_val > F(1, N)) == expect_strict, f"oracle L check failed for {V}")
        require((p_n > 0) == expect_strict, f"oracle p_N check failed for {V}")
    # Confirm [1,2,10007,20014] has 0 abc!=0 relations with sup <= 25 (pure a=0 probe)
    nz_count = 0
    for v, w, z in combinations([1, 2, 10007, 20014], 3):
        for a in range(-25, 26):
            if a == 0:
                continue
            for b in range(-25, 26):
                if b == 0:
                    continue
                rem = -(a * v + b * w)
                if rem != 0 and rem % z == 0 and abs(rem // z) <= 25:
                    nz_count += 1
    require(nz_count == 0, "pair probe should have 0 small abc!=0 relations")
    # Also confirm that for 4 <= k <= 8, binom(k,3)/30 < 2 forces R_3(V) = 0
    for k in range(4, 9):
        require(F(comb(k, 3), 30) < 2, f"small k={k} forces R_3=0")
    print(f"CUBIC & SHORT_TRIPLES OK: p_N >= {lb} (margin {margin} over 1/500)")


def audit_three_windows():
    rows = """00001 19 00013 1 00101 3 00104 3 00113 2 00121 3 00131 1 00201 1
    00301 1 01010 7 01013 4 01101 1 01110 1 02201 1 10010 3 10013 3""".split()
    law = Counter()
    seen = set()
    for x, w_str in zip(rows[::2], rows[1::2]):
        w = int(w_str)
        require(w > 0, "negative or zero weight")
        a, b, c, d, e = (int(ch) for ch in x)
        require((a, b, c, d, e) not in seen, f"duplicate input row {x}")
        seen.add((a, b, c, d, e))
        law[(a, b, c, d, e)] += w
        law[(d, c, b, a, e)] += w

    require(sum(law.values()) == 108, "total weight != 108")
    require(len(law) == 27 and min(law.values()) >= 1, "law support check")

    # Atom means & exact outer-square factorial second moment matrix (incl. diagonal)
    mu = [F(x, 3) for x in (1, 1, 1, 1, 4)]
    for i, mi in enumerate(mu):
        require(sum(w * x[i] for x, w in law.items()) == 108 * mi, f"mean {i}")
        for j, mj in enumerate(mu):
            fac2 = sum(w * x[i] * (x[j] - int(i == j)) for x, w in law.items())
            require(fac2 == 108 * mi * mj, f"fac2 {(i, j)}")

    # Adjacent 3-region laws, one-window count laws, positivity, and exact penalty 1/3
    left, right = Counter(), Counter()
    w_hists = [Counter(), Counter(), Counter()]
    costs = [0, 0, 0]
    for (a, b, c, d, e), w in law.items():
        left[(c, a, d + e)] += w
        right[(d, b, a + e)] += w
        for idx, z in enumerate((c + d + e, a + d + e, a + b + e)):
            require(z >= 1, "coverage failed")
            w_hists[idx][z] += w
            costs[idx] += w * burst_T(z)
    require(left == right, "adjacent 3-region laws differ")
    require(w_hists[0] == w_hists[1] == w_hists[2], "one-window laws differ")
    require(costs == [36, 36, 36], f"costs={costs}")

    # Confirm honest spatial non-stationarity caveat (4-region split differs)
    sub_l, sub_r = Counter(), Counter()
    for (a, b, c, d, e), w in law.items():
        sub_l[(c, a, d, e)] += w
        sub_r[(d, b, a, e)] += w
    require(sub_l != sub_r, "expected 4-region split to differ")

    # Verify sharp lower bound 1/3 via THM_W37A_TWO_TIME formula (u = 1/3, m = 2)
    u = F(1, 3)
    lower = (2 - 2) ** 2 + 2 * u - 3 * u * u
    require(lower == F(1, 3) == F(costs[0], 108), "sharp 1/3 attainment")
    print(f"THREE_WINDOWS OK: {len(law)} states, sum=108, Q={F(costs[0], 108)} (sharp)")


def audit_coprime_b5():
    # Induction check: for N >= 5, N^10 > 2000*N^2 and N^10 > 2*N^4
    require(5**8 > 2000 and 5**6 > 2, "induction base N=5")
    for k in (4, 5, 6, 7):
        N = k + 1
        v = [1]
        for _ in range(k - 1):
            v.append(N**10 * prod(v) + 1)
            require(v[-1] > 2000 * N * sum(v[:-1]), f"R_3 domination k={k}")
            require(v[-1] > 2 * N**3 * sum(v[:-1]), f"M=N^3 domination k={k}")
        require(
            all(gcd(x, y) == 1 for x, y in combinations(v, 2)),
            f"coprimality failed k={k}",
        )
    # Explicit B_5 enumeration for k = 4 (56 unordered 5-term sums with repetition)
    v4 = [1]
    for _ in range(3):
        v4.append(5**10 * prod(v4) + 1)
    all5 = list(combinations_with_replacement(v4, 5))
    sums5 = {sum(c) for c in all5}
    require(len(all5) == comb(8, 5) == 56 and len(sums5) == 56, "k=4 B_5 check")

    # Kernel radius validity for N >= 5: 1/N - 1/N^2 > 0, 1/N + 1/N^2 < 1/2
    require(F(1, 5) - F(1, 25) > 0 and F(1, 5) + F(1, 25) < F(1, 2), "kernel radii")

    # Exact Poisson(2) identity & limit bound
    for j in range(21):
        rhs = (j - 1) * (j - 4) + 2 - 2 * int(j == 1) - 2 * int(j == 4) - 6 * int(j == 0)
        require(burst_T(j) == rhs, f"Poisson identity failed at j={j}")
    require(6 + 4 + F(2 * 2**4, factorial(4)) == F(34, 3), "34/3 coefficient")
    e2_lb = sum(F(2**j, factorial(j)) for j in range(6))
    require(e2_lb == F(109, 15) and e2_lb > F(34, 5), "e^2 > 34/5")
    require(2 - F(34, 3) / F(34, 5) == F(1, 3), "limit > 1/3")
    print(f"COPRIME_B5 OK: k=4..7 verified, k=4 B_5=56/56, e^2 > {e2_lb} > 34/5")


def audit_quadratic_family():
    # 1. Cube boundary count (2d+1)^3 - (2d-1)^3 == 24d^2 + 2 <= 26d^2
    for d in range(1, 21):
        bnd = (2 * d + 1) ** 3 - (2 * d - 1) ** 3
        require(bnd == 24 * d * d + 2 and bnd <= 26 * d * d, f"bnd d={d}")

    # 2. Exact residue-pair count == d for ALL primitive (a,b,c) with sup norm d in 1..6 (incl. zeros)
    for d in range(1, 7):
        for a, b, c in product(range(-d, d + 1), repeat=3):
            if max(abs(a), abs(b), abs(c)) != d:
                continue
            if gcd(gcd(abs(a), abs(b)), abs(c)) != 1:
                continue
            if abs(c) == d:
                ca, cb = a, b
            elif abs(b) == d:
                ca, cb = a, c
            else:
                ca, cb = b, c
            cnt = sum(1 for x in range(d) for y in range(d) if (ca * x + cb * y) % d == 0)
            require(cnt == d, f"res pairs mismatch for {(a, b, c)}")

    # 3. Exact S_3-symmetry identity between unordered v<w<z and ordered distinct (v,w,z)
    pool = list(range(10, 16))
    R_test = 2
    sum_unord = 0
    cnt_unord = 0
    for v, w, z in combinations(pool, 3):
        cnt_unord += 1
        for a, b, c in product(range(-R_test, R_test + 1), repeat=3):
            if (a, b, c) != (0, 0, 0) and a * v + b * w + c * z == 0:
                sum_unord += 1
    sum_ord = 0
    cnt_ord = 0
    for v, w, z in product(pool, repeat=3):
        if len({v, w, z}) < 3:
            continue
        cnt_ord += 1
        for a, b, c in product(range(-R_test, R_test + 1), repeat=3):
            if (a, b, c) != (0, 0, 0) and a * v + b * w + c * z == 0:
                sum_ord += 1
    require(F(sum_unord, cnt_unord) == F(sum_ord, cnt_ord), "S_3 symmetry identity")

    # 4. Exact density & Markov bound for M >= 10^11 N^2, N >= 5
    require(F(10**11 * 5, 2000) >= 1, "M/d >= 1")
    require(6 * 5 * 4 >= F(6**3, 2), "M(M-1)(M-2) >= M^3/2 at M=6")
    exp_per_triple = F(208 * 2000**2, 10**11)
    require(exp_per_triple == F(104, 12500) and exp_per_triple < F(1, 60), "expected < 1/60")
    fail_prob = exp_per_triple / F(1, 30)
    require(fail_prob == F(156, 625) and fail_prob < F(1, 2), "Markov fail < 1/2")

    # 5. Five-term Sidon impossibility threshold: comb(k+4, 5) > 5 * 10^11 * (k+1)^2
    k_sidon = next(k for k in range(4, 50000) if comb(k + 4, 5) > 5 * 10**11 * (k + 1) ** 2)
    require(comb(k_sidon + 4, 5) > 5 * 10**11 * (k_sidon + 1) ** 2, "Sidon bound")
    print(f"QUADRATIC_FAMILY OK: E[R_3]/binom(k,3) <= {exp_per_triple}, fail < {fail_prob}, non-B_5 for k >= {k_sidon}")


audit_cubic_and_short_triples()
audit_three_windows()
audit_coprime_b5()
audit_quadratic_family()
print("WAVE 40A AUDIT VERIFICATION PASSED")
