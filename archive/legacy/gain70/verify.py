"""Exact inequalities for the improved high-speed argument."""

import itertools
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

from core import (
    BASE_DIR,
    EXPS,
    KAPPA,
    P0,
    PRIMES,
    STEP,
    TAIL,
    D,
    Q,
    U,
    exp_bounds,
    geometry,
    lg,
    pcap,
    prelim,
    round_lo,
    round_up,
    tail,
    up,
)
from median import Median
from ratios import MovingAnchor
from spectrum import Aggregate, Local, harmonic

assert __debug__
HH_RAW = (BASE_DIR / "hh_table.txt").read_text().splitlines()
assert HH_RAW[0] == "mixed main upper 229941"
HH = [tuple(map(int, line.split())) for line in HH_RAW[1:]]
assert [r[0] for r in HH] == list(range(32, 384))
# Combine consecutive pairs of position cells in the row bound.
HH_ROW = tuple(max(HH[i][1], HH[i + 1][1]) for i in range(0, len(HH), 2))
HH_XI = (F(1, 2), F(1, 6), F(1, 15), F(4, 105))
MP = F(518, 1000)
assert KAPPA * MP >= F(222, 1000)
assert F(345, 1000) * KAPPA < F(15, 100) and F(74, 100) * KAPPA < F(32, 100)


@lru_cache(200000)
def far(x, l):
    """B against a lower endpoint l for low mass. All arguments positive."""
    best = max(F(0), F(3, 10) * l - (F(9, 5) * l + F(4, 5)) / x)
    for k in (3, 5, 7, 10, 14, 19, 25):
        if x < 4 * k:
            break
        residue = F(4, 3) * (k + 1 - x * (k * (k + 1) // 2 + 1) / (k * (x + 4)))
        v = (F(11, 20) - F(1, 2 * k)) * l - (F(4, 5) * l + residue) / x
        best = max(best, v)
    return best / KAPPA


def parameters(lo, param):
    lam0, T, d0, Y, P, _ = param
    assert 0 <= lam0 <= 700 and 1 <= T <= 70 and 100 < d0 <= 300
    assert 64 <= Y <= 1024 and 41 <= P <= 300
    x0 = F(2 * Y)
    lam = F(lam0, 1000)
    d = F(d0, 100)
    gamma = d / (lam + far(x0, F(lo, U)))
    assert T * Q >= gamma * lg(Y)[1]
    assert MP * (1 + F(lg(2)[1], Q) * gamma / T) <= 1
    assert F(107, 1000) / KAPPA * (1 + F(lg(64)[1], Q) * gamma / T) <= F(1, 2)
    return lam, d, x0, gamma


@lru_cache(200000)
def weight(x, l, x0, P):
    b = far(x, l)
    if x <= x0:
        if 2 <= x < 2 * P - 2:
            b = max(b, F(345, 1000) * l)
        if x >= 4:
            rho = F(4, 3 * (P + 1))
            b = max(b, F(74, 100) * (l - F(3, 2) * rho))
    return b


@lru_cache(100000)
def primitive(t, base, d):
    """Bounds on integral from zero to t of exp(-d log_+(x/base))."""
    if t is None:
        x = base * d / (d - 1)
        return round_lo(x), round_up(x)
    if t <= base:
        return round_lo(t), round_up(t)
    h0, h1 = lg(t.numerator * base.denominator, t.denominator * base.numerator)
    x = exp_bounds(round_lo((d - 1) * F(h0, Q)))[0]
    y = exp_bounds(round_up((d - 1) * F(h1, Q)))[1]
    return round_lo(base * (d - F(Q, x)) / (d - 1)), round_up(
        base * (d - F(Q, y)) / (d - 1)
    )


@lru_cache(1)
def knots():
    return tuple(
        sorted(
            {F(i, 12) for i in range(16, 193)}
            | {F(16) * F(11, 10) ** i for i in range(1, 85)}
        )
    )


def short(j0, j1, lo, hi, param, tilts):
    _, T, _, Y, P, scale = param
    _, d, x0, gamma = parameters(lo, param)
    l = F(lo, U)
    ps = [p for p in PRIMES if p <= P]
    assert 2 * len(ps) == len(tilts)
    data = []
    fixed = 0
    pressure = []
    events = {x: [] for x in knots()}
    events[x0] = []
    events[F(2 * P - 2)] = []
    b0 = T * Q - round_up(gamma * F(lg(Y)[1], Q))
    b1 = T * Q - round_lo(gamma * F(lg(Y)[0], Q))
    assert b0 >= 0
    for i, (p, t) in enumerate(zip(ps, tilts)):
        assert -15000 <= t <= 15000
        theta = t * (Q // 1000)
        tau = F(tilts[i + len(ps)], 1000)
        assert 0 <= tau <= 1
        fixed += round_up(T * tau * tau)
        entry = Local(p, theta, round_up(2 * T * tau))
        assert entry.early == Q * 2 * T * tau
        events.setdefault(F(37 * p, 50), []).append((i, None, None))

        a = pcap(p, F(j0, U), F(j1, U), F(scale, 1000))
        assert 0 < a and gamma * a < 1
        median = p <= 3 and hi <= 160000
        if median:
            entry = Median(p, theta, entry.early, (a - F(hi, U)) / 2)
        g0 = round_lo(gamma * F(lg(p)[0], Q))
        g1 = round_up(gamma * F(lg(p)[1], Q))
        u0 = max(T * Q // 3, g0 + b0 // 2)
        u1 = max(up(T * Q, 3), g1 + up(b1, 2))
        reserve = round_up(gamma * F(lg(64)[1], Q))
        rises = [
            (w, min(T * Q // 2, T * Q - b0 // 2 - round_lo(gamma * F(lg(w, 2)[0], Q))))
            for w in (
                4,
                10,
                16,
                20,
                24,
                28,
                32,
                36,
                40,
                44,
                48,
                54,
                60,
                68,
                76,
                88,
                104,
                128,
                160,
                240,
                400,
                800,
            )
        ]
        R = max(F(0), u1 * a * a - theta * a)
        fixed += up(R.numerator, R.denominator)
        if p <= 7:
            from shifts.lifts import WIDEN

            raw = max(F(0), a / 3 - F(t, 1000 * T))
            charge = min(F(1), raw * a / (a + WIDEN[p]))
            pressure.append((charge, p))
        ratio = exp_bounds(up(a.numerator * g1, a.denominator))[1]
        assert ratio < p * Q
        j = 0
        power = 1
        while power < 2 ** (62 if median else 38):
            j += 1
            power *= p
            high = max(T * Q, j * g1 + b1)
            bottom = max(
                u1,
                j * g1 + up(b1, 2),
                up(249 * max(T * Q, j * g1 + b1 + reserve), 1000),
            )
            middle = max(
                bottom,
                up(
                    518 * max(T * Q, j * g1 + b1 + round_up(gamma * F(lg(2)[1], Q))),
                    1000,
                ),
            )
            middle = min(high, middle)

            def datum(h, a=a, u0=u0, j=j, power=power, median=median):
                ex = up(a.numerator * max(h - u0, 0), a.denominator)
                return (
                    (j, h, up(exp_bounds(ex)[1], power))
                    if median
                    else harmonic(ex, power)
                )

            top, mid = datum(high), datum(middle)
            if median and power >= 2**62:
                entry.final_geometric_part(j, high, top[2], g1)
                break
            entry.shift(top, 1)
            if top != mid:
                events.setdefault(F(2 * power), []).append((i, top, mid))
            prev = mid
            for w, cost in rises:
                val = datum(max(bottom, cost))
                if prev != val:
                    events.setdefault(F(w * power), []).append((i, prev, val))
                    prev = val
                if cost <= bottom:
                    break
        assert power >= Y
        entry.tail = up(top[2 if median else 0] * ratio, p * Q - ratio)
        data.append(entry)
    # Sieve the low speeds and retain the low charge.
    density = F(4, 3)
    pressure.sort(reverse=True)
    pressure.append((F(0), 1))
    for (q, p), (q1, _) in itertools.pairwise(pressure):
        density *= 1 - F(1, p)
        fixed -= round_lo(T * (q - q1) * max(F(0), l - density))
    points = sorted(events)
    volume = Aggregate(len(ps))
    vol = MovingAnchor(T)
    old_r = None
    change = set(range(len(ps)))
    for x, y in itertools.pairwise(points + [None]):
        for i, old, new in events[x]:
            change.add(i)
            if old is not None:
                data[i].shift(old, -1)
                data[i].shift(new, 1)
        r = F(HH_ROW[int(12 * x) - 16], U) if x < 16 else F(0)
        if r != old_r:
            change.update(range(4))
        old_r = r
        for i in change:
            entry = data[i]
            h = entry.t
            if i < 4:
                h += round_up(-T * r * HH_XI[i] / KAPPA)
            if 50 * x < 37 * entry.p:
                h -= entry.early
            volume.change(i, entry.factors(h))
        change.clear()
        b = weight(x, l, x0, P) if x != x0 else far(x, l)
        factor = up(volume.bound() * exp_bounds(round_up(T * (r / KAPPA - b)))[1], Q)
        if y is not None and y <= x0:
            area = round_up(y - x)
        else:
            area = primitive(y, x0, d)[1] - primitive(x, x0, d)[0]
        assert area >= 0
        vol.cell(x, y, up(factor * area, Q))
    assert vol.constant > 0
    return vol, fixed


@lru_cache(None)
def menu_base(p):
    return [(lg((p - 1) * Q + r, p * Q)[1], up(Q * r, (p - 1) * Q + r)) for r in EXPS]


def profile(p, T, gamma, Y, a):
    assert a > 0 and gamma * a < 1
    e = 1
    while p ** (e + 1) <= Y:
        e += 1
    power = exp_bounds(round_up(gamma * a * F(lg(p)[1], Q)))[1]
    assert power < p * Q
    bonus = up((power - Q) * Q, p ** (e - 1) * (p * Q - power))
    g = T * Q + round_up(gamma * F(max(0, lg(p, Y)[1]), Q))
    hs = [x + up(y * bonus, Q) for x, y in menu_base(p)]
    slopes = [STEP * (y - x) for x, y in itertools.pairwise(hs)]
    assert (
        hs[0] >= 0
        and 0 <= slopes[0]
        and all(i <= j for i, j in itertools.pairwise(slopes))
    )
    rays = [
        (g * t * t, (h * STEP - i * t) * (Q**3 // STEP))
        for i, (h, t) in enumerate(zip(hs, slopes))
    ]
    cap = round_up(a)
    return cap, g, hs, slopes, rays


def local_value(data, s):
    from bisect import bisect_left

    cap, g, hs, slopes, rays = data
    index = bisect_left(slopes, up(cap * Q, s))
    best = max((A * s + B for A, B in rays[:index]), default=0)
    best = max(best, hs[0] * Q**3) * s
    endpoint = g * (cap * Q) ** 2 + (s * hs[index] - index * (Q // STEP) * cap) * Q**3
    return up(max(best, endpoint), Q**4)


@lru_cache(16)
def menus(j0, j1, lo, param):
    _, T, _, Y, P, scale = param
    _, _, _, gamma = parameters(lo, param)
    a, b = F(j0, U), F(j1, U)
    assert 0 <= a < b <= D
    tail(T, gamma, Y, pcap(P0, a, b, F(scale, 1000)))
    return [
        (p, profile(p, T, gamma, Y, pcap(p, a, b, F(scale, 1000))))
        for p in PRIMES
        if p > P
    ]


def verify(j0, j1, lo, hi, param, tilts, step=4000):
    param = tuple(param)
    lam0, T, _, _, _, scale = param
    lam = F(lam0, 1000)
    bounds = geometry(j0, j1, lo, hi, lam, F(scale, 1000))
    if bounds is None:
        return (U, -U, 2 * U)
    low, m, H = bounds
    low = low.numerator * U // low.denominator
    assert low > 0
    smin = (1000 * lam0 + isqrt((1000 * lam0) ** 2 + 4 * low * U)) // 2
    smax = up(m.numerator * U, m.denominator)
    assert smin > 0 and smax <= U
    if smin > smax:
        return low, -U, low + U
    anchor, extra = short(j0, j1, lo, hi, param, tilts)
    all_tables = menus(j0, j1, lo, param)
    early = [tb for p, tb in all_tables if p <= 601]
    late = sum(local_value(tb, smax * Q // U) for p, tb in all_tables if p > 601)
    init = late + round_up(TAIL) + extra
    best = -200 * Q
    lamT = round_lo(T * lam)
    from bisect import bisect_right

    if hi <= 160000:
        # Unweighted rows retained in the ratio estimate.
        knots = [smin + (smax - smin) * i // 9 for i in range(10)]
        Zs = []
        for x, y in itertools.pairwise(knots):
            l, r = F(x, U), F(y, U)
            q = max(l, H, 2 * H - r)
            mix = l / max(l, 2 * H - l)
            Zs.append(anchor.bound(round_lo(q), round_lo(mix)))
    else:
        knots = [smin + (smax - smin) * i // 3 for i in range(4)]
        Zs = [anchor.bound(x * Q // U) for x in knots]
    for start in range(smin, smax + 1, step):
        end = min(start + step, smax)
        a, b = start * Q // U, end * Q // U
        if hi <= 160000:
            i = min(8, bisect_right(knots, start) - 1)
            Z = max(Zs[i : min(9, bisect_right(knots, end))])
        else:
            i = min(2, bisect_right(knots, start) - 1)
            v, w = start - knots[i], knots[i + 1] - start
            Z = up(Zs[i] * w + Zs[i + 1] * v, v + w) if v + w else Zs[i]
        # Tangent to s*log(Z/s)-T*lambda*s at a.
        g = lg(Z, a)[1] - lamT
        value = up(a * g + max(0, (b - a) * (g - Q)), Q)
        total = value + sum(local_value(t, b) for t in early)
        best = max(best, total + init)
    upper = up(best * U, T * Q)
    return low, upper, low - upper


def read_boxes():
    from pathlib import Path

    data = []
    for line in Path(__file__).with_name("boxes.txt").read_text().splitlines():
        values = tuple(map(int, line.split()))
        j0, j1, lo, hi = values[:4]
        assert 0 <= j0 < j1 <= 70000 and 0 <= lo < hi <= 490000
        assert len(values) >= 10
        data.append((j0, j1, lo, hi, values[4:10], values[10:]))
    # On each elementary J interval the active ell intervals must abut exactly.
    cuts = sorted({0, 70000} | {x for row in data for x in row[:2]})
    for a, b in itertools.pairwise(cuts):
        intervals = sorted((l, r) for j, k, l, r, *_ in data if j <= a < b <= k)
        last = 0
        for l, r in intervals:
            assert l == last
            last = r
        assert last == 490000
    return data


def work(row):
    result = verify(*row)
    assert result[2] > 0, (row, result)
    return result


def main(workers):
    from concurrent.futures import ProcessPoolExecutor

    assert workers >= 1

    prelim()
    boxes = read_boxes()
    print(
        f"Preliminary comparisons and full coverage by {len(boxes)} rectangles passed.",
        flush=True,
    )
    with ProcessPoolExecutor(max_workers=workers) as jobs:
        results = list(jobs.map(work, boxes, chunksize=2))
    used = [(r[2], row[:4]) for row, r in zip(boxes, results) if r[1] != -U]
    print(
        "J0 J1 ell0 ell1 b0 upper margin (all in millionths, dash for excluded geometry)"
    )
    for row, r in zip(boxes, results):
        if r[1] != -U:
            print(*row[:4], *r)
        else:
            print(*row[:4], "-")
    print("Geometrically excluded:", len(boxes) - len(used))
    print("Euler product comparisons:", len(used))
    print("Smallest certified margin and rectangle:", *min(used))
    print("All scalar checks passed.")


if __name__ == "__main__":
    import sys

    main(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
