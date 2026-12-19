"""Exact sample calculations for the mixed cubic bounds. Use assertions."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd


def divisors(x):
    return [d for d in range(1, x + 1) if x % d == 0]


def sieve(end):
    mu = [0] * (end + 1)
    mu[1] = 1
    for d in range(1, end + 1):
        for n in range(2 * d, end + 1, d):
            mu[n] -= mu[d]
    return mu


def orthogonality():
    """Compare exact gcd restrictions with separated mode products."""
    mu = sieve(48)
    labels = (
        [9, 12, 17, 20, 22, 24, 25, 30, 36, 39, 48],
        [3, 6, 7, 10, 12, 18, 24, 27, 33],
        [1, 2, 5, 6, 7, 12, 16, 24],
    )
    modes = ([-2, -1, 1, 2], [-5, -3, 1, 2, 3, 4], [-4, -2, -1, 1, 2, 3, 4])
    weights = lambda i, x, m: (2 * i - x) * (m * m + 3 * m - i)
    direct = Counter()
    tested = 0
    for triple in product(*labels):
        g = gcd(*triple)
        for abc in product(*modes):
            if sum(v * a for v, a in zip(triple, abc)) == 0:
                a, b, c = (
                    weights(i, x, m) for i, (x, m) in enumerate(zip(triple, abc))
                )
                direct[g] += a * b * c
                tested += 1
    lifted = Counter()
    products = 0
    for g in range(1, 25):
        for d in range(1, 25 // g + 1):
            spec = []
            for i, (group, ms) in enumerate(zip(labels, modes)):
                f = Counter()
                for x in group:
                    if x % (g * d) == 0:
                        for m in ms:
                            f[m * (x // g)] += weights(i, x, m)
                spec.append(f)
            for (a, wa), (b, wb) in product(spec[0].items(), spec[1].items()):
                lifted[g] += mu[d] * wa * wb * spec[2][-a - b]
                products += 1
    assert direct == lifted and len(direct) > 2
    return tested, products


def cancellations():
    """Signed sum over units after restoring the exact gcd."""
    mu = sieve(36)
    cases = nonunit = 0
    for q in range(1, 37):
        ds = divisors(q)
        for x in range(1, 37):
            valid = sum(mu[d] for d in ds if x % d == 0)
            if not valid:
                assert gcd(x, q) > 1
                nonunit += 1
                continue
            for m in range(1, 25):
                # Integer evaluation using unit character orthogonality.
                divisor_sum = sum(d * mu[q // d] for d in ds if (x * m) % d == 0)
                # Independent evaluation by summing each primitive order once.
                order = q // gcd(m, q)
                unit_counts = Counter(
                    (a * x * m) % q for a in range(q) if gcd(a, q) == 1
                )
                assert len(set(unit_counts.values())) == 1
                assert set(unit_counts) == {
                    a * (q // order) for a in range(order) if gcd(a, order) == 1
                }
                assert divisor_sum == mu[order] * next(iter(unit_counts.values()))
                assert abs(divisor_sum) <= gcd(m, q)
                cases += 1
    return cases, nonunit


def residue_kernel():
    """Use a rectangular test in u on every nonzero displacement."""
    tested = terms = 0
    for q, x, m, s in product(
        range(1, 17),
        range(1, 14),
        [1, 3, 7, 19],
        [Q(1, 1000), Q(1, 13), Q(2, 7), Q(7, 3)],
    ):
        r = q // gcd(x, q)
        rad = Q(1, m)
        cutoff = s + rad
        total = Q(0)
        offsets = Counter()
        for a in range(q):
            v = Q(a * x, q)
            for n in range(int(v - cutoff) - 1, int(v + cutoff) + 1):
                z = v - n
                if 0 < abs(z) <= cutoff:
                    total += m * (min(1, (rad - z) / s) - max(-1, (-rad - z) / s))
                    offsets[z] += 1
                    terms += 1
        expected = {
            Q(sign * k, r): q // r
            for k in range(1, int(r * cutoff) + 1)
            for sign in (-1, 1)
        }
        assert offsets == expected
        assert 0 <= total <= 8 * q
        tested += 1
    return tested, terms


def powers():
    """Check the boundary exponents using powers of two.

    H^gamma=2, H^b=32. In (7) of Transfer use constant 2.
    """
    cases = active = small = missing = 0
    h = 15
    m = range(h + 1)
    for h2 in range(-1, h + 1):
        for h3 in (-20, *range(-6, h2 + 1)):
            hs = (h, h2, h3)
            for ms in product(range(min(h, h2 + 1) + 1), m, m):
                ds = tuple(a + b for a, b in zip(hs, ms))
                theta = sum(ms) - h - max(ds)
                assert theta <= min(ms[1] + ms[2] - 2 * h, ms[0] - h2, 0)
                for i in range(3):
                    j, k = [u for u in range(3) if i != u]
                    case = sum(ms) - h - max(ds[j], ds[k])
                    assert case <= ms[i] - hs[j] + ms[k] - h <= 1
                    cases += 1
                    if case >= -5:
                        assert ms[i] >= hs[j] - 5 and ms[k] >= h - 6
                        active += 1
                        if hs[k] > 10:
                            assert ms[i] > 5
                            assert hs[i] - ds[k] <= 6 - hs[k]
                            small += 1
                        if ds[i] < 0:
                            assert hs[i] < 0
                            missing += 1
    assert min(active, small, missing) > 0
    return cases, active, small, missing


def examples():
    cases = 0
    for n, l in product(range(8, 40), range(2, 9)):
        m = n // l
        speeds = [
            3 * m * (2 * l * l * j + j * j) + i
            for j in range(l)
            for i in range(1, m + 1)
        ]
        sums = Counter(x + y for x in speeds for y in speeds)
        assert sum(c * c for c in sums.values()) <= 2 * l * l * m**3
        cases += 1
    return cases


if __name__ == "__main__":
    print("orthogonality", orthogonality())
    print("unit sums", cancellations())
    print("zero removed", residue_kernel())
    print("dyadic powers", powers())
    print("block energies", examples())
