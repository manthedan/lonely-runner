"""Independent finite checks of interpolation and a proportional box cutoff."""

from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def scale(q, a):
    return tuple(q * x for x in a)


def mul(a, b):
    return (a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[1] * b[1])


def bch(g, h):
    x, y, z = g
    a, b, c = h
    bracket = plus(mul(x, b), scale(-1, mul(y, a)))
    return (plus(x, a), plus(y, b), plus(plus(z, c), scale(F(1, 2), bracket)))


def evalpoly(c, t):
    return sum(x * t**i for i, x in enumerate(c))


def interpolate(a, b, c):
    """Degree two in the order 1,t,t^2 recovered at t=-1,1,3."""
    x = F(b - a, 2)
    y = F(c - b - 2 * x, 8)
    return b - x - y, x, y


def periods():
    trials = 0
    nonadditive = 0
    rng = Random(719)
    for m in (1, 3, 5):
        q = 2 * 16 * m
        for _ in range(210):

            def linear(q=q):
                a, b = (q * rng.randrange(-7, 8) for _ in range(2))
                return F(a + b, 2), F(b - a, 2)

            h = (
                linear(),
                linear(),
                interpolate(*(q * rng.randrange(-7, 8) for _ in range(3))),
            )
            g = tuple(tuple(F(rng.randrange(-11, 12), 7) for _ in c) for c in h)
            v = bch(g, h)
            h1 = bch(tuple(scale(-1, c) for c in g), v)
            assert h1 == h
            assert all(evalpoly(c, t) % q == 0 for c in h1 for t in (-1, 1, 3))
            assert all(x % (2 * m) == 0 for c in h1 for x in c)
            nonadditive += any(
                (a - b) % (2 * m) for a, b in zip(v[2], g[2], strict=True)
            )
            trials += 1
    assert nonadditive > 0
    return trials, nonadditive


def cutoff():
    """Constrain j through w=kj while summing in independent variables j,l."""
    p, radix = 2003, 41

    def encode(j):
        return (j[0] + radix * j[1]) % p

    def value(j):
        return (3 * j[0] - 2 * j[1] ** 2 + 1) % 17

    box = tuple(product(range(-2, 3), range(-3, 4)))
    cols = tuple(j for j in box if j[1] % 2 == 1)
    big = tuple(product(range(-20, 21), repeat=2))
    decode = {encode(j): j for j in big}
    assert len(decode) == len(big)
    tests = 0
    for k in (-4, -3, -2, 2, 3, 4):
        kw = {encode(scale(k, j)): j for j in cols}
        valid = [a for a in range(p) if (k * a) % p in kw]
        assert set(valid) == set(map(encode, cols))
        for u, v in product(range(-2, 3), repeat=2):
            if not v:
                continue
            direct = sum(
                value(plus(scale(u, j), scale(v, l))) for j, l in product(cols, box)
            )
            coded = sum(
                value(decode[(u * a + v * encode(l)) % p])
                for a, l in product(valid, box)
            )
            assert direct == coded
            tests += 1
    return tests


print("Period triples and failing additive subtraction", periods())
print("Nonprimitive coded cutoffs", cutoff())
