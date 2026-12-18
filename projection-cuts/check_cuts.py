"""Exact checks for projection, divisibility cuts, and two obstructions."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def project(speeds, modulus):
    """Compare conditional lift weights with the union of congruences."""
    elected = {}
    for v in sorted(speeds):
        for n in range(v):
            elected.setdefault(Fraction(n, v), v)
    bands = {}
    targets = set()
    for t, v in elected.items():
        z = (t * modulus) % 1
        k = v.bit_length()
        targets.add(z)
        bands[z, k] = bands.get((z, k), 0) + 1
    seen = {}
    tests = 0
    for z in targets:
        q = z.denominator
        kset = {v.bit_length() for v in speeds}
        for k in kset:
            ds = []
            for v in speeds:
                g = gcd(v, modulus)
                if v.bit_length() == k and (v // g) % q == 0:
                    ds.append(modulus // g)
            weight = bands.get((z, k), 0)
            hits = sum(any(j % d == 0 for d in ds) for j in range(modulus))
            assert weight <= hits
            assert seen.setdefault((q, k), weight) == weight
            tests += 1
    return tests


def groups():
    cases = cuts = 0
    for G, factors in [(30, (2, 3, 5)), (36, (4, 9)), (60, (4, 3, 5))]:
        lists = [[G // d * u for u in (1, 2, 5)] for d in factors]
        for selections in product((1, 2, 3), repeat=len(lists)):
            parts = [vs[:n] for n, vs in zip(selections, lists, strict=True)]
            for H in range(1, G + 1):
                if G % H:
                    continue
                D = G // H
                for vs in parts:
                    for v in vs:
                        d = G // gcd(G, v)
                        assert D // gcd(D, v) == d // gcd(d, H)
                        cuts += 1
                for y in range(0, 67, 4):
                    den = D * 67
                    misses = [
                        [
                            all(
                                den < 11 * ((v * (y + 67 * k)) % den) < 10 * den
                                for v in vs
                            )
                            for k in range(D)
                        ]
                        for vs in parts
                    ]
                    joint = sum(map(all, zip(*misses, strict=True)))
                    assert joint * D ** (len(parts) - 1) == prod(map(sum, misses))
                    cases += 1
    for p in [2, 3, 5, 7, 11, 13, 17]:
        N = 3 * p
        M = N * p
        x = Fraction(1, M)
        for j in range(p):
            v = M * ((-j) % p) + 1
            assert (v * (x + j) / p) % 1 == Fraction(1, M * p)
    return cases, cuts


def auxiliary_primes():
    """Check an entire small prime model, both by CRT and by lifts."""
    helpers = (2, 3, 5, 7, 11)
    extra = (13, 17, 19)
    s, G = prod(helpers), prod(extra)
    T = 150
    rows = [
        (prod(ps), d)
        for ps in combinations(helpers, 2)
        for d in extra
        if T <= prod(ps) * d < 2 * T
    ]
    assert len(rows) > 1
    weight = sum(Fraction(1, n * d) for n, d in rows)
    by_pattern = {}
    total = Fraction()
    e2 = Fraction()
    for k in range(s):
        eligible = tuple((n, d) for n, d in rows if k % n == 0)
        total += sum(Fraction(1, d) for _, d in eligible)
        if eligible not in by_pattern:
            required = {d for _, d in eligible}
            probability = 1 - prod(Fraction(d - 1, d) for d in required)
            for u in [23, 29]:
                assert gcd(u, s * G) == 1
                count = sum(
                    any((k + s * u * j) % (n * d) == 0 for n, d in rows)
                    for j in range(G)
                )
                assert count == G * probability
            by_pattern[eligible] = probability
        e2 += by_pattern[eligible] ** 2
    assert total == s * weight
    assert 0 < e2 < total
    speeds = {u * s * G // (n * d) for n, d in rows for u in [23, 29]}
    assert len(speeds) == 2 * len(rows)
    assert all(G // gcd(G, v) in extra for v in speeds)
    return len(rows), len(by_pattern), 2 * len(by_pattern) * G


def projective():
    tested = 0
    for r, m in [(3, 3), (3, 4), (5, 3)]:
        points = [
            x for x in product(range(r), repeat=m) if next((i for i in x if i), 0) == 1
        ]
        hypers = [
            {
                x
                for x in points
                if sum(u * v for u, v in zip(x, n, strict=True)) % r == 0
            }
            for n in points
        ]
        assert len(points) == (r**m - 1) // (r - 1)
        assert all(len(h) == (r ** (m - 1) - 1) // (r - 1) for h in hypers)
        for h, k in combinations(hypers, 2):
            assert len(h & k) == (r ** (m - 2) - 1) // (r - 1)
            assert len(h | k) < len(points)
            tested += 1
    return tested


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    tests = sum(
        project(list(range(start, 2 * start + 3)), G)
        for start in (2, 5, 11, 15)
        for G in (1, 2, 3, 6, 8, 10, 12, 15, 20, 24, 30, 36)
    )
    print("projected center and speed band tests", tests)
    print("conditional products and divisor identities", *groups())
    print("prime products, patterns and lift tests", *auxiliary_primes())
    print("pairs of hyperplanes", projective())
