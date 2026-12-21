"""Finite checks of the short path exponents and rational endpoints."""

from collections import Counter
from fractions import Fraction
from math import gcd

if not __debug__:
    raise RuntimeError("Run Python with assertions enabled.")


def check_lengths(n=48):
    # All exponents except j are scaled by n. To minimize S,
    # and to maximize the family exponent, discard y, rho and k-k_0
    # after cancellation. In the case w=0 keep the least strictly
    # positive sigma on this mesh if p=b.
    counts = Counter()
    longest = 0
    for z in range(n // 2 + 1):
        for p in range(z, n - z + 1):
            for b in range(p - z + 1):
                for w in range(n - z - b + 1):
                    sigma = int(w == 0 and p == b)
                    if w == 0:
                        j = max(4, (3 * p - 2 * b) // (p - b + sigma) + 1)
                        counts[0] += 1
                    elif 2 * w > p:
                        j = 2
                        counts[2] += 1
                    elif 3 * w > b:
                        j = 3
                        counts[3] += 1
                    else:
                        j = max(4, b // w + 1)
                        counts[4] += 1
                    longest = max(longest, j)
                    k = 3 * p - z
                    ell = 2 * b + j * (p - b + sigma + w)
                    s = ell - k
                    assert j * w <= 2 * n
                    assert 2 * j * w + z + b <= 5 * n
                    assert s > 0
                    assert s >= 3 * j * w - 6 * n + z + b
                    assert b + 2 * j * w - s <= 3 * n - 4 * z
    print("Length tests at w=0, j=2, j=3 and j>=4", *(counts[i] for i in (0, 2, 3, 4)))
    print("Longest choice", longest)


def check_endpoints():
    # Use a genuinely perturbed starting and terminal angle. Solve
    # the two integer relations and check both Cramer numerators.
    counts = Counter()
    for d in range(2, 32):
        for u in range(1, d):
            if gcd(u, d) != 1:
                continue
            for v in range(1, d):
                x = Fraction(u, d)
                y = Fraction(v, d)
                xp = x + Fraction(u - v, 10**6)
                yp = y - Fraction(1, 10**6)
                n = 0
                np = u
                a, b, ap, bp = v, u, v + d, u
                det = a * bp - ap * b
                e, ep = a * xp - b * yp - n, ap * xp - bp * yp - np
                assert det * x == bp * n - b * np
                assert det * y == ap * n - a * np
                assert det * (xp - x) == bp * e - b * ep
                assert det * (yp - y) == ap * e - a * ep
                counts["pairs"] += 1
                for c in range(1, 7):
                    q0, q1 = (x / c).denominator, (y / (7 - c)).denominator
                    assert (a * c * q1) % q0 == 0
                    t = gcd(q0, a * c)
                    assert t <= gcd(q0, a) * gcd(q0, c)
                    assert q1 % (q0 // t) == 0
                    counts["divisors"] += 1
    print(
        "Perturbed endpoint pairs",
        counts["pairs"],
        "denominator tests",
        counts["divisors"],
    )


if __name__ == "__main__":
    check_lengths()
    check_endpoints()
