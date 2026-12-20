"""Finite checks of the rectangle count, tags and exponent comparisons."""

from cmath import exp
from collections import Counter, defaultdict
from itertools import permutations, product
from math import pi
from random import Random


def fourier():
    """Check the pushforward and the multiplier on finite cyclic groups."""
    rng = Random(11221)
    products = entries = mass = 0
    for primes in ((2, 3, 5), (3, 5, 7), (2, 5, 11)):
        for k in (1, 2):
            a, b, c = primes
            n = k * a * b * c
            roots = [exp(-2j * pi * t / n) for t in range(n)]

            def transform(values, n=n, roots=roots):
                return [
                    sum(x * roots[h * j % n] for j, x in enumerate(values))
                    for h in range(n)
                ]

            for radius in (2, 5):
                values = [rng.randrange(radius) for _ in range(n)]
                spectrum = transform(values)
                image = [0] * n
                shifted = [0] * n
                for p in primes:
                    for j in range(n):
                        image[j * p % n] += p * values[j]
                        shifted[j] += sum(
                            values[(j + l * n // p) % n] for l in range(p)
                        )
                        products += p
                for h, (x, y) in enumerate(zip(transform(image), transform(shifted))):
                    assert abs(x - sum(p * spectrum[h * p % n] for p in primes)) < 1e-7
                    assert (
                        abs(y - sum(p for p in primes if h % p == 0) * spectrum[h])
                        < 1e-7
                    )
                    entries += 1
                corr = [
                    sum(values[j] * values[(j + i) % n] for j in range(n))
                    for i in range(n)
                ]
                assert (
                    abs(
                        n * sum(x * x for x in corr)
                        - sum(abs(y) ** 4 for y in spectrum)
                    )
                    < 1e-4
                )
                mass += 1
    print("Frequency products, coefficients, fourth moments", products, entries, mass)


def rectangle_count(points):
    counts = Counter()
    for row in points.values():
        counts.update(product(row, repeat=2))
    return sum(n * n for n in counts.values())


def rectangles():
    """Use the full circle preimages on cyclic grids of order divisible by prs."""
    rng = Random(9001)
    arrays = collisions = rectangles = lifts = cases = 0
    for primes in ((2, 3, 5), (3, 5, 7), (3, 5, 11)):
        for k in (1, 2, 5):
            a, b, c = primes
            n = a * b * c * k
            for density in (2, 4, 7):
                occupied = {j for j in range(n) if rng.randrange(10) < density}
                for p, r, s in permutations(primes):
                    grid = defaultdict(lambda: defaultdict(set))
                    supports = defaultdict(set)
                    for v in range(n):
                        pv, rv, sv = (l * v % n for l in (p, r, s))
                        if pv in occupied and rv in occupied and sv in occupied:
                            grid[p * rv % n][pv].add(rv)
                            supports[sv].add(v)
                    direct = 0
                    lifted = 0
                    for rows in grid.values():
                        value = rectangle_count(rows)
                        u = len(rows)
                        j = len(set().union(*rows.values()))
                        m = sum(map(len, rows.values()))
                        assert m**4 <= value * (u * j) ** 2
                        arrays += 1
                        direct += value
                    for w, origins in supports.items():
                        collisions += len(origins) - 1
                        assert len({p * v % n for v in origins}) == len(origins)
                        for i, j in product(range(p), range(r)):
                            dp = i * n // p
                            dr = j * n // r
                            vset = {
                                v
                                for v in origins
                                if all(
                                    (v + shift) % n
                                    in supports.get((s * (v + shift)) % n, ())
                                    for shift in (dp, dr, dp + dr)
                                )
                            }
                            if not vset:
                                continue
                            assert all(
                                (w + s * shift) % n in occupied
                                for shift in (dp, dr, dp + dr)
                            )
                            lifts += 1
                            lifted += len(vset)
                    assert direct == lifted
                    rectangles += direct
                    cases += 1
    print(
        "Fiber cases, arrays, excess preimages, rectangles, images",
        cases,
        arrays,
        collisions,
        rectangles,
        lifts,
    )


def tags():
    """Finite complete systems with a nonuniform choice of endpoint labels."""
    rng = Random(2026)
    choices = (2, 3, 5, 7, 11)
    labels = (13, 17, 19)
    tags = (23, 29, 31, 37, 41)
    classes = pairs = overlap = off = 0
    for den in (43, 47):
        for p in labels:
            for u1 in range(1, den):
                for a, b, c, d in permutations(choices, 4):
                    center = a * u1 * pow(b, -1, den) % den
                    u2 = c * center * pow(d, -1, den) % den
                    assert (
                        a * u1 % den == b * center % den
                        and d * u2 % den == c * center % den
                    )
                    menus = {}
                    for r in tags:
                        for u in (u1, center, u2):
                            x = p * u % den
                            z = r * u % den
                            assert (r * x - p * z) % den == 0
                            assert (p * u - x) // den == p * u // den
                        subset = {q for q in choices if rng.randrange(4) > 0} | {a}
                        other = {q for q in choices if rng.randrange(4) > 0} | {d}
                        menus[r] = set(product(subset, other))
                    total = sum(map(len, menus.values()))
                    square = sum(
                        len(menus[r] & menus[s]) for r, s in product(tags, repeat=2)
                    )
                    assert square * len(choices) ** 2 >= total**2
                    classes += 1
                    pairs += len(tags) * (len(tags) - 1)
                    overlap += square
                    off += square - total
    print(
        "Classes, ordered distinct tags, simultaneous choices total and off diagonal",
        classes,
        pairs,
        overlap,
        off,
    )


def margins():
    Z = 120
    cost = density = positive = 0
    for beta in range(30, 41):
        for t in range(16):
            z = beta - 2 * t
            if z <= 0:
                continue
            delta = max(0, 3 * beta - Z)
            for b in range(-t, z // 2 + 1):
                h = Z - 2 * z + 4 * b + delta
                if h > Z - z + 2 * b:
                    continue
                assert h - t - b > 0 and t + b < Z
                assert -h + 3 * t + 3 * b - beta <= -Z + beta
                assert 2 * (Z - z - h + 2 * b) <= Z - beta
                cost += 1
    z = Z // 3
    for d in range(1, z + 1):
        for e in range(z + 1):
            for a in range(e + d, z + 1):
                for b in range(z - a + 1):
                    density += 1
                    if 3 * (e - b) < z:
                        continue
                    assert e > 2 * b and 9 * (Z - z - b) > 5 * Z
                    for k in range(2 * Z, 3 * Z + 1):
                        g = 10 * Z // 3 - k
                        g2 = g + e - 2 * b
                        assert g2 > g and 5 * Z + z - k - 2 * g2 < 17 * Z // 10
                        bound = 3 * (2 * Z - z - b) - 14 * Z // 10 - k + e
                        assert bound > 345 * Z // 100 - k
                        assert 4 * Z + z - k - 2 * bound < 45 * Z // 100
                        positive += 1
    print("Cost margins, density settings, second comparisons", cost, density, positive)


if __name__ == "__main__":
    fourier()
    rectangles()
    tags()
    margins()
