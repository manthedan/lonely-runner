"""Finite checks for the band projection, congruences, winding and branches."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd


def check_harmonics():
    # Formal sums of p-th roots vanish for a uniform list of exponents.
    counts = [0, 0]
    for p in (2, 3, 5, 7, 11):
        for j in product(range(-4, 5), repeat=2):
            if gcd(*j) != 1:
                continue
            exponents = [j[0] * a + j[1] * b for a, b in product(range(p), repeat=2)]
            for m in range(1, 2 * p + 1):
                hist = Counter(m * e % p for e in exponents)
                if m % p == 0:
                    assert hist == Counter({0: p * p})
                    counts[0] += 1
                else:
                    assert all(hist[h] == p for h in range(p))
                    counts[1] += 1
    return counts


def check_lifts():
    # U is upper triangular with diagonal ones and upper entries -2, 3, 4.
    count = 0
    for p in (2, 3, 5, 7):
        by_direction = set()
        for a, b in product(range(p), repeat=2):
            v = -a, 2 * a - b, 1 - 3 * a - 4 * b
            inv = pow(next(c for c in v if c % p), -1, p)
            by_direction.add(tuple(c * inv % p for c in v))
            for x, y, z in product(range(-4, 5), repeat=3):
                j, k, n = x - 2 * y + 3 * z, y + 4 * z, z
                if gcd(j, k) != 1:
                    continue
                assert gcd(x, y, z) == 1
                direct = p * int((n - a * j - b * k) % p == 0) - 1
                r = (v[0] * x + v[1] * y + v[2] * z) % p
                assert direct == p * int(r == 0) - 1
                count += 1
        assert len(by_direction) == p * p
    return count


def check_winding():
    count = 0
    for s, t in ((31, 3), (23, -17), (-4, 37), (1, -2)):
        for ell, width, m in product((5, 7), (3, 5), (1, 2, 5, 10)):
            a, b = 2 * m * ell, 2 * m * width
            freq = Counter(
                s * i + t * j for i, j in product(range(-a, a + 1), range(-b, b + 1))
            )
            assert max(freq.values()) <= 1 + min(2 * a // abs(t), 2 * b // abs(s))
            count += len(freq)
    return count


def branch_intervals(s, t, ell, width):
    """All n with |s*tau - n_1| <= 1/ell and similarly in axis 2."""
    for i, j in product(
        range(min(0, s), max(0, s) + 1), range(min(0, t), max(0, t) + 1)
    ):
        a, b = sorted(Fraction(i * ell + e, ell * s) for e in (-1, 1))
        c, d = sorted(Fraction(j * width + e, width * t) for e in (-1, 1))
        lo, hi = max(0, a, c), min(1, b, d)
        if lo < hi:
            yield i, j, hi - lo


def check_branches():
    count = 0
    for s, t, ell, width in ((31, 3, 7, 5), (23, -17, 13, 3), (-4, 37, 9, 5)):
        branches = list(branch_intervals(s, t, ell, width))
        radius = Fraction(abs(s), width) + Fraction(abs(t), ell)
        for q in range(1, 22):
            measures = defaultdict(Fraction)
            totals = Counter()
            for i, j, length in branches:
                det = s * j - t * i
                assert abs(det) <= radius
                assert length <= Fraction(2, max(ell * abs(s), width * abs(t)))
                seen = set()
                for k in range(q):
                    residue = (i + k * s) % q, (j + k * t) % q
                    assert residue not in seen
                    seen.add(residue)
                    assert (s * residue[1] - t * residue[0] - det) % q == 0
                    totals[residue] += 1
                    measures[residue] += length / q
                    count += 1
            assert max(totals.values()) <= 2 * (1 + 2 * radius // q)
            assert sum(measures.values()) == sum(length for _, _, length in branches)
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("Harmonics retained and removed", *check_harmonics())
    print("Congruences after basis change", check_lifts())
    print("Scalar projection fibers", check_winding())
    print("Rational direction branches", check_branches())
