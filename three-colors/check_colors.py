"""Check the explicit certificates in five.md and lattice examples, standard Python."""

import re
from itertools import combinations, combinations_with_replacement, product
from math import gcd, isqrt
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
SIGNS = [(1, 1), (1, -1), (-1, -1), (-1, 1)]
# Twice the coordinates relative to independent u,v,c.
INPUTS = (
    [(2, 0, 0), (-2, 0, 0), (0, 2, 0), (0, -2, 0), (0, 0, 2)]
    + [(s, t, -1) for s, t in SIGNS]
    + [(0, 0, 0)]
)
OUTPUTS = [(s, t, 1) for s, t in SIGNS] + [(0, 0, -2)]


def certificates():
    # The source and the GitHub edition differ only in math delimiters here.
    table = (HERE / "five.md").read_text(encoding="utf-8")
    table = table.replace("$`", "$").replace("`$", "$")
    letters = "ULVDCABEFO"
    checks = pair_checks = 0
    prohibited = {inds: set() for inds in combinations(range(5), 4)}
    for line in table.splitlines():
        if not line.startswith("|123"):
            continue
        outputs, signs, *expressions = line.strip("|").split("|")
        rows = []
        signs = tuple({"+": 1, "−": -1}[s] for s in signs)
        inds = tuple(int(i) - 1 for i in outputs)
        assert len(inds) == len(signs) == len(expressions) == 4
        for i, expression in zip(inds, expressions):
            row = [0] * 10
            tokens = re.findall(r"([+-]?)([0-9]*)([A-Z])", expression)
            assert "$" + "".join("".join(t) for t in tokens) + "$" == expression
            for s, n, x in tokens:
                row[letters.index(x)] += (-1 if s == "-" else 1) * int(n or 1)
            assert sum(row) == 2
            assert tuple(
                sum(a * b for a, b in zip(row, xs)) for xs in zip(*INPUTS)
            ) == tuple(2 * v for v in OUTPUTS[i])
            rows.append(row)
        for i, j in combinations(range(4), 2):
            assert (
                sum(abs(signs[i] * a - signs[j] * b) for a, b in zip(rows[i], rows[j]))
                <= 4
            )
            pair_checks += 1
        for k, eps, sg in product(range(4), (-1, 1), (-1, 1)):
            pairs = sorted(
                ((k + eps * i) % 4 if i < 4 else 4, sg * s) for i, s in zip(inds, signs)
            )
            prohibited[tuple(i for i, _ in pairs)].add(tuple(s for _, s in pairs))
        checks += 1
    assert checks == 7 and pair_checks == 42
    for inds, ruled_out in prohibited.items():
        for s in product((-1, 1), repeat=4):
            remaining = (
                s[0] == s[2] == -s[1] == -s[3]
                if 4 not in inds
                else sum(x == s[3] for x in s) == 3
            )
            assert (s not in ruled_out) == remaining
    print(
        f"five-output certificates: {checks} matrices, {pair_checks} row pairs, 80 sign patterns"
    )


def scalar():
    count = 0
    for q, r, s in product(range(-8, 9), repeat=3):
        t = q - r - s
        for p in range(min(q, s, q - r), max(q, s, q - r) + 1):
            lhs = q - p, r + s + p, q - r, p - s
            rhs = p, q, r, s, t
            assert sum(lhs) == sum(rhs)
            assert sum(map(abs, lhs)) <= sum(map(abs, rhs))
            x = [INPUTS[i] for i in (3, 4, 5, 6)]
            for j in range(3):
                assert sum(a * u[j] for a, u in zip(lhs, x)) == sum(
                    a * u[j] for a, u in zip(rhs, OUTPUTS)
                )
            count += 1
    print(f"scalar and vector identities: {count} choices")


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


def residues():
    count = 0
    # All unit normalizations of relations, up to permuting the four entries.
    for p in filter(prime, range(2, 44)):
        for b in combinations_with_replacement(range(1, p), 4):
            if sum(b) != 2 * p:
                continue
            a = [tuple((k * x) % p for x in b) for k in range(1, p)]
            if any(sum(t) != 2 * p for t in a):
                continue
            rows = []
            for i in range(4):
                row = list(next(t for t in a if t[i] == p - 1))
                row[i] -= p
                assert sum(row) == p
                rows.append(row)
            for u, v in combinations(rows, 2):
                assert all(x + y >= 0 for x, y in zip(u, v))
                assert sum(abs(x - y) for x, y in zip(u, v)) <= 2 * p
            count += 1
    print(
        f"saturation matrices: {count} normalized residue patterns, primes through 43"
    )


def dot(a, b):
    return sum(s * t for s, t in zip(a, b))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def minus(a, b):
    return tuple(x - y for x, y in zip(a, b))


def rank(rows):
    # Rational Gaussian elimination with denominator clearing.
    basis = {}
    for row in rows:
        r = list(row)
        for i in range(len(r)):
            if not r[i]:
                continue
            if i not in basis:
                g = gcd(*r)
                basis[i] = tuple(x // g for x in r)
                break
            b = basis[i]
            r = [b[i] * x - r[i] * y for x, y in zip(r, b)]
    return len(basis)


def quadratic_rank(points):
    return rank(
        (1, x, y, z, x * x, x * y, x * z, y * y, y * z, z * z) for x, y, z in points
    )


def saturation(points):
    if len(points) < 2:
        return 0
    cols = [minus(x, points[0]) for x in points[1:]]
    r = rank(cols)
    if r == 1:
        assert gcd(*(x for v in cols for x in v)) == 1
        return r
    g = 0
    for a, b in combinations(cols, 2):
        n = cross(a, b)
        if r == 2:
            g = gcd(g, *n)
        else:
            for c in cols:
                g = gcd(g, dot(n, c))
                if g == 1:
                    return r
        if g == 1:
            return r
    assert g == 1, (points, r, g)
    return r


def facets(columns):
    normals = set()
    for a, b in combinations(columns, 2):
        n = cross(a, b)
        if not any(n):
            continue
        g = gcd(*n)
        if next(x for x in n if x) < 0:
            g = -g
        normals.add(tuple(x // g for x in n))
    return [(n, sum(abs(dot(n, c)) for c in columns)) for n in normals]


def sites(ctr, columns, den):
    """Closed and interior lattice sites for (ctr+sum[-1,1]column)/den."""
    fac = facets(columns)
    assert rank(columns) == 3
    box = []
    for center, row in zip(ctr, zip(*columns)):
        width = sum(map(abs, row))
        box.append(range(-((width - center) // den), (width + center) // den + 1))
    closed = []
    interior = []
    for x in product(*box):
        d = tuple(den * b - a for a, b in zip(ctr, x))
        inside = True
        for n, w in fac:
            val = abs(dot(d, n))
            if val > w:
                break
            if val == w:
                inside = False
        else:
            closed.append(x)
            if inside:
                interior.append(x)
    return closed, interior


def geometric():
    # The two asymmetric examples have an affinely spanning single color.
    examples = [
        ((6, 8, 7), [(-1, -2, 1), (2, 6, 6), (-5, 0, 5), (2, 6, 6), (-5, 3, -5)], 11),
        ((2, 1, 6), [(-4, 6, -6), (-4, 1, 6), (-4, -2, -4), (-6, -3, -3)], 10),
    ]
    rng = Random(17351)
    while len(examples) < 1800:
        cols = [
            tuple(rng.randrange(-5, 6) for _ in range(3))
            for _ in range(rng.randrange(3, 8))
        ]
        if rank(cols) != 3:
            continue
        den = rng.randrange(8, 16)
        ctr = tuple(rng.randrange(-den, den + 1) for _ in range(3))
        examples.append((ctr, cols, den))
    # Characters up to a unit.
    chars = [
        h
        for h in product(range(3), repeat=3)
        if any(h) and next(x for x in h if x) == 1
    ]
    sat = miss = large = spanning = hit9 = 0
    for ctr, cols, den in examples:
        for points in sites(ctr, cols, den):
            r = saturation(points)
            sat += 1
            qrank = None
            for h in chars:
                colors = {}
                for x in points:
                    colors.setdefault(dot(x, h) % 3, []).append(x)
                    if len(colors) == 3:
                        break
                if len(colors) == 3:
                    continue
                miss += 1
                if qrank is None:
                    qrank = quadratic_rank(points)
                    assert qrank < 10
                hit9 += qrank == 9
                large += len(points) >= 10
                if r == 3:
                    spanning += any(
                        rank((1,) + x for x in c) == 4 for c in colors.values()
                    )
    assert spanning >= 2 and hit9 > 0 and large > 0
    print(
        f"geometry: {sat} site sets, {miss} missing-color tests, {large} with ten or more sites,"
        f" {hit9} rank nine, {spanning} with one color spanning"
    )


def translated_example():
    # Coordinate values are already integral, u=2e1, v=2e2, c=2e3.
    columns = [(1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1)]
    closed, _ = sites((0, 0, -2), columns, 1)
    assert all(x in closed for x in INPUTS)
    assert [y in closed for y in OUTPUTS] == [False] * 4 + [True]
    # Inputs do interpolate quadratics. The extra site prevents a counterexample.
    assert quadratic_rank(INPUTS) == 10
    print("translated five-output example: rank ten, only output five in the body")


if __name__ == "__main__":
    certificates()
    scalar()
    residues()
    geometric()
    translated_example()
