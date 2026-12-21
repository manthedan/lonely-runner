"""Rational checks for the span integral and the half-integer obstruction."""

from fractions import Fraction as F
from itertools import product


def clipping():
    count = 0
    for v, w, c in product(range(1, 21), range(1, 21), range(23)):
        l, r = F(2, v), F(2, w)
        top = F(c, 11)
        a, b = min(l, top), min(r, top)
        z = (l + r - a - b) / 2
        for s in (F(1), F(6, 5), F(2)):
            lo = max(0, s * (abs(l - r) / 2 - z))
            hi = max(0, s * ((l + r) / 2 - z))
            assert hi == s * (a + b) / 2
            assert lo == s * abs(a - b) / 2
            assert (hi**2 - lo**2) / 2 == s * s * a * b / 2
            count += 1
    return count


def variance():
    count = 0
    for d in range(1, 11):
        for nums in product(range(1, 10), repeat=3):
            r = [F(n, d) for n in nums]
            a = F(3)
            b = sum(r)
            c = sum(x * x for x in r)
            assert a * c - b * b == sum(
                (r[i] - r[j]) ** 2 for i in range(3) for j in range(i)
            )
            # Use the basis 1, sqrt(ac) and an eigenvector proportional to 1/sqrt(a)+r/sqrt(c).
            radical = a * c

            def mul(x, y, radical=radical):
                return (x[0] * y[0] + radical * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

            f = [(c, x) for x in r]

            def add_all(seq):
                return tuple(map(sum, zip(*seq)))

            inner = add_all(mul(v, (x, 0)) for v, x in zip(f, r))
            norm = add_all(mul(v, v) for v in f)
            assert mul((b, 1), norm) == tuple(2 * x for x in mul(add_all(f), inner))
            count += 1
    return count


def half_windows():
    checks = 0
    for m in range(1, 81):
        t = m + F(1, 2)
        assert t + (t - F(1, 2)) ** 2 - t * t == F(1, 4)
        for n in range(2 * m + 5):
            assert (n - t) ** 2 >= F(1, 4)
            assert ((n - t) ** 2 == F(1, 4)) == (n in (m, m + 1))
            checks += 1
    for start in range(80):
        residues = {(start + i) % 80 // 10 for i in range(41)}
        assert len(residues) <= 5
    assert 8 * F(1, 10) < 1
    return checks


if __name__ == "__main__":
    assert __debug__
    print(f"Clipping tests {clipping()}")
    print(f"Variance tests {variance()}")
    print(f"Half-window counts {half_windows()}")
