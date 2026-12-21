"""Verify the large-argument bounds and supply every finite test to profiles.cpp."""

import itertools
import subprocess
import sys
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

from data import AUX, JOINT, LARGE, MAIN, U
from extra import EXTRA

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


def blocks(tail=True):
    # A box consists of X,Y,X0,Y0 as in profiles.cpp.
    box = (14, 30, 4, 14)
    main_caps = [1000400, 1000400, 1475000, 627000, 570000, 400000, 742000]
    if tail:
        a = Row([(MAIN, 1)])
        assert a.m <= Q(3, 5)
        assert min(Q(v * 8, U * i) for i, v in enumerate(MAIN) if i) >= Q(2, 5)
        assert MAIN[4] >= 410000
        check(a, a, Q(1254, 1000), box)
        # Further high-speed estimates.
        assert a.trap == Q(87148, 100000)
        assert a.slow == Q(248592, 100000)
        assert a.m < Q(588, 1000)
        for i, (forward, reverse) in enumerate(zip(a.first, a.second)):
            bound = (forward + reverse) / 2
            for cutoff, limit in [(154, 528), (128, 525), (57, 514), (49, 512)]:
                if i < cutoff:
                    assert bound < Q(limit, 1000)
            assert bound < Q(561, 1000)
            if i < 128:
                assert bound < Q(525, 1000)
            if i < 256:
                assert bound < Q(539, 1000)
        assert Q(561, 1000) + a.trap / 100 < Q(57, 100)
        assert Q(525, 1000) + a.trap * Q(3, 64) < Q(57, 100)
        assert Q(539, 1000) + a.trap / 64 < Q(57, 100)
        assert Q(561, 1000) + a.trap / 128 < Q(57, 100)
        assert 1 + (Q(5, 2) * a.m + 1 + a.slow) / 40 < Q(114, 100)
        assert a.m + Q(1, min(box[0], box[3])) < 1
        assert 1 + a.slow / min(box[0], box[3]) <= Q(1475, 1000)
        assert (1 + a.m * Q(4, 3)) / min(box[0], box[3]) <= Q(40, 100)
    yield [3, 2, len(MAIN) - 1, *box, 0, *main_caps, *MAIN]
    yield [
        5,
        2,
        len(MAIN) - 1,
        2,
        2,
        2,
        2,
        0,
        987400,
        972400,
        959400,
        950400,
        520000,
        0,
        0,
        *MAIN,
    ]
    box = (14, 18, 14, 18)
    if tail:
        a = Row([(AUX, 1)])
        assert a.m < Q(636, 1000)
        b = Row([(AUX, 1)], plus=True)
        assert min(Q(v * 4, U * i) for i, v in enumerate(AUX) if i) >= Q(2, 5)
        check(a, b, Q(2002, 1000), box)
        assert a.m + Q(1, min(box[0], box[3])) < 1
        assert 1 + b.slow / min(box[0], box[3]) <= Q(138, 100)
        assert (1 + a.m * Q(4, 3)) / min(box[0], box[3]) <= Q(58, 100)
    yield [
        4,
        2,
        len(AUX) - 1,
        *box,
        0,
        1001000,
        1001000,
        1380000,
        0,
        0,
        580000,
        0,
        *AUX,
    ]
    triples = []
    for (p, t), v in JOINT.items():
        box = {
            2: (12, 36, 6, 12),
            3: (14, 68, 8, 20),
            5: (20, 88, 12, 30),
            7: (22, 102, 14, 32),
        }[p]
        triples.append((p, t, box, *v))
    triples.extend((p, 1, box, *v) for p, box, *v in EXTRA)
    for p, t, box, W, B, E, k, c, d, m, l in triples:
        n = len(W) - 1
        assert len(B) == len(E) == n + 1
        if tail:
            w = Row([(W, 1)], 1 + t)
            a = Row([(B, 1), (E, 1)], 1 + t)
            z = Row([(B, p), (E, -p)], 1 + t)
            check(w, w, Q(2 * c, U), box)
            check(w, w, Q(2 * d, U), box, p, Q(2 * k, U))
            check(w, z, Q(m, U), box)
            check(z, w, Q(m, U), box)
            for i, j in [(a, a), (a, z), (z, a)]:
                check(i, j, Q(2 * l, U), box)
        yield [t, p, n, *box, k, c, d, m, m, l, l, l, *W, *B, *E]
    for p, (f, k, c, d) in LARGE.items():
        box = (14, 16, 14, 16)
        if tail:
            w = Row([(f, 1)])
            z = Row([(f, 1)], plus=True)
            check(w, z, Q(2 * c, U), box)
            check(w, z, Q(2 * d, U), box, p, Q(2 * k, U))
        yield [2, p, len(f) - 1, *box, k, c, d, 0, 0, 0, 0, 0, *f]


if __name__ == "__main__":
    raw = "".join(" ".join(map(str, v)) + "\n" for v in blocks())
    print("All analytic tail comparisons passed.", flush=True)
    subprocess.run([str(Path(sys.argv[1]).resolve())], input=raw, text=True, check=True)
