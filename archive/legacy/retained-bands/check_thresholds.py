"""Exact first-failure, boundary and shift estimates for finite cuts."""

from fractions import Fraction
from itertools import product
from math import gcd


def threshold_tests():
    count = 0
    for a, b in ((2, 1), (3, 2), (4, 3)):
        ratio = Fraction(a, b)

        def distribution(j, base, a=a, b=b):
            if j < 1:
                return Fraction(0)
            return 1 - base ** (a**j * b ** (4 - j))

        bases = (Fraction(31, 32), Fraction(29, 30), Fraction(37, 38))
        for deficits in product(range(6), repeat=3):
            fail_sum = before = special = 0
            alive = Fraction(1)
            no_event = Fraction(1)
            for e, base in zip(deficits, bases):
                fail = distribution(e - 2, base)
                boundary = distribution(e - 1, base) - fail
                assert 0 <= fail <= fail + boundary <= 1
                if e >= 3:
                    assert boundary <= (ratio - 1) * fail
                if e == 2:
                    special += boundary
                fail_sum += alive * fail
                before += alive * boundary
                alive *= 1 - fail
                no_event *= 1 - fail - boundary
                assert fail_sum == 1 - alive
                assert alive - no_event <= before
                assert before <= (ratio - 1) * fail_sum + special
                count += 1
    return count


def valuation(n, p):
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def shift_tests():
    laws = caps = 0
    for p in (2, 3, 5, 7):
        for a, b in product(range(5), repeat=2):
            if a >= b:
                continue
            c = a + (b - a + 1) // 2
            assert 2 * (c - a) >= b - a and 2 * (b - c + 1) >= b - a
            u = 3 if p == 2 else 2
            speed = p**b * u
            shift = speed // (p**c)
            changed = 0
            cap = p ** (b - c) * u
            for n in range(speed):
                assert gcd(n, cap) == gcd(n + shift, cap)
                if gcd(n, cap) != gcd(n, speed):
                    changed += 1
                    assert n % (p ** (b - c + 1)) == 0
                caps += 1
            assert changed * p ** (b - c + 1) <= speed
            laws += 1
    return laws, caps


def prefix_tests():
    count = 0
    primes = (2, 3, 5)
    powers = (4, 3, 2)
    G = 2**4 * 3**3 * 5**2
    for thresholds in product(range(1, 5), repeat=3):
        for v in range(1, 121):
            e = [max(0, m - valuation(v, p)) for p, m in zip(primes, powers)]
            q = 1
            seen_failure = seen_boundary = False
            for p, m, a, d in zip(primes, powers, thresholds, e):
                q *= p ** max(m - a, 0)
                seen_failure |= d >= a + 2
                seen_boundary |= d == a + 1
                assert G % q == 0
                denominator = q // gcd(q, v)
                if seen_failure:
                    assert any(denominator % (r * r) == 0 for r in primes)
                elif seen_boundary:
                    assert denominator > 1
                else:
                    assert denominator == 1
                count += 1
    return count


if __name__ == "__main__":
    print(threshold_tests(), "exact first-failure prefixes")
    laws, caps = shift_tests()
    print(laws, "one-prime gaps and", caps, "numerator comparisons")
    print(prefix_tests(), "mixed prime threshold prefixes")
