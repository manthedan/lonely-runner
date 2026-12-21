"""Exact finite checks for the lower miss bound above exponent eight thirds."""

from fractions import Fraction as F
from itertools import product


def check_filter():
    alpha = F(179, 200)
    c6 = F(611844975235, 205569990094)
    assert c6 > F(374, 127)
    assert 8 / (3 * c6) > alpha
    x = 1 / alpha - 1
    loss = x - x**2 / 2 + x**3 / 3
    assert loss < F(1, 9)
    print("exponent margin", 8 / (3 * c6) - alpha, "loss bound", loss)


def test_matrix(x, y):
    q = (
        -4423
        - 1529 * x
        + 3226 * y
        + 736 * x * x
        - 997 * x * y
        + 3312 * y * y
        + 26926 * (y == 0)
    )
    b = 11877 - 1173 * x - 9469 * y
    c = 2029 * x + 2749 * y
    return q, b, c


def check_states():
    det = []
    for x, y in product(range(8), repeat=2):
        q, b, c = test_matrix(x, y)
        if y == 0 and x <= 1:
            assert q >= 0 and c >= 0 and 2 * abs(b) <= 23754
            continue
        assert c > 0
        det.append(q * c - b * b)
    assert len(det) == 62 and min(det) == 9107
    q, b, c = test_matrix(8, 8)
    inc = []
    for r, t, u in [test_matrix(7, 8), test_matrix(8, 7)]:
        assert c > u
        inc.append((q - r) * (c - u) - (b - t) ** 2)
    assert min(inc) > 0
    print("positive states", len(det), "minimum", min(det), "increments", *inc)


def check_margins():
    p = F(1, 10**6)
    j = 256
    s = F(8, 25)
    a, b = 2 * s, 2 - s
    d = F(9, 8) * (a / 64 + b)
    assert d < 2
    upper = (
        -4423
        - 1529 * a
        + 3226 * b
        + 736 * (a + a * a)
        - 997 * a * b
        + 3312 * (b + b * b)
        + 26926 * (s * s * (j + 1) / (2 * j) + (j + 1) * p)
        - 2346 * a / 8
        - 18938 * b
        + 2029 * (a * d + a / 64)
        + 2749 * (b * d + b)
    )
    lower = -23754 * F(2, 1000)
    assert (lower / 23754) ** 2 == 4 * p
    assert upper < -90 < lower
    print("variance", d, "upper", upper, "lower", lower)


if __name__ == "__main__":
    check_filter()
    check_states()
    check_margins()
