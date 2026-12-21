"""Verify the large-argument bounds and supply every finite test to profiles.cpp."""

import itertools
import subprocess
import sys
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

U = 1000000

assert __debug__
R = 512
T = 1024
FINE = 10**8


def ceil(a, b):
    return -(-a // b)


def inv(f, j):
    n = len(f) - 1
    for i, (a, b) in enumerate(itertools.pairwise(f)):
        if b * T >= f[-1] * j and b > a:
            return 2 * (i + Q(f[-1] * j - T * a, T * (b - a))) / n
    raise ArithmeticError


@lru_cache(None)
def integral(f, rr):
    """Upper sums for R(x,y) and R(y,x), indexed by bins of x/y."""
    t = []
    for j in range(1, T + 1):
        v = (inv(f, j) + rr * Q(j, T)) / 2
        t.append(ceil(v.numerator * FINE, v.denominator))
    mass = Q(f[-1], U)
    first = []
    second = []
    for i in range(R):
        first.append(mass * Q(sum(min((i + 1) * v, R * FINE) for v in t), T * R * FINE))
        second.append(
            mass * Q(sum(min(v * R, i * FINE) for v in t), T * i * FINE) if i else mass
        )
    return first, second


class Row:
    def __init__(self, components, rr=1, plus=False):
        self.mass = self.m = self.fast = self.slow = self.trap = Q()
        self.first = [Q()] * R
        self.second = [Q()] * R
        for f, step in components:
            n = len(f) - 1
            assert f[0] == 0 < f[-1] and all(a <= b for a, b in itertools.pairwise(f))
            mass = Q(f[-1], U)
            slopes = [Q((b - a) * n, 2 * U) for a, b in itertools.pairwise(f)]
            V = sum(abs(b - a) for a, b in zip([0] + slopes, slopes + [0]))
            m = mass * (1 + Q(rr, 4)) - sum(
                Q(a + b, 2 * U * n) for a, b in itertools.pairwise(f)
            )
            # step > 0 denotes a full grid with spacing multiplier step.
            # step = -p denotes the normalized grid omitting multiples of p.
            if step > 0:
                h = step
                trap = step**2
            else:
                p = -step
                h = 2
                trap = Q(p * (p + 1), p - 1)
            self.mass += mass
            self.m += m
            self.fast += h * mass
            self.slow += h * V
            self.trap += trap * (V + (0 if plus else mass / rr)) / 4
            if plus:
                self.second = [a + mass for a in self.second]
            else:
                A, B = integral(f, rr)
                self.first = [a + b for a, b in zip(self.first, A)]
                self.second = [a + b for a, b in zip(self.second, B)]


def check(a, b, cap, box, p=2, k=0):
    """R_a(x,y)+R_b(y,x)+k R_p <= cap whenever x <= y outside the box."""
    X, Y, X0, Y0 = box
    small = 2
    # Optimize the cutoff in x over a fixed rational grid.
    avg = max(x + y for x, y in zip(a.first, b.second))
    low = Q(2 * k, p)
    big = Q(k, 4 * (p - 1))
    for i in range(2, 121):
        small = Q(i, 10)
        M = min(X * X, X0 * Y0, small * Y)
        vals = (
            b.mass + (small * a.m + a.fast + b.slow + low) / Y,
            avg + (a.trap + b.trap + big) / M,
        )
        if max(vals) <= cap:
            return
    raise AssertionError(
        ("tail", p, box, cap, avg, [(float(z), float(cap)) for z in vals])
    )


def combined(c0, c1, c2, rev):
    allrows = [
        Row([(f, s) for f, s in c if f[-1]], 1 + (i == 1), i == 2 and rev)
        for i, c in enumerate([c0, c1, c2])
    ]
    a = allrows[0]
    for b in allrows[1:]:
        for key in ("mass", "m", "fast", "slow", "trap"):
            setattr(a, key, getattr(a, key) + getattr(b, key))
        for key in ("first", "second"):
            setattr(a, key, [x + y for x, y in zip(getattr(a, key), getattr(b, key))])
    return a


def tests(p, Z):
    (
        W,
        B,
        E,
        W1,
        B1,
        E1,
        W2,
        B2,
        E2,
        density,
        k,
        u,
        _d,
        m,
        l,
        rem,
        _cutoff,
        _level,
        _order,
    ) = Z

    def rows(rev):
        w = combined([(W, 1)], [(W1, 1)], [(W2, 1)], rev)
        a = combined([(B, 1), (E, 1)], [(B1, 1), (E1, 1)], [(B2, 1), (E2, 1)], rev)
        z = combined([(B, p), (E, -p)], [(B1, p), (E1, -p)], [(B2, p), (E2, -p)], rev)
        return w, a, z

    w, a, z = rows(False)
    wr, ar, zr = rows(True)
    return [
        (w, wr, 2 * u, 0),
        (w, wr, 2 * rem, 2 * (k + density[0])),
        (w, zr, m, 0),
        (z, wr, m, 0),
        (a, ar, 2 * l, 0),
        (a, zr, 2 * l, 0),
        (z, ar, 2 * l, 0),
    ]


def block(p, box, Z):
    (
        W,
        B,
        E,
        W1,
        B1,
        E1,
        W2,
        B2,
        E2,
        density,
        k,
        u,
        d,
        m,
        l,
        rem,
        cutoff,
        _level,
        _order,
    ) = Z
    n = len(W) - 1
    assert box[1] >= 2 and 1 <= cutoff <= len(density)
    assert 0 <= rem <= d
    assert W[-1] + W1[-1] + W2[-1] == U
    assert all(len(f) == n + 1 for f in Z[:9])
    for i, (w, b, e) in enumerate([(W, B, E), (W1, B1, E1), (W2, B2, E2)]):
        r = 1 + (i == 1)
        for f, h in [(w, 1), (b, p), (e, Q(p, p - 1))]:
            assert max((y - x) * n * r * h for x, y in itertools.pairwise(f)) <= 62 * U
    for a, b, c, t in tests(p, Z):
        check(a, b, Q(c, U), box, p, Q(t, U))
    return [
        0,
        p,
        n,
        *box,
        k,
        len(density),
        *density,
        u,
        d,
        m,
        m,
        l,
        l,
        l,
        rem,
        cutoff,
        *W,
        *B,
        *E,
        *W1,
        *B1,
        *E1,
        *W2,
        *B2,
        *E2,
    ]


if __name__ == "__main__":
    from data import SHIFTS

    raw = "".join(" ".join(map(str, block(p, box, Z))) + "\n" for p, box, *Z in SHIFTS)
    print("All weighted shift analytic tail and slope checks passed.", flush=True)
    subprocess.run([str(Path(sys.argv[1]).resolve())], input=raw, text=True, check=True)
