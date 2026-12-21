"""Finite checks for the cap, gcd majorant and weighted determinant transfer."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, pairwise, product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def divisors(q):
    return tuple(i for i in range(1, q + 1) if q % i == 0)


def masks(labels, cutoff):
    coefficients = {}
    exact = excess = 0
    for v in labels:
        bs = {}
        for d in divisors(v):
            winning = all((d * w) % v for w in labels if w < v)
            bs[d] = int(winning) - sum(b for j, b in bs.items() if d % j == 0)
        cs = Counter()
        for d, e in product(bs, repeat=2):
            if max(d, e) <= cutoff:
                cs[lcm(d, e)] += bs[d] * bs[e]
        coefficients[v] = [(a, c) for a, c in cs.items() if c]
        total = 0
        for m in range(v):
            center = F(m, v)
            old = min(w for w in labels if (center * w).denominator == 1)
            value = sum(c for a, c in cs.items() if m % a == 0)
            assert value >= (v == old)
            assert (
                value
                == sum(b for d, b in bs.items() if d <= cutoff and m % d == 0) ** 2
            )
            if gcd(m, v) <= cutoff or v == old:
                assert value == (v == old)
            total += value
            exact += value == (v == old)
            excess += value > (v == old)
        assert F(total, v) == sum(F(c, a) for a, c in cs.items())
    return coefficients, exact, excess


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


def weight(a):
    return prod(1 + int(v % p == 0) for v, p in zip(a, (5, 7, 11)))


@cache
def primitive(v):
    d = gcd(*v)
    return tuple(x // d for x in v)


def sweep(labels, n, cs):
    """Direct integral by interval endpoints and rational centers."""
    points = {F(0), F(1)}
    for v in labels:
        for m in range(v):
            for s in (-1, 1):
                points.add(F(m * n + s, v * n) % 1)
    points = sorted(points)
    counts = Counter()
    tested = active = loads = clipped = 0
    for left, right in pairwise(points):
        t = (left + right) / 2
        hits = []
        winners = set()
        for v in labels:
            m = round(t * v)
            if abs(t * v - m) * n < 1:
                val = sum(c for a, c in cs[v] if m % a == 0)
                hits.append((v, m, val))
                winners.add(F(m, v) % 1)
        x = len(winners)
        if x >= 3:
            cap = min(F(8, x - 2), F(1))
            assert cap * x * (x - 1) * (x - 2) == x * (x - 1) * min(8, x - 2)
            assert cap * (x - 2) <= 8
            loads += 1
            clipped += cap < 1
        for triple in combinations(hits, 3):
            v, m, val = zip(*triple)
            a = cross(primitive(v), m)
            if 0 in a:
                continue
            tested += 1
            active += weight(a) != 1 and prod(val) > 0
            counts[v] += (right - left) * prod(val) * weight(a)
    return counts, (len(points) - 1, tested, active, loads, clipped)


def egcd(a, b):
    if b == 0:
        return 1, 0
    a1, b1 = egcd(b, a % b)
    return b1, a1 - (a // b) * b1


def integral(v, d, n):
    """Contribution from the determinant lattice after speed division."""
    y = tuple(x // a for x, a in zip(v, d))
    w = primitive(y)
    g = gcd(*y)
    g0 = gcd(*v)
    assert not g0 % g and not lcm(*d) % (g0 // g)
    a, b = egcd(w[0], w[1])
    c, e = egcd(gcd(*w[:2]), w[2])
    u = (a * c, b * c, e)
    assert sum(i * j for i, j in zip(u, w)) == 1
    total = F(0)
    checked = weighted = 0
    b0 = (w[1] // d[2] + w[2] // d[1] + 2) // n
    b1 = (w[0] // d[2] + w[2] // d[0] + 2) // n
    for x in range(1, b0 + 1):
        for z in range(-b1, b1 + 1):
            third, rem = divmod(-w[0] * x - w[1] * z, w[2])
            if rem or not third or not z:
                continue
            coeff = (x, z, third)
            m = cross(coeff, u)
            assert cross(w, m) == coeff
            raw = cross(primitive(v), tuple(i * j for i, j in zip(d, m)))
            assert weight(raw) == weight(coeff)
            for i in range(3):
                assert raw[i] * g0 == coeff[i] * g * d[i - 1] * d[i - 2]
            checked += 1
            lo = max(F(n * a * j - 1, n * x) for a, j, x in zip(d, m, v))
            hi = min(F(n * a * j + 1, n * x) for a, j, x in zip(d, m, v))
            if hi > lo:
                # Include the opposite determinant with equal length.
                total += 2 * (hi - lo) * weight(coeff) * g
                weighted += weight(coeff) > 1
    return total, checked, weighted


def verify(labels, n, cutoff):
    cs, exact, excess = masks(labels, cutoff)
    actual, stats = sweep(labels, n, cs)
    checked = weighted = triples = 0
    for v in combinations(labels, 3):
        result = F(0)
        for terms in product(*(cs[x] for x in v)):
            d, c = zip(*terms)
            subtotal, tested, count = integral(v, d, n)
            checked += tested
            weighted += count
            result += prod(c) * subtotal
        assert result == actual[v]
        triples += 1
    print("Exact and excess marks", exact, excess)
    print("Cells, triples, marked triples, cap tests, clipped cells", *stats)
    print(
        "Label triples, positive-first determinants, marked overlaps",
        triples,
        checked,
        weighted,
    )


if __name__ == "__main__":
    verify((4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 22, 24, 30), 4, 3)
    verify((6, 8, 9, 10, 12, 16, 18, 20, 21, 24, 25, 27, 30, 36), 6, 4)
    verify(tuple(range(5, 23)), 3, 4)
