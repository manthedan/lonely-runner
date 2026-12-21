"""Exact checks of the planar strip weights, resonance bounds and intervals."""

from fractions import Fraction as Q
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def fractional_variance(x):
    r = x % 1
    return r * (1 - r)


def triangle(x):
    return sum((1 - j / x for j in range(1, int(x) + 1)), Q(0))


def triangular_bounds():
    count = 0
    for x in {Q(a, b) for a in range(1, 70) for b in range(1, 13)}:
        value = triangle(x)
        assert value == x / 2 - Q(1, 2) + fractional_variance(x) / (2 * x)
        assert value <= x / 2
        for p in (2, 3, 4, 5, 7, 11, 13):
            assert fractional_variance(x) <= p * fractional_variance(x / p)
            assert value - triangle(x / p) <= (1 - Q(1, p)) * x / 2
            count += 1
    print("Triangular and variance comparisons", count)


def dual(A, B):
    a1 = pow(B, -1, A)
    b1 = (B * a1 - 1) // A
    assert B * a1 - A * b1 == 1
    return a1, b1


def resonances():
    checked = [0, 0, 0]
    for A, B in ((1, 11), (2, 3), (5, 8), (13, 21), (19, 29), (4, 9)):
        a1, b1 = dual(A, B)
        for p in (1, 2, 3, 5, 7):
            for r in (1, 2, 3, 4, 5, 7, 9, 11):
                if gcd(p, r) > 1:
                    continue
                q = p * r
                for H in (Q(7, 3), Q(17, 2), Q(9), Q(31, 4)):
                    U, V = H.as_integer_ratio()
                    scale = q * U * U
                    states = []
                    discarded = 0
                    for k in range(q):
                        for s in range(1, int(H) + 1):
                            a, b = A * k + a1 * s, B * k + b1 * s
                            weight = 2 * V * (U - s * V)
                            if gcd(a, b, p) > 1:
                                discarded += weight
                            else:
                                states.append((a, b, weight))
                    assert discarded * p * p <= scale
                    total = discarded + sum(h for _, _, h in states)
                    assert (1 - 1 / H) * scale <= total <= scale
                    for i in range(-5, 6):
                        for j in range(-5, 6):
                            if not (i or j):
                                continue
                            g = gcd(i, j)
                            d = gcd(r, g)
                            w = sum(h for a, b, h in states if (a * i + b * j) % q == 0)
                            if p == 1:
                                assert w * r <= d * scale
                                checked[0] += 1
                            elif g % p:
                                assert w * q * p <= (p - 1) * d * scale
                                checked[1] += 1
                            else:
                                assert w * q <= p * d * scale
                                checked[2] += 1
    print("Resonances without a prime, primitive and divisible", *checked)


def check_intervals(N, I, J, A, B, c):
    assert I * J >= N and B * J >= A * I
    a1, b1 = dual(A, B)
    H = c * B / I
    rows = {(1, 0), (0, 1)} | {
        (i, j)
        for i in range(-min(2, I), min(2, I) + 1)
        for j in range(1, min(3, J) + 1)
    }
    assert len(rows) <= N
    assert all(i * A + j * B > 0 for i, j in rows)
    m = int(2 * c * N / J)
    n = int(4 * c * N / I)
    tiny = {(i, j) for i in range(-m, m + 1) for j in range(-n, n + 1) if i or j}
    # These smaller intervals use the geometry alone, with no sieve or
    # asymptotic bound on the number of states.
    all_intervals = []
    good = []
    for q in range(N // 2, N):
        if Q(q, N) + 3 * c >= 1:
            continue
        half = c / (q * B * J)
        for k in range(q):
            for s in range(1, int(H) + 1):
                if s >= H or gcd(k, s, q) > 1:
                    continue
                a, b = A * k + a1 * s, B * k + b1 * s
                shift = b // (q * B)
                a -= q * A * shift
                b -= q * B * shift
                x = Q(b, q * B)
                assert 0 <= x < 1
                assert abs(q * A * x - a) + q * A * half <= 2 * c / I
                entry = (x, half, q, a, b)
                all_intervals.append(entry)
                if any((i * a + j * b) % q == 0 for i, j in tiny | rows):
                    continue
                for i, j in rows:
                    v = i * A + j * B
                    phase = (v * x) % 1
                    assert min(phase, 1 - phase) > Q(1, N) + v * half
                good.append(entry)
    assert good
    good.sort()
    for k, (x, h, *_) in enumerate(good):
        y, j, *_ = good[(k + 1) % len(good)]
        assert y + int(k == len(good) - 1) - x > h + j
    # Every intersection of two primitive candidates before filtering
    # yields a nonzero coefficient pair of (6).
    all_intervals.sort()
    both = all_intervals + [
        (x + 1, h, q, a + q * A, b + q * B) for x, h, q, a, b in all_intervals
    ]
    maximum = max(v[1] for v in all_intervals)
    intersections = 0
    for k, (x, h, q, a, b) in enumerate(all_intervals):
        z = k + 1
        while both[z][0] - x <= h + maximum:
            y, j, r, u, v = both[z]
            if y - x <= h + j:
                i1, j1 = q * v - r * b, r * a - q * u
                assert (i1, j1) in tiny
                assert (a * i1 + b * j1) % q == 0
                intersections += 1
            z += 1
    return len(all_intervals), len(good), intersections


def intervals():
    results = [
        check_intervals(*args)
        for args in (
            (36, 12, 3, 1, 1201, Q(1, 20)),
            (40, 5, 8, 3, 607, Q(1, 16)),
            (42, 7, 7, 5, 712, Q(1, 14)),
            (48, 3, 16, 11, 235, Q(1, 16)),
            (50, 10, 5, 17, 617, Q(1, 12)),
            (64, 8, 8, 157, 671, Q(1, 14)),
        )
    ]
    totals = list(map(sum, zip(*results)))
    assert min(totals) > 0
    print("Primitive intervals, surviving intervals and removed intersections", *totals)


if __name__ == "__main__":
    triangular_bounds()
    resonances()
    intervals()
