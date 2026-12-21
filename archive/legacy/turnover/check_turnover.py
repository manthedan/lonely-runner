"""Three consecutive times. Exact integer and rational calculations."""

from fractions import Fraction as Q
from itertools import product


def T(n):
    return n * (n - 1) * min(max(n - 2, 0), 8)


def f(n):
    return (44, 44, 42, 32, 14)[n] if n <= 4 else 0


def quad(a, b, c, d, e, g, means=False):
    def h(x):
        return x * x if means else x * (x - 1)

    return (
        96
        - 96 * a
        - 54 * (b + c)
        - 2 * (d + g)
        - 56 * e
        + 31 * h(a)
        + 56 * a * (b + c)
        + 60 * a * e
        + 15 * (h(b) + h(c))
        + 16 * b * c
        - 8 * (b * d + c * g)
        + 40 * (b + c) * e
        - 40 * (b * g + c * d)
        - 4 * (h(d) + h(g))
        - 12 * (d + g) * e
        - 12 * d * g
        + 20 * h(e)
    )


def slack(a, b, c, d, e, g):
    left, mid, right = a + b + d, a + b + c + e, a + c + g
    lhs = 4 * T(mid) + f(left) + f(right) - 2 * f(mid)
    return lhs - quad(a, b, c, d, e, g), min(left, mid, right) > 0


def check_states():
    n = m = zero = 0
    worst = 0
    for a, b, c, e in product(range(7), repeat=4):
        if a + b + c + e > 6:
            continue
        for d, g in product(range(6), repeat=2):
            s, positive = slack(a, b, c, d, e, g)
            n += 1
            if positive:
                assert s >= 0
                zero += s == 0
                m += 1
            else:
                worst = min(s, worst)
    assert (n, m, zero, worst) == (7560, 7206, 30, -96)
    print(
        f"states {n}, all positive {m}, tight {zero}, worst exceptional slack {worst}"
    )


def check_square():
    r = Q(19, 62)
    for m, rr, s in product(map(Q, range(3)), repeat=3):
        q = quad(m - rr, rr - s, rr - s, s, 2 * s - rr, s, True)
        gap = q - 4 * (6 * m * m - 18 * m + 20)
        assert gap == (
            7 * m * m
            - 24 * m
            + 16
            + 44 * rr
            - 8 * s
            - 10 * m * rr
            + 8 * m * s
            - 35 * rr * rr
            - 12 * rr * s
            - 6 * s * s
        )
    for m in map(Q, range(3)):
        for s in (r / 2, r):
            q = quad(m - r, r - s, r - s, s, 2 * s - r, s, True)
            g = q / 4 - (6 * m * m - 18 * m + 20)
            v = (12 + 3 * r) / 7 if s == r / 2 else (12 + r) / 7
            z = r * (131 * r - 40) / 56 if s == r / 2 else 0
            assert g == Q(7, 4) * (m - v) ** 2 + Q(13, 124) + z
            assert z >= 0
    print("endpoint surplus", Q(13, 124), "other excess", r * (131 * r - 40) / 56)


if __name__ == "__main__":
    check_states()
    check_square()
