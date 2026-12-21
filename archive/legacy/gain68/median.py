"""Upper bounds for Euler factors using a weighted median of the prime costs."""

from core import Q, exp_bounds, up
from spectrum import K, S


class Median:
    def __init__(self, p, t, early, beta):
        self.p = p
        self.t = t
        self.early = early
        self.beta = beta
        assert beta > 0
        self.items = {}
        self.tail = 0
        self.cached = None

    def shift(self, change, sign):
        j, f, m = change
        if sign > 0:
            assert j not in self.items
            self.items[j] = (f, m)
        else:
            assert self.items.pop(j) == (f, m)
        self.cached = None

    def envelope(self):
        """Maximum over centers. Between knots the sum is convex."""
        if self.cached is not None:
            return self.cached
        items = sorted(self.items.values())
        w, v = self.beta.numerator, self.beta.denominator
        n = len(items)
        left = [0] * n
        d = [Q] * n
        for i, (cost, mass) in enumerate(items):
            if i:
                d[i] = exp_bounds(up(w * (items[i - 1][0] - cost), v))[1]
            left[i] = mass + up(left[i - 1] * d[i], Q)
        best = right = 0
        for i in range(n - 1, -1, -1):
            best = max(best, left[i] + right)
            right = up(d[i] * (right + items[i][1]), Q)
        self.cached = max(best, self.outer)
        return self.cached

    def factors(self, h):
        main = Q * Q + exp_bounds(h)[1] * self.envelope()
        return [up(S * (self.p - 1) * main, self.p * Q * Q)] * (K + 1)

    def final_geometric_part(self, j, high, m, g1):
        # The terminal and later costs are rounded up to high + k*g1.
        b = self.beta
        discount = exp_bounds(up(-b.numerator * g1, b.denominator))[1]
        assert discount < Q
        self.shift((j, high, up(m * Q, Q - discount)), 1)
        self.outer = up(m * (Q + discount), Q - discount)
