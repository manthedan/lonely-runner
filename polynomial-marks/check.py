"""Finite algebra checks for Polynomial tests and a sparse majority."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, isqrt


def shear():
    nchecks = 0
    for m in range(1, 8):
        for p in (13, 29, 37, 43, 61, 97, 127, 211):
            if (p - 1) % m:
                continue
            for a, b in product(
                range(-isqrt(p), isqrt(p) + 1), range(-2 * isqrt(p), 2 * isqrt(p) + 1)
            ):
                q = abs(a)
                if q < 2 or (a - 1) % m or b % m or gcd(a, b) > 1:
                    continue
                alpha = m * ((-pow(b * m, -1, q)) % q)
                beta = (1 + b * alpha) // a
                assert (
                    a * beta - b * alpha == 1 and alpha % m == 0 and (beta - 1) % m == 0
                )
                assert (a * beta * p - p * alpha * b) == p
                for k in (-7, -2, 1, 3):
                    lhs = F(k * p * alpha, m * a)
                    rhs = F(-(a // q) * k * p * pow(m, -1, q) * pow(b, -1, q), q)
                    assert (lhs - rhs).denominator == 1
                    nchecks += 1
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 71):
        counts = Counter(
            ((a + b) % p, (pow(a, -1, p) + pow(b, -1, p)) % p)
            for a, b in product(range(1, p), repeat=2)
        )
        assert counts[(0, 0)] == p - 1
        assert all(
            x == 0 and y == 0 or x and y and v <= 2 for (x, y), v in counts.items()
        )
        assert sum(v * v for v in counts.values()) <= 3 * p * p
        nchecks += len(counts)
    return nchecks


def det(a):
    x, y, z, w = a
    return x * w - y * z


def matrices():
    n = 0
    singular = 0
    for p in (2, 3, 5, 7, 11, 13):
        k = isqrt(2 * p)
        mats = [a for a in product(range(-k, k + 1), repeat=4) if det(a) == p]
        sums = Counter()
        for a, b in product(mats, repeat=2):
            s = tuple(x + y for x, y in zip(a, b))
            sums[s] += 1
            d = det(s)
            trace = s[3] * a[0] - s[1] * a[2] - s[2] * a[1] + s[0] * a[3]
            assert trace == d
            singular += bool(any(s) and not d)
            n += 1
        assert sums[(0,) * 4] == len(mats)
        assert sum(v * v for v in sums.values()) == sum(
            sums[tuple(x + y for x, y in zip(a, b))] for a, b in product(mats, repeat=2)
        )
    assert singular > 0
    return n


def indices(b):
    return [(i, j, b - i - j) for i in range(b + 1) for j in range(b - i + 1)]


def test_lifts():
    """One layer, two linear coordinates. Columns of the inclusion of
    J L into L' are (p,-a,0), e_2, e_3. Expand monomials from J L in
    the new frame and test character averages on the finite lift group."""
    num = 0
    for p, b in product((2, 3, 5, 7), range(1, 5)):
        d = p**b
        terms = indices(b)
        for a in range(p):
            # P(X/p, Y+aX/p, K) written with denominator d.
            rows = []
            for i, j, k in terms:
                row = Counter()
                for r in range(j + 1):
                    row[(i + r, j - r, k)] = comb(j, r) * a**r * p ** (b - i - r)
                rows.append(row)
                for x, y, t in ((1, 1, 0), (2, 3, 5), (-1, 4, 2)):
                    val = sum(c * x**u * y**v * t**w for (u, v, w), c in row.items())
                    assert val == d * F(x, p) ** i * (y + F(a * x, p)) ** j * t**k
                    num += 1
            # For evaluation characters at target columns, integrality
            # against every J L period is equivalent to p | X.
            for x, y, t in product(range(p + 1), range(4), range(3)):
                vals = [
                    sum(c * x**u * y**v * t**w for (u, v, w), c in row.items())
                    for row in rows
                ]
                assert (gcd(d, *vals) == d) == (x % p == 0)
                if p <= 3 and b <= 2:
                    # Residues from each independent coefficient lift.
                    # Uniform image of a cyclic group, convolved one
                    # coordinate at a time using a set of reachable sums.
                    image = Counter({0: 1})
                    for val in vals:
                        next_image = Counter()
                        for r, count in image.items():
                            for z in range(d):
                                next_image[(r + val * z) % d] += count
                        image = next_image
                    assert len(set(image.values())) == 1
                    assert len(image) == d // gcd(d, *vals)
                num += 1
    return num


def turnover():
    count = 0
    # Enumerate short discrete circles. Conditional on both positions
    # avoiding the other list and covered by the intervals, the pointwise
    # replacement inequality is 1 <= C + B*D.
    for common, left, right in product(range(9), repeat=3):
        if common + left and common + right:
            assert common + left * right >= 1
            count += 1
    for n in range(2, 10):
        for mask in product(range(2), repeat=n):
            for k in range(1, n + 1):
                square = sum(
                    sum(mask[(j + a) % n] for a in range(k)) ** 2 for j in range(n)
                )
                pair = k * sum(mask) + 2 * sum(
                    (k - u) * sum(mask[j] * mask[(j + u) % n] for j in range(n))
                    for u in range(1, k)
                )
                assert square == pair and square * n >= k * k * sum(mask) ** 2
                count += 1
    p = F(47, 500)
    x = F(203, 500)
    assert sum(x**j / factorial(j) for j in range(5)) > F(3, 2)
    assert p == F(1, 2) - x
    delta = F(1, 2500)
    r = F(1, 25)
    s = 6 * delta / 5
    assert p / 2 > s and r > s
    coef = F(2, 625) * sum(
        (25 - k) * max(F(36, 5), F(6 * k, 5) + 2) for k in range(1, 25)
    )
    assert coef == F(7848, 625)
    assert 2 * p > r and p * p - p * r - delta * coef == F(333, 6250000)
    return count


if __name__ == "__main__":
    print("Shear and inverse sums", shear())
    print("Determinant pairs", matrices())
    print("Polynomial periods", test_lifts())
    print("Replacements and correlations", turnover())
    print("Polynomial test checks passed.")
