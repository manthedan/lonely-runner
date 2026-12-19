"""Short projections and the horizontal divisibility test over integers."""

from itertools import product
from math import gcd
from random import Random


def cross(x, y):
    return (
        x[1] * y[2] - x[2] * y[1],
        x[2] * y[0] - x[0] * y[2],
        x[0] * y[1] - x[1] * y[0],
    )


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def matrix(rng):
    basis = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    for _ in range(9):
        i, j = rng.sample(range(3), 2)
        t = rng.choice((-3, -2, -1, 1, 2, 3))
        basis[i] = [a + t * b for a, b in zip(basis[i], basis[j])]
    return basis


def check():
    rng = Random(918)
    matrices = incidences = determinant_tests = extractions = 0
    short_rows = list(product(range(-6, 7), repeat=2))
    for _ in range(2500):
        basis = matrix(rng)
        dual = [cross(basis[j], basis[k]) for j, k in ((1, 2), (2, 0), (0, 1))]
        assert [dot(x, y) for x in basis for y in dual] == [1, 0, 0, 0, 1, 0, 0, 0, 1]
        c = [x[2] for x in basis]
        assert gcd(*c) == 1
        if not c[0]:
            continue
        assert cross(dual[1], dual[2])[2] == c[0]
        matrices += 1
        for e in (2, 3, 5, 6, 7, 10, 11, 13, 15, 17):
            if c[0] % e:
                continue
            rows = [m for m in short_rows if dot(c[1:], m) % e == 0]
            for i, (a, b) in enumerate(rows):
                for x, y in rows[i + 1 :]:
                    assert (a * y - b * x) % e == 0
                    determinant_tests += 1
            t = gcd(e, c[1])
            a = e // t
            b = (-c[2] * pow(c[1] // t, -1, a)) % a
            new = [c[0] // e, c[1] * a // e, (c[1] * b + c[2] * t) // e]
            assert a * t == e
            assert gcd(*new) == 1
            assert all(y % t == 0 and (x - b * (y // t)) % a == 0 for x, y in rows)
            extractions += 1
            if e in (6, 10, 15) or c[1] % e == 0:
                continue
            for x, y in rows:
                if y % e == 0:
                    continue
                z = [y * u - x * v for u, v in zip(dual[1], dual[2])]
                assert all(z[i] % e == 0 for i in range(2))
                assert z[-1] % e != 0
                assert dot(z, basis[0]) == 0
                assert dot(z, basis[1]) * x + dot(z, basis[2]) * y == 0
                incidences += 1
    print(
        f"short rows {matrices:,} projected bases {determinant_tests:,} determinant tests {extractions:,} extractions {incidences:,} modular incidences"
    )


if __name__ == "__main__":
    check()
