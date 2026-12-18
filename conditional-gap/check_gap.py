"""Exact checks for the conditional cubic inequalities in §§4, 6 and 7."""

from fractions import Fraction as F
from itertools import product


def pair(n):
    return n * (n - 1)


def capped(n):
    return pair(n) * min(max(n - 2, 0), 8)


def first(n):
    return -4 * n + F(5, 2) * pair(n) + 3 * (n == 2) + (n == 3)


def second(n):
    return capped(n) - first(n)


def check_integers():
    counts = 0
    for n in range(101):
        assert first(n) >= F(5, 2) * pair(n) - 4 * n
        assert second(n) >= F(2, 3) * (pair(n) - n)
        assert n * (n - 2) * (n - 3) >= 0
        if n:
            assert second(n) >= F(9, 2) * pair(n) - 16 * n + 20
    for a, b, c in product(range(21), repeat=3):
        if min(a + b, a + c) == 0:
            continue
        rhs = -4 * a + F(5, 2) * pair(a) + 2 * a * (b + c) - 4 * b * c
        assert first(a + b) + first(a + c) >= 2 * rhs
        rhs = (
            136
            - 112 * a
            - 44 * (b + c)
            + 29 * pair(a)
            + 32 * a * (b + c)
            + 9 * (pair(b) + pair(c))
            - 24 * b * c
        )
        assert 3 * (second(a + b) + second(a + c)) >= rhs
        counts += 1
    print("Single counts checked", 101)
    print("Common, departing and arriving triples checked", counts)


def upper(m, w):
    return w**3 - 6 * (m - 1) * (w - m)


def static(m):
    opt = m**2 / (m - 1)
    t = (2 * opt - 2) * m**2 - opt**2 * (m - 1)
    assert t == m**3 + (2 - m) * m**2 / (m - 1)

    def gap(w):
        return (w - 1) * t + (2 - w) * (2 * m**2 - 2 * m) - upper(m, w)

    assert gap(m) == m * (m - 1) * (2 - m) ** 2
    u = m - F(3, 2)
    target = (
        F(149, 4000)
        + F(37, 1000) * u
        + u**2 * (F(5, 4) - F(13, 5) * u + F(7, 10) * u**2)
    )
    assert (m - 1) * gap(F(17, 10)) == target
    assert min(gap(m), gap(F(17, 10))) > 0


def shifted(m):
    a = F(5, 2) * m**2 - 4 * m
    b = F(29, 50) - m / 5
    d = 6 * m**2 - 18 * m + 20 + F(4, 3) * (m - F(67, 40)) ** 2 + F(1, 80)
    s = F(1, 5)
    z = m - s
    assert a + b == -4 * z + F(5, 2) * z**2 + 4 * z * s - 4 * s**2
    s = F(2, 5)
    z = m - s
    assert 6 * (d - a - b) == (
        136 - 112 * z - 88 * s + 29 * z**2 + 64 * z * s - 6 * s**2
    )
    lval = a + F(9, 2) * m**2 - 16 * m + 20
    rval = a + F(2, 3) * (m**2 - m)
    assert b > 0 and d > rval

    def gap(w):
        return tuple(
            (2 * w - 3) * d + (2 - w) * (j + rval) - upper(m, w) for j in (lval, d - b)
        )

    assert gap(2) == (F(4, 3) * (m - F(67, 40)) ** 2 + F(1, 80),) * 2
    u = F(17, 10) - m
    assert gap(F(17, 10)) == (
        F(137, 6000) + F(73, 300) * u - u**2 / 60,
        F(647, 6000) + F(7, 12) * u + u**2 / 12,
    )
    u = 2 - m
    assert gap(m) == (
        F(23, 150) + F(4, 25) * u - F(14, 15) * u**2 - F(7, 2) * u**3,
        F(23, 150) + F(2, 15) * u - F(19, 6) * u**3,
    )
    assert min(gap(max(m, F(17, 10)))) >= F(137, 6000)


if __name__ == "__main__":
    check_integers()
    for i in range(1001):
        m = 1 + F(i, 1000)
        if 0 < i <= 700:
            static(m)
        shifted(m)
    print("One-time endpoint pairs checked", 700)
    print("Two-time endpoint pairs checked", 1001)
