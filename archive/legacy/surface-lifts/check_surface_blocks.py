"""Check the four-slot lattice and the rank from pairs on a plane."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd
from random import Random

PAIRS = tuple(combinations(range(4), 2))


def determinant(matrix):
    """Bareiss elimination with exact divisions."""
    table = [list(row) for row in matrix]
    sign = previous = 1
    for i in range(len(table) - 1):
        pivot = next((j for j in range(i, len(table)) if table[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            table[pivot], table[i] = table[i], table[pivot]
            sign *= -1
        x = table[i][i]
        for j in range(i + 1, len(table)):
            for k in range(i + 1, len(table)):
                value = table[j][k] * x - table[j][i] * table[i][k]
                table[j][k], rem = divmod(value, previous)
                assert rem == 0
        previous = x
    return sign * table[-1][-1]


def lattice(modulus, z, rng):
    weights = tuple(z[i] * z[j] for i, j in PAIRS)
    generators = [weights]
    for i in range(4):
        generators.append(
            tuple(modulus * w * (i in ij) for w, ij in zip(weights, PAIRS))
        )
    for i in range(6):
        generators.append(tuple(modulus**2 * (j == i) for j in range(6)))
    index = 0
    count = 0
    for block in combinations(generators, 6):
        index = gcd(index, determinant(block))
        count += 1
    assert index == modulus**7

    # A collision of two coefficient vectors gives a dual element c/M².
    bound = 0
    while (bound + 1) ** 6 <= modulus**5:
        bound += 1
    residues = {}
    for vector in product(range(bound + 1), repeat=6):
        key = tuple(
            sum(x * y for x, y in zip(g, vector)) % modulus**2 for g in generators[:5]
        )
        if key in residues:
            candidate = tuple(x - y for x, y in zip(vector, residues[key]))
            break
        residues[key] = vector
    else:
        raise AssertionError("missing collision")
    assert 0 < max(map(abs, candidate)) ** 6 <= modulus**5

    units = [v for v in range(1, modulus) if gcd(v, modulus) == 1]
    checks = 0
    for y in units:
        for _ in range(11):
            c = [rng.choice(units) + rng.randint(-3, 3) * modulus for _ in range(4)]
            b = [
                (pow(y, -1, modulus) * ci * zi) % modulus + rng.randint(-3, 3) * modulus
                for ci, zi in zip(c, z)
            ]
            products = []
            for pair in PAIRS:
                value = 1
                for j in range(4):
                    value *= b[j] if j in pair else c[j]
                products.append(value)
            assert sum(x * y for x, y in zip(candidate, products)) % modulus**2 == 0
            checks += 1
    return count, checks


def cross(x, y):
    return (
        x[1] * y[2] - x[2] * y[1],
        x[2] * y[0] - x[0] * y[2],
        x[0] * y[1] - x[1] * y[0],
    )


def evaluate(line, point):
    return sum(x * y for x, y in zip(line, point))


def pole_test(rng, n):
    examples = 0
    for _ in range(n):
        # Four generic ratios of linear forms in three variables.
        while True:
            lines = [tuple(rng.randint(-15, 15) for _ in range(3)) for _ in range(8)]
            if all(determinant(block) for block in combinations(lines, 3)):
                break
        matrix = []
        for p, q in PAIRS:
            point = cross(lines[p + 4], lines[q + 4])
            row = []
            for pair in PAIRS:
                value = 1
                for j in range(4):
                    value *= evaluate(lines[j if j in pair else j + 4], point)
                row.append(value)
                assert bool(value) == (pair == (p, q))
            matrix.append(row)
        assert determinant(matrix)
        examples += 1
    return examples


def ordinary_test(rng, n):
    # Each conic is a union of two lines, so intersections have length four.
    while True:
        lines = [tuple(rng.randint(-101, 101) for _ in range(3)) for _ in range(2 * n)]
        if all(determinant(block) for block in combinations(lines, 3)):
            break
    pairs = tuple(combinations(range(n), 2))
    blocks = []
    points = []
    for i, j in pairs:
        for a, b in product(range(2), repeat=2):
            x, y, z = cross(lines[2 * i + a], lines[2 * j + b])
            assert z
            points.append((Fraction(x, z), Fraction(y, z), 1))
            blocks.append((i, j))

    def linear(x, t):
        return x[0] + t * x[1]

    for t in range(1 + len(points) ** 2):
        if len({linear(x, t) for x in points}) == len(points):
            break
    # Compute the diagonal blocks of the reference evaluation matrix and
    # independently verify all off-diagonal entries vanish.
    columns = {}
    for pair in pairs:
        columns[pair] = []
        for p, target in zip(points, blocks):
            value = 1
            for i in range(n):
                if i not in pair:
                    value *= evaluate(lines[2 * i], p) * evaluate(lines[2 * i + 1], p)
            if pair != target:
                assert value == 0
            else:
                row = [value * linear(p, t) ** power for power in range(4)]
                columns[pair].append([int(v * pscale(row)) for v in row])
        assert determinant(columns[pair])
    return len(points)


def pscale(row):
    multiplier = 1
    for v in row:
        multiplier *= v.denominator
    return multiplier


def main():
    rng = Random(1729)
    minors = points = 0
    moduli = (2, 3, 4, 5, 6, 8, 9, 10, 12, 15)
    for m in moduli:
        units = [v for v in range(1, m) if gcd(v, m) == 1]
        for _ in range(2):
            z = [rng.choice(units) for _ in range(4)]
            a, b = lattice(m, z, rng)
            minors += a
            points += b
    print("four-slot generator minors", minors)
    print("dual integrality tests", points)
    print("pole-intersection matrices", pole_test(rng, 40))
    print("ordinary-pair ranks", [ordinary_test(rng, n) for n in range(3, 10)])


if __name__ == "__main__":
    main()
