"""Scalar and logarithmic estimates for gain55.md. No floating point
enters the proof. Run with ordinary Python 3 (assertions must be enabled)."""

import itertools
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

from data import JOINT, LARGE, U

if not __debug__:
    raise RuntimeError("Enable assertions")
assert U == 10**6
D = F(55, 1000)
MU = 1 + D
B = F(63, 1000)
C = 1 - 2 * B
Q = 10**14


def top_root(lo, hi, f, scale=1000000):
    """Propose a bound by bisection. Callers verify the final endpoints."""
    a, b = int(lo * scale), -int(-hi * scale // 1)
    if f(F(b, scale)) <= 0:
        return hi
    while b - a > 1:
        mid = (a + b) // 2
        if f(F(mid, scale)) > 0:
            b = mid
        else:
            a = mid
    return F(b, scale)


@lru_cache(None)
def joint(p, J):
    caps = []
    last = D + B + F(1, p)
    for (r, t), (W, A, E, k, c, d, m, l) in JOINT.items():
        if p != r:
            continue
        k, c, d, m, l, bb, ee = [F(i, U) for i in [k, c, d, m, l, A[-1], E[-1]]]
        H = max(0, p * bb - 1, ee * p / (p - 1) - 1)
        charge = D if t else 2 * D - J
        assert W[-1] == U and k > 0 and k + d + l - m > 0

        def val(q, cv, c=c, d=d, k=k, m=m, l=l, charge=charge, bb=bb, ee=ee, H=H, t=t):
            a = MU - q
            excess = B**2 * (max(c - d, 0) + k / (p - 1))
            return (
                a
                + (bb + ee) * q
                + k * (a - D - a * a + max(0, cv - D + J))
                - d * a * a
                - m * a * q
                - l * q * q
                - excess
                - charge
                - H * (min(D, cv) if t else cv)
                - F(5, U)
            )

        vertices = [0, D - J, D, 2 * D - J]
        cap = max(
            top_root(0, last, lambda q, cv=cv: val(q, cv)) - cv for cv in vertices
        )
        if cap + 2 * D - J > last or any(val(last, cv) <= 0 for cv in vertices):
            continue
        assert 0 < cap and cap + 2 * D - J <= last
        assert all(val(q, cv) > 0 for cv in vertices for q in (cap + cv, last))
        caps.append(cap)
    assert caps
    return min(caps)


@lru_cache(None)
def unselected(p):
    if p > 47:
        assert p >= 53
        assert F(586, 10000) - F(586, 10000) ** 2 * F(53, 52) > D + F(1, U)
        assert F(1, 4) - 2 * D - 2 * MU / 52 > 0
        return F(1136, 10000) + F(1, p)
    f, k, c, d = LARGE[p]
    k, c, d = [F(i, U) for i in [k, c, d]]
    assert f[-1] == U and k > 0

    def test(q):
        rho = (
            c * MU**2 - 1 + F(5, U) + (d - c) * (MU - q) ** 2 + max(0, c - d) * B**2
        ) / k + B**2 / (p - 1)
        return q - (q - D) ** 2 - rho - 2 * D - F(1, U)

    last = D + B + F(1, p)
    cap = top_root(0, last, test)
    assert k + d - c > 0 and 0 < cap < last and min(test(cap), test(last)) > 0
    assert F(1, 4) - 2 * D - 2 * MU * max(0, d - c) / k > 0
    return cap


@lru_cache(None)
def pcap(p, left, right):
    if p <= 7:
        return joint(p, left)
    q = unselected(p)
    return min(q - D + right, q - 2 * D + 2 * right + F(p, 4 * (p - 1)) * q)


MAIN = F(1000400, U)
KAPPA = F(373400, U)
RATE = MAIN * MU - 1
AUXRATE = F(1001, 1000) * MU - 1
CBASE = F(110001, U)
E = F(5, U)
ZMAX = F(126, 1000)
MIX = [(550000, 10000), (600000, 4500), (650000, 1600), (700000, 300)]


def prelim():
    assert B - 2 * B**2 > D + F(1, U) and CBASE / C < ZMAX
    assert all((n - 1) * MU**2 > 2 * (D + F(1, U)) * n * n for n in range(2, 9))
    assert F(9, 1) / MU > 8
    assert F(1001, 1000) * (MU**2 - F(18, 25) ** 2) + F(403, 1000) + E < 1
    z = F(664, 10000)
    for h in [MU - z - F(18, 25), F(1, 2)]:
        lhs = (F(421, 1000) * (MU - z - h) - AUXRATE) * h - F(75, 10000) - E
        assert lhs - max(D + AUXRATE * z, F(379, 1000) * z * h + CBASE - C * z) > F(
            120, U
        )
    assert C - F(421 + 379, 2000) > 0
    assert C - F(421, 1000) * F(18, 25) - F(379, 1000) * (MU - F(18, 25)) > 0
    assert MAIN * MU - 1 == F(55422, U)
    assert F(1, 2) - CBASE > F(38, 100)
    assert (
        F(421, 2000) * F(46, 100) - AUXRATE * (MU - F(46, 100)) > D + F(75, 10000) + E
    )
    assert C + RATE - F(4746, 10000) * MU > F(4, 10)
    assert F(4, 10) / KAPPA > 2 * MU * (1 - C)


def geometry(j0, j1, lo, hi, lam):
    assert 0 <= j0 < j1 <= 55000 and 0 <= lo < hi <= 460000
    assert 0 <= lam <= F(7, 10)
    j, k, L, R = [F(i, U) for i in (j0, j1, lo, hi)]
    z = F(0)
    if L:

        def force(l):
            return (
                MU
                - l
                - (AUXRATE * (MU - l) + D + F(75, 10000) + E) / (F(421, 1000) * l)
            )

        z = max(z, min(force(L), force(R)))
    if z > ZMAX:
        return None
    assert MU - z - R - (CBASE - j - C * z) > lam / 2

    def target(l, price, error):
        h = MU - z - l
        c0 = CBASE - j - C * z
        m = h - c0
        slack = (
            h * (RATE + F(4746, 10000) * z) + c0 + E - (MAIN - price) * h * l + error
        )
        return m * (m - lam) - slack / KAPPA

    def column(r, e):
        price, error = F(r, U), F(e, U)

        def fun(l):
            return target(l, price, error)

        out = min(fun(L), fun(R))
        a = 1 - (MAIN - price) / KAPPA
        if a > 0:
            b = fun(1) - fun(0) - a
            opt = -b / (2 * a)
            if L < opt < R:
                out = min(out, fun(opt))
        return out

    return max(column(*q) for q in MIX), F(945000, U) + k - L


def up(a, b):
    assert b > 0
    return -(-a // b)


def round_up(x):
    return up(Q * x.numerator, x.denominator)


def round_lo(x):
    return Q * x.numerator // x.denominator


def _atanh_log(m, n):
    # log((1 + m/n)/(1 - m/n)) for 0 <= m/n <= 1/3.
    assert 0 <= 3 * m <= n and n > 0
    l = lo = m * Q // n
    h = hi = up(m * Q, n)
    a = b = 0
    ll, hh, den = l * l, h * h, Q * Q
    for j in range(18):
        a += lo // (2 * j + 1)
        b += up(hi, 2 * j + 1)
        lo = lo * ll // den
        hi = up(hi * hh, den)
        if lo == 0 and hi <= 1:
            # Both recurrences are now fixed. A positive upper term of
            # one stays one after each upward division by an odd integer.
            b += (17 - j) * hi
            break
    assert 2 * Q * 9 < 37 * 8 * 3**37
    return 2 * a, 2 * b + 1


LOG2 = _atanh_log(1, 3)


@lru_cache(36000)
def lg(m, n=1):
    assert n > 0 and m > 0
    if m < n:
        l, h = lg(n, m)
        return -h, -l
    k = m.bit_length() - n.bit_length()
    if n << k > m:
        k -= 1
    l, h = _atanh_log(m - (n << k), m + (n << k))
    return k * LOG2[0] + l, k * LOG2[1] + h


@lru_cache(16384)
def exp_bounds(x):
    assert x >= 0
    s = 0
    while x > Q << s:
        s += 1
    lo = hi = l = h = Q
    for i in range(1, 21):
        l = l * x // (i * Q << s)
        h = up(h * x, i * Q << s)
        lo += l
        hi += h
    assert 2 * Q < 51090942171709440000  # 21!
    hi += 1
    for _ in range(s):
        lo = lo * lo // Q
        hi = up(hi * hi, Q)
    return lo, hi


P0 = 2048
PBASE = 2010
PRIMES = [p for p in range(2, P0 + 1) if all(p % i for i in range(2, isqrt(p) + 1))]
STEP = 8
EXPS = [exp_bounds(j * Q // STEP)[1] for j in range(7 * STEP + 1)]
TAIL = F(173, 10000)


def tail(T, gamma, Y, a):
    """For all primes above 2048."""
    cu = T - gamma * F(lg(Y)[0], Q)
    assert T * Q >= gamma * lg(Y)[1] and 1 < Y < P0
    gu = T + gamma * F(lg(P0, Y)[1], Q)
    assert gamma + cu / F(lg(P0)[0], Q) <= F(72, 10)
    assert 0 < gamma * a <= F(42, 100)
    assert PBASE**58 > 82**100 and F(82, 81) < F(1016, 1000)
    assert 1 + F(1016, 82000) < F(1016, 1000)
    assert 4 * gu / P0 + 1 < F(lg(4000, 1016)[0], Q)
    assert P0 * a >= 4
    assert gu * a + 1 < F(lg(1000 * P0 * a.numerator, 1016 * a.denominator)[0], Q)
    assert 8 * gu / P0 < F(22, 100)
    assert exp_bounds(22 * Q // 100)[1] < Q * (1 + F(113, 100) * F(22, 100))
    assert (F(1016, 1000) * F(113, 100)) ** 2 * F(72, 10) < 10
    assert sum(i % 2 != 0 and i % 3 != 0 and i % 5 != 0 for i in range(30)) == 8
    assert F(8, 30) * (10 * F(lg(PBASE)[1] + Q, Q * PBASE) + F(102, 58 * 82)) < TAIL


def eval_exp(a, vlo, vhi):
    """Bounds on exp(a * v), with v in [vlo,vhi] / Q."""
    assert 0 <= vlo <= vhi
    return (
        exp_bounds(a.numerator * vlo // a.denominator)[0],
        exp_bounds(up(a.numerator * vhi, a.denominator))[1],
    )


def integral(t, base, d):
    """Upper bound on the integral up to t, in units of 1/Q."""
    if t <= base:
        return round_up(t)
    h = lg(t.numerator * base.denominator, t.denominator * base.numerator)[1]
    power = Q * Q // exp_bounds(up(h * (d - 1).numerator, (d - 1).denominator))[1]
    return round_up(base * (d - F(power, Q)) / (d - 1))


def penalty(x, l, reserve):
    if not x:
        return F(0)
    return max(
        0,
        F(2, 5) * max(0, l - reserve) if x >= 2 else 0,
        (F(3, 10) * l - (F(18, 10) * l + F(8, 10)) / x) / KAPPA,
    )


def parameters_checked(lo, param):
    lam0, T, d0, Y, P, drop = param
    l = F(lo, U)
    assert 0 <= lam0 <= 700 and 1 <= T <= 70 and 100 < d0 <= 300
    assert 64 <= Y <= 1024 and 11 <= P <= 300 and 0 <= drop <= 500
    reserve = F(4, 3 * (min(P, 19 * Y // 20) + 1))
    x0 = F(19 * Y, 10)
    lam = F(lam0, 1000)
    d = F(d0, 100)
    gamma = d / (lam + penalty(x0, l, reserve))
    assert T * Q >= gamma * lg(Y)[1]
    assert F(732, 1000) * (1 + F(lg(40, 19)[1], Q) * gamma / T) <= 1
    return lam, d, reserve, x0, gamma


def short(j0, j1, lo, param, tilts):
    """Integral and charge for the spatially varying prime factors."""
    _, T, _, Y, P, drop = param
    _, d, reserve, x0, gamma = parameters_checked(lo, param)
    l = F(lo, U)
    ps = [p for p in PRIMES if p <= P]
    assert len(ps) == len(tilts)
    events = {F(2): []}
    if l:
        threshold = (F(18, 10) * l + F(8, 10)) / (F(3, 10) * l)
        for i in range(90):
            events[threshold * F(11, 10) ** i] = []
    terms = []
    residual = 0
    b0 = T * Q - up(gamma.numerator * lg(Y)[1], gamma.denominator)
    b1 = T * Q - gamma.numerator * lg(Y)[0] // gamma.denominator
    for i, (p, t) in enumerate(zip(ps, tilts)):
        assert 0 <= t <= 15000
        theta = t * Q // 1000
        et = exp_bounds(theta)[1]
        a = pcap(p, F(j0, U), F(j1, U))
        assert 0 < a and gamma * a < 1
        lp, up_p = lg(p)
        g0 = gamma.numerator * lp // gamma.denominator
        g1 = up(gamma.numerator * up_p, gamma.denominator)
        u0 = max(max(T * Q, g0 + b0) - T * drop * (Q // 1000), T * Q // 2, g0 + b0 // 2)
        u1 = max(
            max(T * Q, g1 + b1) - T * drop * (Q // 1000), T * Q // 2, g1 + up(b1, 2)
        )
        assert u0 >= T * Q // 2
        R = max(F(0), u1 * a * a - theta * a)
        residual += up(R.numerator, R.denominator)
        total = prev = 0
        ratio = eval_exp(a, g0, g1)[1]
        assert ratio < p * Q
        power = 1
        for j in range(1, 15):
            power *= p
            hl = max(u0, j * g0 + b0 // 2)
            hh = max(u1, j * g1 + up(b1, 2))
            base_lo, base_hi = eval_exp(a, max(0, hl - u1), max(0, hh - u0))
            high = max(T * Q, j * g1 + b1)
            mid = max(
                hh,
                up(
                    732
                    * max(
                        T * Q,
                        j * g1
                        + b1
                        + up(gamma.numerator * lg(40, 19)[1], gamma.denominator),
                    ),
                    1000,
                ),
            )
            # Clamp using the proved full-price bound.
            mid = min(high, mid)
            top = eval_exp(a, 0, max(0, high - u0))[1]
            middle = eval_exp(a, 0, max(0, mid - u0))[1]
            assert top >= middle >= base_hi >= prev
            total += up(base_hi - prev, power)
            events.setdefault(F(19 * power, 10), [])
            events.setdefault(F(4 * power), [])
            if top > middle:
                diff = up(top - middle, power)
                events[F(19 * power, 10)].append((i, diff))
                total += diff
            if middle > base_hi:
                diff = up(middle - base_hi, power)
                events[F(4 * power)].append((i, diff))
                total += diff
            prev = base_lo
        assert power >= Y
        total += up(top * ratio, power * (p * Q - ratio)) - prev // (power * p)
        terms.append([p, et, total])
    # Values on consecutive intervals, then Abel summation.
    left = F(0)
    last = None
    volume = 0
    for x in sorted(events) + [None]:
        k = round_lo(T * penalty(left, l, reserve))
        factor = up(Q * Q, exp_bounds(k)[0])
        for p, et, data in terms:
            assert data >= 0
            factor = up(factor * ((p - 1) * Q * Q + p * et * data), p * Q * Q)
        if last is not None:
            assert last >= factor
            if last > factor:
                volume += up((last - factor) * integral(left, x0, d), Q)
        if x is None:
            volume += up(factor * round_up(x0 * d / (d - 1)), Q)
            break
        for i, diff in events[x]:
            terms[i][2] -= diff
        left = x
        last = factor
    assert volume > 0
    return volume, residual


def profile(p, T, gamma, Y, a):
    assert a > 0 and gamma * a < 1, (p, a, gamma)
    e = 1
    while p ** (e + 1) <= Y:
        e += 1
    power = exp_bounds(round_up(gamma * a * F(lg(p)[1], Q)))[1]
    assert power < p * Q
    bp = Q + up((power - Q) * Q, p ** (e - 1) * (p * Q - power))
    g = T * Q + round_up(gamma * F(max(0, lg(p, Y)[1]), Q))
    hs = [lg((p - 1) * Q**2 + bp * e0, p * Q**2)[1] for e0 in EXPS]
    slopes = [STEP * (b - a) for a, b in itertools.pairwise(hs)]
    assert (
        hs[0] >= 0
        and 0 <= slopes[0]
        and all(i <= j for i, j in itertools.pairwise(slopes))
    )
    return round_up(a), g, hs, slopes


def local_value(data, s):
    # q ranges from 0 to the cap. For fixed s the minimum of the lines
    # has its kinks at s*slopes. Add a convex quadratic on each piece.
    cap, g, hs, slopes = data
    cube = Q**3
    best = s * hs[0] * cube
    i = 0
    for slope in slopes:
        q = s * slope
        if q >= cap * Q:
            break
        if q > 0:
            v = g * q * q + (s * hs[i] - i * (Q // STEP) * s * slope // Q) * cube
            best = max(v, best)
        i += 1
    q = cap * Q
    best = max(best, g * q * q + (s * hs[i] - i * (Q // STEP) * cap) * cube)
    return up(best, Q**4)


@lru_cache(16)
def menus(j0, j1, lo, param):
    _, T, _, Y, P, _ = param
    _, _, _, _, gamma = parameters_checked(lo, param)
    a, b = F(j0, U), F(j1, U)
    assert 0 <= a < b <= D
    tail(T, gamma, Y, pcap(P0, a, b))
    return [(p, profile(p, T, gamma, Y, pcap(p, a, b))) for p in PRIMES if p > P]


def verify(j0, j1, lo, hi, param, tilts, step=5000):
    param = tuple(param)
    lam0, T, _, _, _, _ = param
    lam = F(lam0, 1000)
    bounds = geometry(j0, j1, lo, hi, lam)
    if bounds is None:
        return (U, -U, 2 * U)
    low, m = bounds
    low = low.numerator * U // low.denominator
    assert low > 0
    smin = (1000 * lam0 + isqrt((1000 * lam0) ** 2 + 4 * low * U)) // 2
    smax = up(m.numerator * U, m.denominator)
    assert smin > 0 and smax <= U
    if smin > smax:
        return low, -U, low + U
    Z, extra = short(j0, j1, lo, param, tilts)
    all_tables = menus(j0, j1, lo, param)
    early = [tb for p, tb in all_tables if p <= 401]
    late = sum(local_value(tb, smax * Q // U) for p, tb in all_tables if p > 401)
    init = late + round_up(TAIL) + extra
    best = -200 * Q
    lamT = round_lo(T * lam)
    for start in range(smin, smax + 1, step):
        end = min(start + step, smax)
        a, b = start * Q // U, end * Q // U
        # Tangent to s*log(Z/s)-T*lambda*s at a.
        g = lg(Z, a)[1] - lamT
        value = up(a * g + max(0, (b - a) * (g - Q)), Q)
        total = value + sum(local_value(t, b) for t in early)
        best = max(best, total + init)
    upper = up(best * U, T * Q)
    return low, upper, low - upper


def weighted_slopes():
    from data import AUX as AF
    from data import MAIN as MF

    delta = F(1, 10**14)
    eps = F(1, 10**7)

    def slope(f):
        return F((len(f) - 1) * max(y - x for x, y in itertools.pairwise(f)), 2 * U)

    assert F(18, 5) ** 2 >= 2 * MU + 9 * MU**2
    assert set(JOINT) == {(2, 0), (2, 1), (3, 0), (3, 1), (5, 1), (7, 1)}
    assert set(LARGE) == {p for p in PRIMES if 11 <= p <= 47}
    assert max(slope(MF), slope(AF)) < 1
    for (p, t), (w, b, e, k, *_) in JOINT.items():
        assert len(w) == len(b) == len(e) == 19
        assert t in (0, 1) and 0 < k <= 4 * U
        assert max(p * b[-1], F(p * e[-1], p - 1)) <= 5 * U
        assert (1 + t) * max(slope(w), p * slope(b), F(p, p - 1) * slope(e)) < 9
    for f, *_ in LARGE.values():
        assert len(f) == 19 and slope(f) < 9
    assert 9 * F(18, 5) * eps + 30 * delta < E
    assert 2 * MU * delta < (F(1, U) - 2 * delta) ** 2
    assert F(273, 1000) <= F(732, 1000) * KAPPA
    assert F(2, 5) * KAPPA <= F(15, 100)
    assert F(59, 100) / (2 - F(4, 12)) <= F(4, 10)
    assert MU * F(2, 5) * KAPPA < 1


def read_boxes():
    from pathlib import Path

    data = []
    for line in Path(__file__).with_name("boxes.txt").read_text().splitlines():
        values = tuple(map(int, line.split()))
        j0, j1, lo, hi = values[:4]
        assert 0 <= j0 < j1 <= 55000 and 0 <= lo < hi <= 460000
        assert len(values) >= 10
        data.append((j0, j1, lo, hi, values[4:10], values[10:]))
    # On each elementary J interval the active ell intervals must abut exactly.
    cuts = sorted({0, 55000} | {x for row in data for x in row[:2]})
    for a, b in itertools.pairwise(cuts):
        intervals = sorted((l, r) for j, k, l, r, *_ in data if j <= a < b <= k)
        last = 0
        for l, r in intervals:
            assert l == last
            last = r
        assert last == 460000
    assert len(data) == 472
    return data


def work(row):
    result = verify(*row)
    assert result[2] > 0, (row, result)
    return result


def prepare():
    weighted_slopes()
    prelim()
    return read_boxes()


def report(boxes, results):
    assert len(results) == len(boxes)
    print(
        f"Slopes, preliminary comparisons and full coverage by {len(boxes)} rectangles passed.",
        flush=True,
    )
    used = [(r[2], row[:4]) for row, r in zip(boxes, results) if r[1] != -U]
    print(
        "J0 J1 ell0 ell1 b0 upper margin (all in millionths, dash for excluded geometry)"
    )
    for row, r in zip(boxes, results):
        if r[1] != -U:
            print(*row[:4], *r)
        else:
            print(*row[:4], "-")
    assert len(used) == 463
    print("Geometrically excluded:", len(boxes) - len(used))
    print("Euler product comparisons:", len(used))
    print("Smallest certified margin and rectangle:", *min(used))
    print("All scalar checks passed.")


def main(workers):
    from concurrent.futures import ProcessPoolExecutor

    assert workers >= 1
    boxes = prepare()
    with ProcessPoolExecutor(max_workers=workers) as jobs:
        results = list(jobs.map(work, boxes, chunksize=2))
    report(boxes, results)


if __name__ == "__main__":
    import sys

    main(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
