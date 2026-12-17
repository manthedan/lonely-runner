"""Check slice and divisor identities in central.md with exact arithmetic.

Run with python3 -IB check_central.py. The bounds tested here are finite
equalities and inequalities, independent of the asymptotic divisor estimates.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import ceil, floor, gcd
from random import Random


def dot(v, w):
    return sum(x * y for x, y in zip(v, w))


def cross(v, w):
    return tuple(v[i - 2] * w[i - 1] - v[i - 1] * w[i - 2] for i in range(3))


def line_kernel(u, alpha):
    shift = tuple(x / dot(u, u) for x in cross(u, alpha))
    lower = max((-1 - x) / y for x, y in zip(shift, u))
    upper = min((1 - x) / y for x, y in zip(shift, u))
    return max(F(0), upper - lower)


def cube_density(a, y):
    # Three convolutions of interval indicators by inclusion and exclusion.
    v = tuple(abs(x) for x in a)
    assert min(v) > 0
    terms = 0
    for subset in product(range(2), repeat=3):
        width = max(0, y + sum(v) - 2 * dot(subset, v))
        terms += (-1) ** sum(subset) * width * width
    return F(terms, 2 * v[0] * v[1] * v[2])


def sample_relations(v, n):
    x, y, z = v
    options = []
    for a, b in product(range(1, 2 * n + 1), range(-2 * n, 2 * n + 1)):
        c, remainder = divmod(-a * x - b * y, z)
        if b and c and abs(c) <= 2 * n and not remainder and gcd(a, b, c) == 1:
            options.append((a, b, c))
    options.sort(key=lambda t: max(map(abs, t)))
    if options:
        return sorted({options[0], options[len(options) // 2], options[-1]})
    return []


def classes(v, n):
    # Choose the representative of each lift class by its largest-speed numerator.
    x, y, z = v
    assert x < y < z
    for nz in range(z):
        center = F(nz, z)
        ranges = []
        for speed in (x, y):
            radius = F(z + speed, n * z)
            ranges.append(
                range(ceil(center * speed - radius), floor(center * speed + radius) + 1)
            )
        for nx, ny in product(*ranges):
            m = (nx, ny, nz)
            lower = max(F(num * n - 1, n * speed) for speed, num in zip(v, m))
            upper = min(F(num * n + 1, n * speed) for speed, num in zip(v, m))
            if upper > lower:
                yield m, upper - lower


def direct_mass(v, n):
    cuts = {F(0), F(1)}
    for speed in v:
        for num in range(speed):
            cuts.update(F(num * n + s, speed * n) % 1 for s in (-1, 1))
    result = F(0)
    points = sorted(cuts)
    for left, right in pairwise(points):
        t = (left + right) / 2
        if all(abs(t * x - floor(t * x + F(1, 2))) * n <= 1 for x in v):
            result += right - left
    return result


def verify(v, n, direct, count):
    relations = sample_relations(v, n)
    if not relations:
        return
    count["speed triples"] += 1
    g = gcd(*v)
    b = tuple(s // g for s in v)
    height = max(b)
    u = tuple(F(s, height) for s in b)
    scale = F(height, n)
    groups = defaultdict(list)
    kernels = {}
    total = F(0)
    for m, length in classes(v, n):
        total += length
        av = cross(b, m)
        groups[av].append(m)
        kernel = line_kernel(u, tuple(s / scale for s in av))
        kernels[av] = kernel
        assert kernel == length * n * max(v)
        assert 0 < kernel <= 2
    assert all(len(entries) == g for entries in groups.values())
    assert sum(kernels.values()) / (n * n * scale) == total
    if direct:
        assert direct_mass(v, n) == total
        count["direct time integrals"] += 1
    for a in relations:
        count["primitive relations"] += 1
        h = max(map(abs, a))
        layers = Counter()
        for av, entries in groups.items():
            level = F(dot(a, cross(av, b)), dot(b, b))
            assert all(dot(a, m) == level for m in entries)
            assert level.denominator == 1 and abs(level) * n <= 3 * h
            layers[int(level)] += kernels[av]
            if 4 * h <= n:
                assert level == 0
            if level or 0 in av:
                continue
            k, remainder = divmod(av[0], a[0])
            assert not remainder and tuple(k * x for x in a) == av
            assert abs(k) * h <= 2 * scale
            for m in entries:
                for i in range(3):
                    x, y = v[i - 2], v[i - 1]
                    common = gcd(x, y)
                    numerator = abs(x * m[i - 1] - y * m[i - 2])
                    p = F(abs(a[i]) * g, common)
                    assert p.denominator == 1
                    assert numerator // common == abs(k) * p
                    assert numerator % common == 0
                    assert numerator * n <= 2 * max(x, y)
                    count["pair divisors"] += 1
        upper = 3 * h // n
        slices = [scale * cube_density(a, n * j) for j in range(upper + 1)]
        assert all(left >= right for left, right in pairwise(slices))
        assert 2 * sum(slices[1:]) <= 8 * scale / n
        for j in range(-upper, upper + 1):
            assert abs(layers[j] - slices[abs(j)]) <= 4
            count["layers"] += 1
        nonzero = sum(value for j, value in layers.items() if j) / (n * n * scale)
        assert nonzero <= F(8, n**3) + F(8 * upper, n * height)
        count["nonzero probability cases"] += bool(nonzero)


def main():
    count = Counter()
    rng = Random(123456)
    for n in (5, 9, 13):
        small = list(combinations(range(1, 19), 3))
        for index, triple in enumerate(rng.sample(small, 60)):
            g = rng.choice([1, 1, 2, 3, 7])
            verify(tuple(g * s for s in triple), n, index < 12, count)
        for index in range(40):
            verify(tuple(sorted(rng.sample(range(15, 180), 3))), n, index < 5, count)
    assert min(count.values()) > 0
    print("All exact central slice checks passed.")
    for name, value in sorted(count.items()):
        print(f"  {name}  {value}")


if __name__ == "__main__":
    main()
