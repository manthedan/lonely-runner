"""Exact checks for floor programs and central lifts of Heisenberg coefficients."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import floor
from random import Random


def add(*terms):
    out = {}
    for row in terms:
        for i, v in row.items():
            out[i] = out.get(i, 0) + v
    return {i: v for i, v in out.items() if v}


def scale(c, row):
    return {i: c * v for i, v in row.items() if c * v}


def run_program(values):
    # For a fixed input all ordinary polynomial entries specialize to rationals.
    rows = [{}]
    products = {}

    def append(row):
        rows.append(row)
        return {len(rows) - 1: F(1)}

    def mul(i, j):
        if i > j:
            return mul(j, i)
        if not i:
            return {j: F(1)}
        if (i, j) not in products:
            a, b = rows[i], rows[j]
            q = add(
                multiply(a, {j: F(1)}),
                multiply(b, {i: F(1)}),
                scale(-1, multiply(a, b)),
            )
            products[i, j] = scale(-1, append(scale(-1, q)))
        return products[i, j]

    def multiply(a, b):
        return add(
            *(scale(x * y, mul(i, j)) for i, x in a.items() for j, y in b.items())
        )

    a, b, c, d = values
    n = append({0: a})
    m = append(add({0: b}, scale(c, n)))
    p = append(add({0: d}, multiply(n, m)))
    q = append(add(scale(b, multiply(m, p)), scale(a, multiply(m, m))))
    expected = [floor(a), floor(b + c * floor(a))]
    u, v = expected
    w = floor(d + u * v)
    target = floor(b * v * w + a * v * v)
    integers = [1]
    fractions = []
    for row in rows[1:]:
        value = sum((integers[i] * x for i, x in row.items()), F(0))
        integers.append(floor(value))
        fractions.append(value % 1)
    assert (
        integers[1:3] == expected
        and integers[next(iter(p))] == w
        and integers[next(iter(q))] == target
    )
    for (i, j), row in products.items():
        assert integers[i] * integers[j] == sum(integers[k] * x for k, x in row.items())
    return rows, fractions, len(products)


def check_programs(rng):
    total = moved = 0
    for _ in range(1500):
        rows, reduced, n = run_program(
            [F(rng.randint(-15, 15), rng.randint(1, 8)) for _ in range(4)]
        )
        total += n
        s = len(reduced)
        g = [[F(i == j) for j in range(s + 1)] for i in range(s + 1)]
        for i, row in enumerate(rows[1:], 1):
            for j, v in row.items():
                g[s - i][s - j] = -v if j else v
        # Arbitrary integral elementary column changes preserve the right coset.
        for _ in range(2 * s):
            j = rng.randint(1, s)
            i = rng.randrange(j)
            a = rng.randint(-7, 7)
            for b in range(i + 1):
                g[b][j] += a * g[b][i]
            moved += 1
        for i in reversed(range(s)):
            a = floor(g[i][s])
            for b in range(i + 1):
                g[b][s] -= a * g[b][i]
        assert [g[i][s] for i in reversed(range(s))] == reduced
    print("Compared", total, "compiled products and", moved, "column operations")


def plus(*terms):
    return tuple(map(sum, zip(*terms)))


def neg(x):
    return tuple(-t for t in x)


def quad(a, b):
    return a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[1] * b[1]


def law(u, v):
    # Logarithms divided by 2, so the half-bracket term has coefficient one.
    a, b, c = u
    x, y, z = v
    return plus(a, x), plus(b, y), plus(c, z, quad(a, y), neg(quad(b, x)))


def change(u, C):
    # Precomposition by C on two linear rows and one quadratic row.
    x, y = C

    def lin(a):
        return tuple(a[0] * s + a[1] * t for s, t in zip(x, y))

    def scaled(r, v):
        return tuple(r * t for t in v)

    a, b, (c, d, e) = u
    return (
        lin(a),
        lin(b),
        plus(scaled(c, quad(x, x)), scaled(d, quad(x, y)), scaled(e, quad(y, y))),
    )


def check_lifts(rng):
    trials = modes = vanished = 0
    for p in (2, 3, 5, 7, 11):
        m = p - 1
        for t in range(45):
            # det C=1/p and C congruent to the identity modulo m.
            C = ((F(1, p), 0), (F(m * rng.randint(-2, 2), p), 1))

            def data(mult=1):
                return tuple(
                    tuple(mult * rng.randint(-4, 4) for _ in range(n))
                    for n in (2, 2, 3)
                )

            u, v = data(), data(m)
            r = data(m * p * p)
            central = ((0, 0), (0, 0), v[2])
            assert law(u, central) == law(central, u)
            assert law(law(u, v), r) == law(u, law(v, r))
            assert change(law(u, v), C) == law(change(u, C), change(v, C))
            assert all(a % m == 0 for row in change(r, C) for a in row)
            trials += 1
            if p > 5 or t >= 9:
                continue
            z = rng.choice([(1, 0, 0), (0, 1, 0), (0, 0, 1), (p, 0, 0), (p * p, 0, 0)])
            co = []
            for j in range(3):
                r = ((0, 0), (0, 0), tuple(m * int(j == i) for i in range(3)))
                h = sum(a * b for a, b in zip(z, change(r, C)[2])) * p * p / m
                assert h == int(h)
                co.append(int(h) % (p * p))
            hist = Counter(
                (a * x + b * y + c * w) % (p * p)
                for x, y, w in product(range(p * p), repeat=3)
                for a, b, c in [co]
            )
            assert len(set(hist.values())) == 1
            assert (len(hist) == 1) == (co == [0, 0, 0])
            modes += 1
            vanished += int(len(hist) > 1)
    assert 0 < vanished < modes
    print(
        "Checked",
        trials,
        "Heisenberg changes and",
        modes,
        "central lift averages with",
        vanished,
        "vanishing",
    )


if __name__ == "__main__":
    seed = Random(190317)
    check_programs(seed)
    check_lifts(seed)
