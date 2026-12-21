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


def both(c0, c1):
    a, b = (Row([(f, s) for f, s in c if f[-1]], i) for i, c in enumerate([c0, c1], 1))
    for key in ("mass", "m", "fast", "slow", "trap"):
        setattr(a, key, getattr(a, key) + getattr(b, key))
    for key in ("first", "second"):
        setattr(a, key, [x + y for x, y in zip(getattr(a, key), getattr(b, key))])
    return a


def tests(p, Z):
    W, B, E, W1, B1, E1, k, u, d, m, l = Z
    w = both([(W, 1)], [(W1, 1)])
    a = both([(B, 1), (E, 1)], [(B1, 1), (E1, 1)])
    z = both([(B, p), (E, -p)], [(B1, p), (E1, -p)])
    return [
        (w, w, 2 * u, 0),
        (w, w, 2 * d, 2 * k),
        (w, z, m, 0),
        (z, w, m, 0),
        (a, a, 2 * l, 0),
        (a, z, 2 * l, 0),
        (z, a, 2 * l, 0),
    ]


def block(p, box, Z):
    W, B, E, W1, B1, E1, k, u, d, m, l = Z
    n = len(W) - 1
    assert W[-1] + W1[-1] == U
    assert all(len(f) == n + 1 for f in Z[:6])
    for r, (w, b, e) in enumerate([(W, B, E), (W1, B1, E1)], 1):
        for f, h in [(w, 1), (b, p), (e, Q(p, p - 1))]:
            assert max((y - x) * n * r * h for x, y in itertools.pairwise(f)) <= 18 * U
    for a, b, c, t in tests(p, Z):
        check(a, b, Q(c, U), box, p, Q(t, U))
    return [0, p, n, *box, k, u, d, m, m, l, l, l, *W, *B, *E, *W1, *B1, *E1]


if __name__ == "__main__":
    from data import HYBRID

    raw = "".join(" ".join(map(str, block(p, box, Z))) + "\n" for p, box, *Z in HYBRID)
    print("All hybrid analytic tail and slope checks passed.", flush=True)
    subprocess.run([str(Path(sys.argv[1]).resolve())], input=raw, text=True, check=True)
