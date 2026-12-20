#!/usr/bin/env python3
"""Wave 24B exact replay: m-lift / quotient-torus renormalisation G_d(V_div(m)) -> G_d(V).

Exact int/Fraction only. Run: python3 -OB verify.py   (imports ../native/oracle.py unmodified)
"""
import pathlib
import sys
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd, lcm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "native"))
import oracle  # noqa: E402

HALF = Fr(1, 2)


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def ceil_fr(x):
    x = Fr(x)
    return -((-x.numerator) // x.denominator)


def dist(x):
    return oracle.dist_to_int(Fr(x))


def f(V, t):
    return min((dist(v * t) for v in V), default=HALF)


_L = {}


def L(V):
    key = tuple(sorted(V))
    if not key:
        return HALF
    if key not in _L:
        _L[key] = oracle.exact_L(key)[0]
    return _L[key]


def split(V, m):
    return (tuple(sorted(v // m for v in V if v % m == 0)),
            tuple(sorted(v for v in V if v % m)))


def cost(v, m, d):
    """Sharp pointwise fibre-hit bound c_m(v;d) = g*ceil(2dm/g), g = gcd(v,m)."""
    g = gcd(v, m)
    return g * ceil_fr(2 * d * Fr(m, g))


def deficit(V, m, d):
    return m - sum(cost(v, m, d) for v in split(V, m)[1])


def lift_moduli(V, d):
    return [m for m in range(2, max(V) + 1) if deficit(V, m, d) > 0]


def in_closure(V, d):
    """Lift closure with the trivial base |W| <= 1/(2d)."""
    V = tuple(sorted(V))
    if 2 * d * len(V) <= 1:
        return True
    return any(in_closure(split(V, m)[0], d) for m in lift_moduli(V, d))


# ---------- Step 01-04: exact fibre-hit law ----------

def check_fibre_law():
    for m in range(2, 10):
        for v in range(1, 13):
            g = gcd(v, m)
            mp, vp = m // g, v // g
            for a, b in ((1, 2), (1, 3), (1, 4), (2, 7), (1, 5), (1, 7), (1, 13)):
                d = Fr(a, b)
                Q = 2 * v * b                      # s = i/Q; odd i are cell midpoints
                top, mass = 0, 0
                for i in range(Q):
                    brute = 0
                    for j in range(m):
                        num = (i + Q * j) % (2 * b * m)   # v(s+j)/m = (i+Qj)/(2bm)
                        if min(num, 2 * b * m - num) < 2 * a * m:
                            brute += 1
                    th = Fr((vp * i) % Q, Q)
                    formula = g * (ceil_fr(d * mp - th) + ceil_fr(d * mp + th) - 1)
                    check(brute == formula, f"fibre law m={m} v={v} d={d} i={i}")
                    top = max(top, brute)
                    if i % 2:
                        mass += brute
                check(top == cost(v, m, d) or g == m, f"sharp max m={m} v={v} d={d}")
                check(Fr(mass, v * b) == 2 * d * m, f"mean hits m={m} v={v} d={d}")
                check(cost(v, m, d) >= 2 * d * m and cost(v, m, d) < 2 * d * m + g,
                      "cost window")
    return "fibre law: 8 moduli x 12 speeds x 7 levels, all s-cells"


# ---------- Step 05-16: pointwise lift, closure, majority barrier, squeeze ----------

BOXES = ((2, 20), (3, 16), (4, 13), (5, 12), (6, 11))


def check_exhaustive():
    stats, stair = {}, {}
    for k, H in BOXES:
        d = Fr(1, k + 1)
        certified = members = one_odd = tight = 0
        for V in combinations(range(1, H + 1), k):
            LV = L(V)
            check(LV >= d, f"LRC fails?! {V}")
            hit = False
            for m in range(2, H + 1):
                W, R = split(V, m)
                LW = L(W)
                for dd in {d, LW, Fr(1, 4), Fr(1, 5), Fr(2, 7), Fr(1, 3)}:
                    if dd <= LW and deficit(V, m, dd) > 0:
                        check(LV >= dd, f"pointwise lift V={V} m={m} d={dd}")
                        check(2 * dd * len(R) < 1, "majority barrier violated")
                        hit = hit or dd == d
                if deficit(V, m, d) > 0 and W:
                    check(oracle.exact_p_N(V, k + 1) * m
                          >= deficit(V, m, d) * oracle.exact_p_N(W, k + 1), f"measure lift {V}")
            certified += hit
            if in_closure(V, d):
                members += 1
            for p in (2, 3, 5):
                sizes = {}
                for v in V:
                    a = 0
                    while v % p == 0:
                        v, a = v // p, a + 1
                    sizes[a] = sizes.get(a, 0) + 1
                if max(sizes.values()) <= p - 1:
                    stair[p] = stair.get(p, 0) + 1
                    check(LV >= Fr(1, 2 * p), f"staircase {V} p={p}")
                if max(sizes.values()) == 1:
                    check(LV >= Fr(p - 1, 2 * p), f"distinct valuations {V} p={p}")
            W2, R2 = split(V, 2)
            if len(R2) <= 1:
                one_odd += 1
                check(LV >= min(L(W2), Fr(1, 4)), f"one-odd law {V}")
            if LV == d:
                tight += 1
                for p in (2, 3, 5, 7):
                    W, R = split(V, p)
                    if 2 * p < k + 1 and R and L(W) > d:
                        check(len(R) >= p, f"tight squeeze {V} p={p}")
        stats[k] = (certified, members, one_odd, tight)
    check(stats == {2: (189, 180, 145, 10), 3: (377, 342, 280, 5), 4: (229, 174, 155, 4),
                    5: (204, 148, 96, 3), 6: (6, 0, 6, 1)}, f"box stats {stats}")
    check(stair == {2: 364, 3: 908, 5: 2131}, f"staircase counts {stair}")
    return f"exhaustive boxes {BOXES}: {stats}; staircase sets {stair}"


def check_named():
    resist = lambda V: not lift_moduli(V, Fr(1, len(V) + 1))  # noqa: E731
    for k in range(2, 41):
        check(resist(range(1, k + 1)), f"[k] resistant k={k}")
        check(all(len(split(range(1, k + 1), p)[0]) <= k - p for p in range(2, (k + 1) // 2 + 1)),
              "[k] profile")
        dbl = [2 * j for j in range(1, k + 1)]
        check(lift_moduli(dbl, Fr(1, k + 1)) == [2] and split(dbl, 2)[1] == (), "2[k]")
    for k in range(4, 41):
        check(resist(range(2, k + 2)), f"U_k resistant k={k}")
    for N in range(4, 41, 2):
        check(resist(list(range(1, N)) + [N + 1]), f"V'_N resistant N={N}")
    for V in ([1, 3, 4, 7], [1, 3, 4, 5, 9], [1, 2, 3, 4, 5, 7, 12]):
        check(resist(V) and L(V) == Fr(1, len(V) + 1), f"tight resistant {V}")
    table = {name: lift_moduli(V, Fr(1, N + 1)) for name, (V, N) in oracle.CANONICAL_SETS.items()}
    check(table == {"EX_CONSEC_12": [], "EX_DOUBLES_12": [2], "EX_TRIPLES_PLUS1_12": [3],
                    "EX_TWOGRID_ZERO": [2], "EX_N12_CAP": [], "EX_N32_OUTLIER": [],
                    "EX_V6PP_12": [], "EX_ODDS_2N_12": [], "EX_COPRIME_POWERS_12": [],
                    "EX_SQRT_GRIDS_4x4": []}, f"canonical lift table {table}")
    check(L([2, 3, 4]) >= Fr(1, 4) and lift_moduli([2, 3, 4], Fr(1, 4)) == [2], "U_3 lifts")
    tower = [1, 2, 4, 6, 12, 18]                  # {1} u 2({1,2} u 3{1,2,3})
    check(in_closure(tower, Fr(1, 7)) and L(tower) >= Fr(1, 7), "two-stage tower")
    check(lift_moduli(tower, Fr(1, 7)) == [2] and deficit([1, 2, 3, 6, 9], 3, Fr(1, 7)) == 1
          and deficit(tower, 2, Fr(1, 7)) == 1 and L(tower) == Fr(1, 4), "tower stages")
    for V, lo in (([1, 2, 4, 8, 16, 32, 64], Fr(1, 4)), ([3, 10, 12, 56, 80], Fr(1, 4)),
                  ([1, 2, 3, 6, 9, 18, 27, 54], Fr(1, 6)), ([2, 3, 18, 27, 108], Fr(1, 3)),
                  ([1, 4, 5, 10, 25, 50, 75, 100, 125], Fr(1, 10))):
        check(L(V) >= lo, f"valuation staircase {V}")
    for k in range(2, 61):                         # large-modulus threshold algebra
        r = k // 2
        m0 = ceil_fr(Fr(r * (k + 1), k + 1 - 2 * r))
        check(all(r * ceil_fr(Fr(2 * m, k + 1)) < m for m in range(m0, m0 + 80)), "threshold")
        check(all(Fr(211, 400 * w) >= Fr(1, k + 1) for w in range(2, 211 * (k + 1) // 400 + 1)),
              "GAIN55 base window")
    return "named families: [k], 2[k], U_k, V'_N, tight sets, canonical table, towers, staircases"


def check_classes():
    n = 0
    # THM_W24B_LARGE_MODULUS: sum gcd(v,m) <= m(k+1-2r)/(k+1), |V_div| <= (k+1)/2.
    cases = [(11, (1, 2), (1, 2)), (11, (1, 3), (10, 12)), (13, (2, 3), (1, 27)),
             (7, (1, 2, 3), (1, 2)), (7, (1, 2, 4), (6, 8)), (23, (1, 2, 3), (1, 2, 3)),
             (23, (1, 3, 5), (22, 24, 45)), (42, (1, 2, 3), (1, 5, 2)),
             (13, (1, 2, 3, 4), (1, 2, 3)), (13, (1, 2, 3, 5), (12, 14, 27)),
             (37, (1, 2, 3, 4), (1, 2, 3, 5)), (37, (1, 2, 3, 4), (36, 38, 73, 75)),
             (55, (1, 2, 3, 4, 5), (1, 2, 3, 4, 6)), (56, (1, 2, 3, 5), (1, 3, 5, 9))]
    for m, W, R in cases:
        V = sorted({m * w for w in W} | set(R))
        k, r = len(V), len(R)
        d = Fr(1, k + 1)
        check(k == len(W) + r and all(v % m for v in R) and 2 * len(W) <= k + 1, "case shape")
        check(sum(gcd(v, m) for v in R) * (k + 1) <= m * (k + 1 - 2 * r), f"gcd budget {V}")
        check(deficit(V, m, d) > 0 and L(V) >= d, f"large-modulus class {V}")
        n += 1
    # THM_W24B_POINTWISE exact-divisibility corollary: (k+1) gcd(v,m) | 2m, r < (k+1)/2.
    for m, W, R in ((5, (1, 2), (1, 2)), (5, (1, 3), (4, 6)), (7, (1, 2, 3), (1, 2, 3)),
                    (3, (1, 2, 4), (1, 2)), (9, (1, 2, 3, 4), (1, 2, 4, 5)),
                    (14, (1, 2, 3), (2, 4, 1))):
        V = sorted({m * w for w in W} | set(R))
        k = len(V)
        check(all((2 * m) % ((k + 1) * gcd(v, m)) == 0 for v in R), "divisibility")
        check(deficit(V, m, Fr(1, k + 1)) == m - Fr(2 * m * len(R), k + 1) > 0, "exact cost")
        check(L(V) >= Fr(1, k + 1), f"half-divisible class {V}")
        n += 1
    return f"unconditional classes: {n} instances"


# ---------- Step 17-24: averaged lift ----------

def good_components(W, d):
    """Closed components of G_d(W) in [0,1] (W nonempty, d < L(W))."""
    arcs = sorted((max(Fr(0), (n - d) / w), min(Fr(1), (n + d) / w))
                  for w in W for n in range(w + 1))
    out, right = [], arcs[0][1]
    for l, r in arcs[1:]:
        if l >= right:
            if l > right:
                out.append((right, l))
            right = r
        right = max(right, r)
    return out


def check_averaged():
    n = 0
    # Lift-transfer duality: mu(B_d(v) n pi^-1 G) = int T_{v'}1_G * T_{m'}1_B.
    for W, N, m, vs in (((1, 2), 5, 3, (1, 2, 4, 5, 7, 10)), ((1, 3), 5, 2, (1, 3, 5, 15)),
                        ((1, 2, 3), 7, 4, (1, 2, 3, 6, 10))):
        d = Fr(1, N)
        mu0 = oracle.exact_p_N(W, N)
        Q = N * lcm(*W)
        for v in vs:
            g = gcd(v, m)
            mp, vp = m // g, v // g
            total = Fr(0)
            for i in range(Q):
                z = Fr(2 * i + 1, 2 * Q)
                tA = Fr(sum(f(W, (z + j) / vp) >= d for j in range(vp)), vp)
                tB = Fr(sum(dist((z + j) / mp) < d for j in range(mp)), mp)
                check(tB * mp == ceil_fr(d * mp - z) + ceil_fr(d * mp + z) - 1, "T_m 1_B")
                total += tA * tB
            lhs = mu0 - oracle.exact_p_N([m * w for w in W] + [v], N)
            check(lhs == total / Q, f"duality W={W} m={m} v={v}")
            if vp % Q == 0:
                check(lhs == 2 * d * mu0, "exact independence")
            n += 1
    # Component-averaged bound and the two separations.
    for W, N, m, R in (((1, 2), 5, 3, (50, 77)), ((1, 2), 5, 3, (10, 20)),
                       ((1, 3), 5, 2, (15, 45)), ((1, 2, 3), 7, 5, (42, 84, 126)),
                       ((1, 2), 5, 7, (31, 44)), ((1, 2, 3), 7, 2, (41, 57, 95))):
        d = Fr(1, N)
        V = [m * w for w in W] + list(R)
        check(len(V) + 1 == N, "level is 1/(k+1)")
        comps = good_components(W, d)
        mu0 = oracle.exact_p_N(W, N)
        check(sum(b - a for a, b in comps) == mu0, "components")
        bound = Fr(0)
        for a, b in comps:
            hit = sum(Fr(ceil_fr((v // gcd(v, m)) * (b - a)), v // gcd(v, m)) for v in R)
            bound += max(Fr(0), (b - a) - 2 * d * hit)
        pV = oracle.exact_p_N(V, N)
        check(pV >= bound, f"averaged bound {V}")
        if all((v // gcd(v, m)) % (N * lcm(*W)) == 0 for v in R):
            check(pV >= mu0 * (1 - 2 * d * len(R)) > 0, f"independent class {V}")
        n += 1
    sep = [3, 6, 50, 77]
    comps = good_components((1, 2), Fr(1, 5))
    b_sep = sum((b - a) - Fr(2, 5) * (Fr(ceil_fr(50 * (b - a)), 50) + Fr(ceil_fr(77 * (b - a)), 77))
                for a, b in comps)
    check(b_sep == Fr(142, 1925) and oracle.exact_p_N(sep, 5) >= b_sep, "averaged certificate")
    check(not lift_moduli(sep, Fr(1, 5)), "pointwise blind on {3,6,50,77}")
    check(oracle.exact_p_N(sep, 5) == Fr(1411, 9625) and L(sep) == Fr(1, 3), "sep values")
    check(oracle.exact_p_N([1, 2, 5, 10], 5) == Fr(4, 25) and L([1, 2, 5, 10]) == Fr(1, 3),
          "point-only values")
    comps = good_components((1, 2), Fr(1, 5))      # {1,2,5,10}: pointwise yes, averaged no
    check(all((b - a) - Fr(2, 5) * (ceil_fr(b - a) + Fr(ceil_fr(2 * (b - a)), 2)) < 0
              for a, b in comps) and deficit([1, 2, 5, 10], 5, Fr(1, 5)) == 1, "reverse separation")
    for V, m in (([1, 2, 3, 4], 2), ([1, 3, 4, 7], 4), ([1, 2, 3, 4, 5, 6], 2)):
        check(oracle.exact_p_N(V, len(V) + 1) == 0, "tight sets carry no measure")
    return f"averaged lift: {n} duality/bound instances, separation 142/1925"


# ---------- Step 25-29: antipodal m = 2 law ----------

def check_antipodal():
    n = 0
    for U, W in (((1, 3), (1,)), ((1, 5), (1, 2)), ((3, 5), (1, 2)), ((1, 3, 5), (1, 2)),
                 ((1, 7), (2, 3)), ((3, 7, 9), (1, 2, 5)), ((1, 3, 5, 7), (1, 2, 3)),
                 ((5, 9), (1, 3)), ((1, 9, 11), (2, 4))):
        V = sorted(set(U) | {2 * w for w in W})
        k = len(V)
        for d in {Fr(1, k + 1), Fr(1, 4), Fr(1, 5), Fr(2, 9)}:
            Q = 4 * d.denominator * lcm(*V)
            for i in range(0, Q, max(1, Q // 720)):
                s = Fr(i, Q)
                t = s / 2
                check(f(U, t + HALF) == HALF - max(dist(u * t) for u in U), "involution")
                if f(W, s) < d:
                    continue
                low = [u for u in U if dist(u * t) < d]
                high = [u for u in U if dist(u * t) > HALF - d]
                both_bad = f(V, t) < d and f(V, t + HALF) < d
                check(both_bad == (bool(low) and bool(high)), "anti-correlated pair law")
                shadow = [u for u in U if dist(u * s) < 2 * d]
                if both_bad:
                    check(not set(low) & set(high) and len(shadow) >= 2, "shadow count")
                    check(all(dist((a + b) // 2 * s) > HALF - 2 * d
                              and dist(abs(a - b) // 2 * s) > HALF - 2 * d
                              for a in low for b in high), "half-sum/half-difference law")
                if len(shadow) <= 1:
                    check(not both_bad, "shadow criterion")
                n += 1
    return f"antipodal law: {n} exact (set, level, s) triples"


def main():
    oracle.run_all_checks(verbose=False)
    for fn in (check_fibre_law, check_exhaustive, check_named, check_classes,
               check_averaged, check_antipodal):
        print("[PASS]", fn())
    for bad in ([], [0, 1], [1, 2.0]):
        try:
            oracle.exact_L(bad)
        except ValueError:
            continue
        raise AssertionError("oracle must reject invalid speeds")
    print("WAVE 24B: ALL EXACT CHECKS PASSED (0 floats).")


if __name__ == "__main__":
    main()
