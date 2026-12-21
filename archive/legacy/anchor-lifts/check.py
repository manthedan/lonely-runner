"""Finite branch, rounding, divisor and lattice checks."""

from itertools import product
from math import gcd


def lifts():
    cases = hits = reductions = 0
    Q = 37
    for d in range(1, 18):
        for v in range(1, 23):
            g = gcd(d, v)
            for M in (3, 7, 15, 24):
                for u in range(Q):
                    pairs = {}
                    for j in range(d):
                        w = v * (u + j * Q)
                        n = (2 * w + Q * d) // (2 * Q * d)
                        if abs(w - n * d * Q) * M <= d * Q:
                            m = n * d - v * j
                            assert abs(v * u - m * Q) * M <= d * Q
                            assert m % g == 0
                            assert abs((v // g) * u - m // g * Q) * M * g <= d * Q
                            pairs[m] = pairs.get(m, 0) + 1
                            hits += 1
                    assert all(n == g for n in pairs.values())
                    assert (len(pairs) - 1) * M * g <= 2 * d
                    reductions += len(pairs)
                    cases += 1
    print("lift tests, hits, reductions", cases, hits, reductions)


def nearest(n, q):
    return (2 * n + q) // (2 * q)


def positive(z):
    return next((u for u in z if u), 0) > 0


def lines():
    Q = 97
    tests = matches = empty = repeated = 0
    for I, J, K in ((2, 1, 3), (3, 2, 5)):
        box = [
            z
            for z in product(
                range(-I, I + 1),
                range(-J, J + 1),
                range(-K, K + 1),
            )
            if positive(z)
        ]
        for a, b in product(range(1, 18), repeat=2):
            if a == b:
                continue
            for u in range(1, Q):
                r, s = nearest(a * u, Q), nearest(b * u, Q)
                if (
                    b * r == a * s
                    or 4 * I * abs(a * u - Q * r) > Q
                    or 4 * J * abs(b * u - Q * s) > Q
                ):
                    continue
                for w in range(1, 28):
                    n = nearest(w * u, Q)
                    if 4 * K * abs(w * u - Q * n) > Q:
                        continue
                    tests += 1
                    found = [(x, y, z) for x, y, z in box if a * x + b * y + w * z == 0]
                    if not found:
                        empty += 1
                        continue
                    assert all(
                        r * x + s * y + n * z == 0 and z and (x or y)
                        for x, y, z in found
                    )
                    (x, y, z) = min(found)
                    assert gcd(x, y, z) == 1
                    H = len(found)

                    assert set(found) == {
                        (i * x, i * y, i * z) for i in range(1, H + 1)
                    }
                    assert abs(x) * H <= I and abs(y) * H <= J and abs(z) * H <= K
                    matches += H
                    repeated += H > 1
    assert empty and repeated
    print("rounding, relations, empty, repeated", tests, matches, empty, repeated)


def divisors():
    tests = total = 0
    for a, b in ((11, 23), (35, 48), (64, 73)):
        I, J = 6, 4
        for A in range(1, 5):
            for B in range(A, 9):
                for Q in (A, A + 2, 2 * A):
                    divisors = set()
                    pairs = 0
                    for x in range(-(I * A // Q), I * A // Q + 1):
                        for y in range(-(J * A // Q), J * A // Q + 1):
                            t = abs(a * x + b * y)
                            if not t:
                                continue
                            pairs += 1
                            for z in range(1, B // Q + 1):
                                if t % z == 0:
                                    divisors.add(t // z)
                    assert pairs * Q <= (4 * I * J + 2 * I + 2 * J) * A
                    assert len(divisors) * Q <= pairs * B
                    tests += 1
                    total += len(divisors)
    print("direction boxes, candidate labels", tests, total)


def basis():
    tests = coords = axes = 0
    for a, b in product(range(1, 14), repeat=2):
        for D in range(1, 12):
            c = D // gcd(D, a)
            g, f = min(
                (g, f)
                for g in range(1, D + 1)
                for f in range(c)
                if (a * f + b * g) % D == 0
            )
            aa, bb = a * c // D, (a * f + b * g) // D
            for x, y in product(range(-11, 12), range(-6, 7)):
                tests += 1
                ok = (a * x + b * y) % D == 0
                j = y // g
                i = (x - f * j) // c
                assert ok == (x == c * i + f * j and y == g * j)
                if ok:
                    assert a * x + b * y == D * (aa * i + bb * j)
                    assert (y == 0) == (j == 0)
                    coords += 1
                    axes += not y
    print("basis tests, integral coordinates, on axis", tests, coords, axes)


if __name__ == "__main__":
    lifts()
    lines()
    divisors()
    basis()
