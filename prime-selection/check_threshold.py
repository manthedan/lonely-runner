"""Check the charge for centers shared between prime groups by exact averaging."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import pairwise
from math import gcd


def factors(n):
    """All primes needed for these tests, including every factor of each modulus."""
    return [p for p in (2, 3, 5, 7, 11, 13, 17, 19) if not n % p]


def harmonic(n, z):
    return sum((Q(1, p) for p in factors(n) if p >= z), Q(0))


def sample(modulus, speeds, boundaries, sigma):
    # The normalization 2/N on every occurrence cancels.
    outsiders = [v for v in speeds if v % modulus]
    centers = defaultdict(list)
    cuts = {sigma, 2 * sigma}
    r = {}
    total_budget = Q(0)
    for v in outsiders:
        defect = modulus // gcd(v, modulus)
        r[v] = [harmonic(defect, z) for z in boundaries]
        assert r[v][-1] == 0
        cuts.update(t for t in r[v] if sigma < t < 2 * sigma)
        for n in range(v):
            centers[Q(n, v)].append((v, n))
        total_budget += sum(
            Q(1, p * p) / sigma for z in boundaries for p in factors(v) if p >= z
        )
    cuts = sorted(cuts)
    loss = Q(0)
    comparisons = cells = 0
    for start, end in pairwise(cuts):
        theta = (start + end) / 2
        # Group indices shifted by one. Group zero is the initial good list.
        group = {v: sum(value > theta for value in r[v]) for v in outsiders}
        cells += 1
        for rows in centers.values():
            widths = {}
            for v, n in rows:
                i = group[v]
                widths[i] = max(widths.get(i, 0), Q(1, v))
            if len(widths) < 2:
                continue
            excess = sum(widths.values()) - max(widths.values())
            assert excess <= sum(widths.values()) - widths[max(widths)]
            loss += excess * (end - start) / sigma
            for v, n in rows:
                i = group[v]
                if i < max(widths):
                    bound = r[v][i] + harmonic(gcd(v, n), boundaries[i])
                    assert r[v][i] <= theta < bound
                    comparisons += 1
    assert loss <= total_budget
    return cells, comparisons


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    tests = cells = comparisons = 0
    for modulus, primes in (
        (2**3 * 3**2 * 5 * 7, (2, 3, 5, 7)),
        (3 * 5 * 7 * 11, (3, 5, 7, 11)),
        (5 * 7 * 11 * 13, (5, 7, 11, 13)),
    ):
        for boundaries in (primes + (23,), primes[::2] + (23,)):
            for sigma in (Q(1, 13), Q(1, 8), Q(1, 7), Q(1, 4), Q(1, 3)):
                a, b = sample(modulus, range(1, 93), boundaries, sigma)
                tests += 1
                cells += a
                comparisons += b
    assert comparisons > 0
    print("Prime block instances", tests)
    print("Threshold cells", cells)
    print("Earlier center witnesses", comparisons)
