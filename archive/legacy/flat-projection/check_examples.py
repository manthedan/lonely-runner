"""Enumerate equal sums and check replacement counts on small band systems."""

from collections import Counter
from itertools import combinations, pairwise, product
from math import comb, prod


def mass(indices):
    return prod(1 + (i * i + 2 * i + 2) % 3 for i in indices)


def audit(h, k, m):
    blocks = list(combinations(range(h), k))
    idx = list(range(h))
    tuples = [tuple(t) for t in combinations(idx, m)]
    total = sum(mass(b) for b in blocks)
    profiles = {}
    for b in blocks:
        multiplicities = Counter(map(sum, combinations(b, m)))
        pairs = sum(q**2 for q in multiplicities.values())
        assert len(multiplicities) * pairs >= comb(k, m) ** 2
        profiles[b] = pairs
    observed = sum(v * mass(b) for b, v in profiles.items())
    tally = Counter()
    for b in blocks:
        for a in range(m, min(k, 2 * m) + 1):
            for t in combinations(b, a):
                tally[t] += mass(b)
    for t, w in tally.items():
        a = len(t)
        assert w * comb(h - k, a) <= 3**a * comb(k, a) * total
    expected = 0
    tests = 0
    for a, b in product(tuples, repeat=2):
        if sum(a) == sum(b):
            expected += tally[tuple(sorted(set(a) | set(b)))]
            tests += 1
    assert expected == observed
    good = {b for b in blocks if profiles[b] * total <= 2 * observed}
    assert 2 * sum(mass(b) for b in good) >= total
    counts = Counter()
    expanded = 0
    sep = m + 3
    for b in good:
        signs = sorted(set(map(sum, combinations(b, m))))
        assert all(sep * u + m + 1 < sep * v for u, v in pairwise(signs))
        for extras in combinations(set(idx) - set(b), m):
            key = tuple(sorted(b + extras))
            counts[key] += 1
            for t in combinations(b, m):
                assert len(set(key) - set(t)) == k
                assert abs(sep * (sum(extras) - sum(t))) + m <= m * (sep + 2) * h
                expanded += 1
    assert sum(counts.values()) == len(good) * comb(h - k, m)
    assert all(q <= comb(k + m, m) for q in counts.values())
    return len(blocks), len(tally), tests, sum(counts.values()), expanded


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    examples = ((10, 5, 1), (10, 5, 2), (12, 6, 3), (12, 6, 4))
    totals = tuple(map(sum, zip(*(audit(*row) for row in examples), strict=True)))
    for key, value in zip(
        (
            "Band sets",
            "Specified-index probabilities",
            "Equal-sum pairs",
            "Witnesses",
            "Replacements",
        ),
        totals,
        strict=True,
    ):
        print(key, value)
