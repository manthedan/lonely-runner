#!/usr/bin/env python3
"""Wave 20A exact replay. Run: python3 -OB verify.py [--full]. Zero floats, zero asserts (works under -O)."""
import os
import sys
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "native"))
import oracle  # noqa: E402  (unmodified ../native/oracle.py)


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def components(Vp, n):
    """Components of G_{1/n}(Vp) inside [0,1/2] as closed Fraction intervals (isolated points included)."""
    arcs = []
    for v in Vp:
        for j in range(v // 2 + 2):
            l, r = F(j * n - 1, v * n), F(j * n + 1, v * n)
            if l >= F(1, 2):
                break
            arcs.append((l, r))
    arcs.sort()
    comps, cur = [], arcs[0][1]
    for l, r in arcs[1:]:
        if l >= cur:
            comps.append((cur, l))
        if r > cur:
            cur = r
    if cur <= F(1, 2):
        comps.append((cur, F(1, 2)))  # half of the component symmetric about 1/2
    return comps


def nondeg(Vp, n):
    return [c for c in components(Vp, n) if c[0] != c[1]]


def arc_right(b, n, pos):
    """Right end of the closed bad arc of speed b containing pos, else None."""
    x = pos * b
    j = (x + F(1, n)).__floor__()
    return F(j * n + 1, b * n) if j >= x - F(1, n) else None


def covered(comp, B, n):
    """Is the closed interval comp inside the union of closed bad arcs of the speeds B?"""
    pos, end = comp
    while pos < end:
        ends = [e for e in (arc_right(b, n, pos) for b in B) if e is not None]
        if not ends or max(ends) <= pos:
            return False
        pos = max(ends)
    return True


def hard(Vp, B, n, nd=None):
    """True iff L(Vp u B) <= 1/n (Step 02)."""
    return all(covered(c, B, n) for c in (nondeg(Vp, n) if nd is None else nd))


def residual(comps, b, n):
    out = []
    for a, c in comps:
        pos = a
        for j in range((a * b - F(1, n)).__ceil__(), (c * b + F(1, n)).__floor__() + 1):
            l, r = F(j * n - 1, b * n), F(j * n + 1, b * n)
            if pos <= l <= c:
                out.append((pos, l))
            pos = max(pos, r)
            if pos > c:
                break
        if pos <= c:
            out.append((pos, c))
    return [c for c in out if c[0] != c[1]]


def search_r1(k):
    n, out = k + 1, []
    for h in range(1, k + 1):
        Vp = [v for v in range(1, k + 1) if v != h]
        nd = nondeg(Vp, n)
        W = max(c[1] - c[0] for c in nd)
        for b in range(k + 1, (F(2) / (n * W)).__floor__() + 1):  # single-arc ceiling
            if hard(Vp, (b,), n, nd):
                out.append((h, b))
    return out


def search_r2(k):
    """All {b1<b2} outside [k] with L(([k] minus two holes) u {b1,b2}) <= 1/(k+1); provably exhaustive (Steps 04-06)."""
    n, out = k + 1, []
    for holes in combinations(range(1, k + 1), 2):
        Vp = [v for v in range(1, k + 1) if v not in holes]
        nd = nondeg(Vp, n)
        W = max(c[1] - c[0] for c in nd)
        for b1 in range(k + 1, (F(4) / (W * (n - 4))).__floor__() + 1):  # Step 04, r = 2
            rs = residual(nd, b1, n)
            need(rs, f"(k-1)-set with L <= 1/(k+1): {Vp + [b1]}")
            al, be = max(rs, key=lambda c: c[1] - c[0])
            for b2 in range(b1 + 1, (F(2) / (n * (be - al))).__floor__() + 1):  # Step 05
                if (b2 * al + F(1, n)).__floor__() >= b2 * be - F(1, n) and all(covered(c, (b2,), n) for c in rs):
                    out.append((holes, (b1, b2)))
    return out


def check_engine():
    cnt = 0
    for V in combinations(range(1, 14), 4):
        if gcd(*V) != 1:
            continue
        for n in (5, 6):
            need(hard(V[:2], V[2:], n) == (oracle.exact_L(V)[0] <= F(1, n)), f"engine mismatch {V} {n}")
            cnt += 1
    return cnt


def check_ceiling(tight):
    """Step 03 on every tight witness: sum 1/b >= W n (n-2r) / (2(n-2)) for each nondegenerate component."""
    cnt = 0
    for Vp, B in tight:
        n, r = len(Vp) + len(B) + 1, len(B)
        need(hard(Vp, B, n), f"witness not hard {Vp} {B}")
        for a, c in nondeg(Vp, n):
            need(sum(F(1, b) for b in B) * 2 * (n - 2) >= (c - a) * n * (n - 2 * r), f"ceiling fails {Vp} {B}")
            cnt += 1
    return cnt


R1_TABLE = {4: [(2, 7)], 5: [(2, 9)], 7: [(6, 12)], 13: [(12, 24)], 19: [(18, 36)], 25: [(24, 48)],
            31: [(30, 60), (30, 90)], 32: [(30, 60)]}
R2_TABLE = {4: [((1, 3), (6, 8))], 7: [((2, 3), (11, 13))]}
MARGIN = {8: (F(5, 32), (3, 4), 28), 16: (F(13, 56), (7, 8), 102), 24: (F(7, 32), (10, 12), 222)}


def check_tables(kmax2):
    for k in range(4, 33):
        need(search_r1(k) == R1_TABLE.get(k, []), f"r=1 table mismatch at k={k}")
    for k in range(4, kmax2 + 1):
        need(search_r2(k) == R2_TABLE.get(k, []), f"r=2 table mismatch at k={k}")
    need(oracle.exact_L([2, 4, 6, 8])[0] == F(1, 5) and gcd(2, 4, 6, 8) == 2, "2[4]")
    need(oracle.exact_L([1, 4, 5, 6, 7, 11, 13])[0] == F(1, 8), "sporadic r=2")
    need(not any(b % h == 0 for h in (2, 3) for b in (11, 13)), "sporadic graph must be empty")
    # brief's r=1 criterion 2m(k+1-q)<=k+1 is false: k=7, q=7, m=2
    need(2 * 2 * (8 - 7) <= 8 and oracle.exact_L([1, 2, 3, 4, 5, 6, 14])[0] == F(2, 15) > F(1, 8), "brief criterion kill")
    need(2 * 4 * (32 - 30) <= 32 and not hard(list(range(1, 30)) + [31], (120,), 32), "T_{30,4} is not tight")


def check_margin():
    """Step 08: the width ceiling alone leaves b_min <= 4(k+1)/margin with margin < 1 (never decides r=2)."""
    for k, (val, where, survivors) in MARGIN.items():
        n, best, alive = k + 1, None, 0
        for holes in combinations(range(1, k + 1), 2):
            W = max(c[1] - c[0] for c in nondeg([v for v in range(1, k + 1) if v not in holes], n))
            m = W * (n - 4) * n / 4
            alive += m <= 1
            if best is None or m < best[0]:
                best = (m, holes)
        need(best == (val, where) and alive == survivors, f"margin mismatch at k={k}: {best} {alive}")


def check_crt_lift():
    """Step 09: lifts of [k] by Lambda = lcm(1..3k), r = floor(k/2) speeds moved to height > Lambda."""
    for k in range(4, 9):
        n, r, D = k + 1, k // 2, 3 * k
        Lam, m = lcm(*range(1, D + 1)), k - k // 2
        Vp = list(range(1, m + 1))
        B = [v + (i + 1) * Lam for i, v in enumerate(range(m + 1, k + 1))]
        V = Vp + B
        need(gcd(*V) == 1 and all(any(v % d == 0 for v in V) == (d <= k) for d in range(1, D + 1)),
             "divisor profile of [k] through D")
        need(all(min(min(a * v % M, -a * v % M) for v in V) * n <= M for M in range(1, D + 1) for a in range(M)),
             "some a/M with M <= 3k is lonely")
        W = max(c[1] - c[0] for c in nondeg(Vp, n))
        need(W >= F(1, m * (m + 2)), "consecutive width floor")
        need(sum(F(1, b) for b in B) * 2 * (n - 2) < W * n * (n - 2 * r), "ceiling must certify strictness")
        need(Lam > 2 * r * m * (m + 2) and not hard(Vp, B, n), "lift must be strictly clear")


def check_bottom_block():
    """Step 04(c): V = [m] u B, |B| = r, 2r < n, every b > 2 r m (m+2) (n-2) / (n (n-2r))  =>  L(V) > 1/n."""
    cnt = 0
    for k in range(5, 10):
        for r in (1, 2):
            n, m = k + 1, k - r
            T = (F(2 * r * m * (m + 2) * (n - 2), n * (n - 2 * r))).__floor__() + 1
            nd = nondeg(range(1, m + 1), n)
            for B in combinations(range(T, T + 7), r):
                need(not hard(range(1, m + 1), B, n, nd), f"bottom block fails k={k} B={B}")
                cnt += 1
    return cnt


def check_bad_input():
    for bad in ([], [0], [1, -2]):
        try:
            oracle.exact_L(bad)
        except ValueError:
            continue
        raise ValueError("oracle accepted an invalid speed set")


def main():
    kmax2 = 62 if "--full" in sys.argv else 34
    e = check_engine()
    check_bad_input()
    check_tables(kmax2)
    tight = [([v for v in range(1, k + 1) if v != h], (b,)) for k, L in R1_TABLE.items() for h, b in L]
    tight += [([2, 4], (6, 8)), ([1, 4, 5, 6, 7], (11, 13))]
    c = check_ceiling(tight)
    check_margin()
    check_crt_lift()
    bb = check_bottom_block()
    print(f"[PASS] engine vs oracle.exact_L ({e} comparisons)")
    print("[PASS] r=1 table 4<=k<=32, r=2 exhaustive table 4<=k<=%d (unrestricted height)" % kmax2)
    print(f"[PASS] harmonic ceiling on {c} components of {len(tight)} tight witnesses")
    print(f"[PASS] width-margin barrier k=8,16,24; CRT-lift barrier k=4..8; bottom-block class ({bb} sets)")
    print("ALL WAVE 20A CHECKS PASSED (0 floats, 0 asserts).")


if __name__ == "__main__":
    main()
