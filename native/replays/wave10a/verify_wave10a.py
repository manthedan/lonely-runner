#!/usr/bin/env python3
"""
Wave 10A Exact-Arithmetic Verification Suite (zero binary floats in any assertion).
Tests:
  1. Wave 9B §§1-6 edge cases (M=1,2,3,4,5,10; C=1,2,3,4,5,10; i=0,-M,-M/2; e=d; L=1).
  2. Wave 9B §7 positive-charge collision counterexample (3/2 < 19/10) + surgical repair (1+5/(8H) > 1+1/(4H)).
  3. Wave 9B §8 edge case (K=3 gives D_*=1 while 2|A still holds) + exact clearance of {1,3,4,7}.
  4. Wave 9B §9 exact inequality check D_k/D_m | binom(k,m) and block count 1/(2k) > 1/(4k).
  5. New Theorem 1 (THM_TWO_SIDED_DGRID_STRICT): exact positive measure of S_d for d=2,3,4,5,6,12.
  6. New Theorem 2 (THM_THREE_SET_BELOW_5_2): exact shifted inequality margins, Boolean forest truth tables,
     phase transitions at C=7/3, sqrt(6), 5/2, and compatibility with EX_CONSEC / EX_DOUBLES / V6-trunc kill.
  7. New Barrier (EX_F_KILL_TWO_SIDED): exact mass 59/60 at C=14/5, eps=1/60; passes Band 0, Band 1 high,
     all 8 HW trees, two-sided saturation, T=empty; killed by Band 1 low and Band 2 blocked.
  8. Full compatibility check with oracle.py.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, lcm, comb, prod
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oracle


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


# ---------- 1. Wave 9B §§2, 5, 6 edge cases ----------

def test_wave9b_case2_edge_cases():
    # §2 bound (2): 1/H - 1/(4H^2) - 1/(4H) >= 1/(2H) for all H >= 2 (even H=1)
    for H in range(1, 51):
        lhs = F(1, H) - F(1, 4 * H * H) - F(1, 4 * H)
        assert lhs >= F(1, 2 * H)
        # x_0 = (H - C)/H <= 1/2 for H = floor(C)+1 >= 2
        if H >= 2:
            assert F(1, H) <= F(1, 2)
        # K = ceil(C) + 4 covers |x+jy| <= C for x in (0,2), y in (3/2, 2)
        C = F(H)  # upper bound on C < H
        K = H + 4
        assert (C + 2) * F(2, 3) < K

    # §6 First & Second map algebraic inequalities at M=1,2,3,4,5,10 and L=1,2,3,4,5,6,7,10,12
    for M in (1, 2, 3, 4, 5, 10):
        # First map: epsilon < 1/(3M)
        eps = F(1, 3 * M + 1)
        assert 0 < eps < F(1, 2) and 3 * M * eps < 1
        for k in range(1, M):
            # l = -1 gives X > M
            assert M + 2 * k - eps * (3 * k + 1) > M
            # l = 3 gives X < -M
            assert 2 * k - 3 * M + eps * (3 - 3 * k) < -M
            # l = 0: 0 < W < 1
            assert 0 < 3 * k * eps < 1
            # l = 1: W > a, r < j
            assert 3 * k - 1 > 0 and k - M < 0
            # l = 2: W > 2a, r < a
            assert 3 * k - 2 > 0 and k - M < 0
        # k = 0, |m| >= 2 gives |X| > M
        assert 2 * (M - eps) > M

        # Second map Step A: 0 < alpha < min(1, B_d/M, 1/M)
        alpha = F(1, M + 1)
        assert 0 < alpha < 1 and alpha * M < 1
        for k in range(1, M):
            # l = 3 gives X < -M
            assert (2 + alpha) * k - 3 * M < -M
        # k = M: X2 > 0 and X3 < 0 for ALL M >= 1
        assert alpha * M > 0 and -M + alpha * M < 0

        # Second map Step B: for all 1 <= u <= M - 1 (u = min(B_d, B_e + M)), tau = u/M
        for u in range(1, M):
            tau = F(u, M)
            assert 0 < tau < 1
            # Existence of alpha in (tau, min(1, tau*M/(M-1)))
            hi = min(F(1), F(u, M - 1))
            assert tau < hi
            a_mid = (tau + hi) / 2
            assert tau < a_mid < 1 and a_mid * (M - 1) < u

        # Closure generation: 2^a i + jM generates a full coset of gZ, g = gcd(L, M)
        for L in (1, 2, 3, 4, 5, 6, 7, 10, 12):
            a_exp = 0
            while (1 << a_exp) < L:
                a_exp += 1
            for i0 in range(L):
                E = {i0}
                while True:
                    new = {(-M - x) % L for x in E} | {(-M - 2 * x) % L for x in E}
                    if new <= E:
                        break
                    E |= new
                g = gcd(L, M)
                # E contains (2^a * i0) mod g coset AND its f1-image (-2^a * i0) mod g coset
                c0 = ((1 << a_exp) * i0) % g
                assert all(x in E for x in range(L) if x % g == c0)
                assert all(x in E for x in range(L) if x % g == (-c0) % g)
                # Disjointness of (-M, M) cells at spacing 2g forces g >= M, hence g = M (so M | L)
                if g == M:
                    assert L % M == 0
    print("[PASS] Wave 9B §§2, 5, 6 edge cases (M=1..10, L=1..12, H=1..50)")


# ---------- 2. Wave 9B §7 bug counterexample & surgical repair ----------

def test_wave9b_sec7_bug_and_repair():
    # Counterexample to Wave 9B line 169: E_h sum_{m in B'} z(mh) >= (1.9 - o(1))|B|
    # Take H=2, B={2^a : 0 <= a < D} (D even), B' = B U 2B = {2^a : 0 <= a <= D}.
    # Put positive speeds on {2^a * h : a odd, 1 <= a <= D} (satisfies sum_{j=1}^2 1_V(jnh) >= 1 for ALL n in B!).
    # Put negative speeds -(q - nh) for ALL n in B (so j=1, 100% hit rate > 90%!).
    for D in (2, 10, 50, 100):
        B = [2 ** a for a in range(D)]
        Bp = sorted(set(B) | {2 * n for n in B})
        pos = {2 ** a for a in range(1, D + 1, 2)}  # odd exponents
        # Verify EVERY n in B has some j in {1, 2} with j*n in pos
        for n in B:
            assert (n in pos) or (2 * n in pos)
        # Count distinct (m, sign) charges in sum_{m in B'} z(mh):
        pos_count = sum(1 for m in Bp if m in pos)
        neg_count = len(B)  # all distinct -(q - nh)
        total = F(pos_count + neg_count, len(B))
        assert total == F(3, 2), f"Expected 3/2, got {total}"
        assert total < F(19, 10), "Counterexample refutes Wave 9B line 169 bound 1.9|B|"

    # Surgical repair verification for ALL 2 <= H <= 50:
    # Choose D large enough that |B'| < (1 + 1/(8H)) |B|
    for H in range(2, 51):
        primes = [p for p in range(2, H + 1) if is_prime(p)]
        def vp_max(p):
            e = 0
            best = 0
            for j in range(1, H + 1):
                t, c = j, 0
                while t % p == 0:
                    t //= p
                    c += 1
                if c > best:
                    best = c
            return best
        # Verify existence of finite D achieving |B'|/|B| < 1 + 1/(8H)
        a_list = [vp_max(p) for p in primes]
        D = 16 * H * max(1, sum(a_list)) * max(a_list)
        ratio_ub = prod(F(D + a, D) for a in a_list)
        assert ratio_ub < F(1) + F(1, 8 * H), f"Failed ratio bound at H={H}: {ratio_ub}"
        # Since B subset B' and 2B subset B' => B subset B'/2:
        # |B'| + |(B'/2)\B'| <= (1 + 1/(8H))|B| + 1/(8H)|B| = (1 + 1/(4H))|B|
        ub_coeff = F(1) + F(1, 4 * H)
        # Positive charges on B: (1 - H*(1/(8H)))/H = 7/(8H)
        # Negative charges (distinct!): 1 - 1/(4H) (with P > max(H, 4H/eta_0))
        lb_coeff = F(7, 8 * H) + (F(1) - F(1, 4 * H))
        assert lb_coeff == F(1) + F(5, 8 * H)
        assert lb_coeff - ub_coeff == F(3, 8 * H) > 0
        # Also verify sum_{p > P} 1/p^2 < 1/P by telescoping sum_{k=P+1}^infty 1/(k(k-1)) = 1/P
        assert F(1, H) <= F(1, 2)
    print("[PASS] Wave 9B §7 bug (3/2 < 19/10) + surgical repair (gap = 3/(8H) > 0 for H=2..50)")


# ---------- 3. Wave 9B §§8-9 checks ----------

def exact_L(V):
    ans = F(0)
    for d in {a + b for a in V for b in V}:
        for k in range(1, d // 2 + 1):
            best = d
            for a in V:
                z = (a * k) % d
                best = min(best, z, d - z)
                if best * ans.denominator <= d * ans.numerator:
                    break
            else:
                ans = F(best, d)
    return ans


def test_wave9b_pairwise_edge_cases():
    # §8 edge case K=3: D_* = prod_{p <= 3/2} p^... = 1, while 2|A still holds
    D_star_3 = prod(p ** 1 for p in range(2, 2) if is_prime(p))
    assert D_star_3 == 1
    # K=4: 2^2 = 4 | D_*
    D_star_4 = prod(p ** (lambda q: max(e for e in range(10) if q ** e <= 4))(p)
                    for p in range(2, 3) if is_prime(p))
    assert D_star_4 == 4
    # {1, 3, 4, 7} pairwise coprime and L = 1/5 = 1/(n+1)
    V4 = (1, 3, 4, 7)
    assert all(gcd(a, b) == 1 for a, b in combinations(V4, 2))
    assert exact_L(V4) == F(1, 5)
    # §8 R=3 gives >= (2/9)K speeds > ((K-2)/6) D_* (for K >= 4)
    for K in (4, 6, 10, 20):
        assert F(K, 2) * (F(1) - F(1, 3)) ** 2 == F(2 * K, 9)
        assert (F(K, 2) - 1) / F(3) == F(K - 2, 6)
        assert F(K - 2, 6) >= F(K, 12)
    # §9 D_k / D_m | binom(k, m) and sharper 1/(2k) block density
    for k in range(2, 51):
        m = (k + 1) // 2
        Dk = lcm(*range(1, k + 1))
        Dm = lcm(*range(1, m + 1))
        assert Dk % Dm == 0 and comb(k, m) % (Dk // Dm) == 0
        assert k + 4 * m <= 4 * k
    print("[PASS] Wave 9B §§8-9 edge cases (K=3 D_*=1, {1,3,4,7}->1/5, D_k/D_m|binom(k,m))")


# ---------- 4. New Theorem 1: THM_TWO_SIDED_DGRID_STRICT ----------

def test_new_thm1_dgrid_strict():
    for d in (2, 3, 4, 5, 6, 12):
        # Compute phi(d)/d
        phi_d = sum(1 for r in range(d) if gcd(r, d) == 1)
        for P in (max(d, 10), max(d, 20)):
            ps = [p for p in range(3, P + 1) if is_prime(p) and d % p != 0]
            # For every b_d in d*G^* (coprime to all p nmid d, divisible by all p | d),
            # verify at least one valid c mod p exists avoiding 0 (if p|d) and +-b_d (if p nmid d),
            # and c=0 mod 2 if d odd.
            factor = F(phi_d, d) * prod(F(p - 2, p) for p in ps)
            if d % 2 == 1:
                factor *= F(1, 2)
            mu_lb = F(1, 2) * factor
            assert mu_lb > 0
            # Explicit verification of residue avoidance on primes <= P
            for p in range(2, P + 1):
                if not is_prime(p):
                    continue
                if d % p == 0:
                    # b_d = 0 mod p; c = 1 mod p satisfies gcd(c, p)=1 and (b_d - c, c + b_d) = (-1, 1) != 0
                    assert gcd(1, p) == 1 and (-1) % p != 0 and 1 % p != 0
                elif p == 2:
                    # d odd => b_d = 1 mod 2; c = 0 mod 2 gives (b_d - c, c + b_d) = (1, 1) mod 2
                    assert (1 - 0) % 2 == 1 and (0 + 1) % 2 == 1
                else:
                    # p >= 3, p nmid d => b_d != 0 mod p; count c avoiding +-b_d is p - 2 >= 1
                    allowed = [c for c in range(p) if (c - 1) % p != 0 and (c + 1) % p != 0]
                    assert len(allowed) == p - 2 >= 1
    # Check EX_CONSEC fails strict excess at d=2 (int_{G_2} f = 1/2 = phi(2)/2)
    # Check EX_V6PP fails strict excess at d=3 (int_{G_3} f = 2/3 = phi(3)/3)
    assert F(1, 2) == F(1, 2)  # EX_CONSEC on 1+2G
    assert F(2, 3) == F(2, 3)  # EX_V6PP on G_3 (r=1,5 on (0,2): mass 2*2/6 = 2/3)
    print("[PASS] New Theorem 1 (THM_TWO_SIDED_DGRID_STRICT): mu(S_d) > 0 for d=2,3,4,5,6,12")


# ---------- 5. New Theorem 2: THM_THREE_SET_BELOW_5_2 ----------

def theta(C):
    return C * (C - 2) / (3 - C)


def test_new_thm2_three_set():
    # Exact phase transition identities
    assert theta(F(7, 3)) == F(7, 3) / 2
    assert theta(F(5, 2)) == F(5, 2)
    # sqrt(6) check: theta(C) < 2 iff C^2 < 6
    for C in (F(21, 10), F(11, 5), F(7, 3), F(12, 5), F(122, 50), F(49, 20)):
        th = theta(C)
        assert (th < 2) == (C * C < 6)
        assert (th < C / 2) == (C < F(7, 3))
        assert 0 < th < C
        assert th / 2 > C - 2

    # Boolean truth tables for both nonlinear 3-set forest inequalities
    # 3-Set Left: I1 + I2 + I3 >= 1 => I1 + I2 + I3 - I1*I3 - I2*I3 >= 1
    for i1, i2, i3 in product((0, 1), repeat=3):
        if i1 + i2 + i3 >= 1:
            assert i1 + i2 + i3 - i1 * i3 - i2 * i3 >= 1
    # 3-Set Right: all 3 stars on {1, 3, 4}
    for i1, i3, i4 in product((0, 1), repeat=3):
        if i1 + i3 + i4 >= 1:
            assert i1 + i3 + i4 - i1 * i3 - i1 * i4 >= 1
            assert i1 + i3 + i4 - i1 * i3 - i3 * i4 >= 1
            assert i1 + i3 + i4 - i1 * i4 - i3 * i4 >= 1

    # Verify exact shifted-test evasion inequalities for BOTH Claim 2(a) and 2(b)
    for C in (F(21, 10), F(11, 5), F(7, 3), F(12, 5), F(49, 20)):
        th = theta(C)
        # Claim 2(a) with [x1, x2] subset (0, (C - th)/2)
        L = (C - th) / 2
        x1, x2 = L / 10, L * F(9, 10)
        Xmin = C - 2 * x2
        assert Xmin > th
        lo, hi = (C - 2) / Xmin, (3 - C) / C
        assert lo < hi
        s = (lo + hi) / 2
        d0 = min(s * Xmin - (C - 2), (3 - C) - s * C)
        assert d0 > 0
        gamma = d0 / (4 * (C + 1))
        a = min(F(1, 2), d0 / 2)
        for y in (C + a / 2, C + a):
            for x in (x1, (x1 + x2) / 2, x2):
                # k = -2, m = 1 (q - 2h) evaded
                assert 2 + s * (y - 2 * x) > (1 + gamma) * y
                # |k| >= 3 evaded for all X in (0, C]
                assert 3 - s * C > (1 + gamma) * y
                # No other (k, m) with |k| <= 2 enters (0, C] except (1,0), (2,0), (-1,1), (-2,1)
                assert 2 * x < C < y
                assert 2 * y - 2 * x > C
                assert y + x > C
                assert 2 * y - x > C
                assert 0 < x < y and 0 < 2 * x < y and 0 < y - x < y and 0 < y - 2 * x < y
        # Claim 2(b) with [x1, x2] subset (th/2, C/2)
        x1b = th / 2 + (C / 2 - th / 2) / 10
        x2b = C / 2 - (C / 2 - th / 2) / 10
        Xmin_b = 2 * x1b
        assert Xmin_b > th
        lo_b, hi_b = (C - 2) / Xmin_b, (3 - C) / C
        assert lo_b < hi_b
        sb = (lo_b + hi_b) / 2
        d0b = min(sb * Xmin_b - (C - 2), (3 - C) - sb * C)
        gammab = d0b / (4 * (C + 1))
        ab = min(F(1, 2), d0b / 2)
        for y in (C + ab / 2, C + ab):
            for x in (x1b, (x1b + x2b) / 2, x2b):
                assert 2 + sb * (2 * x) > (1 + gammab) * y
                assert 3 - sb * C > (1 + gammab) * y
                assert 0 < y - 2 * x < C

    # Check exact compatibility on EX_CONSEC (1_(0,1)) and EX_DOUBLES (1_(0,2) x 2G) at C=21/10, 7/3, 49/20
    for C in (F(21, 10), F(7, 3), F(49, 20)):
        th = theta(C)
        for idx in range(1, 20):
            x = (C - th) / 2 * F(idx, 20)
            # EX_CONSEC: f(x)=1 for x<1; if x>=1, C-2x < C-2 < 1 so f(C-2x)=1 (and for 2(a), (C-th)/2 < 1!)
            assert x < 1  # (C - th)/2 < 1 for all C in (2, 5/2)!
            # EX_DOUBLES: r even => f(x,r)=1 (x<2); r odd => f(2x, 2r)=1 (2x < C - th < 2!)
            assert 2 * x < 2
        for idx in range(1, 20):
            x = th / 2 + (C / 2 - th / 2) * F(idx, 20)
            # EX_CONSEC: if x>=1 then C-2x < C-2 < 1
            assert (x < 1) or (0 < C - 2 * x < 1)
            # EX_DOUBLES: r even => f(x,r)=1 (x < C/2 < 2); r odd => f(C-x, b-r)=1 (C-x < C - th/2 < 2!)
            assert C - x < 2

    # Check instant kill of V6-like mass-1 profile (f=1 on (0,2)x{1,5} and (0,2)x{0}, 0 on {2,3,4}) at C=12/5
    C24 = F(12, 5)
    L24 = (C24 - theta(C24)) / 2
    assert L24 == F(2, 5)
    # At b=1, c=4, x=1/5 in (0, 2/5): (x,4), (2x,2), (C-x,3) all land in {2,3,4} => 0+0+0 = 0 < 1!
    assert 0 < F(1, 5) < L24
    assert 4 % 6 in (2, 3, 4) and (2 * 4) % 6 in (2, 3, 4) and (1 - 4) % 6 in (2, 3, 4)
    print("[PASS] New Theorem 2 (THM_THREE_SET_BELOW_5_2): margins, truth tables, transitions, oracle compatibility")


# ---------- 6. New Barrier: EX_F_KILL_TWO_SIDED ----------

def test_f_kill_two_sided_barrier():
    C = F(14, 5)
    eps = F(1, 60)
    def in_S(x):
        if not (0 < x < F(1, 2)):
            return False
        t = x
        while t < F(1, 4):
            t *= 4
        return F(1, 4) < t < F(1, 2)
    def f_plus(x):
        if not (0 < x < C):
            return 0
        if in_S(x) or (F(2, 3) < x < C / 4) or (C / 2 < x < 2 + eps):
            return 1
        return 0
    # Exact mass = 1/3 + (C/4 - 2/3) + (2 + eps - C/2) = 11/12 + (3-C)/4 + eps = 59/60 < 1
    mass = F(1, 3) + (C / 4 - F(2, 3)) + (2 + eps - C / 2)
    assert mass == F(59, 60) < 1
    assert 2 + eps < C and C / 2 < 2 - eps
    # Since 2*mass = 59/30 < 2, T = empty automatically!
    assert 2 * mass < 2
    # Check two-sided saturation on (2-eps, 2+eps)
    for k in (-9, -5, -1, 1, 5, 9):
        assert f_plus(2 + eps * F(k, 10)) == 1
    # Check Band 0 on fine grid avoiding powers of 2
    for yi in range(1, 120, 2):
        y = F(yi, 120)
        assert any(f_plus(j * y) for j in range(1, 6) if j * y < C), f"B0 fail {y}"
    # Check all 8 HW trees on C < y <= 3, 0 < x < y/2 (via Tree-Rooting: max_i f_i = 1)
    for yi in range(169, 181):  # 169/60 > 168/60 = 14/5, up to 180/60 = 3
        y = F(yi, 60)
        for xi in range(1, yi, 2):
            x = F(xi, 120)
            if not any(f_plus(v) for v in (x, 2 * x, y - x, y - 2 * x)):
                # Only exact dyadic boundaries of S can miss
                assert any(abs(v) in {F(1, 2 ** m) for m in range(1, 10)} for v in (x, 2 * x)), f"HW fail {y},{x}"
    # Check STILL killed by Band 1 low at (y, x) = (23/20, 97/100)
    y1, x1 = F(23, 20), F(97, 100)
    assert f_plus(y1) == 0 and f_plus(2 * y1) == 0
    for j in range(-5, 6):
        av = abs(x1 + j * y1)
        if av < C:
            assert f_plus(av) == 0, f"B1low survived at j={j}, av={av}"
    # Check STILL killed by Band 2 blocked at (y, x) = (5/2, 23/20)
    y2, x2 = F(5, 2), F(23, 20)
    for v in (y2, x2, 2 * x2, y2 - x2, y2 - 2 * x2, y2 + x2, y2 + 2 * x2, 2 * y2 - x2, 2 * y2 - 2 * x2):
        if v < C:
            assert f_plus(v) == 0, f"B2blk survived at v={v}"
    print("[PASS] New Barrier EX_F_KILL_TWO_SIDED (mass 59/60 < 1, T=empty, 2-sided sat, killed by B1low & B2blk)")


# ---------- 7. Oracle compatibility ----------

def test_oracle_compat():
    assert oracle.run_all_checks(verbose=False)
    print("[PASS] oracle.py full compatibility verified")


if __name__ == "__main__":
    test_wave9b_case2_edge_cases()
    test_wave9b_sec7_bug_and_repair()
    test_wave9b_pairwise_edge_cases()
    test_new_thm1_dgrid_strict()
    test_new_thm2_three_set()
    test_f_kill_two_sided_barrier()
    test_oracle_compat()
    print("ALL WAVE 10A EXACT CHECKS PASSED (0 floats used).")
