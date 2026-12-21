"""Exhaust small normalized lists and test both half-residue patterns."""

from collections import Counter
from itertools import combinations, product
from math import isqrt


def has_pattern(p, columns):
    counts = Counter(columns)
    # The most frequent triple need not be unique at small primes.
    for anchor in counts:
        if p - counts[anchor] not in (2, 3):
            continue
        others = counts.copy()
        del others[anchor]
        if any(n != 1 for n in others.values()):
            continue
        inverse = [pow(x, -1, p) for x in anchor]
        target = [1, (p + 1) // 2, (p + 1) // 2]
        if all(sorted(x * y % p for x, y in zip(v, inverse)) == target for v in others):
            return True
    return False


def search(p):
    # Each coordinate is nonzero, so one displayed column can be made all ones.
    unit = (1, 1, 1)
    counts = [0] * p

    def visit(columns, sums, available):
        counts[len(columns) - 1] += 1
        if len(columns) == p:
            assert has_pattern(p, columns), (p, columns)
            return
        valid = []
        for column in available:
            extra = set()
            for old in sums:
                new = tuple((x + y) % p for x, y in zip(old, column))
                if new.count(0) not in (0, 2):
                    break
                extra.add(new)
            else:
                valid.append((column, extra))
        # All earlier sums persist. Exclude failed candidates permanently
        # and use nondecreasing order, retaining repeated columns.
        keep = [column for column, _ in valid]
        for index, (column, extra) in enumerate(valid):
            visit(columns + [column], sums | extra, keep[index:])

    visit([unit], {(0, 0, 0), unit}, list(product(range(1, p), repeat=3)))
    return counts


def test_patterns(p):
    unit = (1, 1, 1)
    half = (p + 1) // 2
    branches = [tuple(1 if i == j else half for i in range(3)) for j in range(3)]
    for t in (2, 3):
        for chosen in combinations(branches, t):
            assert has_pattern(p, [unit] * (p - t) + list(chosen))
            for n in range(t + 1):
                for exceptions in combinations(chosen, n):
                    base = tuple(sum(v[j] for v in exceptions) for j in range(3))
                    for k in range(p - t + 1):
                        if n + k:
                            total = tuple((k + x) % p for x in base)
                            assert total.count(0) in (0, 2)

            # Last step of the diagonal application. Mark each exceptional
            # singleton so its projection corrected with basis terms has
            # odd mark. Some pair must then have an even corrected mark.
            for anchor in [unit] + (branches if t == 3 else []):
                columns = [tuple(a * b % p for a, b in zip(v, anchor)) for v in chosen]
                marks = [(1 - sum((-a) % p for a in v)) % 2 for v in columns]
                assert any(
                    (
                        marks[i]
                        + marks[j]
                        + sum((-a - b) % p for a, b in zip(columns[i], columns[j]))
                    )
                    % 2
                    == 0
                    for i, j in combinations(range(t), 2)
                )


if __name__ == "__main__":
    expected = {
        3: [1, 4, 3],
        5: [1, 36, 225, 142, 13],
        7: [1, 140, 4063, 13988, 3954, 890, 13],
    }
    for prime, counts in expected.items():
        result = search(prime)
        assert result == counts
        print(f"p={prime} scalar counts by depth {result}")
    primes = [p for p in range(5, 998) if all(p % k for k in range(2, isqrt(p) + 1))]
    assert len(primes) == 166
    for prime in primes:
        test_patterns(prime)
    print(
        f"Half-residue patterns and diagonal obstruction passed for {len(primes)} primes."
    )
