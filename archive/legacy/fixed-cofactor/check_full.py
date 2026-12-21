"""Search the necessary positive-representative model from full-stocks.md.

A nonempty subset of size s gives a state (x, y, z, b), with 1 <= x,y,z <= p
and b = x + y + z - s in [2, 2p - 1]. Appending a column must add b modulo
2p. The equality defining b survives exactly when the number of carries in
x,y,z is twice the carry in b. This test precedes any cyclic inverse theorem.
"""

from itertools import product


def search(p):
    period = 2 * p
    candidates = [
        (x, y, z, x + y + z - 1)
        for x, y, z in product(range(1, p + 1), repeat=3)
        if 3 <= x + y + z <= period
    ]
    nodes = [0] * (p + 2)

    def extend(states, column):
        """Return the new subset states or reject the column."""
        x, y, z, b = column
        extra = {column}
        for i, j, k, r in states:
            u, v, w, s = i + x, j + y, k + z, r + b
            if s in (period, period + 1):
                return None
            if (u > p) + (v > p) + (w > p) != 2 * (s >= period):
                return None
            extra.add(
                (
                    u - p * (u > p),
                    v - p * (v > p),
                    w - p * (w > p),
                    s % period,
                )
            )
        return extra

    def visit(columns, states, available):
        nodes[len(columns)] += 1
        if len(columns) == p + 1:
            raise AssertionError((p, columns))
        # A failed extension remains impossible in all descendants.
        valid = []
        for column in available:
            extra = extend(states, column)
            if extra is not None:
                valid.append((column, extra))
        keep = [column for column, _ in valid]
        for index, (column, extra) in enumerate(valid):
            # Allow repetition and sort only the nondistinguished columns.
            visit(columns + [column], states | extra, keep[index:])

    # Permute the three rows to order one distinguished column.
    for column in candidates:
        if column[0] <= column[1] <= column[2]:
            visit([column], {column}, candidates)
    return nodes[1:]


if __name__ == "__main__":
    expected = {
        3: [6, 38, 43, 0],
        5: [24, 861, 4435, 4266, 935, 0],
        7: [61, 6388, 92975, 248748, 135518, 34643, 7104, 0],
    }
    for prime, counts in expected.items():
        result = search(prime)
        assert result == counts
        print(f"p={prime} full-stock counts by depth {result}")
