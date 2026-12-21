"""Integer upper sums for the periodic majorant of max(t,0)*exp(-t)."""

from functools import lru_cache
from math import isqrt

from core import Q, exp_bounds, up

# exp(i k h/2) through 128 harmonics, h given in units of 1/Q.
R = 10**18
K = 128
ERR = 10**9
assert __debug__ and ERR * 10**9 == R
assert 2 * R < 17 * 121645100408832000


@lru_cache(5000)
def phases(h):
    assert abs(h) <= 256 * Q
    # Taylor through degree 18 at i h/(256 Q).
    a, b = R, 0
    c, d = a, b
    for j in range(1, 19):
        c, d = -d * h // (256 * Q * j), c * h // (256 * Q * j)
        a += c
        b += d
    for _ in range(7):
        a, b = (a * a - b * b) // R, 2 * a * b // R
    x, y = a, b
    out = []
    for _ in range(K):
        out.append((x, y))
        x, y = (x * a - y * b) // R, (x * b + y * a) // R
    return out


@lru_cache(20000)
def harmonic(h, power):
    mass = up(exp_bounds(h)[1], power)
    return mass, [(mass * x, mass * y) for x, y in phases(h)]


S = 10**12
# e/(4*pi)<0.21634, from pi>3.14159 and e<2.71829.
assert exp_bounds(Q)[1] * 100000 <= Q * 271829
assert 21634 * 4 * 314159 > 100000 * 271829
# Use Machin's identity and alternating arctangent sums for the pi bound.
from fractions import Fraction as F

assert 16 * sum((F(-1) ** j) / ((2 * j + 1) * 5 ** (2 * j + 1)) for j in range(6)) - F(
    4, 239
) > F(314159, 100000)
COEFS = [up(S * 8, 4 + k * k) for k in range(1, K + 1)]


class Local:
    def __init__(self, p, t, early):
        self.p = p
        self.t = t
        self.early = early
        self.mass = 0
        self.parts = [(0, 0)] * K
        self.tail = 0

    def shift(self, change, sign):
        m, arr = change
        self.mass += sign * m
        if sign > 0:
            self.parts = [(a + x, b + y) for (a, b), (x, y) in zip(self.parts, arr)]
        else:
            self.parts = [(a - x, b - y) for (a, b), (x, y) in zip(self.parts, arr)]

    def factors(self, h):
        e = exp_bounds(h)[1]
        p = self.p
        main = Q * Q + e * (self.mass + self.tail)
        out = [up(S * (p - 1) * main, p * Q * Q)]
        err = e * self.tail + up(3 * ERR * e * self.mass, R) + 3
        for (c, d), (a, b) in zip(self.parts, phases(h)):
            x = Q * Q + e * (a * c - b * d) // (R * R)
            y = e * (a * d + b * c) // (R * R)
            value = isqrt(x * x + y * y) + err
            out.append(up(S * (p - 1) * value, p * Q * Q))
        return out


class Aggregate:
    def __init__(self, n):
        self.den = S**n
        self.total = [self.den] * (K + 1)
        self.last = [[S] * (K + 1) for _ in range(n)]

    def change(self, index, local):
        old = self.last[index]
        assert min(local) > 0
        self.total = [P // u * v for P, u, v in zip(self.total, old, local)]
        self.last[index] = local

    def bound(self):
        total = self.total
        acc = total[0] * (S + up(S * 8, K))
        acc += sum(u * v for u, v in zip(total[1:], COEFS))
        candidate = up(acc * 21634, 100000 * S)
        return up(Q * min(total[0], candidate), self.den)
