"""Check a.e. local covering inequality and quadratic minors in exact arithmetic."""

from fractions import Fraction
from itertools import combinations, pairwise
from random import Random


def length(left, right, bound=1):
    return max(0, min(right, bound) - max(left, -bound))


def coverage(intervals, bound, r):
    current, value = -bound, 0
    for start, stop in sorted((s - a * r, s + a * r) for s, a in intervals):
        value += max(0, min(stop, bound) - max(start, current))
        current = max(current, stop)
    return value


def verify(intervals, lam):
    R = 2 + 2 * lam
    endpoints = {(s, a * i) for s, a in intervals for i in (-1, 1)}
    endpoints.update((s, i * max(0, a - lam)) for s, a in intervals for i in (-1, 1))
    endpoints.update((s, 0) for s in [-1, 1, -R, R])
    critical = {Fraction(1), Fraction(2)}
    for (s, a), (t, c) in combinations(endpoints, 2):
        if c != a:
            r = Fraction(s - t, c - a)
            if 1 < r < 2:
                critical.add(r)
    # Between events both the covered length and the total charge are affine.
    # Use the interior eligibility test at both one-sided limits.
    cuts = sorted(critical)
    total = 0
    for l, h in pairwise(cuts):
        r = (l + h) / 2
        derivative = (coverage(intervals, R, h) - coverage(intervals, R, l)) / (h - l)
        assert derivative >= 0
        for x in (l, h):
            charge = x * derivative
            for s, a in intervals:
                cap = x * max(0, a - lam)
                charge += length(s - cap, s + cap)
                for t, c in intervals:
                    if s < t and r * abs(a - c) <= t - s <= r * (a + c):
                        charge += length(s + cap, t - x * max(0, c - lam))
            assert coverage(intervals, 1, x) <= charge
            total += 1
    return total


def minors(a, b, c):
    def D(x, y):
        return (y - x) * (x * y - 1)

    u, v, w = D(b, c), -D(a, c), D(a, b)
    assert u + v + w == (b - a) * (c - b) * (c - a)
    assert u + v == (b - a) * (c * (c - a - b) + 1)
    assert all((u, v, w, u + v, u + w, v + w, u + v + w))
    assert a * u + b * v + c * w == 0
    assert (a * a + 1) * u + (b * b + 1) * v + (c * c + 1) * w == 0


def boxes():
    count = 0
    for Q in range(2, 22):
        L = 5 * Q**3
        for q in range(Q, 2 * Q):
            for z in (-L, -L + 1, -1, 0, 1, L - 1, L):
                good = [y for y in range(-L // Q**2, L // Q**2 + 1) if (z - y) % q == 0]
                if not good or len(good) < L // (2 * Q**3):
                    raise ArithmeticError(("congruence", L, q, z))
                for y in good:
                    x = (z - (q * q + 1) * y) // q
                    if abs(x) * Q > 6 * L or q * x + (q * q + 1) * y != z:
                        raise ArithmeticError(("images", x, y, z))
                    count += 1
    print(count, "fixed-coordinate solution tests")


def main():
    boxes()
    rng = Random(71934)
    counts = 0
    for trial in range(240):
        lam = Fraction(rng.randrange(1, 13), 4)
        pairs = [
            (Fraction(rng.randrange(-18, 19), 4), Fraction(rng.randrange(1, 15), 3))
            for _ in range(rng.randrange(1, 8))
        ]
        if trial % 2 == 0:
            a = Fraction(10 ** (trial % 18))
            pairs.append((a + Fraction(rng.randrange(-6, 7), 3), a))
        if trial % 7 == 0:
            pairs.append(pairs[0])
        counts += verify(pairs, lam)
    print(counts, "one-sided endpoint inequalities")
    n = 0
    for t in combinations(range(2, 41), 3):
        minors(*t)
        n += 1
    print(n, "unbalanced integer minors")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
