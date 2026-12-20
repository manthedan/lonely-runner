#!/usr/bin/env python3
"""Wave 22B exact replay: concave-cell profile of f_V(t)=min_v ||vt||.

Exact int/Fraction only. Run: python3 -OB verify.py   (imports ../native/oracle.py unmodified)
"""
import pathlib
import sys
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd, lcm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "native"))
import oracle  # noqa: E402


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def profile(V):
    """Exact (L, L_bar, M_2) of f_V on R/Z by an integer grid holding every breakpoint.

    Breakpoints of f_V lie in (1/2v)Z, (1/(u+v))Z, (1/(v-u))Z; f_V is linear between them.
    """
    V = oracle._speeds(V)
    qs = {2 * v for v in V}
    for i, u in enumerate(V):
        for v in V[i + 1:]:
            qs.add(u + v)
            qs.add(v - u)
    D = 1
    for q in qs:
        D = lcm(D, q)
    half = D // 2
    pts = set()
    for q in qs:
        pts.update(range(0, half + 1, D // q))
    pts = sorted(pts)
    vals = []
    for n in pts:
        m = half
        for v in V:
            r = (v * n) % D
            if r > half:
                r = D - r
            if r < m:
                m = r
        vals.append(m)
    A = A2 = 0
    for i in range(len(pts) - 1):
        a, b, w = vals[i], vals[i + 1], pts[i + 1] - pts[i]
        A += (a + b) * w
        A2 += (a * a + a * b + b * b) * w
    return Fr(max(vals), D), Fr(A, D * D), Fr(2 * A2, 3 * D ** 3)


def F(V, d):
    """Avoidance profile F_V(d) = mu{f_V >= d} for rational 0 < d < 1/2."""
    return oracle.exact_p_N(V, 1 / Fr(d))


def zeros(V):
    """Zero set of f_V with the minimal vanishing speed v_z at each zero."""
    out = {}
    for v in oracle._speeds(V):
        for a in range(v):
            out.setdefault(Fr(a, v), v)
    return out


def bad_components(V, d):
    """Components of {f_V < d} on the circle as (length, r_left, r_right, span); None if all."""
    arcs = []
    for z, v in zeros(V).items():
        for shift in (-1, 0, 1):
            arcs.append((z + shift - d / v, z + shift + d / v, z + shift, d / v))
    arcs.sort()
    comps = []
    cur = None
    for lo, hi, c, r in arcs:
        if cur is not None and lo < cur[1]:
            if hi > cur[1]:
                cur[1], cur[3], cur[5] = hi, c, r
        else:
            if cur is not None:
                comps.append(cur)
            cur = [lo, hi, c, c, r, r]  # lo, hi, left centre, right centre, r_left, r_right
    comps.append(cur)
    if any(hi - lo >= 1 for lo, hi, *_ in comps):
        return None
    return [(hi - lo, rl, rr, cr - cl) for lo, hi, cl, cr, rl, rr in comps if 0 <= cl < 1]


def primitive(V):
    g = 0
    for v in V:
        g = gcd(g, v)
    return g == 1


def check_small_and_errors():
    for bad in ([], [0], [1, -2], [Fr(1, 2)]):
        try:
            profile(bad)
        except ValueError:
            continue
        raise AssertionError(f"profile accepted {bad!r}")
    try:
        oracle.exact_L([])
    except ValueError:
        pass
    else:
        raise AssertionError("oracle.exact_L accepted the empty set")
    pinned = {
        (1,): (Fr(1, 2), Fr(1, 4), Fr(1, 12)),
        (1, 2): (Fr(1, 3), Fr(1, 6), Fr(1, 27)),
        (1, 2, 3): (Fr(1, 4), Fr(7, 60), Fr(11, 600)),
        (1, 2, 3, 4): (Fr(1, 5), Fr(2, 21), Fr(3, 245)),
        (1, 3, 4): (Fr(2, 7), Fr(23, 210), None),
        (1, 2, 4): (Fr(1, 3), Fr(2, 15), None),
        (1, 3, 4, 7): (Fr(1, 5), Fr(37, 440), None),
        (1, 3, 4, 5, 7): (Fr(2, 11), Fr(32, 495), None),
    }
    for V, (L, Lb, M2) in pinned.items():
        got = profile(V)
        check(got[0] == L == oracle.exact_L(V)[0] and got[1] == Lb, f"pinned profile {V}")
        check(M2 is None or got[2] == M2, f"pinned M2 {V}")
        check(profile([3 * v for v in V]) == got, f"dilation invariance {V}")
    # FALSE_W22B_CONSEC_MIN_MEAN and the independent-value guess 1/(2(k+1)).
    check(Fr(23, 210) < Fr(7, 60), "{1,3,4} beats [3]")
    check(profile((1, 3, 4, 5))[1] == Fr(41, 504) < Fr(2, 21), "{1,3,4,5} beats [4]")
    check(Fr(32, 495) < profile(range(1, 6))[1] == Fr(37, 504), "{1,3,4,5,7} beats [5]")
    check(Fr(2, 15) > Fr(1, 8), "{1,2,4} exceeds the independent value")
    check(Fr(1, 5) / Fr(37, 440) == Fr(88, 37), "R(EX_COPRIME_1347)")


def check_pair_mean():
    # Step 07 identity | ||x|| - ||y|| | = min(||x-y||, ||x+y||) on a rational grid.
    dist = oracle.dist_to_int
    for a in range(48):
        for b in range(48):
            x, y = Fr(a, 48), Fr(b, 48)
            check(abs(dist(x) - dist(y)) == min(dist(x - y), dist(x + y)), "tent identity")
    # THM_W22B_PAIR_MEAN: L_bar = 1/6 on every 2-set, and R = 6L >= 2.
    for a in range(1, 37):
        for b in range(a + 1, 37):
            L, Lb, _ = profile((a, b))
            check(Lb == Fr(1, 6), f"pair mean {(a, b)}")
            check((L == Fr(1, 3)) == (b == 2 * a), f"pair equality {(a, b)}")


def check_exhaustive():
    expect = {  # k: (H, min R, argmin, min L_bar, argmin)
        3: (40, Fr(15, 7), (1, 2, 3), Fr(23, 210), (1, 3, 4)),
        4: (22, Fr(21, 10), (1, 2, 3, 4), Fr(41, 504), (1, 3, 4, 5)),
        5: (16, Fr(77, 34), (2, 3, 4, 6, 8), Fr(32, 495), (1, 3, 4, 5, 7)),
        6: (14, Fr(792, 371), (1, 2, 3, 4, 5, 6), Fr(7109, 131670), (1, 5, 6, 7, 8, 13)),
        7: (12, Fr(175032, 78847), (1, 2, 3, 4, 5, 6, 12), None, None),
    }
    for k, (H, minR, argR, minLb, argLb) in expect.items():
        bestR = bestLb = None
        for V in combinations(range(1, H + 1), k):
            if not primitive(V):
                continue
            L, Lb, M2 = profile(V)
            ke = oracle.exact_k_eff(V)
            # Sandwich 1/(4 k_eff) < L_bar < L/2, strict for k >= 3 (THM_W22B_PAR_GE_2).
            check(1 < 4 * ke * Lb and 2 * Lb < L, f"strict sandwich {V}")
            check(2 * ke * L > 1 and 3 * M2 < L * L, f"tiling/M2 strictness {V}")
            if bestR is None or (L / Lb, V) < bestR:
                bestR = (L / Lb, V)
            if bestLb is None or (Lb, V) < bestLb:
                bestLb = (Lb, V)
        check(bestR == (minR, argR), f"min R at k={k}: {bestR}")
        check(minLb is None or bestLb == (minLb, argLb), f"min L_bar at k={k}: {bestLb}")
    check(Fr(21, 10) < Fr(792, 371) < Fr(15, 7) < Fr(175032, 78847) < Fr(77, 34), "box minima order")
    check(5 * Fr(32, 495) == Fr(32, 99) and 2 * Fr(32, 99) > Fr(5355, 10000), "mean-route ceiling")


def check_profiles():
    sets = [(1,), (1, 2), (1, 2, 3), (2, 3), (1, 3, 4, 7), (1, 3, 4, 5, 7), (1, 2, 4, 8),
            tuple(range(1, 9)), (2, 3, 4, 6, 8), (1, 5, 6, 7, 8, 13)]
    sets += [tuple(V) for name, (V, _) in sorted(oracle.CANONICAL_SETS.items()) if max(V) <= 36]
    check(len(sets) == 17, "profile test-set count")
    for V in sets:
        L, Lb, M2 = profile(V)
        ke = oracle.exact_k_eff(V)
        check(L == oracle.exact_L(V)[0], f"L cross-check {V}")
        check(2 * Lb <= L and 3 * M2 <= L * L and 1 <= 4 * ke * Lb, f"sandwich {V}")
        tight = 2 * ke * L == 1
        check(tight == (2 * Lb == L) == (3 * M2 == L * L) == (4 * ke * Lb == 1), f"equality {V}")
        check(tight == (max(V) in (min(V), 2 * min(V)) and len(V) <= 2), f"tiling class {V}")
        prev = 2 * ke  # U(d)/d at d = 0+
        for j in range(1, 13):
            d = j * L / 12
            U = 1 - F(V, d)
            check(U <= 2 * ke * d, f"union bound {V} j={j}")
            check(U / d <= prev, f"star-shaped U(d)/d {V} j={j}")        # THM_W22B_STAR_PROFILE
            check(U * L >= d, f"F <= 1 - d/L {V} j={j}")                  # amplification form
            prev = U / d
            comps = bad_components(V, d)
            if j < 12:
                check(comps is not None, f"bad set is not the whole circle {V} j={j}")
                check(all(span >= 0 for *_, span in comps), f"span >= 0 {V} j={j}")
                check(all(ln == rl + rr + sp for ln, rl, rr, sp in comps), f"span identity {V}")
                check(sum(c[0] for c in comps) == U, f"component sum {V} j={j}")
        check(prev == 1 / L, f"U(L) = 1 {V}")


def farey_pairs(n):
    a, b, c, d = 0, 1, 1, n
    while c <= n:
        yield b, d
        k = (n + b) // d
        a, b, c, d = c, d, k * c - a, k * d - b


def consecutive_mean(k):
    s = Fr(0)
    for q in range(1, k + 1):
        for p in range(max(1, k + 1 - q), k + 1):
            if gcd(p, q) == 1:
                s += Fr(1, p * q * (p + q))
    return s / 2


def check_farey():
    for k in range(1, 15):
        Vk = range(1, k + 1)
        L, Lb, _ = profile(Vk)
        cells = list(farey_pairs(k))
        check(L == Fr(1, k + 1), f"L([{k}])")
        check(Lb == sum(Fr(1, 2 * q * r * (q + r)) for q, r in cells), f"Farey triangles k={k}")
        check(Lb == consecutive_mean(k), f"coprime-pair form k={k}")
        check(len(cells) == sum(oracle.euler_phi(q) for q in range(1, k + 1)), f"N([{k}])")
    # Rational enclosure of 6 ln2 / pi^2 from 0.6931471 < ln2 < 0.6931472, 9.8696044 < pi^2 < 9.8696045.
    lo = 6 * Fr(6931471, 10 ** 7) / Fr(98696045, 10 ** 7)
    hi = 6 * Fr(6931472, 10 ** 7) / Fr(98696044, 10 ** 7)
    for k in (32, 64, 128):
        Lb = consecutive_mean(k)
        check(k * Lb < lo and hi < (k + 1) * Lb, f"Farey mean bracket k={k}")
    check(128 * consecutive_mean(128) > Fr(419, 1000), "bracket width at k=128")
    check(1 / (129 * consecutive_mean(128)) > Fr(236, 100), "R([128]) > 2.36")


def main():
    check_small_and_errors()
    check_pair_mean()
    check_exhaustive()
    check_profiles()
    check_farey()
    print("WAVE22B_OK: R>=2 (eq. only {g},{g,2g}); pair mean 1/6; Farey mean; star profile; [k] not minimal")


if __name__ == "__main__":
    main()
