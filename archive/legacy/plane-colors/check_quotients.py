"""Independent checks of restriction and interpolation with noncommuting periods."""

from fractions import Fraction as F
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("Assertions required.")


def interpolate(values, qs):
    """Coefficient list indexed in increasing degree, over the rationals."""
    n = len(values)
    ans = [F(0)] * n
    for i, a in enumerate(values):
        others = [q for j, q in enumerate(qs[:n]) if i != j]
        c = [F(a, prod(qs[i] - q for q in others))]
        for q in others:
            c = [x - q * y for x, y in zip([0] + c, c + [0], strict=True)]
        ans = [x + y for x, y in zip(ans, c, strict=True)]
    return tuple(ans)


def evaluate(v, q):
    return sum(a * q**i for i, a in enumerate(v))


def mul(v, w):
    a, b, c = v
    x, y, z = w
    t = [F(0)] * 3
    for i, j in product(range(2), repeat=2):
        t[i + j] += (a[i] * y[j] - b[i] * x[j]) / 2
    return (
        tuple(a[i] + x[i] for i in range(2)),
        tuple(b[i] + y[i] for i in range(2)),
        tuple(c[i] + z[i] + t[i] for i in range(3)),
    )


def restrict(z, q):
    return tuple(evaluate(x, q) for x in z)


def invert(z):
    return tuple(tuple(-x for x in v) for v in z)


def test():
    qs = (2, 4, 7)
    z = ((F(3, 17), F(-1, 23)), (F(13, 7), F(-7, 5)), (F(3, 7), F(-2, 11), F(1, 13)))
    tests = skipped = naive = 0
    for m in (1, 3, 5):
        L = 2 * m
        for values in product((-1, 0, 1), repeat=7):
            delta = tuple(
                interpolate([L * 30 * i for i in v], qs)
                for v in (values[:2], values[2:4], values[4:])
            )
            if any(any(u % (L * 30) for u in restrict(delta, q)) for q in qs):
                skipped += 1
                continue
            target = mul(z, delta)
            quotient = mul(invert(z), target)
            assert quotient == delta
            assert all(t % L == 0 for row in quotient for t in row)
            if any((t - u) % L for t, u in zip(target[-1], z[-1], strict=True)):
                naive += 1
            for q in qs:
                x, y, z0 = restrict(z, q)
                x1, y1, z1 = restrict(target, q)
                assert (x1 - x, y1 - y, z1 - z0 - (x * y1 - y * x1) / 2) == restrict(
                    quotient, q
                )
            tests += 1
    print(
        "Heisenberg quotients",
        tests,
        "incompatible extra slopes",
        skipped,
        "central differences failing the naive test",
        naive,
    )
    # The vanishing of Y-2X on the first slope and Y-7X on the last suffices here.
    row = (F(14, 2), F(-9, 2), F(1, 2))
    assert all(evaluate(row, q) % 1 == 0 for q in qs)
    assert any(t % 1 for t in row)
    print("Same-level counterexample passed")


if __name__ == "__main__":
    test()
