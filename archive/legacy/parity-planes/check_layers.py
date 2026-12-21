"""Finite residue, parity, and degree checks for the cofactor-two arguments."""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def layers():
    units = 0
    slopes = 0
    for a in range(2, 401):
        good = set()
        for o in range(1, 2 * a, 2):
            if all(not (1 <= (-o * k) % (2 * a) <= a) for k in range(1, a)):
                good.add(o)
            units += 1
        assert good == {1}
        assert (-(a - 1)) % (2 * a) == a + 1
        for r in range(1, 2 * a + 1):
            least = r % a or a
            assert least * (a - 1) >= a - r
            assert (a + r) * (a - 1) > a - r
            slopes += 1
        # The residual lower bound is affine in nu and sharp at nu=1.
        for nu in (0, 1):
            assert 2 - nu + Fraction(a * nu - 1, a * (a - 1)) >= 1 + Fraction(1, a)
    print("layer residues", units, "positive slopes", slopes)


def slices():
    tested = 0
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
        for n in (p - 1, 2 * p - 1):
            for k in range(n + 1):
                inverse = pow(comb(n, k), -1, p)
                for degree in range(p):
                    moment = (
                        comb(n - degree, k - degree) * inverse if k >= degree else 0
                    )
                    expected = comb(k % p, degree) * pow(comb(n, degree), -1, p)
                    assert (moment - expected) % p == 0
                    tested += 1
    print("slice moments", tested)


def centers():
    # Test the negative-gradient center equation on a cyclic group of order m.
    cases = 0
    valid = 0
    for m in range(1, 25):
        for a, b, c in product(range(1, m + 1), repeat=3):
            cases += 1
            if a + b + c != m + 2:
                continue
            if all(
                sum((r * i - 1) % m + 1 for i in (a, b, c)) == m + 2 * r
                for r in range(1, m + 1)
            ):
                assert m in (a, b, c)
                valid += 1
    print("negative-center tests", cases, "solutions", valid)


def packets():
    checked = 0
    for p in (5, 7, 11, 13, 17):
        for size in range(2, min(p, 8) + 1):
            count = size // 2
            d = count * (size - count)
            if d >= p:
                continue
            for a in combinations(range(p), size):
                values = {sum(s) % p for s in combinations(a, count)}
                assert len(values) > d
                checked += 1
    print("restricted sums", checked)


if __name__ == "__main__":
    layers()
    slices()
    centers()
    packets()
