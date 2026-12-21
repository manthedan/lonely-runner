"""Exact half-plane and coefficient checks for the lower successor rules."""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, pairwise, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


@dataclass(frozen=True)
class Form:
    c: F
    s: F = F(0)
    x: F = F(0)

    def __add__(self, y):
        if not isinstance(y, Form):
            y = Form(F(y))
        return Form(self.c + y.c, self.s + y.s, self.x + y.x)

    __radd__ = __add__

    def __mul__(self, r):
        return Form(self.c * r, self.s * r, self.x * r)

    __rmul__ = __mul__

    def __truediv__(self, r):
        return self * F(1, r)

    def __neg__(self):
        return self * (-1)

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return y + (-self)

    def __call__(self, u, v=0):
        return self.c + self.s * u + self.x * v


def cell(*constraints):
    points = set()
    for a, b in combinations(constraints, 2):
        det = F(a.s * b.x - a.x * b.s)
        if not det:
            continue
        u = (a.x * b.c - a.c * b.x) / det
        v = (b.s * a.c - a.s * b.c) / det
        if all(f(u, v) >= 0 for f in constraints):
            points.add((u, v))
    assert len(points) >= 3
    assert all(any(f(u, v) > 0 for u, v in points) for f in constraints)
    return points


checks = 0


def require(points, *forms):
    global checks
    for f in forms:
        values = [f(u, v) for u, v in points]
        assert min(values) >= 0 and max(values) > 0, (points, f, values)
        checks += 1


s = Form(F(), F(1))
x = Form(F(), F(), F(1))
Q = 2 - s
c = F(1, 3)
C = 2 + c
domain = (s, c - s, x - c, c + s - x)
I = cell(*domain, x - (2 - 3 * s) / 5, F(5, 12) - s / 2 - x)
K = cell(*domain, x - F(5, 12) + s / 4, (1 - s) / 2 - x)
J = cell(*domain, x - 1 + 2 * s)
extra = (x - F(5, 12) + s / 4, x - (1 - s) / 2, F(1, 2) - x, 1 - 2 * s - x)
L = cell(*domain, *extra, Q / 4 - x)
U = cell(*domain, *extra, x - Q / 4)
short = cell(*domain, F(5, 12) - s / 4 - x)

# Vertical test for the first mixed row. R0=(1+x)/(Q+x), S0=3R0-1.
for r in [I, K, L, U, short]:
    require(
        r,
        Q - 3 * x,
        2 * (1 + x) - (Q + x),
        2 * (Q + x) - 3 * (1 + x),
        Q - x - 1,
        2 * Q - 2 * x - C,
    )
    if r in (I, K, short):
        require(r, 2 * Q - 3 * x - C)
    else:
        require(r, 5 * (1 + x) - 3 * (Q + x))
    require(r, 2 * x - c - s, Q - 2 * x - c - s)
for r in (I, K, L, U):
    require(r, 4 * (1 - x) - C + x)
for r in (I, K, short):
    require(r, Q / 2 - 2 * x, 2 * x - 2 * c)
require(short, F(2, 5) - x, 3 - 2 * x - 2 - F(1, 5))

# J, the changed high extra. When 2(Q-x)<C, deduce Q-2x<c+s.
require(J, 2 * Q - x - C, 3 - 2 * Q + x, Q - x - 1, Q - 2 * x - 1 + 2 * s)
assert c + s - Q + 2 * x == C - 2 * (Q - x)

# X=2x, Y=Q-3x. Enumerate all possible positive horizontal combinations.
X, Y = 2 * x, Q - 3 * x
for r in (I, K, L):
    require(r, X + Y - 1, X, Y, Q / 2 - 2 * x, Q / 2 - Y, 3 * x - 1)
    if r in (I, K):
        require(r, 4 - 2 * X - 3 * Y, Y - c - s, 1 - s - 2 * x, 1 - s - Y)
    else:
        require(r, 5 - 4 * Y - 3 * X, Y - c)
    require(r, 2 * X + 2 * Y - C)
    if r is I:
        require(r, X + 2 * Y - C)
    if r is K:
        require(r, X + 3 * Y - C, X + 2 * Y - 2, C - s - X - 2 * Y)
    if r is L:
        e = 2 - X - 2 * Y
        require(r, e, s - e, 6 * s - F(2, 3) - e, 2 - 6 * s - e)
    for a, b in product(range(5), repeat=2):
        if (a, b) == (0, 0) or (a, b) in {(1, 0), (0, 1), (1, 1)}:
            continue
        if not a or not b or (a >= 2 and b == 1):
            continue
        if (a, b) == (1, 2) and r in (K, L):
            continue
        if a == 1 and b >= 3 and r is L:
            continue
        require(r, a * X + b * Y - C)
require(
    U,
    2 * x - Q / 2,
    1 - 2 * x,
    2 * x - F(7, 9),
    4 * x - Q,
    2 - 4 * x,
    2 - F(2, 3) + 4 * s - 4 * x,
    4 - 8 * s - 4 * x,
)

# Odd replacement and its exceptional collision.
u = x
w, h = (Q - u) / 2, (Q + u) / 2
small = cell(s, c - s, u, s - u)
require(small, w - 1 + s, 1 - h, h - F(7, 9), w - 2 * c, 3 * w - Q - 1 + 2 * s)
first = cell(s, F(2, 9) - s, u, s - u)
require(first, w - F(7, 9))
collide = cell(*[s, c - s, u, s - u, F(7, 9) - w, c + s - Q + 3 * w / 2])
require(collide, s - F(1, 4), u - F(4, 9) + s, 5 * s / 3 - F(2, 9) - u)
print("Strict affine inequalities", checks)

# Verify all max/min formulas, including disjointness and the residual
# decomposition, by taking every crossing of interval endpoints.
endpoints = [
    Form(c),
    c + s,
    (2 - 3 * s) / 5,
    F(5, 12) - s / 2,
    F(5, 12) - s / 4,
    (1 - s) / 2,
    1 - 2 * s,
    Form(F(1, 2)),
    F(1, 2) - s,
    c - s,
    1 - 3 * s,
]
breaks = {F(0), c}
for a, b in combinations(endpoints, 2):
    if a.s != b.s:
        u = (b.c - a.c) / (a.s - b.s)
        if 0 < u < c:
            breaks.add(u)
bounds = sorted(breaks)
sample = sorted(breaks | {(u + v) / 2 for u, v in pairwise(bounds)})
max_a = max_l = F(0)
for t in sample:
    b = c + t
    L0 = F(5, 12) - t / 4
    segs = [
        (max(c, (2 - 3 * t) / 5), min(b, F(5, 12) - t / 2)),
        (max(c, 1 - 2 * t), b),
        (max(c, L0), min(b, (1 - t) / 2)),
        (max(c, L0), min(b, F(1, 2), 1 - 2 * t)),
    ]
    i, j, k, t0 = [max(0, v - u) for u, v in segs]
    assert i == max(0, min(8 * t / 5 - F(1, 15), F(1, 60) + t / 10, F(1, 12) - t / 2))
    assert j == max(0, 3 * t - F(2, 3))
    assert k == max(0, min(5 * t / 4 - F(1, 12), F(1, 12) - t / 4))
    assert t0 == max(
        0, min(5 * t / 4 - F(1, 12), F(1, 12) + t / 4, F(7, 12) - 7 * t / 4)
    )
    a = min(t, F(1, 12) - t / 4) - i
    l = max(0, min(t - F(1, 6), F(1, 2) - 2 * t))
    assert t - i - j - t0 == a + l
    max_a = max(a, max_a)
    max_l = max(l, max_l)
    points = sorted({u(t) for u in endpoints})
    for u, v in pairwise(points):
        y = (u + v) / 2
        if not c < y < b:
            continue
        I0, J0, K0, T0 = (p < y < q for p, q in segs)
        assert int(I0) + int(J0) + int(T0) <= 1 and (not K0 or T0)
        assert (not (I0 or J0 or T0)) == (
            (y < L0 and not I0) or F(1, 2) < y < min(b, 1 - 2 * t)
        )
assert max_a == F(13, 300) and max_l == F(1, 18)
print("Affine subdivision", len(bounds), "breakpoints; maxima", max_a, max_l)
