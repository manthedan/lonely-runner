"""Upper bounds for the ratio penalty via positive vectors."""

from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from itertools import accumulate

from core import KAPPA, Q, exp_bounds, round_up, up

TARIFFS = (
    (F(3, 10), 48, 13),
    (F(1, 4), 48, 28),
    (F(11, 100), 48, 41),
    (F(19, 200), 128, 50),
)


class MovingAnchor:
    def __init__(self, T):
        self.constant = 0
        self.T = T
        self.cells = []
        self.reach = None

    def cell(self, a, b, value):
        self.constant += value
        self.cells.append((a, b, value))

    def bands(self):
        starts, ends, _ = zip(*self.cells)
        end = ends[:-1]
        assert ends[-1] is None and end == starts[1:]
        n = len(starts)
        rays = []
        for a, b, _ in self.cells:
            inner = []
            for r, x0, _ in TARIFFS:
                l = bisect_right(end, r * a) if a >= x0 else 0
                h = bisect_left(starts, max(x0, b / r)) if b is not None else n
                assert l <= h
                inner.extend((l, h))
            rays.append(tuple(inner))
        self.reach = rays

    def bound(self, s, mix=Q):
        assert 0 <= mix <= Q
        if self.reach is None:
            self.bands()
        delta = []
        previous = Q
        for _, _, amount in TARIFFS:
            u = -F(s * amount * self.T, Q * 1000) / KAPPA
            hi = exp_bounds(round_up(u))[1]
            delta.append(max(0, previous - hi))
            previous = exp_bounds(-round_up(-u))[0]
        a, b, c, d = delta
        v = [Q] * len(self.cells)
        for _ in range(6):
            wgt = [Q - (Q - w) * mix // Q for w in v]
            p = list(
                accumulate((z * w for (_, _, z), w in zip(self.cells, wgt)), initial=0)
            )
            h = p[-1]
            u = [
                h
                - (
                    a * (h + p[i] - p[j])
                    + b * (h + p[k] - p[l])
                    + c * (h + p[m] - p[n])
                    + d * (h + p[o] - p[r])
                )
                // Q
                for i, j, k, l, m, n, o, r in self.reach
            ]
            l = max(up(cost, w) for cost, w in zip(u, v))
            norm = max(u)
            v = [up(cost * Q, norm) for cost in u]
            assert min(v) > 0
        return l
