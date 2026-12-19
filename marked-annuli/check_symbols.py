"""Exact tests of the two local matrix identities and the exponent margin.

Use rational first weights on both sides of sqrt(2). The identities hold
with arbitrary a and s_R if s_L = a s_R and d = (1 + a s_R**2)/2.
The size parameter p may be any sufficiently large real in these identities.
"""

from fractions import Fraction as F
from itertools import product


def plus(z, y):
    return z[0] + y[0], z[1] + y[1]


def scale(t, z):
    return t * z[0], t * z[1]


def times(z, y):
    return z[0] * y[0] - z[1] * y[1], z[1] * y[0] + z[0] * y[1]


def bar(z):
    return z[0], -z[1]


def gram(x, y, weight):
    a, b, d = weight
    det = a * d - b * b
    assert a > 0 and det > 0
    u = plus(scale(d, x[0]), scale(-b, x[1]))
    v = plus(scale(-b, x[0]), scale(a, x[1]))
    return scale(1 / det, plus(times(u, bar(y[0])), times(v, bar(y[1]))))


def main():
    samples = 0
    for a, s, n0, phase, r, u in product(
        [F(7, 5), F(99, 70), F(17, 12)],
        [F(1, 3), F(4, 5), F(21, 25)],
        [128, 256, 4096],
        [(F(1), 0), (F(-1), 0), (0, F(1)), (F(3, 5), F(-4, 5))],
        [F(1), F(65537, 65536)],
        [F(0), F(1), F(-1), F(2)],
    ):
        if a * s**2 >= 1:
            continue
        n = F(n0)
        p = n**2
        w = a * s
        d = (1 + a * s**2) / 2
        z = scale(r, phase)
        az = plus((1, 0), z)
        W0 = (1 - a / p, -w / n, 1 - d)
        W1 = (a / p, w / n, d)
        row = [(1 - 2 / p, 0), (-w / n, 0)]
        bottom = [scale(-s / n, az), (u / p, 0)]
        e = [((a - 2) / p, 0), (0, 0)]
        assert gram(row, row, W0) == plus((1 + (a - 4) / p, 0), gram(e, e, W0))
        assert gram(row, bottom, W0) == plus(bar(bottom[0]), gram(e, bottom, W0))
        one = [
            [scale(1 / p, az), scale(s / n, az)],
            [scale(w / n, z), scale(s * w, z)],
        ]
        v = [scale(1 / n, az), scale(w, z)]
        for i, j in product(range(2), repeat=2):
            assert gram(one[i], one[j], W1) == scale(1 / a, times(v[i], bar(v[j])))
        off = plus(gram(one[0], one[1], W1), bar(bottom[0]))
        assert off == (s * (r**2 - 1) / n, 0)
        samples += 1
    assert (F(3, 2) - F(1, 100) - F(7, 100)) ** 2 > 2
    print(samples, "exact matrix tests and the exponent margin")


if __name__ == "__main__":
    main()
