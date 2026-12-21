"""Integer checks for the two incident lists estimate."""

from collections import defaultdict
from fractions import Fraction
from itertools import pairwise
from math import gcd


def dyadic(n):
    return 1 << (abs(n).bit_length() - 1)


def ratio(q, H, Y, first, second):
    X, a, b = first
    L, h, k = second
    assert b != k
    assert a * X + b * Y == -q == h * L + k * Y
    assert gcd(b * k, q) == gcd(X * L, q) == 1
    A, B = gcd(a, h), gcd(b, k)
    r, s, t, u = a // A, b // B, h // A, k // B
    P, Q = r * u, t * s
    assert A * (P * X - Q * L) == (s - u) * q
    assert gcd(P, Q) == 1 and P * X != Q * L
    assert A == (s - u) * q // (P * X - Q * L)
    assert (q + a * X) % B == 0
    assert Y == -(q + a * X) // b
    g = gcd(A, q)
    assert (P * X - Q * L) % (abs(q) // g) == 0
    K1, K2, A0, B0 = map(dyadic, (a, h, A, B))
    R = Fraction(P, Q)
    assert abs(R) <= Fraction(4 * K1, K2)
    err = abs(R - Fraction(L, X))
    assert err == Fraction(abs((b - k) * q), abs(h * b) * X)
    assert err <= Fraction(4 * abs(q), K2 * X)
    assert abs(Q) * A0 * B0 <= 4 * K2 * H
    return (X, L, K1, K2, A0, B0, g), R


def check_group(q, H, key, slopes):
    X, _, K1, K2, A0, B0, g = key
    spacing = Fraction(abs(q) * (A0 * B0) ** 2, g * (4 * K2 * H) ** 2)
    values = sorted(slopes)
    assert all(t - s >= spacing for s, t in pairwise(values))
    width = 8 * min(Fraction(K1, K2), Fraction(abs(q), K2 * X))
    assert len(values) <= 1 + width / spacing
    return width, spacing


def cases():
    count = diagonal = back = expanded = common = multiple = 0
    for H in (3, 5, 7):
        for q in [H, -H, H * (H + 2)]:
            groups = defaultdict(set)
            for Y in range(1, 30):
                rows = []
                for b in range(-2 * H, 2 * H + 1):
                    if abs(b) < H or gcd(b, q) > 1:
                        continue
                    v = -q - b * Y
                    for a in range(-H, H + 1):
                        if not a or v % a or v // a <= 0 or gcd(v // a, q) > 1:
                            continue
                        rows.append((v // a, a, b))
                for first in rows:
                    for second in rows:
                        if first[2] == second[2]:
                            assert first[0] * first[1] == second[0] * second[1]
                            diagonal += 1
                            continue
                        key, R = ratio(q, H, Y, first, second)
                        groups[key].add(R)
                        count += 1
                        common += int(key[-1] > 1)
                        back += int(R < 0)
            for key, slopes in groups.items():
                check_group(q, H, key, slopes)
                multiple += int(len(slopes) > 1)
                expanded += 1
    print(
        "ordered pairs, diagonal, negative ratio, shared g",
        count,
        diagonal,
        back,
        common,
    )
    print("spacing groups, several ratios", expanded, multiple)
    assert min(count, diagonal, back, common, multiple) > 0


def crt(value, modulus, residue, divisor):
    assert gcd(modulus, divisor) == 1
    increment = (residue - value) * pow(modulus, -1, divisor) % divisor
    return value + modulus * increment, modulus * divisor


def slow():
    count = sharp = common = 0
    gaps = []
    for p in (11, 23, 29, 41, 53, 59, 83):
        H = p
        a, h = p - 1, p - 2
        b, k = -(p + 2), -(p + 3)
        for Z in (1, 97, 997, 1000003):
            q = p * Z
            assert gcd(q, a * h * b * k) == 1
            Y, step = 1, q
            Y, step = crt(Y, step, -q * pow(b, -1, a), a)
            Y, step = crt(Y, step, -q * pow(k, -1, h), h)
            Y += step * p**4
            X, L = (-q - b * Y) // a, (-q - k * Y) // h
            key, R = ratio(q, H, Y, (X, a, b), (L, h, k))
            width, spacing = check_group(q, H, key, [R])
            assert width < spacing and X > Z * H**3
            unconstrained = Fraction(8 * key[2], key[3])
            if Z == 1:
                assert unconstrained > 100 * spacing
                gaps.append(unconstrained // spacing)
            sharp += int(unconstrained > spacing)
            count += 1
        Y = p * (1 + p**6)
        X, L = (-p - b * Y) // p, (-p - k * Y) // p
        key, R = ratio(p, H, Y, (X, p, b), (L, p, k))
        assert key[-1] == p
        width, spacing = check_group(p, H, key, [R])
        assert width < spacing
        common += 1
    print(
        "slow third labels, widened by ignoring (7), shared prime", count, sharp, common
    )
    print("unrestricted width / spacing at Z=1, integer part", *gaps)


if __name__ == "__main__":
    cases()
    slow()
