#!/usr/bin/env python3
"""Wave 16B Phase 3 exact replay: annulus floor, essential-hole floor, rate 1/log k on two classes.

int/Fraction only; every check raises ValueError on failure (safe under python3 -OB).
Imports ../native/oracle.py unmodified and the Phase 1/2 engines verify.py, verify_phase2.py unmodified.
Step numbers refer to blueprint_phase3.md.
"""
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "native"))
sys.path.insert(0, str(HERE))

from fractions import Fraction as F
from functools import reduce
from itertools import combinations
from math import gcd

from oracle import euler_phi, exact_L  # noqa: E402
from verify import check, killers  # noqa: E402
from verify_phase2 import family, least_coprime, stats  # noqa: E402


def units(M, n):
    """The first n positive integers coprime to M: u_1(M) = 1 < u_2(M) = p(M) < ..."""
    out, e = [], 1
    while len(out) < n:
        if gcd(e, M) == 1:
            out.append(e)
        e += 1
    return out


def holes(V):
    q = len(V) + 2
    return [M for M in range(2, q) if all(v % M for v in V)]


def reach(V, y, e):
    """Step 50 one-sided reach bound at j/y towards the class e mod y: min((2q-y)/(yqH), (q-y)/(yq v1(e)))."""
    q, H = len(V) + 2, max(V)
    cls = [v for v in V if (v - e) % y == 0]
    far = F(2 * q - y, y * q * H)
    return min(far, F(q - y, y * q * max(cls))) if cls else far


def hole_floor(V, M):
    """Step 51: max over units e of reach(e) + reach(-e); a lower bound for W_{1/q}(V) at a hole M."""
    return max(reach(V, M, e) + reach(V, M, -e) for e in range(1, M) if gcd(e, M) == 1)


def home_width(cs, den, j, M):
    home = [c for c in cs if c[0] * M <= j * den <= c[1] * M]
    check(len(home) == 1, "the point j/M lies in exactly one component")
    return F(home[0][1] - home[0][0], den)


# ---------- Steps 50-51: annulus floor, essential-hole floor ----------

def floors_on(V):
    """Check Steps 50-51 on one set. Returns (number of annuli, number of holes, number of hole points)."""
    V = sorted(V)
    q, H = len(V) + 2, V[-1]
    WH, mu, nd, cs, den = stats(V)
    check(WH >= 1 - F(1, q) - F(H, q * V[0]), f"Step 50 at y = 1 for {V}")
    ann = pts = 0
    hs = holes(V)
    for y in range(2, q):
        mult = [v // y for v in V if v % y == 0]
        if mult:
            c1 = min(mult)
            check(WH * y * q * c1 >= (q - y) * c1 - H, f"Step 50 crude form {V} y={y}")
        for j in range(1, y):
            if gcd(j, y) != 1:
                continue
            e = pow(j, -1, y)
            if not mult:
                check(home_width(cs, den, j, y) >= reach(V, y, e) + reach(V, y, -e),
                      f"Step 51 hole {y} unit {e} in {V}")
                pts += 1
                continue
            lo, hi = F(j, y) + F(1, q * y * c1), F(j, y) + reach(V, y, -e)
            if lo <= hi:
                ln, ld, hn, hd = lo.numerator, lo.denominator, hi.numerator, hi.denominator
                check(sum(1 for c in cs if c[0] * ld <= ln * den and hn * den <= c[1] * hd) == 1,
                      f"Step 50 annulus at {j}/{y} in {V}")
                ann += 1
    for M in hs:
        check(exact_L(V)[0] >= F(1, M) if len(V) <= 4 and H <= 14 else True, f"Step 51 L >= 1/M {V}")
        tops = [max(v for v in V if (v - e) % M == 0) for e in range(1, M)
                if gcd(e, M) == 1 and any((v - e) % M == 0 for v in V)]
        bound = F(1, M) * min(1, F((q - M) * H, q * min(tops))) if tops else F(1, M)
        check(WH >= hole_floor(V, M) * H >= bound and WH * M * q >= 2 * (q - M), f"Step 51 hole floor {V} M={M}")
    return ann, len(hs), pts


def lcg_sets(n_sets, size, top, seed):
    """Deterministic pseudo-random size-subsets of [1, top] (integer LCG, no floats)."""
    x, out = seed, []
    while len(out) < n_sets:
        S = set()
        while len(S) < size:
            x = (x * 6364136223846793005 + 1442695040888963407) % (1 << 64)
            S.add(1 + (x >> 33) % top)
        out.append(sorted(S))
    return out


def check_floors():
    n_sets = n_ann = n_holes = n_pts = 0
    pool = [V for n, Hmax in ((2, 30), (3, 20), (4, 14), (5, 12))
            for V in combinations(range(1, Hmax + 1), n) if reduce(gcd, V) == 1]
    pool += lcg_sets(150, 7, 30, 1) + lcg_sets(120, 10, 36, 2) + lcg_sets(60, 14, 40, 3)
    for V in pool:
        a, h, p = floors_on(V)
        n_sets, n_ann, n_holes, n_pts = n_sets + 1, n_ann + a, n_holes + h, n_pts + p
    check(n_ann > 3000 and n_holes > 3000 and n_pts > 5000, "Steps 50-51 hypotheses occur")
    # Step 51 is an equality at every unit on the Phase 2 family: it reproduces Phase 2 Step 35.
    for N in range(4, 42, 2):
        V = family(N)
        WH, mu, nd, cs, den = stats(V)
        check(holes(V) == [N], f"Step 51 the only hole of V'_N is N, N={N}")
        for j in range(1, N):
            if gcd(j, N) == 1:
                e = pow(j, -1, N)
                check(home_width(cs, den, j, N) == reach(V, N, e) + reach(V, N, -e), f"Step 51 equality N={N} e={e}")
        check(WH == hole_floor(V, N) * (N + 1), f"Step 51 W is the hole floor N={N}")
    return n_sets, n_ann, n_holes, n_pts


# ---------- Steps 53-55: the initial-segment class [M-1] u S, and all subsets of [k] ----------

def seg_value(M, S):
    V = list(range(1, M)) + sorted(S)
    return (len(V) + 1) * stats(V)[0]


def check_segment_class():
    n1 = n2 = 0
    # s = 1: V' = [M-1] u {x}, M not dividing x. Floor 2/p(M), minimum at x = M+1 (the Phase 2 family).
    worst = None
    for M in range(4, 41):
        p = least_coprime(M)
        vals = {x: seg_value(M, [x]) for x in range(M + 1, 2 * M + 2) if x % M}
        for x, val in vals.items():
            check(val * p > 2, f"Step 54 floor 2/p(M) at M={M} x={x}")
            check(val >= 1 if x % M != 1 else True, f"Step 54 x not 1 mod M gives at least 1, M={M} x={x}")
            n1 += 1
        check(min(vals, key=vals.get) == M + 1, f"Step 54 minimiser x = M+1 at M={M}")
        ratio = vals[M + 1] * p / 2
        worst = ratio if worst is None else min(worst, ratio)
        if M % 2 == 0 and euler_phi(M) > 2 and 4 * p <= M:
            check(vals[M + 1] * p <= 3, f"Step 54 sandwich 2/p < value <= 3/p at M={M}")
    check(1 < worst < F(3, 2), "Step 54 family within factor 3/2 of the class floor")
    # s = 2: all pairs in (M, 2M+2). Floor min(1, 3/u_3(M)).
    for M in (12, 18, 30):
        u3 = units(M, 3)[2]
        for S in combinations([x for x in range(M + 1, 2 * M + 2) if x % M], 2):
            check(seg_value(M, S) * u3 > min(u3, 3), f"Step 53 floor at M={M} S={S}")
            n2 += 1
    # General s: shadows of the first s units, plain and pushed far out.
    for M in (12, 30, 42, 60):
        for s in (2, 3, 4, 5, 7):
            us = units(M, s + 1)
            k, q = M + s, M + s + 1
            for S in ([M + u for u in us[:s]], [(i + 1) * M + u for i, u in enumerate(us[:s])],
                      [M + u for u in us[1:]]):
                val = seg_value(M, S)
                if s + 1 <= euler_phi(M):
                    check(val * us[s] > min(us[s], s + 1), f"Step 53 floor at M={M} S={S}")
                check(val * M * q >= 2 * k * (s + 1), f"Step 53 crude floor at M={M} S={S}")
                n2 += 1
    # Step 54: the two-shadow sets [M-1] u {M+1, M+3}, M even, 3 not dividing M (q = M+3 is a speed).
    known = {40: F(6, 11), 70: F(24, 61), 100: F(102, 217)}
    for M in range(14, 101, 2):
        if M % 3 == 0:
            continue
        u3 = units(M, 3)[2]
        got = seg_value(M, [M + 1, M + 3])
        check(got == F(3 * (M + 2), u3 * (M - u3)) and got * u3 > 3 and u3 <= 9, f"Step 54 two-shadow value at M={M}")
        check(M not in known or got == known[M], f"Step 54 two-shadow table at M={M}")
    return n1, n2


# ---------- Step 56: units in short intervals ----------

def check_units():
    primes = [p for p in range(2, 400) if all(p % r for r in range(2, p) if r * r <= p)]
    n = 0
    for M in range(3, 3001):
        us = units(M, 31)
        omega, rest, p = 0, M, 2
        while rest > 1:
            if rest % p == 0:
                omega += 1
                while rest % p == 0:
                    rest //= p
            p += 1
        fact = 1
        for i in range(2, omega + 1):
            fact *= i
        check(euler_phi(M) * (omega + 1) >= M and fact <= M, f"Step 56 phi(M)/M >= 1/(omega+1), omega! <= M at M={M}")
        bits = (M - 1).bit_length()
        for i in range(1, 31):
            check(us[i] <= primes[omega + i - 1], f"Step 56 u_n <= p_(omega+n-1) at M={M} n={i + 1}")
            check(us[i] <= (i + 1) * bits, f"Step 56 data u_n <= n ceil(log2 M) at M={M} n={i + 1}")
            n += 1
    return n


# ---------- Steps 57-59: top killers; Path B searches that are cheap enough to replay ----------

def check_single_removal():
    """Step 55: all (k-1)-subsets of [k], 5 <= k <= 40. Every case is covered by Steps 50-53."""
    n = 0
    low = None
    for k in range(5, 41):
        q = k + 1
        for m in range(1, k + 1):
            val = k * stats([v for v in range(1, k + 1) if v != m])[0]
            n += 1
            if m == k:
                check(val == F(k, q), f"Step 55 [k-1] at k={k}")
            elif m == 1:
                check(2 * q * val >= k * k, f"Step 55 m = 1 at k={k}")
            elif 2 * m <= k:
                u = 1
                while gcd(k - m + u, m) != 1:
                    u += 1
                omega = sum(1 for p in range(2, m + 1) if m % p == 0 and all(p % r for r in range(2, p)))
                check(u <= 2 ** omega, f"Step 55 u <= 2^omega(m) at k={k} m={m}")
                bound = F(k * k, 2 * m * q) * F(k - m + 2 - u, k - m + u)
                check(val >= bound > 0, f"Step 55 doubled mex k={k} m={m}")
                low = bound if low is None else min(low, bound)
                check((val == bound) if (k, m) == (13, 6) else True, "Step 55 equality at [13] minus 6")
            else:
                s = k - m
                us = units(m, s + 1)
                if s + 1 <= euler_phi(m):
                    check(val * us[s] > min(us[s], s + 1), f"Step 55 mex hole k={k} m={m}")
                check(val * m * q >= 2 * k * (s + 1), f"Step 55 crude hole floor k={k} m={m}")
    check(low == F(845, 1848), f"Step 55 least doubled-mex bound {low}")
    return n


def check_searches():
    # Step 58: shifted-unit sets (each unit e <= N/2 replaced by N+e). Wide by Step 50 at y = 1.
    exact = {12: F(42, 13), 30: F(255, 31), 42: F(483, 43)}
    for N in (12, 18, 24, 30, 36, 42):
        V = sorted([v for v in range(1, N) if gcd(v, N) > 1 or 2 * v > N]
                   + [N + e for e in range(1, N // 2 + 1) if gcd(e, N) == 1])
        k, q, H = len(V) + 1, len(V) + 2, max(V)
        WH = stats(V)[0]
        check(k == N and holes(V) == [N] and V[0] == 2, f"Step 58 shifted set shape N={N}")
        check(WH >= 1 - F(1, q) - F(H, 2 * q) > F(1, 5), f"Step 58 shifted set is wide N={N}")
        check(N not in exact or k * WH == exact[N], f"Step 58 shifted set value N={N}")
    # Exhaustive: primitive 7-subsets of [1, 18] (k = 8). Minimum of k*W*H and its location.
    best = None
    for V in combinations(range(1, 19), 7):
        if reduce(gcd, V) != 1:
            continue
        q, lc = 9, reduce(lambda a, b: a * b // gcd(a, b), V)
        ev = sorted(((q * j - 1) * (lc // v), (q * j + 1) * (lc // v)) for v in V for j in range(v + 1))
        cr, W = ev[0][1], 0
        for l, r in ev[1:]:
            if l >= cr:
                W, cr = max(W, l - cr), r
            elif r > cr:
                cr = r
        val = F(8 * W * V[-1], q * lc)
        if best is None or val < best[0]:
            best = (val, V)
    check(best == (F(60, 91), (2, 9, 11, 12, 13, 14, 15)), f"Step 59 exhaustive k=8 minimum {best}")
    # Double removal [k+1] minus {a, b}: at k = 31 the minimum is the Phase 2 family value.
    for k, want in ((19, None), (31, (F(961, 2576), 30, 32))):
        got = min((stats([v for v in range(1, k + 2) if v not in (a, b)])[0] * k, a, b)
                  for a in range(1, k + 2) for b in range(a + 1, k + 2))
        fam = stats(family(k - 1))[0] * k
        check(got[0] == fam and got[1:] == (k - 1, k + 1), f"Step 59 double removal k={k}: {got}")
        check(want is None or got == want, f"Step 59 double removal value k={k}")
    # Step 57: top weak killers. s = 1 class: every weak killer is at most max(2MH/q, p(M) M).
    n = 0
    for M in range(4, 17):
        p = least_coprime(M)
        for x in range(M + 1, 2 * M + 2):
            if x % M == 0:
                continue
            V = list(range(1, M)) + [x]
            q = M + 2
            Kw, cs, W = killers(V, F(1, q), False)
            check(2 / (q * W) <= max(F(2 * M * x, q), p * M), f"Step 57 width ceiling M={M} x={x}")
            check(all(w <= max(F(2 * M * x, q), p * M) for w in Kw), f"Step 57 killers M={M} x={x}")
            n += 1
    for V in (list(range(1, 40)) + [41, 43], list(range(1, 30)) + [31, 37], list(range(1, 20)) + [21, 23]):
        check(killers(V, F(1, len(V) + 2), False)[0] == [], f"Step 57 no weak killer for {V[-3:]}")
    check(killers([v for v in range(1, 14) if v != 6], F(1, 14), False)[0] == [6], "Step 57 [13] minus 6")
    return n


def main():
    n_sets, n_ann, n_holes, n_pts = check_floors()
    print(f"[PASS] Steps 50-51 annulus floor and essential-hole floor ({n_sets} sets, {n_ann} annuli, {n_holes} holes, "
          f"{n_pts} hole points); equality on [N-1] u {{N+1}} for even 4 <= N <= 40")
    n1, n2 = check_segment_class()
    print(f"[PASS] Steps 53-54 initial-segment class: floor 2/p(M) on {n1} sets [M-1] u {{x}}, minimiser x = M+1; "
          f"floor min(1,(s+1)/u_(s+1)(M)) on {n2} sets with s >= 2")
    n = check_single_removal()
    print(f"[PASS] Step 55 all {n} sets [k] minus {{m}}, 5 <= k <= 40, sit above the proved floors; "
          f"least doubled-mex floor 845/1848, attained at [13] minus {{6}}")
    n = check_units()
    print(f"[PASS] Step 56 u_n(M) <= p_(omega(M)+n-1) and data u_n(M) <= n*ceil(log2 M) ({n} pairs, M <= 3000)")
    n = check_searches()
    print(f"[PASS] Steps 57-59 weak killers at most max(2MH/q, p(M)M) on {n} sets, none on the two-shadow sets; "
          f"shifted-unit sets are wide; exhaustive k = 8; double removal k = 19, 31")
    print("ALL WAVE 16B PHASE 3 CHECKS PASSED (int/Fraction only)")


if __name__ == "__main__":
    main()
