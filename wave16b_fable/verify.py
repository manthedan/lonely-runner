#!/usr/bin/env python3
"""Wave 16B exact replay: killer spectrum K_d(V') and pre-exposure good set G_d(V').

int/Fraction only; every check raises ValueError on failure (safe under python3 -OB).
Imports ../native/oracle.py unmodified.  Step numbers refer to blueprint.md.
"""
import pathlib
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "native"))

from fractions import Fraction as F
from functools import reduce
from itertools import combinations
from math import gcd

from oracle import euler_phi, exact_L  # noqa: E402


def check(cond, msg):
    if not cond:
        raise ValueError("FAIL: " + msg)


# ---------- exact engine ----------

def comps(V, d):
    """Closed components of G_d(V) in [0,1] as (a, b, u, i, v, i2), a=(i+d)/u, b=(i2-d)/v."""
    ev = sorted(((F(j) - d) / v, (F(j) + d) / v, v, j) for v in V for j in range(v + 1))
    out = []
    _, cur_r, cur_v, cur_j = ev[0]
    for l, r, v, j in ev[1:]:
        if l < cur_r:
            if r > cur_r:
                cur_r, cur_v, cur_j = r, v, j
        else:
            out.append((cur_r, l, cur_v, cur_j, v, j))
            cur_r, cur_v, cur_j = r, v, j
    return out


def farey_kill(w, comp, d, strict):
    """Step 05: integer j with A=ju-iw, B=i2*w-jv, A<=d(w+u), B<=d(w+v) (strict: <)."""
    a, b, u, i, v, i2 = comp
    if a == b and not strict:
        return True
    x = w * a
    fl = x.numerator // x.denominator
    for j in (fl, fl + 1):
        A, B = j * u - i * w, i2 * w - j * v
        if strict and A < d * (w + u) and B < d * (w + v):
            return True
        if not strict and A <= d * (w + u) and B <= d * (w + v):
            return True
    return False


def width(V, d):
    cs = comps(V, d)
    return max((c[1] - c[0] for c in cs), default=F(0)), cs


def killers(V, d, strict):
    W, cs = width(V, d)
    check(W > 0, f"no nondegenerate component for {V} at {d}")
    S = set(V)
    return [w for w in range(1, int(2 * d / W) + 1)
            if w not in S and all(farey_kill(w, c, d, strict) for c in cs)], cs, W


def thresholds(k):
    return [F(1, k + 1), F(2, 2 * k + 1), F(3, 3 * k + 1),
            (F(1, k + 1) + F(2, 2 * k + 1)) / 2, (F(3, 3 * k + 1) + F(4, 4 * k + 1)) / 2]


NAMED = [[1, 2, 3], [1, 3, 4], [1, 2, 3, 4], [1, 3, 4, 5], [2, 4, 6, 8], [1, 2, 3, 4, 5],
         [1, 3, 4, 7], [1, 2, 3, 4, 5, 7], [1, 2, 3, 4, 5, 6], [1, 4, 5, 6, 7, 11]]


# ---------- Steps 03-06: quantization, killer equation, mediant criterion ----------

def check_local_laws(V, d):
    for comp in comps(V, d):
        a, b, u, i, v, i2 = comp
        D = i2 * u - i * v
        check(b - a == (D - d * (u + v)) / (u * v) and b >= a, "Step 03 width formula")
        if d.numerator == 1:
            q = d.denominator
            r = q * D - u - v
            check(r >= 0 and (r + u + v) % q == 0 and b - a == F(r, q * u * v), "Step 03 r-invariant")
            check(farey_kill(u + v, comp, d, False) == (r <= min(u, v)), "Step 06 weak mediant")
            check(farey_kill(u + v, comp, d, True) == (r < min(u, v)), "Step 06 strict mediant")
        check(farey_kill(u + v, comp, d, False) == (D <= d * (u + v + min(u, v))), "Step 06 general d")


def check_killer_equation():
    n_cmp = 0
    for V in NAMED:
        k = len(V) + 1
        for d in thresholds(k):
            check_local_laws(V, d)
            Kw, cs, W = killers(V, d, False)
            Ks = killers(V, d, True)[0]
            for w in range(1, int(2 * d / W) + 4):
                if w in V:
                    continue
                L = exact_L(V + [w])[0]
                check((L <= d) == (w in Kw), f"Step 05 weak vs oracle {V}+{w} at {d}")
                check((L < d) == (w in Ks), f"Step 05 strict vs oracle {V}+{w} at {d}")
                n_cmp += 1
            for w in Kw:
                for a, b, u, i, v, i2 in cs:
                    if a == b:
                        continue
                    D = i2 * u - i * v
                    check(w * (D - d * (u + v)) <= 2 * d * u * v, "Step 05 ceiling w*|I| <= 2d")
                    x = w * a
                    fl = x.numerator // x.denominator
                    hits = [(j * u - i * w, i2 * w - j * v) for j in (fl, fl + 1)
                            if j * u - i * w <= d * (w + u) and i2 * w - j * v <= d * (w + v)]
                    check(len(hits) == 1, "Step 05 unique j")
                    A, B = hits[0]
                    check(v * A + u * B == w * D, "Step 05 identity vA+uB=w*Delta")
                    if w > max(u, v):
                        check(A >= 1 and B >= 1, "Step 05 positivity above max(u,v)")
    return n_cmp


# ---------- Step 07: harmonic ceiling at a maximizer ----------

def check_harmonic_ceiling():
    n_w = 0
    pool = [list(V) for n, H in ((2, 14), (3, 12), (4, 11)) for V in combinations(range(1, H + 1), n)
            if reduce(gcd, V) == 1] + NAMED
    for V in pool:
        k = len(V) + 1
        Ls, ts = exact_L(V)
        for d in thresholds(k)[:3]:
            if Ls <= d:
                continue
            Kw, cs, W = killers(V, d, False)
            home = [c for c in cs if c[0] <= ts <= c[1]]
            check(len(home) == 1, "maximizer lies in one component")
            a, b, u, i, v, i2 = home[0]
            check(ts - a >= (Ls - d) / u and b - ts >= (Ls - d) / v, "Step 07 reach")
            for w in Kw:
                x = w * ts
                j = (2 * x.numerator + x.denominator) // (2 * x.denominator)
                x -= j
                check(abs(x) <= d, "Step 07 killer is d-close to Z at the maximizer")
                check(w * (Ls - d) <= min(u * (d + x), v * (d - x)), "Step 07 two-sided bound")
                check(w * (Ls - d) * (u + v) <= 2 * d * u * v, "Step 07 harmonic ceiling")
                if d == F(1, k + 1) and Ls >= F(1, k):
                    check(w * (u + v) <= 2 * k * u * v and (k < 3 or 2 * w < k * (2 * max(V) - 1)),
                          "Step 08 conditional ceiling")
                n_w += 1
    return n_w


# ---------- Steps 09-12: complete spectrum of [k-1] ----------

def check_consecutive(kmax=16):
    for k in range(2, kmax + 1):
        V, q = list(range(1, k)), k + 1
        units = [a for a in range(1, k) if gcd(a, k) == 1]

        def I(a, d):
            e = pow(a, -1, k)
            return (F(a, k) - (F(1, k) - d) / e, F(a, k) + (F(1, k) - d) / (k - e))

        d0 = F(1, q)
        cs = comps(V, d0)
        nondeg = sorted((c[0], c[1]) for c in cs if c[0] < c[1])
        deg = sorted(c[0] for c in cs if c[0] == c[1])
        check(nondeg == sorted(I(a, d0) for a in units), f"Step 10 components k={k}")
        check(deg == [F(c, q) for c in range(2, q - 1) if gcd(c, q) == 1], f"Step 10 points k={k}")
        check(len(cs) == euler_phi(k) + euler_phi(q) - 2, f"Step 10 count k={k}")
        check(all(q * (c[5] * c[2] - c[3] * c[4]) - c[2] - c[4] == 1 for c in cs if c[0] < c[1]),
              f"Step 10 r=1 k={k}")
        check((F(1, q), F(k, k * k - 1)) in nondeg, "Step 09 interval I_1")
        for d in thresholds(k):
            W, cs = width(V, d)
            if d > d0:
                check(sorted((c[0], c[1]) for c in cs) == sorted(I(a, d) for a in units),
                      f"Step 10 components k={k} d={d}")
            check(W == (1 - k * d) / (k - 1), f"Step 10 width k={k}")
            check(sum(c[1] - c[0] for c in cs) == 2 * (F(1, k) - d) * sum(F(1, e) for e in units),
                  f"Step 10 measure k={k}")
            top = int(2 * d / W) // k + 2
            check(killers(V, d, False)[0] == [j * k for j in range(1, top) if F(j, j * k + 1) <= d],
                  f"Step 11 weak spectrum k={k} d={d}")
            check(killers(V, d, True)[0] == [j * k for j in range(1, top) if F(j, j * k + 1) < d],
                  f"Step 11 strict spectrum k={k} d={d}")
        # Step 17: width ceiling 2d/W = 2j(k-1) versus the true top killer jk at d = j/(jk+1).
        for j in range(1, 6):
            d = F(j, j * k + 1)
            Kw, cs, W = killers(V, d, False)
            check(Kw[-1] == j * k and 2 * d / W == 2 * j * (k - 1), f"Step 17 ceiling k={k} j={j}")
            check(d * 1 / (F(1, k) - d) == j * k, f"Step 17 exact two-sided bound k={k} j={j}")
    for k in range(2, 9):
        V = list(range(1, k))
        for j in range(1, 5):
            check(exact_L(V + [j * k])[0] == F(j, j * k + 1), f"Step 12 oracle L([k-1]+jk) k={k}")
        for w in range(k + 1, 3 * k):
            if w % k:
                check(exact_L(V + [w])[0] == F(1, k), f"Step 12 oracle L=1/k k={k} w={w}")


# ---------- Step 13: dilation law ----------

def check_dilation():
    for V in NAMED[:6]:
        k = len(V) + 1
        for d in thresholds(k)[:3]:
            check(d < F(1, 4) and exact_L(V)[0] > d, "Step 13 hypothesis")
            for g in (2, 3, 5):
                gV = [g * v for v in V]
                for strict in (False, True):
                    check(killers(gV, d, strict)[0] == [g * w for w in killers(V, d, strict)[0]],
                          f"Step 13 dilation {V} g={g} d={d}")


# ---------- Steps 14-16: exhaustive mediant table and width minima ----------

TIGHT = {3: {(1, 2, 3)}, 4: {(1, 2, 3, 4), (1, 3, 4, 7)}, 5: {(1, 2, 3, 4, 5), (1, 3, 4, 5, 9)},
         6: {(1, 2, 3, 4, 5, 6)}, 7: {(1, 2, 3, 4, 5, 6, 7), (1, 2, 3, 4, 5, 7, 12), (1, 4, 5, 6, 7, 11, 13)}}
MIN_WH = {3: (F(1, 4), (1, 2)), 4: (F(1, 5), (1, 2, 3)), 5: (F(1, 8), (1, 3, 4, 5)),
          6: (F(3, 28), (1, 3, 4, 5, 7)), 7: (F(3, 40), (1, 2, 5, 6, 7, 8))}


def check_exhaustive():
    total = 0
    for n, Hmax in ((2, 40), (3, 26), (4, 18), (5, 15), (6, 13)):
        k = n + 1
        q, d = k + 1, F(1, k + 1)
        best, tight, pairs_seen = None, set(), 0
        for V in combinations(range(1, Hmax + 1), n):
            if reduce(gcd, V) != 1:
                continue
            total += 1
            Kw, cs, W = killers(V, d, False)
            H = V[-1]
            check(W * H * k * (k + 1) >= 2, "Step 08 floor 2/(k(k+1)) on W*H")
            if best is None or W * H < best[0]:
                best = (W * H, V)
            for a, b, u, i, v, i2 in cs:
                r = q * (i2 * u - i * v) - u - v
                check(r >= 0 and b - a == F(r, q * u * v), "Step 03 exhaustive")
            if not Kw:
                continue
            check(not killers(V, d, True)[0], "strict spectrum empty (LRC on the table)")
            med = {u + v: (u, v, q * (i2 * u - i * v) - u - v) for a, b, u, i, v, i2 in cs if a < b}
            pm = {x + y for x in V for y in V} | {abs(x - y) for x in V for y in V}
            for w in Kw:
                tight.add(tuple(sorted(V + (w,))))
                check(w in pm, f"Step 14 killer in V'+-V': {V} {w}")
                if w > H:
                    check(w in med and med[w][2] <= min(med[w][:2]) and w < 2 * H,
                          f"Step 14 top killer is a component mediant: {V} {w}")
                    pairs_seen += 1
        check(tight == TIGHT[k], f"Step 14 tight k-sets k={k}: {sorted(tight)}")
        check(best == MIN_WH[k], f"Step 15 min W*H k={k}: {best}")
        check(pairs_seen >= 1, "top killers present")
    check(F(1, 8) < F(1, 6) and F(3, 28) < F(1, 7) and F(3, 40) < F(1, 8), "Step 15 below [k-1] value")
    return total


def check_data():
    # Step 16 two-block instances [a] U [x, x+k-2-a] at d = 1/(k+1): W*H and k*W*H >= 2/5.
    for k, a, x, val in ((13, 5, 7, F(65, 1848)), (16, 5, 11, F(25, 867)), (24, 7, 16, F(279, 10000))):
        V = list(range(1, a + 1)) + list(range(x, x + k - 1 - a))
        W, _ = width(V, F(1, k + 1))
        check(len(V) == k - 1 and W * V[-1] == val and 5 * k * val >= 2, f"Step 16 two-block k={k}")
    # Step 18 single-interval ceiling floor(2d/W) versus the true top killer at d = 1/(k+1).
    for V, top, ceil in (([1, 3, 4], 7, 8), ([1, 3, 4, 5], 9, 13), ([1, 2, 3, 4, 5, 7], 12, 17),
                         ([1, 4, 5, 6, 7, 11], 13, 28)):
        d = F(1, len(V) + 2)
        Kw, cs, W = killers(V, d, False)
        check(Kw[-1] == top and int(2 * d / W) == ceil, f"Step 18 ceiling {V}")
    # Step 19 ladder values on the sporadic set {1,3,4}: L({1,3,4,7j}) = 2j/(7j+3).
    for j in range(1, 6):
        check(exact_L([1, 3, 4, 7 * j])[0] == F(2 * j, 7 * j + 3), "Step 19 ladder {1,3,4}")
    check(exact_L([1, 3, 4, 5, 9])[0] == F(1, 6) > F(2, 13), "Step 19 ladder is only a lower bound")
    for j in range(2, 5):
        check(exact_L([1, 3, 4, 5, 9 * j])[0] == F(2 * j, 9 * j + 4), "Step 19 ladder {1,3,4,5}")
    # User-stated instance: G_{1/5}({1,3,4}) has widest interval [2/5, 9/20], forcing w <= 8; 7 is a weak killer.
    Kw, cs, W = killers([1, 3, 4], F(1, 5), False)
    check((F(2, 5), F(9, 20), 3, 1, 4, 2) in cs and W == F(1, 20) and Kw == [2, 7], "instance {1,3,4}")
    # EX_W16B_1345: widest component [13/30, 11/24], binding pair (5,4), r = 3, W*H = 1/8 < 1/6.
    Kw, cs, W = killers([1, 3, 4, 5], F(1, 6), False)
    check((F(13, 30), F(11, 24), 5, 2, 4, 2) in cs and W == F(1, 40) and Kw == [2, 9], "EX_W16B_1345")
    check(6 * (2 * 5 - 2 * 4) - 5 - 4 == 3 and exact_L([1, 3, 4, 5]) == (F(2, 9), F(4, 9)), "EX_W16B_1345 r, L")


def main():
    n1 = check_killer_equation()
    print(f"[PASS] Steps 03-06 quantization, killer equation, mediant criterion ({n1} oracle comparisons)")
    n2 = check_harmonic_ceiling()
    print(f"[PASS] Steps 07-08 two-sided maximizer bound and harmonic ceiling ({n2} killers)")
    check_consecutive()
    print("[PASS] Steps 09-12, 17 complete spectrum of [k-1] for 2 <= k <= 16 and ceiling ratio")
    check_dilation()
    print("[PASS] Step 13 dilation law")
    n3 = check_exhaustive()
    print(f"[PASS] Steps 14-15 exhaustive mediant table and width minima ({n3} primitive sets)")
    check_data()
    print("[PASS] Steps 16, 18-19 two-block data, ceiling gaps, ladder values")
    print("ALL WAVE 16B CHECKS PASSED (int/Fraction only)")


if __name__ == "__main__":
    main()
