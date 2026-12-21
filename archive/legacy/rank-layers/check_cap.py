"""Arithmetic for cap.md. Run with Python 3.10 or later and assertions enabled."""

from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions for the exact checks.")

CAP = Q(19, 3)
ALPHA = Q(73, 144)


def price1(x):
    return 2 * (x == 2)


def price2(x):
    return Q(8, 3) * (x not in (1, 4))


def base(x, factorial):
    return (52 * (1 - x) + 19 * factorial) / 3


def check_endpoints():
    for x in range(1, 10):
        falling = x * (x - 1)
        cost = falling * min(CAP, max(x - 2, 0))
        gap = Q(cost) - base(Q(x), falling)
        if x <= 8:
            assert gap == Q((x - 1) * (x - 4) * (3 * x - 13), 3)
        else:
            assert gap == Q(52 * (x - 1), 3)
            assert CAP <= x - 2
        assert gap >= price1(x) + price2(x)
    print("9 endpoint comparisons including the start of the linear tail")


def first(a, b, c):
    u = b + c
    return Q((5 - a) * u, 2) - u * u - b * c


def second(a, b, c):
    u = b + c
    return Q(2 * u * (3 - u) - 4 * b * c, 3)


def check_moves():
    tested = 0
    for a, b, c in product(range(16), repeat=3):
        x, y = a + b, a + c
        if not x or not y:
            continue
        assert price1(x) + price1(y) >= 2 * first(a, b, c)
        assert price2(x) + price2(y) >= 2 * second(a, b, c)
        tested += 1
    print(f"{tested:,} endpoint pairs under both price comparisons")


def evaluate(row, m, s):
    # Interpolate the quadratic in the basis of falling factorials.
    units = list(zip((1, 0, 0), (0, 1, 0), (0, 0, 1), strict=True))
    means = (m - s, s, s)
    value = c = row(0, 0, 0)
    for i, u in enumerate(units):
        value += (row(*u) - c) * means[i]
        for j, v in enumerate(units):
            w = [x + y for x, y in zip(u, v, strict=True)]
            value += (row(*w) - row(*u) - row(*v) + c) * means[i] * means[j] / 2
    return value


def check_parameters():
    for delta in (Q(0), Q(1, 4), Q(1, 2)):
        m = 2 - delta
        for s in (Q(1, 8), Q(1, 3), Q(1, 2)):
            assert evaluate(first, m, s) == (3 - m) * s - 4 * s**2
            assert evaluate(second, m, s) == Q(8, 3) * s - 4 * s**2
        bound = base(m, m**2)
        bound += evaluate(first, m, Q(1, 8)) + evaluate(second, m, Q(1, 3))
        correction = ALPHA - Q(15, 8) * delta + delta**2 / 3
        assert bound == 8 - 6 * (m - 1) * delta + correction
    assert 4 * ALPHA / 9 - Q(5, 48) > 0
    assert Q(607, 100000) < ALPHA
    assert ALPHA / (2 * CAP) > Q(1, 25)
    assert Q(49) < 4 * CAP / ALPHA < Q(50)
    print("9 quadratic evaluations, 3 total bounds and the size and rank thresholds")


if __name__ == "__main__":
    check_endpoints()
    check_moves()
    check_parameters()
