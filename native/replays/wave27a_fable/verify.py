#!/usr/bin/env python3
"""Wave 27A exact replay: kernel decoupling excess, single-gap LRC, half-threshold free-width law.

Exact int/Fraction only (zero binary floats). Run: python3 -OB verify.py
Imports ../native/oracle.py unmodified. Every check raises ValueError, so -O cannot skip it.
"""
import json
import pathlib
import re
import sys
from fractions import Fraction as Fr
from functools import reduce
from itertools import combinations
from math import comb, factorial, gcd, isqrt, lcm

HERE = pathlib.Path(__file__).resolve().parent
NATIVE = HERE.parent / "native"
sys.path.insert(0, str(NATIVE))
import oracle  # noqa: E402


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def L(V):
    return oracle.exact_L(list(V))[0]


# ---------- free set G_d(U) and its largest component ----------

def components(U, d):
    """Nondegenerate components of G_d(U) = {t : ||ut|| >= d for all u in U} inside [0,1], exact."""
    U = sorted(set(U))
    d = Fr(d)
    p, q = d.numerator, d.denominator
    M = reduce(lcm, U)
    D = M * q
    iv = []
    for u in U:
        c = M // u
        iv.extend(((a * q - p) * c, (a * q + p) * c) for a in range(u + 1))
    iv.sort()
    out, cur = [], iv[0][1]
    for lo, hi in iv[1:]:
        if lo > cur:
            out.append((Fr(cur, D), Fr(lo, D)))
        if hi > cur:
            cur = hi
    return out


def width(U, d):
    """(W_d(U), left endpoint of a widest component); W=0 if there is no nondegenerate component."""
    best, left = Fr(0), None
    for a, b in components(U, d):
        if b - a > best:
            best, left = b - a, a
    return best, left


def WH(U, d):
    return width(U, d)[0] * max(U)


# ---------- kernels: convolutions of uniform densities (generalised Irwin-Hall) ----------

def conv_cdf(widths, y):
    """CDF at y of the convolution of the uniform densities on [0,w], w in widths."""
    m = len(widths)
    total = Fr(0)
    for size in range(m + 1):
        for S in combinations(range(m), size):
            z = y - sum(widths[i] for i in S)
            if z > 0:
                total += (-1) ** size * z ** m
    den = factorial(m)
    for w in widths:
        den *= w
    return total / den


def kernel_mass(widths, v, d, x):
    """phi(B_v(d) - x) for phi = conv of uniforms; support [0, sum widths]."""
    span = sum(widths)
    lo = (x * v - d).numerator // (x * v - d).denominator - 1
    hi = ((x + span) * v + d).numerator // ((x + span) * v + d).denominator + 2
    return sum(conv_cdf(widths, Fr(a + d) / v - x) - conv_cdf(widths, Fr(a - d) / v - x)
               for a in range(lo, hi))


def frac(x):
    return x - (x.numerator // x.denominator)


def excess1(v, W, d):
    """Exact sup_x of uniform-kernel mass minus 2d."""
    f = frac(Fr(v) * W)
    return (min(f, 2 * d) - 2 * d * f) / (v * W)


def excess2(v, W, d):
    """Exact sup_x of Fejer (triangle) kernel mass minus 2d; N=vW/2, f={N}."""
    N = Fr(v) * W / 2
    f = frac(N)
    g = min(f, 1 - f)
    e = d * (2 * f * (1 - f) - d) if d <= g else g * g * (1 - 2 * d)
    return e / (N * N)


def q1_decoupling():
    grid = 48
    cases = [(v, W, d) for v in (3, 5, 8) for W in (Fr(1, 2), Fr(7, 10), Fr(13, 15), Fr(11, 8), Fr(5, 3))
             for d in (Fr(1, 5), Fr(1, 9), Fr(2, 7))]
    for v, W, d in cases:
        xs = [Fr(i, grid * v) for i in range(grid)]
        # m=1: sup is attained where an arc end meets a support end; closed form is exact.
        cand = {frac(Fr(v) * (Fr(a + s * d) / v - e)) / v for a in (0, 1) for s in (-1, 1) for e in (0, W)}
        m1 = max(kernel_mass([W], v, d, x) for x in cand | set(xs))
        check(m1 == 2 * d + excess1(v, W, d), f"m=1 closed form fails at {(v, W, d)}")
        check(excess1(v, W, d) <= 2 * d * (1 - 2 * d) / (v * W), "m=1 ceiling")
        # m=2: maximiser has an arc centred on the peak of the triangle.
        peak = frac(Fr(v) * (-W / 2)) / v
        m2c = kernel_mass([W / 2, W / 2], v, d, peak)
        check(m2c == 2 * d + excess2(v, W, d), f"m=2 closed form fails at {(v, W, d)}")
        check(max(kernel_mass([W / 2, W / 2], v, d, x) for x in xs) <= m2c, "m=2 centre is not the sup")
        check(excess2(v, W, d) <= 2 * d * (1 - 2 * d) / (v * W) ** 2, "m=2 ceiling")
        # general order m: elementary ceiling 2d(m-1)^(m-1)/(vW)^m; even m: rational zeta ceiling.
        for m in (3, 4):
            top = max(kernel_mass([W / m] * m, v, d, x) for x in xs[::4])
            check(top - 2 * d <= 2 * d * Fr((m - 1) ** (m - 1)) / (v * W) ** m, f"order-{m} elementary ceiling")
            if m == 4:
                check(top - 2 * d <= Fr(512, 45) * d / (v * W) ** 4, "order-4 zeta(4) ceiling")
    # equality cases: vW = 2d mod 1 for m=1, vW odd for m=2; vanishing when vW/m is an integer.
    d = Fr(1, 7)
    check(excess1(4, Fr(1, 4) * (3 + 2 * d), d) == 2 * d * (1 - 2 * d) / (3 + 2 * d), "m=1 equality case")
    check(excess2(4, Fr(5, 4), d) == 2 * d * (1 - 2 * d) / 25, "m=2 equality case")
    check(excess1(4, Fr(3, 4), d) == 0 and excess2(4, Fr(6, 4), d) == 0, "integer periods give zero excess")
    # annihilator: one uniform factor of width exactly 1/v per fast speed gives mass exactly 2d.
    for fast, d in (((7, 9), Fr(1, 5)), ((6, 10, 15), Fr(1, 8)), ((5, 8, 11, 13), Fr(1, 9))):
        ws = [Fr(1, v) for v in fast]
        for v in fast:
            for i in range(5):
                check(kernel_mass(ws, v, d, Fr(i, 5 * v) + Fr(1, 97)) == 2 * d, "annihilator is not exact")
    # one speed: uniform on floor(vW)/v is optimal (excess 0 once vW>=1); below one period 2d/(vW) is forced.
    check(excess1(4, Fr(1, 4), d) == 0, "one period")


# ---------- Q1: single-gap theorems, replayed against the oracle ----------

def criteria(slow, fast, d):
    """Which sufficient conditions of THM_W27A_SINGLE_GAP hold for V = slow + fast."""
    s = len(fast)
    W = width(slow, d)[0]
    margin = 1 - 2 * d * s
    if margin <= 0 or W == 0:
        return {}
    c = 2 * d * (1 - 2 * d)
    out = {
        "harmonic": sum(Fr(1, v) for v in fast) * c < W * margin,
        "fejer": sum(Fr(1, v * v) for v in fast) * c < W * W * margin,
        "zeta4": sum(Fr(1, v ** 4) for v in fast) * Fr(512, 45) * d < W ** 4 * margin,
        "annihilator": sum(Fr(1, v) for v in fast) <= W,
    }
    # hybrid: annihilate the slowest fast speed, spend the remaining width on the uniform kernel.
    a = min(fast)
    w0 = W - Fr(1, a)
    rest = [v for v in fast if v != a]
    out["hybrid"] = w0 > 0 and sum(Fr(1, v) for v in rest) * c < w0 * margin
    return out


def q1_single_gap():
    hits = {key: 0 for key in ("harmonic", "fejer", "zeta4", "annihilator", "hybrid")}
    slows = [(1, 2), (1, 3), (2, 3), (1, 2, 3), (1, 2, 4), (2, 3, 5), (1, 3, 4), (1, 2, 3, 4)]
    for slow in slows:
        r = len(slow)
        for s in (1, 2, 3):
            k = r + s
            d = Fr(1, k + 1)
            if 2 * s >= k + 1:
                continue
            pool = range(max(slow) + 1, 32, 2 if s == 3 else 1)
            for fast in combinations(pool, s):
                got = criteria(slow, fast, d)
                if any(got.values()):
                    check(L(slow + fast) > d, f"single-gap theorem fails on {slow}+{fast}")
                    for key, val in got.items():
                        hits[key] += bool(val)
    check(all(hits[key] > 0 for key in hits), f"a criterion was never exercised: {hits}")
    # the slow set need not consist of the smallest speeds
    slow, fast, d = (1, 2, 30), (25,), Fr(1, 5)
    W = width(slow, d)[0]
    check(W == Fr(1, 50) and 25 * W > 2 * d and L(slow + fast) > d, "unordered slow set example")
    # tight sets are never certified (the criteria force strict clearance)
    for k in (4, 5, 6, 7):
        for r in range((k + 1) // 2, k):
            got = criteria(tuple(range(1, r + 1)), tuple(range(r + 1, k + 1)), Fr(1, k + 1))
            check(not any(got.values()), "criterion certified the tight set [k]")
    return hits


def kappa1(k, s):
    """m=1 uniform threshold: min(V_fast) W > kappa1 suffices at d=1/(k+1)."""
    return Fr(2 * s * (k - 1), (k + 1) * (k + 1 - 2 * s))


def ratio_inductive(k, r):
    return Fr((k - 1) * (r + 1), 2 * r - k + 1)


def ratio_unconditional(k, r):
    return Fr(400 * r * (k - r) * (k - 1), (2 * r - k + 1) * (211 * (k + 1) - 400 * r))


def q1_ratios():
    for k in range(2, 60):
        d = Fr(1, k + 1)
        window = []
        for r in range(1, k):
            s = k - r
            if 2 * s >= k + 1:
                continue
            check(kappa1(k, s) == 2 * d * s * (1 - 2 * d) / (1 - 2 * d * s), "kappa1 algebra")
            floor_ind = 2 * (Fr(1, r + 1) - d)
            check(ratio_inductive(k, r) == kappa1(k, s) / floor_ind, "inductive ratio algebra")
            if r >= 2 and 400 * r < 211 * (k + 1):  # THM_GAIN55 needs at least two speeds
                floor_unc = 2 * (Fr(211, 400 * r) - d)
                check(ratio_unconditional(k, r) == kappa1(k, s) / floor_unc, "unconditional ratio algebra")
                window.append(r)
        check(bool(window) == (k >= 3), f"unconditional window at k={k}")
        if k >= 3:
            best = min(ratio_inductive(k, r) for r in range((k + 1) // 2, k))
            check(best == k and ratio_inductive(k, k - 1) == k, "inductive optimum is r=k-1 with ratio k")
    # middle gap under induction is quadratic at s=k/2 and linear at any fixed fraction above 1/2
    check(ratio_inductive(100, 50) == Fr(99 * 51), "half split")
    check(ratio_inductive(400, 300) < 600, "r=3k/4 gives about 3k/2")
    # Fejer under induction: squared ratio kappa1*((r+1)(k+1)/(2s))^2 never drops to k^2; optimum near s=k/3
    k = 600
    fej = {s: kappa1(k, s) * Fr((k - s + 1) * (k + 1), 2 * s) ** 2 for s in range(1, k // 2 + 1)}
    check(2 * k * k < min(fej.values()) < Fr(21, 10) * k * k and abs(min(fej, key=fej.get) - k // 3) <= 3, "Fejer inductive")
    check(fej[1] == Fr(k * k * (k + 1), 2), "Fejer at s=1")
    check(kappa1(k, k // 2) / (2 * (Fr(1, k) - Fr(1, k + 1))) == Fr(k * k * (k - 1), 2), "trivial floor 1/(2r) at r=k/2")
    # unconditional: the optimum sits near r = (1+11/400) k/2 and equals about 660.66 k (m=1)
    for k in (4000, 40000, 400000):
        best = min(ratio_unconditional(k, r) for r in range(k // 2, 211 * (k + 1) // 400 + 1)
                   if 400 * r < 211 * (k + 1) and 2 * (k - r) < k + 1)
        check(648 * k < best < 661 * k, f"unconditional m=1 ratio at k={k}")
    check(best > 660 * k, "unconditional m=1 constant tends to 4*10^4*(1-e^2)/121... about 660.66")
    check(ratio_unconditional(3, 2) == Fr(200, 11) and ratio_unconditional(4, 2) == Fr(320, 17), "small k")
    # Fejer version: squared ratio = kappa1 / floor^2; optimum about 101.6 k
    k = 60000
    best_sq = min(kappa1(k, k - r) / (2 * (Fr(211, 400 * r) - Fr(1, k + 1))) ** 2
                  for r in range(k // 2 + 1, 211 * (k + 1) // 400))
    check((101 * k) ** 2 < best_sq < (102 * k) ** 2, "unconditional m=2 ratio")
    # width floor W*H >= 2(L-d) used above (THM_W16B_UNIT_GAP_FLOOR c), spot replay
    for U in ((1, 2, 3), (2, 5, 7), (1, 3, 4, 7), (3, 4, 5, 6, 7)):
        d = Fr(1, 2 * len(U) + 1)
        check(WH(U, d) >= 2 * (L(U) - d), "Lipschitz floor")


# ---------- Q2: extremal table and the two-block family ----------

TABLE = {  # m: (box N, {threshold d*m as (num, den, shift): (min W*H, minimiser)})
    2: (40, {"half": (Fr(2, 5), (1, 2)), "2m": (Fr(1, 4), (1, 2)), "1/3": (Fr(1, 2), (1, 2)),
             "2/5": (Fr(2, 5), (1, 2)), "9/20": (Fr(13, 40), (1, 2))}),
    3: (30, {"half": (Fr(1, 3), (1, 3, 4)), "2m": (Fr(5, 18), (1, 3, 4)), "1/3": (Fr(4, 9), (1, 3, 4)),
             "2/5": (Fr(16, 45), (1, 3, 4)), "9/20": (Fr(19, 60), (1, 3, 4))}),
    4: (26, {"half": (Fr(3, 10), (1, 4, 5, 6)), "2m": (Fr(1, 4), (1, 3, 4, 5)), "1/3": (Fr(2, 5), (1, 5, 6, 7)),
             "2/5": (Fr(33, 100), (1, 4, 5, 6)), "9/20": (Fr(237, 800), (1, 4, 5, 6))}),
    5: (20, {"half": (Fr(3, 11), (1, 3, 4, 5, 7)), "2m": (Fr(9, 40), (1, 3, 4, 5, 7)),
             "1/3": (Fr(1, 3), (1, 6, 7, 8, 9)), "2/5": (Fr(3, 10), (1, 6, 7, 8, 9)),
             "9/20": (Fr(11, 40), (1, 6, 7, 8, 9))}),
    6: (17, {"half": (Fr(31, 130), (1, 4, 7, 9, 10, 11))}),
}


def threshold(name, m):
    return {"half": Fr(1, 2 * m + 1), "2m": Fr(1, 2 * m), "1/3": Fr(1, 3 * m),
            "2/5": Fr(2, 5 * m), "9/20": Fr(9, 20 * m)}[name]


def box_min(m, N, ds):
    """Exhaustive minimum of W_d(U)*max U over gcd-1 m-subsets of [1,N], all thresholds at once."""
    q = reduce(lcm, (d.denominator for d in ds))
    M = reduce(lcm, range(1, N + 1))
    D = M * q
    arcs = {}
    for di, d in enumerate(ds):
        p = d.numerator * (q // d.denominator)
        for u in range(1, N + 1):
            c = M // u
            arcs[di, u] = [((a * q - p) * c, (a * q + p) * c) for a in range(u // 2 + 2)]
    best = [None] * len(ds)
    for U in combinations(range(1, N + 1), m):
        if reduce(gcd, U) != 1:
            continue
        for di in range(len(ds)):
            iv = []
            for u in U:
                iv += arcs[di, u]
            iv.sort()
            cur, w = iv[0][1], 0
            for lo, hi in iv[1:]:
                if 2 * cur >= D:
                    break
                if lo > cur:
                    w = max(w, (D - 2 * cur) if 2 * lo > D else lo - cur)
                if hi > cur:
                    cur = hi
            val = (w * U[-1], U)
            if best[di] is None or val < best[di]:
                best[di] = val
    return [(Fr(w, D), U) for w, U in best]


def q2_table():
    for m, (N, rows) in TABLE.items():
        names = list(rows)
        ds = [threshold(name, m) for name in names]
        got = box_min(m, N, ds)
        for name, d, (w, U) in zip(names, ds, got):
            check((w, U) == rows[name], f"table m={m} {name}: got {w} at {U}")
            check(WH(U, d) == w, "table value disagrees with the reference width routine")
            if 2 * d * m < 1:
                check(w >= (1 - 2 * d * m) / m, "arc-count floor")
            check(w >= 2 * (L(U) - d), "Lipschitz floor on the table")
            check(w >= 2 * (Fr(1, m + 1) - d), "table entry below the LRC+Lipschitz floor")


SEARCHED = [  # annealed witnesses (upper bounds only): (set, d, W*max)
    ((1, 2, 9, 11, 12, 13, 14, 15), Fr(1, 17), Fr(145, 663)),
    ((1, 2, 3, 7, 9, 11, 12, 13, 15), Fr(1, 19), Fr(11, 57)),
    ((1, 2, 3, 4, 6, 11, 13, 15, 16, 17, 18, 19, 21, 23), Fr(1, 29), Fr(5, 29)),
    ((1, 2, 3, 4, 10, 14, 17, 21, 23, 24, 25, 27, 29, 30, 31, 33, 35, 37, 38, 39, 41), Fr(1, 43), Fr(41, 344)),
    ((1, 2, 12, 28, 35, 45, 52, 53, 62, 63, 64, 65, 66, 68, 72, 73, 75, 76, 78, 80), Fr(1, 60), Fr(2, 9)),
    ((1, 2, 6, 24, 34, 35, 40, 44, 46, 47, 49, 50, 52, 53, 54, 56, 58, 63, 64, 65), Fr(1, 50), Fr(2353, 11900)),
]


def q2_searched():
    for U, d, val in SEARCHED:
        m = len(U)
        check(WH(U, d) == val, f"searched witness at m={m}")
        if d == Fr(1, 2 * m + 1):  # between 0.54/sqrt(m) and 0.65/sqrt(m), and below the two-block value
            check(Fr(54, 100) ** 2 < val * val * m < Fr(65, 100) ** 2, "searched witness scale")
            check(val < Fr(2 * isqrt(m) + 1, 2 * m + 1), "searched witness beats the two-block family")
        check(val >= 2 * (Fr(1, m + 1) - d), "searched witness below the LRC+Lipschitz floor")


def two_block(m, j):
    return list(range(1, j + 1)) + list(range(m + 1, 2 * m - j + 1))


def two_block_bound(m, j):
    """Proved ceiling for W_{1/n}(U_{m,j})*max, n=2m+1, valid for m>=4j (blueprint Steps 17-22)."""
    n, H = 2 * m + 1, 2 * m - j
    terms = []
    for q in range(1, j + 1):
        terms.append(Fr((3 * q * (m + 1) + (n + q) * (j - 1)) * H, q * n * (H - q + 1) * (m + q)))
        terms.append(Fr(j * H, n * q * (H - q + 1)))
        terms.append(Fr((4 * j + q + 2) * H, n * (2 * m - 2 * j - q) * (2 * m - 2 * j)))
    terms.append(Fr(H, m + 1) * (Fr(1, j + 1) + Fr(1, m - j + 1) - Fr(2, n)))
    return max(terms)


def orbit_gap(m, j, t):
    """Length of the largest gap of {u t mod 1 : m+1 <= u <= 2m-j}."""
    pts = sorted({frac(u * t) for u in range(m + 1, 2 * m - j + 1)})
    return max([b - a for a, b in zip(pts, pts[1:])] + [1 - pts[-1] + pts[0]])


def q2_family():
    for m in range(10, 61):
        n = 2 * m + 1
        d = Fr(1, n)
        for j in range(1, m // 4 + 1):
            U = two_block(m, j)
            H = max(U)
            comps = components(U, d)
            w = max(b - a for a, b in comps) * H
            check((Fr(2, n), Fr(2 - d) / H) in comps, f"explicit component missing at {(m, j)}")
            check(Fr(2 * j + 1, n) <= w <= two_block_bound(m, j), f"two-block bounds fail at {(m, j)}")
            tq = [Fr((3 * q * (m + 1) + (n + q) * (j - 1)) * H, q * n * (H - q + 1) * (m + q)) for q in range(1, j + 1)]
            check(tq[0] == Fr(2 * j + 1, n) == max(tq), "Step 19 term is largest at q=1")
    exact = {}
    for m in (16, 25, 36, 49, 64, 81, 100, 144, 196, 256):
        j = isqrt(m)
        w = WH(two_block(m, j), Fr(1, 2 * m + 1))
        check(w == Fr(2 * j + 1, 2 * m + 1), f"exact value at m={m}")
        exact[m] = w
    for m in range(16, 4001):
        j = isqrt(m)
        b = two_block_bound(m, j)
        check(b * b * m < 4, f"ceiling 2/sqrt(m) fails at m={m}")
        check(b * (j + 1) < 2, "ceiling 2/(j+1)")
    # witnesses against a universal positive constant
    check(exact[100] == Fr(7, 67) and exact[100] < Fr(1, 9), "m=100 witness")
    check(exact[256] == Fr(11, 171) and exact[256] < Fr(1, 15), "m=256 witness")
    # three-distance input of the proof: away from the Farey arcs the block orbit has no gap above 1/(j+1)+1/(m-j+1)
    for m, j in ((20, 4), (37, 6), (60, 7)):
        N = m - j
        for Q in (97, 211, 389):
            for a in range(1, Q):
                t = Fr(a, Q)
                if all(oracle.dist_to_int(q * t) * N >= 1 for q in range(1, j + 1)):
                    check(orbit_gap(m, j, t) < Fr(1, j + 1) + Fr(1, N + 1), "three-distance bound")
    # sub-half thresholds: a consecutive top block leaves a Theta(1) component, so the family is half-threshold specific
    m, j = 60, 7
    for al in (Fr(1, 3), Fr(2, 5)):
        top = int(m / al)
        U = list(range(1, j + 1)) + list(range(top - m + 1, top - j + 1))
        check(len(U) == m and WH(U, al / m) > Fr(1, 6), "sub-half block family should not be small")
    return exact


# ---------- Q2: multi-interval smoothed decoupling (Parseval) ----------

def T2(x, e):
    """Second antiderivative of the triangle density of half-width e (first antiderivative = its CDF)."""
    if x <= -e:
        return Fr(0)
    if x >= e:
        return Fr(x)
    if x <= 0:
        return (x + e) ** 3 / (6 * e * e)
    return x + (e - x) ** 3 / (6 * e * e)


def smoothed_mass(S, lam, e, v, d):
    """mu(B_v(d)) for mu = triangle_e * 1_S / lam, S a union of intervals."""
    total = Fr(0)
    for p, q in S:
        lo = ((p - e) * v).numerator // ((p - e) * v).denominator - 1
        hi = ((q + e) * v).numerator // ((q + e) * v).denominator + 2
        for a in range(lo, hi):
            c1, c2 = Fr(a - d) / v, Fr(a + d) / v
            total += T2(q - c1, e) - T2(p - c1, e) - T2(q - c2, e) + T2(p - c2, e)
    return total / lam


def gamma1(fast):
    return sum(Fr(min(fast), lcm(a, b)) for a in fast for b in fast)


def q2_parseval():
    for slow, d, delta, fasts in (((1, 2), Fr(1, 5), Fr(1, 20), ((7, 9), (12, 18), (30, 45, 60), (41, 43))),
                                  ((1, 2, 3), Fr(1, 7), Fr(1, 28), ((8, 12), (25, 35, 49), (64, 81)))):
        S = components(slow, d + delta)
        lam = sum(b - a for a, b in S)
        e = delta / max(slow)
        check(lam > 0, "empty S")
        for a, b in S:  # the smoothed support stays inside G_d(slow)
            check(any(x <= a - e and b + e <= y for x, y in components(slow, d)), "support leaves G_d")
        for fast in fasts:
            E = sum(abs(smoothed_mass(S, lam, e, v, d) - 2 * d) for v in fast)
            bound_sq = 4 * d * d * 2 * (1 - lam) * gamma1(fast) / (3 * lam * e * min(fast))
            check(E * E <= bound_sq, f"Parseval bound fails on {slow}+{fast}")
    # Gamma_1: diagonal floor, trivial ceiling, and the dilate v_min*[s]
    for fast in ((7, 9), (30, 45, 60), tuple(range(11, 31)), tuple(5 * i for i in range(1, 41))):
        g, s = gamma1(fast), len(fast)
        check(sum(Fr(min(fast), v) for v in fast) <= g <= s * s, "Gamma_1 range")
    check(gamma1(tuple(range(1, 201))) < 67, "Gamma_1 of [200] is polylog-small (s^2 = 40000)")
    primes = [p for p in range(200, 600) if all(p % r for r in range(2, 25))][:40]
    check(gamma1(primes) < len(primes) + 8, "Gamma_1 of pairwise coprime speeds is about s")
    # ratio algebra with the THM_GAIN55 measure floor lam0=10^-14: v_min/H > R_multi suffices
    lam0 = Fr(1, 10 ** 14)
    for k, r, g in ((50, 26, Fr(24)), (1000, 518, Fr(482)), (300000, 155500, Fr(144500))):
        s, d = k - r, Fr(1, k + 1)
        delta = Fr(211, 400 * r) - d
        direct = 8 * d * d * (1 - lam0) * g / (3 * lam0 * delta * (1 - 2 * d * s) ** 2)
        closed = Fr(3200 * r * (k + 1), 3 * (2 * r - k + 1) ** 2 * (211 * (k + 1) - 400 * r)) * g * (1 - lam0) / lam0
        check(delta > 0 and direct == closed, "multi-interval ratio algebra")
    check(54000 < closed * lam0 < 54200, "multi-interval constant about 5.41*10^4 * Gamma_1/(s*lam0), independent of k")


# ---------- delta cards: schema, prefixes, collisions, dangling references ----------

CLAIM_STATUS = {"theorem": {"PROVED_UNAUDITED"}, "barrier": {"PROVED_UNAUDITED"},
                "falsified": {"FALSIFIED"}, "open_bridge": {"OPEN"}}
PREFIX = {"theorem": "THM_W27A_", "barrier": "BARRIER_W27A_", "falsified": "FALSE_W27A_", "open_bridge": "OPEN_W27A_"}


def cards():
    pat = re.compile(r"^\s*- id:\s*(\S+)\s*$", re.M)
    native = {json.loads(x)["id"] for x in (NATIVE / "claims.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()}
    check(len(native) >= 325, f"native claim count {len(native)} < 325 (base 25e8ee98)")
    native_obj = set(pat.findall((NATIVE / "objects.yaml").read_text(encoding="utf-8")))
    text = (HERE / "delta_objects.yaml").read_text(encoding="utf-8")
    delta_obj = pat.findall(text)
    check(len(delta_obj) == len(set(delta_obj)) and delta_obj, "duplicate or missing delta object ids")
    check(all(i.startswith(("OBJ_W27A_", "EX_W27A_")) for i in delta_obj), "object prefix")
    check(not (set(delta_obj) & (native | native_obj)), "object id collision")
    head, _, tail = text.partition("\ncounterexamples:")
    check(head.lstrip().startswith("#") or head.lstrip().startswith("objects:"), "objects section")
    for block in re.split(r"\n(?=  - id:)", head)[1:]:
        for key in ("kind:", "symbol:", "definition:", "invariants:", "status:", "source:"):
            check(f"\n    {key}" in block, f"object card missing {key}")
        check(re.search(r"\n    kind: proto_definition\n", block) and
              re.search(r"\n    status: (proved_unaudited|open_investigation)\n", block + "\n"), "object kind/status")
    for block in re.split(r"\n(?=  - id:)", tail)[1:]:
        for key in ("kind:", "definition:", "properties:"):
            check(f"\n    {key}" in block, f"example card missing {key}")
        check(re.search(r"\n    kind: (finite_set|finite_family|family)\n", block), "example kind")
    lines = [x for x in (HERE / "delta_claims.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    claims = [json.loads(x) for x in lines]
    ids = [c["id"] for c in claims]
    check(len(ids) == len(set(ids)), "duplicate delta claim ids")
    check(not (set(ids) & (native | native_obj | set(delta_obj))), "claim id collision")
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
    n_lines = len((HERE / "blueprint.md").read_text(encoding="utf-8").splitlines())
    check(n_lines <= 150, f"blueprint has {n_lines} lines")
    return len(claims), len(delta_obj), n_lines, len(native)


def main():
    q1_decoupling()
    hits = q1_single_gap()
    q1_ratios()
    q2_table()
    q2_searched()
    exact = q2_family()
    q2_parseval()
    n_claims, n_obj, n_lines, n_native = cards()
    print("Q1 decoupling: m=1 and m=2 closed forms exact; annihilator kernel has zero excess")
    print("Q1 single-gap: oracle-confirmed instances per criterion", hits)
    print("Q1 ratios: inductive (k-1)(r+1)/(2r-k+1), min k at r=k-1; unconditional m=1 about 660.66k, m=2 about 101.6k")
    print("Q2 table (box-exhaustive min of W*max at d=1/(2m+1)):",
          {m: str(rows["half"][0]) for m, (N, rows) in TABLE.items()})
    print("Q2 two-block family W*max =", {m: str(w) for m, w in exact.items()})
    print("Q2 Parseval multi-interval bound replayed exactly on small instances")
    print(f"cards: {n_claims} claims, {n_obj} objects/examples, blueprint {n_lines} lines; "
          f"no collisions, no dangling refs against native ({n_native} claims)")
    print("WAVE 27A VERIFY: ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
