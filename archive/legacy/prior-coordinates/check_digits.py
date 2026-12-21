"""Shared centers and unconditional masses of predicted finite-prime digits."""

from collections import Counter
from fractions import Fraction
from math import gcd


def power(p, a):
    return Fraction(p) ** a


def exponent(v, p):
    n = 0
    while v % p == 0:
        v //= p
        n += 1
    return n


def shared():
    cases = 0
    for p in (2, 3, 5):
        for m in range(-2, 4):
            for v in range(1, 17):
                for w in range(v + 1, 18):
                    d = gcd(v, w)
                    for j in range(d):
                        z = Fraction(j, d)
                        for beta in range(3):
                            a = v * (beta - z)
                            b = w * (beta - z)
                            assert a.denominator == b.denominator == 1
                            assert a / (v * power(p, -m)) == b / (w * power(p, -m))
                            assert a / (v * power(p, -m)) == power(p, m) * (beta - z)
                            cases += 1
    return cases


def probabilities():
    cases = 0
    for p in (2, 3, 5):
        for v in range(1, 19):
            for diff in range(-2, 3):
                for k in range(1, 4):
                    d = p ** max(0, k + diff)
                    unit = v // p ** exponent(v, p)
                    assert gcd(unit, p) == 1
                    # a_p is Haar. Reading it mod d suffices for the
                    # target class after multiplication by p^-diff / unit.
                    if d == 1:
                        classes = Counter({0: 1})
                    else:
                        inv = pow(unit, -1, d)
                        classes = Counter((a * inv) % d for a in range(d))
                    assert len(classes) == d
                    for count in classes.values():
                        assert Fraction(count, d) <= power(p, abs(diff) - k)
                        cases += 1
    return cases


if __name__ == "__main__":
    print("common coordinates", shared(), "digit class masses", probabilities())
