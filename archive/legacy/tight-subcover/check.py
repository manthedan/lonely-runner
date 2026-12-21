"""Exact checks for the two-time criterion."""

from fractions import Fraction as Q


def pair(x):
    return x * (x - 1)


def cubic(x):
    return pair(x) * (x - 2)


def check_one_time():
    for x in range(301):
        assert cubic(x) - 2 * pair(x) + 2 * x == x * (x - 2) * (x - 3) >= 0
        if x:
            assert (
                cubic(x) - 20 * (1 - x) - 7 * pair(x)
                == (x - 1) * (x - 4) * (x - 5)
                >= 0
            )
    return 301


def check_two_times():
    n = 0
    for a in range(7):
        for y in range(6):
            for z in range(6):
                for e in range(2):
                    for f in range(2):
                        if a + y + e and a + z + f:
                            lhs = cubic(a + y) + cubic(a + z)
                            rhs = 40 * (1 - a) + 14 * pair(a) + 12 * (a - 1) * (y + z)
                            rhs += 3 * (pair(y) + pair(z)) - 4 * y * z
                            for bit, j, k in [(e, y, z), (f, z, y)]:
                                rhs += bit * (
                                    -20
                                    + 18 * a
                                    + 8 * j
                                    - 2 * k
                                    - 5 * pair(a)
                                    - 6 * a * j
                                    - pair(j)
                                    + 2 * pair(k)
                                    + 2 * j * k
                                )
                            rhs -= 6 * (2 - e - f) * int(a == 0)
                            assert lhs >= rhs
                            n += 1
    return n


def direct(m, s):
    return (1 - 5 * s) * (m - Q(4, 3)) ** 2 + tail(s)


def tail(s):
    return Q(1, 9) + Q(4, 3) * s - 6 * s * s + s**3


def compare():
    b = Q(1, 3)
    assert tail(0) > 0
    assert tail(Q(1, 5)) > Q(49, 900)
    assert tail(Q(1, 4)) > Q(49, 900)
    n = 0
    for i in range(1, 101):
        m = 1 + Q(i, 100)
        a = 20 * (1 - m) + 7 * m * m
        d = 30 * (1 - m) + 9 * m * m
        c = 2 * m * (m - 1)
        assert a > c
        hi = m**4 / (m - 1) - 2 * m * m
        assert (m - 1) * hi + (2 - m) * c - m**3 == m * (m - 1) * (2 - m) ** 2
        p = m - b
        first = 20 * (1 - p) + 7 * p * p + 12 * (p - 1) * b + b * b
        other = -20 + 18 * p + 6 * b - 5 * p * p - 6 * p * b + 3 * b * b
        assert first == a + (8 - 2 * m) * b - 4 * b * b
        assert other == c - a + (4 * m - 12) * b + 4 * b * b < 0
        for j in range(101 - i):
            s = Q(j, 100)
            w = 2 - s
            target = w**3 - 6 * (m - 1) * (w - m)
            static = (1 - s) * a + s * c - target
            if w == Q(7, 4):
                if m <= Q(4, 3):
                    assert (
                        (1 - s) * d + s * c - target
                        == Q(5, 4) * m * m - Q(13, 2) * m + Q(425, 64)
                        > 0
                    )
                else:
                    assert static == -m * m / 4 + m - Q(55, 64) > 0
            new = first + s * other - 6 * (b * b / 2 + b * s) - target
            assert new == direct(m, s)
            if w <= Q(7, 4):
                assert static + (1 - s) * max(hi - a, d - a, 0) > 0
            else:
                assert new > 0
            n += 1
    return n


if __name__ == "__main__":
    print("one_time", check_one_time())
    print("two_times", check_two_times())
    print("parameters", compare())
