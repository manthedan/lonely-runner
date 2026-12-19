"""Exact finite identities in axis-window.md. Python 3.10+."""

from fractions import Fraction as F
from itertools import pairwise, product
from math import gcd, lcm, prod
from random import Random

if not __debug__:
    raise RuntimeError("Use assertions")


def centered_aggregate(intervals, coeffs, N, D):
    """Section density by inclusion-exclusion on a three-dimensional box."""
    left = [min(c * x, c * y) for (x, y), c in zip(intervals, coeffs)]
    lengths = [abs(c) * (y - x) for (x, y), c in zip(intervals, coeffs)]
    total = 0
    for e in product((0, 1), repeat=3):
        s = N * D - sum(left) - sum(x * y for x, y in zip(lengths, e))
        total += (-1) ** sum(e) * max(0, s) ** 2
    return F(N * total, 2 * prod(map(abs, coeffs)))


def triangle_area(x, y):
    return abs((x[0] * y[1] - x[1] * y[0]) / 2)


def clip(poly, f):
    ans = []
    for x, y in zip(poly, poly[1:] + poly[:1]):
        s, t = f(x), f(y)
        if s >= 0:
            ans.append(x)
        if (s < 0) != (t < 0):
            ans.append(tuple((a * t - b * s) / (t - s) for a, b in zip(x, y)))
    return ans


def direct_integral(intervals, N, D, a, b, A, B):
    """Independent polygon clipping for J(D)."""
    (x0, x1), (y0, y1), (z0, z1) = intervals
    poly = [(F(y), F(z)) for y, z in ((y0, z0), (y1, z0), (y1, z1), (y0, z1))]

    def error(point):
        y, z = point
        return N * D + A * z + b * B * y

    poly = clip(poly, lambda p: error(p) - a * B * x0)
    poly = clip(poly, lambda p: a * B * x1 - error(p))
    if not poly:
        return 0
    points = [(x - poly[0][0], y - poly[0][1]) for x, y in poly]
    return F(N, a * B) * sum(triangle_area(x, y) for x, y in pairwise(points))


def direct_residues(w, u, a, b, A, B, f, h, D):
    """Uniform solutions modulo M to the primitive three-column relation."""
    M = lcm(w, u)
    step = gcd(M, b * B)
    total = count = 0
    # Use the true period here, without averaging along the shorter columns.
    for x, z in product(range(M), repeat=2):
        if (a * B * x - A * z + D) % step == 0:
            total += step * f[gcd(x, w)] * h[gcd(z, u)]
            count += step
    assert count == M * M
    return F(total, count)


def paired_residues(w, u, a, b, A, B, g, f, h, D):
    d = gcd(b, w)
    assert gcd(a, d) == 1
    m = (D * pow(A, -1, B)) % B
    n = (A * m - D) // B
    assert A * m - B * n == D
    total = 0
    for k in range(g):
        nk, mk = n + A * k, m + B * k
        x = nk * pow(a, -1, d) % d
        total += h[gcd(mk, u)] * sum(f[gcd(y, w)] for y in range(x, w, d))
    return F(total, g * (w // d))


def run():
    rng = Random(0xD376)
    checks = extra = 0
    for _ in range(1200):
        w, u, p = (rng.randrange(1, 15) for _ in range(3))
        a, b = rng.randrange(1, 8), rng.randrange(1, 8) * rng.choice((-1, 1))
        r = a * w - b * p
        if not r or gcd(a, b) != 1:
            continue
        g = gcd(u, r)
        A, B = r // g, u // g
        coeffs = a * B, -b * B, -A
        assert gcd(*coeffs) == 1
        f = {i: rng.randrange(3) for i in range(1, w + 1)}
        h = {i: rng.randrange(3) for i in range(1, u + 1)}
        N = 29
        intervals = [tuple(sorted(rng.sample(range(-3, 4), 2))) for _ in range(3)]
        for D in (-3, -1, 0, 1, 3):
            assert direct_integral(intervals, N, D, a, b, A, B) == centered_aggregate(
                intervals, coeffs, N, D
            )
            assert direct_residues(w, u, a, b, A, B, f, h, D) == paired_residues(
                w, u, a, b, A, B, g, f, h, D
            )
            checks += 1
        t = abs(r * a * u) // gcd(r, a * u) ** 2
        for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23):
            if (A * B) % prime == 0 and t % prime:
                assert A % prime == 0 and B % prime and b % prime
                extra += 1
    print(f"{checks:,} exact box sections and conditional residue laws")
    print(f"{extra:,} disappearing prime factors")


if __name__ == "__main__":
    run()
