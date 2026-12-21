"""Finite orientation and row-subgroup checks for moment intensities."""

from itertools import permutations, product


def check(rows, cols, modulus):
    assert rows > cols
    values = list(product(range(modulus), repeat=cols))
    choices = list(range(len(values)))
    index = {v: i for i, v in enumerate(values)}
    plus = [
        [index[tuple((x + y) % modulus for x, y in zip(v, u))] for u in values]
        for v in values
    ]
    moves = list(permutations(range(rows), 2))
    unseen = set(product(choices, repeat=rows))
    counts = {}
    while unseen:
        base = unseen.pop()
        line = {0}
        for a in base:
            block = set(line)
            for _ in range(modulus - 1):
                block = {plus[u][a] for u in block}
                line.update(block)
        subgroup = frozenset(line)
        # The graph of elementary row additions must be connected
        # over every fixed row subgroup.
        assert subgroup not in counts
        stack = [base]
        size = 0
        while stack:
            item = stack.pop()
            size += 1
            for i, j in moves:
                out = item[:i] + (plus[item[i]][item[j]],) + item[i + 1 :]
                if out in unseen:
                    unseen.remove(out)
                    stack.append(out)
        counts[subgroup] = size
    for subgroup in counts:
        assert (
            sum(s for a, s in counts.items() if a <= subgroup) == len(subgroup) ** rows
        )
    assert sum(counts.values()) == modulus ** (rows * cols)
    return sum(counts.values()), len(counts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    total = orbits = 0
    for r, c, m in [
        (2, 1, 8),
        (3, 1, 9),
        (3, 2, 4),
        (3, 2, 6),
        (4, 2, 3),
        (4, 3, 2),
    ]:
        n, k = check(r, c, m)
        total += n
        orbits += k
    print("Residue matrices", total, "row subgroup orbits", orbits)
