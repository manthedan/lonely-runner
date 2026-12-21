#!/usr/bin/env python3
"""Wave 20A Phase 2 exact replay. Run: python3 -OB verify_phase2.py [--full]. Zero floats, zero asserts."""
import os
import sys
from fractions import Fraction as F
from itertools import combinations
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "native"))
import oracle  # noqa: E402,F401  (unmodified ../native/oracle.py)
import verify as P1  # noqa: E402  (Phase 1 exact engine, unmodified)

need = P1.need


def star(k, H, m):
    """Condition (*) of Step 03: every hole h > k/2 and every unit e mod h has some v in [k] minus H
    with v = e mod h and v >= (k+1-h)*m[h]."""
    n, Hs = k + 1, set(H)
    for h in H:
        if 2 * h <= k:
            return False
        floor_ = (n - h) * m[h]
        for e in range(1, h):
            if gcd(e, h) == 1 and not any(v <= k and v not in Hs and v >= floor_ for v in (e, e + h)):
                return False
    return True


def accel(k, H, m):
    return [v for v in range(1, k + 1) if v not in H], tuple(sorted(m[h] * h for h in H))


def check_hole_arcs():
    """Step 02: with all holes > k/2 the nondegenerate components of G_{1/n}([k] minus H) are exactly
    [a/h - j/(n h lam), a/h + j/(n h rho)], a unit mod h, lam/rho the largest present speeds = +-a^{-1} mod h."""
    cnt = 0
    for k, H in ((73, (70, 72)), (32, (30,)), (31, (30,)), (26, (20, 24)), (40, (34, 38)), (29, (22, 26))):
        n, Hs = k + 1, set(H)
        Vp = [v for v in range(1, k + 1) if v not in Hs]
        pred = set()
        for h in H:
            j = n - h
            for a in range(1, h // 2 + 1):
                if gcd(a, h) != 1:
                    continue
                e = pow(a, -1, h)
                lam = max(v for v in (e, e + h) if v <= k and v not in Hs)
                rho = max(v for v in (h - e, 2 * h - e) if v <= k and v not in Hs)
                need(lam >= j and rho >= j, "test set must keep components inside the hole arcs")
                pred.add((F(a, h) - F(j, n * h * lam), F(a, h) + F(j, n * h * rho)))
        need(pred == set(P1.nondeg(Vp, n)), f"hole-arc description fails at k={k} H={H}")
        cnt += len(pred)
    return cnt


def primes_in(lo, hi):
    return [p for p in range(max(lo, 2), hi + 1) if all(p % q for q in range(2, p) if q * q <= p)]


def check_acceleration(full):
    # (a) r = 1, top holes: (*) predicts exactly the Phase 1 exhaustive table.
    pred = {}
    for k in range(4, 33):
        for h in range(k // 2 + 1, k + 1):
            for mm in range(2, k):
                if star(k, [h], {h: mm}):
                    pred.setdefault(k, []).append((h, mm * h))
    top = {k: [(h, b) for h, b in L if 2 * h > k] for k, L in P1.R1_TABLE.items()}
    need(pred == {k: L for k, L in top.items() if L}, "(*) does not reproduce the r=1 table")
    # (b) engine: (*) <=> hard for b = m h, m in {2,3}, every top hole, 6 <= k <= 26.
    cnt = 0
    for k in range(6, 27):
        for h in range(k // 2 + 1, k + 1):
            Vp = [v for v in range(1, k + 1) if v != h]
            nd = P1.nondeg(Vp, k + 1)
            for mm in (2, 3):
                need(P1.hard(Vp, (mm * h,), k + 1, nd) == star(k, [h], {h: mm}), f"(*) mismatch k={k} h={h} m={mm}")
                cnt += 1
    # (c) the k = 73 counterexample and controls.
    k, n = 73, 74
    Vp, B = accel(k, (70, 72), {70: 2, 72: 2})
    nd = P1.nondeg(Vp, n)
    need(B == (140, 144) and star(k, (70, 72), {70: 2, 72: 2}) and P1.hard(Vp, B, n, nd), "k=73 set must be hard")
    need(all(v % n for v in Vp + list(B)), "t=1/74 must give clearance 1/74")
    for C in ((140, 216), (210, 144), (280, 144), (140, 288)):
        need(not P1.hard(Vp, C, n, nd), f"control {C} must be strictly clear")
    need(not star(k, (70, 72), {70: 3, 72: 2}) and not star(k, (70, 72), {70: 2, 72: 3}), "controls fail (*)")
    for h in (70, 72):
        need(P1.hard([v for v in range(1, 74) if v != h], (2 * h,), n), "r=1 at k=73")
    # (d) infinite family k = 73 + 210 t (integer check), engine at t = 1.
    for t in range(0, 30):
        kk = 73 + 210 * t
        need(star(kk, (kk - 3, kk - 1), {kk - 3: 2, kk - 1: 2}), f"family fails at k={kk}")
        need((kk + 1) % 210 == 74 and (2 * (kk - 3)) % (kk + 1) and (2 * (kk - 1)) % (kk + 1), "family arithmetic")
    Vp, B = accel(283, (280, 282), {280: 2, 282: 2})
    nd = P1.nondeg(Vp, 284)
    need(len(nd) == 48 + 46 and P1.hard(Vp, B, 284, nd), "k=283 member must be hard")
    need(not P1.hard(Vp, (560, 846), 284, nd) and not P1.hard(Vp, (840, 564), 284, nd), "k=283 controls")
    # (e) no pair of top holes satisfies (*) below k = 73 (m = 2 is the weakest case).
    for kk in range(8, 73):
        ok = [h for h in range(kk // 2 + 1, kk + 1) if star(kk, [h], {h: 2})]
        need(not any(star(kk, pr, {pr[0]: 2, pr[1]: 2}) for pr in combinations(ok, 2)), f"unexpected pair at k={kk}")
    # (f) an r = 3 member (integer check of (*) only).
    kk = 23173
    H3 = (kk - 7, kk - 3, kk - 1)
    need(star(kk, H3, {h: 2 for h in H3}) and all((2 * h) % (kk + 1) for h in H3), "r=3 member")
    if full:
        for kk in range(63, 75):
            need(P1.search_r2(kk) == FULL_R2.get(kk, []), f"r=2 exhaustive mismatch at k={kk}")
    return cnt


FULL_R2 = {73: [((70, 72), (140, 144))]}


def check_prime_window():
    cnt = 0
    # (a) Step 06: at a/p, a = h^{-1} mod p, p prime in [n+h, 2n-1], every v in [k] minus {h} is >= 2/p away.
    for k in range(8, 41):
        n = k + 1
        for h in range(1, k + 1):
            for p in primes_in(n + h, 2 * n - 1):
                a = pow(h, -1, p)
                need(all(min(v * a % p, -v * a % p) >= 2 for v in range(1, k + 1) if v != h), "prime shadow")
                need(min(h * a % p, -h * a % p) == 1, "hole residue")
                cnt += 1
    # (b) Step 07 reach, (c) Step 08 residual reach, exact on two k.
    for k in (12, 21):
        n = k + 1
        for holes in combinations(range(1, k + 1), 2):
            Vp = [v for v in range(1, k + 1) if v not in holes]
            nd = P1.nondeg(Vp, n)
            for h in holes:
                for p in primes_in(n + h, 2 * n - 1):
                    a = pow(h, -1, p)
                    t = F(min(a, p - a), p)
                    reach = F(2 * n - p, p * n * k)
                    c = [c for c in nd if c[0] <= t <= c[1]]
                    need(len(c) == 1 and t - c[0][0] >= reach and (c[0][1] - t >= reach or c[0][1] == F(1, 2)), "reach")
                    for b1 in range(k + 1, 2 * k + 1, 3):
                        if b1 % p in (0, h % p, -h % p):
                            continue
                        rs = [x for x in P1.residual(nd, b1, n) if x[0] <= t <= x[1]]
                        r1 = F(2 * n - p, p * n * b1)
                        need(len(rs) == 1 and t - rs[0][0] >= r1 and (rs[0][1] - t >= r1 or rs[0][1] == F(1, 2)),
                             "residual reach")
                        cnt += 1
    # (d) Step 09 constants for r = 2: b1 + h < n^2 and b2 + h < n^3 for all 9 <= n <= 4000.
    for n in range(9, 4001):
        b1 = F(4 * n * n * (n - 1), 19 * (n - 4))
        need(b1 + n - 1 < n * n and 2 * n * b1 + n - 1 < n ** 3, "r=2 constants")
    # general r: b1 + h < n^2 when T >= 2r+2, and T(r) >= 2r+2.
    for r in range(1, 9):
        T = 4 if r == 1 else (10 if r == 2 else 3 * (r + 1) * (r + 2) // 2 - 5)
        need(T >= 2 * r + 2, "T(r)")
        for n in (max(9, 4 * r), 100, 10 ** 6):
            need(F(4 * r * n * (n - 1), 2 * T - 1) + n - 1 < n * n, "general constants")
    # (e) every tight witness obeys the conclusion; every window prime divides some b, b-h, b+h.
    wit = [(k, (h,), (b,)) for k, L in P1.R1_TABLE.items() for h, b in L]
    wit += [(7, (2, 3), (11, 13)), (73, (70, 72), (140, 144)), (73, (70,), (140,)), (73, (72,), (144,))]
    for k, H, B in wit:
        n = k + 1
        for h in H:
            ps = primes_in(n + h, 2 * n - 1)
            need(len(ps) <= (3 if len(B) == 1 else 9), "window count")
            need(all(any((b + s * h) % p == 0 for b in B for s in (-1, 0, 1)) for p in ps), "uncovered window prime")
    # (f) direct lonely times: k = 45, hole 1 has 10 window primes; B in a box, exact integer check.
    k, n = 45, 46
    ps = primes_in(n + 1, 2 * n - 1)
    need(len(ps) == 10, "ten primes for h=1 at n=46")
    for other in (2, 23, 44):
        Vp = [v for v in range(1, k + 1) if v not in (1, other)]
        for b1 in range(46, 100):
            for b2 in range(b1 + 1, 140, 2):
                free = [p for p in ps if all((b + s) % p for b in (b1, b2) for s in (-1, 0, 1))]
                need(free, "no free prime")
                p = free[0]
                need(all(min(v % p, -v % p) * n > p for v in Vp + [b1, b2]), "time 1/p must be lonely")
                cnt += 1
    return cnt


def main():
    full = "--full" in sys.argv
    c = check_hole_arcs()
    a = check_acceleration(full)
    w = check_prime_window()
    print(f"[PASS] hole-arc description of G on 6 top-hole sets ({c} components, exact endpoints)")
    print(f"[PASS] acceleration criterion (*): r=1 table, {a} engine equivalences, k=73 and k=283 tight r=2 sets, family, r=3")
    print(f"[PASS] prime-window lemmas and witnesses ({w} exact checks)")
    if full:
        print("[PASS] exhaustive r=2 table 63<=k<=74")
    print("ALL WAVE 20A PHASE 2 CHECKS PASSED (0 floats, 0 asserts).")


if __name__ == "__main__":
    main()
