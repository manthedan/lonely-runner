"""Independent tests of composite lifts, intermediate isolation and fresh labels."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, pairwise
from math import gcd, isqrt, lcm


def winners(n, speeds, num, den, width=1):
    """Direct evaluation at num/den with radius 1/(n*width)."""
    raw = {}
    for v in speeds:
        a = (2 * v * num + den) // (2 * den)
        if abs(v * num - a * den) * n * width <= den:
            raw[v] = a
    # Compare only the hitting centers. A slower competitor always hits.
    return {
        v: a
        for v, a in raw.items()
        if all(a * u != b * v for u, b in raw.items() if u < v)
    }


def test_intermediate(n, speeds, products, stats):
    """Each endpoint of an intermediate lift projects to an ordinary endpoint."""
    assert max(products) * 2 < n and len(speeds) <= n
    unit = n * lcm(*speeds)
    endpoints = {0, unit}
    for v in speeds:
        for cell in range(v):
            for offset in (-1, 1):
                endpoints.add(((cell * n + offset) * (unit // (v * n))) % unit)
    integrals = Counter()
    for start, stop in pairwise(sorted(endpoints)):
        stats["cells"] += 1
        width = stop - start
        num, den = start + stop, 2 * unit
        target = winners(n, speeds, num, den)
        if len(target) < 2:
            continue
        for q in products:
            divisors = [u for u in range(2, q + 1) if q % u == 0]
            # Predict all intermediate hits by first testing target pairs.
            predictions = Counter()
            for x, y in combinations(target, 2):
                d = abs(x * target[y] - y * target[x]) // gcd(x, y)
                if gcd(x * y, q) > 1 or d % q:
                    continue
                for u in divisors:
                    j = (-target[x] * pow(x, -1, u)) % u
                    mid = winners(n, speeds, num + j * den, u * den, u)
                    assert x in mid and y in mid
                    predictions[u] += len(mid) >= 3
                predictions[1] += 1

            # Enumerate all source lifts from scratch and push them forward.
            actual = Counter()
            for j in range(q):
                stats["lifts"] += 1
                s_num, s_den = num + j * den, q * den
                active = winners(n, speeds, s_num, s_den, q)
                core = {v for v in active if gcd(v, q) == 1}
                pairs = len(core) * (len(core) - 1) // 2
                actual[1] += pairs
                if not pairs:
                    continue
                bad = False
                for u in divisors:
                    mid = winners(n, speeds, (q // u) * s_num, s_den, u)
                    assert core <= mid.keys()
                    actual[u] += pairs * (len(mid) >= 3)
                    bad |= len(mid) >= 3
                    stats["intermediate lifts"] += 1
                if not bad:
                    assert len(core) == 2
                    new = winners(n, speeds, q * s_num, s_den)
                    assert core <= new.keys()
                    for z in new.keys() - core:
                        assert gcd(new[z], q) == 1
                        stats["primitive extra labels"] += 1
            for u in [1, *divisors]:
                assert actual[u] == predictions[u]
                integrals[q, u, "target"] += width * predictions[u]
                integrals[q, u, "source"] += width * actual[u]
                stats["cell identities"] += 1
    for q, u, name in integrals:
        if name == "source":
            value = integrals[q, u, name]
            assert value == integrals[q, u, "target"]
            stats["integral identities"] += 1
            stats["positive bad integrals"] += bool(value and u > 1)


def test_box(stats):
    """A finite box with two overlapping prime choices on each side."""
    products = (10, 14, 15, 21)
    n, d = 47, 2310
    core = {d + 1, d - 1}
    speeds = sorted(core | {d // q + shift for q in products for shift in (-1, 0, 1)})
    for offset in range(-6, 7):
        t = Fraction(1, d) + Fraction(offset, 100 * n * max(products) * d)
        assert (
            winners(n, speeds, t.numerator, t.denominator, max(products)).keys() == core
        )
        seen = set()
        for q in products:
            for r in range(1, q):
                if q % r == 0:
                    active = winners(n, speeds, r * t.numerator, t.denominator, q // r)
                    assert active.keys() == core
                    stats["isolated product lifts"] += 1
            target = winners(n, speeds, q * t.numerator, t.denominator)
            new = target.keys() - core
            assert len(new) == 3 and not seen & new
            assert all(gcd(q, target[z]) == 1 for z in new)
            seen |= new
            stats["full product activations"] += 1


def test_fresh_labels(stats):
    """The pointwise prime construction of examples.md with several scales."""
    for n, p0, qmax, r in (
        (101, 10, 17, 103),
        (121, 11, 13, 121),
        (127, 11, 17, 129),
        (257, 16, 33, 263),
        (997, 31, 100, 1009),
        (2237, 47, 33, 2241),
        (12007, 109, 100, 12011),
    ):
        assert p0**2 <= n and n <= r <= 2 * n + 1 and r % 2
        d = 2 * p0 * n * qmax * r + 2
        x, y = d + r, d - r
        assert gcd(x, y) == 1
        primes = [
            p
            for p in range(p0, 2 * p0)
            if all(p % i for i in range(2, isqrt(p) + 1)) and x * y * r % p
        ]
        choices = {}
        for p in primes:
            a = (-y * pow(x - y, -1, p)) % p
            a = a - p if 2 * a > p + 1 else a
            b = 1 - a
            z = (a * x + b * y) // p
            assert 0 < z < y and a and b
            assert a * x + b * y == p * z
            assert abs(2 * a - 1) <= p
            assert (y - p * z, p * z - x, p * (x - y)) == (
                -2 * r * a,
                -2 * r * b,
                2 * r * p,
            )
            choices[p] = z
        assert primes and len(set(choices.values())) == len(primes)
        speeds = [x, y, *choices.values()]
        for q in range(1, qmax + 1):
            assert winners(n, speeds, 1, d, p0 * q) == {x: 1, y: 1}
            for p, z in choices.items():
                fresh = winners(n, speeds, p, d, q)
                assert fresh == {x: p, y: p, z: 1}
                stats["prime activations"] += 1


if __name__ == "__main__":
    stats = Counter()
    test_intermediate(
        23, (9, 23, 41, 53, 81, 97, 101, 131, 175, 181, 193, 211), (6, 10), stats
    )
    test_intermediate(
        31, (33, 49, 87, 97, 117, 151, 221, 251, 273, 289, 303), (6, 15), stats
    )
    test_box(stats)
    test_fresh_labels(stats)
    assert stats["primitive extra labels"] > 0 and stats["positive bad integrals"] > 0
    for name in sorted(stats):
        print(name, stats[name])
