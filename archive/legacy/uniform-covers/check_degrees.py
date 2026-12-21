"""Check singular residue classes and small determinant divisibilities.

F = (y - sum(t_i^5))^2 (y - sum(t_i^5) - t_1(t_1-1))^3.
The two graphs meet for t_1 = 0,1. Use the first nonzero y-derivative
as the designated derivative at a point. At intersections its order is 5.
"""

from collections import defaultdict
from itertools import combinations_with_replacement, product
from math import comb, factorial, gcd
from random import Random


def determinant(matrix):
    mat = [list(row) for row in matrix]
    n = len(mat)
    sign = previous = 1
    for k in range(n - 1):
        if not mat[k][k]:
            pivot = next((i for i in range(k + 1, n) if mat[i][k]), None)
            if pivot is None:
                return 0
            mat[k], mat[pivot] = mat[pivot], mat[k]
            sign *= -1
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                v = mat[k][k] * mat[i][j] - mat[k][j] * mat[i][k]
                mat[i][j], rem = divmod(v, previous)
                assert rem == 0
        previous = mat[k][k]
    return sign * mat[-1][-1]


def coefficient(a, b, k):
    """kth derivative in Y at zero of (a+Y)^2 (b+Y)^3."""
    return factorial(k) * sum(
        comb(2, i) * comb(3, k - i) * a ** (2 - i) * b ** (3 - k + i)
        for i in range(max(k - 3, 0), min(2, k) + 1)
    )


def classes(d, p):
    raw = defaultdict(set)
    good = defaultdict(set)
    for q in (1, 2, 3):
        if q % p == 0:
            continue
        for nums in product(range(-7, 13), repeat=d - 1):
            if gcd(q, *nums) != 1:
                continue
            gap = nums[0] * (nums[0] - q) * q**3
            for shift in {0, gap}:
                y = sum(m**5 for m in nums) + shift
                v = (q**5, *(m * q**4 for m in nums), y)
                key = tuple((w * pow(v[0], -1, p)) % p for w in v[1:])
                # Both graph differences are scaled by q^5, a p-unit.
                derivatives = [coefficient(shift, shift - gap, k) for k in range(6)]
                order = next(k for k, val in enumerate(derivatives) if val)
                assert order == (5 if gap == 0 else 3 if shift else 2)
                raw[key].add(order)
                if derivatives[order] % p:
                    residue_order = next(
                        k for k, val in enumerate(derivatives) if val % p
                    )
                    assert residue_order == order
                    good[key].add((order, v))
    assert all(len({j for j, _ in points}) == 1 for points in good.values())
    return sum(len(s) > 1 for s in raw.values()), good


def check(d):
    rng = Random(180 + d)
    indices = list(combinations_with_replacement(range(d + 1), 2))
    size = len(indices)
    min_order = sum(sorted(sum(e) for e in product(range(size), repeat=d - 1))[:size])
    raw = groups = tested = nonzero = 0
    for p in (2, 3, 5, 7, 11, 13):
        bad, good = classes(d, p)
        raw += bad
        groups += len(good)
        for key in sorted(good):
            rows = sorted(good[key])
            if len(rows) < size:
                continue
            for _ in range(5):
                chosen = rng.sample(rows, size)
                matrix = [[v[i] * v[j] for i, j in indices] for _, v in chosen]
                delta = determinant(matrix)
                assert delta % (p**min_order) == 0
                tested += 1
                nonzero += bool(delta)
    assert raw > 0 and nonzero > 0
    print(
        f"d={d}: {raw} mixed-order classes before filtering, "
        f"{groups} good classes, {tested} determinants divisible by "
        f"p^{min_order} ({nonzero} nonzero)"
    )


if __name__ == "__main__":
    check(2)
    check(3)
