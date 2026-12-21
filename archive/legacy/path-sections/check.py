"""Finite diagnostics for projection, right vertices and exponent comparisons."""

from cmath import exp
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, tau


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def normal(x, y):
    a, b, c = x
    u, v, w = y
    return (b * w - c * v, c * u - a * w, a * v - b * u)


def primitive(x):
    content = gcd(*x)
    sign = 1 if next(i for i in x if i) > 0 else -1
    return tuple(sign * v // content for v in x)


def projective(x, p):
    first = next((j for j in x if j % p), None)
    if first is None:
        return None
    inv = pow(first, -1, p)
    return tuple(v * inv % p for v in x)


def projection():
    # Primitive normals to planes through y encode primitive quotient directions.
    zero = (0, 0, 0)
    points = sorted(
        {primitive(x) for x in product(range(-2, 3), repeat=3) if x != zero}
    )
    normals = Counter(primitive(normal(y, x)) for y in points for x in points if x != y)
    sizes = {w: sum(dot(w, x) == 0 for x in points) for w in normals}
    for w, size in sizes.items():
        assert normals[w] == size * (size - 1)
    light = {w for w in sizes if sizes[w] <= isqrt(len(points))}
    assert light and len(light) < len(sizes)

    # Keep a deterministic selection of prime-index planes and every member.
    primes = (2, 3, 5, 7)
    menu = {}
    for p in primes:
        planes = {projective(x, p) for x in product(range(p), repeat=3) if x != zero}
        assert len(planes) == p**2 + p + 1
        menu[p] = {w for w in planes if sum(w) % 3 != 1}
    matched = dependent = removed = square = 0
    correction = centered = energy = F(0)
    for y in points:
        weights = Counter()
        present = {}
        for p in primes:
            directions = {w for w in menu[p] if dot(w, y) % p == 0}
            present[p] = directions
            count = len(directions)
            mean = F(count, p + 1)
            correction += mean * sum(sizes[w] - 1 for w in light if dot(w, y) == 0)
            energy += count * (1 - mean) ** 2 + (p + 1 - count) * mean**2
            assert count * (1 - mean) == (p + 1 - count) * mean
        for x in points:
            if x == y:
                continue
            cross = normal(y, x)
            w = primitive(cross)
            if w not in light:
                removed += 1
                continue
            weights[w] += 1
            for p in primes:
                hit = projective(cross, p)
                common = {n for n in present[p] if dot(n, x) % p == 0}
                if hit is None:
                    assert common == present[p]
                    dependent += 1
                else:
                    assert hit == projective(w, p)
                    assert common == {hit} & present[p]
                    matched += len(common)
        square += sum(count**2 for count in weights.values())
        for w, count in weights.items():
            assert count == sizes[w] - 1
            centered += count * sum(
                (projective(w, p) in present[p]) - F(len(present[p]), p + 1)
                for p in primes
            )
    assert square == sum(sizes[w] * (sizes[w] - 1) ** 2 for w in light)
    assert matched <= centered + correction
    assert energy <= sum(
        sum(dot(n, y) % p == 0 for y in points) for p in primes for n in menu[p]
    )
    assert matched and dependent and removed
    print("projection", len(points), len(light), removed, matched, dependent, square)


def right_cells():
    # Cyclic Fejer majorants with no aliasing in the dilated frequency range.
    primes = (2, 3, 5, 7, 11, 13)
    grids = occurrences = pairs = exceptional = coincidences = 0
    for n in (127, 251, 379, 509):
        roots = [exp(1j * tau * j / n) for j in range(n)]
        length = (n - 1) // (2 * max(primes)) + 1
        for bins in ({0}, {0, 1, n - 1}, {2, 3, 5, 7, 11, 13}, set(range(0, n, 23))):
            f = [
                sum(
                    abs(sum(roots[(j * (x - b)) % n] for j in range(length)) / length)
                    ** 2
                    for b in bins
                )
                for x in range(n)
            ]
            mean = len(primes) * len(bins) / length
            support = Counter()
            frequencies = Counter()
            for h in range(1 - length, length):
                if h == 0:
                    continue
                coeff = (
                    (length - abs(h)) / length**2 * sum(roots[-h * b % n] for b in bins)
                )
                for p in primes:
                    assert 2 * abs(p * h) < n
                    support[p * h] += 1
                    frequencies[p * h] += coeff
            collisions = sum(c > 1 for c in support.values())
            assert collisions
            coincidences += collisions

            variance = 0.0
            tail = total = 0
            for x in range(n):
                labels = [p for p in primes if p * x % n in bins]
                degree = len(labels)
                h_x = sum(f[p * x % n] for p in primes)
                assert h_x + 1e-9 >= degree
                reconstructed = sum(
                    c * roots[m * x % n] for m, c in frequencies.items()
                )
                assert abs(h_x - mean - reconstructed) < 1e-8
                variance += (h_x - mean) ** 2
                total += degree**2
                if degree > 2 * mean:
                    tail += degree**2
                    exceptional += 1
                occurrences += degree
                grids += 1
            assert (
                abs(variance / n - sum(abs(c) ** 2 for c in frequencies.values()))
                < 1e-8
            )
            assert tail <= 4 * variance + 1e-8
            assert total == sum(
                p * x % n in bins and r * x % n in bins
                for p, r in product(primes, repeat=2)
                for x in range(n)
            )
            pairs += total
    assert exceptional
    print("cells", grids, occurrences, pairs, exceptional, coincidences)


def exponents():
    tests = degree = sections = viable = 0
    for i in (150, 160, 170, 180, 190, 198, 199, 200, 201, 202, 203, 204):
        beta = F(i, 600)
        E = 3 * beta - 1
        cap = (6 * beta - 1) / 8
        for k in [
            F(2),
            F(7, 3),
            F(8, 3),
            2 + beta,
            F(11, 4),
            F(17, 6),
            F(23, 8),
            F(3),
            F(334, 100) - beta,
        ]:
            if k + beta > F(334, 100):
                continue
            for j in range(i + 1):
                t = F(j, 1200)
                z = beta - 2 * t
                tests += 1
                if t > cap:
                    assert 1 - 4 * t > 0 and 4 - k - 2 * t > 0
                    assert z < (1 - 2 * beta) / 4 <= F(1, 8)
                    assert 1 - 6 * beta + 8 * t > 0
                    assert 4 - k - 5 * beta + 8 * t > 3 - k + beta > 0
                    continue
                degree += 1
                assert z >= (1 - 2 * beta) / 4 >= F(8, 100)
                assert 1 - beta - 4 * t == 2 * z - E > 0
                u = 3 + beta - k
                lower = 4 - 2 * beta - k
                assert u - lower == E
                if E < 0:
                    continue
                b = min(t, E / 4)
                for s in {lower, u, (u + lower) / 2}:
                    sections += 1
                    m = s + 2 * beta + b
                    assert 0 <= u - s <= F(2, 100) and s >= F(32, 100)
                    assert m - s <= F(685, 1000) < min(1, 5 * s / 2)
                    saving = (
                        k + 6 - 2 * beta - (2 * k + 2 * m + max(1, u) - 3 * s + u + z)
                    )
                    final = 7 - 10 * beta + max(0, 2 * t - E / 2) - k - max(1, u)
                    assert saving == final + s - lower
                    if u >= 1:
                        assert final > 0
                    if saving <= 0:
                        viable += 1
                        assert k >= 6 - 10 * beta + max(0, 2 * t - E / 2)
                        if beta == F(1, 3):
                            assert k >= F(8, 3) + 2 * t
    print("exponents", tests, degree, sections, viable)


if __name__ == "__main__":
    projection()
    right_cells()
    exponents()
