"""Finite checks of inversion, angular rearrangement and the mixed shell norm."""

from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

rng = Random(20261218)


def add(f, g):
    return tuple(a + b for a, b in zip(f, g))


def multiply(f, g):
    n = len(f)
    return tuple(sum(f[i] * g[j - i] for i in range(n)) for j in range(n))


def real_value(poly, p):
    """Reduce a polynomial at a primitive p-power root. Require a rational value."""
    gap = len(poly) // p
    differences = [poly[i] - poly[i + gap] for i in range(len(poly) - gap)]
    assert all(v == 0 for v in differences[1:])
    return differences[0]


def dft(values, points, modulus):
    tab = {}
    for u in points:
        poly = [0] * modulus
        for x, v in values.items():
            j = sum(a * b for a, b in zip(u, x)) % modulus
            poly[j] += v
        tab[u] = tuple(poly)
    return tab


def v_p(a, p):
    assert a
    e = 0
    while a % p == 0:
        e += 1
        a //= p
    return e


def times(a, u, modulus):
    return tuple((a * v) % modulus for v in u)


def upper_fourth(n):
    scale = 1 << 24
    return F(isqrt(isqrt(n * scale**4)) + 1, scale)


def square(poly, p):
    return real_value(multiply(poly, (poly[0],) + poly[:0:-1]), p)


def mixed_norm(p, d, m, data, transform, units):
    Q, n, modulus = p**d, p ** (d * m), p**m
    zero = (0,) * d
    s = {u: square(poly, p) for u, poly in transform.items()}
    assert sum(s.values()) == n * sum(v * v for v in data.values())
    # Omit the common factor n^(-3/2) until summing all slots.
    tail = upper_fourth(s[zero] ** 3) / (1 - upper_fourth(Q**2) / Q)
    slots = [tail for u in units]
    for j in range(-m, 0):
        sizes = sorted(
            (s[times(p ** (j + m), u, modulus)] for u in units), reverse=True
        )
        for i, v in enumerate(sizes):
            slots[i] += upper_fourth(v**3 * Q ** (-2 * j))
    # Upper bound for mixed norm cubed. Each angular coset has measure 1/n.
    left = sum(v * v for v in slots) / n**4
    # Lower bound for the theorem's right hand side, cubed.
    assert all(isqrt(v) ** 2 == v for v in data.values())
    factor = 1 + F(19, 9) / (upper_fourth(Q) - 1)
    assert left <= factor**3 * F(sum(isqrt(v) ** 3 for v in data.values()), n) ** 2


def solved_integral(a, p, d, m, data):
    """Literal integration by solving for the third local coordinate."""
    modulus = p**m
    power = p ** v_p(a[2], p)
    inverse = pow(a[2] // power, -1, modulus)
    lifted = list(product(range(modulus * power), repeat=d))
    total = 0
    for x, y in product(lifted, repeat=2):
        numerator = tuple(-a[0] * i - a[1] * j for i, j in zip(x, y))
        if any(v % power for v in numerator):
            continue
        z = tuple((v // power * inverse) % modulus for v in numerator)
        total += (
            data[0][times(1, x, modulus)] * data[1][times(1, y, modulus)] * data[2][z]
        )
    return F(total, len(lifted) ** 2)


def check():
    cases = mixed = angular = raw = 0
    for p, d, m in [(2, 1, 1), (2, 2, 2), (3, 1, 1), (3, 2, 1), (3, 4, 1), (2, 8, 1)]:
        Q, modulus = p**d, p**m
        points = list(product(range(modulus), repeat=d))
        n = len(points)
        units = [u for u in points if any(v % p for v in u)]
        assert F(len(units), n) == 1 - F(1, Q)
        data = [{u: rng.randrange(5) ** 2 for u in points} for _ in range(3)]
        transforms = [dft(f, points, modulus) for f in data]
        for f, tab in zip(data, transforms):
            mixed_norm(p, d, m, f, tab, units)
            mixed += 1
        tests = (
            product((-p, -1, 1, p, p * p), repeat=3)
            if d <= 2
            else [(1, 1, 1), (1, -1, -p), (-p, 1, p * p), (p, -1, 1)]
        )
        for a in tests:
            if gcd(*a) != 1:
                continue
            power = v_p(a[2], p)
            poly = (0,) * modulus
            for u in points:
                f, g, h = (tab[times(b, u, modulus)] for tab, b in zip(transforms, a))
                poly = add(poly, multiply(multiply(f, g), h))
            transformed = F(real_value(poly, p), n**3 * Q**power)
            # Count by whichever coefficient is a p-adic unit.
            i = next(l for l in range(3) if a[l] % p)
            b, c = [l for l in range(3) if l != i]
            inv = pow(a[i], -1, modulus)
            total = 0
            for x, y in product(points, repeat=2):
                z = tuple(
                    (-inv * (a[b] * s + a[c] * t)) % modulus for s, t in zip(x, y)
                )
                total += data[b][x] * data[c][y] * data[i][z]
            assert transformed == F(total, n**2 * Q**power)
            cases += 1
            if n * Q**power <= 50:
                assert transformed == solved_integral(a, p, d, m, data)
                raw += 1
            # Compare angular products via all nonempty superlevel intersections.
            for j in range(-m, 0):
                masks = []
                for l in range(3):
                    scale = p ** (m + j)
                    row = [
                        square(transforms[l][times(a[l] * scale, u, modulus)], p)
                        for u in units
                    ]
                    k = v_p(a[l], p)
                    base = [
                        square(transforms[l][times(p**k * scale, u, modulus)], p)
                        for u in units
                    ]
                    assert sorted(row) == sorted(base)
                    choices = sorted(set(row))
                    # Exhaust small sets. For larger sets test quantiles.
                    if len(choices) > 6:
                        choices = [choices[i * len(choices) // 6] for i in range(6)]
                    masks.append(
                        [
                            sum(1 << r for r, x in enumerate(row) if x >= level)
                            for level in choices
                        ]
                    )
                for u, v, w in product(*masks):
                    assert (u & v & w).bit_count() <= min(
                        u.bit_count(), v.bit_count(), w.bit_count()
                    )
                    angular += 1
    print(f"{cases} local integrals including {raw} solved directly")
    print(f"{angular} shell intersections and {mixed} mixed norm bounds")


if __name__ == "__main__":
    check()
