"""Finite checks on the rank and multiplication steps."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm


def rank(rows):
    if not rows:
        return 0
    a = [list(map(Fraction, row)) for row in rows]
    r = 0
    for i in range(len(a[0])):
        p = next((j for j in range(r, len(a)) if a[j][i]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        x = a[r][i]
        a[r] = [v / x for v in a[r]]
        for j in range(r + 1, len(a)):
            t = a[j][i]
            a[j] = [v - t * w for v, w in zip(a[j], a[r])]
        r += 1
    return r


def bases():
    cases = 0
    for n in range(3, 6):
        for k in (1, 2, 3):
            for a in product(range(-2, 3), repeat=n - 2):
                # Columns partitioned into the first pair and the tail.
                row = [k, -k, *a]
                basis = [
                    [1, 1, *([0] * (n - 2))],
                    [Fraction(-sum(a), k), 0, *([1] * (n - 2))],
                ]
                # Complete using earlier tail coordinate directions.
                for i in range(len(a) - 1):
                    basis.append(
                        [Fraction(-a[i], k), 0, *[int(j == i) for j in range(n - 2)]]
                    )
                c = lcm(*(Fraction(x).denominator for b in basis for x in b))
                scaled = [[int(x * c) for x in b] for b in basis]
                assert rank(scaled) == n - 1
                assert all(sum(x * y for x, y in zip(row, b)) == 0 for b in scaled)
                rows = list(zip(*scaled))
                assert all(next(x for x in p if x) == c for p in rows)
                for i, j in combinations(range(n), 2):
                    eq = [int(z == i) - int(z == j) for z in range(n)]
                    assert (rows[i] == rows[j]) == (rank([row, eq]) == 1)
                    assert (rank([rows[i], rows[j]]) == 2) == (rows[i] != rows[j])
                cases += 1
    print(cases, "columns-condition bases")


def schur():
    # Ordered differences of the six coordinate vectors give 15 forms.
    edges = list(combinations(range(6), 2))

    def diff(e):
        a, b = e
        return [int(i == b) - int(i == a) for i in range(6)]

    triangles = []
    for i, j, k in combinations(range(6), 3):
        e, f, g = (i, j), (j, k), (i, k)
        assert [a + b for a, b in zip(diff(e), diff(f))] == diff(g)
        assert rank([diff(e), diff(f)]) == 2
        triangles.append(sum(1 << edges.index(t) for t in (e, f, g)))
    least = min(
        sum((color & mask) in (0, mask) for mask in triangles)
        for color in range(1 << len(edges))
    )
    assert least == 2
    print(1 << len(edges), "two-colorings with full-rank Schur triples")


def powers():
    checks = 0
    for e in (1, 2, 3):
        for i, j in product(range(4), repeat=2):
            base = 2**i * 3**j
            for a, b in product(range(2), repeat=2):
                for n in (-3, -1, 1, 3):
                    c = 5**a * 7**b * base * n
                    for d in (1, 2, 3, 4, 6, 8, 9, 12):
                        x, y = 0, 0
                        t = d
                        while t % 2 == 0:
                            x += 1
                            t //= 2
                        while t % 3 == 0:
                            y += 1
                            t //= 3
                        assert t == 1
                        assert d**e * c == n * 5**a * 7**b * 2 ** (i + e * x) * 3 ** (
                            j + e * y
                        )
                        checks += 1
    print(checks, "signed power-dilation identities")


def winners():
    checks = 0
    for v in range(1, 30):
        for k in (2, 3, 5, 6, 11):
            for rivals in (
                list(range(1, v)),
                [a for a in range(1, v) if gcd(a, v) > 1],
                [a for a in range(1, v) if a % 3 == 1],
                [a for a in range(1, v) if v % a == 0],
            ):
                small = sum(all(n * a % v for a in rivals) for n in range(v))
                big = sum(
                    all(n * (k * a) % (k * v) for a in rivals) for n in range(k * v)
                )
                assert big == k * small
                checks += 1
    print(checks, "scaled center elections")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    bases()
    schur()
    powers()
    winners()
