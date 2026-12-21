"""Exact checks for clipping, dilation and the separated scale estimate."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod


def retained(speeds, v, n):
    return all((n * w) % v for w in speeds if w < v)


def test_masks():
    primes = (2, 3, 5, 7)
    q = prod(1 - F(1, p) for p in primes)
    masks = images = 0
    for speeds in combinations(range(1, 17), 4):
        for v in speeds:
            mask = [retained(speeds, v, n) for n in range(v)]
            alpha = F(sum(mask), v)
            bound = q
            for p in primes:
                image = [int(mask[(n * p) % v]) for n in range(v)]
                gamma = F(sum(image), v)
                for n in range(v):
                    assert image[n] <= mask[n]
                    assert image[n] == image[gcd(n, v) % v]
                if v % p == 0:
                    assert F(sum(mask[::p]), v) == gamma / p
                else:
                    assert gamma == alpha
                bound += gamma / p
                images += sum(image)
            assert alpha <= bound
            masks += 1
    print(f"label masks {masks}, surviving center images {images}")


def test_geometry():
    d = F(1, 512)
    C = 2**81
    count = 0
    widths = (F(129, 128), F(5, 4), F(3), F(2**40), F(C))
    for left, right, p, s, pos in product(
        widths,
        widths,
        (2, 3, 7, 2**32 - 5),
        (F(1), 1 + d / (2 * C)),
        (d, 3 * d / 2, 2 * d),
    ):
        a, b = (left - 1) / 2, (right - 1) / 2
        x = a + b + pos
        y = x / p
        overlap = min(s * a, y + s * b) - max(-s * a, y - s * b)
        assert overlap >= d
        assert x - s * (a + b) >= d / 2
        assert s * abs(left - right) / 2 <= x <= s * (left + right) / 2
        count += 1
    print(f"source and image displacement comparisons {count}")


def log_bounds(x):
    # log x = 2 atanh((x-1)/(x+1))
    t = (x - 1) / (x + 1)
    assert 0 < t < 1
    base = 2 * sum(t ** (2 * n + 1) / (2 * n + 1) for n in range(12))
    return base, base + 2 * t**25 / (25 * (1 - t**2))


def test_bounds():
    d, C, R, Q = F(1, 512), 2**81, 2**20, 2**32
    gain = F(1, 2**280)
    assert F(129, 128) * R**4 < C
    assert 4 * Q**2 * C**2 * gain / d**2 == F(1, 2**34)
    assert 22 < 32 * log_bounds(F(2))[0] < 32 * log_bounds(F(2))[1] < 23
    assert F(1, 42) + F(22, 21) * 23 / 2**17 < F(1, 40)
    slow = F(".5001")
    assert (F(1, 2) + gain) / (1 - F(1, R)) < slow
    assert F(1, 2) - F(3, 2 * 129) - F(1, 40) > F(".46")
    fast = F("1.041")
    assert F(3, 2) + gain - F(".46") < fast
    assert F(3, 2) - slow - F(1, 160) > F(".99")
    b, c = F(".45"), F(6, 5)
    mu = c * (fast - b)
    assert mu == F(".7092")
    err = F(".0102") - 2 * 4096 * slow * mu / R
    assert err > 0 and err**2 > c * mu / (4 * 4096)
    assert 2 * c * slow / R < F(".00001")
    assert log_bounds(c)[1] < F(".183")
    lhs = (1 - slow) * (F(1, 6) - (fast - b) * F(".183")) - b**2 / 10
    rhs = F(1, 160) + F(".011") / 6
    assert lhs > F(".009") > F(".0081") > rhs
    print(f"separated scale comparison {lhs} > {rhs}")


if __name__ == "__main__":
    test_masks()
    test_geometry()
    test_bounds()
