"""Exact diagnostics for local substitutions, congruence products and scales."""

from fractions import Fraction
from itertools import product
from math import gcd


def directions(p, exponent):
    if exponent == 0:
        return [(1, 0)]
    modulus = p**exponent
    return [(1, z) for z in range(modulus)] + [(z, 1) for z in range(0, modulus, p)]


def reduce_direction(x, y, p, exponent):
    if exponent == 0:
        return 1, 0
    modulus = p**exponent
    if x % p:
        return 1, y * pow(x, -1, modulus) % modulus
    assert y % p
    return x * pow(y, -1, modulus) % modulus, 1


def assert_primitive(values, p, exponent):
    mass = {}
    for (x, y), val in values.items():
        r = reduce_direction(x, y, p, exponent - 1)
        mass[r] = mass.get(r, 0) + val
    assert all(v == 0 for v in mass.values())


def squared_mass(values):
    return sum(v * v for v in values.values())


def primitive_test(p, exponent):
    classes = {}
    for z in directions(p, exponent):
        classes.setdefault(reduce_direction(*z, p, exponent - 1), []).append(z)
    values = {}
    for classes_z in classes.values():
        raw = {z: (7 * z[0] + 11 * z[1] ** 2 + 3) % 29 for z in classes_z}
        total = sum(raw.values())
        for z, val in raw.items():
            values[z] = len(classes_z) * val - total
    assert_primitive(values, p, exponent)
    return values


def check_restriction():
    counts = [0, 0, 0, 0]
    for p, b_max in [(2, 8), (3, 6), (5, 4), (7, 4), (11, 3)]:
        for b in range(1, b_max + 1):
            values = primitive_test(p, b)
            for a in range(1, b + 1):
                norm = 0
                visits = {}
                for s, t in directions(p, a):
                    counts[0] += 1
                    if a == b:
                        norm += values[s, t] ** 2
                        visits[s, t] = 1
                        continue
                    test = {}

                    # Enumerate all lifts in a basis whose first column is (s,t).
                    for v, w in directions(p, b - a):
                        if v % p == 0:
                            test[v, w] = 0
                            counts[1] += 1
                            continue
                        c, d = (0, 1) if s == 1 else (1, 0)
                        out = reduce_direction(
                            v * s + p**a * w * c, v * t + p**a * w * d, p, b
                        )
                        assert reduce_direction(*out, p, a) == (s, t)
                        test[v, w] = values[out]
                        visits[out] = visits.get(out, 0) + 1
                        counts[2] += 1
                    assert_primitive(test, p, b - a)
                    norm += squared_mass(test)
                assert visits == dict.fromkeys(values, 1)
                assert norm == squared_mass(values)
                counts[3] += 1
    print("Restrictions, zeroed, lifts, equal norms", *counts)


def check_prediction():
    counts = [0, 0, 0, 0]
    for p in (2, 3, 5, 7, 11, 13):
        for a, h in ((1, 0), (2, 0), (2, 1)):
            top = directions(p, a)
            prev = directions(p, h)
            degree = p + (a == 1)
            total = dict.fromkeys(top, 0)
            norms = dict.fromkeys(prev, 0)
            for b in range(p**a):
                coeff = {
                    (x, y): (x * (b + 4) + 17 * y + 9 * b) % 19 - 10 for x, y in prev
                }
                z = (1, -b % p**a)
                chars = {}
                sums = dict.fromkeys(prev, 0)

                # Characters here have been multiplied by the degree.
                for x, y in top:
                    actual = x % p != 0 and (x * b + y) % p**a == 0
                    assert actual == ((x, y) == z)
                    congruent = reduce_direction(x, y, p, a - 1) == reduce_direction(
                        *z, p, a - 1
                    )
                    t = actual * degree - int(congruent)
                    chars[x, y] = t
                    point = reduce_direction(x, y, p, h)
                    sums[point] += t * t
                    total[x, y] += t * coeff[point]
                    counts[0] += 1
                    counts[1] += bool(t)
                assert_primitive(chars, p, a)
                assert max(sums.values()) <= degree**2
                for point in prev:
                    norms[point] += abs(coeff[point])
            assert_primitive(total, p, a)
            for point in prev:
                lhs = sum(
                    v * v
                    for z, v in total.items()
                    if reduce_direction(*z, p, h) == point
                )
                assert lhs <= (degree * norms[point]) ** 2
                counts[2] += 1
                counts[3] += lhs != 0
    print("Digit tests, nonzero, bounds, nonzero sums", *counts)


def check_centers():
    counts = [0, 0, 0]
    for q, r in product(range(1, 32), repeat=2):
        d = gcd(q, r)
        denom = q * r // d
        residues = [0] * denom
        for a, b in product(range(q), range(r)):
            residues[((a * r - b * q) // d) % denom] += 1
            counts[0] += 1
        assert residues == [d] * denom

        # Radius pair is u/denom, v/denom.
        for u, v in product([1, 2, 3, 7, 13], repeat=2):
            if 4 * (u + v) >= denom:
                continue
            total = 0
            for j in range(1, u + v):
                length = min(u, j + v) - max(-u, j - v)
                total += length * (residues[j] + residues[-j])
            assert total * denom <= 8 * q * r * u * v
            counts[1] += 1
            counts[2] += total > 0
    print("Pairs of grid points, overlaps, positive", *counts)


def check_scales():
    total = 0
    longest = 0
    for b in range(1, 200):
        beta = Fraction(b, 300)
        for num in range(1, 120):
            t = Fraction(num, 300)
            k = 2 if 3 * t >= 1 else 1 + beta // t
            assert beta < k * t < 1
            eta = min(k * t - beta, 1 - k * t) / 2
            assert max(1 + beta - k * t, k * t) + eta * k * t < 1
            total += 1
            longest = max(k, longest)
    print("Scale tests, largest product length", total, longest)


if __name__ == "__main__":
    check_restriction()
    check_prediction()
    check_centers()
    check_scales()
