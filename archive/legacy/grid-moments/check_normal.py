"""Enumerate projected columns, normal vectors and product multiplicities."""

from collections import Counter
from itertools import product
from math import factorial, gcd, prod


def determinant(rows):
    if not rows:
        return 1
    return sum(
        (-1) ** i * a * determinant(tuple(row[:i] + row[i + 1 :] for row in rows[1:]))
        for i, a in enumerate(rows[0])
    )


def primitive_normal(C, j):
    cofs = tuple(
        (-1) ** i * determinant(tuple(row[:i] + row[i + 1 :] for row in C))
        for i in range(j)
    )
    if not cofs[-1]:
        return ()
    g = gcd(*cofs) * (1 if cofs[-1] > 0 else -1)
    return tuple(x // g for x in cofs)


def projection(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def examine(lengths):
    j = len(lengths)
    H = prod(lengths)
    box = list(product(*(range(-h, h + 1) for h in lengths)))
    normals = Counter()
    counts = Counter()
    for C in product(box, repeat=j - 1):
        a = primitive_normal(C, j)
        if a:
            assert all(projection(a, b) == 0 for b in C)
            normals[a] += 1
            counts["minor choices"] += 1
    for a, n in normals.items():
        R = max(h * abs(x) for h, x in zip(lengths, a, strict=True))
        assert lengths[-1] <= R <= factorial(j - 1) * H
        proj = Counter(projection(a, b) for b in box)
        assert n <= proj[0] ** (j - 1)
        assert max(proj.values()) * R <= (2 * j + 1) ** j * H
        counts["normal vectors"] += 1
        counts["projected columns"] += len(box)
        V = (2, 3, 6, 10, 13, 20, 2**100 + 7, 2**200 + 5)
        del proj[0]
        products = Counter()
        for h, multiplicity in proj.items():
            for v in V:
                products[h * v] += multiplicity
        # Compare the integer product expansion against an independent gcd count.
        squares = sum(n * n for n in products.values())
        direct = 0
        for v, w in product(V, repeat=2):
            g = gcd(v, w)
            limit = max(proj) * g // max(v, w)
            direct += 2 * sum(
                proj[t * v // g] * proj[t * w // g] for t in range(1, limit + 1)
            )
        assert direct == squares
        for s in (1, 3, 6, 12, 2**100 + 7):
            assert sum(n * products[s - x] for x, n in products.items()) <= direct
            counts["shifted sums"] += 1
    return counts


def main():
    totals = Counter()
    for lengths in [(1,), (7,), (1, 6), (3, 5), (1, 1, 1), (1, 2, 4), (2, 2, 3)]:
        totals.update(examine(lengths))
    for key in sorted(totals):
        print(key, totals[key])


if __name__ == "__main__":
    main()
