"""Exact denominator, row and residue tests for rigidity.md."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd


def denominators():
    checks = repeated = limits = 0
    for j in range(11):
        for x, y, z in product(range(1, 15), repeat=3):
            # A second rational solution with varying reduced denominators.
            a, b, c = j - y, j + 1 - z, x - 2 * j
            u, v, w = x % 9 + 1, y % 8 + 1, z % 7 + 1
            a, u = a // gcd(a, u), u // gcd(a, u)
            b, v = b // gcd(b, v), v // gcd(b, v)
            c, w = c // gcd(c, w), w // gcd(c, w)
            d = max(gcd(u, v), gcd(v, w), gcd(u, w))
            A = (y * c * v - z * b * w) * u
            B = (z * a * w - x * c * u) * v
            C = (x * b * u - y * a * v) * w
            if not A * B * C:
                continue
            g = gcd(A, B, C)
            A, B, C = A // g, B // g, C // g
            assert x * A + y * B + z * C == 0
            assert A * a * v * w + B * b * u * w + C * c * u * v == 0
            for coeff, m, opposite, delta in [
                (C, w, B, a * y * v - b * x * u),
                (B, v, C, a * z * w - c * x * u),
            ]:
                denominator = m // gcd(coeff, m)
                numerator = abs(coeff) // gcd(coeff, m)
                assert delta and denominator <= d * d
                assert opposite * delta % numerator == 0
                assert delta % (numerator // gcd(numerator, opposite)) == 0
                if m * d >= abs(coeff):
                    assert numerator <= d**3
                    limits += 1
                repeated += denominator > 1
                checks += 1
    assert 0 < repeated < checks and 0 < limits < checks
    print(
        "eliminations, nonunit denominators, short numerators", checks, repeated, limits
    )


def divisor_count(value):
    return sum(value % i == 0 for i in range(1, value + 1))


def rows():
    M, H = 22, 11
    row_tests = column_tests = collisions = edges = 0
    for seed in range(12):
        T = {
            z: z * (-1 if z % 3 else 1) * (1 + (z * seed) % H) for z in range(1, M + 1)
        }
        freq = Counter(T.values())
        for value, multiplicity in freq.items():
            assert multiplicity <= divisor_count(abs(value))
        total = 0
        for x in range(1, M + 1):
            count = Counter(t % x for t in T.values())
            cost = sum(n * n for n in count.values())
            total += cost
            for y in range(1, x + 1):
                found = {}
                for z, t in T.items():
                    for B in range(-H, H + 1):
                        if B and (B * y + t) % x == 0:
                            found[z] = B
                            break
                if not found:
                    continue
                row_tests += 1
                edges += len(found)
                values = set(found.values())
                residues = {T[z] % x for z in found}
                assert len(residues) <= len(values)
                assert len(found) ** 2 <= cost * len(residues)
                m = 1 + (3 * y + seed) % 16
                d = max(m // gcd(m, B) for B in values)
                assert len(values) * m <= 2 * H * d * divisor_count(m)
            for z, t in T.items():
                columns = defaultdict(list)
                for B in range(-H, H + 1):
                    if B:
                        for y in range(1, x + 1):
                            if (B * y + t) % x == 0:
                                columns[B].append(y)
                for B, ys in columns.items():
                    g = gcd(B, x)
                    assert t % g == 0 and len(ys) == g
                    assert len({y % (x // g) for y in ys}) == 1
                    column_tests += 1
        bound = 0
        for t, s in product(T.values(), repeat=2):
            bound += M if t == s else divisor_count(abs(t - s))
        assert total <= bound
        collisions += total
    assert min(row_tests, column_tests, collisions, edges) > 0
    print(
        "row tests, selected edges, columns, residue collisions",
        row_tests,
        edges,
        column_tests,
        collisions,
    )


if __name__ == "__main__":
    denominators()
    rows()
