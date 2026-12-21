"""Exact coverage-cost algebra on rational meshes."""

from collections import Counter
from itertools import product


def check_pointwise(n, counts):
    # All variables are represented by multiples of 1/n.
    for a, slow, fast in product(range(1, n + 1), range(2 * n + 1), range(2 * n + 1)):
        left = n * a - a * fast - n * slow
        right = max(0, n - fast) * max(0, a - slow)
        assert left <= right
        counts["pointwise costs"] += 1


def check_aggregate(n, counts):
    for h in range(n // 2 + 1, n + 1):
        for slow in range(n - h + 1):
            for r_low, r_high in product(range(slow + 1), range(h + 1)):
                if r_low == r_high == 0:
                    continue
                for m_low in range(2 * r_low + 1):
                    assert m_low < n
                    minimum = (n - m_low) * (n - h + r_high) - n * (slow - r_low)
                    bound = (
                        n * (n - h - slow)
                        + (2 * h - n) * r_low
                        + (n - 2 * r_low) * r_high
                    )
                    assert minimum >= bound > 0
                    counts["aggregate costs"] += 1
                    if minimum <= 2 * n * r_high:
                        assert r_high > 0
                        counts["feasible positive remainders"] += 1


def main():
    counts = Counter()
    check_pointwise(32, counts)
    check_aggregate(32, counts)
    for key in sorted(counts):
        print(key, counts[key])


if __name__ == "__main__":
    main()
