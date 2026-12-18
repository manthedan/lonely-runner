"""Exact integer and exterior estimates for the conditional moment argument."""

import itertools
from fractions import Fraction as Q
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def read_data(name, width):
    result = []
    for line in Path(__file__).with_name(name).read_text().splitlines():
        data = tuple(map(int, line.split()))
        assert len(data) == width
        result.append(data)
    return result


rows = read_data("rows.txt", 16)
prices = read_data("prices.txt", 10)
assert rows and prices


def test_row(row):
    """Use forward differences on the two infinite strips and the corner."""
    q = row[-1]
    assert q > 0 and row[8] <= 0
    for bit in (0, 1):

        def value(x, y, bit=bit):
            x2, y2 = x * (x - 1), y * (y - 1)
            a = (
                1,
                x,
                x2,
                y,
                x * y,
                x2 * y,
                y2,
                x * y2,
                y2 * (y - 2),
                bit,
                bit * x,
                bit * x2,
                bit * y,
                bit * x * y,
                bit * y2,
            )
            return q * (2 * x2 * (x - 2) - int(x + y + bit == 2)) - 2 * sum(
                i * j for i, j in zip(a, row[:-1])
            )

        n = 65
        for i in range(n + 1):
            for j in range(n + 1):
                if i + j + bit:
                    assert value(i, j) >= 0

        def edge(values):
            while values:
                assert values[0] >= 0
                values = [b - a for a, b in itertools.pairwise(values)]

        for i in range(n):
            edge([value(i, n + j) for j in range(4)])
            edge([value(n + j, i) for j in range(4)])

        matrix = [[value(n + i, n + j) for j in range(4)] for i in range(4)]
        while matrix:
            edge(matrix[0])
            matrix = [
                [b - a for a, b in zip(u, v)] for u, v in itertools.pairwise(matrix)
            ]


R = Q(3, 4)


def exterior(p, i):
    """Maximize the upper bound in the region H+L at least S."""
    a, b, c, d, e, f, g = p
    S = Q(3, 2) + Q(i, 40)
    h = Q(i + 1, 40)
    a += (1 + h) * (1 + h * h) + Q(1, 2) - Q(3, 5) * g
    b += g
    c += g
    det = 4 * d * e - f * f
    assert d < 0 and e < 0 and f >= 0 and g >= 0 and det > 0

    def value(x, y):
        return (
            a
            + b * x
            + c * y
            + d * max(0, x * x - x)
            + e * max(0, y * y - R * y)
            + f * x * y
        )

    def arc(x, y, dx, dy, length):
        if length == 0:
            return value(x, y)
        h = length / 2 if length is not None else Q(1)
        u = value(x, y)
        t1 = value(x + h * dx, y + h * dy)
        t2 = value(x + 2 * h * dx, y + 2 * h * dy)
        # The polynomial in units of h is u+v*t+w*t^2.
        w = (t2 - 2 * t1 + u) * Q(1, 2)
        v = t1 - u - w
        if length is None:
            assert w < 0
        ans = max(u, t2)
        if w < 0 and v > 0 and (length is None or v < -4 * w):
            ans = max(ans, u - v * v / (4 * w))
        return ans

    upper = max(
        arc(0, S, 1, -1, S - R),
        arc(S - R, R, 1, -1, 1 + R - S),
        arc(1, S - 1, 1, -1, S - 1),
        arc(0, S, 0, 1, None),
        arc(S, 0, 1, 0, None),
        arc(1, R, 0, 1, None),
        arc(1, R, 1, 0, None),
    )
    B, C = b - d, c - e * R
    X, Y = (f * C - 2 * e * B) / det, (f * B - 2 * d * C) / det
    if X > 1 and Y > R:
        upper = max(upper, value(X, Y))
    return upper


def mean(p, i, left, right):
    a, b, c, d, e, f, g = p
    T = Q(5, 9) + Q(i, 40)
    h = Q(i + 1, 40)
    for u in (left, right, max(left, min(right, T))):
        for t in (Q(1), max(u, T)):
            w, delta = t - u, 1 - t
            yield (
                a
                + b * u
                + c * w
                + d * u * u
                + e * w * w
                + f * u * w
                + g * (t - R) / 2
                + Q(1, 64)
                - delta * (3 + 3 * h * h + 3 * (1 + h) * delta + delta * delta)
            )


def main():
    for row in rows:
        test_row(row)
    end = [0] * 10
    margins = []
    tails = []
    for i, l, r, *data in prices:
        assert 0 <= i < 10 and end[i] == l and l < r <= 128
        end[i] = r
        p = [Q(x, 100000) for x in data]
        tails.append(exterior(p, i))
        margins.extend(mean(p, i, Q(l, 128), Q(r, 128)))
    assert end == [128] * 10
    assert max(tails) < 0 and min(margins) > Q(3, 2000)
    print(len(rows), "integer inequalities")
    print(len(prices), "price vectors")
    print("largest exterior excess", max(tails))
    print("smallest mean margin", min(margins))


if __name__ == "__main__":
    main()
