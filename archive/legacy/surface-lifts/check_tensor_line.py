"""Test the binary interpolation and parallel shifts at prime powers."""

from itertools import combinations, product
from math import gcd


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def quadratic(u):
    return (u[0] ** 2, u[0] * u[1], u[1] ** 2)


def det3(a, b, c):
    return (
        a[0] * det(b[1:], c[1:]) - b[0] * det(a[1:], c[1:]) + c[0] * det(a[1:], b[1:])
    )


def interpolation(vectors):
    checked = 0
    for u, v, w in combinations(vectors, 3):
        assert det3(quadratic(u), quadratic(v), quadratic(w)) == det(u, v) * det(
            u, w
        ) * det(v, w)
        checked += 1
    return checked


def bilinear(vectors):
    content = cramer = 0
    for (a, b), (c, d) in product(vectors, repeat=2):
        assert gcd(a * c, a * d + b * c, b * d) == gcd(a * c, a * d, b * c, b * d)
        content += 1
        determinant = a * d - b * c
        if determinant == 0:
            continue
        for s, t, u in product(range(-2, 3), repeat=3):
            q = -(s * a * a + 2 * t * a * b + u * b * b)
            value = (s * a + t * b) * c + (t * a + u * b) * d
            result = determinant**2 * (s * u - t * t) + value**2
            if q:
                assert (result * gcd(a, b)) % q == 0
                cramer += 1
    return content, cramer


def order(p, t, n):
    if t == 0:
        return n
    count = 0
    while t % p == 0:
        t //= p
        count += 1
    return count


def parallel():
    checks = 0
    for p, n in [(2, 1), (2, 2), (2, 4), (2, 6), (3, 2), (3, 3), (5, 2)]:
        g = p**n
        for x, y, z, w in product(range(-4, 5), repeat=4):
            if x * y * (x * w - y * z) == 0:
                continue
            r = gcd(x, y)
            a, b = x // r, y // r
            h = gcd(g, x * y, x * w + y * z)
            alpha = order(p, r, n)
            beta = order(p, a * b, n)
            gamma = order(p, a * w + b * z, n)
            c = min(n, beta, gamma)
            loss = order(p, h, n)
            assert loss == min(n, 2 * alpha + beta, alpha + gamma)
            modulus = p ** max(0, n - c - loss // 2)
            residues = set()
            for k in range(g):
                z1, w1 = z + a * k, w + b * k
                matched = all(
                    t % g == 0 for t in [x * (w - w1), y * (z - z1), z * w - z1 * w1]
                )
                equations = (r * a * b * k) % g == 0 and (
                    (a * w + b * z) * k + a * b * k * k
                ) % g == 0
                assert matched == equations
                if matched:
                    residues.add(k % modulus)
            assert 1 <= len(residues) <= 2
            checks += 1
    return checks


if __name__ == "__main__":
    points = [(a, b) for a, b in product(range(-3, 4), repeat=2) if a or b]
    print("quadratic interpolation", interpolation(points))
    print("content and Cramer divisions", *bilinear(points))
    print("parallel residue tests", parallel())
