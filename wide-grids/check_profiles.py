"""Exact checks of profile disintegration, layers and smoothing."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


@cache
def phi(n):
    return sum(gcd(i, n) == 1 for i in range(n))


def moment(grid):
    """Integrate the step profile from its distinct endpoints."""
    mass = square = endpoint = Q(0)
    for s in sorted({s for _, s in grid}):
        height = sum(w for w, radius in grid if radius >= s)
        mass += height * (s - endpoint)
        square += height**2 * (s - endpoint)
        endpoint = s
    assert mass == sum(s * a for a, s in grid)
    assert square == sum(
        a * b * min(s, t) for (a, s), (b, t) in product(grid, repeat=2)
    )
    return mass, square


def layers(items):
    """Use one grouped tail below 2^-8 for an exact finite decomposition."""
    mass, square = moment(items)
    level = Q(1, 256)
    low = used = count = 0
    while low < sum(w for w, _ in items):
        data = []
        start = Q(0)
        for w, radius in sorted(items, key=lambda x: -x[1]):
            retained = min(start + w, level) - max(start, low)
            if retained > 0:
                data.append((retained, radius))
            start += w
        h, j = moment(data)
        assert j <= level * h
        assert h * low <= square
        assert sum(w for w, _ in data) <= level
        low, level = level, 2 * level
        used += h
        count += 1
    assert used == mass
    return count


def sample(v_list, modulus, n):
    weights = defaultdict(list)
    retained = Q(0)
    for v in v_list:
        g = gcd(v, modulus)
        a, b = v // g, modulus // g
        f = [Q(1 + gcd(i, v) ** 2, 2 + v % 3) for i in range(v)]
        retained += sum(f) / (v * n)
        coeff = {}
        for h in range(a):
            value = sum(f[i] for i in range(v) if (b * i - h) % a == 0) / modulus
            q = a // gcd(a, h)
            if q in coeff:
                assert value == coeff[q]
            else:
                coeff[q] = value
                weights[q].append((v, value))
        assert sum(phi(q) * x for q, x in coeff.items()) == sum(f) / modulus

    radius_mass = profile_square = band_square = Q(0)
    count = 0
    max_weight = Q(0)
    for q, rows in weights.items():
        grid = [(w, Q(modulus, n * v)) for v, w in rows]
        h, j = moment(grid)
        count += layers(grid)
        radius_mass += phi(q) * h
        profile_square += phi(q) * j
        bucket = defaultdict(Q)
        for v, w in rows:
            bucket[1 << (v.bit_length() - 1)] += w
        for size, total in bucket.items():
            band_square += Q(modulus * phi(q), 2 * n * size) * total**2
            max_weight = max(max_weight, total)

    assert radius_mass == retained
    assert band_square <= profile_square <= 12 * band_square
    assert band_square <= retained * max_weight
    return weights, profile_square, retained, count


def smoothed(k, n, modulus, weights, retained, square, first):
    new_mass = new_square = Q(0)
    for q, rows in weights.items():
        # Worst-case interval lengths at C=1, enclosing radius (C+1)/K.
        grid = [(4 * k * w * Q(modulus, n * v), Q(2, k)) for v, w in rows]
        h, j = moment(grid)
        new_mass += phi(q) * h
        new_square += phi(q) * j
    assert new_mass == 8 * retained
    assert new_square <= 32 * Q(k * modulus, n * first) * square


if __name__ == "__main__":
    bins = trials = transforms = 0
    for start, modulus, n in product((1, 4, 7), range(1, 25), (3, 13, 41)):
        v_list = tuple(range(start, 37, 3))
        weights, square, retained, count = sample(v_list, modulus, n)
        trials += 1
        bins += count
        for k in (1, 2, 5, 17):
            if k * modulus < n * start:
                smoothed(k, n, modulus, weights, retained, square, start)
                transforms += 1
    print("Projected lists", trials)
    print("Dyadic weight layers", bins)
    print("Low-frequency profile checks", transforms)
