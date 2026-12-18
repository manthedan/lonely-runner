"""Exact finite checks for the return-grid argument."""

from collections import Counter
from fractions import Fraction as F
from math import factorial, gcd, lcm

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def exposure():
    count = 0
    for p in range(2, 14):
        base = factorial(p)
        for j in range(p + 1):
            x = base**j
            for d in range(1, 81):
                den = x * d
                residual = [den // gcd(den, base**i) for i in range(1, p + 1)]
                bad = [i for i, q in enumerate(residual, 1) if 1 < q <= p]
                assert len(bad) <= 1
                if bad and bad[0] < p:
                    assert residual[bad[0]] == 1
                count += 1
    print("Factorial denominator tests", count)


def numerators():
    times = window = 0
    for s in range(2, 49):
        for v in range(1, 81):
            a = v // gcd(v, s)
            q = s // gcd(v, s)
            for n in range(-v, v + 1):
                y, h = divmod(n * q, a)
                z = F(h, a)
                k, c = z.denominator, z.numerator
                d = a // k
                assert F(y + z, s) == F(n, v)
                assert (k * y + c) % q == 0
                assert gcd(k, q) == 1
                assert d == gcd(n, a) and gcd(n, v) % d == 0
                times += 1
                if q > 5 and d <= 3:
                    for rate in (F(3, 8), F(2, 3), F(1)):
                        # Choose a point with N'|u-z| = rate*q/a.
                        height = k * rate * q / a
                        assert height <= q <= 9 * height
                        window += 1
    print("Lifted center identities", times)
    print("Divisor-window tests", window)


def conditional_counts():
    checks = 0
    for s in (8, 12, 30, 60, 72, 120, 180, 210):
        for k in range(1, 15):
            for c in range(-k, k + 1):
                if gcd(k, c) > 1:
                    continue
                candidates = [
                    q for q in range(2, s + 1) if s % q == 0 and gcd(k, q) == 1
                ]
                period = lcm(*candidates)
                counts = Counter((k * y + c) % period for y in range(s))
                assert len(counts) == period and set(counts.values()) == {s // period}
                for scale in (2, 3, 5, 7, 10):
                    qs = [q for q in candidates if scale <= q <= 2 * scale]
                    actual = F(
                        sum(any((k * y + c) % q == 0 for q in qs) for y in range(s)), s
                    )
                    predicted = F(
                        sum(any(i % q == 0 for q in qs) for i in range(period)), period
                    )
                    assert actual == predicted
                    checks += 1
    print("Conditional divisor probabilities", checks)


def contractions():
    checks = 0
    for n in range(10, 26):
        for v in range(1, n + 1):
            for i in range(2 * v + 2):
                shift = F(i, n * v)
                half = F(1, n * v)
                theta = max(0, 1 - n * v * shift / 2)
                assert max(0, 2 * half - shift) == 2 * half * theta
                assert 2 * theta / n == F(2, n) - min(v * shift, F(2, n))
                for length in range(1, 8):
                    rounded = F(-(-theta * length // 1), length)
                    assert theta <= rounded < theta + F(1, length)
                    if rounded:
                        new = n // rounded
                        assert rounded / n <= F(1, new) <= rounded / n + F(1, n * n)
                checks += 1
    print("Radial contractions and roundings", checks)


def seventeen():
    delta = F(46, 100000)
    base = F(945, 10000)
    x = F(1, 2) - base
    assert sum(x**k / factorial(k) for k in range(6)) > F(3, 2)
    bound = 0
    for k in range(1, 17):
        coeff = max(F(25, 4), F(25 * k * k, 4 * (5 * k - 4)))
        bound += 2 * (17 - k) * coeff
    assert 20 * delta < 1
    assert bound < 2590 and 2590 * delta < 2 * (17 * base - 1)
    print("Seventeen-time multiplier", bound)
    print("Certified slack after rounding", 2 * (17 * base - 1) - 2590 * delta)


if __name__ == "__main__":
    exposure()
    numerators()
    conditional_counts()
    contractions()
    seventeen()
