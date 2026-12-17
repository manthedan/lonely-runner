"""Exact illustrations for the scale theorem. The asymptotic argument is analytic."""

from collections import Counter
from fractions import Fraction
from math import factorial, gcd
from random import Random


def determinants():
    checks = 0
    for v in range(1, 41):
        for w in range(1, 41):
            g = gcd(v, w)
            a, b = v // g, w // g
            z = pow(a, -1, b)
            u = (a * z - 1) // b
            rows = Counter(
                ((a * n - b * m) % (g * a * b), gcd(m, v), gcd(n, w))
                for m in range(v) for n in range(w)
            )
            for d in range(g * a * b):
                for k in range(g):
                    m, n = (u * d + a * k) % v, (z * d + b * k) % w
                    key = (d, gcd(m, v), gcd(n, w))
                    assert rows[key] > 0
                    rows[key] -= 1
                    checks += 1
            assert not any(rows.values())
    print(f"Checked {checks} determinant and gcd records")


def clipping():
    count = 0
    # In units of half lengths, the two endpoints are A-h and A+h.
    for a in range(1, 81):
        for b in range(1, 81):
            for limit in range(82):
                x, y = min(a, limit), min(b, limit)
                shift = a + b - x - y
                lo = max(0, abs(a - b) - shift)
                hi = max(0, a + b - shift)
                assert (lo, hi) == (abs(x - y), x + y)
                assert hi**2 - lo**2 == 4 * x * y
                count += 1
    print(f"Checked {count} common clipping integrals")


def intersection(arcs, test):
    """Length of the intersection of a union with disjoint test intervals."""
    last = -1
    answer = 0
    for a, b in sorted(arcs):
        a = max(a, last)
        if a < b:
            answer += sum(max(0, min(b, d) - max(a, c)) for c, d in test)
        last = max(last, b)
    return answer


def wrapped(arcs, size):
    for a, b in arcs:
        for t in (-size, 0, size):
            left, right = max(a + t, 0), min(b + t, size)
            if left < right:
                yield left, right


def chains():
    rng = Random(7053)
    unit, count = 128, 251
    size = unit * count
    # Centers, left endpoints, right endpoints and test boundaries have
    # disjoint residues, with endpoints separated even at different labels.
    for case in range(2000):
        centers = sorted(
            (unit * x, unit * rng.randrange(0, 41) + i + 1)
            for i, x in enumerate(rng.sample(range(count), 1 + case % 31))
        )
        points = sorted(unit * x + 48 for x in rng.sample(range(count), 2 * (case % 5)))
        test = list(zip(points[::2], points[1::2])) or [(0, size)]
        big = 4 * size

        def covered(s, big=big, centers=centers, test=test):
            arcs = ((big * x - s * r, big * x + s * r) for x, r in centers)
            return intersection(wrapped(arcs, big * size), [(big * a, big * b) for a, b in test])

        # Integer separations ensure that the derivative at 1 is exact.
        area, rem = divmod(covered(big), big)
        assert rem == 0
        deriv, rem = divmod(covered(big + 1) - covered(big - 1), 2)
        assert rem == 0

        def distance(x, y):
            return min(abs(x - y), size - abs(x - y))

        kept = [(x, r) for x, r in centers
                if all(distance(x, y) + r > h for y, h in centers if x != y)]
        assert kept
        spans = []
        off = 0
        for (x, r), (y, h) in zip(kept, kept[1:] + [(kept[0][0] + size, kept[0][1])]):
            assert y - x > abs(r - h)
            if y - x < r + h:
                spans.append((x, y))
            else:
                for a, b, e in ((x, x + r, x + r), (y - h, y, y - h)):
                    off += intersection(wrapped([(a, b)], size), test)
                    if any(c <= e % size < d for c, d in test):
                        off -= b - a
        overlap = intersection(wrapped(spans, size), test)
        assert area - deriv == overlap + off
        assert abs(off) <= len(points) * max(r for _, r in centers)
        limit = rng.randrange(42 * unit)
        end_cost = sum(
            intersection(wrapped([(x - z, x + z)], size), test)
            for x, r in centers if (z := max(r - limit, 0))
        )
        pair_cost = sum(
            max(0, d - max(r - limit, 0) - max(h - limit, 0))
            for x, r in centers for y, h in centers
            if x != y and abs(r - h) < (d := (y - x) % size) < r + h
        )
        assert overlap <= end_cost + pair_cost
    print("Checked 2000 circular chains, derivatives and boundary errors")


def constants():
    t = Fraction(203, 500)
    assert sum(t**k / factorial(k) for k in range(5)) > Fraction(3, 2)
    u = Fraction(3, 50)
    margin = Fraction(1, 2) - (1 - u) * t + u**2 / 2 - 2 * u
    assert margin > 0
    print(f"Majority contradiction margin exceeds {margin}")


if __name__ == "__main__":
    determinants()
    clipping()
    chains()
    constants()
