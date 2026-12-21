"""Finite checks for An upper bound on the measure of simultaneous large Fourier values.

Uses only Python 3.10+ and the standard library. Run with assertions enabled.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm


def subsets(length, minimum=1):
    for mask in range(1 << length):
        if mask.bit_count() >= minimum:
            yield tuple(i + 1 for i in range(length) if mask >> i & 1)


def check_pairs():
    """Compute the zero Fourier coefficient of each squared product twice."""
    sets = list(subsets(5))
    histograms = {
        values: Counter(u - v for u, v in product(values, repeat=2)) for values in sets
    }
    count = 0
    for m, n in product(range(1, 7), repeat=2):
        d = gcd(m, n)
        r, s = m // d, n // d
        for a, b in product(sets, repeat=2):
            direct = Counter(m * u + n * v for u in a for v in b)
            total = sum(t * t for t in direct.values())
            ha, hb = histograms[a], histograms[b]
            via_differences = len(a) * len(b) + 2 * sum(
                ha[s * k] * hb[r * k] for k in range(1, 5)
            )
            assert total == via_differences
            count += 1
    print("Squared-product identities", count)


def check_energy():
    """Signed interval products, using all differences of the second set as weights."""
    sets = list(subsets(4))
    count = 0
    for a, b, size in product(sets, sets, range(1, 5)):
        ha = Counter(u - v for u, v in product(a, repeat=2))
        hb = Counter(u - v for u, v in product(b, repeat=2))
        profile = Counter()
        combined = 0
        for k in range(1, 4):
            ua = sum(ha[k * m] for m in range(1, size + 1))
            ub = sum(hb[k * m] for m in range(1, size + 1))
            combined += ua * ub
            for m in range(1, size + 1):
                profile[k * m] += ub
                profile[-k * m] += ub
        overlap = sum(ha[x] * weight for x, weight in profile.items())
        assert overlap == 2 * combined
        convolution = Counter()
        for x, y in product(profile, repeat=2):
            convolution[x + y] += profile[x] * profile[y]
        energy = sum(c * c for c in convolution.values())
        assert overlap**4 <= energy * len(a) ** 5
        count += 1
    print("Energy comparisons", count)


def circle_arcs(m, center, scale):
    """Exact inverse image of distance to center at most 1/scale."""
    for j in range(-1, m + 1):
        lo = max(Q(0), (j + center - Q(1, scale)) / m)
        hi = min(Q(1), (j + center + Q(1, scale)) / m)
        if lo < hi:
            yield lo, hi


def check_measure():
    """The larger coprime multiplier M gives at most 1+4M/N inverse branches."""
    count = 0
    angles = [Q(i, 7) for i in range(7)]
    for n in (7, 17, 37):
        arcs = {
            (m, angle): list(circle_arcs(m, angle, n))
            for angle in angles
            for m in range(1, 9)
        }
        for (u, a), (v, b) in product(arcs, repeat=2):
            m = max(u, v) // gcd(u, v)
            measure = sum(
                max(Q(0), min(r, t) - max(l, s))
                for l, r in arcs[u, a]
                for s, t in arcs[v, b]
            )
            assert measure <= Q(8, n * n) + Q(2, n * m)
            count += 1
    print("Exact two-multiplier measures", count)


def check_filling():
    count = 0
    for length in range(2, 12):
        for a in subsets(length, 2):
            differences = {u - v for u, v in product(a, repeat=2)}
            q = gcd(*differences)
            assert q * (len(a) - 1) <= length
            targets = {q * t for t in range(-length, length + 1)}
            reached = {0}
            for _ in range(8 * length // (len(a) - 1)):
                reached = {u + v for u in reached for v in differences}
                if targets <= reached:
                    break
            assert targets <= reached
            count += 1
    print("Filled intervals", count)


def check_angles():
    count = 0
    for modulus in range(2, 60):
        for angle in range(modulus):
            largest = 0
            for j in range(1, 31):
                residue = (j * angle) % modulus
                largest = max(largest, min(residue, modulus - residue))
                if 4 * largest < modulus:
                    assert j * min(angle, modulus - angle) <= largest
                    count += 1
    print("Short arcs under multiples", count)

    count = 0
    for a, b, r, s in product(range(1, 15), repeat=4):
        if gcd(a, b) == gcd(r, s) == 1:
            assert gcd(a * r, b * s) == gcd(a, s) * gcd(b, r)
            count += 1
    print("Coprime gcd identities", count)

    count = 0
    for u, v, w in product(range(1, 31), repeat=3):
        assert u // gcd(u, v, w) == lcm(u // gcd(u, v), u // gcd(u, w))
        count += 1
    print("Three-multiplier identities", count)


def check_margins():
    # For 0 < xi=tau/10000 < 1/20000 the ratios below are monotone.
    x = Q(1, 20000)  # upper bound on xi
    relative_delta = x * x / 10**6  # upper bound on delta/xi
    # Inverse comparison after canceling tau*xi^3 (or just xi^3 when H<=sqrt(N)).
    assert Q(20, 10**6) < Q(1, 2 * 256)
    assert Q(3, 10) + 5 * x / 10**6 < 1  # count at least N^(1-xi^2)
    assert 3 * relative_delta < 1  # excluding small individual multipliers
    # Remaining costs and savings in units of xi.
    steps = 2 * x  # combining the piece pairs
    assert 10 - 4 * x > steps + relative_delta
    assert 100 - 1 - 20 == 79
    assert min(79, 10000) > 2 + 14 * x + steps + relative_delta
    assert 2 * 101 + 14 * x < 204
    assert 2 * 501 < 10000
    assert min(500, 2 * 10000 - 1002) > 204 + steps + relative_delta
    print("Exponent margins verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O or -OO")
    check_pairs()
    check_energy()
    check_measure()
    check_filling()
    check_angles()
    check_margins()
