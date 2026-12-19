"""Finite arithmetic checks for panel completion. Run with python3 -IB check.py."""

from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Please enable assertions")


def check_space(q, dim, removed, counts):
    """Use a restriction of a projective space over a prime field."""
    vectors = list(product(range(q), repeat=dim))
    points = [x for x in vectors if next((u for u in x if u), 0) == 1]
    events = [
        [int(sum(a * b for a, b in zip(x, y)) % q == 0) for y in vectors]
        for x in points
    ]
    masks = [sum(bit << t for t, bit in enumerate(row)) for row in events]

    def closure(mask):
        return frozenset(i for i, row in enumerate(masks) if row & mask == mask)

    active = set(range(removed, len(points)))
    lines = {}
    for i, j in combinations(sorted(active), 2):
        cap = masks[i] & masks[j]
        full = closure(cap)
        assert len(full) == q + 1
        lines[full] = cap
    constraints = sorted(set([(1 << len(vectors)) - 1] + masks + list(lines.values())))
    residual = {}
    for full, cap in lines.items():
        line = full & active
        holes = q + 1 - len(line)
        assert holes == len(full - active)
        row = [
            q - q * sum(events[i][t] for i in line) + q * q * ((cap >> t) & 1) - holes
            for t in range(len(vectors))
        ]
        residual[full] = row
        for mask in constraints:
            common = (mask & cap).bit_count()
            size = mask.bit_count()
            assert size in (common, common * q, common * q * q)
            c = len(line & closure(mask))
            rhs = q * q * common - size - (q - 1) * c * size
            assert sum(y for t, y in enumerate(row) if mask >> t & 1) == rhs
            counts["conditional residuals"] += 1
    for left, right in product(lines, repeat=2):
        common = (lines[left] & lines[right]).bit_count()
        if left == right:
            inner = len(left - active)
        else:
            coplanar = common * q**3 == len(vectors)
            inner = int(coplanar and not (left & right & active))
        expected = inner * (q - 1) * len(vectors)
        actual = sum(a * b for a, b in zip(residual[left], residual[right]))
        assert actual == expected
        counts["Gram entries"] += 1
    for point in range(removed):
        pencil = [line for line in lines if point in line]
        assert len(pencil) == (q ** (dim - 1) - 1) // (q - 1)
        for t in range(len(vectors)):
            hits = sum(lines[line] >> t & 1 for line in pencil)
            assert (2 * q * hits > len(pencil)) == bool(events[point][t])
            counts["binary recovery"] += 1


def check_tags(q, counts):
    """All subsets of the additive group on one coordinate."""
    sets = [tuple(j for j in range(q) if m >> j & 1) for m in range(2**q)]
    for first, second, third in product(sets, repeat=3):
        tagged = (
            [(1, 0, x, 0, 0) for x in first]
            + [(0, 1, x, 0, 0) for x in second]
            + [(1, 1, x, 0, 0) for x in third]
            + [(0, 0, 0, 1, 0), (0, 0, 0, 0, 1)]
        )
        union = set(tagged)
        direct = sum((x + y) % q in third for x, y in product(first, second))
        found = sum(
            tuple((a + b) % q for a, b in zip(x, y)) in union
            for x, y in product(tagged, repeat=2)
        )
        assert found == (6 if q == 2 else 2) * direct
        counts["tagged triples"] += 1


def main():
    counts = Counter()
    for q, dim in [(2, 3), (2, 4), (3, 3), (3, 4), (5, 3)]:
        check_space(q, dim, q - 1, counts)
    for q in [2, 3, 5]:
        check_tags(q, counts)
    for name, total in sorted(counts.items()):
        print(name, total)


if __name__ == "__main__":
    main()
