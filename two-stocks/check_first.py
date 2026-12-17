"""Finite arithmetic for the two-stock carry and endpoint comparisons."""

from fractions import Fraction
from itertools import permutations, product
from math import gcd


def grids():
    # In a sorted translated grid the coordinates are (i + u)/d, 0 < u < 1.
    # Sum the two offsets in each coordinate. Only its floor affects the
    # carry table, since the union avoids all cuts.
    tested = valid = 0
    for d in range(1, 7):
        reverse = tuple(reversed(range(d)))
        pairs = list(product(range(d), repeat=2))
        for left, right in product(permutations(range(d)), repeat=2):
            for a, b in product((0, 1), repeat=2):
                tested += 1
                works = all(
                    (i + j + a >= d) != (left[i] + right[j] + b >= d) for i, j in pairs
                )
                assert works == (left == right == reverse and a + b == 1)
                valid += works
    print("grid pairs with offsets", tested, "one-carry cases", valid)


def unit_states(d, sign):
    # Inputs in units of 1/d are the endpoint, ordinary and new counts.
    # sign = -1 for addition, +1 for removal.
    for x, ordinary, new in product(range(d + 1), repeat=3):
        delta, residue = divmod(new + sign * ordinary - x, d)
        if not residue:
            extreme = x == 0 and new == d and ordinary == d * (1 + sign) // 2
            yield delta, extreme


def endpoints():
    tested = negative = 0
    for d in range(1, 25):
        for sign in (-1, 1):
            for (a, first), (b, second) in product(unit_states(d, sign), repeat=2):
                tested += 1
                m = 1 + sign - a - b
                if m < 0 and m % 2:
                    assert m == -1 and (first or second)
                    negative += 1
    print("compatible unit comparisons", tested, "negative odd weights", negative)


def exact_heights():
    # Pair of labels h = sign*g*(u,v), low labels (a/d,b/d).
    # Use the ordinary fractions (1/(2u),1/(2v)) at height sign*g.
    # The signed count representatives p*(r,s) come from u*r + v*s = 1.
    p = 1_000_000_007
    tested = shifted = 0
    for u, v in product(range(2, 10), repeat=2):
        if gcd(u, v) != 1:
            continue
        r = pow(u, -1, v)
        s = (1 - u * r) // v
        for d in range(2, 11):
            modulus = 2 * d
            step = (p // (2 * u) - p * r) // (v * modulus)
            k = p * r + step * v * modulus
            ell = p * s - step * u * modulus
            assert 0 < k < p and 0 < ell < p
            assert (k - p * r) % modulus == (ell - p * s) % modulus == 0
            assert u * k + v * ell == p
            for a, b in product(range(-3, 4), repeat=2):
                real_low = Fraction(a, 2 * u * d) + Fraction(b, 2 * v * d)
                center = Fraction(a * r + b * s, d)
                phase = (center - real_low) % 1
                if phase == 0:
                    continue
                correction = (-(a * k + b * ell) * pow(d, -1, p)) % p
                raw_change = (a * (k - p * r) + b * (ell - p * s)) // d
                assert raw_change % 2 == 0
                assert correction == -raw_change + p * (raw_change // p + 1)
                error = abs(Fraction(correction, p) - phase)
                bound = Fraction(2 * (abs(a) * v + abs(b) * u), p)
                assert error <= bound < min(phase, 1 - phase)
                tested += 1
                shifted += center.denominator != 1
    print("exact height corrections", tested, "nonintegral centers", shifted)


if __name__ == "__main__":
    grids()
    endpoints()
    exact_heights()
