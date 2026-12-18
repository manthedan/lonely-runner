"""Finite tests for the cluster pair calculation. Run with assertions on."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import lcm

if not __debug__:
    raise RuntimeError("Assertions are required")


def valuation(r, p):
    """The test data exclude zero."""
    assert r
    r = Q(r)
    n, d = abs(r.numerator), r.denominator
    ans = 0
    while n % p == 0:
        n //= p
        ans += 1
    while d % p == 0:
        d //= p
        ans -= 1
    return ans


def translations():
    # At a single prime vary both the shift and the old coordinate.
    # Test the uniform enlargement against all roots sharing this center.
    checked = bound = 0
    for p in (2, 3, 5):
        for j, k in product(range(-(p**2), p**2 + 1), repeat=2):
            if not j or not k or j + k == 0:
                continue
            a, b = Q(j, p), Q(k, p)
            h = max(1, valuation(a + b, p))
            d = max(0, -valuation(a + b, p))
            for r in range(-5, 5):
                ratio = Q(p) ** r * (p + 1)
                old = ratio * a
                new = old + ratio * b
                if valuation(new, p) < -d:
                    continue
                assert valuation(ratio, p) >= -d - h
                lower = -d - h + min(0, valuation(b, p))
                assert valuation(old, p) >= lower
                checked += 1
                bound += valuation(old, p) == lower
    assert bound
    return checked, bound


def primitive_lines():
    checked = 0
    for p, k in ((2, 3), (3, 2), (5, 1)):
        m = p**k
        for u, v in product(range(m), repeat=2):
            if u % p == v % p == 0:
                continue
            a, b = (pow(u, -1, m), 0) if u % p else (0, pow(v, -1, m))

            def transform(x, y, a=a, b=b, u=u, v=v, m=m):
                return (a * x + b * y) % m, (u * y - v * x) % m

            assert transform(u, v) == (1, 0)
            image = set()
            for x, y in product(range(m), repeat=2):
                s, t = transform(x, y)
                image.add((s, t))
                for r in range(m):
                    assert transform(x + r * u, y + r * v) == ((s + r) % m, t)
                    checked += 1
            assert len(image) == m**2
    return checked


def stopping():
    pairs = [(5, 2), (7, 3)]
    modulus = (5 * 2 * 7 * 3) ** 2

    def category(n, p):
        return 0 if n % p else 1 if n % (p * p) else 2

    def stop(n):
        for j, (p, q) in enumerate(pairs):
            a, b = category(n, p), category(n, q)
            if a + b == 1:
                return j, a
        return None, None

    sets = [stop(n) for n in range(modulus)]
    rest = Q(1)
    preimages = 0
    for j, (p, q) in enumerate(pairs):
        D = [c for c, s in enumerate(sets) if s == (j, 0)]
        E = [c for c, s in enumerate(sets) if s == (j, 1)]
        unit = Q((p - 1) * (q - 1), p * q)
        assert len(D) == modulus * rest * unit / q
        assert len(E) == modulus * rest * unit / p
        rest *= 1 - unit / q - unit / p
        # Lift the source residue one more digit at q before dividing.
        images = Counter()
        for c, t in product(D, range(q)):
            n = c + t * modulus
            assert n % q == 0
            images[(n // q * p) % modulus] += 1
        assert images == Counter({e: p for e in E})
        preimages += len(D) * q
    assert sets.count((None, None)) == modulus * rest
    return modulus, preimages


def grids():
    trials = 0
    for n, step, K in product(range(5, 15), (1, 2, 3), (Q(1, 2), Q(1), Q(2))):
        circle = 2 * n * step * lcm(*range(1, 2 * n + 1))
        centers = {}
        for i in range(1, 2 * n + 1):
            for j in range(i * step):
                centers.setdefault(j * (circle // (i * step)), i)
        widths = {i: int(K * circle / (n * i * step)) for i in set(centers.values())}
        assert all(widths[i] * n * i * step == K * circle for i in widths)
        # It suffices to test left endpoints of these closed arcs.
        for z, i in centers.items():
            start = z - widths[i]
            hits = [
                (w, j)
                for w, j in centers.items()
                if (w - start + widths[j]) % circle <= 2 * widths[j]
            ]
            assert sum(2 * K * j < n for w, j in hits) <= 1
            assert len({(step * w) % circle for w, j in hits}) == len(hits)
            assert len(hits) <= 2 + 16 * K * K
            trials += 1
    return trials


if __name__ == "__main__":
    print("Eligible translations and sharp bounds", *translations())
    print("Primitive line translations", primitive_lines())
    print("Stopping residues and lifted images", *stopping())
    print("Grid endpoints", grids())
