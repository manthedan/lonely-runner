"""Integer versions of the finite entropy inequalities in independence.md."""

from itertools import product
from math import prod


def exponential(counts):
    # Product n_i^{n_i}; H = log(n) - log(product)/n.
    return prod(t**t for t in counts)


def information(table):
    # Return exp(n I(rows;columns)) as numerator and denominator.
    rows = [sum(row) for row in table]
    columns = [sum(column) for column in zip(*table)]
    n = sum(rows)
    return (
        n**n * prod(exponential(row) for row in table),
        exponential(rows) * exponential(columns),
    )


def independent(table):
    rows = [sum(row) for row in table]
    columns = [sum(column) for column in zip(*table)]
    n = sum(rows)
    return all(
        n * x == rows[i] * columns[j]
        for i, row in enumerate(table)
        for j, x in enumerate(row)
    )


def verify():
    comparisons = equal = 0
    for entries in product(range(4), repeat=6):
        if not any(entries):
            continue
        table = [entries[:2], entries[2:4], entries[4:]]
        full = information(table)
        assert full[0] >= full[1]
        assert (full[0] == full[1]) == independent(table)
        equal += int(independent(table))
        for k in range(3):
            merged = [
                table[k],
                [a + b for a, b in zip(table[(k + 1) % 3], table[(k + 2) % 3])],
            ]
            coarse = information(merged)
            assert coarse[0] >= coarse[1]
            assert (coarse[0] == coarse[1]) == independent(merged)
            assert full[0] * coarse[1] >= coarse[0] * full[1]
            comparisons += 1
    print(
        f"{comparisons} entropy refinement inequalities, {equal} independent fine tables"
    )


if __name__ == "__main__":
    verify()
