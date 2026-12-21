"""Exact finite diagnostics for the rank and product bounds."""

from itertools import product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def rank_mod_p(rows, p):
    if not rows:
        return 0
    r = 0
    for col in range(len(rows[0])):
        pivot = next((j for j in range(r, len(rows)) if rows[j][col] % p), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        inv = pow(rows[r][col], -1, p)
        for j in range(r + 1, len(rows)):
            t = rows[j][col] * inv % p
            if t:
                for k in range(col, len(rows[j])):
                    rows[j][k] = (rows[j][k] - t * rows[r][k]) % p
        r += 1
    return r


def directions(k):
    return [(1, 0)] + [(j, 1) for j in range(k - 1)]


def rank(p, q, h):
    """Work separately in each homogeneous degree."""
    n = sum(h)
    if n > 2 * q - 2:
        return 0
    f = [1]
    for (a, b), e in zip(directions(len(h)), h, strict=True):
        for _ in range(e):
            f = [(a * x + b * y) % p for x, y in zip([0] + f, f + [0], strict=True)]
    out = []
    for e in range(2 * q - 1 - n):
        rows = [
            [
                f[i - j] if 0 <= i - j <= n else 0
                for j in range(max(0, e + 1 - q), min(e + 1, q))
            ]
            for i in range(max(0, e + n + 1 - q), min(e + n + 1, q))
        ]
        out.append(rank_mod_p(rows, p))
    assert out == out[::-1]
    return sum(out)


def test_ranks(rng):
    samples = equalities = 0
    for p, q in (
        (2, 2),
        (2, 4),
        (2, 8),
        (2, 16),
        (3, 3),
        (3, 9),
        (3, 27),
        (5, 5),
        (5, 25),
        (7, 7),
    ):
        for k in range(1, p + 2):
            if (q + 1) ** k <= 1200:
                inputs = product(range(q + 1), repeat=k)
            else:
                inputs = []
                for _ in range(90):
                    h = [0] * k
                    for _ in range(rng.randrange(1, 2 * q + 1)):
                        j = rng.randrange(k)
                        h[j] = min(q, h[j] + 1)
                    inputs.append(h)
            for h in inputs:
                n = sum(h)
                gap = max(2 * max(h) - n, max(k - 2, 0) * (q // p))
                bound = max(2 * q - n, 0) ** 2 - gap**2
                actual = 4 * rank(p, q, h)
                assert actual >= bound
                samples += 1
                equalities += actual == bound
    print("Homogeneous products, equalities", samples, equalities)


def phi4(h, m):
    """4m² times Phi at weights h_i/m."""
    s = sum(h)
    return max(2 * m - s, 0) ** 2 - max(2 * max(h) - s, 0) ** 2


def test_products(rng):
    cases = points = comparisons = 0
    for sizes in ((2, 2), (2, 4), (3, 3), (5, 5), (4, 5), (5, 7), (2, 3, 4), (3, 3, 5)):
        n = prod(sizes)
        values = list(product(*(range(c) for c in sizes)))
        primes = [p for p in (2, 3, 5, 7) if n % p == 0]
        kmax = min(primes) + 1
        coordinates = [
            [
                tuple((a * i + b * j) % d for i, j, d in zip(x, y, sizes, strict=True))
                for a, b in directions(kmax)
            ]
            for x, y in product(values, repeat=2)
        ]
        for rep in range(40):
            k = rng.randrange(1, kmax + 1)
            m = 1 if rep % 2 else rng.choice((2, 3, 4, 7))
            if len(primes) == 1 and n <= 9 and rep % 2 == 0:
                m = primes[0]
            rows = [{x: rng.randrange(m + 1) for x in values} for _ in range(k)]
            h = [sum(row.values()) for row in rows]
            cells = [phi4([rows[i][c[i]] for i in range(k)], m) for c in coordinates]
            deficit = (max(k - 2, 0) * m) ** 2 * sum((n // p) ** 2 for p in primes)
            if 2 * max(h) >= sum(h):
                deficit = 0
            assert sum(cells) >= phi4(h, n * m) - deficit
            if len(primes) == 1 and n <= 9:
                assert rank(primes[0], n * m, h) <= sum(v // 4 for v in cells)
                comparisons += 1
            cases += 1
            points += len(cells)
    print(
        "Weighted products, cells, noncyclic rank comparisons",
        cases,
        points,
        comparisons,
    )


def test_sharpness():
    count = points = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
        for d in range(1, p):
            if (p - 1) % d:
                continue
            subgroup = {x for x in range(1, p) if pow(x, d, p) == 1}
            assert len(subgroup) == d
            h = [p - d, p - d] + [1] * d
            assert phi4(h, p) == d * d
            for x, y in product(range(p), repeat=2):
                points += 1
                assert (
                    x not in subgroup
                    or y not in subgroup
                    or any((y - t * x) % p == 0 for t in subgroup)
                )
            count += 1
    print("Sharp examples, cells", count, points)


if __name__ == "__main__":
    rng = Random(30917)
    test_ranks(rng)
    test_products(rng)
    test_sharpness()
