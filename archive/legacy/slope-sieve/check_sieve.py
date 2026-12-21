"""Finite checks of the rank, degree and simultaneous divisibility statements."""

from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def det(matrix):
    data = [row.copy() for row in matrix]
    n = len(data)
    assert all(len(row) == n for row in data)
    sign = divisor = 1
    for i in range(n - 1):
        if not data[i][i]:
            k = next((k for k in range(i + 1, n) if data[k][i]), None)
            if k is None:
                return 0
            data[i], data[k] = data[k], data[i]
            sign = -sign
        pivot = data[i][i]
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                value = pivot * data[j][k] - data[j][i] * data[i][k]
                data[j][k], rem = divmod(value, divisor)
                assert rem == 0
        divisor = pivot
    return sign * data[-1][-1]


def greedy(vectors):
    """Return pivot indices in input order."""
    pivots = {}
    for i, vector in enumerate(vectors):
        v = list(vector)
        for k, row in pivots.items():
            if v[k]:
                v = [a * row[k] - b * v[k] for a, b in zip(v, row)]
                content = gcd(*v)
                if content:
                    v = [x // content for x in v]
        first = next((k for k, x in enumerate(v) if x), None)
        if first is not None:
            pivots[first] = v
            yield i


def determinants():
    total = deficient = exact_order = nonunit = 0
    for K, dx, extra, dep, W, p in product(
        (1, 2, 3, 4), (1, 2, 3), (0, 1, 2), (0, 1), (4, 6, 9), (5, 7, 11)
    ):
        d = dx + extra
        r = dx + 1 - dep
        slots = [
            (k, j)
            for k in range(K, -1, -1)
            for j in ([-1] if k < K else []) + list(range(d))
        ]
        L = [i + 1 for i in range(d)]
        rows = []
        for a in range(len(slots) + 4):
            c = 2 + p * a
            x = [c ** (i * (K + 5)) for i in range(dx)]
            if extra >= 1:
                x.append((2 * c - 1) * x[0] + x[-1])
            if extra == 2:
                x.append(c * c * x[dx - 1] + x[0])
            rem = x[0] if dep else c ** (dx * (K + 5))
            y = c * sum(s * t for s, t in zip(L, x)) + W * rem
            rows.append((c, x, y, rem))

        def row(entry, change=False, W=W, slots=slots):
            c, x, y, rem = entry
            return [
                c**k * ((W * rem if change else y) if j < 0 else x[j]) for k, j in slots
            ]

        chosen = list(greedy(zip(*(row(entry) for entry in rows))))
        assert sum(slots[i][1] < 0 for i in chosen) == K
        for k in range(K):
            assert sum(slots[i][0] == k for i in chosen) >= r
        m = len(chosen)
        E = sum(slots[i][0] for i in chosen)
        J = sum(i // r for i in range(m))
        assert E <= K * m - r * K * (K + 1) // 2 <= J
        matrix = [[row(entry)[i] for i in chosen] for entry in rows]
        which = list(greedy(matrix))
        assert len(which) == m
        D = det([matrix[j] for j in which])
        changed = det([[row(rows[j], True)[i] for i in chosen] for j in which])
        assert D and D == changed and D % (W**K * p**J) == 0
        total += 1
        deficient += int(m < len(slots))
        exact_order += int(D % p ** (J + 1) != 0)
        nonunit += int(any(gcd(rows[j][0], W) > 1 for j in which))
    print(
        "minors, deficient ranks, exact prime orders, nonunit cases",
        total,
        deficient,
        exact_order,
        nonunit,
    )


def degrees():
    total = sharp = 0
    for r, K in product(range(1, 8), range(1, 7)):
        for counts in product(range(4), repeat=K + 1):
            # Additional columns beyond r in each lower degree.
            m = r * K + sum(counts)
            E = r * K * (K - 1) // 2 + sum(i * a for i, a in enumerate(counts))
            J = sum(i // r for i in range(m))
            assert E <= K * m - r * K * (K + 1) // 2 <= J
            total += 1
            sharp += int(E == J)
    print("degree profiles, sharp comparisons", total, sharp)


def rank_classes():
    # Rows are unit coordinate vectors. Equal class totals for each coordinate
    # over the whole list give scalar second moment without a change of basis.
    total = defective = full = 0
    for m in range(2, 8):
        for step in range(1, 8):
            entries = [(i * step + 1, i % m) for i in range(18 * m)]
            for p in (3, 5, 7, 11, 13, 17, 19):
                for b in range(p):
                    counts = [0] * m
                    for c, j in entries:
                        if c % p == b:
                            counts[j] += 1
                    s = sum(counts)
                    if not s:
                        continue
                    total += 1
                    if min(counts) == 0:
                        assert sum((m * x - s) ** 2 for x in counts) >= s**2
                        defective += 1
                    else:
                        full += 1
    assert total == defective + full and defective * full > 0
    print("nonempty residue classes, defective, full", total, defective, full)


if __name__ == "__main__":
    determinants()
    degrees()
    rank_classes()
