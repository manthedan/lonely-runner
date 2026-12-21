#!/usr/bin/env python3
"""Wave 22B Phase 2 exact replay: span-integral identities, R-2 bound, strict mean floor.

Exact int/Fraction only. Run: python3 -OB verify_phase2.py   (reuses verify.py and ../native/oracle.py)
"""
import pathlib
import sys
from fractions import Fraction as Fr
from itertools import combinations
from math import lcm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import verify as p1  # noqa: E402  (Phase 1: profile, F, bad_components, primitive, check)

oracle = p1.oracle
check = p1.check


def critical_levels(V):
    """Sorted distinct values of f_V at all its breakpoints (0 first, L last)."""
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
    vals = {min(min((v * n) % D, D - (v * n) % D) for v in V) for n in pts}
    return [Fr(x, D) for x in sorted(vals)]


def span_at(V, d):
    """Span_V(d) = sum over bad components of (right boundary centre - left boundary centre)."""
    if type(d) is not Fr or d <= 0:
        raise ValueError(f"Invalid level: {d!r}")
    comps = p1.bad_components(V, d)
    if comps is None:
        raise ValueError("Level is at or above L(V)")
    return sum(c[3] for c in comps)


def span_steps(V):
    """Step function Span_V on (0, L): list of (lo, hi, value), constant on each piece."""
    lv = critical_levels(V)
    steps = []
    for lo, hi in zip(lv, lv[1:]):
        s = span_at(V, (lo + hi) / 2)
        check(s == span_at(V, lo + (hi - lo) / 3), f"Span constant between critical levels {V}")
        steps.append((lo, hi, s))
    return steps


SPAN_SETS = [(1,), (1, 2), (1, 2, 3), (2, 3), (3, 5), (1, 3, 4), (1, 2, 4), (3, 5, 8), (1, 2, 3, 4),
             (2, 3, 4, 6), (1, 3, 4, 7), (1, 3, 4, 5, 7), (2, 3, 4, 6, 8), (1, 2, 3, 4, 5, 6),
             (1, 5, 6, 7, 8, 13), (1, 2, 3, 4, 5, 6, 7, 8)]


def check_span_identities():
    for bad in ([], [0]):
        try:
            span_steps(bad)
        except ValueError:
            continue
        raise AssertionError(f"span_steps accepted {bad!r}")
    for bad_d in (Fr(0), Fr(-1, 7), 1, Fr(1, 2)):
        try:
            span_at((1, 2), bad_d)
        except ValueError:
            continue
        raise AssertionError(f"span_at accepted level {bad_d!r}")
    for V in SPAN_SETS:
        L, Lb, _ = p1.profile(V)
        ke = oracle.exact_k_eff(V)
        H = max(V)
        steps = span_steps(V)
        check(steps[0][0] == 0 and steps[-1][1] == L, f"level range {V}")
        check(steps[0][2] == 0, f"Span vanishes near 0 {V}")
        check(all(0 <= s <= 1 for _, _, s in steps), f"0 <= Span <= 1 {V}")
        i_inv = sum(s * (1 / lo - 1 / hi) for lo, hi, s in steps if s)   # int Span/d^2
        i_one = sum(s * (hi - lo) for lo, hi, s in steps)                # int Span
        check(1 / L == 2 * ke - i_inv, f"I1: 1/L = 2 k_eff - int Span/d^2 {V}")
        check(2 * Lb == L - i_one, f"I2: 2 L_bar = L - int Span {V}")
        check(i_one < L and L / Lb == 2 * L / (L - i_one), f"R = 2L/(L - int Span) {V}")
        positive = [lo for lo, _, s in steps if s]
        tiling = not positive
        check(tiling == (len(V) <= 2 and H in (min(V), 2 * min(V))), f"Span == 0 iff tiling {V}")
        d1 = positive[0] if positive else L
        check(tiling or d1 * (2 * H - 1) >= 1, f"first overlap level >= 1/(2H-1) {V}")
        defect = 2 * ke - 1 / L
        check(d1 * d1 * defect <= i_one <= L * L * defect, f"span sandwich {V}")


def check_gap_bound():
    # THM_W22B_PAR_GAP_BOUND: L - 2 L_bar >= (2 k_eff - 1/L)/(2H-1)^2 on exhaustive boxes.
    for k, H in ((2, 30), (3, 26), (4, 17), (5, 13), (6, 11)):
        for V in combinations(range(1, H + 1), k):
            if not p1.primitive(V):
                continue
            L, Lb, _ = p1.profile(V)
            ke = oracle.exact_k_eff(V)
            m = 2 * V[-1] - 1
            check((L - 2 * Lb) * m * m >= 2 * ke - 1 / L, f"gap bound {V}")
            check(Lb >= L * (1 - ke * L), f"lower span sandwich {V}")
    # Asymptotic form on [k]: R >= 2/(1 - (2 k_eff L - 1)/((2k-1)L)^2) and it exceeds 2.
    for k in (4, 8, 16, 24):
        L, Lb, _ = p1.profile(range(1, k + 1))
        ke = oracle.exact_k_eff(range(1, k + 1))
        lower = 2 / (1 - (2 * ke * L - 1) / ((2 * k - 1) * L) ** 2)
        check(2 < lower <= L / Lb, f"R lower bound on [{k}]")
        check(k < 8 or lower > Fr(41, 20), f"gap bound stays above 2.05 on [{k}]")


def mean_bound(x0, c):
    """k * (lower bound on L_bar) from F_V(x0/k) >= c, x0 >= 1/2, 0 <= c < 1 (Step 14)."""
    if type(x0) is not Fr or type(c) is not Fr or not (0 <= c < 1) or 2 * x0 < 1:
        raise ValueError("Invalid mean_bound arguments")
    return Fr(1, 4) + c * (x0 - Fr(1, 2)) + c * c / 4 + x0 * c * c / (2 * (1 - c))


def check_mean_floor():
    for bad in ((Fr(1, 3), Fr(1, 2)), (Fr(3, 5), Fr(1)), (0.6, Fr(1, 10))):
        try:
            mean_bound(*bad)
        except ValueError:
            continue
        raise AssertionError(f"mean_bound accepted {bad!r}")
    x55, c55 = Fr(211, 400), Fr(1, 10 ** 14)   # THM_GAIN55: F_V(211/(400k)) > 10^-14 for k >= 2
    floor = mean_bound(x55, c55)
    check(floor > Fr(1, 4) + Fr(11, 400) * c55 > Fr(1, 4), "strict mean floor from GAIN55")
    # Barrier B2: one level x0 = 3/5 would need c >= 11/100, but {1,3,4,5,7} has 73/750.
    check(mean_bound(Fr(3, 5), Fr(11, 100)) > Fr(26775, 100000), "x0=3/5 needs c near 11/100")
    check(mean_bound(Fr(3, 5), Fr(1, 10)) < Fr(26775, 100000), "c = 1/10 is not enough at x0=3/5")
    check(p1.F((1, 3, 4, 5, 7), Fr(3, 25)) == Fr(73, 750) < Fr(1, 10), "F(3/(5k)) on {1,3,4,5,7}")
    check(p1.F((1, 2), Fr(3, 10)) == Fr(1, 10), "F(3/(5k)) on {1,2}")
    sets = [V for V in SPAN_SETS if len(V) >= 2]
    sets += [tuple(oracle.E12A_CAP), tuple(range(1, 13)), (1, 5, 6, 7, 8, 11, 13, 19)]
    for V in sets:
        k = len(V)
        L, Lb, _ = p1.profile(V)
        for x0 in (x55, Fr(3, 5), Fr(3, 4)):
            c = p1.F(V, x0 / k)
            check(k * Lb >= mean_bound(x0, c), f"measure-to-mean lemma {V} x0={x0}")
        check(p1.F(V, x55 / k) > c55 and k * Lb > floor, f"GAIN55 consistency {V}")
    # Data: the mean record 32/99 stands against the best annealed 8-set.
    L8, Lb8, _ = p1.profile((1, 5, 6, 7, 8, 11, 13, 19))
    check((L8, Lb8) == (Fr(3, 25), Fr(168821, 4176900)) and 8 * Lb8 > Fr(32, 99), "8-set record")
    # Data: the residue family {v : v != 2 mod 4} beats [k] in mean for k = 8, 12, 16.
    for k in (8, 12, 16):
        W = [v for v in range(1, 3 * k) if v % 4 != 2][:k]
        check(p1.profile(W)[1] < p1.profile(range(1, k + 1))[1], f"mod-4 family beats [k], k={k}")


def main():
    check_span_identities()
    check_gap_bound()
    check_mean_floor()
    print("WAVE22B_PHASE2_OK: span integrals I1/I2; R-2 gap bound; strict mean floor > 1/4")


if __name__ == "__main__":
    main()
