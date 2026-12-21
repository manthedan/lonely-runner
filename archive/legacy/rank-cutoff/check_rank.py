"""Rational certificates for the rank and the number of progression shapes."""

import runpy
from fractions import Fraction as Q
from itertools import pairwise, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

script = Path("coupled-mass/check_coupled.py")
aux = runpy.run_path(
    str(
        next(
            p / script
            for p in Path(__file__).resolve().parents
            if (p / script).is_file()
        )
    )
)
poly, bernstein = aux["polynomial"], aux["bernstein"]
edges = (Q(0), Q(4, 25), Q(19, 40), Q(5, 9))
prices = 9, 8, 8
cuts = 9, 9, 9, 8, 9, 9, 8
phases = 0, 0, 0, 1, 2, 2, 2
high = Q(607, 100000)


def demand(j, t):
    a, b, c, d = (
        (4898, 4230, 3426, 2530),
        (3436, 3342, 2830, 1129),
        (1245, 892, 484, 12),
    )[j]
    u = (t - edges[j]) / (edges[j + 1] - edges[j])
    v = 1 - u
    return (a * v**3 + 3 * b * v**2 * u + 3 * c * v * u**2 + d * u**3) / 10000


def quadratic(a, b, c, start):
    """Check a n^2 - b n - c >= 0 for all real n >= start."""
    assert a >= 0 and 2 * a * start >= b
    assert (a * start - b) * start >= c


def tail(row, psi, cap):
    unit = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    factor = 2 * row[-1] * cap
    assert 5 <= cap + 3 <= 18
    for d, e, f in product(range(8), repeat=3):

        def g(x, d=d, e=e, f=f):
            a, b, r = x
            return poly(row, (a, b, b + r, d, e, f), False)

        c = g((0, 0, 0))
        linear = [g(x) - c for x in unit]
        q = [
            [
                g(aux["add"](x, y)) - c - linear[i] - linear[j]
                for j, y in enumerate(unit)
            ]
            for i, x in enumerate(unit)
        ]
        l = [2 * v - q[i][i] for i, v in enumerate(linear)]
        # x >= 18. Keep both capped quadratic terms.
        h = 1, 1, 0
        for i in range(3):
            for j in range(i, 3):
                twice = factor * (2 + h[i] + h[j]) + l[i] + l[j]
                assert twice % 2 == 0
                quadratic(
                    factor * (1 + h[i] * h[j]) - q[i][j],
                    twice // 2,
                    2 * c + 4 * max(map(abs, psi)),
                    18,
                )
        # x < 18. Keep the exact first endpoint. The second has n >= cap + 3.
        for x in range(18):
            if x + d + e == 0:
                continue
            tables = psi[min(x, 5) + 6 * min(d + e, 2)] + psi[5 + 6 * min(d + f, 2)]
            first = x * (x - 1) * min(cap, max(x - 2, 0))
            base = 2 * (c + tables - row[-1] * first) - factor * x * (x - 1)
            for a in range(x + 1):
                b = x - a
                quadratic(
                    factor - q[2][2],
                    factor * (1 - 2 * x) + l[2] + 2 * (q[0][2] * a + q[1][2] * b),
                    base
                    + l[0] * a
                    + l[1] * b
                    + q[0][0] * a * a
                    + 2 * q[0][1] * a * b
                    + q[1][1] * b * b,
                    max(0, cap + 3 - x),
                )


def verify(block, j, cap):
    bounds, a, b, psi = block
    left, right, lo, hi, s1, s2 = bounds
    assert (lo, hi) == edges[j : j + 2]
    assert aux["K"] == 7
    tail(a, psi, cap)
    tail(b, tuple(-x for x in psi), cap)

    def val(row, s, m, t, v):
        u = (t if hi <= s else s) * v
        p = s - u
        return Q(poly(row, (m - p, p, p, t - u, u, u), True), 2)

    pts = list(product(range(3), range(4), range(4), range(4)))
    vals = {}
    for i, k, l, h in pts:
        M = left + (right - left) * i / 2
        t = lo + (hi - lo) * k / 3
        m = M - t
        upper = (2 - t) ** 3 - 6 * (m - 1) * (2 - M)
        gain = (val(a, s1, m, t, Q(l, 3)) + val(b, s2, m, t, Q(h, 3))) / (
            a[-1] + b[-1]
        ) - upper
        vals[i, k, l, h] = (
            gain + 3 * (2 - M) * (1 - t) ** 2 - demand(j, t) * cap / prices[j]
        )
    for axis, n in enumerate((3, 4, 4, 4)):
        for p in pts:
            if p[axis] == 0:
                keys = [p[:axis] + (v,) + p[axis + 1 :] for v in range(n)]
                vals.update(zip(keys, bernstein([vals[k] for k in keys]), strict=True))
    assert min(vals.values()) > 0, min(vals.values())
    return min(vals.values())


def main():
    assert 600000 * Q(3, 4) ** 64 / (1 - Q(26, 2**32)) < high
    for i, (block, j, cap) in enumerate(
        zip(aux["read"](), phases, cuts, strict=True), 1
    ):
        assert cap >= prices[j]
        print(f"Certificate {i}, cap {cap}, minimum surplus {verify(block, j, cap)}")
    assert demand(0, Q(0)) / prices[0] > Q(2, 37)
    for j, price in enumerate(prices):
        left, right = edges[j : j + 2]
        grid = [left + (right - left) * i / 3 for i in range(4)]
        vals = [demand(j, t) for t in grid]
        assert min(bernstein([y - high * (1 - t) ** 2 for y, t in zip(vals, grid)])) > 0
        coeff = bernstein(vals)
        slope = max(abs(x - y) for x, y in pairwise(coeff)) * 3 / (right - left)
        assert slope < 2 < price * (1 - right)
    t = edges[0]
    scale = 10**8
    for n in range(1, 19):
        assert t <= edges[-1]
        candidates = []
        for j, price in enumerate(prices):
            left, right = edges[j : j + 2]
            if t <= right:
                x = max(t, left)
                candidates.append(x + demand(j, x) / (price * (1 - x)))
        t = Q(int(min(candidates) * scale), scale)
        print(f"After {n} steps, lower endpoint {t}")
    assert t > edges[-1]
    print("18 shapes of rank at most 127")


if __name__ == "__main__":
    main()
