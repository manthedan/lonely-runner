"""Exact quotient tests for an arbitrary number of zero-speed directions."""

from itertools import combinations
from random import Random


def det2(x, y):
    return x[0] * y[1] - x[1] * y[0]


def evaluate(row, x):
    return sum(a * b for a, b in zip(row, x))


def combine(weights, rows):
    return [evaluate(weights, x) for x in zip(*rows)]


def one_system(rng, rank, k, p):
    dim = k + 1
    # Horizontal columns followed by their true numerators.
    original = [[int(i == j) for i in range(dim)] for j in range(k)]
    original[0][0] = p
    original[0][-1] = 1
    for j in range(rank, k - 1):
        original[0][j] = rng.randint(-20, 20)
    speed = [rng.randint(1, 50) if j < rank else 0 for j in range(dim)]
    selected = original[:-1]
    nrows = len(selected)
    change = [[int(i == j) for i in range(nrows)] for j in range(nrows)]
    lam = [int(i == 0) for i in range(nrows)]
    for i in range(rank, nrows):
        lam[i] = -selected[0][i]
    if nrows > 1:
        for _ in range(10):
            i, j = rng.sample(range(nrows), 2)
            m = rng.randint(-3, 3)
            change[i] = [x + m * y for x, y in zip(change[i], change[j])]
            lam[j] -= m * lam[i]
    rows = [combine(x, selected) for x in change]
    relation = combine(lam, rows)
    assert relation == [p] + [0] * (k - 1) + [1]
    assert all(evaluate([1] + [0] * (k - 1) + [-p], x) == 0 for x in rows)
    coeff = [[evaluate(speed, x), x[-1]] for x in rows]
    choices = []
    if rank == 1:
        choices = [i for i, x in enumerate(coeff) if x[1] % p]
        if not choices:
            return 0
        ind = [choices[0]]
        value = coeff[ind[0]][1]
    else:
        for i, j in combinations(range(nrows), 2):
            value = det2(coeff[i], coeff[j])
            if value % p:
                ind = [i, j]
                break
        else:
            return 0
    # Clear the retained minor and test the kernel projections.
    for i, row in enumerate(rows):
        if i in ind:
            continue
        if rank == 1:
            eliminate = [coeff[i][1]]
        else:
            a, b = ind
            eliminate = [det2(coeff[i], coeff[b]), det2(coeff[a], coeff[i])]
        kernel = combine(
            [value] + [-x for x in eliminate], [row] + [rows[j] for j in ind]
        )
        assert not any(kernel[:rank])
        assert kernel[-1] == evaluate(kernel, speed) == 0
    if rank == 1:
        assert rows[ind[0]][0] and rows[ind[0]][0] % p == 0
    else:
        area = det2(rows[ind[0]], rows[ind[1]])
        assert area and area % p == 0
    # Last horizontal direction is in U but outside the selected span.
    assert all(row[k - 1] == 0 for row in rows)
    assert original[-1][k - 1] == 1
    return 1


if __name__ == "__main__":
    rng = Random(707)
    counts = []
    for rank in (1, 2):
        count = 0
        for k in range(rank + 1, 10):
            for p in (3, 5, 7, 13, 29, 103):
                for _ in range(110):
                    count += one_system(rng, rank, k, p)
        counts.append(count)
    print(f"quotients {counts[0]:,} rank-one systems {counts[1]:,} rank-two systems")
