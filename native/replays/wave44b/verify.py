"""Wave 44B independent audit verifier for Wave 43D (zero floats, zero assert, -OB-safe)."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, isqrt
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
native = here.parents[1]
if not (native / "oracle.py").is_file():
    native = here.parent / "repo_ref" / "native"
sys.path.insert(0, str(native))
from oracle import exact_L, exact_p_N


def check(cond, msg):
    if not cond:
        raise ValueError(f"audit check failed: {msg}")


def find_primitive_logs(p, n):
    """Return discrete log map for F_p[X]/(f(X)) where X is primitive."""
    target = p**n - 1
    for coeffs in product(range(p), repeat=n):
        if not coeffs[0]:
            continue
        const = ((-1) ** n * coeffs[0]) % p
        if len({pow(const, i, p) for i in range(p - 1)}) != p - 1:
            continue
        cur = (1,) + (0,) * (n - 1)
        logs = {}
        while cur not in logs and any(cur):
            logs[cur] = len(logs)
            nxt = (0,) + cur[:-1]
            cur = tuple((b - cur[-1] * a) % p for a, b in zip(coeffs, nxt))
        if len(logs) == target and cur == (1,) + (0,) * (n - 1):
            return logs
    raise ValueError(f"no primitive polynomial for p={p}, n={n}")


def build_singer_or_bose(p, f, degree):
    q = p**f
    logs = find_primitive_logs(p, f * degree)
    elems = list(logs.keys())
    one, theta = elems[0], elems[1]
    zero = (0,) * len(one)
    step = (p ** (f * degree) - 1) // (q - 1)
    subfield = [zero] + elems[::step]
    check(len(subfield) == q, "subfield size")

    def vec_add(u, v):
        return tuple((a + b) % p for a, b in zip(u, v))

    if degree == 2:
        m = q * q - 1
        S = sorted(1 + logs[vec_add(theta, x)] for x in subfield)
        check(len(S) == q, "Bose size")
        return S, m
    m = q * q + q + 1
    S = sorted([1] + [1 + logs[vec_add(theta, x)] % m for x in subfield])
    check(len(S) == q + 1, "Singer size")
    return S, m


def build_ruzsa(p):
    g = next(i for i in range(2, p) if len({pow(i, j, p) for j in range(p - 1)}) == p - 1)
    m = p * (p - 1)
    S = [x for x in range(1, m + 1) if x % p == pow(g, x, p)]
    check(len(S) == p - 1, "Ruzsa size")
    return S, m


def min_dist_at(V, t):
    return min(abs(v * t - round(v * t)) for v in V)


def max_clearance_by_pair_sums(V):
    best, witness = F(0), F(0)
    for d in sorted({x + y for x in V for y in V}):
        for j in range(1, d // 2 + 1):
            z = d
            for v in V:
                r = (v * j) % d
                rem = min(r, d - r)
                if rem < z:
                    z = rem
                if z * best.denominator <= best.numerator * d:
                    break
            else:
                best, witness = F(z, d), F(j, d)
    return best, witness


def check_cyclic_sidon_and_cuts(name, S, m):
    k = len(S)
    diffs = [(x - y) % m for x in S for y in S if x != y]
    check(len(set(diffs)) == len(diffs) == k * (k - 1), f"{name} cyclic Sidon")
    check(0 not in diffs, f"{name} zero difference")
    B = sorted((v - 1) % m + 1 for v in S)
    gaps = [y - x for x, y in zip(B, B[1:] + [B[0] + m])]
    check(sum(gaps) == m and len(set(gaps)) == k, f"{name} distinct gaps summing to m")
    D = m // k
    check(k * (D + 1) > m, f"{name} strict LRC threshold k(D+1)>m")
    cut_count = sum(max(0, g - D) for g in gaps)
    check(2 * cut_count >= (k * k) // 4, f"{name} cut lower bound")
    enum_count = sum(all((v + j - 1) % m + 1 > D for v in B) for j in range(m))
    check(cut_count == enum_count, f"{name} cut count equals translation enumeration")
    # Verify witness t = 1/(M+D+1) for every qualifying translate, including 0 mod M -> M.
    t_cut = F(1, m + D + 1)
    target = F(D + 1, m + D + 1)
    check(target > F(1, k + 1), f"{name} target strictly above 1/(k+1)")
    for j in range(m):
        T = [(v + j - 1) % m + 1 for v in B]
        if min(T) > D:
            check(min_dist_at(T, t_cut) >= target, f"{name} cut witness failed")
    # Verify loss at most k*u when cutoff increases by u.
    for u in (1, 2, 5):
        cut_u = sum(max(0, g - D - u) for g in gaps)
        check(cut_count - cut_u <= k * u, f"{name} cutoff step loss")
    return B, cut_count


def audit_power_saving_arithmetic():
    # Exponent chain with e = 10^-90, r in {1,2,3,4} (since v_i > 0 implies r <= s-1 <= 4).
    eps = F(1, 10**90)
    err = F(1, 10**10)
    a = F(1, 10**5)
    tail = F(1, 2 * 10**10 * a)  # 1/(2Ha) = 5*10^-6
    check(tail == F(5, 10**6), "Fejer tail exact value")

    # Section 1: m = ceil(10 log k), 5mT <= h, 2^m > 5mT+1 (exponent check: 1-2e < 1-e and 10*ln2 > 6 > 1).
    check(1 - 2 * eps < 1 - eps, "cutoff exponent strictly below h exponent")
    # Section 2: r <= 4 gives 2(r+1) <= 10 < 11 (note r=5 would give 12 > 11).
    for r in range(1, 5):
        check(2 * (r + 1) <= 10 < 11, f"box packing factor at r={r}")
        check(3 * r + 1 <= 13 < 20, f"partial summation factor at r={r}")
        # X = r! H^r = O(k^r), Y = k^{r(1-3e)}, z = k^{1/100}: Case 1 exponent is 3re - 1/100 < 0.
        check(3 * r * eps < F(1, 100), f"Case 1 exponent negative at r={r}")
        # Rough harmonic sum constant: (r + 1/100) / (1/100) = 100r + 1 < 800.
        check(100 * r + 1 < 800, f"rough harmonic bound at r={r}")
        # k^2 b <= k^8 since b <= X = O(k^4) and d <= k^{2/100} = k^{1/50}.
        check(2 * (F(1, 100)) == F(1, 50), "z^2 = k^{1/50}")
        check(100 * F(1, 50) + (r + 1) <= 7 < 8, f"scaled coeff exponent at r={r}")
    # Pigeonhole exponents for <100 pivot bound: 100*(1/2)=50 > 2 + 5*9 = 47.
    check(100 * F(1, 2) > 2 + 5 * 9, "B_h multiset pigeonhole exponent gap")
    # Rough count constant: 10 * 100 * 800 = 800000 < 10^6.
    check(10 * 100 * 800 + 1 < 10**6, "rough count constant")
    # Average nonzero box count bound (using r <= 4 <= 5 and 2^s <= 32).
    lhs = 2 * 32 * (100**5) * ((11 * 10**10) ** 5) * 3 * 10**7 * eps
    check(lhs < err, "average nonzero relation count < 10^-10")

    # Section 3: upper and lower bounds for every s in 1..5.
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
    check(sum(F((-2) ** j, factorial(j)) for j in range(6)) - F(8, 10000) > F(1, 25),
          "blueprint Bonferroni bound")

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
        small_primes = [p for p in range(2, z + 1) if all(p % d != 0 for d in range(2, isqrt(p) + 1))]
        rough = [m for m in range(1, x + 1) if all(m % p != 0 for p in small_primes)]
        sum_r = sum(F(1, m) for m in rough)
        sum_s = sum(F(1, ell) for ell in range(1, z + 1))
        sum_all = sum(F(1, t) for t in range(1, x * z + 1))
        check(sum_r * sum_s <= sum_all, f"unique factorization inequality z={z}, x={x}")


def audit_cuts_edge_cases():
    # Exact minimum of sum |x_i - D| over k distinct integers equals floor(k^2/4).
    for k in range(2, 41):
        # Centered k consecutive integers around 0.
        lo = -(k // 2)
        vals = list(range(lo, lo + k))
        check(sum(abs(v) for v in vals) == (k * k) // 4, f"distinct deviation min k={k}")
        if k % 2 == 0:
            vals2 = list(range(lo + 1, lo + 1 + k))
            check(sum(abs(v) for v in vals2) == (k * k) // 4, f"distinct deviation min even alt k={k}")
    # Minimal cyclic Sidon set mod 4: {1, 2}.
    check_cyclic_sidon_and_cuts("tiny_m4", [1, 2], 4)
    # Minimal Singer mod 7: {1, 2, 4}.
    check_cyclic_sidon_and_cuts("tiny_m7", [1, 2, 4], 7)


def audit_prime_31_barrier():
    m = 31
    bad = [6, 8, 9, 14, 26, 30]
    sh7 = sorted((v - 7) % m for v in bad)
    sh1 = sorted((v - 2) % m + 1 for v in bad)
    # Verify cyclic difference set (31, 6, 1), multiplier 5 fixes bad, matches family(5,1,3)+7.
    singer5, m5 = build_singer_or_bose(5, 1, 3)
    check(m5 == m and sh7 == singer5, "bad is family(5,1,3)+7 mod 31")
    check(sorted((5 * v) % m for v in bad) == bad, "multiplier 5 fixes bad")
    check(0 not in [v % m for v in bad] and 0 not in sh7 and 0 not in sh1, "zero avoidance")
    diffs_bad = sorted((x - y) % m for x in bad for y in bad if x != y)
    check(diffs_bad == list(range(1, m)), "bad covers all nonzero residues mod 31 once")

    # Grid window check at radius 1/7 across ALL r = 0..30 (strict < and weak <=).
    def unit_hist(S):
        strict_c = Counter()
        for r in range(m):
            hits_strict = sum(min((r * v) % m, (-r * v) % m) * 7 < m for v in S)
            hits_weak = sum(min((r * v) % m, (-r * v) % m) * 7 <= m for v in S)
            check(hits_strict == hits_weak, "no exact 1/7 grid boundary")
            if r == 0:
                check(hits_strict == 6, "r=0 hits all 6")
            else:
                strict_c[hits_strict] += 1
        return dict(sorted(strict_c.items()))

    check(unit_hist(bad) == {1: 12, 2: 18}, "bad unit histogram")
    check(unit_hist(sh7) == {0: 6, 1: 8, 2: 10, 3: 4, 4: 2}, "sh7 unit histogram")
    check(unit_hist(sh1) == {0: 2, 1: 14, 2: 8, 3: 6}, "sh1 unit histogram")

    # Exact oracle verification on bad and sh7.
    L_bad, t_bad = exact_L(bad)
    p7_bad = exact_p_N(bad, 7)
    check(L_bad == F(3, 10) and t_bad == F(1, 20), f"exact_L(bad)={L_bad} at {t_bad}")
    check(p7_bad == F(425, 3822), f"exact_p_N(bad,7)={p7_bad}")
    L_sh7, t_sh7 = exact_L(sh7)
    p7_sh7 = exact_p_N(sh7, 7)
    check(L_sh7 == F(1, 4) and t_sh7 == F(1, 4), f"exact_L(sh7)={L_sh7} at {t_sh7}")
    check(p7_sh7 == F(13886, 107065), f"exact_p_N(sh7,7)={p7_sh7}")
    print(f"BARRIER_W43D_PRIME: bad L={L_bad} t={t_bad} p7={p7_bad}; sh7 L={L_sh7} p7={p7_sh7}")


def audit_fourth_moment_barrier():
    # Powers of two: Sidon + 2v - 3w + z = 0 on consecutive triples.
    pows = [2**i for i in range(20)]
    pair_sums = [pows[i] + pows[j] for i in range(len(pows)) for j in range(i, len(pows))]
    check(len(set(pair_sums)) == len(pair_sums), "powers of two Sidon")
    for i in range(len(pows) - 2):
        check(2 * pows[i] - 3 * pows[i + 1] + pows[i + 2] == 0, "consecutive triple relation")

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
    check(F(2 * 1000 * 999 * 998 * 997, 1001 * 1000**2) > F(1980, 1), "m4 >= 1980 at k=1000")


def audit_samples():
    prime_powers = [
        (2, 1), (3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2), (11, 1), (13, 1),
        (2, 4), (17, 1), (19, 1), (23, 1), (5, 2), (3, 3), (29, 1), (31, 1), (2, 5),
    ]
    check(len(prime_powers) == 18, "18 prime powers through 32")
    expected = {}
    for p, f in prime_powers:
        q = p**f
        S, mS = build_singer_or_bose(p, f, 3)
        check_cyclic_sidon_and_cuts(f"Singer_{q}", S, mS)
        bestS, tS = max_clearance_by_pair_sums(S)
        if q <= 7:
            oL, ot = exact_L(S)
            check(oL == bestS and min_dist_at(S, ot) == bestS, f"oracle.exact_L Singer_{q}")
        pS = exact_p_N(S, len(S) + 1)
        check(bestS == min_dist_at(S, tS) > F(1, len(S) + 1) and pS > 0, f"Singer_{q} strict LRC")
        if len(S) == 33:
            expected["Singer_33"] = bestS

        B, mB = build_singer_or_bose(p, f, 2)
        check_cyclic_sidon_and_cuts(f"Bose_{q}", B, mB)
        bestB, tB = max_clearance_by_pair_sums(B)
        if q <= 7:
            oL, ot = exact_L(B)
            check(oL == bestB and min_dist_at(B, ot) == bestB, f"oracle.exact_L Bose_{q}")
        pB = exact_p_N(B, len(B) + 1)
        check(bestB == min_dist_at(B, tB) > F(1, len(B) + 1) and pB > 0, f"Bose_{q} strict LRC")
        if len(B) == 32:
            expected["Bose_32"] = bestB

        if f == 1 and p >= 3:
            R, mR = build_ruzsa(p)
            check_cyclic_sidon_and_cuts(f"Ruzsa_{p}", R, mR)
            bestR, tR = max_clearance_by_pair_sums(R)
            if p <= 7:
                oL, ot = exact_L(R)
                check(oL == bestR and min_dist_at(R, ot) == bestR, f"oracle.exact_L Ruzsa_{p}")
            pR = exact_p_N(R, len(R) + 1)
            check(bestR == min_dist_at(R, tR) > F(1, len(R) + 1) and pR > 0, f"Ruzsa_{p} strict LRC")
            if len(R) == 30:
                expected["Ruzsa_30"] = bestR

    G = [1]
    for k in range(2, 26):
        diffs = {x - y for x in G for y in G}
        G.append(next(x for x in range(G[-1] + 1, 10000) if all(x - y not in diffs for y in G)))
        if k in (6, 10, 15, 20, 25):
            bestG, tG = max_clearance_by_pair_sums(G)
            if k == 6:
                oL, ot = exact_L(G)
                check(oL == bestG and min_dist_at(G, ot) == bestG, "oracle.exact_L greedy_6")
            pG = exact_p_N(G, k + 1)
            check(bestG == min_dist_at(G, tG) > F(1, k + 1) and pG > 0, f"greedy_{k} strict LRC")
            if k == 25:
                expected["greedy_25"] = bestG

    check(expected == {
        "Singer_33": F(82, 599),
        "Bose_32": F(73, 606),
        "Ruzsa_30": F(11, 86),
        "greedy_25": F(26, 193),
    }, f"top sample clearances mismatch: {expected}")
    print("THM_W43D_SAMPLE:", {k: str(v) for k, v in expected.items()})


def main():
    audit_power_saving_arithmetic()
    audit_cuts_edge_cases()
    audit_prime_31_barrier()
    audit_fourth_moment_barrier()
    audit_samples()
    print("Wave 44B independent audit passed")


if __name__ == "__main__":
    main()
