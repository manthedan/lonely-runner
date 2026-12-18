"""Exact tests for matrix restrictions and lifting equations in planar boxes."""

from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def directions():
    # Check all two-row restrictions on a triple of variables at small primes.
    tests = usable = 0
    for p in (2, 3):
        vectors = list(product(range(p), repeat=3))
        dot = {
            (x, y): sum(a * b for a, b in zip(x, y)) % p
            for x, y in product(vectors, repeat=2)
        }
        for a, b in product(vectors, repeat=2):
            span = {
                tuple((r * i + s * j) % p for i, j in zip(a, b))
                for r, s in product(range(p), repeat=2)
            }
            kernel = [u for u in vectors if not dot[a, u] and not dot[b, u]]
            assert len(span) * len(kernel) == p**3
            for v in vectors[1:]:
                directions = [u for u in kernel if dot[v, u] == 1]
                tests += 1
                assert bool(directions) == (v not in span)
                if not directions:
                    continue
                usable += 1
                assert len(directions) * p == len(kernel)
                u = directions[0]
                x = tuple((i + j) % p for i, j in zip(a, b))
                for r in range(p):
                    y = tuple((i + r * j) % p for i, j in zip(x, u))
                    assert dot[a, y] == dot[a, x]
                    assert dot[b, y] == dot[b, x]
                    assert dot[v, y] == (dot[v, x] + r) % p
    print(tests, "row-span tests,", usable, "usable directions")


def lifting():
    # Form (311, 67), box 4 by 8, C=[[1,-1],[1,2]], denominator 3.
    a, b = 311, 67
    assert gcd(a, b) == 1
    indices = product(range(-4, 5), range(-8, 9))
    columns = {(a * x + b * y): (x, y) for x, y in indices if a * x + b * y > 0}
    assert len(columns) == (9 * 17 - 1) // 2
    supplied = dilates = equations = 0
    for x, y in product(range(-3, 4), repeat=2):
        u, v = x - y, x + 2 * y
        speed = 126 * x - 59 * y
        assert 3 * speed == a * u + b * v
        for c in range(-6, 7):
            z = columns.get(c * speed)
            if z is not None:
                assert (c * u, c * v) == (3 * z[0], 3 * z[1])
                supplied += 1
    for v, z in columns.items():
        for exponent in (1, 2, 3):
            for base in (2, 3):
                r = base**exponent
                if r * v in columns:
                    assert columns[r * v] == tuple(r * x for x in z)
                    dilates += 1
        for w, y in columns.items():
            if v + w in columns:
                target = tuple(i + j for i, j in zip(z, y))
                assert columns[v + w] == target
                equations += 1
    assert min(supplied, dilates, equations) > 0
    print(supplied, "supplied indices,", dilates, "power dilates,", equations, "sums")


if __name__ == "__main__":
    directions()
    lifting()
