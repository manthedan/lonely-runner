"""Finite arithmetic checks for the inverse and frame calculations."""

from itertools import product
from math import factorial, gcd, prod

if not __debug__:
    raise RuntimeError("Assertions required")


def poles():
    cases = collisions = 0
    for p in (3, 5, 7, 11, 13):
        for d in range(2, min(6, p)):
            for t in product(range(1, p), repeat=d):
                r = [1] + [0] * (p - 1)
                for j in t:
                    r = [x - r[i - j] for i, x in enumerate(r)]
                # Independent certificate from the dth finite difference.
                power = sum(x * pow(i, d, p) for i, x in enumerate(r))
                assert power % p == ((-1) ** d * factorial(d) * prod(t)) % p != 0
                assert any(x % p for x in r)
                cases += 1
                collisions += sum(abs(x) for x in r) < 2**d
    print(cases, "pole checks,", collisions, "with cancellation of opposite shifts")


def frames():
    matrices = tests = levels = 0
    for a, b, c, d in product(range(-4, 5), repeat=4):
        q = abs(a * d - b * c)
        if q < 2 or gcd(a, b, c, d) != 1:
            continue
        # The adjugate rows span the dual quotient. A suitable linear
        # combination is a generator at every prime dividing q.
        k = next(k for k in range(q) if gcd(q, d - k * c, -b + k * a) == 1)
        alpha, beta = d - k * c, -b + k * a
        assert (alpha * a + beta * c) % q == (alpha * b + beta * d) % q == 0
        assert len({(alpha * t % q, beta * t % q) for t in range(q)}) == q
        matrices += 1
        for m in (1, 2, 3):
            if any(v % m for v in (a - 1, b, c, d - 1)):
                continue
            assert gcd(m, q) == 1
            for x, y in product(range(-2, 3), repeat=2):
                if x % m or y % m:
                    continue
                label = alpha * x + beta * y
                divisibility = gcd(q, d * x - b * y, a * y - c * x)
                assert gcd(q, label) == divisibility
                if divisibility != 1:
                    continue
                for z1, z2 in [(1, 2), (-3, 1), (5, -7)]:
                    z = alpha * z1 + beta * z2
                    l0 = (z * pow(m * label, -1, q)) % q
                    count = 0
                    for l in range(q):
                        u, v = z1 - m * l * x, z2 - m * l * y
                        n1, n2 = d * u - b * v, a * v - c * u
                        if n1 % q or n2 % q:
                            continue
                        count += 1
                        w1, w2 = n1 // (a * d - b * c), n2 // (a * d - b * c)
                        assert (w1 - z1) % m == (w2 - z2) % m == 0
                        assert l == l0
                        assert a * w1 + b * w2 + x * m * l == z1
                        assert c * w1 + d * w2 + y * m * l == z2
                    assert count == 1
                    tests += 1
                    levels += m > 1
    print(
        matrices,
        "cyclic quotients,",
        tests,
        "column lifts,",
        levels,
        "at levels above one",
    )


def boxes():
    tuples = checks = 0
    for d in range(2, 6):
        assert d + 2 <= 2**d
        for sides in ((2,) * d, tuple(2 + i % 2 for i in range(d))):
            N = prod(sides)
            indices = list(product(*(range(side) for side in sides)))
            for shift in range(4):
                value = {}
                total = 0
                for x in indices:
                    value[x] = (
                        sum((i + 1) ** 2 * v for i, v in enumerate(x)) + shift
                    ) % 5 - 2
                    weighted = value[x]
                    for i in range(d):
                        rest = x[:i] + x[i + 1 :]
                        weighted *= 1 - 2 * (
                            (prod(1 + v for v in rest) + i + shift) % 3 == 1
                        )
                    total += weighted
                cube = 0
                for x, y in product(indices, repeat=2):
                    factor = 1
                    for choice in range(1 << d):
                        pos = tuple((y if choice >> i & 1 else x)[i] for i in range(d))
                        factor *= value[pos]
                    cube += factor
                    tuples += 1
                assert total ** (2**d) <= cube * N ** (2**d - 2)
                checks += 1
    print(checks, "box inequalities,", tuples, "summands")


if __name__ == "__main__":
    poles()
    frames()
    boxes()
