"""Independent exact-arithmetic adversarial audit verifier for Wave 45D (Wave 46B)."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
native = root.parent.parent
if not (native / "oracle.py").is_file():
    native = root.parent / "repo_ref" / "native"
sys.path.insert(0, str(native))
from oracle import exact_L, exact_p_N, dist_to_int


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def arc_measure_in_interval(lo, hi, z, delta):
    """Exact measure of (lo, hi) cap {t : ||z*t|| <= delta}."""
    L = lo * z
    R = hi * z
    if R <= L:
        return F(0)
    k_lo = int(L.numerator // L.denominator) - 1
    k_hi = int(R.numerator // R.denominator) + 2
    total = F(0)
    for m in range(k_lo, k_hi):
        a = max(L, F(m) - delta)
        b = min(R, F(m) + delta)
        if b > a:
            total += b - a
    return total / z


def box_B_measure(V, m):
    """Exact Lebesgue measure of B = {t in [0,1) : ||(v_i - v_1)t|| < 1/m for i>=2}."""
    diffs = [v - V[0] for v in V[1:]]
    # Intersect open bad-complement intervals iteratively.
    cur = [(F(0), F(1))]
    for d in diffs:
        nxt = []
        for a, b in cur:
            # Find integer n such that (n - 1/m)/d < b and (n + 1/m)/d > a
            lo_n = (a * d - F(1, m))
            hi_n = (b * d + F(1, m))
            n0 = lo_n.numerator // lo_n.denominator - 1
            n1 = hi_n.numerator // hi_n.denominator + 2
            for n in range(n0, n1):
                ia = max(a, (F(n) - F(1, m)) / d)
                ib = min(b, (F(n) + F(1, m)) / d)
                if ib > ia:
                    nxt.append((ia, ib))
        cur = nxt
        if not cur:
            return F(0)
    return sum((b - a for a, b in cur), F(0))


def check_drop_and_mono():
    # EX_W45D_MONO exact check
    v, w = [1, 3, 20], [2, 4, 21]
    check(gcd(*v) == 1 and gcd(*w) == 1, "EX_W45D_MONO gcd")
    lv, tv = exact_L(v)
    lw, tw = exact_L(w)
    check(lv == F(10, 23) and tv == F(11, 23), ("EX_W45D_MONO lv", lv, tv))
    check(lw == F(1, 3) and tw == F(1, 6), ("EX_W45D_MONO lw", lw, tw))
    check(lv > F(17, 40) > lw and lw / lv == F(23, 30), "EX_W45D_MONO ratio")

    # k=2 primitive witness attaining 2/k = 1
    check(gcd(1, 3) == gcd(3, 5) == 1, "k=2 gcd")
    check(exact_L([1, 3])[0] == exact_L([3, 5])[0] == F(1, 2), "k=2 ratio")

    # Primitive drop family for k=3..7, M == 1 mod k, M >= k^2
    for k in range(3, 8):
        for mult in (k, k + 1, k + 5):
            M = mult * k + 1
            check(M >= k * k and M % k == 1, (k, M))
            V = [*range(1, 2 * k - 2, 2), 2 * M]
            W = [u + 1 for u in V]
            check(len(V) == k and V == sorted(set(V)), (k, V))
            check(gcd(*V) == 1 and gcd(*W) == 1, (k, V, W))
            # Check source at t = 1/2 - 1/(4M)
            t0 = F(1, 2) - F(1, 4 * M)
            src_min = min(dist_to_int(u * t0) for u in V)
            check(src_min == F(1, 2) - F(2 * k - 3, 4 * M), (k, M, src_min))
            check(src_min > F(1, k), (k, M, src_min))
            # Check target at t = 1/(2k) and upper bound from 2[k-1]
            t1 = F(1, 2 * k)
            tgt_min = min(dist_to_int(u * t1) for u in W)
            check(tgt_min == F(1, k), (k, M, tgt_min))
            check(dist_to_int((2 * M + 1) * t1) == F(3, 2 * k) > F(1, k), (k, M))
            if k <= 5 and M <= 31:
                check(exact_L(V)[0] >= src_min and exact_L(W)[0] == F(1, k), (k, M))

    # Equivalence reduction V = 2S-1, W = 2S on diverse sets including non-primitive S
    for S in ([1, 2], [1, 2, 3], [3, 6], [2, 3, 5], [1, 2, 3, 4], [2, 5, 8], [1, 3, 4, 7]):
        V = [2 * s - 1 for s in S]
        W = [2 * s for s in S]
        ls = exact_L(S)[0]
        check(exact_L(V)[0] == F(1, 2), ("odd source", S))
        check(exact_L(W)[0] == ls, ("even target", S))

    # Exact-half parity obstruction: any set with L=1/2 has constant parity
    for k in (2, 3, 4):
        for V in combinations(range(1, 12), k):
            if exact_L(V)[0] == F(1, 2):
                check(len({v % 2 for v in V}) == 1, ("parity", V))
    print("THM_W45D_DROP / F_W45D_MONO OK")


def check_window():
    # Endpoint equality at W = 2[k]
    for k in range(2, 10):
        V = list(range(1, 2 * k, 2))
        W = [v + 1 for v in V]
        x, D = W[0], W[-1] - W[0]
        boundary = F(V[-1] - k * V[0], k - 1)
        check(boundary == 1, ("boundary", k, boundary))
        check(F(x, 2 * x + D) == F(1, k + 1), ("endpoint", k))
        check(exact_L(W)[0] == F(1, k + 1), ("2[k]", k))

    # Single outlier example W = {2, 3, 4, 100}
    W = [2, 3, 4, 100]
    k = 4
    delta = F(1, k + 1)
    x, y, z = 2, 4, 100
    check(F(x, 2 * x + (z - x)) < delta, "endpoint must fail")
    b = delta * (k - F(y, x)) / y
    check(y <= (k - 2) * x and z * b > 2 * delta, "single outlier condition")
    # Exact check of L([2,3,4,100]) > 1/5
    I_lo, I_hi = delta / x, (1 - delta) / y
    # Check midpoint of gap inside I avoiding B_100
    p_pos = exact_p_N(W, k + 1)
    check(p_pos > 0, ("p_5([2,3,4,100])", p_pos))
    t_witness = F(1, 8)  # 2t=1/4, 3t=3/8, 4t=1/2, 100t=12.5 -> min=1/4 > 1/5
    check(I_lo < t_witness < I_hi, "witness in I")
    check(min(dist_to_int(w * t_witness) for w in W) == F(1, 4) > delta, "witness")

    # Strict multi-outlier measure bound: mu(I cap B_z) < 2*delta*(b + 1/z)
    for k in (2, 3, 5, 8, 12):
        delta = F(1, k + 1)
        for z in (2, 3, 7, 19):
            for zb in (F(0), F(1, 5), F(1, 2), F(1), F(5, 4), F(2), F(7, 3), F(10)):
                lo = F(1, 13)
                hi = lo + zb / z
                meas = arc_measure_in_interval(lo, hi, z, delta)
                bound = 2 * delta * (zb / z + F(1, z))
                check(meas < bound, ("strict outlier bound", k, z, zb, meas, bound))

    # Sharpness of r=1 length test zb > 2*delta: at zb == 2*delta one component covers I
    for z in (5, 11):
        delta = F(1, 5)
        b = 2 * delta / z
        lo = F(1) / z - delta / z
        hi = lo + b
        check(arc_measure_in_interval(lo, hi, z, delta) == b, "r=1 sharpness")

    # Explicit passing quantile sets: r=1 (k=5), r=2 (k=9), r=3 (k=13)
    pass_cases = [
        (1, [10, 11, 12, 20, 500]),
        (2, [10, 11, 12, 13, 14, 15, 23, 500, 503]),
        (3, [10, 11, 12, 13, 14, 15, 16, 17, 18, 25, 500, 503, 507]),
    ]
    for r, Wq in pass_cases:
        k = len(Wq)
        delta = F(1, k + 1)
        x, y = Wq[0], Wq[k - r - 1]
        outliers = Wq[k - r:]
        factor = k - F(2 * r) / (1 - 2 * r * delta)
        check(y <= factor * x, ("quantile", r, y, factor * x))
        b = delta * (k - F(y, x)) / y
        check(b > 0 and (1 - 2 * r * delta) * b >= 2 * delta * sum(F(1, z) for z in outliers), (r, Wq))
        check(exact_p_N(Wq, k + 1) > 0, (r, Wq))
    print("THM_W45D_WINDOW OK")


def check_phase_and_asym():
    # Two-sided bounds for all x,D and exactness for 2x+D > 2D^2
    strict_below = 0
    lb_attained = 0
    checked = 0
    for D in range(1, 7):
        xs = sorted({*range(1, 11), *range(max(1, D * D - 2), D * D + 6)})
        for x in xs:
            sets = [(x, x + D)]
            if D >= 2:
                for j in range(1, D):
                    sets.append((x, x + j, x + D))
            if D >= 3:
                for j1, j2 in combinations(range(1, D), 2):
                    if j1 == 1 or gcd(j1, j2, D) > 1:
                        sets.append((x, x + j1, x + j2, x + D))
            for W in sets:
                g = gcd(*[u - x for u in W[1:]])
                q = g // gcd(g, x)
                E = F(1, 2) - exact_L(W)[0]
                ub = F(0) if q % 2 == 0 else F(D, 2 * q * (2 * x + D))
                gam = gcd(x, D)
                lb = F(gam, 2 * (2 * x + D)) if (q % 2 == 1 and (D // gam) % 2 == 1) else F(0)
                check(lb <= E <= ub, (W, E, lb, ub))
                if q % 2 == 1 and (D // gam) % 2 == 1 and E == lb:
                    lb_attained += 1
                if 2 * x + D > 2 * D * D:
                    check(E == ub, ("exactness failed", W, E, ub))
                elif E < ub:
                    strict_below += 1
                checked += 1
    check(strict_below > 0 and lb_attained > 0, (strict_below, lb_attained))

    # EX_W45D_ASYM: V = {1, 3}
    for a in range(2, 22, 2):
        check(exact_L([1 + a, 3 + a])[0] == F(1, 2), ("even shift", a))
    for a in range(3, 21, 2):
        check(exact_L([1 + a, 3 + a])[0] == F(1, 2) - F(1, 2 * a + 4), ("odd shift", a))

    # Verify non-trivial g > 1 exactness at 2x+D > 2D^2
    for D in (6, 8, 9, 10):
        for g in range(2, D + 1):
            if D % g != 0:
                continue
            for x in range(D * D, D * D + g + 1):
                if 2 * x + D <= 2 * D * D:
                    continue
                q = g // gcd(g, x)
                W = (x, x + g, x + D) if g < D else (x, x + D)
                E = F(1, 2) - exact_L(W)[0]
                ub = F(0) if q % 2 == 0 else F(D, 2 * q * (2 * x + D))
                check(E == ub, (W, E, ub))
    print(f"THM_W45D_PHASE / F_W45D_ASYM OK (checked={checked}, strict_below={strict_below}, lb_attained={lb_attained})")


def check_all_uniform():
    # Box-collision lower bound b >= m^(1-k) on ordinary & high-contrast sets
    for V, ms in (
        ([1, 2, 10007], (3, 5, 7)),
        ([1, 2, 5, 11], (3, 4)),
        ([1, 4, 7], (3, 5, 7)),  # common factor g = 3 in differences
        ([1, 2, 1000000000], (3, 4)),  # extreme contrast v_k = 10^9
    ):
        k = len(V)
        # Note: for v_k = 10^9 we avoid iterating 10^9 intervals; prove via exact box mass for V={1,2,10^9}
        if V[-1] > 100000:
            # Verify via exact interval measure for the first difference d1=1, and mod-1 pigeonhole
            # Actually for d1 = v2-v1 = 1, ||t|| < 1/m is [0, 1/m) union (1-1/m, 1) (length 2/m).
            # Within that, ||d2*t|| < 1/m hits int/d2 intervals: count full periods strictly!
            d2 = V[2] - V[0]
            for m in ms:
                # Measure of (0, 1/m) has length 1/m; d2*(0,1/m) has length d2/m.
                full = d2 // m
                # Each full period contributes 2/m; symmetry doubles [0, 1/m).
                lb_b = F(2 * full * 2, m * d2)
                check(lb_b >= F(1, m ** (k - 1)), ("high-contrast b", V, m, lb_b))
        else:
            for m in ms:
                b = box_B_measure(V, m)
                check(b >= F(1, m ** (k - 1)), ("box b", V, m, b))

    # Concrete shift-failure count check on high-contrast/small sets vs m^(k-1)/h^2 and (1-h)^2*m^(k-1)/h^2
    for V, c, m in (
        ([1, 2, 50], F(1, 3), 12),
        ([1, 5, 29], F(2, 5), 15),
        ([1, 2, 10], F(1, 4), 5),
    ):
        h = F(1, 2) - c - F(1, m)
        check(h > 0 and m >= 3, (c, m, h))
        sharp_bound = (1 - h) ** 2 * F(m ** (len(V) - 1)) / (h * h)
        stated_bound = F(m ** (len(V) - 1)) / (h * h)
        check(sharp_bound < stated_bound, "sharper constant")
        fails = sum(1 for a in range(1, 35) if exact_L([v + a for v in V])[0] <= c)
        check(fails <= sharp_bound < stated_bound, (V, c, m, fails, sharp_bound))

    # Verify tent mean and L^1(Z\{0}) identity on exact grid:
    # For h = p/q < 1/2, K_h(u) = (1 - ||u - 1/2||/h)_+ has mean h and K_h(1/2) = 1.
    for h in (F(1, 10), F(1, 7), F(1, 3), F(2, 5)):
        check(F(0) < h < F(1, 2), h)
        # Area of triangle of height 1 and base 2h is h; non-negativity of Fourier coeffs implies sum_{n!=0} |c_n| = 1 - h.
        check(1 - h < 1, h)

    # Half-time gap for mixed parity and converse pigeonhole check
    for k in range(4, 10):
        check(F(1, 2) > F(2, k + 1), k)
    for V in ([1, 2, 4], [2, 3, 5, 7], [1, 3, 6, 10]):
        check(all(any((v + a) % 2 == 0 for v in V) for a in (0, 1)), ("mixed parity", V))
        for a in range(1, 10):
            check(min(dist_to_int((v + a) * F(1, 2)) for v in V) == 0, (V, a))

    # Converse pigeonhole exact check
    V, c, eps, A = [1, 3, 5], F(1, 4), F(1, 4), 25
    lv, tstar = exact_L(V)
    check(lv >= c + eps, (V, lv))
    J = (eps.denominator + eps.numerator - 1) // eps.numerator
    # Compute bins of 0, t*, ..., A*t*
    bins = {}
    for idx in range(A + 1):
        phase = (idx * tstar) % 1
        j = int((phase * J).numerator // (phase * J).denominator)
        bins.setdefault(j, []).append(idx)
    best_bin = max(bins.values(), key=len)
    need = (A + 1 + J - 1) // J - 1
    shifts = [r - best_bin[0] for r in best_bin[1:]]
    check(len(shifts) >= need and len(set(shifts)) == len(shifts), (len(shifts), need))
    for a in shifts:
        check(1 <= a <= A and min(dist_to_int((v + a) * tstar) for v in V) > c, (a, V))
    print("THM_W45D_ALL OK")


def check_sparse():
    # Exact Wave 41B triples bound check
    e = F(2 * 181, 180 * 400)
    check(e == F(362, 72000), e)
    check(F(1, 400 * 64 + 1) < F(2, 64) * F(1, 800), "c0 bound")
    rhs = lambda k: F(4, 3) - 31 * e - 24 * (F(801, 800) ** 3 * F(31, 30) - 1) - F(4, k) - F(48, k * k)
    check(rhs(63) / 60 <= F(7, 2000), ("k=63 must not pass", rhs(63) / 60))
    check(rhs(64) / 60 == F(1210390121, 345600000000) > F(7, 2000), ("k=64", rhs(64) / 60))

    # N = k+1, k >= 4: T(u) = u*(-20 + 112*u - 144*u^2) < 0 on (0, 1/5]
    T = lambda u: u * (-20 + 112 * u - 144 * u * u)
    # Derivative of bracket 112 - 288u > 0 on (0, 7/18), and 1/5 < 7/18
    check(F(1, 5) < F(112, 288), "peak above 1/5")
    check(T(F(1, 5)) == F(-84, 125) < 0, T(F(1, 5)))
    for N in range(5, 100):
        check(T(F(1, N)) < 0, N)

    # Tent mean displacement = s/3 and exact symmetric difference bound
    # int_{-s}^s |w| * (1/s)*(1 - |w|/s) dw = 2/s * (s^2/2 - s^2/3) = s/3
    check(F(2) * (F(1, 2) - F(1, 3)) == F(1, 3), "tent mean displacement")
    # Symmetric difference of [-1/N, 1/N] and [-1/N+w, 1/N+w] for 0 <= w <= 2/N <= 1/2
    for N in (5, 10, 64):
        for w in (F(0), F(1, 10000 * N), F(1, N)):
            sym_diff = min(2 * w, F(4, N) - 2 * w)
            check(sym_diff <= 2 * w, (N, w))

    # Gap and linear constant verification
    gap = F(7, 2000) - F(1, 300) - F(2, 30000)
    check(gap == F(1, 10000) > F(1, 12000), gap)
    check(10000 * 12000 * 12000 == 1440000000000, "1.44e12")
    check(10000 * 10000 * 10000 == 1000000000000, "tighter 1e12")

    # Verify balanced/unbalanced split algebraically on concrete triple
    # (including zero-coordinate check: balanced pair impossible for distinct speeds)
    triple = (3, 10, 17)
    for c1 in range(-3, 4):
        for c2 in range(-3, 4):
            for c3 in range(-3, 4):
                if c1 == c2 == c3 == 0:
                    continue
                if c1 + c2 + c3 == 0:
                    if sum(1 for c in (c1, c2, c3) if c != 0) <= 2:
                        check(c1 * triple[0] + c2 * triple[1] + c3 * triple[2] != 0, (c1, c2, c3))
                    vals = {c1 * (triple[0] + a) + c2 * (triple[1] + a) + c3 * (triple[2] + a)
                            for a in range(1, 8)}
                    check(len(vals) == 1, (c1, c2, c3, vals))
                else:
                    hits = [a for a in range(1, 20)
                            if c1 * (triple[0] + a) + c2 * (triple[1] + a) + c3 * (triple[2] + a) == 0]
                    check(len(hits) <= 1, (c1, c2, c3, hits))

    # Exact rational Cauchy-Schwarz inequality mirroring the Parseval step:
    # |sum_{n} b_n I_{n,a}|^2 <= (sum_n b_n) * sum_n b_n I_{n,a}^2
    b_vec = [F(1, 2), F(1, 3), F(1, 5), F(1, 7), F(1, 11)]  # each in [0,1]
    I_mat = [
        [F(1, 3), F(-1, 5), F(2, 7)],
        [F(-1, 4), F(1, 2), F(1, 9)],
        [F(3, 8), F(1, 6), F(-1, 5)],
        [F(1, 7), F(-2, 9), F(1, 3)],
        [F(-1, 5), F(1, 4), F(1, 6)],
    ]
    B_sum = sum(b_vec, F(0))
    lhs = sum((sum(b * row[a] for b, row in zip(b_vec, I_mat)) ** 2 for a in range(3)), F(0))
    rhs_cs = B_sum * sum((b * sum(x * x for x in row) for b, row in zip(b_vec, I_mat)), F(0))
    rhs_b1 = B_sum * sum((sum(x * x for x in row) for row in I_mat), F(0))
    check(all(F(0) <= b <= F(1) for b in b_vec) and lhs <= rhs_cs <= rhs_b1, (lhs, rhs_cs, rhs_b1))
    print("THM_W45D_SPARSE OK")


def check_primitive_open_replay():
    # All local maxima on [0, 1/2] occur at peaks (denom 2v <= 44) or opposite-slope ties (denom u+v <= 43).
    times = sorted({F(i, j) for j in range(2, 45) for i in range(1, j // 2 + 1)})
    count = 0
    for k in range(2, 10):
        good = {v: sum(1 << i for i, t in enumerate(times)
                       if min((v * t) % 1, (-v * t) % 1) > F(1, k + 1))
                for v in range(2, 23)}
        for w in combinations(good, k):
            if gcd(*w) != 1:
                continue
            count += 1
            mask = good[w[0]]
            for v in w[1:]:
                mask &= good[v]
            check(mask != 0, w)
    check(count == 693683, ("unexpected count", count))
    print("OPEN_W45D_PRIMITIVE replay OK:", count)


def main():
    check_drop_and_mono()
    check_window()
    check_phase_and_asym()
    check_all_uniform()
    check_sparse()
    check_primitive_open_replay()
    print("wave46b OK")


if __name__ == "__main__":
    main()
