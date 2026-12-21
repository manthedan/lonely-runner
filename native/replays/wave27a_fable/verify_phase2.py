#!/usr/bin/env python3
"""Wave 27A Phase 2 exact replay: measure floor direction, uniform-kernel Parseval criterion,
elementary GCD-sum bound, sub-polynomial single-gap constants, Gamma_1 barrier data.

Exact int/Fraction only (zero binary floats). Run: python3 -OB verify_phase2.py
Imports ../native/oracle.py and the Phase 1 helpers in verify.py, both unmodified.
Every check raises ValueError, so -O cannot skip it.
"""
import json
import pathlib
import re
import sys
from fractions import Fraction as Fr
from functools import reduce
from itertools import combinations
from math import comb, gcd, isqrt, lcm

HERE = pathlib.Path(__file__).resolve().parent
NATIVE = HERE.parent / "native"
sys.path.insert(0, str(NATIVE))
sys.path.insert(0, str(HERE))
import oracle  # noqa: E402
import verify as p1  # noqa: E402  (Phase 1: components, width)


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def L(V):
    return oracle.exact_L(list(V))[0]


def measure(U, d):
    """Lebesgue measure of G_d(U) = {t in [0,1) : ||ut|| >= d for all u in U}."""
    return sum((b - a for a, b in p1.components(U, d)), Fr(0))


# ---------- A. direction of the star profile (Synergy 1 premise) ----------

STAR_WITNESSES = [  # (S, d', measure of G_{d'}(S), 1 - d'/L(S))
    ((1, 2, 3), Fr(1, 8), Fr(11, 24), Fr(1, 2)),
    ((1, 2, 3, 4, 5, 6), Fr(1, 9), Fr(23, 135), Fr(2, 9)),
    ((7, 11, 13), Fr(1, 8), Fr(1669, 4004), Fr(3, 4)),
    ((5, 7, 11, 13, 17), Fr(1, 12), Fr(14519, 39270), Fr(5, 6)),
    ((1, 2, 3, 4, 5, 6, 7, 8, 9), Fr(1, 13), Fr(211, 1638), Fr(3, 13)),
]


def star_floor():
    for S, d, lam, claimed in STAR_WITNESSES:
        Ls, ke = L(S), oracle.exact_k_eff(list(S))
        check(d < Ls and measure(S, d) == lam and 1 - d / Ls == claimed, f"star witness data {S}")
        check(lam < claimed, f"claimed floor 1-d'/L survives on {S}")
        check(1 - 2 * ke * d <= lam <= 1 - d / Ls, f"audited window fails on {S}")
    strict = total = 0
    for S in combinations(range(1, 9), 3):
        if reduce(gcd, S) != 1:
            continue
        Ls, ke = L(S), oracle.exact_k_eff(list(S))
        for frac in (Fr(1, 2), Fr(3, 4), Fr(9, 10)):
            d = frac * Ls
            lam = measure(S, d)
            check(1 - 2 * ke * d <= lam <= 1 - d / Ls, f"audited window fails on {S}")
            total += 1
            strict += lam < 1 - d / Ls
    check(strict == total, "some 3-set meets the claimed floor")
    for v in (1, 3, 7):  # one runner: equality, so the audited upper bound is sharp
        check(measure((v,), Fr(1, 5)) == 1 - Fr(1, 5) / L((v,)), "single-runner equality")
    return total


# ---------- B. uniform kernel: exact Parseval sum, criteria, annihilation ----------

def U2(x, e):
    """Second antiderivative of the uniform density on [-e, e]."""
    if x <= -e:
        return Fr(0)
    if x >= e:
        return Fr(x)
    return (x + e) ** 2 / (4 * e)


def umass(T, lam, e, v, d):
    """mu(B_v(d)) for mu = U_[-e,e] * 1_T / lam, T a union of intervals of total length lam."""
    total = Fr(0)
    for p, q in T:
        lo = ((p - e) * v).numerator // ((p - e) * v).denominator - 1
        hi = ((q + e) * v).numerator // ((q + e) * v).denominator + 2
        for a in range(lo, hi):
            c1, c2 = Fr(a - d) / v, Fr(a + d) / v
            total += U2(q - c1, e) - U2(p - c1, e) - U2(q - c2, e) + U2(p - c2, e)
    return total / lam


def P(l, e):
    """sum_{i != 0} |psi^(i l)|^2 for psi uniform on [-e, e]: f(1-f)/(n+f)^2 with 2el = n+f."""
    x = 2 * e * l
    f = x - x.numerator // x.denominator
    return f * (1 - f) / (x * x)


def Q(fast, e):
    return sum(P(lcm(a, b), e) for a in fast for b in fast)


def gamma(fast, beta=1):
    return sum(Fr(min(fast), lcm(a, b)) ** beta for a in fast for b in fast)


def uniform_parseval():
    for num in range(1, 400):  # shape of P on a rational grid x = 2*eps*l
        x = Fr(num, 37)
        p = P(1, x / 2)
        check(0 <= p <= 1 / x and p <= 1 / (4 * x * x), "P bounds")
        check((p == 0) == (x.denominator == 1), "P vanishes exactly at integers")
        if x < 1:
            check(p == 1 / x - 1, "P below the first zero")
    check(P(1, Fr(1, 2000)) == 999, "constant 2 is attained in the limit eps*l -> 0")
    tight, count = Fr(0), 0
    for slow, d, delta, fasts in (
            ((1, 2), Fr(1, 5), Fr(1, 20), ((3,), (4,), (5,), (3, 5), (6, 9), (7, 9), (12, 18), (30, 45, 60), (41, 43),
                                           (40, 60), (80, 120, 160))),
            ((1, 2, 3), Fr(1, 7), Fr(1, 28), ((4,), (5,), (7,), (4, 6), (8, 12), (25, 35, 49), (64, 81), (84, 168),
                                              (56, 84, 112)))):
        T = p1.components(slow, d + delta)
        lam = sum(b - a for a, b in T)
        e = delta / max(slow)
        for a, b in T:  # the smoothed support stays inside G_d(slow)
            check(any(x <= a - e and b + e <= y for x, y in p1.components(slow, d)), "support leaves G_d")
        for fast in fasts:
            count += 1
            masses = [umass(T, lam, e, v, d) for v in fast]
            E = sum(abs(m - 2 * d) for m in masses)
            q = Q(fast, e)
            scale = 4 * d * d * (1 - lam) / lam
            check(E * E <= scale * q, f"master bound fails on {slow}+{fast}")
            check(q <= gamma(fast) / (2 * e * min(fast)), "Q <= Gamma_1 form")
            check(q <= gamma(fast, 2) / (16 * e * e * min(fast) ** 2), "Q <= Gamma_2 form")
            if all((2 * e * v).denominator == 1 for v in fast):  # annihilation: exact masses
                check(q == 0 and E == 0, "annihilated speeds must have mass exactly 2d")
            elif q:
                tight = max(tight, E * E / (scale * q))
            V = tuple(slow) + tuple(fast)
            if sum(masses) < 1:  # measure transfer
                check(measure(V, d) >= lam * (1 - sum(masses)), f"measure transfer fails on {V}")
    return tight, count


def scaled(base, H, threshold_sq):
    """Smallest dilate m*base with (min/H)^2 > threshold_sq."""
    m = isqrt(int(threshold_sq * H * H / min(base) ** 2)) + 1
    while Fr(m * min(base), H) ** 2 <= threshold_sq:
        m += 1
    return tuple(m * b for b in base)


def criteria_oracle():
    hits = {"G1": 0, "G2": 0, "lift": 0}
    heavy = {(1, 2, 3), (1, 2, 3, 4), (3, 4, 5, 7)}  # slow sets on which the 3-speed G1 instance is replayed
    for slow in ((1, 2), (1, 2, 3), (1, 3, 4), (2, 3, 5), (1, 2, 3, 4), (1, 4, 5, 6), (3, 4, 5, 7), (1, 2, 3, 4, 5)):
        H, r, Ls = max(slow), len(slow), L(slow)
        for base in ((1,), (2, 3), (3, 5), (2, 3, 4), (3, 4, 6, 8)):
            s = len(base)
            d = Fr(1, r + s + 1)
            if not (2 * d * s < 1 and Ls > d):
                continue
            dp = (d + Ls) / 2  # any level strictly between d and L(S)
            delta = dp - d
            T = p1.components(slow, dp)
            lam = sum(b - a for a, b in T)
            check(lam > 0, "instance setup")
            e = delta / H
            thr1 = 2 * d * d * (1 - lam) * gamma(base) / (lam * delta * (1 - 2 * d * s) ** 2)
            thr2_sq = d * d * (1 - lam) * gamma(base, 2) / (4 * lam * delta ** 2 * (1 - 2 * d * s) ** 2)
            for name, thr_sq in (("G1", thr1 * thr1), ("G2", thr2_sq)):
                if name == "G1" and (s >= 4 or (s == 3 and slow not in heavy)):
                    continue  # same statement, only slower for the oracle
                fast = scaled(base, H, thr_sq)
                check(sum(umass(T, lam, e, v, d) for v in fast) < 1, f"{name}: mass sum >= 1 on {slow}+{fast}")
                check(L(slow + fast) > d, f"{name}: oracle refutes {slow}+{fast}")
                hits[name] += 1
    # the criteria are not vacuous: on the tight set [5] = {1,2,3} + {4,5} they fail, and L = d there
    d, dp = Fr(1, 6), Fr(5, 24)
    lam = measure((1, 2, 3), dp)
    check(L((1, 2, 3, 4, 5)) == d and Fr(4, 3) <= 2 * d * d * (1 - lam) * gamma((4, 5)) / (lam * (dp - d) * (1 - 4 * d) ** 2),
          "tight set must fail the criterion")
    # common-divisor lift: gcd(F) * W_d(S) >= 1 and 2ds < 1 (balanced splits included)
    for slow, bases in (((1, 2, 3), ((1,), (1, 2), (2, 3, 5), (1, 2, 3))), ((1, 3, 4), ((1, 2), (3, 4, 5))),
                        ((2, 3, 5), ((1, 2), (1, 3, 4))), ((1, 2, 3, 4), ((1, 2, 3), (2, 3, 5, 7)))):
        for base in bases:
            s = len(base)
            d = Fr(1, len(slow) + s + 1)
            W = p1.width(slow, d)[0]
            check(W > 0 and 2 * d * s < 1 and reduce(gcd, base) == 1, "lift setup")
            g = -(-W.denominator // W.numerator)  # ceil(1/W)
            fast = tuple(g * b for b in base)
            check(g * W >= 1 and L(slow + fast) > d, f"lift: oracle refutes {slow}+{fast}")
            hits["lift"] += 1
    return hits


# ---------- C. constants ----------

LAM0 = Fr(1, 10 ** 14)  # THM_GAIN55 measure floor at level 211/(400 r), r >= 2


def coeff(k, r, x):
    """c(k,r,x): min(F)/H > c * ((1-lam)/lam) * Gamma_1/s suffices when lam = measure of G_{x/r}(S)."""
    s = k - r
    return Fr(2 * r * s * (k + 1)) / ((x * (k + 1) - r) * (2 * r - k + 1) ** 2)


def window(k):
    return [r for r in range(max(2, (k + 1) // 2), k) if 400 * r < 211 * (k + 1)]


def constants():
    x0 = Fr(211, 400)
    for k, r in ((3, 2), (50, 26), (1000, 518), (300000, 155503)):
        s, d = k - r, Fr(1, k + 1)
        delta = x0 / r - d
        direct = 2 * d * d / (delta * (1 - 2 * d * s) ** 2)
        closed = Fr(800 * r * (k + 1), (2 * r - k + 1) ** 2 * (211 * (k + 1) - 400 * r))
        check(delta > 0 and direct == closed == coeff(k, r, x0) / s, "C_1 algebra")
        old = Fr(3200 * r * (k + 1), 3 * (2 * r - k + 1) ** 2 * (211 * (k + 1) - 400 * r))
        check(4 * closed == 3 * old, "uniform kernel is 3/4 of the Phase 1 triangle constant")
        c2 = d / (2 * delta * (1 - 2 * d * s))
        check(c2 == Fr(200 * r * (k + 1), (211 * (k + 1) - 400 * r) * (2 * r - k + 1)), "C_2 algebra")
    check(coeff(3, 2, x0) == Fr(400, 11), "C_1(3,2)*s")
    phi = lambda u, x=x0: 2 * u * (1 - u) / ((x - u) * (2 * u - 1) ** 2)  # noqa: E731
    psi = lambda u: u / (2 * (x0 - u) * (2 * u - 1))  # noqa: E731
    best = {}
    for k in list(range(3, 400)) + [1000, 300000]:
        check(window(k), f"empty window at k={k}")
        for r in window(k):
            u = Fr(r, k + 1)
            if 2 * r == k + 1:
                continue  # u = 1/2: phi and psi are infinite there, nothing to check
            check(coeff(k, r, x0) <= phi(u), "c(k,r,x) <= phi_x(r/(k+1))")
            check(Fr(200 * r * (k + 1), (211 * (k + 1) - 400 * r) * (2 * r - k + 1)) ** 2 * (k - r)
                  <= psi(u) ** 2 * (1 - u) * (k + 1), "C_2^2 s <= psi(u)^2 (1-u)(k+1)")
        best[k] = min(coeff(k, r, x0) for r in window(k))
    grid = [Fr(j, 100000) for j in range(50001, 52750)]
    phi_min = min(phi(u) for u in grid)
    check(phi_min == phi(Fr(51834, 100000)) and 40516 < phi_min < 40517, "min phi = 40516.43 at u = 0.51834")
    check(all(v < phi_min for v in best.values()) and 40500 < best[300000], "coefficient tends to min phi from below")
    check(Fr(40517) * (1 - LAM0) / LAM0 < 4052 * 10 ** 15, "4.052*10^18 replaces 5.41*10^18")
    psi_min = min(psi(u) ** 2 * (1 - u) for u in grid)  # Gamma_2 route: ratio > C_2 sqrt((1-lam) Gamma_2/lam), Gamma_2 <= s H_s
    check(473 ** 2 < psi_min < 474 ** 2, "Gamma_2 route coefficient is about 4.74*10^9 * sqrt((k+1)*H_s)")
    # 4.74*10^9 sqrt(k H_k) < 661 k at k = 2*10^15 (H_k < 1 + ln k < 37 there)
    check(474 ** 2 * 10 ** 14 * 37 < 661 ** 2 * 2 * 10 ** 15, "crossover with the Phase 1 ratio 661k")
    for k, r in ((40, 30), (4000, 3000)):  # LRC level x = r/(r+1): coefficient 2(r+1)(k+1)/(2r-k+1)^2
        check(coeff(k, r, Fr(r, r + 1)) == Fr(2 * (r + 1) * (k + 1), (2 * r - k + 1) ** 2), "LRC-level coefficient")
    check(Fr(599, 100) < coeff(4000, 3000, Fr(3000, 3001)) < 6, "LRC-level coefficient is 6 at r = 3k/4")
    # other levels x/r (a floor lam_0 there is a hypothesis, not a theorem): coefficient of Gamma_1/(s*lam_0)
    for x, k, lo, hi in ((Fr(5355, 10000), 300000, 18800, 18830), (Fr(3, 5), 3000, 819, 821), (Fr(3, 4), 3000, 47, 48)):
        v = min(coeff(k, r, x) for r in range(k // 2 + 1, k) if x * (k + 1) > r)
        check(lo < v < hi, f"coefficient at level {x}")
    # k_eff class: S = [r], union-bound floor lam >= 1 - 2 k_eff d' with k_eff([r]) = sum_{q<=r} phi(q)/q
    ph = phi_table(1300)
    check(oracle.exact_k_eff(list(range(1, 41))) == sum(Fr(ph[q], q) for q in range(1, 41)), "k_eff([40])")
    k, r = 2000, 1300
    ke = sum(Fr(ph[q], q) for q in range(1, r + 1))
    x = Fr(74, 100)
    lam = 1 - 2 * ke * x / r
    c = coeff(k, r, x) * (1 - lam) / lam
    check(lam > Fr(1, 10) and 480 < c < 520, "interval slow set: coefficient about 5.0*10^2")
    return best[300000]


# ---------- D. elementary GCD-sum bound ----------

def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p::p] = bytearray(len(range(p * p, n + 1, p)))
    return [p for p in range(n + 1) if sieve[p]]


def prime_divisors(D):
    out = set()
    for m in D:
        p = 2
        while p * p <= m:
            if m % p == 0:
                out.add(p)
                while m % p == 0:
                    m //= p
            p += 1
        if m > 1:
            out.add(m)
    return sorted(out)


def zero_sum_counts(n, T):
    """N_t(n) = #{e in Z^n : sum e = 0, sum |e| = 2t}, 0 <= t <= T."""
    cur = {(0, 0): 1}
    for _ in range(n):
        nxt = {}
        for (sm, ab), c in cur.items():
            for e in range(ab - 2 * T, 2 * T - ab + 1):
                key = (sm + e, ab + abs(e))
                nxt[key] = nxt.get(key, 0) + c
        cur = nxt
    return [cur.get((0, 2 * t), 0) for t in range(T + 1)]


SCALE = 10 ** 9


def inv_sqrt_up(m):
    """Integer u with u/SCALE >= 1/sqrt(m)."""
    return SCALE * SCALE // isqrt(m * SCALE * SCALE) + 1


def gcd_sum():
    sets = {"[40]": list(range(1, 41)),
            "div": [2 ** a * 3 ** b * 5 ** c for a in range(6) for b in range(4) for c in range(3)],
            "smooth": [n for n in range(1, 2001) if max(prime_divisors([n]) or [1]) <= 7],
            "primes": primes_upto(200)[5:35],
            "codiv": [2520 // d for d in range(1, 11)]}
    for name, D in sets.items():
        s = len(D)
        for v in D:  # heights of the ratios in one row: the i-th smallest is at least sqrt(i)
            hs = sorted(max(v, w) // gcd(v, w) for w in D)
            check(all(h * h >= i for i, h in enumerate(hs, 1)), f"height count fails in {name}")
            check(all(Fr(min(D), lcm(v, w)) <= Fr(gcd(v, w), max(v, w)) for w in D), "min/lcm <= 1/height")
        g1, g2 = gamma(D), gamma(D, 2)
        check(g2 <= s * sum(Fr(1, i) for i in range(1, s + 1)), f"Gamma_2 <= s*H_s fails on {name}")
        check(g1 <= s * (2 * isqrt(s) + 1) and g1 * g1 <= 4 * s ** 3, f"Gamma_1 <= 2 s^(3/2) fails on {name}")
        # Poisson-Hoelder with exact norms, n = 2 and n = 3 (all primes of D, no truncation)
        G_up = sum(inv_sqrt_up((v // gcd(v, w)) * (w // gcd(v, w))) for v in D for w in D)
        check(g1 * SCALE <= G_up, "Gamma_1 <= G(F)")
        I2 = I3 = Fr(1)
        for p in prime_divisors(D):
            x = Fr(1, p)
            I2 *= (1 + x) / (1 - x)
            I3 *= (1 + 4 * x + x * x) / (1 - x) ** 2
        check(Fr(G_up, SCALE) ** 2 <= s ** 3 * I2, f"Hoelder n=2 fails on {name}")
        check(Fr(G_up, SCALE) ** 3 <= s ** 4 * I3, f"Hoelder n=3 fails on {name}")
    # Step 45 on a set with primes above s^2: three classes of size 5 (rough parts 1, 1009, 1013), s = 15
    base = (1, 2, 3, 4, 6)
    D = [q * b for q in (1, 1009, 1013) for b in base]
    s = len(D)
    up = lambda v, w: inv_sqrt_up((v // gcd(v, w)) * (w // gcd(v, w)))  # noqa: E731
    rough = lambda v: 1009 if v % 1009 == 0 else 1013 if v % 1013 == 0 else 1  # noqa: E731
    cross = sum(up(v, w) for v in D for w in D if rough(v) != rough(w))
    inside = sum(up(v, w) for v in base for w in base)
    check(s * s < 1009 and cross < s * SCALE, "pairs in different rough classes contribute less than s")
    check(sum(up(v, w) for v in D for w in D) == cross + 3 * inside, "class decomposition")
    check(Fr(inside, SCALE) ** 2 <= 5 ** 3 * Fr(3, 1) * Fr(4, 2), "Hoelder n=2 inside one class (primes 2, 3)")
    # int P_r^n = sum_t N_t(n) r^(2t) <= (1 - n r^2)^(-n): termwise domination
    for n in range(1, 7):
        nt = zero_sum_counts(n, 7)
        for t in range(8):
            c = comb(n + t - 1, t)
            check(nt[t] <= c * c and c <= n ** t and nt[t] <= c * n ** t, f"N_t({n}) domination at t={t}")
    check(zero_sum_counts(2, 7) == [1] + [2] * 7 and zero_sum_counts(3, 7) == [1] + [6 * t for t in range(1, 8)],
          "closed forms of N_t for n = 2, 3")
    for p in (5, 7, 11, 101, 1009):
        x = Fr(1, p)
        check((1 + x) / (1 - x) <= (1 - 2 * x) ** -2 and (1 + 4 * x + x * x) / (1 - x) ** 2 <= (1 - 3 * x) ** -3, "norm bound")
        for n in range(1, p // 2 + 1):
            check(Fr(p, p - n) <= 1 + Fr(2 * n, p), "p/(p-n) <= 1 + 2n/p for p >= 2n")
    check(all(len(primes_upto(2 * n - 1)) <= n for n in range(1, 200)), "at most n primes below 2n")
    check(Fr(1414213563, 10 ** 9) ** 2 > 2 and Fr(2414213563, 414213563) < 6, "(sqrt2+1)/(sqrt2-1) < 6")
    # primes: prod_{p <= x} p < 4^x, so fewer than 2^(j+2)/j primes in (2^j, 2^(j+1)]
    ps = primes_upto(2 ** 16)
    prod = 1
    for p in ps:
        prod *= p
        check(prod < 1 << (2 * p), f"primorial bound fails at {p}")
    for j in range(1, 16):
        check(j * sum(1 for p in ps if 2 ** j < p <= 2 ** (j + 1)) < 2 ** (j + 2), f"dyadic prime count j={j}")
    harm = Fr(0)
    for m in range(1, 2 ** 10):
        harm += Fr(1, m)
        check(harm <= m.bit_length(), "H_m <= bit length of m")
    # rate: Gamma_1/s < 1 + s^(1/n) * 6^n * e^(n(1+8a)), a = bit length of ceil(2 log2 s) - 1; e < 2.719
    demo = []
    for m, n, bound_exp in ((4000, 5, 2000), (40000, 16, 6666)):  # s = 2^m; bound_exp <= m/2 resp. m/6
        a = (2 * m - 1).bit_length()
        E = n * (1 + 8 * a)
        check(m % n == 0 and 1000 ** E + 2 ** (m // n) * 6 ** n * 2719 ** E <= 2 ** bound_exp * 1000 ** E,
              f"rate demo at s=2^{m}")
        demo.append((m, n, bound_exp))
    return demo


# ---------- E. Gamma_1 barrier data ----------

def phi_table(N):
    ph = list(range(N + 1))
    for p in range(2, N + 1):
        if ph[p] == p:
            for m in range(p, N + 1, p):
                ph[m] -= ph[m] // p
    return ph


def gcd_pair_sum(D, ph):
    """sum_{d,d' in D} gcd(d,d') = sum_g phi(g) #{d in D : g | d}^2."""
    N = max(D)
    mem = bytearray(N + 1)
    for d in D:
        mem[d] = 1
    return sum(ph[g] * sum(mem[g::g]) ** 2 for g in range(1, N + 1))


def smooth_numbers(N, y):
    out = [1]
    for p in primes_upto(y):
        new = []
        for n in out:
            while n <= N:
                new.append(n)
                n *= p
        out = new
    return sorted(out)


def families():
    ph = phi_table(200000)
    codiv = lambda s: sum(ph[g] * (s // g) ** 2 for g in range(1, s + 1))  # noqa: E731
    for s in range(1, 13):  # D-form: Gamma_1({n/d}) = sum gcd(d,d') / max D
        n = reduce(lcm, range(1, s + 1))
        check(gamma([n // d for d in range(1, s + 1)]) == Fr(codiv(s), s), f"D-form identity at s={s}")
        check(gcd_pair_sum(list(range(1, s + 1)), ph) == codiv(s), "phi form of the gcd sum")
    D = [6, 10, 15, 21, 35]
    n = reduce(lcm, D)
    check(gamma([n // d for d in D]) == Fr(sum(gcd(a, b) for a in D for b in D), max(D)), "D-form identity")
    harm = Fr(0)
    for s in range(1, 1501):  # co-divisor sets: Gamma_1/s >= (H_s - 2)/2
        harm += Fr(1, s)
        check(2 * codiv(s) >= s * s * (harm - 2), f"co-divisor floor fails at s={s}")
    check(codiv(1000) == 4449880 and 7243 * 10 ** 7 < codiv(100000) < 7244 * 10 ** 7, "co-divisor values")
    cop = [0]  # cop[m] = number of coprime pairs in [m]^2 = 2*(phi(1)+...+phi(m)) - 1; it exceeds m^2/2
    for m in range(1, 1501):
        cop.append(cop[-1] + 2 * ph[m] - (m == 1))
        check(2 * cop[m] > m * m, f"coprime pair density at m={m}")
    check(cop[12] == sum(1 for a in range(1, 13) for b in range(1, 13) if gcd(a, b) == 1), "coprime pair count")
    for s in (1, 2, 7, 60, 1500):  # grouping the gcd sum by the value of the gcd
        check(sum(g * cop[s // g] for g in range(1, s + 1)) == codiv(s), f"gcd sum by gcd value at s={s}")
    divs = [1]
    for p in (2, 3, 5, 7, 11):  # divisor sets of squarefree integers: Gamma_1/s = prod (p+3)/(2p) <= 5/4
        divs += [d * p for d in divs]
        check(gamma(divs) / len(divs) == reduce(lambda a, b: a * b, (Fr(q + 3, 2 * q) for q in prime_divisors(divs)))
              <= Fr(5, 4), "squarefree divisor sets")
    data = {}
    for y, N, s_expect, lo, hi, gain in ((19, 20000, 1641, Fr(615, 100), Fr(616, 100), Fr(5, 4)),
                                         (47, 200000, 14114, Fr(945, 100), Fr(946, 100), Fr(3, 2))):
        D = smooth_numbers(N, y)
        s = len(D)
        ratio = Fr(gcd_pair_sum(D, ph), max(D) * s)
        check(s == s_expect and lo < ratio < hi, f"smooth family y={y}: s={s}")
        check(ratio > gain * Fr(codiv(s), s * s), f"smooth set y={y} must beat the co-divisor set of equal size")
        data[(y, N)] = (s, ratio)
    B = 30  # Farey fractions a/b <= 1, b <= B, as R with max 1: Gamma_1 = sum gcd(a,a')/lcm(b,b')
    R = [(a, b) for b in range(1, B + 1) for a in range(1, b + 1) if gcd(a, b) == 1]
    M = reduce(lcm, range(1, B + 1)) ** 2
    tot = sum(gcd(a, a2) * gcd(b, b2) * (M // (b * b2)) for a, b in R for a2, b2 in R)
    check(len(R) == 278 and Fr(433, 100) < Fr(tot, M * len(R)) < Fr(434, 100), "Farey family")
    return data


# ---------- delta cards: schema, prefixes, collisions, dangling references ----------

CLAIM_STATUS = {"theorem": {"PROVED_UNAUDITED"}, "barrier": {"PROVED_UNAUDITED"},
                "falsified": {"FALSIFIED"}, "open_bridge": {"OPEN"}}
PREFIX = {"theorem": "THM_W27A_", "barrier": "BARRIER_W27A_", "falsified": "FALSE_W27A_", "open_bridge": "OPEN_W27A_"}
PHASE1_CLAIMS = ["THM_W27A_EXACT_DECOUPLING", "THM_W27A_ANNIHILATOR_KERNEL", "THM_W27A_SINGLE_GAP",
                 "THM_W27A_SINGLE_GAP_RATIOS", "THM_W27A_WIDTH_TABLE", "THM_W27A_SQRT_FAMILY",
                 "FALSE_W27A_WIDTH_OMEGA_ONE", "BARRIER_W27A_SINGLE_INTERVAL", "THM_W27A_PARSEVAL_MULTI",
                 "OPEN_W27A_WIDTH_EXPONENT"]
PHASE2_CLAIMS = ["FALSE_W27A_STAR_FLOOR", "THM_W27A_UNIFORM_PARSEVAL", "THM_W27A_COMMON_DIVISOR_LIFT",
                 "THM_W27A_MEASURE_FLOOR_RATIOS", "THM_W27A_GCD_SUM_ELEMENTARY", "THM_W27A_SUBPOLY_SINGLE_GAP",
                 "BARRIER_W27A_GAMMA1_UNBOUNDED", "OPEN_W27A_GAMMA1_ORDER"]
PHASE1_OBJECTS = ["OBJ_W27A_KERNEL_EXCESS", "OBJ_W27A_PHI_ALPHA", "OBJ_W27A_GAMMA1",
                  "EX_W27A_TWO_BLOCK", "EX_W27A_SMALL_EXTREMALS", "EX_W27A_UNORDERED_SLOW"]
PHASE2_OBJECTS = ["OBJ_W27A_GAMMA_BETA", "EX_W27A_STAR_FLOOR_WITNESS", "EX_W27A_CODIVISOR", "EX_W27A_SMOOTH_WINDOW"]


def cards():
    pat = re.compile(r"^\s*- id:\s*(\S+)\s*$", re.M)
    native_claims = [json.loads(x) for x in (NATIVE / "claims.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    native = {c["id"] for c in native_claims}
    check(len(native) == len(native_claims) >= 394, f"native claim count {len(native)} < 394 (base 29cbb415)")
    native_obj = set(pat.findall((NATIVE / "objects.yaml").read_text(encoding="utf-8")))
    text = (HERE / "delta_objects.yaml").read_text(encoding="utf-8")
    check("\t" not in text and all(line.count('"') % 2 == 0 for line in text.splitlines()), "yaml quoting")
    delta_obj = pat.findall(text)
    check(len(delta_obj) == len(set(delta_obj)), "duplicate delta object ids")
    check(set(delta_obj) == set(PHASE1_OBJECTS + PHASE2_OBJECTS), "delta object list")
    check(all(i.startswith(("OBJ_W27A_", "EX_W27A_")) for i in delta_obj), "object prefix")
    check(not (set(delta_obj) & (native | native_obj)), "object id collision with native")
    head, sep, tail = text.partition("\ncounterexamples:")
    check(sep and "objects:" in head, "objects / counterexamples sections")
    for block in re.split(r"\n(?=  - id:)", head)[1:]:
        check(pat.findall(block)[0].startswith("OBJ_W27A_"), "object in wrong section")
        for key in ("kind:", "symbol:", "definition:", "invariants:", "status:", "source:"):
            check(f"\n    {key}" in block, f"object card missing {key}")
        check(re.search(r"\n    kind: proto_definition\n", block) and
              re.search(r"\n    status: (proved_unaudited|open_investigation)\n", block + "\n"), "object kind/status")
    for block in re.split(r"\n(?=  - id:)", tail)[1:]:
        check(pat.findall(block)[0].startswith("EX_W27A_"), "example in wrong section")
        for key in ("kind:", "definition:", "properties:"):
            check(f"\n    {key}" in block, f"example card missing {key}")
        check(re.search(r"\n    kind: (finite_set|finite_family|family)\n", block), "example kind")
    claims = [json.loads(x) for x in (HERE / "delta_claims.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    ids = [c["id"] for c in claims]
    check(ids == PHASE1_CLAIMS + PHASE2_CLAIMS, "delta claim list (Phase 1 cards first, then Phase 2)")
    check(not (set(ids) & (native | native_obj | set(delta_obj))), "claim id collision with native")
    known = native | set(ids)
    for c in claims:
        check(set(c) == {"id", "kind", "status", "hypotheses", "conclusion", "depends_on", "killed_by", "source"},
              f"{c.get('id')}: fields")
        check(c["status"] in CLAIM_STATUS.get(c["kind"], ()), f"{c['id']}: kind/status")
        check(c["id"].startswith(PREFIX[c["kind"]]) and re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", c["id"]), f"{c['id']}: id")
        for key in ("hypotheses", "conclusion", "source"):
            check(isinstance(c[key], str) and c[key].strip(), f"{c['id']}: empty {key}")
        for key in ("depends_on", "killed_by"):
            check(isinstance(c[key], list) and len(set(c[key])) == len(c[key]), f"{c['id']}: {key}")
        check(all(dep in known and dep != c["id"] for dep in c["depends_on"]), f"{c['id']}: dangling depends_on")
        check(all(x in known | native_obj | set(delta_obj) for x in c["killed_by"]), f"{c['id']}: dangling killed_by")
        check((c["kind"] == "falsified") == bool(c["killed_by"]), f"{c['id']}: killed_by usage")
    order = {c["id"]: i for i, c in enumerate(claims)}
    check(all(order.get(dep, -1) < order[c["id"]] for c in claims for dep in c["depends_on"]), "delta DAG order")
    by_id = {c["id"]: c for c in claims}
    check("THM_GAIN55" in by_id["THM_W27A_SUBPOLY_SINGLE_GAP"]["depends_on"], "main theorem must cite its measure floor")
    check(by_id["FALSE_W27A_STAR_FLOOR"]["killed_by"] == ["EX_W27A_STAR_FLOOR_WITNESS"], "star floor witness")
    n1 = len((HERE / "blueprint.md").read_text(encoding="utf-8").splitlines())
    n2 = len((HERE / "blueprint_phase2.md").read_text(encoding="utf-8").splitlines())
    check(n1 <= 150 and n2 <= 100, f"blueprint lengths {n1}, {n2}")
    return len(claims), len(delta_obj), n2, len(native)


def main():
    n_star = star_floor()
    tight, n_inst = uniform_parseval()
    hits = criteria_oracle()
    c_unc = constants()
    demo = gcd_sum()
    data = families()
    n_claims, n_obj, n_lines, n_native = cards()
    print(f"A star profile: claimed floor 1-d'/L fails on {len(STAR_WITNESSES)} witnesses and all {n_star} 3-set samples; "
          "audited window (1-2 k_eff d')_+ <= lam <= 1-d'/L holds")
    print(f"B uniform kernel: master bound holds on {n_inst} instances (largest E^2/bound = {tight.numerator}/{tight.denominator}); "
          "annihilated speeds have mass exactly 2d")
    print("B criteria confirmed by oracle.exact_L:", hits)
    print(f"C constants: unconditional coefficient {c_unc.numerator // c_unc.denominator} at k=300000, limit 40516.43, "
          "times (1-lam)/lam < 10^14: 4.052*10^18 * Gamma_1/s; Gamma_2 route 4.74*10^9 * sqrt(k*H_k)")
    print("D GCD sum: row heights, Gamma_2 <= s*H_s, Poisson-Hoelder n=2,3 on 5 sets, N_t domination, primorial < 4^x;",
          "rate demo (log2 s, n, log2 bound):", demo)
    print("E Gamma_1/s:", {f"{y}-smooth<={N}": f"s={s}, {r.numerator}/{r.denominator}" for (y, N), (s, r) in data.items()})
    print(f"cards: {n_claims} claims, {n_obj} objects/examples, blueprint_phase2 {n_lines} lines; "
          f"no collisions, no dangling refs against native ({n_native} claims)")
    print("WAVE 27A PHASE 2 VERIFY: ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
