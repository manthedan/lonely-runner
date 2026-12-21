"""Finite examples for inverse lifts, primitive lines and signed kernels."""

from fractions import Fraction as Q
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def check_lifts():
    total = common = 0
    for p in (2, 3, 5, 7):
        m = p + 1
        for v, w in product(range(1, 22), repeat=2):
            if v == w:
                continue
            g = gcd(v, w)
            power = 1
            while g % (power * p) == 0:
                power *= p
            for a, b in product(range(p), repeat=2):
                d = (v * b - w * a) // g
                lifts = 0
                for u, j in product(range(power), range(p)):
                    c = a + m * (v // power) * (u + j * power)
                    f = b + m * (w // power) * (u + j * power)
                    if c % p == 0 and f % p == 0:
                        assert (v * (f // p) - w * (c // p)) // g * p == d
                        lifts += 1
                assert lifts == power * (d % p == 0)
                total += 1
                common += power > 1
    return total, common


def phi(n):
    return sum(gcd(a, n) == 1 for a in range(n))


def check_lines():
    # Shear integration of a primitive sum on a fixed interval.
    count = 0
    for layer, scale in product(range(1, 19), (2, 7, 11)):
        a, b = Q(-2, 7), Q(8, 11)
        val = Q(0)
        for j in range(-scale - layer, scale + 1):
            if gcd(j, layer) != 1:
                continue
            l = max(0, (a * scale - j) / layer)
            r = min(1, (b * scale - j) / layer)
            val += max(0, r - l)
        assert val / scale == (b - a) * Q(phi(layer), layer)
        count += 1
    partial = sum(Q(phi(n), n**3) for n in range(2, 101))
    assert partial + Q(1, 100) < 1
    return count


def check_layers():
    atoms = 0
    for dim in (3, 4):
        for k in range(1, 14):
            primitive = sum(gcd(*row, k) == 1 for row in product(range(k), repeat=dim))
            expected = Q(1)
            for l in (2, 3, 5, 7, 11, 13):
                if k % l == 0:
                    expected *= 1 - Q(1, l**dim)
            assert Q(primitive, k**dim) == expected
            atoms += k**dim
    return atoms


def check_signed():
    # Even tests of mean zero on a discretized symmetric square.
    # Give the two half-planes half of the mass on the dividing line.
    tests = 0
    for f, a, b in product(((1, 2, -3), (1, -1), (-2, 3, 4, -5)), range(16), range(16)):
        if not (a or b):
            continue
        coords = range(-len(f), len(f) + 1)
        weights = {t: f[abs(t) - 1] if t else 0 for t in coords}
        assert sum(weights.values()) == 0
        val = sum(
            weights[s] * weights[t] * (2 * (a * t > b * s) + (a * t == b * s))
            for s, t in product(coords, repeat=2)
        )
        assert val == 0
        tests += 1
    return tests


if __name__ == "__main__":
    print("Inverse lifts and lifts with a common prime", *check_lifts())
    print("Shear integrals", check_lines())
    print("Extended residue vectors", check_layers())
    print("Signed cancellation tests", check_signed())
