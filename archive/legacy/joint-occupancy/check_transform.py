"""Compatible affine transformations and finite averaging bounds."""

from fractions import Fraction
from itertools import product
from math import gcd, lcm


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def scale(q, a):
    return tuple(q * x for x in a)


def transforms():
    tested = 0
    qset = [
        Fraction(2) ** i * Fraction(3) ** j for i in range(-2, 3) for j in range(-2, 3)
    ]
    fixed = [(Fraction(1, 6), Fraction(-2, 5)), (Fraction(7, 3), Fraction(1, 2))]
    for q in qset:
        for c in fixed:
            delta = scale(1 / q, c)
            for t in product(range(-2, 3), repeat=2):
                for b in product(range(-1, 2), repeat=2):
                    assert add(scale(q, add(t, b)), c) == scale(
                        q, add(t, add(b, delta))
                    )
                    tested += 1
    levels = [scale(1 / q, c) for q in qset for c in fixed]
    denom = lcm(*(v.denominator for row in levels for v in row))
    comparisons = 0
    for row in levels:
        steps = tuple(int(x * denom) for x in row)
        assert tuple(Fraction(n, denom) for n in steps) == row
        for width in (3, 17, 125, 1001):
            overlap = max(0, width - abs(steps[0])) * max(0, width - abs(steps[1]))
            assert width**2 - overlap <= width * sum(map(abs, steps))
            comparisons += 1
    for r in (Fraction(2), Fraction(3, 2), Fraction(1, 6), Fraction(9, 2)):
        union = {q * r for q in qset}
        keep = len(union.intersection(qset))
        assert keep == (5 - abs(exponent(r, 2))) * (5 - abs(exponent(r, 3)))
        comparisons += 1
    return tested, comparisons


def exponent(q, p):
    a, b = q.numerator, q.denominator
    out = 0
    while a % p == 0:
        a //= p
        out += 1
    while b % p == 0:
        b //= p
        out -= 1
    return out


def residue_gate():
    tested = 0
    for p in (2, 3, 5):
        for k in (1, 2, 3):
            d = p**k
            for unit in range(1, 8):
                if gcd(p, unit) != 1:
                    continue
                for numerator in range(-d, 2 * d):
                    # A nonintegral a cannot be moved to dZ_p by integral shifts.
                    a = Fraction(numerator, p)
                    for r in range(d):
                        shifted = (a - r * unit) / d
                        integral = shifted.denominator % p != 0
                        predicted = (
                            a.denominator % p != 0
                            and (int(a) * pow(unit, -1, d) - r) % d == 0
                        )
                        assert integral == predicted
                        tested += 1
    return tested


if __name__ == "__main__":
    n, k = transforms()
    print("affine identities", n, "finite box comparisons", k)
    print("residue gate tests", residue_gate())
