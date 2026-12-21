"""Exact thresholds and support calculations for simultaneous lifts."""

from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Assertions required.")


def W(k):
    density = sum(
        (-1) ** i * comb(k, i) * (F(k, 2) - i) ** (k - 1) for i in range(k // 2 + 1)
    ) / factorial(k - 1)
    return (k - 1 / density) / 2


def endpoints():
    f6 = F(1843278661, 619634649)
    f7 = F(2481544970831731, 879752233213599)
    f8 = F("2.7183")
    for d, k, A, f in [
        (4, 7, F(92720237, 118681920), f6),
        (5, 8, F(90810695595467, 129884160000000), f7),
        (6, 10, F("0.9261"), f8),
    ]:
        assert W(k) > A
        p = d + 2
        assert p / W(p) < f
        assert 2 + F(1, k - d) < f
        bound = (k - (2 + F(1, k - d)) * A) / (W(k) - A)
        assert bound <= f
        print(k, "positions", bound)
    c6 = F(611844975235, 205569990094)
    c7 = F(56309911777265, 19901404710906)
    c8 = F(296633, 108417)
    U = F("2.70")
    assert F("2.672") < U < f8 < c8 < f7 < c7 < f6 < c6 < 3
    A = f6 + f7
    C = A + f8
    assert 6 > A and 5 < c6 + c7 and 4 > c6
    scores = [
        6 + A - 4 * U + (6 - A) * (1 - U / c8),
        6 + c6 + c7 - 4 * U + (5 - c6 - c7) * (1 - U / c8),
        6 + c6 - 3 * U + (4 - c6) * (1 - U / c6),
        9 - 3 * U,
    ]
    assert (c6 + c7 - 5) / c8 < 4
    assert max(scores) < 1
    print("Short schedule margin", 1 - max(scores))
    b0 = (5 + C) / 5
    b = F("2.7027")
    assert 5 / (C - 7) < F("3.303")
    t = F(".000208")
    assert 0 < F("3.303") * (b0 - b) < t < F(".000225")
    assert (5 + A + 69 * t) / 4 < b
    assert (5 + F("2.708") + A + 41 * t) / 5 < b
    print("Slope", 5 / (C - 7))
    print("Weighted cutoff", b)


def can_insert(known, x, p, hole):
    return any(
        sum(y < x for y in items) != hole for items in combinations(known, p - 1)
    )


def supports():
    cases = 0
    for d in range(5, 8):
        p = d + 2
        n = d + 4
        a = p + (d != 7)
        for s in range(5, d + 1):
            for slots in combinations(range(a), s):
                W = {i + j for i in slots for j in range(n - a + 1)}
                if len(W) >= s + 3:
                    continue
                initial = set(W)
                extra = None
                interval = max(W) - min(W) + 1 == len(W)
                if len(W) < p and not (len(W) == p - 1 and interval):
                    assert s < d and len(W) >= p - 2
                    if len(W) == p - 2:
                        assert interval
                        extra = min(W) - 1 if min(W) > 0 else max(W) + 1
                    else:
                        extra = min(set(range(n)) - W)
                    assert extra not in W and extra in range(n)
                    initial.add(extra)
                for hole in [-1, *range(1, p - 1)]:
                    known = set(initial)
                    while len(known) < n:
                        x = next(
                            y
                            for y in range(n)
                            if y not in known and can_insert(known, y, p, hole)
                        )
                        known.add(x)
                    known.discard(extra)
                    assert len(known) >= n - 1
                    cases += 1
    print("Extensions with a deficient union", cases)


if __name__ == "__main__":
    endpoints()
    supports()
