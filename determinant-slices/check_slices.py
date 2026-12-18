"""Finite determinant disintegrations and real section checks."""

from itertools import combinations_with_replacement, product
from math import gcd, prod


def minors(rows):
    if len(rows) == 1:
        ((x, y),) = rows
        return -y, x
    (a, b, c), (d, e, f) = rows
    return b * f - c * e, c * d - a * f, a * e - b * d


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def finite_checks():
    sections = matrices = 0
    for size, moduli in ((2, range(2, 13)), (3, range(2, 5))):
        for mod in moduli:
            vectors = list(product(range(mod), repeat=size))
            for rows in product(vectors, repeat=size - 1):
                a = minors(rows)
                weight = gcd(mod, *a)
                counts = [0] * mod
                for row in vectors:
                    k = dot(a, row) % mod
                    cols = tuple(zip(*rows, row))
                    assert dot(minors(cols[:-1]), cols[-1]) % mod == k
                    counts[k] += 1
                    matrices += 1
                factor = weight * mod ** (size - 1)
                assert counts == [factor if k % weight == 0 else 0 for k in range(mod)]
                sections += 1
    print("finite sections", sections, "matrices", matrices)


def integer_slices(widths, w):
    # Widths and w are measured in units of 1/4.
    # The coarea density is 2 * this numerator / prod(widths).
    total = 0
    for choices in product((-1, 1), repeat=3):
        total += prod(choices) * max(0, w + dot(widths, choices)) ** 2
    return total


def real_checks():
    count = 0
    for widths in combinations_with_replacement(range(1, 25), 3):
        vals = [integer_slices(widths, w) for w in range(sum(widths) + 1)]
        assert vals[-1] == 0
        assert vals == sorted(vals, reverse=True)
        for step in range(1, 21):
            # Both signs of nonzero determinant, integral on the full cube is 8.
            assert 4 * step * sum(vals[4 * step :: 4 * step]) <= 8 * prod(widths)
            count += 1
    print("real section bounds", count)


def example_checks():
    ranks = forced = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        vectors = list(product(range(p), repeat=2))[1:]
        for a in vectors:
            on_line = sum(dot(minors([a]), b) % p == 0 for b in vectors)
            assert on_line * (p + 1) == len(vectors)
            ranks += 1
        for j, k in product(vectors, repeat=2):
            det = dot(minors([j]), k) % p
            if not det:
                continue
            for target in (1, -1):
                solutions = [n for n in range(p) if (n * det - target) % p == 0]
                assert len(solutions) == 1 and solutions[0] != 0
                forced += 1
    print("primitive lines", ranks, "forced numerator checks", forced)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    finite_checks()
    real_checks()
    example_checks()
