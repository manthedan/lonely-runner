"""Exact tests for Sections 5 and 6 of compact.md.

Python 3.10 or later. Capacities on a grid of denominator n are represented
by integer numerators. In the correction test the C count can additionally
range over a grid four times as fine. All inequalities use integer arithmetic.
"""

from collections import Counter
from itertools import chain


def masses(slots, bound, total):
    """Enumerate bounded nonnegative masses with the specified total."""
    if slots == 0:
        if total == 0:
            yield ()
        return
    low = max(0, total - bound * (slots - 1))
    high = min(bound, total)
    for mass in range(low, high + 1):
        for rest in masses(slots - 1, bound, total - mass):
            yield (mass,) + rest


def width(row, count):
    """Compare (4) with direct selection of the top and bottom counts."""
    labels = [j for j, mass in enumerate(row) for _ in range(mass)]
    total = len(labels)
    cumulative = 0
    value = 0
    for mass in row:
        cumulative += mass
        value += min(cumulative, total - cumulative, count, total - count)
    assert value == sum(labels[-count:]) - sum(labels[:count])
    return value


def check_widths():
    # Six consecutive label positions allow both repeated cuts and gaps.
    first = first_equal = second = second_endpoint = 0
    for n in range(2, 7):
        for h in (n, 2 * n):
            for r in range(1, h + 1):
                for row in masses(6, h - 1, h + r):
                    value = width(row, r)
                    assert value >= r
                    first += 1
                    if value == r:
                        occupied = [i for i, m in enumerate(row) if m]
                        assert len(occupied) == 2
                        assert occupied[1] == occupied[0] + 1
                        first_equal += 1
        for total in range(2 * n, 3 * n + 1):
            for row in masses(6, n, total):
                value = width(row, n)
                assert value >= total - n
                if max(row) < n:
                    assert value > total - n
                second += 1
                if total == 2 * n and value == n:
                    occupied = [i for i, m in enumerate(row) if m]
                    assert len(occupied) in (2, 3)
                    assert occupied[-1] == occupied[0] + len(occupied) - 1
                    assert row[occupied[1]] == n
                    second_endpoint += 1
    assert (first, first_equal, second, second_endpoint) == (724185, 725, 82782, 85)
    print(f"First width bound  {first} cases  {first_equal} equalities")
    print(f"Second width bound  {second} cases  {second_endpoint} equalities at W=2")


def check_corrections():
    targets = choices = 0
    for n in range(2, 21):
        # The common unit throughout the inner loops is 1/(4n).
        unit = 4 * n
        for t in range(4, unit, 4):
            for s in range(0, unit + 1, 4):
                seen = set()
                for u in (s, s + unit):
                    # Both c and the complementary e = u - c have slack.
                    low = max(0, u - t)
                    high = min(u, 2 * unit - t)
                    for c in range(low + 1, high):
                        w = min(c, 2 * unit - t - c, unit - t)
                        for r in range(4, 2 * unit, 4):
                            if c - w < r < c + t + w:
                                seen.add(r)
                                # Intersect the constraints on d directly.
                                upper = min(unit - t, unit - r + c)
                                lower = max(0, c - r)
                                distance = max(0, c - r, r - c - t)
                                assert upper > lower
                                assert upper - lower == unit - t - distance
                                assert t + upper - lower + w > unit
                                choices += 1
                assert seen == set(range(4, 2 * unit, 4))
                targets += len(seen)
    assert (targets, choices) == (84930, 2050328)
    print(f"Correction intervals  {targets} targets  {choices} strict choices")


def check_switches():
    cases = 0
    for n in range(1, 16):
        # A cut in any of the n-1 gaps starts a new block of equal labels.
        for mask in range(1 << (n - 1)):
            labels = [0]
            for gap in range(n - 1):
                labels.append(labels[-1] + ((mask >> gap) & 1))
            counts = Counter(labels)
            label, largest = counts.most_common(1)[0]
            if 2 * largest > n:
                pairs = [(label, other) for other in labels if other != label]
            else:
                pairs = list(zip(labels[: n // 2], labels[(n + 1) // 2 :]))
            assert len(pairs) == min(n // 2, n - largest)
            assert all(a != b for a, b in pairs)
            assert Counter(chain.from_iterable(pairs)) <= counts
            cases += 1
    assert cases == 32767
    print(f"Unequal pairs  {cases} multiplicity compositions")


if __name__ == "__main__":
    check_widths()
    check_corrections()
    check_switches()
