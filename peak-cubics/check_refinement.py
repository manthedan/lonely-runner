"""Exact checks of strip averaging, witness shifts and plane cuts."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd


def prime_levels(q, v):
    for p in range(2, q + 1):
        if q % p or any(p % k == 0 for k in range(2, p)):
            continue
        e = p
        while v % e == 0:
            e *= p
        m = next(j for j in range(1, p) if min((v * j) % e, (-v * j) % e) * 3 >= e)
        yield e, m


def checks():
    lists = ((3, 4, 9), (2, 5, 12), (6, 7, 15))
    rows = list(product(*lists))
    signed = [{x + y - z for x, y, z in product(xs, repeat=3)} for xs in lists]
    forms = cells = tests = shifted = 0
    for a, b, c in product(range(1, 5), range(-5, 6), range(-4, 0)):
        if not b or gcd(a, b, c) != 1:
            continue
        phi = {r: sum(i * j for i, j in zip(r, (a, b, c))) for r in rows}
        sols = [r for r in rows if phi[r] == 0]
        if not sols:
            continue
        forms += 1
        for q in range(1, 18):
            for width in (1, 2, 5):
                # Fejer integration times width squared and list normalization.
                hist = Counter(v + i * q for v in phi.values() for i in range(width))
                exact = sum(k * k for k in hist.values())
                pair_sum = sum(
                    max(0, width - abs(v - w) // q)
                    for v, w in product(phi.values(), repeat=2)
                    if (v - w) % q == 0
                )
                assert exact == pair_sum

                # A maximum set is attained at a window starting on one of the values.
                cell = max(
                    (
                        [
                            r
                            for r, w in phi.items()
                            if (v - w) % q == 0 and v <= w <= v + 2 * q * width
                        ]
                        for v in phi.values()
                    ),
                    key=len,
                )
                assert exact <= len(cell) * len(rows) * width
                cells += 1
                for sol in sols:
                    top = sol.index(max(sol))
                    digits = [
                        (i, e, m) for i in (0, 1) for e, m in prime_levels(q, sol[i])
                    ]
                    groups = defaultdict(list)
                    for row in cell:
                        key = tuple(4 * ((row[i] * m) % e) // e for i, e, m in digits)
                        groups[key].append(row)
                    for part in groups.values():
                        tests += 1
                        anchor = min(part, key=lambda row: row[top])
                        witnesses = set()
                        for row in part:
                            r = tuple(s + x - y for s, x, y in zip(sol, row, anchor))
                            assert all(x in ys for x, ys in zip(r, signed))
                            assert r[top] >= max(sol)
                            value = a * r[0] + b * r[1] + c * r[2]
                            assert abs(value) <= 2 * q * width and value % q == 0
                            assert gcd(*sol[:2]) % gcd(q, *r) == 0
                            shifted += 1
                            witnesses.add(r)
                        assert len(witnesses) == len(part)
    print(
        "forms, integrated cells, refined cells, witnesses",
        forms,
        cells,
        tests,
        shifted,
    )


def planes():
    short = long = equal = 0
    for a, b, c in product(range(1, 6), range(1, 7), range(-7, 0)):
        if gcd(a, b, c) > 1:
            continue
        lines = [
            (u, v, -(a * u + b * v) // c)
            for u, v in product(range(-5, 6), repeat=2)
            if (u or v) and (a * u + b * v) % c == 0
        ]
        for x, y in product(range(1, 8), repeat=2):
            if (a * x + b * y) % c:
                continue
            z = -(a * x + b * y) // c
            for u, v, w in lines:
                if u * y == v * x:
                    assert u * z == w * x and u != 0
                    equal += 1
                else:
                    assert (u * y - v * x) % (abs(c) // gcd(b, c)) == 0
                    short += 1
        for (u, v, w), (i, j, k) in product(lines, repeat=2):
            vec = (v * k - w * j, w * i - u * k, u * j - v * i)
            if any(vec):
                d = gcd(*vec)
                assert tuple(abs(x) // d for x in vec) == (a, b, abs(c))
                long += 1
    print("divisor tests, equal slopes, areas", short, equal, long)


if __name__ == "__main__":
    checks()
    planes()
