"""Exact finite checks for the phase kernel and the cost of removing directions."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Use assertions.")


def norm(a, q):
    return min(a % q, -a % q)


def kernel(stats):
    # Test the two squared geometric sums of width two, with anchor phases
    # including nonzero sixths. The surviving cosine values are half-integers.
    cos2 = [2, 1, -1, -2, -1, 1]
    for m in range(3, 14):
        for u, v in combinations(range(1, m), 2):
            relations = [
                (a, b, c)
                for a, b, c in product(range(-4, 5), repeat=3)
                if abs(a) + abs(b) + abs(c) <= 4 and u * a + v * b + m * c == 0
            ]
            modes = Counter()
            for x, y, r, s in product(range(2), repeat=4):
                a, b = x - y, r - s
                c, z = divmod(-u * a - v * b, m)
                if not z:
                    assert (a, b, c) in relations
                    modes[a, b, c] += 1
            for i, j, k in product(range(6), repeat=3):
                if any(norm(a * i + b * j + c * k, 6) > 1 for a, b, c in relations):
                    continue
                stats["accepted phase triples"] += 1
                total = sum(
                    mult * cos2[(a * i + b * j + c * k) % 6]
                    for (a, b, c), mult in modes.items()
                )
                assert total >= sum(modes.values())
                stats["strict cosine loss"] += total < 2 * sum(modes.values())
                # Directly count terms after the anchor sum over m points.
                direct = 0
                for x, y, r, s in product(range(2), repeat=4):
                    a, b = x - y, r - s
                    t = (a * u + b * v) * k - (a * i + b * j) * m
                    if (a * u + b * v) % m == 0:
                        assert t % m == 0
                        direct += cos2[t // m % 6]
                assert total == direct
                # Intersection of the translated residual balls through
                # the actual cyclic differences, including repeated returns.
                e1 = [norm(u * (6 * t + k) - i * m, 6 * m) for t in range(m)]
                e2 = [norm(v * (6 * t + k) - j * m, 6 * m) for t in range(m)]
                offsets = [t for t in range(m) if e1[t] ** 2 + e2[t] ** 2 <= m * m]
                if offsets:
                    for t in offsets:
                        w = t - offsets[0]
                        assert norm(u * w, m) ** 2 + norm(v * w, m) ** 2 <= F(m * m, 9)
                        stats["translated residuals"] += 1


def interval_overlap(a, b, shift):
    return max(0, min(a, b + shift) - max(-a, -b + shift))


def boundary(stats):
    # Common units of 1/(NHvw), center differences in multiples of NHg.
    for n in (4, 7, 11):
        for h in (3 * n, 6 * n, 12 * n):
            for v, w in product(range(1, 72), repeat=2):
                g = gcd(v, w)
                if 2 * max(v, w) <= g * h:
                    continue
                step = n * h * g
                a, b = n * w, h * v
                stop = (h * w + a + b) // step + 1
                total = g * sum(
                    interval_overlap(a, b, sign * h * w + k * step)
                    for sign in (1, -1)
                    for k in range(-stop, stop + 1)
                )
                assert total <= 24 * v * w
                stats["cross pairs"] += 1
                stats["nonempty boundary overlaps"] += bool(total)
                if max(v, w) <= 16:
                    direct = sum(
                        interval_overlap(
                            a, b, sign * h * w + n * h * (w * i - v * j + shift * v * w)
                        )
                        for i in range(v)
                        for j in range(w)
                        for shift in (-1, 0, 1)
                        for sign in (1, -1)
                    )
                    assert direct == total
                    stats["explicit center enumerations"] += 1


def miss(labels, n):
    intervals = []
    for v in labels:
        for j in range(v + 1):
            intervals.append((max(0, F(n * j - 1, n * v)), min(1, F(n * j + 1, n * v))))
    missing = end = 0
    for a, b in sorted(intervals):
        missing += max(0, a - end)
        end = max(end, b)
    return missing + 1 - end


def deletion(stats):
    for n in (8, 9, 10):
        h = 24 * n
        for keep in ((1, 3, 4, 5, 6, 7), (1, 2, 3, 4, 5, 6)):
            p = miss(keep, n)
            # v -> 0 on keep and v -> v/m on remove is realized to 1/h
            # by x -> x/m. Mixed relations shorter than h preserve it.
            m = max(keep) * h + 1
            for remove in ((m,), (m, 2 * m)):
                r = len(remove)
                p0 = miss(keep + remove, n)
                assert (1 - F(2 * r, n) - F(2 * r, h)) * p <= p0 + F(24 * r, h)
                stats["line removals"] += 1


if __name__ == "__main__":
    stats = Counter()
    kernel(stats)
    boundary(stats)
    deletion(stats)
    assert min(stats.values()) > 0
    for key in sorted(stats):
        print(key, stats[key])
