"""Exact arithmetic behind the short-frequency correlation test."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd, prod


def words():
    entries = 0
    checks = 0
    for modulus, choices, length, limit in [
        (35, (2, 3, 4), 3, 4),
        (24, (1, 5, 7), 2, 7),
        (21, (2, 4), 4, 4),
    ]:
        for ab in product(choices, repeat=2 * length):
            a, b = ab[:length], ab[length:]
            inv = [pow(y, -1, modulus) for y in b]
            u, v = prod(a), prod(b)
            bv = [prod(b[i + 1 :]) for i in range(length)]
            ak = [prod(a[:i]) * bv[i] for i in range(length)]
            weight = prod(gcd(x, y) for x, y in zip(a, bv, strict=True))
            freq = Counter()
            for k in product(range(-limit, limit + 1), repeat=length):
                w = sum(x * y for x, y in zip(k, ak, strict=True))
                freq[w] += 1
                # Following a basis entry at x=1 determines the maps for all x.
                x, phase = 1, 0
                for i in range(length):
                    phase += k[i] * x * inv[i]
                    x = x * a[i] * inv[i] % modulus
                assert (x * v - u) % modulus == (phase * v - w) % modulus == 0
                for i in reversed(range(length)):
                    x = x * b[i] * pow(a[i], -1, modulus) % modulus
                    phase -= k[i] * x * inv[i]
                assert x == 1 and phase % modulus == 0
                entries += 1
            assert max(freq.values()) * u <= weight * prod(y + 2 * limit for y in a)
            checks += len(freq)
    return entries, checks


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return (b * f - c * e, c * d - a * f, a * e - b * d)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def sections():
    planar, space, lifts, shared = 0, 0, 0, 0
    for modulus in (10, 12, 14, 15, 16, 18, 21, 22, 25, 27, 30, 35, 42, 45, 63):
        height = (modulus - 1) // 2
        units = [x for x in range(1, height + 1) if gcd(x, modulus) == 1]
        groups = defaultdict(list)
        for u, v in product(units, repeat=2):
            inv = pow(v, -1, modulus)
            for w in range(-height, height + 1):
                groups[u * inv % modulus, w * inv % modulus].append((u, v, w))
        for (lam, j), points in groups.items():
            normal = next(
                (
                    cross(x, y)
                    for x, y in combinations(points, 2)
                    if x[0] * y[1] != x[1] * y[0]
                ),
                None,
            )
            if normal is None:
                continue
            assert gcd(*normal) % modulus == 0
            values = [dot(normal, p) for p in points]
            assert all(v % modulus**2 == 0 for v in values)
            if any(values):
                space += 1
                continue
            g = gcd(*normal) * (1 if normal[-1] > 0 else -1)
            r, s, t = (x // g for x in normal)
            assert t > 0 and (r * lam + s + t * j) % modulus == 0
            planar += 1
            shared += gcd(modulus, t) > 1
            big = modulus * t
            units_big = [x for x in range(big) if gcd(big, x) == 1]
            fibers = Counter(x % modulus for x in units_big)
            assert len(fibers) == sum(gcd(modulus, y) == 1 for y in range(modulus))
            assert len(set(fibers.values())) == 1
            lift = next(x for x in units_big if x % modulus == lam)
            ell = ((t * j + r * lift + s) // modulus) % t
            for x in units_big:
                y = lift * x % big
                assert (y - lam * x) % modulus == 0
                assert (-r * y - (s - ell * modulus) * x - t * j * x) % big == 0
                lifts += 1
    assert min(space, planar, lifts, shared) > 0
    return planar, space, lifts, shared


if __name__ == "__main__":
    print("planes, full rank, lifted phases, shared prime", *sections())
    print("products and adjoints, word fibers", *words())
