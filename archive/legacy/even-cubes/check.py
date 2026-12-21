"""Rational tests for the estimates on odd totals at even orders."""

from fractions import Fraction as F
from itertools import product
from math import isqrt, prod

if not __debug__:
    raise RuntimeError("Enable assertions.")


def profile_checks():
    # An upper bound for every product in (5), including the empty one.
    a, b = F(101, 132), F(79, 132)

    def step(k):
        return ((1 - b) / (1 - a)) * (b / a) ** k

    assert a > b > 0 and step(2) > 1 > step(3)
    assert a**3 - b**3 == F(24421, 104544) < F(".234")
    empty = F(".899") - F(".234")
    assert 1 - empty * F(8, 15) < F(".65")
    assert 1 - empty * F(2, 3) < F(".56")
    # In (9) take the coefficient of F_0 through its entire range.
    assert F(7, 6) * F(1, 5) < F(1, 4)
    assert F(8, 7) - F(8, 11) > F(".35")
    assert F(6, 5) - F(4, 5) < F(".44")
    for r in (F(0), F(1, 5)):
        for q in (F(0), r):
            upper = F(".65") * F(4, 11) + (F(8, 7) - F(8, 11)) * q + F(".35") * (r - q)
            assert upper < F(1, 3)
    for r in (F(0), F(1, 25)):
        for q in (F(0), r):
            unshared = F(".56") * F(2, 5) + F(2, 5) * q + F(".44") * (F(1, 5) + r - q)
            shared = F(6, 5) * (F(1, 5) + q) + F(".06") * F(2, 5) + F(".44") * (r - q)
            assert max(unshared, shared) < F(1, 3)
    print("Projection and profile inequalities passed.")


def reciprocal_checks():
    k = 10000
    ps = [p for p in range(7, k + 1) if all(p % j for j in range(2, isqrt(p) + 1))]
    mean = prod(1 + F(1, p * (p - 1)) for p in ps) * F(k, k - 1)
    assert mean < F("1.058")
    head = (7, 11, 13, 17, 19, 23)
    assert tuple(ps[:6]) == head and ps[6] == 29
    t = F(".00852")
    assert sum(F(1, p * p) for p in ps[6:]) + F(1, k) < t
    for c, lower in [(F(1, 5), F(".95")), (F(1, 25), F(".48"))]:
        mass = weight = F(0)
        for bits in product((0, 1), repeat=6):
            w = prod(F(1 if b else p - 1, p) for p, b in zip(head, bits))
            weight += w
            h = c - sum(F(b, p) for b, p in zip(bits, head))
            upper = term = F(1)
            for j in range(5):
                if h <= F(j, 29):
                    break
                term *= t / (h - F(j, 29))
                upper = min(upper, term)
            mass += w * (1 - upper)
        assert weight == 1 and mass > lower
        print("64 cases at", c, "give probability above", lower)
    tail7 = F(1, 7**5) + F(1, 4 * 7**4)
    assert F(2, 5) * (F(".95") - tail7) > F(1, 3)
    fifths = F(4, 3) * (F(1, 5**5) + F(1, 4 * 5**4))
    assert fifths < F(".001")
    integral = (
        F(21, 20) * F("1.058") - F(4, 5) * F(".95") - F(1, 4) * F(".48") + F(".001")
    )
    assert integral < F(".24") < F(1, 4)
    print("The weighted integral is less than 0.24.")


if __name__ == "__main__":
    profile_checks()
    reciprocal_checks()
