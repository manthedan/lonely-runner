"""Check the primitive contrasts and the two local factors of the transport."""

from itertools import product
from math import gcd


def local(p, k, depth):
    """Divide at p. Read one further input digit than the output requires."""
    n = p**depth
    m = n * p
    assert gcd(k, p) == 1
    inv = pow(k, -1, n)
    tests = triples = 0
    tags = (
        (1, 0),
        (0, 1),
        (1, 1),
        (p, p + 1),
        (p + 1, p),
        (p + 1, p - 1),
        (p**2, p**2 + 1),
    )
    for w, z in tags:
        assert (w % p, z % p) != (0, 0)
        out = set()
        for a, b in product(range(m), repeat=2):
            good = [
                x for x in range(p) if (a + x * w) % p == 0 and (b + x * z) % p == 0
            ]
            assert len(good) == int((w * b - z * a) % p == 0)
            tests += 1
            for step in good:
                for x in range(step, m, p):
                    # y is the parameter for the final inverse shear at p.
                    c = (a + x * w) // p * k % n
                    d = (b + x * z) // p * k % n
                    y = -x % m
                    assert (p * inv * c + y * w) % m == a
                    assert (p * inv * d + y * z) % m == b
                    out.add((c, d, y))
                    triples += 1
        assert len(out) == n * n * m
        assert len(out) * p**2 == m**3
    assert triples == len(tags) * n * n * m
    return tests, triples


def mixed():
    """Test the valuation alternatives used to bound lost eligible roots."""
    cases = events = 0
    for e, other, low, val in product(range(-2, 4), repeat=4):
        # e is the designated tag valuation, other is in the other cluster,
        # low is a coeligible tag, val is the original common coordinate level.
        if min(e, low) + val < 0:
            continue
        cases += 1
        h = min(e, other)
        if low < e:
            assert e + val >= 1
            if e > h and e + val == 1:
                assert low == e - 1 and low + val == 0
                events += 1
        if low < h:
            assert e + val >= 1
    return cases, events


if __name__ == "__main__":
    tests = triples = 0
    for p, k in ((2, 3), (3, 2), (5, 7), (7, 5)):
        for depth in range(1, 3 if p <= 3 else 2):
            a, b = local(p, k, depth)
            tests += a
            triples += b
    print("contrast tests", tests, "transport triples", triples)
    print("eligible patterns and mixed cases", *mixed())
