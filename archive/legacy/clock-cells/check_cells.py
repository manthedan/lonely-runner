"""Exact finite checks of the arithmetic used for clock cells."""

from fractions import Fraction
from itertools import product
from math import gcd


def winner(speeds, clock, center):
    return next((v for v in speeds if (v * clock * center).denominator == 1), None)


def masks_and_centers():
    clocks = (1, 2, 3, 5)
    primes = (2, 3, 5, 7)
    divisor_tests = center_tests = 0
    for subset in range(1, 1 << 7):
        W = [k for k in range(1, 8) if subset & (1 << (k - 1))]
        for v in W:

            def elected(n, W=W, v=v):
                return int(winner(W, 1, Fraction(n, v)) == v)

            rate = Fraction(sum(elected(n) for n in range(v)), v)
            squares = 0
            for p in primes:
                loss = Fraction(
                    sum(elected(n) - elected(p * n) for n in range(v)),
                    v,
                )
                assert loss >= 0
                exact = sum(
                    elected(n) * (1 - p * int(n % p == 0)) for n in range(p * v)
                )
                assert Fraction(exact, p * v) == loss
                squares += loss**2 / (p - 1)
                divisor_tests += 1
            assert squares <= rate * (1 - rate)
            for clock in clocks:
                a = clock * v
                for n in range(-a, 3 * a):
                    d = gcd(n, a)
                    for other in clocks:
                        choice = winner(W, other, Fraction(n, a))
                        eligible = [w for w in W if (other * w) % (a // d) == 0]
                        assert choice == (min(eligible) if eligible else None)
                        if choice:
                            u = other * choice
                            assert (u // (a // d)) * (n // d) == u * Fraction(n, a)
                        center_tests += 1
    print(f"anchor reductions {center_tests}")
    print(f"divisor losses {divisor_tests}")


def translation_orbits():
    truncated = common = 0
    for p, h in product((2, 3, 5, 7, 11), (1, 2, 3)):
        M = 13
        step = p**h
        for exponent in range(h, h + 4):
            for unit in (1, p - 1, p + 1):
                u = unit * p**exponent
                for n in [0, *[p**j for j in range(exponent + 1)]]:
                    # The divisibility of the old numerator can increase
                    # for at most a proportion 1/p of the translates.
                    old = gcd(p**exponent, n)
                    more = sum(
                        gcd(p**exponent, n + l * M * (u // step)) > old
                        for l in range(step)
                    )
                    assert p * more <= step
                    truncated += 1
        for a, b, x, y in product((1, 2, p), (1, 3, p), range(p), range(p)):
            if a % p == b % p == 0:
                continue
            count = sum(
                (x + s * M * a) % p == 0 and (y + s * M * b) % p == 0 for s in range(p)
            )
            assert count == int((a * y - b * x) % p == 0)
            common += 1
    print(f"valuation orbits {truncated}")
    print(f"simultaneous shifts {common}")


def failed_reverse_lift():
    W = [1, 10]
    p = 5
    c = Fraction(1, 2)
    assert winner(W, 1, c) == 10
    assert winner(W, 2, c) == 1
    missed = 0
    for s in range(p):
        preimage = (c + s) / p
        assert winner(W, 1, preimage) == 10
        missed += winner(W, 2, preimage) != 1
    assert missed == 4
    print("missing companion lifts 4")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    masks_and_centers()
    translation_orbits()
    failed_reverse_lift()
