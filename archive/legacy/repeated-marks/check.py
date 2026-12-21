"""Small consistency checks for Repeated Marks. Run under python3 -IB."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations

SPACE = 11
LABELS = 9


def move(data, shift):
    """Subtract shift from the positions on the first side."""
    first, matched = data
    moved = tuple(sorted(((u - shift) % SPACE, b) for u, b in first))
    return moved, matched


def partners(data):
    first, matched = data
    names = {b for b, _, _ in matched}
    return [u for u, b in first if b in names]


def matched_pair(first, second, i, j):
    """Encode C by subtracting one matched partner's coordinate."""
    u, b = first[i]
    _, c = second[j]
    byname = {d: v for v, d in second}
    edges = []
    for _, a in first:
        d = (a + c - b) % LABELS
        if d in byname:
            edges.append((a, d, byname[d]))
    base = min(edges)[2]
    matched = tuple(sorted((a, d, (v - base) % SPACE) for a, d, v in edges))
    return move((first, matched), u)


def rooted(first, second):
    count = Counter()
    for i, j in ((i, j) for i in range(len(first)) for j in range(len(second))):
        sample = matched_pair(first, second, i, j)
        assert 0 in partners(sample)
        count[sample] += 1
    return count


def palm():
    total = Counter()
    first = ((0, 0), (1, 2), (4, 3), (9, 6))
    for names in combinations(range(LABELS), 3):
        for ordering in permutations(names):
            second = tuple(zip((0, 3, 8), ordering, strict=True))
            pi = rooted(first, second)
            outgoing, incoming = Counter(), Counter()
            unrooted = Counter()
            total["models"] += 1
            for sample, count in pi.items():
                us = partners(sample)
                total["roots"] += count
                total[f"{len(us)} matches"] += count
                for u in us:
                    outgoing[sample, u] += count
                    incoming[move(sample, u), (-u) % SPACE] += count
                    total["reroots"] += count
                for x in range(SPACE):
                    data = move(sample, -x)
                    if x == min(partners(data)):
                        unrooted[data] += count
            assert incoming == outgoing
            assert unrooted == Counter(
                {move(data, 1): c for data, c in unrooted.items()}
            )
            lhs, rhs = Counter(), Counter()
            for data, count in unrooted.items():
                for x in partners(data):
                    lhs[x, move(data, x)] += count
                    total["campbell"] += count
            for sample, count in pi.items():
                for x in range(SPACE):
                    rhs[x, sample] += count
            assert lhs == rhs
    print("Rooted", dict(total))


def anchors():
    total = Counter()
    for labels in combinations(range(8), 6):
        diffs = {x - y for x in labels for y in labels if x != y}
        for b, c in permutations(sorted(diffs), 2):
            xs = [x for x in labels if x + b in labels and x + c in labels]
            if len(xs) < 2:
                continue
            total["patterns"] += 1
            for ratio in (1, 2, -3, Fraction(1, 2)):
                # Integer and rational positions with nonlinear scaling about 11.
                initial = {x: Fraction(x if ratio == 1 else ratio**x) for x in labels}
                pos = {x: 11 + 5 * z for x, z in initial.items()}
                s = {x: pos[x + b] - pos[x] for x in xs}
                table = {}
                for x in xs:
                    for z in labels:
                        gap = (pos[z] - pos[x]) / s[x]
                        assert table.setdefault(z - x, gap) == gap
                        total["entries"] += 1
                for x, u in permutations(xs, 2):
                    d = u - x
                    chi = -table[d] / table[-d]
                    assert chi == s[u] / s[x] == Fraction(ratio) ** d
                    total["scales"] += 1
                    if chi == 1:
                        assert pos[x + c] - pos[x] == pos[u + c] - pos[u]
                        continue
                    origin = (pos[u] - chi * pos[x]) / (1 - chi)
                    assert origin == 11
                    total["origins"] += 1
                    for shift in (-9, 2):
                        assert (pos[u] - shift - chi * (pos[x] - shift)) / (
                            1 - chi
                        ) == origin - shift
    print("Anchors", dict(total))


def midpoint():
    # Conditional ratio laws for finite uniform permutations over F_7.
    counts = Counter()
    originals = 0
    for images in permutations(range(7)):
        x, y, z = (images[j] for j in (1, 3, 5))
        ratio = (z - x) * pow(y - x, -1, 7) % 7
        assert ratio not in (0, 1)
        counts[x, y, ratio] += 1
        originals += ratio == 2
    assert len(counts) == 7 * 6 * 5
    assert set(counts.values()) == {24}
    print("Midpoint", sum(counts.values()), originals, len(counts))


if __name__ == "__main__":
    palm()
    anchors()
    midpoint()
