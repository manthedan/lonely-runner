#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Second implementation of the scalar comparison, using Arb real balls.

Reads only the public parameter data and the transcript. No part of the
primary verifier imports this file. The analytic, profile and lattice
inequalities are inputs to this check. See README.md for its precise scope.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as R
from functools import cache
from itertools import combinations, pairwise
from math import isqrt
from pathlib import Path
from runpy import run_path

from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")

ctx.prec = 160
ROOT = Path(__file__).resolve().parents[1] / "gain55"
DATA = run_path(str(ROOT / "data.py"))
UNIT = 10**6
D = R("0.055")
MU = 1 + D
B = R("0.063")
EPS = R("0.000005")
K = R("0.3734")
P = R("1.0004")
ONE = arb(1)
ZERO = arb(0)
CUT = 2048
PRIMES = tuple(i for i in range(2, CUT) if all(i % k for k in range(2, isqrt(i) + 1)))
assert DATA["U"] == UNIT and set(DATA["LARGE"]) == {p for p in PRIMES if 11 <= p < 53}
assert {p for p, _ in DATA["JOINT"]} == {2, 3, 5, 7}


def ball(x):
    """Embed a Python integer or Fraction without passing through a float."""
    return arb(x.numerator) / x.denominator


def millionths(x):
    return R(x, UNIT)


def first_witness(maximum, accepts):
    """Bisection proposes an integer. Only the final rational tests matter."""
    lo, hi = 0, int(maximum * UNIT)
    if not accepts(millionths(hi)):
        return None
    while hi > lo + 1:
        mid = (hi + lo) // 2
        if accepts(millionths(mid)):
            hi = mid
        else:
            lo = mid
    assert 0 < hi and accepts(millionths(hi))
    return millionths(hi)


@cache
def small_cap(p, j0):
    """Check the eight vertices in (17) directly in (q-C',C') coordinates."""
    qmax = D + B + R(1, p)
    points = (0, D - j0, D, 2 * D - j0)
    options = []
    for (prime, right), row in DATA["JOINT"].items():
        if prime != p:
            continue
        W, F, E, *constants = row
        beta, eps = millionths(F[-1]), millionths(E[-1])
        k, u, d, m, l = map(millionths, constants)
        H = max(0, beta * p - 1, eps * p / (p - 1) - 1)
        assert W[-1] == UNIT and right in (0, 1) and 0 < k <= 4 and H <= 4
        assert k + d + l > m

        def test(cap, *, H=H, right=right, d=d, m=m, l=l, u=u, k=k, beta=beta, eps=eps):
            for c in points:
                cost = D + H * min(c, D) if right else 2 * D - j0 + H * c
                for q in (qmax, cap + c):
                    a = MU - q
                    debit = d * a**2 + m * a * q + l * q**2
                    debit += B**2 * (max(0, u - d) + k / (p - 1)) + cost + EPS
                    shift = a - D - a**2 + max(0, c + j0 - D)
                    if a + (beta + eps) * q + k * shift <= debit:
                        return False
            return True

        cap = first_witness(qmax - points[-1], test)
        if cap is not None:
            options.append(cap)
    assert options
    return min(options)


@cache
def q_bound(p):
    if p >= 53:
        for t in (R("0.0586"), B):
            assert t - R(53, 52) * t**2 > D + R(1, UNIT)
        assert R(1, 4) - 2 * D > 2 * MU / 52
        return R("0.1136") + R(1, p)
    f, k, u, d = DATA["LARGE"][p]
    assert f[-1] == UNIT and k > 0 and k + d > u
    k, u, d = map(millionths, (k, u, d))
    assert R(1, 4) > 2 * D + 2 * MU * max(0, d - u) / k

    def test(q):
        a = MU - q
        allowance = u * (MU**2 - a**2) + d * a**2 - 1 + EPS
        allowance += (max(0, u - d) + k / (p - 1)) * B**2
        return k * (q - (q - D) ** 2 - 2 * D - R(1, UNIT)) > allowance

    qmax = D + B + R(1, p)
    result = first_witness(qmax, test)
    assert test(qmax) and result is not None and result < qmax
    return result


def alpha(p, j0, j1):
    if p < 11:
        return small_cap(p, j0)
    q = q_bound(p)
    return min(q - D + j1, q * (1 + R(p, 4 * (p - 1))) - 2 * (D - j1))


def quadratic_minimum(f, left, right):
    """Recover the three quadratic Bernstein coefficients on this interval."""
    a, c = f(left), f(right)
    b = 2 * f((left + right) / 2) - (a + c) / 2
    return (a * c - b**2) / (a - 2 * b + c) if b < min(a, c) else min(a, c)


def geometry(j0, j1, left, right, lam):
    def forced(low):
        return (
            MU
            - low
            - (R("0.056055") * (MU - low) + D + R("0.0075") + EPS) / (R("0.421") * low)
        )

    z = max(0, min(forced(left), forced(right))) if left else 0
    if z > R("0.126"):
        return None
    budget = R("0.110001") - j0 - R("0.874") * z
    assert MU - z - right - budget > lam / 2
    bounds = []
    for price, error in (
        ("0.55", "0.010"),
        ("0.60", "0.0045"),
        ("0.65", "0.0016"),
        ("0.70", "0.0003"),
    ):

        def lower(low, price=R(price), error=R(error)):
            h = MU - z - low
            m = h - budget
            loss = h * (P * MU - 1 + (R("1.475") - P) * z)
            loss += budget + EPS - (P - price) * h * low + error
            return m**2 - lam * m - loss / K

        bounds.append(quadratic_minimum(lower, left, right))
    b0 = int(max(bounds) * UNIT)
    assert b0 > 0
    start = (int(lam * UNIT) + isqrt(int((lam * UNIT) ** 2) + 4 * UNIT * b0)) // 2
    stop = 945000 + int((j1 - left) * UNIT)
    assert 0 < start and 0 < stop <= UNIT
    return (b0, start, stop) if start <= stop else None


def spatial_integral(j0, j1, low, T, Y, threshold, gamma, d, xi, tilts):
    """Sum I(b)-I(a) on each interval, without summation by parts."""
    x0 = R(19, 10) * Y
    ps = [p for p in PRIMES if p <= threshold]
    assert len(ps) == len(tilts)
    v = ball(gamma)
    base = T - v * arb(Y).log()
    assert base > 0 and ball(R("0.732")) * (T + v * ball(R(40, 19)).log()) < T
    changes = {R(2): []}
    if low:
        start = (R("1.8") * low + R("0.80")) / (R("0.30") * low)
        for j in range(90):
            changes[start * R(11, 10) ** j] = []
    factors = {}
    residual = ZERO
    for p, tilt in zip(ps, tilts):
        assert 0 <= tilt <= 15000
        theta = arb(tilt) / 1000
        a = ball(alpha(p, j0, j1))
        assert a > 0 and v * a < 1
        logp = v * arb(p).log()
        A1 = (
            (arb(T).max(base + logp) - T * ball(xi))
            .max(arb(T) / 2)
            .max(logp + base / 2)
        )
        residual += (A1 * a**2 - theta * a).max(0)
        V = 1 - ONE / p
        prev = ZERO
        for j in range(1, 15):
            power = p**j
            full = arb(T).max(base + j * logp)
            distant = A1.max(j * logp + base / 2)
            middle = distant.max(
                ball(R("0.732")) * (T + v * ball(max(1, 4 * power / x0)).log())
            )
            near, mid, far = (
                (a * (price - A1)).exp() for price in (full, middle, distant)
            )
            changes.setdefault(R(19, 10) * power, []).append(
                (p, theta.exp() * (near - mid) / power)
            )
            changes.setdefault(4 * power, []).append(
                (p, theta.exp() * (mid - far) / power)
            )
            V += theta.exp() * (near - prev) / power
            prev = far
        assert power >= Y
        ratio = (a * logp).exp() / p
        assert ratio < 1
        V += theta.exp() * (near * ratio / (1 - ratio) - prev / p) / power
        factors[p] = V

    def I(t):
        if t is not None and t <= x0:
            return ball(t)
        power = ZERO if t is None else ball(x0 / t) ** ball(d - 1)
        return ball(x0 / (d - 1)) * (ball(d) - power)

    area = left = ZERO
    start = R(0)
    for end in sorted(changes) + [None]:
        right = I(end)
        mass = right - left
        # Very distant intervals can coincide at the working precision.
        weight = (-T * ball(penalty(start, low, Y, threshold))).exp()
        for factor in factors.values():
            weight *= factor
        area += weight * mass
        if end is not None:
            for p, drop in changes[end]:
                factors[p] -= drop
            start, left = end, right
    assert area > 0
    return area, residual


def penalty(x, low, Y, threshold):
    if not x:
        return 0
    reserve = R(4, 3 * (min(threshold, 19 * Y // 20) + 1))
    return max(
        0,
        R("0.4") * (low - reserve) if x >= 2 else 0,
        (R("0.30") * low - (R("1.8") * low + R("0.80")) / x) / K,
    )


EXP = tuple((arb(i) / 8).exp() for i in range(57))


def local(p, cap, gamma, Y, T):
    """Evaluate each true crossing of adjacent lines with real-ball arithmetic."""
    assert 0 < gamma * cap < 1
    d = 1
    while p ** (d + 1) <= Y:
        d += 1
    v = arb(p) ** ball(gamma * cap)
    Bp = 1 + (v - 1) / p**d / (1 - v / p)
    G = T + ball(gamma) * ball(max(1, R(p, Y))).log()
    a = ball(cap)
    logs = [((p - 1 + Bp * et) / p).log() for et in EXP]
    # The slopes are increasing by convexity of the log of a sum of exponentials.
    slopes = [8 * (b - a0) for a0, b in pairwise(logs)]
    assert 0 < slopes[0] and all(x < y for x, y in pairwise(slopes))

    def omega(s):
        result = s * logs[0]
        i = 0
        for slope in slopes:
            q = s * slope
            if q > a:
                break
            result = result.max(G * q**2 + s * logs[i] - q * i / 8)
            i += 1
        # Any one of the lines gives an upper bound at the cap.
        return result.max(G * a**2 + s * logs[i] - a * i / 8)

    return omega


def tail(cap, gamma, Y, T):
    """Verify the real inequalities in the tail argument, including (35)."""
    G = T + ball(gamma) * ball(R(CUT, Y)).log()
    a = ball(cap)
    assert 0 < gamma * cap <= R("0.42") and CUT * cap >= 4
    assert G < arb(CUT).log() * 72 / 10
    assert 4 * G / CUT + 1 < ball(R(4000, 1016)).log()
    assert a * G + 1 < (a * CUT * 1000 / 1016).log()
    assert 8 * G / CUT < ball(R("0.22"))
    assert arb(2010) ** ball(R("0.58")) > 82
    assert ball(R("0.22")).exp() < ball(1 + R("1.13") * R("0.22"))
    assert (R("1.016") * R("1.13")) ** 2 * R("7.2") < 10
    assert R(82, 81) < R("1.016") and 1 + R("1.016") / 82 < R("1.016")
    integral = 10 * (arb(2010).log() + 1) / 2010 + ball(R(102, 58 * 82))
    assert integral * 8 / 30 < ball(R("0.0173"))
    return ball(R("0.0173"))


def compare(record):
    index, data, printed = record
    j0, j1, left, right = map(millionths, data[:4])
    L, T, d0, Y, ps, disc = data[4:10]
    lam, d, xi = R(L, 1000), R(d0, 100), R(disc, 1000)
    assert 0 <= lam <= R("0.7")
    bounds = geometry(j0, j1, left, right, lam)
    if bounds is None:
        assert printed == ("-",)
        return None
    lo, start, stop = bounds
    assert 64 <= Y <= 1024 and 11 <= ps <= 300 and 0 <= xi <= R(1, 2)
    assert T > 0 and d > 1
    gamma = d / (lam + penalty(R(19 * Y, 10), left, Y, ps))
    assert gamma > 0
    volume, extra = spatial_integral(j0, j1, left, T, Y, ps, gamma, d, xi, data[10:])
    extra += tail(alpha(CUT, j0, j1), gamma, Y, T)
    local_factors = []
    for p in PRIMES:
        if p <= ps:
            continue
        value = local(p, alpha(p, j0, j1), gamma, Y, T)
        if p <= 401:
            local_factors.append(value)
        else:
            extra += value(ball(millionths(stop)))

    worst = None
    for x in range(start, stop + 1, 5000):
        a, b = ball(millionths(x)), ball(millionths(min(x + 5000, stop)))
        slope = (volume / a).log() - T * ball(lam) - 1
        rhs = a + (a * slope).max(b * slope)
        for cost in local_factors:
            rhs += cost(b)
        worst = rhs if worst is None else worst.max(rhs)
    upper = (worst + extra) / T
    b0, top, margin = map(int, printed)
    assert b0 == lo and b0 - top == margin > 0
    assert upper < ball(millionths(top)), (index, upper, printed)
    return margin, index, str(upper), str(volume)


def rows():
    source = (ROOT / "boxes.txt").read_text(encoding="utf-8").splitlines()
    results = (ROOT / "results.txt").read_text(encoding="utf-8").splitlines()
    start = (
        next(i for i, r in enumerate(results) if r.startswith("J0 J1 ell0 ell1 ")) + 1
    )
    stop = next(
        i for i, r in enumerate(results) if r.startswith("Geometrically excluded:")
    )
    results = [r.split() for r in results[start:stop]]
    assert len(source) == len(results) == 472
    items, total = [], 0
    for i, (line, result) in enumerate(zip(source, results), 1):
        data = tuple(map(int, line.split()))
        a, b, c, d = data[:4]
        assert (a, b, c, d) == tuple(map(int, result[:4]))
        assert 0 <= a < b <= 55000 and 0 <= c < d <= 460000
        total += (b - a) * (d - c)
        items.append((i, data, tuple(result[4:])))
    # Test the total area and all pairs of interiors, independently of the strip sweep.
    assert total == 55000 * 460000
    for (_, u, _), (_, v, _) in combinations(items, 2):
        assert u[0] >= v[1] or v[0] >= u[1] or u[2] >= v[3] or v[2] >= u[3]
    return items


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=int, choices=range(1, 473), metavar="1..472")
    parser.add_argument("--workers", type=int, default=4)
    opts = parser.parse_args()
    items = rows()
    if opts.row:
        result = compare(items[opts.row - 1])
        if result is None:
            print("Row", opts.row, "excluded by geometry")
        else:
            print("Row", opts.row, "has a printed margin of", result[0], "millionths")
            print("Upper comparison before rounding", result[2])
            print("Integral bound", result[3])
        return
    assert opts.workers >= 1
    with ProcessPoolExecutor(max_workers=opts.workers) as pool:
        checked = list(pool.map(compare, items, chunksize=4))
    kept = [v for v in checked if v is not None]
    assert len(kept) == 463
    gap, i, upper, volume = min(kept)
    print("472 rectangles cover the parameter domain with disjoint interiors.")
    print("9 excluded by geometry. All 463 reported upper bounds confirmed.")
    print("Smallest printed margin", gap, "millionths at row", i)
    print("Upper comparison before rounding", upper)
    print("Integral bound", volume)


if __name__ == "__main__":
    main()
