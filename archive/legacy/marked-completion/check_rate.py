"""Verify the endpoint inequalities of rate.md over the rationals."""

from fractions import Fraction as F

ROWS = [
    (0, 10, 15, 4, 125, 16),
    (10, 20, 25, 14, 123, 34),
    (20, 30, 28, 22, 122, 46),
    (30, 43, 30, 31, 123, 59),
    (43, 60, 30, 39, 126, 72),
    (60, 90, 28, 48, 130, 89),
    (90, 150, 26, 58, 138, 115),
    (150, 300, 21, 70, 154, 163),
    (300, 1000, 14, 82, 186, 273),
    (1000, 2100, 7, 92, 264, 624),
]


def basic(y):
    assert 1 <= y <= 2
    v = (y - 1) / (y + 1)
    partial = 2 * sum(v**j / j for j in range(1, 25, 2))
    return partial, partial + 2 * v**25 / (25 * (1 - v**2))


def log_bound(x):
    assert x > 0
    lo2, hi2 = basic(F(2))
    lo = hi = F(0)
    while x > 2:
        x /= 2
        lo += lo2
        hi += hi2
    while x < 1:
        x *= 2
        lo -= hi2
        hi -= lo2
    a, b = basic(x)
    return lo + a, hi + b


def main():
    end = F(0)
    count = 0
    for row in ROWS:
        start, stop, r, d, s, u = [F(n, 100) for n in row]
        assert start == end and start < stop
        end = stop
        radicand = (1 + 2 * r * r + (r * r + d) ** 2) * (
            1 + s * s + 2 * (u - r) ** 2 / d
        )
        for x in (start, stop):
            target = F(3, 2) - F(1, 50) + log_bound(s)[0] + 2 * x * log_bound(u)[0]
            if x:
                target += x * (1 - log_bound(x)[1])
            assert target > 0
            assert target**2 > radicand
            count += 1
    assert end == 21 and log_bound(end)[0] > 3
    print(count, "strict endpoint comparisons and the large-parameter cutoff")


if __name__ == "__main__":
    main()
