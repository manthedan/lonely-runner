#!/usr/bin/env python3
"""Wave 29A exact verification: Mission 1 (Wave 26B audit + 4 repairs) and Mission 2 (Levers A & B).
Uses exact int/Fraction ONLY (zero binary float literals, zero assert statements, -OB required).
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd, lcm, prod, isqrt, ceil, factorial
from itertools import combinations, product
import ast
import json
import shutil
import subprocess
import sys
import tempfile
import yaml

ROOT = Path(__file__).resolve().parent
BASE = ROOT / "base_native"
sys.path.insert(0, str(BASE))
import oracle
import query_graph as graph

# Exact rational enclosures for pi and e
PI_LO = F(314159, 100000)
PI_HI = F(314160, 100000)
E_LO = F(271828, 100000)
E_HI = F(271829, 100000)


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def is_prime(a):
    return a >= 2 and all(a % d for d in range(2, isqrt(a) + 1))


def first_primes(count):
    out = []
    x = 2
    while len(out) < count:
        if is_prime(x):
            out.append(x)
        x += 1
    return out


def det_exact(A):
    """Exact Bareiss determinant over Fraction or int."""
    n = len(A)
    M = [[F(x) for x in row] for row in A]
    sign = F(1)
    for j in range(n):
        piv = next((i for i in range(j, n) if M[i][j] != 0), None)
        if piv is None:
            return F(0)
        if piv != j:
            M[piv], M[j] = M[j], M[piv]
            sign = -sign
        pv = M[j][j]
        for i in range(j + 1, n):
            fac = M[i][j] / pv
            for k in range(j, n):
                M[i][k] -= fac * M[j][k]
    res = sign
    for j in range(n):
        res *= M[j][j]
    return res


def adjugate_exact(A):
    n = len(A)
    adj = [[F(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            minor = [[A[r][c] for c in range(n) if c != j] for r in range(n) if r != i]
            adj[j][i] = ((-1) ** (i + j)) * det_exact(minor)
    return adj


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def transpose(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def check_no_floats_or_asserts():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    floats = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    asserts = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Assert)]
    check(not floats, f"Float literals forbidden: {floats}")
    check(not asserts, f"assert statements forbidden: {asserts}")


def audit_signed_grid_and_mtorus():
    # Direct exact cell-count identity for T_h 1_A = |A| + sign*(|A| - 1_A)/h a.e.
    for Q in (6, 12, 24):
        # Symmetric subset S of Z/QZ: a in S <=> Q-1-a in S
        S = {0, Q - 1, 2, Q - 3}
        mu = F(len(S), Q)
        for sign in (-1, 1):
            for q in (1, 2, 3):
                h = q * Q + (-sign)  # h = qQ+1 when sign=-1, qQ-1 when sign=+1
                # Evaluate on midpoint u = 1/2 of every cell a in 0..Q-1
                for a in range(Q):
                    hits = 0
                    for i in range(h):
                        # floor(Q*(a + 1/2 + Q*i) / h) mod Q = ((2*a + 1 + 2*Q*i) // (2*h)) % Q
                        cell = ((2 * a + 1 + 2 * Q * i) // (2 * h)) % Q
                        if cell in S:
                            hits += 1
                    lhs = F(hits, h)
                    ind = 1 if a in S else 0
                    rhs = mu + sign * F(mu - ind, h)
                    check(lhs == rhs, f"T_h identity fail Q={Q} h={h} a={a}: {lhs} != {rhs}")
    # MTORUS Step 70: (1 - 14/n)^m >= e^{-7} for m>=7 (exact rational: 1 - t >= exp(-2t) for 0<=t<=1/2)
    for m in range(7, 50):
        n = 4 * m + 1
        t = F(14, n)
        check(t <= F(1, 2), "t <= 1/2")
        # Check (1 - 14/n)^m * e^7 >= 1 using e^7 > (E_LO)^7 and (1-t)^m >= 1 - ...
        check((1 - t) ** m * E_LO ** 7 >= 1, f"e^-7 fail m={m}")
    # MTORUS Step 72: 2/(3*(2b+a)) > 1/(3*(2a+b)) for all a,b > 0
    for a, b in ((1, 2), (210, 420001), (10, 11)):
        check(F(2, 3 * (2 * b + a)) > F(1, 3 * (2 * a + b)), "Step 72 k>=1 branch")
    # MTORUS Step 74: row evaluations on (2, -4, -3, ..., -3) nonzero and < 10000
    for m in (7, 8, 12, 20):
        vec = [2, -4] + [-3] * (m - 2)
        rows = [{j: 1} for j in range(m)]
        for d in (1, 2, 3):
            rows.append({0: 1 if d == 1 else 210 * d, d: 1})
            rows.extend({j: 1, (j + d) % m: 210 * d} for j in range(1, m))
        for r in rows:
            val = sum(vec[j] * coef for j, coef in r.items())
            check(val != 0 and abs(val) < 10000, f"Step 74 row eval bad: {val}")
    print("PASS M1a: signed lift cell identity + MTORUS Steps 70/72/74")


def audit_line_test_and_transfer():
    # Fejer^2 Parseval norm (2D^2+1)/(3D) >= D/2 and mean displacement <= 1/D <= 3/D
    for D in range(1, 41):
        norm_sq = F(1) + 2 * sum(F(j, D) ** 2 for j in range(1, D))
        check(norm_sq == F(2 * D * D + 1, 3 * D) and norm_sq >= F(D, 2), f"Fejer norm D={D}")
        # Split integral bound: 1/(2D) + 1/(2D) = 1/D <= 3/D
        disp = F(1, 2 * D) + F(1, 2 * D)
        check(disp == F(1, D) <= F(3, D), f"Fejer disp D={D}")
    # BARRIER_W26B_LINE_TRANSFER quadratic Q(t) = x^2(1-2x) - tx(1-3x) + t^2(1-x) > 0
    # For 0 < x <= 1/3: discriminant x^2*(x^2+6x-3) < 0 and leading coef 1-x > 0
    # For 1/3 < x < 1/2: -(1-3x) > 0 so all three terms >= 0 and first > 0
    for x in (F(1, 10), F(1, 4), F(1, 3), F(2, 5), F(49, 100)):
        if x <= F(1, 3):
            disc = x * x * (x * x + 6 * x - 3)
            check(disc < 0 and 1 - x > 0, f"Q(t) disc fail at x={x}")
        else:
            check(1 - 2 * x > 0 and -(1 - 3 * x) > 0 and 1 - x > 0, f"Q(t) coef fail at x={x}")
    # Exact integral (6/pi^2) * int_0^{1/2} (1-2x)(1-x) dx = 5/(4*pi^2) < e^{-2}
    I = F(1, 2) - F(3, 8) + F(1, 12)
    check(I == F(5, 24) and 6 * I == F(5, 4), "octet integral")
    check(F(5, 4) / (PI_LO * PI_LO) < F(1) / (E_HI * E_HI), "5/(4pi^2) < e^{-2}")
    # Frame curvature + deg-7 frame face degree bound: 25b + 14 <= 40b for b >= 4
    for b in range(4, 200):
        check(25 * b + 14 <= 40 * b, f"deg-7 frame bound b={b}")
    # Lift size spectrum: 2s^2 - 7s + 4 > 0 for s >= 3
    for s in range(3, 200):
        check(2 * s * s - 7 * s + 4 > 0, f"even lift s={s}")
    check(F(4, 25) + F(1, 27) < F(1, 5), "k=4 Fourier bound")
    print("PASS M1b: Fejer^2 line test, octet quadratic, deg-7 frame bound, lift spectrum")


def audit_repairs_w26b():
    # Repair #2: THM_W26B_BAND_RADIUS Step 7f CRT residue z=1 mod p for p in S'
    # Example: f_1(t) = 1 + 2t, f_2(t) = 4 + t (nonproportional, minor = 1 - 8 = -7).
    # S = {2, 3, 5, 7}. Pick t_0 = 5: f_1(5) = 11, f_2(5) = 9 (good mod S? check 2,3,5,7: yes!).
    # Better: pick t_0 = 16: f_1(16) = 33 = 3*11, f_2(16) = 20 (good mod S).
    # Pair with p in S' = {11}: f_1(t) = 1 + t, f_2(t) = 12 + 2t (minor = 2 - 12 = -10, S={2,5}).
    # At t_0 = 10: f_1(10) = 11, f_2(10) = 32 (good mod 2,5).
    # Use f_1(t) = 3 + 2t, f_2(t) = 7 + 4t (minor = 12 - 14 = -2, S={2}).
    # At t_0 = 4: f_1(4) = 11, f_2(4) = 23.
    # For p = 11 in S' dividing both f_1(t_0), f_2(t_0): f_1(t)=2+t, f_2(t)=1+2t, minor=3, S={2,3}.
    # At t_0 = 20: f_1(20) = 22 = 2*11, f_2(20) = 41 (not 11).
    # Take t_0 = 9: f_1(9) = 11, f_2(9) = 19. Take f_1(t)=1+2t, f_2(t)=3+4t (minor=-2, S={2}).
    # Take f_1(t)=1+t, f_2(t)=1+3t (minor=2, S={2}). Want f_1(t_0)=11, f_2(t_0)=11 -> t_0=10!
    # Check: f_1(10) = 11, f_2(10) = 31. Solve 1+t_0 = 11, 1+3*t_0 = 22 -> 1+3*10=31.
    # Solve f_1(t)=1+t, f_2(t)=2+2t? Proportional. Use f_1(t)=1+t, f_2(t)=12+3t? minor=3-12=-9.
    # Wait: at t_0=10, f_1(10)=11, f_2(10)=42. Want f_2(t)=b+a*t with b+10a=22 -> a=2, b=2 (prop).
    # Want f_2(t)=b+a*t with b+10a=33 -> a=3, b=3 (prop). Use a=2, b=13 -> f_2(10)=33, minor=2-13=-11!
    # So pick f_1(t)=1+t, f_2(t)=24+t (minor=-23, S={23}), t_0=10 -> f_1(10)=11, f_2(10)=34.
    # With p=11 in S' (NOT in S={2,3,5,7}): f_1(t)=1+t, f_2(t)=1+2t? Need b+10a = 11k, k!=a.
    # a=2, k=3 -> b=13! f_1(t)=1+t, f_2(t)=13+2t (minor=2-13=-11, wait 11|minor).
    # Need gcd(minor, 11)=1! That happens for 1+t and 12+t? No, b_1*a_2 - b_2*a_1 = 1*a_2 - b_2*1 = a_2 - b_2.
    # With 11 | (1 + t_0) and 11 | (b_2 + a_2*t_0) => b_2 = a_2 (mod 11) => 11 | (a_2 - b_2) = minor!
    # In d=2, two forms CAN vanish mod 11 without 11 dividing a 2x2 minor!
    # f_1(t1,t2) = 1 + t1, f_2(t1,t2) = 1 + t2, minor(t1,t2)=1 (S={}), t0=(10,10): f_1=11, f_2=11 (11 in S'!).
    t0 = (10, 10)
    r_11 = (0, 0)  # f_1(0,0)=1, f_2(0,0)=1 (good mod 11!)
    u = (r_11[0] - t0[0] + 11, r_11[1] - t0[1] + 22)  # (1, 12), positive, non-degenerate det
    f1 = lambda t: 1 + t[0]
    f2 = lambda t: 1 + t[1]
    check(gcd(f1(t0), f2(t0)) == 11, "11 in S'")
    tz0 = (t0[0], t0[1])
    tz1 = (t0[0] + u[0], t0[1] + u[1])
    check(f1(tz0) % 11 == 0 and f2(tz0) % 11 == 0, "z=0 fails mod p in S'")
    check(f1(tz1) % 11 != 0 and f2(tz1) % 11 != 0, "z=1 succeeds mod p in S'")

    # Repair #3: THM_W26B_BUDGET_SHELL Step 43 counterexample at old A* = floor(2 L_{h0}/2^16)
    # and proof of repaired A*_safe = floor(2 L_{ceil(1/(4R))-1}/2^16)
    for n in (64, 256, 1000):
        R0 = F(17, 16 * n)
        h0_old = ceil(1 / (2 * R0)) - 1
        q_old = 2 * h0_old
        # At e = 2*L_{h0_old - 1} < 2^16 * A*_old, least d with 2d nmid e is h0_old => q = 2*h0_old
        check(2 * q_old * R0 > F(199, 100), f"old Step 43 bug confirmed at n={n}")
        # Concrete v = A ≡ -1 (mod q_old) fails ||v*(1/q_old + x)|| >= R0 at x = 1/(4*q_old*A)
        clearance = F(3, 4 * q_old)
        check(clearance < R0, f"core speed v=A fails at old q_old for n={n}")
    # Verify old Step 43 also fails at n=64, A=floor(2^(n/6)) (cost >= 4/5)
    R64 = F(17, 16 * 64)
    A64 = 1 << (64 // 6)
    L = 1
    d = 1
    while 2 * L < (1 << 16) * A64:
        d += 1
        L = lcm(L, d - 1)
    q64 = 2 * (d - 1)
    m64 = F(1, q64) - R64
    check(F(2, 3) * F(17, 16) * (1 + F(2, 32 * q64 * m64)) > F(4, 5), "old n=64 cost > 4/5")
    # Verify repaired A*_safe = floor(2 L_{ceil(1/(4R))-1} / 2^16) works for all n >= 64
    for n in range(64, 1201):
        R0 = F(17, 16 * n)
        h_safe = ceil(1 / (4 * R0)) - 1
        q_max = 2 * h_safe
        check(2 * q_max * R0 < 1, f"repaired 2qR0 < 1 fail n={n}")
        check(F(1, q_max) - R0 > F(1, 2 * q_max), f"repaired margin fail n={n}")
        if n >= 248:
            check(6 * (h_safe - 16) >= n, f"repaired A*_safe >= 2^(n/6) fail n={n}")
    check(F(2, 3) * F(17, 16) * F(9, 8) < F(4, 5), "repaired Step 43 cost < 4/5")
    check(380 * (1 << (32 * 36)) < (1 << 1200), "repaired Step 44 density")

    # Repair #4: THM_W26B_EXPLICIT_KERNEL_SHELL Step 44b exact L_{d-1} margin for ALL 256 <= n <= 1200
    eta0 = F(1, 1 << 154)
    worst_cost = F(0)
    worst_n = -1
    for n in range(256, 1201):
        R0 = (1 + eta0) / n
        h0 = ceil(1 / (2 * R0)) - 1
        check(6 * (h0 - 64) >= n, f"Step 44b h0-64 >= n/6 fail n={n}")
        A = 1 << (n // 6)
        eb = (1 << 64) * A
        L = 1
        d = 1
        while 2 * L < eb:
            d += 1
            L = lcm(L, d - 1)
        q = 2 * (d - 1)
        margin = F(1, q) - R0
        check(margin > F(1, 4 * q), f"Step 44b margin fail n={n} q={q}")
        cost = F(19, 20) * (1 + eta0) * (1 + F(2, 128 * q * margin))
        check(cost < F(99, 100), f"Step 44b cost fail n={n}")
        if cost > worst_cost:
            worst_cost, worst_n = cost, n
    # For n >= 800, crude bound 132 + n/3 < 1/(2*R0) holds analytically:
    # check at n=800: 2*(132 + n/3)*(1+eta0) < n  <=>  264*(1+eta0) < n*(1 - 2(1+eta0)/3)
    check(2 * (132 + F(800, 3)) * (1 + eta0) < 800, "Step 44b crude n>=800 base")
    check(F(2, 3) * (1 + eta0) < 1, "Step 44b crude n>=800 slope")
    check(100 * 134 * (1 << (128 * 132 + 1)) <= (1 << 17000), "Step 44c density")
    # Also confirm Step 35 eigenvalue check: (1-M'11-b0)(1-M'22-b0) > (M'12)^2
    for a, gamma in ((F(1, 8), F(1, 1000)), (F(1, 2), F(1, 10))):
        t = a * gamma / 1001
        b0 = t * gamma / 2
        check((t * gamma - b0) * (a - 6 * t - b0) > (10 * t) ** 2, "Step 35 PSD slack")
    ppm = (worst_cost * 1000000)
    print(f"PASS M1c: 4 surgical repairs verified (Step 44b worst cost at n={worst_n}: {ppm.numerator // ppm.denominator}/10^6 < 99/100)")


def check_lever_a():
    # 1. THM_W29A_ANISO_GAUSSIAN_SHARP: exact identity det(B^T Sigma B) = c_hat^T adj(Sigma) c_hat
    # Check on m=3 and m=4 non-diagonal PD integer matrices Sigma
    tests = [
        ([1, 2, 3], [[5, 1, -1], [1, 4, 2], [-1, 2, 6]]),
        ([1, 3, 5, 7], [[9, 2, -1, 1], [2, 8, 1, -2], [-1, 1, 7, 3], [1, -2, 3, 10]]),
    ]
    for c_vec, Sig in tests:
        m = len(c_vec)
        c_norm_sq = sum(x * x for x in c_vec)
        # Construct an integer basis L0 of c_vec^perp (rows)
        # Using c_0 = 1: rows (-c_j, 0, ..., 1, ..., 0)
        check(c_vec[0] == 1, "c_0 = 1")
        L0 = []
        for j in range(1, m):
            row = [F(0)] * m
            row[0] = F(-c_vec[j])
            row[j] = F(1)
            L0.append(row)
        # det(L0 L0^T) = ||c||^2 (since c primitive)
        det_L0_sq = det_exact(mat_mul(L0, transpose(L0)))
        check(det_L0_sq == F(c_norm_sq), f"det(L0)^2 = ||c||^2: {det_L0_sq} != {c_norm_sq}")
        # LHS: det(L0 * Sig * L0^T)
        lhs = det_exact(mat_mul(mat_mul(L0, [[F(x) for x in r] for r in Sig]), transpose(L0)))
        # RHS: (c^T adj(Sig) c / ||c||^2) * det(L0)^2 = c^T adj(Sig) c
        adj = adjugate_exact([[F(x) for x in r] for r in Sig])
        rhs = sum(F(c_vec[i]) * adj[i][j] * F(c_vec[j]) for i in range(m) for j in range(m))
        check(lhs == rhs and lhs > 0, f"adjugate identity fail m={m}: {lhs} != {rhs}")
        # Check upper bound: c_hat^T adj(Sig) c_hat <= tr(adj(Sig)) <= sum_j prod_{i!=j} Sig_ii
        tr_adj = sum(adj[i][i] for i in range(m))
        had_sum = sum(prod(F(Sig[i][i]) for i in range(m) if i != j) for j in range(m))
        check(rhs / c_norm_sq <= tr_adj <= had_sum, "adjugate trace/Hadamard bound")
        # Check AM-GM bound with integer rational delta >= sum sqrt(Sig_ii) (use ceil(isqrt)+1)
        delta = sum(isqrt(Sig[i][i]) + 1 for i in range(m))
        check(had_sum <= m * (F(delta, m - 1) ** (2 * (m - 1))), "AM-GM bound on adjugate")

    # Check Hadamard core parameter threshold: m >= n/4, ell >= 256 => 16*n/(m-1) * m^(1/(2(m-1))) < 65
    # Verify (16*n / (m-1))^(m-1) * sqrt(m) < 65^(m-1) using integer arithmetic (m >= 2^10)
    m_test = 1 << 10
    n_test = 4 * m_test
    check((16 * n_test) ** (m_test - 1) * m_test < (65 * (m_test - 1)) ** (m_test - 1), "65*delta bound")
    # For delta = 1/7: 70*delta = 10 < 10*(ln(m-1)+2). For delta = 1/130: m^{-1/2}*(65*delta)^{-(m-1)} - 1 > 1/2
    for m_sm in (4, 16, 100):
        check(F(2) ** (2 * (m_sm - 1)) > m_sm * F(9, 4), f"Poisson sum > 1/2 at delta=1/130, m={m_sm}")
    # Check Cauchy-Schwarz trace identity for projection P_F = U(U^T U)^{-1} U^T
    U = [[F(1), F(0)], [F(0), F(1)], [F(1), F(1)], [F(1), F(2)]]
    UtU = mat_mul(transpose(U), U)
    inv_UtU = adjugate_exact(UtU)
    d_UtU = det_exact(UtU)
    inv_UtU = [[x / d_UtU for x in r] for r in inv_UtU]
    P_F = mat_mul(mat_mul(U, inv_UtU), transpose(U))
    check(sum(P_F[i][i] for i in range(4)) == 2, "tr(P_F) = m'")

    # 2. BARRIER_W29A_OVERSHOOT_AND_MIDPLANE: Siegel/Stirling rational bound
    # c = 1/12 < 1/(4*sqrt(pi*e)): check 16*pi*e < 144 and (2*pi*e*c^2 * 4) <= 1/2
    check(16 * PI_HI * E_HI < 144, "16*pi*e < 144")
    ratio = (2 * PI_HI * E_HI * F(1, 144)) * 4
    check(ratio <= F(1, 2), f"Siegel base ratio {ratio} <= 1/2")
    for d in (4, 16, 64, 256):
        check(ratio ** d < F(1, 4), f"Siegel vol/det^2 < 1/4 at d={d}")

    # 3. EX_W29A_MID_PLANE_ADV for n = 16, 32
    for n in (16, 32):
        ps = first_primes(n)
        K = (1 << 200) * (n ** 3)
        M = factorial(ps[-1]) * K
        U_mp = [(1, p) for p in ps]
        c_mp = (1, M)
        v_mp = [1 + p * M for p in ps]
        check(len(set(v_mp)) == n and all(v > 0 for v in v_mp), "midplane distinct positive")
        check(all(gcd(x, y) == 1 for x, y in combinations(v_mp, 2)), "midplane pairwise coprime")
        check(gcd(*(a * d - b * c for (a, b), (c, d) in combinations(U_mp, 2))) == 1, "midplane saturated")
        check(len({(a // gcd(a, b), b // gcd(a, b)) for a, b in U_mp}) == n, "midplane simple (max dir=1)")
        # det(U^T U) = n * sum(p^2) - (sum p)^2
        det_gram = n * sum(p * p for p in ps) - sum(ps) ** 2
        v_norm_sq = sum(v * v for v in v_mp)
        # Gaussian stop T = 10*(ceil(log_2(2n))+2)*2^154*n; check ||v||^2 / det_gram > T^2
        T = 10 * ((2 * n - 1).bit_length() + 2) * (1 << 154) * n
        check(v_norm_sq > T * T * det_gram, f"midplane passes Gaussian stop n={n}")
        # Box stop D = 800*n*2^150; check M > 2*D*n*p_n (forces sum h_i = 0 and sum p_i h_i = 0)
        D = 800 * n * (1 << 150)
        check(M > 2 * D * n * ps[-1], f"midplane passes box stop n={n}")
    print("PASS M2A: anisotropic adjugate/Poisson, non-Gaussian floor, Siegel 3/8 barrier, EX_W29A_MID_PLANE_ADV")


def check_lever_b():
    # 1. THM_W29A_MEDIAN_GAP exact rational constants
    # Part (a): THM_GAIN55 window floor(51n/100) <= r <= floor(52n/100), n >= 400
    r0_num = F(101, 100)  # r_0 = r0_num / n
    gamma_a = F(1, 250)   # R_S - r_0 >= gamma_a / n
    check(F(211, 208) - r0_num > gamma_a, "part (a) margin")
    # Mean E[A] <= 199/200 for all n >= 400 (check n=400 and limit 2*101/100 * 49/100)
    check(2 * r0_num * (F(49, 100) + F(1, 400)) <= F(199, 200), "part (a) mean <= 199/200")
    check(2 * r0_num * F(49, 100) < F(199, 200), "part (a) limit mean < 199/200")
    # Diagonal Fourier tail checks: pi/12 < 3/(2*pi) (K_f=0) and 12/pi < 4
    check(PI_HI / 12 < F(3, 1) / (2 * PI_HI), "K_f=0 bound")
    check(F(12) / PI_LO < 4, "12/pi < 4")
    # Diag <= 20402/(10000*gamma_a*G) <= 511/G, Off-diag <= 10201/(30000*gamma_a^2*G^4) <= 21253/G^4
    diag_a = 4 * r0_num * r0_num * F(1, 2) / gamma_a
    off_a = r0_num * r0_num / (3 * gamma_a * gamma_a)
    check(diag_a == F(20402, 10000) / gamma_a and diag_a <= 511, f"diag_a={diag_a}")
    check(off_a == F(10201, 30000) / (gamma_a * gamma_a) and off_a <= 21253, f"off_a={off_a}")
    # For G >= 10: diag_a/G + off_a/G^4 <= 533/G
    check(diag_a + off_a / 1000 <= 533, "var_a <= 533/G for G >= 10")
    # Chebyshev: Pr(A >= 399/400) <= (533/G) / (1/400)^2 <= 10^8 / G
    check(533 * 400 * 400 <= 10**8, "chebyshev_a <= 10^8/G")
    # At G >= 2*10^22: 10^8/G <= (1/2)*10^-14, final measure > 10^-17
    check(F(10**8, 2 * 10**22) <= F(1, 2 * 10**14), "G_a threshold")
    check(F(1, 2 * 10**14) * F(1, 400) > F(1, 10**17), "measure_a > 10^-17")
    # Part (b): THM_COPRIME_3Q window floor(51n/100) <= r <= floor(71n/100)
    eps = F(1, 25)
    c_3q = F(3, 4) - eps / 2
    p_3q = eps / 8
    delta_0 = p_3q / (1 + 2 / (p_3q * p_3q))
    gamma_b = F(18, 1000)
    check(c_3q == F(73, 100) and p_3q == F(1, 200) and delta_0 == F(1, 16000200), "3Q params")
    check(F(73, 71) - r0_num > gamma_b, "part (b) margin")
    diag_b = 4 * r0_num * r0_num * F(1, 2) / gamma_b
    off_b = r0_num * r0_num / (3 * gamma_b * gamma_b)
    check(diag_b + off_b / 1000 <= 115, f"var_b <= 115/G: {float(diag_b + off_b/1000)}")
    check(F(115 * 400 * 400, 10**15) < delta_0 / 2, "G_b threshold 10^15")
    # Small exact oracle check on a pairwise-coprime gapped set: S={1,2,3,5} (r=4), F={101,103,107} (n=7)
    check(oracle.exact_L([1, 2, 3, 5, 101, 103, 107])[0] > F(101, 100 * 7), "small gapped coprime oracle")
    # Exact check of v_r >= r for pairwise-coprime S (r >= 2): p_{r-1} >= r
    ps_100 = first_primes(100)
    for idx, p in enumerate(ps_100, 1):
        check(p >= idx + 1, f"p_{idx} >= {idx+1}")

    # 2. BARRIER_W29A_SUPEREXP_NO_GAP: exact integer checks for n >= 8192 (and analytical check)
    for n in (8192, 8193, 16384, 65536, 10**6):
        L = n.bit_length() - 1  # floor(log_2 n)
        k_n = (n - 1).bit_length()  # ceil(log_2 n)
        # (a) L_n <= 2^{3n} < M * (2*k_n/n)
        check((n // 4 - 1) * L > 3 * n, f"M*2k/n > L_n at n={n}")
        # (b) Distinct prime count t < n^3 (since max v_j <= M * 2^{3*k_n})
        check(n * (n // 4 + 3) * (L + 1) < n**3, f"t < n^3 at n={n}")
        # (c) Bonferroni odd r = 20*L + 1: S <= 21*L//10 + 3, e*S/(r+1) < 1/2, (e*S/(r+1))^{r+1}*2 < 1/(2*n^3)
        r = 20 * L + 1
        S_hi = F(21 * L, 10) + 3
        check(S_hi / (r + 2) < F(1, 2), f"Bonferroni geom ratio at n={n}")
        base_r = (E_HI * S_hi) / (r + 1)
        check(base_r < F(1, 2), f"e*S/(r+1) < 1/2 at n={n}")
        check(4 * (n**3) < (1 << (r + 1)), f"tail < 1/(2n^3) at n={n}")
        # (d) Interval rounding error: (t+1)^r <= n^{3r} < M*k_n/(2*n^4)  (check n^{floor(n/4)-4} > n^{60L+3})
        check(n // 4 - 4 > 60 * L + 3, f"rounding error slack at n={n}")
        # (e) Total span: (1 + 2k_n/n)^{n-2} > n  (via 1+x >= 1+x, Bernoulli/quadratic lower bound, exact pow!)
        # For x = 2*k_n/n <= 1, (1+x)^m >= (1 + x/2)^(2m/2); simpler exact: (1 + 2*k_n/n)^{n-2} > n
        # Since 1 + x >= 2^{x} for 0 <= x <= 1 (concavity of 2^x - 1 - x: at 0 is 0, at 1 is 0!),
        # (1 + 2*k_n/n)^{n-2} >= 2^{2*k_n*(n-2)/n} >= 2^{k_n} >= n!
        check(2 * k_n <= n and 2 * (n - 2) >= n, f"span 2^x bound at n={n}")
        # (f) Consecutive ratio: (1 + 2*k_n/n)^2 < 1 + 10*k_n/n (since 4*k_n/n < 6)
        check((1 + F(2 * k_n, n)) ** 2 < 1 + F(10 * k_n, n), f"ratio bound at n={n}")
        # (g) Dyadic shell occupancy <= n / k_n (since ln(1+x) >= x/2 for 0<=x<=1, s*k_n/n <= ln 2 < 1)
        check(F(2 * k_n, n) <= 1, f"shell bound x<=1 at n={n}")

    # 3. Finite constructive greedy-coprime analogues of EX_W29A_SUPEREXP_NO_GAP at n = 52, 56
    # Here M = n^(n//4) > 5*L_n literally, step factor 6/5 gives (6/5)^n > 2*n and all ratios <= 3/2
    for n in (52, 56):
        M = n ** (n // 4)
        Ln = lcm(*range(1, n + 1))
        check(M > 5 * Ln, f"M > 5*Ln at n={n}")
        q0 = (M + Ln - 1) // Ln
        e = q0 * Ln
        r_num, r_den = 1, 5
        bounds = [(M * (r_den + r_num) ** j) // (r_den ** j) for j in range(n + 1)]
        check(e <= bounds[1], f"e in (I_0, I_1] at n={n}")
        vs = [e]
        running = e
        for j in range(1, n):
            cand = max(bounds[j] + 1, vs[-1] + 1)
            while gcd(cand, running) != 1:
                cand += 1
            check(cand <= bounds[j + 1], f"coprime int found in slot {j} at n={n}")
            vs.append(cand)
            running *= cand
        check(len(vs) == n and len(set(vs)) == n, "distinct")
        check(all(gcd(x, y) == 1 for x, y in combinations(vs, 2)), "coprime")
        check(vs[0] >= M and vs[0] % Ln == 0, "L_n | e and min >= M")
        check(vs[-1] > n * vs[0], "total span > n")
        check(all(F(vs[i + 1], vs[i]) <= F(3, 2) for i in range(n - 1)), "all ratios <= 3/2")
        occ = {}
        for v in vs:
            sh = (v // M).bit_length()
            occ[sh] = occ.get(sh, 0) + 1
        check(max(occ.values()) <= 5, f"small shell occupancy: {max(occ.values())}")
        print(f"  Constructive EX_W29A_SUPEREXP_NO_GAP analogue n={n}: min>={M}, max/min={vs[-1]//vs[0]}, max_occ={max(occ.values())}")
    print("PASS M2B: THM_W29A_MEDIAN_GAP + BARRIER_W29A_SUPEREXP_NO_GAP + finite coprime analogues")


def validate_merged_dag():
    base_claims = {json.loads(l)["id"]: json.loads(l) for l in (BASE / "claims.jsonl").read_text().splitlines() if l.strip()}
    delta_claims = [json.loads(l) for l in (ROOT / "delta_claims.jsonl").read_text().splitlines() if l.strip()]
    delta_ids = [c["id"] for c in delta_claims]
    check(len(delta_ids) == len(set(delta_ids)), "duplicate IDs in delta_claims.jsonl")

    w26b_base = {cid for cid, c in base_claims.items() if "W26B" in cid}
    check(len(w26b_base) == 15, f"expected 15 W26B cards in 29cbb415, got {len(w26b_base)}")
    w26b_delta = {c["id"]: c for c in delta_claims if "W26B" in c["id"]}
    check(set(w26b_delta) == w26b_base, "delta must upgrade all 15 W26B cards")
    for cid, c in w26b_delta.items():
        check(base_claims[cid]["status"] == "PROVED_UNAUDITED", f"{cid} base status")
        check(c["status"] == "AUDITED", f"{cid} upgraded status must be AUDITED")

    new_claims = [c for c in delta_claims if "W26B" not in c["id"]]
    check(len(new_claims) == 4, f"expected 4 new W29A claims, got {len(new_claims)}")
    for c in new_claims:
        check("W29A" in c["id"] and c["id"] not in base_claims, f"collision or bad ID: {c['id']}")
        check(c["status"] == "PROVED_UNAUDITED", f"new claim {c['id']} status must be PROVED_UNAUDITED")

    # Merge claims (upgrading matching W26B IDs in place, appending new W29A)
    merged_claims = dict(base_claims)
    for c in delta_claims:
        merged_claims[c["id"]] = c

    base_objs = yaml.load((BASE / "objects.yaml").read_text(), Loader=graph.CardLoader)
    delta_objs = yaml.load((ROOT / "delta_objects.yaml").read_text(), Loader=graph.CardLoader)
    check(set(delta_objs) == {"objects", "counterexamples"}, "delta_objects sections")
    base_obj_ids = {o["id"] for s in base_objs.values() for o in s}
    delta_obj_map = {}
    for s, items in delta_objs.items():
        for o in items:
            check(o["id"] not in delta_obj_map, f"dup delta obj {o['id']}")
            delta_obj_map[o["id"]] = (s, o)
            if "W26B" in o["id"]:
                check(o["id"] in base_obj_ids and o["status"] == "audited", f"W26B obj upgrade {o['id']}")
            else:
                check("W29A" in o["id"] and o["id"] not in base_obj_ids, f"new obj collision/id {o['id']}")

    merged_objs = {"objects": [], "counterexamples": []}
    for s in ("objects", "counterexamples"):
        for o in base_objs[s]:
            merged_objs[s].append(delta_obj_map[o["id"]][1] if o["id"] in delta_obj_map else o)
        for o in delta_objs[s]:
            if o["id"] not in base_obj_ids:
                merged_objs[s].append(o)

    bp_lines = (ROOT / "blueprint.md").read_text().splitlines()
    check(len(bp_lines) <= 150, f"blueprint.md exceeds 150 lines: {len(bp_lines)}")

    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        t = Path(tmp)
        shutil.copyfile(BASE / "query_graph.py", t / "query_graph.py")
        (t / "claims.jsonl").write_text("\n".join(json.dumps(c, sort_keys=False) for c in merged_claims.values()) + "\n")
        (t / "objects.yaml").write_text(yaml.safe_dump(merged_objs, sort_keys=False))
        subprocess.run([sys.executable, "-OB", str(t / "query_graph.py"), "--validate"], check=True)
    print(f"PASS DAG: blueprint.md={len(bp_lines)} lines, 15 W26B->AUDITED, 4 W26B objs->audited, 4 new W29A claims, 4 new W29A objs/exs, 0 collisions")


if __name__ == "__main__":
    check(sys.flags.optimize >= 1 and sys.dont_write_bytecode, "must run with python3 -OB")
    check_no_floats_or_asserts()
    audit_signed_grid_and_mtorus()
    audit_line_test_and_transfer()
    audit_repairs_w26b()
    check_lever_a()
    check_lever_b()
    validate_merged_dag()
    print("WAVE 29A: ALL EXACT CHECKS PASSED (0 floats, 0 asserts, -OB).")
