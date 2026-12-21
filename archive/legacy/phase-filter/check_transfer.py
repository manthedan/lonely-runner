"""Finite checks of the large-prime and auxiliary-prime transfer."""

from fractions import Fraction as Q
from itertools import product
from math import gcd


def mask(speeds, w, n):
    return all((n * v) % w for v in speeds if v < w)


def integral(value):
    assert value.denominator == 1
    return value.numerator


def check_transfer():
    total = additional = 0
    for p, q in ((5, 2), (11, 3), (17, 2)):
        ratio = Q(p, q)
        high_full = [1, 2, 3, 5, 7, 11, 13] + [p * k for k in range(1, 9)]
        high_full = sorted(set(high_full))
        high = [z // p for z in high_full if z % p == 0]
        low_full = list(range(1, 16))
        for v, r0, offset in product((1, 3, 7, 11), (0, 7, 14), (1, 2, 7)):
            if gcd(v, p * q) != 1:
                continue
            marker = v * r0 + 7 * q * offset
            new_marker = integral(v * r0 + ratio * (marker - v * r0))
            assert new_marker % 7 == 0
            time = Q(marker, v) + Q(5, 1009)
            new_time = r0 + ratio * (time - r0)
            assert v * new_time - new_marker == ratio * (v * time - marker)
            for h, n in product(high, range(2 * p)):
                new_n = n + (q - p) * h * r0
                assert q * h * new_time - new_n == p * h * time - n
                assert mask(high, h, new_n) == mask(high, h, n)
                old = mask(high_full, p * h, n)
                enlarged = mask(high, h, n)
                assert old <= enlarged
                if enlarged > old:
                    assert n % p == 0
                    additional += 1
                total += 1
            for w, j in product(low_full, range(15)):
                if w % p == 0:
                    continue
                n = w * r0 + q * j
                assert (v * n - w * marker) % q == 0
                new_n = integral(w * r0 + ratio * (n - w * r0))
                assert (v * new_n - w * new_marker) % p == 0
                assert w * new_time - new_n == ratio * (w * time - n)
                before = mask(low_full, w, n)
                assert before == mask(low_full, w, q * new_n)
                assert before <= mask(low_full, w, new_n)
                total += 1
    assert additional > 0
    return total, additional


def check_incidence():
    count = 0
    for p in (2, 3, 5, 7, 11):
        for v, w, u in product(range(1, p), repeat=3):
            matching = 0
            for l, k in product(range(p), repeat=2):
                first = w * l * pow(v, -1, p) % p
                second = w * k * pow(u, -1, p) % p
                assert (first == second) == ((u * l - v * k) % p == 0)
                matching += first == second
                count += 1
            assert matching == p
    return count


if __name__ == "__main__":
    print("transfer checks and high election enlargements", *check_transfer())
    print("coincident residue checks", check_incidence())
