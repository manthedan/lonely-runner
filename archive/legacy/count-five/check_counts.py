"""Rational identities for comparison.md. Python 3.10+, assertions enabled."""

from fractions import Fraction as Q

W = Q(24, 35)
beta = Q(7, 12)
gamma = Q(7, 13)
r = W / 3
r5 = Q(2, 7)
r7 = Q(4, 15)
target = Q(1221, 1000)
cut = Q(8, 15)
edge = Q(6, 49)


def lower(w):
    return 1 - (Q(13, 14) + beta * w) * (1 - w)


def reflected(w):
    return gamma - r / (1 - r * w)


def compare():
    assert Q(3, 2) + Q(1, 84) - beta == Q(13, 14)
    assert beta > r and (beta - r) * cut < r
    assert Q(13, 14) + beta * edge == 1
    assert all(gamma > k / (1 - k) for k in (r, r5, r7))
    assert reflected(edge) >= Q(3, 10) > r
    assert 1 + r - Q(3, 10) * r / 30 > target

    # Both sides are cubic polynomials after clearing the denominator.
    for t in map(Q, (-1, 0, 1, 2)):
        w = t + Q(1, 2)
        bound = 1 + r * (1 - w) + reflected(w) * (lower(w) - r / 30)
        assert 19110000 * (1 - r * w) * (bound - target) == (
            7969 + 105248 * t + 1582900 * t**2 - 1372000 * t**3
        )
    assert cut - Q(1, 2) == Q(1, 30)
    assert 1582900 - Q(1372000, 30) >= 1537000
    assert 105248**2 < 4 * 7969 * 1537000

    assert 1 + gamma * (lower(cut) - beta * cut / 30) == Q(1429, 1170) > target
    assert gamma * (Q(13, 14) + beta * (2 * cut - 1) - beta / 30) > Q(1, 8)
    print("Width comparisons and cubic identity passed")


def counts():
    assert W * target == Q(3663, 4375) > Q(5, 6)
    z = Q(35, 6) - 4 * target
    assert z == Q(356, 375) < 1
    # Above the cut the slope of the lower bound for f is 1/8.
    assert r5 - 4 * (1 - r5) / 8 < 0
    d5 = (1 - r5) * z + r5 * cut
    assert d5 == Q(436, 525)
    assert 1 - Q(4, 5) * d5 == Q(881, 2625) > Q(1, 3)
    assert W * target - Q(4, 5) * d5 == Q(2269, 13125) > Q(1, 6)
    k5 = Q(4, 5) * (1 - r5) - Q(6, 35)
    k7 = Q(6, 7) - Q(4, 35)
    savings = Q(6, 7) * r7
    kw = Q(4, 5) * r5 + savings
    assert (k5, k7, savings, kw) == (Q(2, 5), Q(26, 35), Q(8, 35), Q(16, 35))
    joint = []
    for coeff, offset in [(k7, savings), (k7 - savings, Q(0))]:
        rate = max(k5, Q(3, 2) * coeff)
        assert (2 * W + 4 * rate) / 8 > kw
        joint.append(2 * W * target - kw * cut - rate * z + offset)
    assert joint == [Q(7894, 13125), Q(9166, 13125)]
    assert min(joint) > Q(3, 5)
    print("Four count bounds and both strict stability margins passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    compare()
    counts()
