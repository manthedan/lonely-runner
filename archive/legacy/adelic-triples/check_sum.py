"""Exact checks of the primitive summation, layer inequality and constants."""

from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

rng = Random(20261218)


def primitive(row):
    denominator = lcm(*(x.denominator for x in row))
    entries = [int(x * denominator) for x in row]
    common = gcd(*entries)
    return tuple(x // common for x in entries)


def all_positive(m):
    return {
        (i, j): F(2) ** i * F(3) ** j for i, j in product(range(-m, m + 1), repeat=2)
    }


def folding(k):
    u = all_positive(2)
    support = list(u) if k == 3 else rng.sample(list(u), 6)
    data = [{u[h]: rng.randrange(1, 10) for h in support} for _ in range(k)]
    seen = set()
    direct, shells = F(0), F(0)
    for indices in product(support, repeat=k):
        row = tuple(u[h] for h in indices)
        v = tuple(map(min, zip(*indices)))
        a = tuple(2 ** (s - v[0]) * 3 ** (t - v[1]) for s, t in indices)
        assert primitive(row) == a
        assert (v, a) not in seen
        seen.add((v, a))
        direct += F(prod(data[i][row[i]] for i in range(k)), max(a))
    for a in {h for _, h in seen}:
        for r in u.values():
            shells += F(prod(data[i].get(r * x, 0) for i, x in enumerate(a)), max(a))
    assert direct == shells
    return len(seen)


def layers(k):
    count = 0
    for _ in range(100):
        a = [rng.choice((-5, -2, -1, 1, 3, 4)) for i in range(k)]
        values = [{x: rng.randrange(6) for x in range(-2, 3)} for i in range(k)]
        # The functions are the (k-1)st powers of the integer values.
        left = 0
        for y in product(range(-2, 3), repeat=k - 1):
            z = F(-sum(b * t for b, t in zip(a, y)), a[-1])
            v = values[-1].get(z, 0)
            if v:
                left += (v * prod(values[i][j] for i, j in enumerate(y))) ** (k - 1)
        right = prod(sum(v**k for v in row.values()) for row in values)
        assert left**k <= right ** (k - 1)
        count += 1
    return count


def constants():
    assert 4 * 3 * (2 + F(1, 9)) < 26
    assert F(3, 2) ** 2 / 3 == F(3, 4)
    for k in range(3, 31):
        for n in range(2, 62):
            r = F(1, n)
            Q = n ** (k + 1)
            assert (Q * r) * r**k == 1
            right = 1 + F(k - 2, 2 * k) * r / (1 - r)
            assert right ** (2 * k) * (1 - r) ** (k - 2) >= 1
            left = 1 - F(2, k) + 2 * r / (1 - r)
            assert left + F(2, k) * right == 1 + (2 + F(k - 2, k * k)) * r / (1 - r)
    return 28 * 60


if __name__ == "__main__":
    print(f"{sum(folding(k) for k in range(3, 6))} primitive folding tests")
    print(f"{sum(layers(k) for k in range(3, 6))} rational layer tests")
    print(f"{constants()} interpolation constant checks")
