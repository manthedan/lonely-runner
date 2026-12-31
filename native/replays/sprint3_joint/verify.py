#!/usr/bin/env python3
"""Strict exact Fraction/int verifier for the Sprint 3 joint packet (blueprint.md).

Checks (zero binary floats, zero assert, stdlib + native/oracle.py):
  1. Oracle controls, exact C(n) and C_full(n) vs bitmask DP (n=3..128), F4==F6,
     exhaustive n=3..8 U0 decomposition (|E|+|B_e^odd| <= C(n)+|V|-n), and the
     budget-cap counterexample n=6, V=[1,13]\\{1}.
  2. Lemma 1 P2(x+y) (n=3..60, oracle.dist_to_int for n<=24), 3q-x > 5n/2 > H
     (and 3q-x <= 3n counterexample count = 571), 2n <= H, y in 4Z / 2+4Z / pure sz2,
     plus exact U0 cover counterexamples n=6, V=[1,13]\\{4,7} and n=8, V=[1,18]\\{3,7,8}.
  3. Lemma 2 (T5) and Lemma 3 (T_term) (n=3..96, oracle.dist_to_int for n<=24):
     M=1, R_y <= n/2, 2^omega <= sqrt(2n/3), G-coprime tail, 2/5 |B_o| RHS, and
     single-x 2/5 sharpness witness (t=19/50, prime x, F4).
  4. Lemma 4 pure size-2 S1/P2 edges & I_L x I_R (n=3..72, dist_to_int n<=22,
     5n/4 - 3/4 >= n equality at n=3), plus Lemma 5 AB strip dominance and 1B pairing
     (exhaustively n=3..120; raw AB = 14837, strip = 1252).
  5. Scalar survivor checks: 4 upper-revised Step 11 profiles killed (noting |V| sizes
     and T5 tie/non-kill), Remark E asymptotic density check, and exact n=1200
     (9/50, 2/25) survivor (exact (T1)-(T4) + actual finite subfamilies, 445 eligible,
     max |A|=322 certified by greedy + pair/singleton bound, misses P2 q=1634).
  6. Exact solver-free LP replay (explicit name -> (n, S, subset, free_G, value) bindings,
     complete enumeration including q=1 S1 row, oracle.verify_lp_dual_exact):
     - 22 preserved certs in lp_certs.json
     - 14 independent named certs in extra_certs.json (incl. n=17 AB gain 59/8->15/2
       and 75/11->7, F2(60)=103/4, F2(120)=53 paid/free, F1(120)=8829/158, F4 AB-only=80/3,
       F2/F5 A+T5 & A+S1B)
     - 14 family and 482 pair zero-gain AB ablation certs in extra_certs.json
     - Universal half-weight bound on (n,2n]\\2B_e, A_1=odd mults of 15, and
       A_1=odd mults of 3/{3,5} unit even covers.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
import json
from math import gcd, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
import oracle


def require(cond: bool, *msg) -> None:
    if not cond:
        raise RuntimeError(f"CHECK FAILED: {msg}")


def v2(k: int) -> int:
    require(k > 0, "v2 expects positive int", k)
    return (k & -k).bit_length() - 1


def G_set(n: int) -> set:
    return {w for w in range(n + 1, 2 * n + 1) if w % 8 == 0 and v2(w) % 2 == 1}


def is_free(w: int, n: int) -> bool:
    return n < w <= 2 * n and v2(w) >= 3 and v2(w) % 2 == 1


def in_strip(n: int, x: int, v: int) -> bool:
    return n < v <= n + x and 2 * v + x > 3 * n and v + 2 * x <= (9 * n) // 4


def lam_odd(x: int) -> F:
    y = x >> v2(x)
    val: F = F(1)
    d = 3
    while d * d <= y:
        if y % d == 0:
            val *= F(d - 1, d)
            while y % d == 0:
                y //= d
        d += 2
    if y > 1:
        val *= F(y - 1, y)
    return val


def odd_rad_omega(x: int) -> tuple:
    y = x >> v2(x)
    rad = 1
    om = 0
    d = 3
    while d * d <= y:
        if y % d == 0:
            rad *= d
            om += 1
            while y % d == 0:
                y //= d
        d += 2
    if y > 1:
        rad *= y
        om += 1
    return rad, om


def exact_c_2adic(n: int) -> int:
    return sum((n + (1 << r)) >> (r + 1) for r in range(1, n.bit_length(), 2))


def exact_c_full(n: int) -> int:
    tot = (n + 2) >> 2
    k = 1
    while (1 << (2 * k)) <= n:
        r = 2 * k
        tot += (n + (1 << r)) >> (r + 1)
        k += 1
    return tot


def brute_row(n: int, p: int, d: int) -> tuple:
    rad = (d - 1) // n
    return tuple(w for w in range(1, (9 * n) // 4 + 1) if (p * w + rad) % d <= 2 * rad)


def native_row(n: int, p: int, d: int) -> tuple:
    t: F = F(p, d)
    inv_n: F = F(1, n)
    return tuple(w for w in range(1, (9 * n) // 4 + 1) if oracle.dist_to_int(t * w) < inv_n)


def p2_row(n: int, q: int, r: int, direct: bool = False) -> set:
    a = pow(r, -1, q)
    row = brute_row(n, a, q)
    if direct:
        require(row == native_row(n, a, q), "P2 oracle mismatch", n, q, r)
    return set(row)


def s1_row(n: int, q: int, u: int, direct: bool = False) -> set:
    a = pow(-u, -1, q)
    row = brute_row(n, a * n + 1, n * q)
    if direct:
        require(row == native_row(n, a * n + 1, n * q), "S1 oracle mismatch", n, q, u)
    return set(row)


def a021(n: int) -> set:
    S = set()
    for x in range(1, n + 1):
        lam: F = prod((F(p - 1, p) for p in (3, 5, 7, 11, 13, 17) if x % p == 0), start=F(1))
        if lam <= F(81, 100):
            if x % 2 == 1 and 2 * x <= n:
                S.add(x)
            if x % 2 == 0 and v2(x) % 2 == 0 and (2 * x > n or F(10 * x) * lam <= F(3 * n)):
                S.add(x)
        elif v2(x) % 2 == 1 and 2 * x <= n and F(10 * x) * lam <= F(3 * n):
            S.add(x)
    return S


def families(n: int) -> dict:
    N = set(range(1, n + 1))
    odd = {x for x in N if x % 2 == 1 and 2 * x <= n}
    even = {x for x in N if x % 2 == 0 and v2(x) % 2 == 0}
    b = {w // 2 for w in G_set(n)}
    hi = {x for x in odd if 4 * x > n}
    s = a021(n)
    return {
        1: s,
        2: {x for x in odd if gcd(15, x) > 1} | b,
        3: s | {x for x in N if 4 * x > 3 * n and x % 4 == 2 and x // 2 not in s},
        4: odd | even,
        5: odd | b,
        6: odd | even,
        7: (odd - hi) | {2 * x for x in hi} | even,
    }


def is_full_cover(n: int, V: set) -> bool:
    if any(j not in V and 2 * j not in V for j in range(1, n + 1)):
        return False
    for q in range(1, 2 * n + 1):
        for a in range(q):
            if gcd(a, q) != 1:
                continue
            tests = [(a, q)]
            if q <= n:
                tests.append((a * n + 1, q * n))
                tests.append((a * 3 * n + 1, q * 3 * n))
            for p, d in tests:
                if V.isdisjoint(native_row(n, p, d)):
                    return False
    return True


def check_controls_and_budgets() -> None:
    require(oracle.verify_f_kill_mass() and oracle.verify_239_240_exact() and oracle.verify_g2_barrier_exact(),
            "oracle canonical checks")
    require(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), "EX_COPRIME_1347")
    for V, n in oracle.CANONICAL_SETS.values():
        require((oracle.exact_L(V)[0] <= F(1, n)) == (oracle.exact_p_N(V, n) == 0), "CANONICAL_SETS", n, V)

    require(exact_c_2adic(120) == 40 and exact_c_full(120) == 50, "n=120 chain caps")
    for n in range(3, 129):
        c2 = exact_c_2adic(n)
        cf = exact_c_full(n)
        low_m = full_m = 0
        for u in range(1, n + 1, 2):
            levels = (n // u).bit_length()
            legal = [m for m in range(1 << levels) if not (m & (m << 1))]
            low_m += max(sum((m >> j) & 1 for j in range(levels) if j + 1 < levels or j % 2 == 1) for m in legal)
            full_m += max(m.bit_count() for m in legal) if levels > 1 else 0
        require((low_m, full_m) == (c2, cf), "chain mask mismatch", n, c2, cf, low_m, full_m)
        require(3 * c2 <= n + 3 * n.bit_length() and 12 * cf <= 5 * n + 6 * n.bit_length() + 12, "caps", n)
        require(c2 <= cf, "c2<=cf", n)
        f4 = families(n)[4]
        f6 = families(n)[6]
        require(f4 == f6 and len(f4) == cf and len({x for x in f4 if 2 * x <= n}) == c2, "F4==F6 attains caps", n)
    # Chain error counterexample at n=4: |A_0|=1 > 4/6
    require(len({2}) == 1 and 3 * 1 > 2, "n=4 A0 counterexample")

    # Exhaustive U0 check (|V| <= n) for n=3..8
    cnt_u0 = 0
    for n in range(3, 9):
        H = (9 * n) // 4
        c2 = exact_c_2adic(n)
        cf = exact_c_full(n)
        for k in range(n + 1):
            for comb in combinations(range(1, H + 1), k):
                V = set(comb)
                if any(q not in V and 2 * q not in V for q in range(1, n + 1)):
                    continue
                S = set(range(1, n + 1)) - V
                A = {x for x in S if 2 * x <= n}
                B = S - A
                Be = {y for y in B if y % 2 == 0}
                Bo = B - Be
                Be_odd = {y for y in Be if v2(y) % 2 == 1}
                F_set = (set(range(1, n + 1)) - S) | {2 * y for y in B}
                E = {w for w in V if w > n} - {2 * y for y in B}
                require(len(F_set) == n - len(A) and len(V) == n - len(A) + len(E), n, V)
                require(len(E) + len(Be_odd) <= c2 + (k - n), n, V)
                require(len(A) + len(Be) <= cf and len(S) <= cf + len(Bo), n, V)
                cnt_u0 += 1
    require(cnt_u0 == 3121, "expected 3121 U0 sets", cnt_u0)

    # Budget-cap counterexample: n=6, V=[1,13]\{1} satisfies U0 and covers P,S1,S3 with |E|=7 > C(6)-1=1
    V_cap = set(range(1, 14)) - {1}
    require(is_full_cover(6, V_cap) and exact_c_2adic(6) == 2 and len({w for w in V_cap if w > 6}) == 7,
            "n=6 cap counterexample")
    # F4 == F6 -> 6 distinct families under 7 labels at n=60, 120
    for n in (60, 120):
        fams = families(n)
        require(fams[4] == fams[6] and len({frozenset(s) for s in fams.values()}) == 6, "6 distinct families", n)
    print(f"CHECK 1 PASSED: controls green; C(120)=40, C_full(120)=50; F4==F6 (6 distinct); U0 ({cnt_u0} sets n=3..8); cap cex n=6 |E|=7 vs 1")


def check_lemma1_p2_xy() -> None:
    total = sz2 = y4 = y2 = bad3q = direct_cnt = 0
    for n in range(3, 61):
        H = (9 * n) // 4
        direct = n <= 24
        require(2 * n <= H and (n != 3 or 2 * n == H), "2n <= H", n, H)
        for x in range(1, n // 2 + 1, 2):
            for y in range(n // 2 + 1, n + 1):
                if y % 2 != 0 or x + y <= n or gcd(x, y) != 1:
                    continue
                q = x + y
                require(n < q <= (3 * n) // 2 and q % 2 == 1 and 2 * (3 * q - x) > 5 * n and 5 * n > 2 * H,
                        "q range / 3q-x", n, x, y)
                if 3 * q - x <= 3 * n:
                    bad3q += 1
                full = p2_row(n, q, x, direct=direct)
                direct_cnt += int(direct)
                require({w for w in full if w <= n} == {x, y}, "low", n, x, y)
                high = {w for w in full if w > n}
                exp = {w for w in (q, q + x, 2 * q - x, 2 * q, 2 * q + x) if n < w <= H}
                require(high == exp and q + x == y + 2 * x <= 2 * n, "high", n, x, y)
                if y % 4 == 0:
                    y4 += 1
                    require(all(w > 2 * n or w % 4 != 0 for w in high), "4Z avoid", n, x, y)
                    require(all(not is_free(w, n) for w in high), "G avoid", n, x, y)
                else:
                    y2 += 1
                    require({w for w in high if w <= 2 * n and w % 4 == 0} == {y + 2 * x}, "2+4Z unique", n, x, y)
                if 2 * y + x > H:
                    sz2 += 1
                    require(high == {x + y, y + 2 * x}, "pure sz2", n, x, y)
                total += 1
    require(bad3q == 571 and 3 * (5 + 6) - 5 == 28 and 28 < 30, "bad3q check", bad3q)
    # Candidate vs selected hit counterexamples (U0 and full P,S1,S3 covers)
    V6 = set(range(1, 14)) - {4, 7}
    require(is_full_cover(6, V6) and p2_row(6, 11, 4, direct=True) == {4, 7, 11} and 7 not in V6,
            "n=6 high subseteq E1 cex")
    V8 = set(range(1, 19)) - {3, 7, 8}
    require(is_full_cover(8, V8) and p2_row(8, 11, 3, direct=True) == {3, 8, 11, 14} and 14 == 2 * 7 and 7 not in V8,
            "n=8 selected E1xE02 cex")
    print(f"CHECK 2 PASSED: Lemma 1 P2(x+y) ({total} pairs n=3..60, 4Z:{y4}, 2+4Z:{y2}, sz2:{sz2}, bad3q:{bad3q}, dist:{direct_cnt}); U0 cex n=6,8 green")


def check_lemma2_and_3_t5_term() -> None:
    t5_rows = term_rows = direct_cnt = 0
    for n in range(3, 97):
        H = (9 * n) // 4
        direct = n <= 24
        for y in range(n // 2 + 1, n + 1):
            if y % 2 != 0:
                continue
            rad, om = odd_rad_omega(y)
            require(2 * rad <= y <= n and 3 * (1 << (2 * om)) <= 4 * rad, "T5 radical", n, y)
            seen = set()
            cnt = 0
            for q in range((n + y + 1) | 1, 2 * n + 1, 2):
                if gcd(q, y) != 1:
                    continue
                full = p2_row(n, q, y, direct=direct)
                direct_cnt += int(direct)
                high = {w for w in full if w > n}
                exp = {w for w in (q - y, q, q + y) if n < w <= H}
                require({w for w in full if w <= n} == {y} and high == exp and all(w % 2 == 1 for w in high),
                        "T5 row", n, y, q)
                require(seen.isdisjoint(high), "T5 M=1", n, y, q)
                if 4 * y > 3 * n:
                    require(high == {q - y, q}, "T5 sz2", n, y, q)
                seen |= high
                cnt += 1
                t5_rows += 1
            lb: F = max(F(0), F(n - y, 2) * lam_odd(y) - F(cnt))
            require(3 * lb * lb <= 2 * n, "T5 count", n, y, cnt, lb)

        cf = exact_c_full(n)
        require(cf <= (5 * n) // 12 + n.bit_length() // 2 + 1, "C_full bound", n)
        for x in range(1, n // 2 + 1):
            seen = set()
            cnt = 0
            for q in range(2 * n - x + 1, 2 * n + 1):
                if gcd(q, x) != 1:
                    continue
                full = p2_row(n, q, x, direct=direct)
                direct_cnt += int(direct)
                high = {w for w in full if w > n}
                exp = {w for w in (q - x, q, q + x) if n < w <= H}
                require({w for w in full if w <= n} == {x} and high == exp and seen.isdisjoint(high),
                        "T_term row", n, x, q)
                for w in high:
                    if w % 2 == 0 and w <= 2 * n:
                        require(2 * n - 2 * x < w <= 2 * n and (x % 2 == 0 or gcd(w, x) == 1),
                                "T_term even", n, x, q, w)
                seen |= high
                cnt += 1
                term_rows += 1
            require(cnt == oracle.euler_phi(x), "phi", n, x, cnt)
            doubles = {w // 2 for w in seen if w % 2 == 0 and w <= 2 * n}
            exp_d = {y for y in range(n - x + 1, n + 1) if gcd(y, x) == 1} if x % 2 == 1 else set()
            require(doubles == exp_d, "exact bijection", n, x)
            if x % 2 == 1:
                K = (n.bit_length() - 1) // 4
                g_cop = sum(1 for w in range(2 * n - 2 * x + 1, 2 * n + 1) if is_free(w, n) and gcd(w, x) == 1)
                g_exc: F = max(F(0), F(g_cop) - F(x, 6) * lam_odd(x) - F(1))
                require(3 * g_exc * g_exc <= 2 * n * (K + 1) * (K + 1), "G tail", n, x)
                bo_rhs: F = F(5 * x, 6) * lam_odd(x) - F(exact_c_2adic(n))
                require(F(cnt - (exact_c_2adic(n) - 1) - g_cop) >= bo_rhs - g_exc, "Bo RHS", n, x)

    # Sharpness witness for single-x 2/5 relaxation: prime x=199, t=19/50, n=524, F4
    x_sh = 199
    n_sh = (50 * x_sh + 18) // 19
    S_sh = families(n_sh)[4]
    A_sh = {z for z in S_sh if 2 * z <= n_sh}
    twoB_sh = {2 * z for z in S_sh if 2 * z > n_sh}
    unforced = 0
    for q in range(2 * n_sh - x_sh + 1, 2 * n_sh + 1):
        if gcd(q, x_sh) == 1 and p2_row(n_sh, q, x_sh).isdisjoint(twoB_sh):
            unforced += 1
    require(x_sh in A_sh and unforced <= len(A_sh) - 1 and 5 * x_sh < 2 * n_sh, "2/5 sharpness witness")
    print(f"CHECK 3 PASSED: Lemma 2 (T5:{t5_rows}) & Lemma 3 (T_term:{term_rows}) M=1/G-tail n=3..96 (dist:{direct_cnt}); 2/5 sharp n={n_sh} x={x_sh} unforced={unforced}<=|A|-1={len(A_sh)-1}")


def check_lemma4_and_5() -> None:
    s1_cnt = p2_cnt = il_cnt = direct_cnt = 0
    ab_tot = ab_strip = b1_pair = b1_both = 0
    for n in range(3, 121):
        H = (9 * n) // 4
        if n <= 72:
            direct = n <= 22
            for x in range(1, n // 2 + 1):
                for v in range(H // 2 + 1, n + x + 1):
                    if gcd(v, x) != 1 or in_strip(n, x, v):
                        continue
                    require(s1_row(n, v - x, x, direct=direct) == {x, v, v + x} and v + x <= 2 * n, "S1 edge", n, x, v)
                    direct_cnt += int(direct)
                    s1_cnt += 1
                for q in range(H - x + 1, 2 * n + 1):
                    if gcd(q, x) != 1:
                        continue
                    require(p2_row(n, q, x, direct=direct) == {x, q - x, q} and n < q - x < q <= 2 * n, "P2 edge", n, x, q)
                    direct_cnt += int(direct)
                    p2_cnt += 1
            require(5 * n - 3 >= 4 * n and (n != 3 or 5 * n - 3 == 4 * n), "5n/4-3/4>=n", n)
            for v in range((9 * n) // 8 + 1, (5 * n) // 4 + 1):
                for u in range((3 * n) // 2 + 1, (13 * n) // 8 + 1):
                    if gcd(v, u) != 1:
                        continue
                    xd = u - v
                    require(n // 4 < xd <= n // 2 and not in_strip(n, xd, v), "ILxIR", n, v, u)
                    require(s1_row(n, v - xd, xd, direct=(n <= 20)) == {xd, v, u}, "ILxIR row", n, v, u)
                    il_cnt += 1

        # Lemma 5: AB strip dominance and 1B pairing exhaustively for n=3..120
        for y in range(n // 2 + 1, n + 1):
            if y % 2 != 0:
                continue
            for q in range(n - y + 1, n + 1):
                if gcd(q, y) != 1:
                    continue
                s1 = s1_row(n, q, y)
                require((2 * y in s1) == (q > 2 * (n - y) or y == n), "1B 2y hit", n, y, q)
                if 2 * y in s1:
                    continue
                v = y + q
                exp_s1 = {y, v, v + y} | ({2 * v} if 2 * v <= H else set())
                exp_p2 = {y, v, v + y} | ({v + 2 * y} if v + 2 * y <= H else set())
                require(s1 == exp_s1 and p2_row(n, v + y, y) == exp_p2, "1B pair", n, y, q)
                b1_pair += 1
                b1_both += int(len(s1) == 4 and len(exp_p2) == 4)
            for x in range(1, n // 2 + 1, 2):
                if x + y <= n or gcd(x, y) != 1:
                    continue
                v = x + y
                p2h = p2_row(n, v, x) - {x, y}
                s1h = s1_row(n, y, x) - {x}
                strip = in_strip(n, x, v)
                require((s1h - p2h) == ({v + 2 * x} if strip else set()), "AB strip", n, x, y, s1h, p2h)
                require({v, v + x} <= p2h and v + x <= 2 * n, "AB base pair", n, x, y)
                if strip:
                    require(v + 2 * x > 2 * n, "AB exceptional > 2n", n, x, y)
                    ab_strip += 1
                ab_tot += 1
    require((ab_tot, ab_strip, b1_pair, b1_both) == (14837, 1252, 14197, 1282), "Lemma 5 counts")
    print(f"CHECK 4 PASSED: Lemma 4 (S1:{s1_cnt}, P2:{p2_cnt}, ILxIR:{il_cnt}, dist:{direct_cnt}); Lemma 5 n=3..120 (AB:{ab_tot}, strip:{ab_strip}, 1B:{b1_pair}, both:{b1_both})")


def check_survivors() -> None:
    P_small = (3, 5, 7, 11, 13, 17)

    def part_lam(x: int) -> F:
        return prod((F(p - 1, p) for p in P_small if x % p == 0), start=F(1))

    res_021 = []
    for n, exp_v in ((200, 199), (1200, 1201), (10000, 9996)):
        S = set()
        for x in range(1, n + 1):
            rp: F = part_lam(x)
            rich = rp <= F(81, 100)
            if x > n // 2:
                if rich and x % 2 == 0 and v2(x) % 2 == 0:
                    S.add(x)
            elif x % 2 == 1:
                if rich:
                    S.add(x)
            elif v2(x) % 2 == int(not rich) and F(10 * x) * rp <= F(3 * n):
                S.add(x)
        A = {x for x in S if 2 * x <= n}
        A1 = sorted(x for x in A if x % 2 == 1)
        Be = sorted(y for y in S if 2 * y > n)
        require(n - len(A) + (21 * n) // 100 == exp_v, "0.21 |V|", n, len(A))
        best_t5, y_w = max((sum(1 for q in range((n + y + 1) | 1, 2 * n + 1, 2) if gcd(q, y) == 1), y) for y in Be[:15])
        best_term, x_w = max((oracle.euler_phi(x) - sum(1 for y in Be if y > n - x and gcd(y, x) == 1), x) for x in A1[-25:])
        require(F(best_term) > F(21, 100) * n, "0.21 term kill", n)
        require(F(best_t5) >= F(3, 20) * n and (n > 200 or F(best_t5) == F(3, 20) * n), "0.21 T5", n)
        res_021.append((n, exp_v, best_t5, y_w, best_term, x_w))

    n = 1200
    ref_fam = []
    for e1, e0 in ((F(1, 6), F(1, 12)), (F(1, 4), F(3, 40)), (F(1, 5), F(11, 100))):
        S = {x for x in range(1, n + 1) if v2(x) % 2 == 0 and ((x <= n // 2 and (x % 2 == 1 or F(x) <= F(2) * e1 * n)) or (x > n // 2 and x % 2 == 0))}
        Be = sorted(y for y in S if 2 * y > n)
        A1 = sorted(x for x in S if 2 * x <= n and x % 2 == 1)
        t5_v = sum(1 for q in range((n + Be[0] + 1) | 1, 2 * n + 1, 2) if gcd(q, Be[0]) == 1)
        term_v = oracle.euler_phi(A1[-1]) - sum(1 for y in Be if y > n - A1[-1] and gcd(y, A1[-1]) == 1)
        require(t5_v == 296 and term_v == 498 and F(term_v) > (e1 + e0) * n, "fam kill", e1, e0)
        require((F(t5_v) > e1 * n) == (e1 < F(1, 4)), "T5 kills only e1<1/4", e1)
        ref_fam.append((str(e1), str(e0), t5_v, term_v))

    # Remark E arithmetic bounds: 9/10 * 4/5 = 18/25, 18/25 * 48/100 = 0.3456, 9/10 * 48/100 = 0.432
    require(F(9, 10) * F(4, 5) * F(48, 100) == F(216, 625) and F(216, 625) > F(21, 100) + F(1, 12), "RemE 0.21 term")
    require(F(9, 10) * F(48, 100) == F(54, 125) and F(54, 125) > F(13, 40) + F(1, 12), "RemE all-odd term")
    require(F(1, 2) * F(49, 100) * F(9, 10) * F(4, 5) == F(441, 2500) and F(441, 2500) > F(3, 20), "RemE 0.21 T5")
    require(F(1, 2) * F(49, 100) * F(9, 10) == F(441, 2000) and F(441, 2000) > F(1, 5), "RemE all-odd T5")

    # New n=1200 (9/50, 2/25) scalar + finite subfamily survivor
    B = {w // 2 for w in G_set(n) if 5 * w > 6 * n and F(n - w // 2) * lam_odd(w // 2) <= F(432)}
    t5_max = max((sum(gcd(q, y) == 1 for q in range(n + y + 1, 2 * n + 1)), y) for y in B)
    require(len(B) == 77 and t5_max == (213, 772), "new B", len(B), t5_max)

    def slacks(x: int) -> dict:
        L: F = lam_odd(x)
        term_c = oracle.euler_phi(x) - sum(1 for y in B if y > n - x and (x % 2 == 0 or gcd(x, y) == 1))
        r = {"terminal": F(312 - term_c)}
        if x % 2 == 1:
            r["T1"] = F(312) - (F(1, 4) if x <= 400 else F(15, 64)) * n * L
            r["T2"] = F(528) - (F(5, 12) if x <= 400 else F(37, 96)) * n * L
            r["T3single"] = F(204) - F(200) * L
            r["T3both"] = F(408) - F(400) * L
        else:
            r["T4hi"] = F(312) - F(200) * L
            r["T4term"] = F(216) - F(x, 2) * L
            r["T4prefix"] = F(216) - F(2100 - x, 12) * L
        return r

    eligible = {x for x in range(1, 601) if 2 * x not in B and min(slacks(x).values()) >= F(0)}
    A = set()
    for x in sorted(eligible, reverse=True):
        if 2 * x not in A:
            A.add(x)
    pending = set(eligible)
    ub = 0
    while pending:
        x = min(pending)
        pending -= {x, 2 * x}
        ub += 1
    require(len(eligible) == 445 and len(A) == ub == 322, "new A", len(eligible), len(A), ub)
    require(sum(x % 2 for x in A) == 199 and sum(x % 2 == 0 for x in A) == 123, "new A parity")

    K = (n.bit_length() - 1) // 4
    min_sl = {}
    for x in sorted(A):
        for k, s in slacks(x).items():
            min_sl[k] = min(min_sl.get(k, (F(10000), 0)), (s, x))
        D = [v for v in range(n + 1, 2 * n + 1) if gcd(v, x) == 1]
        if x % 2 == 1:
            strip = {v for v in D if in_strip(n, x, v)}
            t1 = [v for v in D if v % 4 == 2 and (v not in strip or (v // 2 + x) % 4 != 2)]
            t2 = [v for v in D if (v % 4 == 2 and v not in strip) or (2 <= v2(v) <= 2 * K and v2(v) % 2 == 0)]
            t3 = [sum(v % 4 == r and 2 <= v2(v + s * x) <= 2 * K and v2(v + s * x) % 2 == 0 for v in D)
                  for r in (1, 3) for s in (-1, 1) if (r + s * x) % 4 == 0]
            require(len(t1) <= 312 and len(t2) <= 528 and max(t3) <= 204 and sum(t3) <= 408, "finite T1-T3", x)
        else:
            require(len(D) <= 3 * 312 and sum(q > 2 * n - x for q in D) <= 216, "finite T4", x)
            if 4 * x <= n:
                require(sum(8 * q > 9 * n + 4 * x for q in D) <= 3 * 216, "finite T4odd", x)
    require(min_sl["terminal"] == (F(1), 549) and min_sl["T4term"] == (F(0), 436), "slack witnesses", min_sl)
    E = set(range(1201, 1633, 2)) | set(range(2402, 2593, 2))
    V = (set(range(1, 1201)) - (A | B)) | {2 * y for y in B} | E
    require(len(E) == 312 and len(V) == 1190 and max(V) <= 2700 and all(q in V or 2 * q in V for q in range(1, 1201)), "new V")
    missed = native_row(n, 1, 1634)
    require(missed == (1, 1633, 1634, 1635) and V.isdisjoint(missed), "missed q=1634")
    print(f"CHECK 5 PASSED: 4 upper-revised survivors killed (0.21:{res_021}; fam:{ref_fam}); RemE ok; new n=1200 (9/50,2/25) |B|={len(B)} elig=445 max|A|=322 (199o/123e) |V|=1190 misses q=1634")


_DIRECT_CACHE = {}


def direct_enum(n: int) -> dict:
    if n in _DIRECT_CACHE:
        return _DIRECT_CACHE[n]
    data = defaultdict(dict)
    tests = Counter()
    for q in range(1, 2 * n + 1):
        for a in range(q):
            if gcd(q, a) != 1:
                continue
            p, d = (n * a + 1, n * q) if q <= n else (a, q)
            row = brute_row(n, p, d)
            if n <= 24 or (a in (0, 1, q - 1) and q % 13 == 1):
                require(row == native_row(n, p, d), "direct oracle", n, q, a)
            lo = tuple(i for i in row if i <= n)
            hi = row[len(lo):]
            if q <= n:
                require(len(lo) == 1 and (a * lo[0] + 1) % q == 0, "S1 tag", n, q, a, row)
                tag = ("S1", q, lo[0])
            else:
                require(len(lo) in (1, 2) and (a * lo[0]) % q in (1, q - 1), "P2 tag", n, q, a, row)
                tag = ("P2", q, lo[0], lo)
            tests[tag[0]] += 1
            require(data[lo].setdefault(tag, hi) == hi, "P2 sign clash", n, tag)
    if n == 17:
        require(tests == {"S1": 96, "P2": 264} and sum(map(len, data.values())) == 228, "enum 17")
    elif n == 60:
        require(tests == {"S1": 1102, "P2": 3284} and sum(map(len, data.values())) == 2744, "enum 60")
    elif n == 120:
        require(tests == {"S1": 4386, "P2": 13158} and sum(map(len, data.values())) == 10965, "enum 120")
    _DIRECT_CACHE[n] = data
    return data


def residual_rows(n: int, S: set) -> tuple:
    require(S <= set(range(1, n + 1)) and S.isdisjoint({2 * i for i in S}), "S double-free", n)
    forced = {2 * i for i in S if 2 * i > n}
    cols = sorted(set(range(n + 1, (9 * n) // 4 + 1)) - forced)
    D = direct_enum(n)
    R = {}
    Ss = sorted(S)
    for idx, u in enumerate(Ss):
        for lo in [(u,)] + [(u, v) for v in Ss[idx + 1:]]:
            for tag, hi in D.get(lo, {}).items():
                if not forced.isdisjoint(hi):
                    continue
                key = "".join("A" if 2 * i <= n else "B" for i in lo)
                require(key in ("A", "B", "AB", "BB") and bool(hi), "row key", n, tag, key)
                R[tag] = (key, hi)
    return cols, R


def filter_rows(R: dict, subset: str) -> dict:
    if subset == "ALL":
        return {t: ws for t, (_, ws) in R.items()}
    if subset == "1A":
        return {t: ws for t, (k, ws) in R.items() if k == "A"}
    if subset == "1A+1B":
        return {t: ws for t, (k, ws) in R.items() if k in ("A", "B")}
    if subset == "noAB":
        return {t: ws for t, (k, ws) in R.items() if k != "AB"}
    if subset == "AB":
        return {t: ws for t, (k, ws) in R.items() if k == "AB"}
    if subset == "A+T5":
        return {t: ws for t, (k, ws) in R.items() if k == "A" or (k == "B" and t[0] == "P2")}
    if subset == "A+S1B":
        return {t: ws for t, (k, ws) in R.items() if k == "A" or (k == "B" and t[0] == "S1")}
    raise RuntimeError(f"Unknown subset {subset}")


def parse_tag(tag_list: list) -> tuple:
    if tag_list[0] == "P2":
        return ("P2", tag_list[1], tag_list[2], tuple(tag_list[3]))
    return tuple(tag_list)


def verify_pair_cert(cols: list, rows: dict, X_in: list, Y_in: list, free: set, dual_rows=None) -> F:
    X = {w: F(t) for w, t in X_in}
    Y = {parse_tag(t): F(v) for t, v in Y_in}
    require(len(X) == len(X_in) and len(Y) == len(Y_in), "dup LP entries")
    require(set(X) <= set(cols) and all(F(0) < t <= F(1) for t in X.values()), "primal domain")
    check_y = rows if dual_rows is None else dual_rows
    require(set(Y) <= set(check_y) and all(t > F(0) for t in Y.values()), "dual domain")
    for ws in rows.values():
        require(sum((X.get(w, F(0)) for w in ws), F(0)) >= F(1), "primal unhit", ws)
    p: F = sum((t for w, t in X.items() if w not in free), F(0))
    supp = [[1 if w in rows[r] else 0 for w in cols] for r in Y]
    cost = [0 if w in free else 1 for w in cols]
    d: F = oracle.verify_lp_dual_exact(supp, [1] * len(Y), cost, list(Y.values()))
    require(p == d, "primal != dual", p, d)
    return d


def check_lp_and_counterexamples() -> None:
    f60, f120 = families(60), families(120)
    a0_60 = {i for i in range(1, 31) if v2(i) % 2 == 1}
    a0_120 = {i for i in range(1, 61) if v2(i) % 2 == 1}
    s3_120 = {i for i in range(1, 121) if (i % 3 == 0 and (i <= 60 or i % 2 == 0) and v2(i) % 2 == 0) or (i % 3 != 0 and v2(i) % 2 == 1)}

    exp_22 = {
        "F4_Opus_hard_n60": (60, f60[4], "ALL", False, F(55, 2)),
        "A0_lo_only_n60": (60, a0_60, "ALL", False, F(15)),
        "F4_Opus_hard_n120": (120, f120[4], "ALL", False, F(55)),
        "F5_AllOdd_G2_1A_n120": (120, f120[5], "1A", False, F(50)),
        "F5_AllOdd_G2_1A1B_n120": (120, f120[5], "1A+1B", False, F(55)),
        "F2_35sm_G2_1A_n120": (120, f120[2], "1A", False, F(46)),
        "F2_35sm_G2_1A1B_n120": (120, f120[2], "1A+1B", False, F(53)),
        "F7_Sat512_hi_n120": (120, f120[7], "ALL", False, F(46)),
        "S_div3_maxA_n120": (120, s3_120, "ALL", False, F(40)),
        "A1_div3_n120": (120, set(range(3, 61, 6)), "ALL", False, F(40)),
        "A1_div35_n120": (120, {x for x in range(1, 61, 2) if gcd(15, x) > 1}, "ALL", False, F(56)),
        "A0_lo_only_n120": (120, a0_120, "ALL", False, F(30)),
        "A1_45_plus_A0_n120": (120, a0_120 | {45}, "ALL", False, F(40)),
        "pair_41_n120_noG": (120, {41}, "ALL", True, F(36)),
        "pair_80_n120_noG": (120, {80}, "ALL", True, F(16)),
        "pair_41_80_n120_noG": (120, {41, 80}, "ALL", True, F(45)),
        "pair_41_80_noAB_n120": (120, {41, 80}, "noAB", True, F(45)),
        "pair_76_n120_noG": (120, {76}, "ALL", True, F(21)),
        "pair_41_76_n120_noG": (120, {41, 76}, "ALL", True, F(45)),
        "pair_64_n120_noG": (120, {64}, "ALL", True, F(28)),
        "pair_41_64_n120_noG": (120, {41, 64}, "ALL", True, F(43)),
        "F1_021_surv_n120_noG": (120, f120[1], "ALL", True, F(53)),
    }
    certs_22 = json.loads((HERE / "lp_certs.json").read_text(encoding="utf-8"))
    require(len(certs_22) == 22, "22 preserved certs")
    rcache = {}

    def get_res(n: int, S: set):
        k = (n, tuple(sorted(S)))
        if k not in rcache:
            rcache[k] = residual_rows(n, S)
        return rcache[k]

    for z in certs_22:
        n, S, sub, fg, val = exp_22.pop(z["name"])
        require((z["n"], z["S"], z["subset"], z["free_G"], F(z["value"])) == (n, sorted(S), sub, fg, val), z["name"])
        require(all(x % 2 == 0 for x in S if 2 * x > n), "Bo empty", z["name"])
        cols, R = get_res(n, S)
        d = verify_pair_cert(cols, filter_rows(R, sub), z["X"], z["Y"], G_set(n) if fg else set())
        require(d == val, z["name"], d, val)
    require(not exp_22, "missing 22 certs")

    # 14 independent named certs + 14 family + 482 pair ablations
    extra = json.loads((HERE / "extra_certs.json").read_text(encoding="utf-8"))
    S17 = {1, 4, 5, 6, 7, 16}
    exp_named = {
        "n17_AB_1A+1B_paid": (17, S17, "1A+1B", False, F(59, 8)),
        "n17_AB_ALL_paid": (17, S17, "ALL", False, F(15, 2)),
        "n17_AB_1A+1B_freeG": (17, S17, "1A+1B", True, F(75, 11)),
        "n17_AB_ALL_freeG": (17, S17, "ALL", True, F(7)),
        "F2_n60_ALL_paid": (60, f60[2], "ALL", False, F(103, 4)),
        "F2_n60_1A1B_paid": (60, f60[2], "1A+1B", False, F(103, 4)),
        "F2_n120_ALL_paid": (120, f120[2], "ALL", False, F(53)),
        "F2_n120_ALL_freeG": (120, f120[2], "ALL", True, F(53)),
        "F1_n120_ALL_paid": (120, f120[1], "ALL", False, F(8829, 158)),
        "F4_n120_ABonly_paid": (120, f120[4], "AB", False, F(80, 3)),
        "F2_n120_A_T5_paid": (120, f120[2], "A+T5", False, F(53)),
        "F2_n120_A_S1B_paid": (120, f120[2], "A+S1B", False, F(53)),
        "F5_n120_A_T5_paid": (120, f120[5], "A+T5", False, F(55)),
        "F5_n120_A_S1B_paid": (120, f120[5], "A+S1B", False, F(55)),
    }
    require(len(extra["named"]) == 14, "14 named extra certs")
    for z in extra["named"]:
        name = z["name"]
        n, S, sub, fg, val = exp_named.pop(name)
        require((z["n"], z["S"], z["subset"], z["free_G"], F(z["value"])) == (n, sorted(S), sub, fg, val), name)
        cols, R = get_res(n, S)
        rows = filter_rows(R, sub)
        d = verify_pair_cert(cols, rows, z["X"], z["Y"], G_set(n) if fg else set())
        require(d == val, name, d, val)
        if name in ("n17_AB_ALL_paid", "n17_AB_ALL_freeG"):
            ab_duals = [(parse_tag(t), v) for t, v in z["Y"] if R[parse_tag(t)][0] == "AB"]
            require(ab_duals == [(("P2", 23, 7, (7, 16)), "1")], "n=17 AB dual", name, ab_duals)
    require(not exp_named, "missing extra named certs")
    require(native_row(17, pow(7, -1, 23), 23) == (7, 16, 23, 30), "n=17 P2(23,7)")
    require(native_row(17, 17 * pow(-7, -1, 16) + 1, 17 * 16) == (7, 23, 30, 37), "n=17 S1(16,7)")
    require(G_set(17) == {24, 32} and (G_set(17) - {32}) == {24} and in_strip(17, 7, 23), "n=17 strip & G")

    # Family zero-gain AB ablations
    exp_fam_vals = {
        (60, "F1"): F(53, 2), (60, "F2"): F(103, 4), (60, "F3"): F(51, 2), (60, "F4"): F(55, 2),
        (60, "F5"): F(55, 2), (60, "F6"): F(55, 2), (60, "F7"): F(45, 2),
        (120, "F1"): F(8829, 158), (120, "F2"): F(53), (120, "F3"): F(54), (120, "F4"): F(55),
        (120, "F5"): F(55), (120, "F6"): F(55), (120, "F7"): F(46),
    }
    require(len(extra["ablation_families"]) == 14, "14 family ablations")
    for z in extra["ablation_families"]:
        n = z["n"]
        fam = z["family"]
        S = (f60 if n == 60 else f120)[int(fam[1:])]
        cols, R = get_res(n, S)
        base = filter_rows(R, "1A+1B")
        aug = {t: ws for t, (k, ws) in R.items() if k in ("A", "B", "AB")}
        require(len(base) == z["base_rows"] and len(aug) - len(base) == z["ab_rows"], "fam counts", n, fam)
        d = verify_pair_cert(cols, aug, z["X"], z["Y"], set(), dual_rows=base)
        require(d == exp_fam_vals.pop((n, fam)), "fam val", n, fam, d)
    require(not exp_fam_vals, "missing fam ablations")

    # Pair zero-gain AB ablations: 95 at n=60, 146 at n=120, both paid and free_G
    pair_map = {(z["n"], z["x"], z["y"], z["free_G"]): z for z in extra["ablation_pairs"]}
    require(len(pair_map) == len(extra["ablation_pairs"]), "dup pair ablation")
    p_counts = Counter()
    for n in (60, 120):
        xs = list(range(1, n // 2 + 1, 2)) if n == 60 else [7, 15, 25, 35, 41, 45, 51, 55, 57, 59]
        for x in xs:
            for y in range(n // 2 + 2, n + 1, 2):
                if x + y <= n or gcd(x, y) != 1:
                    continue
                cols, R = get_res(n, {x, y})
                base = filter_rows(R, "1A+1B")
                aug = {t: ws for t, (k, ws) in R.items() if k in ("A", "B", "AB")}
                for fg in (False, True):
                    z = pair_map.pop((n, x, y, fg))
                    d = verify_pair_cert(cols, aug, z["X"], z["Y"], G_set(n) if fg else set(), dual_rows=base)
                    require(d == F(z["value"]), "pair val", n, x, y, fg)
                    p_counts[(n, fg)] += 1
    require(not pair_map and p_counts == {(60, False): 95, (60, True): 95, (120, False): 146, (120, True): 146}, "pair counts")

    # Universal half-weight bound on (n, 2n] \ 2B_e (checked on F1..F7 n=120 and bare mod 15 at n=60, 120)
    half_f2 = None
    for i in range(1, 8):
        cols, R = get_res(120, f120[i])
        W = {w for w in cols if w <= 240}
        require(all(len(W.intersection(ws)) >= 2 for _, ws in R.values()), "half-weight F", i)
        if i == 2:
            half_f2 = (F(len(W), 2), F(len(W - G_set(120)), 2))
    require(half_f2 == (F(55), F(55)) and F(55) < F(56), "F2 half-weight")

    mod15 = {}
    for n in (60, 120):
        S15 = set(range(15, n // 2 + 1, 30))
        cols, R = get_res(n, S15)
        W = {w for w in cols if w <= 2 * n and gcd(w, 15) == 1}
        require(all(len(W.intersection(ws)) >= 2 for _, ws in R.values()), "mod15 half-weight", n)
        mod15[n] = (len(R), F(len(W), 2), F(len(W - G_set(n)), 2))
    require(mod15[60][1:] == (F(16), F(15)) and mod15[120] == (128, F(32), F(29)), "mod15", mod15)

    # Unit even support for bare A1_div3 and A1_div35 (conditional G-loss correction)
    u_ev = {}
    for n in (60, 120):
        for label, S in (("A1div3", set(range(3, n // 2 + 1, 6))), ("A1div35", {x for x in range(1, n // 2 + 1, 2) if gcd(15, x) > 1})):
            cols, R = get_res(n, S)
            m_mod = 3 if label == "A1div3" else 15
            W = {w for w in cols if w <= 2 * n and w % m_mod != 0}
            ev = {w for w in W if w % 2 == 0}
            used_G = G_set(n) & set().union(*(set(ws) for _, ws in R.values()))
            require(all(not ev.isdisjoint(ws) for _, ws in R.values()) and used_G <= ev, "unit even", n, label)
            u_ev[(n, label)] = (len(ev - G_set(n)), len(used_G))
    require(u_ev[(120, "A1div3")] == (32, 8) and u_ev[(120, "A1div35")] == (46, 10), "unit even 120", u_ev)
    require(F(1, 3) - F(2, 9) - F(1, 12) == F(1, 36) and F(1, 4) - F(1, 6) - F(1, 12) == F(0), "gap arith")
    require(len(s3_120 & set(range(1, 61))) == 28 and 3 * 28 > 80, "S_div3_maxA 28 > 80/3")
    print("CHECK 6 PASSED: 22 preserved + 14 extra named + 14 fam + 482 pair exact LP certs verified via oracle.verify_lp_dual_exact")
    print("  n=17 {1,4,5,6,7,16}: paid 59/8->15/2, free_G 75/11->7 (AB dual P2(23,7,(7,16))=1); F2: 103/4 (60), 53 (120, paid/free)")
    print("  F1(120) paid=8829/158; F4 AB-only=80/3; F2/F5 A+T5 & A+S1B = 53, 55; mod15(120): 128 rows paid<=32 free<=29; even unit: 32(8G), 46(10G)")


def main() -> None:
    check_controls_and_budgets()
    check_lemma1_p2_xy()
    check_lemma2_and_3_t5_term()
    check_lemma4_and_5()
    check_survivors()
    check_lp_and_counterexamples()
    print("ALL VERIFIER CHECKS PASSED (strict exact Fraction/int, zero floats)")


if __name__ == "__main__":
    main()
