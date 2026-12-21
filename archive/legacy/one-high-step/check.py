"""Exact tests of the congruence, exceptional family and central direction."""

from functools import cache
from itertools import product
from math import gcd


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def verify_lattices():
    lines = bounded = nonprimitive = 0
    for c in range(2, 24):
        for x, y in product(range(c), repeat=2):
            det = c // gcd(c, x, y)
            assert len({x * i % c for i in range(c)}) <= det
            assert len({(x * i + y * j) % c for i in range(c) for j in range(c)}) == det
            prior = None
            for L in (1, 2, 4, 6):
                pts = [
                    (a, b)
                    for a, b in product(range(-L, L + 1), repeat=2)
                    if (a or b) and (a * x + b * y) % c == 0
                ]
                if not pts:
                    continue
                s, t = min(pts, key=lambda p: max(map(abs, p)))
                crosses = [s * b - t * a for a, b in pts]
                assert all(h % det == 0 for h in crosses)
                if any(crosses):
                    assert (len(pts) - 1) * det <= 8 * L * L
                    bounded += 1
                    continue
                h = max(abs(s), abs(t))
                assert len(pts) == 2 * (L // h)
                if prior:
                    assert prior in ((s, t), (-s, -t))
                prior = (s, t)
                if gcd(s, t) > 1:
                    nonprimitive += 1
                lines += 1
    assert nonprimitive
    return lines, bounded, nonprimitive


def verify_normals():
    count = divisibility = 0
    for x, y, z in product(range(1, 23), repeat=3):
        G = gcd(x, y, z)
        D = max(x, y, z) // G
        for a, b in product(range(1, 7), range(-6, 7)):
            term = a * x + b * y
            if not b or not term or term % z:
                continue
            d = -term // z
            if gcd(a, b, d) > 1:
                continue
            h = max(abs(a), abs(b), abs(d))
            r = gcd(a, b)
            assert z % r == 0
            assert d % (gcd(x, y) // G) == 0
            assert 2 * h * h * (max(x, y) // gcd(x, y)) >= D
            count += 1
            for nx, ny in product(range(2), range(3)):
                top = -(a * nx + b * ny)
                if top % d:
                    continue
                nz = top // d
                assert nz % r == 0
                disp = (x * ny - y * nx) // gcd(x, y)
                assert disp % (d // (gcd(x, y) // G)) == 0
                divisibility += 1
    return count, divisibility


def verify_exceptions():
    count = 0
    for xp, yp, P, Q, r in product(
        range(1, 5), range(1, 5), (1, 2), (-2, -1, 1, 2), (1, 2, 3)
    ):
        Z = P * xp + Q * yp
        if not Z:
            continue
        for zp in divisors(abs(r * Z)):
            m = -r * Z // zp
            for l1, l2, l3 in product(range(1, 4), repeat=3):
                x, y, z = xp * l1, yp * l2, zp * l3
                a, b = P * l2, Q * l1
                W = a * x + b * y
                q = gcd(z, W)
                assert W * r * l3 == -m * l1 * l2 * z
                assert abs(W) // q <= abs(m * l1 * l2)
                assert z // q <= abs(r * l3)
                for c in divisors(z):
                    cp = c // gcd(c, l3)
                    if Z % cp:
                        continue
                    assert q % cp == 0
                    assert c // gcd(c, q) <= l3
                    assert (q // gcd(q, x, y)) * (c // gcd(c, q)) >= c // gcd(c, x, y)
                    for g in divisors(x):
                        assert gcd(g, q) <= abs(b) * gcd(g, y, z)
                        assert gcd(q, a * g) <= abs(a * b) * gcd(q, x, y)
                    count += 1
    return count


def verify_obstruction():
    count = 0
    for N in range(4, 40):
        c, g = N**3, N**3 + 1
        for i, j in product(range(1, N // 2 + 1), repeat=2):
            x, z = g + c * g * i, c + c * g * j
            y = x + z
            assert y == g + c + (i + j) * g * c
            assert gcd(c, x, y) == gcd(g, y, z) == 1
            h = max(x, z) // gcd(x, z)
            assert h >= N**3
            assert 8 * N * (h // (4 * N)) >= h
            count += 1
    return count


if __name__ == "__main__":
    for fn in (
        verify_lattices,
        verify_normals,
        verify_exceptions,
        verify_obstruction,
    ):
        print(fn.__name__, fn())
