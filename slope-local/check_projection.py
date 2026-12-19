"""Check the quotient divisibility and three-edge arithmetic of projection.md."""

from collections import defaultdict
from itertools import product
from math import gcd, prod


def dot(row, column):
    return sum(a * b for a, b in zip(row, column, strict=True))


def lift(primes, residues):
    modulus = prod(primes)
    return (
        sum(
            residue * (modulus // p) * pow(modulus // p, -1, p)
            for p, residue in zip(primes, residues, strict=True)
        )
        % modulus
    )


def examples(rows, common):
    d = len(rows[0])
    primes = [2003, 2011, 2017][: len(rows)]
    x = 2 * common * prod(primes)
    speed = [
        7**i * x + common * lift([2] + primes, [0] + [row[i] for row in rows])
        for i in range(d)
    ]
    positions = {}
    for column in product(range(-1, 2), repeat=d):
        z = dot(speed, column)
        co = tuple(dot(row, column) for row in rows)
        if z <= 0 or not any(co):
            continue
        assert z not in positions
        positions[z] = co
    labels = {
        x + common * lift([2] + primes, [parity, *coords])
        for parity in [0, 1]
        for coords in product(range(-4, 5), repeat=len(rows))
        if any(coords)
    }
    edges = defaultdict(list)
    reversed_edges = defaultdict(list)
    for y in sorted(labels):
        for z in positions:
            if y == z:
                continue
            for b, c in product([1, 2], [-2, -1, 1, 2]):
                a, rem = divmod(-b * y - c * z, x)
                if rem or not a or gcd(a, b, c) != 1:
                    continue
                denom = gcd(x, y, z)
                assert a % (gcd(y, z) // denom) == 0
                assert b % (gcd(x, z) // denom) == 0
                assert c % (gcd(x, y) // denom) == 0
                assert -(b * y + c * z) == a * x
                edges[y].append((z, b, c))
                reversed_edges[z].append((y, b, c))
    return x, positions, edges, reversed_edges


def paths(edges, reversed_edges, start):
    for z, b1, c1 in edges[start]:
        for y2, b2, c2 in reversed_edges[z]:
            for end, b3, c3 in edges[y2]:
                yield b1 * c2 * b3, c1 * b2 * c3, end, (b1, z, b2, y2, b3)


def check(rows, common):
    x, positions, edges, reversed_edges = examples(rows, common)
    direct = triples = cancellation = hidden = repeated = 0
    for y, edges_at_y in edges.items():
        lookup = [(b, c, z, None) for z, b, c in edges_at_y]
        for family in [lookup, list(paths(edges, reversed_edges, y))]:
            first_a, first_b, first_z, _ = family[0]
            first_projection = positions[first_z]
            coordinate = next(i for i, t in enumerate(first_projection) if t)
            big_d = first_b * first_projection[coordinate]
            for a, b, z, record in family:
                assert (a * y + b * z) % x == 0
                projection = positions[z]
                for k, k0 in zip(projection, first_projection, strict=True):
                    assert first_a * b * k == a * first_b * k0
                assert (a * big_d) % b == 0
                if record is None:
                    assert (x * big_d) % b == 0
                    direct += 1
                    continue
                b1, middle, b2, y2, b3 = record
                cy = b2 // (gcd(x, middle) // gcd(x, middle, y2))
                assert (b1 * b3 * x * big_d) % cy == 0
                assert b3 % (cy // gcd(cy, b1 * x * big_d)) == 0
                triples += 1
                cancellation += gcd(a, b) > 1
                hidden += cy != b2
                repeated += y == y2 or z == middle
    return direct, triples, cancellation, hidden, repeated


if __name__ == "__main__":
    cases = [
        [[1, 2]],
        [[2, 1, -1]],
        [[1, 1, 1], [2, 1, -1]],
        [[1, 1, 2, -1], [1, 0, -1, 1]],
        [[1, 1, 2, -1], [1, 0, -1, 1], [1, 1, 1, 1]],
    ]
    totals = [0] * 5
    for rows in cases:
        for g in [1, 2, 9, 60]:
            totals = [x + y for x, y in zip(totals, check(rows, g), strict=True)]
    assert all(totals)
    direct, triples, cancel, hidden, repeated = totals
    print(f"Direct projected edges {direct:,}, three-edge paths {triples:,}.")
    print(
        f"Nontrivial cancellation {cancel:,}, hidden factors {hidden:,}, repeated endpoints {repeated:,}."
    )
