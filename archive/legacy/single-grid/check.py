"""Finite exact checks for Fourier sampling and the shared axis comparisons."""

from collections import Counter
from itertools import product
from math import gcd, lcm


def branch_bins(h):
    """Count the inverse branches per bin for fixed reduced ratio."""
    n = h**3
    count = 0
    for source in range(0, n, 23):
        for k, m in product(range(1, h + 1), repeat=2):
            d = gcd(k, m)
            r, u = k // d, m // d
            locations = Counter()
            for j in range(k):
                # Center at source/n. Round to the closest integer/n.
                t = (m * (source + n * j) + k // 2) // k % n
                discrepancy = (u * source - r * t) % n
                assert 2 * min(discrepancy, n - discrepancy) <= r
                locations[t] += 1
                count += 1
            assert len(locations) == r
            assert set(locations.values()) == {d}
    return count


def centers():
    """Check the residue density used for the translated center bound."""
    count = 0
    for q, a, x, s in product(range(1, 21), repeat=4):
        g = gcd(a, x)
        solutions = [j for j in range(q) if (x + a * j) * s % q == 0]
        active = s * x % gcd(q, s * a) == 0
        assert active == bool(solutions)
        if active:
            assert gcd(q, s * a) == gcd(q, s * g) == len(solutions)
            assert len({j % (q // len(solutions)) for j in solutions}) == 1
        assert lcm(q // gcd(q, a), s) * len(solutions) <= q * s
        count += 1
    return count


def shifted_multipliers():
    """Check primitivity, averaging over shifts and the small relation."""
    count = 0
    for a in range(1, 31):
        for x, y in product(range(1, a + 1), repeat=2):
            if gcd(a, x, y) != 1:
                continue
            for p, u, sign in product(range(1, 11), range(1, 11), (-1, 1)):
                q = sign * u
                f = p * x + q * y
                count += 1
                if f % a:
                    continue
                assert q % gcd(x, a) == 0
                assert p % gcd(y, a) == 0
                d = gcd(p, q)
                e = gcd(d, a)
                b, c = e * p // d, e * q // d
                z = b * x + c * y
                assert z % a == 0
                assert f == d // e * z
                assert max(abs(b), abs(c)) == e * (max(p, u) // d)
    return count


def change_of_center():
    """Lift every labelled row from a new point with nonzero first coordinate."""
    count = 0
    n = 10
    for bound in range(1, 4):
        rows = [
            (p, r, d)
            for p, r, d in product(
                range(-bound, bound + 1),
                range(-n * bound, n * bound + 1, n),
                range(1, bound + 1),
            )
        ]
        for step, u in product(range(1, 15), repeat=2):
            occupied = [
                (p, r, d, (p * u + r * step) // d)
                for p, r, d in rows
                if (p * u + r * step) % d == 0
            ]
            for p, r, d, v in occupied:
                if not p or v <= 0:
                    continue
                for t, s, e, w in occupied:
                    if w <= 0:
                        continue
                    assert e * p * w == t * d * v + (s * p - r * t) * step
                    assert max(abs(e * p), abs(t * d)) <= bound**2
                    assert abs(s * p - r * t) <= 2 * n * bound**2
                    count += 1
    return count


if __name__ == "__main__":
    print("Inverse branches", branch_bins(16))
    print("Center congruences", centers())
    print("Shifted multipliers", shifted_multipliers())
    print("Plane substitutions", change_of_center())
