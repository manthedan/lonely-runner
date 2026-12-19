"""Test the same-point covariance contribution and the dyadic divisor bound."""

from fractions import Fraction
from math import gcd, lcm


def overlap(d, e, r, b, x, t, u):
    period = lcm(d, e)
    classes = sum(i % d == r and i % e == b for i in range(period))
    assert classes == int((r - b) % gcd(d, e) == 0)
    # q/x is the radius. Endpoints on the mesh of denominator x.
    left = max(x * t - d, x * u - e)
    right = min(x * t + d, x * u + e)
    exact = sum(1 for m in range(x * t - d, x * t + d) if x * u - e <= m < x * u + e)
    observed = Fraction(exact * classes, x * period)
    predicted = (
        Fraction(max(0, right - left), x * period) if (r - b) % gcd(d, e) == 0 else 0
    )
    assert observed == predicted
    assert observed <= Fraction(2 * gcd(d, e), x * max(d, e))
    if t == u and classes:
        assert observed == Fraction(2 * gcd(d, e), x * max(d, e))
    return observed > 0


def main():
    tests = positive = 0
    for d in range(1, 14):
        for e in range(1, 14):
            for r in range(d):
                for b in range(e):
                    for x in (1, 3, 7):
                        for t, u in ((0, 0), (1, 2), (-1, 3)):
                            positive += overlap(d, e, r, b, x, t, u)
                            tests += 1
    bounds = 0
    for m in range(1, 141):
        raw = sum(
            gcd(d, e) for d in range(m + 1, 2 * m + 1) for e in range(m + 1, 2 * m + 1)
        )
        bound = sum(j * (2 * m // j) ** 2 for j in range(1, 2 * m + 1))
        assert raw <= bound
        bounds += 1
    print("overlaps", tests, "positive", positive, "divisor bounds", bounds)


if __name__ == "__main__":
    main()
