"""Exact replay of the global inequalities. Run with assertions enabled."""

from fractions import Fraction as Q
from itertools import pairwise, product
from math import comb, lcm
from pathlib import Path
from sys import argv

if not __debug__:
    raise RuntimeError("Run without -O")

ROOT = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1]
ZERO = (0, 0, 0, 0)


class Poly:
    """Sparse rational polynomials in four variables."""

    def __init__(self, c):
        self.c = c if isinstance(c, dict) else {ZERO: Q(c)}

    def __add__(self, b):
        if not isinstance(b, Poly):
            b = Poly(b)
        c = self.c.copy()
        for k, v in b.c.items():
            c[k] = c.get(k, 0) + v
        return Poly({k: v for k, v in c.items() if v})

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.c.items()})

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return -self + b

    def __mul__(self, b):
        if not isinstance(b, Poly):
            return Poly({k: v * b for k, v in self.c.items()})
        c = {}
        for i, x in self.c.items():
            for j, y in b.c.items():
                k = tuple(a + b for a, b in zip(i, j, strict=True))
                c[k] = c.get(k, 0) + x * y
        return Poly({k: v for k, v in c.items() if v})

    __rmul__ = __mul__

    def __truediv__(self, b):
        return self * (Q(1) / b)

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        return Poly(1) if not n else self * self ** (n - 1)


X, Y, Z, V = [Poly({tuple(int(i == j) for i in range(4)): Q(1)}) for j in range(4)]


def lines(degrees, axis):
    stride = 1
    for k in degrees[axis + 1 :]:
        stride *= k + 1
    n = degrees[axis]
    count = 1
    for k in degrees[:axis]:
        count *= k + 1
    for j in range(count):
        for i in range(stride):
            yield range(
                i + j * stride * (n + 1), i + (j + 1) * stride * (n + 1), stride
            )


def controls(p):
    degree = tuple(max((i[k] for i in p.c), default=0) for k in range(4))
    scale = lcm(*(v.denominator for v in p.c.values()))
    arr = [int(p.c.get(i, 0) * scale) for i in product(*(range(n + 1) for n in degree))]
    for axis, n in enumerate(degree):
        if not n:
            continue
        scale = lcm(*(comb(n, j) for j in range(n + 1)))
        for ix in lines(degree, axis):
            a = [arr[j] for j in ix]
            for i, k in enumerate(ix):
                arr[k] = sum(
                    a[j] * comb(i, j) * (scale // comb(n, j)) for j in range(i + 1)
                )
    return degree, arr


def bisect(d, a, axis):
    n = d[axis]
    if not n:
        return (d, a), (d, a)
    left = a.copy()
    right = a.copy()
    for indices in lines(d, axis):
        row = [a[i] for i in indices]
        for j in range(n + 1):
            left[indices[j]] = row[0] << (n - j)
            right[indices[n - j]] = row[-1] << (n - j)
            row = [x + y for x, y in pairwise(row)]
    return (d, left), (d, right)


def prove(tables, open_left=False, depth=0):
    # If open_left, X=0 may be omitted. A positive last face suffices.
    keep = []
    for d, a in tables:
        if min(a) > 0 or (
            open_left and min(a) >= 0 and min(a[-(len(a) // (d[0] + 1)) :]) > 0
        ):
            return 1
        if max(a) > 0:
            keep.append((d, a))
    assert keep and depth < 96, ("failed", depth, [t[0] for t in tables])
    axes = [i for i in range(4) if any(d[i] for d, a in keep)]
    axis = axes[depth % len(axes)]
    lo, hi = zip(*(bisect(d, a, axis) for d, a in keep), strict=True)
    return prove(lo, open_left, depth + 1) + prove(
        hi, open_left and axis != 0, depth + 1
    )


def certify(name, polys, open_left=False):
    n = prove([controls(p) for p in polys], open_left)
    print(name, n)


def edges(small):
    ell = Q(2, 5) * X if not small else (2 + 3 * X) / 5
    g = 1 - ell
    a = Q(3, 8) if small else ell
    m = 1 + a * Y
    r = a * (1 - Y) * Z
    u = Y + (1 - Y) * Z
    rest = g * (-2 * m + 2 * m**2 + 2 * m * r - r**2) - 2 * m**2 * r - (1 + a - r) ** 3
    first = (m**2 + 3 * m * r / 2) ** 2
    if small:
        first *= ell / a
    first += u * (rest - ell * (2 * m**2 + 9 * m * r / 4 + m * r**2 / 4))
    second = rest + ell * (6 * m**2 - 16 * (m - 1 + r) + 10 * m * r - m * r**2 / 3)
    certify("small" if small else "large g", [first, second], not small)


def basic(s, l, u):
    t = l + (u - l) * X
    g = t * Y
    h = 1 - s + (1 - t) * Z
    k = 2 - s
    p = (
        1
        - h
        - t
        + 7 * h**2 / 20
        - (k - t) ** 3 / 20
        + 9 * h * t / 10
        - h**2 * t / 4
        - 3 * h * (t**2 - g**2) / 40
    )
    certify(f"basic {s}", [p - (1 + g) * s**2 / 2])


def rows():
    with (ROOT / "positive-grid/common.txt").open() as f:
        for _ in range(int(f.readline())):
            l, u, *_ = map(int, f.readline().split())
            data = [Q(int(j), 10**8) for j in f.readline().split()]
            assert len(data) == 21
            yield Q(l, 1000), Q(u, 1000), data[:18], *data[-3:]
            for _ in range(int(f.readline())):
                f.readline()


def profiles(s, a, b, low):
    k = 2 - s
    h = a + (b - a) * X
    limit = Q(3, 5)
    if low:
        t = (11 + Y) / 20
        g = t * Z
    else:
        t = limit + (k - h - limit) * Y
        g = limit * Z
    r = t - g
    d = r * V
    U = (1, r, r**2, d, (r - 1) * d, d**2)
    A = (1, t, t**2 - g**2, d + g, (t - 1) * (d + g) - g**2, (d + g) ** 2 - g**2)
    assert b <= 1 or a >= 1
    q = 0 if b <= 1 else 2 * (h - 1)
    loss = (1 + g) * s**2 / 2
    base = 1 - h - r + 7 * h**2 / 20 + 9 * h * r / 10 - 3 * h * r**2 / 40
    ps = [
        (1 - g) * base
        + g * q * (h / 20 + r / 4)
        - (k - t) ** 3 / 20
        - h**2 * r / 4
        - loss
    ]
    for l, u, data, alpha, beta, omega in rows():
        if not (l <= a and b <= u):
            continue
        f = (h - l) / (u - l)
        z = [
            (1 - f) ** 2 * x + 2 * f * (1 - f) * y + f**2 * w
            for x, y, w in zip(data[:6], data[6:12], data[12:], strict=True)
        ]
        cost = alpha * (k - t) ** 3 + beta * h**2 * t + loss
        off = (1 - g) * sum(i * j for i, j in zip(z, U, strict=True))
        on = g * (alpha * h * q + beta * (h**2 + r * q))
        app = sum(i * j for i, j in zip(z, A, strict=True))
        for price in [off + on - cost, app - cost]:
            if omega:
                ps.append(price + omega * (1 - g) * (1 - r))
                ps.append(price + omega * (Q(5, 8) - r / 2 - g * (1 - r + r**2 / 2)))
            else:
                ps.append(price)
    certify(f"{s} {a} {b} {'low' if low else 'high'}", ps)


if __name__ == "__main__":
    edges(False)
    edges(True)
    basic(Q(3, 8), Q(0), Q(7, 20))
    basic(Q(1, 4), Q(7, 20), Q(11, 20))
    for s, bounds in [
        (Q(1, 8), [875, 940, 1000, 1050]),
        (Q(3, 20), [1025, 1125, 1300]),
    ]:
        for a, b in pairwise(bounds):
            for low in (True, False):
                profiles(s, Q(a, 1000), Q(b, 1000), low)
