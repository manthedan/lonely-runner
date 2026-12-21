"""Independent tests of translated frame parameters and reversed increments."""

from fractions import Fraction
from itertools import product
from math import gcd
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions")


def cross(u, v):
    a, b, c = u
    d, e, f = v
    return b * f - c * e, c * d - a * f, a * e - b * d


def dot(u, v):
    return sum(x * y for x, y in zip(u, v, strict=True))


def frames():
    rng = Random(319792)
    count = 0
    for m in (1, 2, 3, 6):
        for A in range(1, 12):
            for B in (-179, -5, 1, 4, 181):
                if gcd(A, B) != 1:
                    continue
                N = 17
                Q = max(A, Fraction(abs(B), N))
                alpha = Fraction(A, Q)
                beta = Fraction(B, N * Q)
                x, y, a, b = 1, 0, 0, 1
                for _ in range(4):
                    k = m * rng.choice([-1, 1])
                    x, y = x + k * a, y + k * b
                    k = m * rng.choice([-1, 1])
                    a, b = a + k * x, b + k * y
                assert x * b - y * a == 1
                z = rng.randrange(-3, 4) * m
                theta = Fraction(rng.randrange(101), 101)
                U, V = N * (theta * x + a), N * (theta * y + b)
                X, Y, Z = (Fraction(i, N) for i in (x, y, z))
                assert X * V - Y * U == 1
                lifted = set()
                for c in range(-2 * A, 2 * A + 1):
                    phi = (B * theta + (c % A) * m) / A
                    e = (c // A) * m
                    W = N * (theta * z + e + phi)
                    d = B + A * z
                    q1, q2 = b * d - y * m * c, -a * d + x * m * c
                    assert q1 % m == B % m and q2 % m == 0
                    assert q1 * x + q2 * y - A * z == B
                    assert q1 * U + q2 * V == A * W
                    assert gcd(A, q1, q2) == 1
                    r = (-Y, X, 0)
                    s = (Fraction(q1, Q), Fraction(q2, Q), -alpha)
                    t = cross(r, s)
                    assert dot(t, t) == (beta + alpha * Z) ** 2 + alpha**2 * (
                        X * X + Y * Y
                    )
                    assert dot((U, V, W), s) == 0
                    assert (q1, q2) not in lifted
                    lifted.add((q1, q2))
                    count += 1
                assert len(lifted) == 4 * A + 1
    print(f"Translated parameter pairs {count}")


def bilinear():
    rng = Random(159)
    total = 0
    for u in product((-1, 0, 1), repeat=3):
        if not u[2]:
            continue
        for v in product((-2, -1, 0, 1), repeat=3):
            a, b, c = cross(v, u)
            if a == b == c == 0:
                continue
            assert a or b
            for A in (1, 3, 5):
                for q1, q2 in product(range(-3, 4), repeat=2):
                    w = (q1, q2, -A)
                    d = cross(w, v)
                    assert not dot(d, w)
                    assert not dot(d, v)
                    assert dot(d, u) == q1 * a + q2 * b - A * c
                    total += 1
    print(f"Fixed-class increments {total}")
    count = 0
    for k in range(1, 7):
        for _ in range(100):
            coeff = [[rng.choice((-3, -1, 1, 3)) for _ in range(3)] for _ in range(k)]
            shifts = [rng.randrange(-5, 6) for _ in range(k)]
            ns = [rng.randrange(-4, 5) for _ in range(k)]
            q = [rng.randrange(-6, 7) for _ in range(3)]
            for mask in range(1, 2**k):
                pos = [i for i in range(k) if mask >> i & 1]
                i = mask % 3

                def val(a, ns=ns, coeff=coeff, shifts=shifts, pos=pos):
                    return sum(ns[j] * (dot(coeff[j], a) + shifts[j]) for j in pos)

                slope = sum(ns[j] * coeff[j][i] for j in pos)
                x = rng.randrange(-30, 31)
                step = rng.randrange(-25, 26)
                q2 = q[:]
                q2[i] -= step
                assert x + val(q) == x + step * slope + val(q2)
                count += 1
    print(f"Reversed increments {count}")


if __name__ == "__main__":
    frames()
    bilinear()
