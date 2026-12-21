"""Evaluate the four- and five-column tests on small grids."""

from itertools import permutations, product
from math import comb

P = 1000003


def powers(degree):
    return [
        (a, b, c)
        for a, b, c in product(range(degree + 1), repeat=3)
        if a + b + c <= degree
    ]


def matrix_rank(rows):
    pivots = {}
    for row in rows:
        while any(row):
            pivot = next(i for i, v in enumerate(row) if v)
            if pivot not in pivots:
                inverse = pow(row[pivot], -1, P)
                pivots[pivot] = [(v * inverse) % P for v in row]
                break
            factor = row[pivot]
            row = [(x - factor * y) % P for x, y in zip(row, pivots[pivot])]
    return len(pivots)


def evaluations(points, order, exponents):
    for i, row in enumerate(points):
        # Separate row and column multipliers should preserve the test.
        values = [row[j] * (j + 2) * (i + 1) % P for j in order]
        assert all(values)
        a, b, c, *extra = [v * pow(values[0], -1, P) % P for v in values[1:]]
        base = [a**u * b**v * c**w % P for u, v, w in exponents]
        yield base + [t * value % P for t in extra for value in base]


def main():
    # Homogeneous quadric T3(T1+T2) = T1 T2 + T0².
    plane = []
    for x, y in product(range(1, 10), repeat=2):
        r = (x * y + 1) * pow(x + y, -1, P) % P
        assert (r * (x + y) - x * y - 1) % P == 0
        plane.append((1, x, y, r))
    space = [(1, *indices) for indices in product(range(1, 6), repeat=3)]
    for degree in range(1, 5):
        exponents = powers(degree)
        assert len(exponents) == comb(degree + 3, 3)
        tests = 0
        for order in permutations(range(4)):
            low = matrix_rank(evaluations(plane, order, exponents))
            high = matrix_rank(evaluations(space, order, exponents))
            assert high == len(exponents)
            assert low == high - comb(degree + 1, 3)
            tests += 1
        print("degree", degree, "orders", tests, "surface rank", low, "full rank", high)

    # T4(T1+T2) = T1 T2 + T0 T3 + T0² on a threefold.
    # Keep T4 distinguished while changing the reference among T0,...,T3.
    graph = []
    free = []
    for x, y, z in product(range(1, 7), repeat=3):
        t = (x * y + z + 1) * pow(x + y, -1, P) % P
        assert (t * (x + y) - x * y - z - 1) % P == 0
        graph.append((1, x, y, z, t))
        free.extend(((1, x, y, z, 1), (1, x, y, z, 2)))
    for degree in range(1, 4):
        exponents = powers(degree)
        tests = 0
        for order in permutations(range(4)):
            low = matrix_rank(evaluations(graph, (*order, 4), exponents))
            high = matrix_rank(evaluations(free, (*order, 4), exponents))
            assert high == 2 * len(exponents)
            assert low == high - comb(degree + 1, 3)
            tests += 1
        print("degree", degree, "orders", tests, "graph rank", low, "free rank", high)


if __name__ == "__main__":
    main()
