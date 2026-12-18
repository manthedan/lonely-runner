"""Check the facet lemma in cyclic overlattices and the projected-height identity."""

from fractions import Fraction
from itertools import product
from math import gcd


def facet_lattices(n):
    """Distinct cyclic overlattices of index n in coordinates scaled by n."""
    lattices = set()
    for i, j in product(range(n), repeat=2):
        if gcd(i, j, n) == 1:
            lattices.add(frozenset((k * i % n, k * j % n) for k in range(n)))
    for lattice in lattices:
        assert len(lattice) == n
        yield [
            (s, t)
            for i, j in lattice
            for s, t in product((i, i + n), (j, j + n))
            if s or t
        ]


def facets():
    systems = unique = several = 0
    den = 8
    for index in range(2, 14):
        n = index * den
        for points in facet_lattices(index):
            sites = [(s * den, t * den) for s, t in points]
            for c in range(index, n, index):
                for a, b in product(range(n - c + index, n + 1, index), repeat=2):
                    # Both coordinate reaches exceed one. A and B may equal one.
                    hits = [
                        (s, t)
                        for s, t in sites
                        if s < a + c and t < b + c and -b < s - t < a
                    ]
                    systems += 1
                    assert (n, n) in hits
                    # Minimal unit cost is the infimum max(s,t,s+t-C).
                    # If s+t=1+C, cost one requires the excluded upper end.
                    cheap = [
                        (s, t) for s, t in hits if max(s, t) <= n and s + t < n + c
                    ]
                    if not cheap:
                        assert hits == [(n, n)]
                        unique += 1
                    if len(hits) > 1:
                        assert cheap
                        several += 1
    return systems, unique, several


def projected():
    count = 0
    for i, j in product(range(1, 13), repeat=2):
        if gcd(i, j) > 1:
            continue
        for x, y in product(range(1, 11), repeat=2):
            if x + y <= 11:
                continue
            a, b = Fraction(x, 11), Fraction(y, 11)
            lo = (1 - a) / (i + j)
            hi = min(Fraction(1, i + j), b / i)
            t = (lo + hi) / 2
            alpha, beta = 1 - t * (i + j), t * i
            assert 0 <= alpha < a and 0 <= beta < b
            assert (alpha + beta + t * j, beta - t * i) == (1, 0)
            assert alpha + beta + t == 1 - t * (j - 1) <= 1
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    print("Facet boxes, no cheap site, multiple sites", *facets())
    print("Positive projected-height pairs with weights", projected())
