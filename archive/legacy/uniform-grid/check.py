"""Finite checks on deletion, elections and the cubic correction.

Use Python 3.10 or later with assertions enabled.
"""

from fractions import Fraction
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions.")


def labels(mask, n):
    return [i for i in range(1, n + 1) if mask & (1 << (i - 1))]


def coverage(n):
    """Compute the hit union as an integer counting equal time cells."""
    cells = n * lcm(*range(1, n + 1))
    hits = {0: 0}
    for v in range(1, n + 1):
        width = cells // (v * n)
        step = n * width
        block = (1 << width) - 1
        bits = sum(
            (block << (step * k)) | (block << (step * (k + 1) - width))
            for k in range(v)
        )
        assert bits.bit_count() == 2 * cells // n
        hits[1 << (v - 1)] = bits
    for mask in range(1, 1 << n):
        v = mask & (-mask)
        reduced = mask ^ v
        hits[mask] = hits[reduced] | hits[v]
        for i in labels(mask, n):
            rest = mask ^ (1 << (i - 1))
            assert (hits[mask] ^ hits[rest]).bit_count() <= 2 * cells // n
    return n * (1 << (n - 1))


def deletion(n):
    """Check every removal order and every greedy qualifying grid choice."""
    examples = 0
    for length, threshold in product(range(2, n + 1), range(2, 5)):
        grids = [
            sum(1 << (v - 1) for v in range(g, min(n, g * length) + 1, g))
            for g in range(1, n + 1)
        ]
        minimum = {}
        shortest = {}
        longest = {}
        for mask in range(1 << n):
            removable = [g & mask for g in grids if (g & mask).bit_count() >= threshold]
            if not removable:
                minimum[mask] = shortest[mask] = longest[mask] = 0
                continue
            minimum[mask] = 1 + min(
                minimum[mask ^ (1 << (v - 1))] for v in labels(mask, n)
            )
            shortest[mask] = min(g.bit_count() + shortest[mask ^ g] for g in removable)
            longest[mask] = 1 + max(longest[mask ^ g] for g in removable)
            assert minimum[mask] <= shortest[mask] <= mask.bit_count()
            assert threshold * longest[mask] <= mask.bit_count()
            examples += 1
    return examples


def election(speeds):
    centers = {}
    for v in speeds:
        for a in range(v):
            centers.setdefault(Fraction(a, v), v)
    return centers


def submasks(mask):
    sub = mask
    while True:
        yield sub
        if not sub:
            return
        sub = (sub - 1) & mask


def election_loss(n):
    """Compare local winners with the same part in a larger election."""
    examples = 0
    common = lcm(*range(1, n + 1))
    parts = {mask: labels(mask, n) for mask in range(1 << n)}
    winners = {mask: election(a) for mask, a in parts.items()}
    for mask, w in winners.items():
        for sub in submasks(mask):
            a = winners[sub]
            loss = sum(common // v for center, v in a.items() if w[center] != v)
            for threshold in range(1, 5):
                large = sum(
                    common // b
                    for v in parts[sub]
                    for b in range(threshold + 1, v + 1)
                    if v % b == 0
                )
                small = common * sum(
                    any(u < v and v // gcd(v, u) <= threshold for v in parts[sub])
                    for u in parts[mask ^ sub]
                )
                assert loss <= large + small
                examples += 1
    return examples


def check_cubic():
    s = 5

    def correction(m, w):
        return w**3 - m**3 - 6 * s * max(0, m - s) * (w - m)

    data = [(m, w) for w in range(2 * s + 1) for m in range(w + 1)]
    examples = 0
    for parts in product(data, repeat=3):
        M, W = map(sum, zip(*parts))
        if W > 2 * s:
            continue
        assert sum(correction(*p) for p in parts) <= correction(M, W)
        examples += 1
    return examples


if __name__ == "__main__":
    print("Single deletions", coverage(10))
    print("Grid families", deletion(10))
    print("Election comparisons", election_loss(8))
    print("Cubic corrections", check_cubic())
