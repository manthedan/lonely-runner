"""Exact checks of the determinant coordinates and valuation kernels."""

from collections import Counter
from itertools import product
from math import gcd, lcm


def representatives(a, b, g, n):
    x = (-pow(b, -1, a)) % a
    z = (1 + b * x) // a
    assert a * z - b * x == 1
    for j in range(g):
        yield x * n + a * j, z * n + b * j


def joint_checks():
    total = 0
    for v, w in product(range(1, 20), repeat=2):
        g, ell = gcd(v, w), lcm(v, w)
        a, b = v // g, w // g
        empirical = Counter()
        orbits = {}
        for n in range(ell):
            points = {(u % v, t % w) for u, t in representatives(a, b, g, n)}
            assert len(points) == g
            assert all((a * t - b * u - n) % ell == 0 for u, t in points)
            law = Counter((gcd(u, v), gcd(t, w)) for u, t in points)
            assert law == orbits.setdefault(gcd(n, ell), law)
            empirical.update(law)
            total += 1
        independent = Counter(
            (gcd(u, v), gcd(t, w)) for u in range(v) for t in range(w)
        )
        assert empirical == independent
    print("Determinant fibers", total)


def kernel_checks():
    total = 0
    for p, e in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1), (5, 2)]:
        g = p**e
        marginal = Counter(gcd(u, g) for u in range(g))
        for a, b in product(range(1, 11), repeat=2):
            if gcd(a, b) != 1 or a * b % p == 0:
                continue
            integrated = Counter()
            for n in range(g):
                joint = Counter(
                    (gcd(u, g), gcd(t, g)) for u, t in representatives(a, b, g, n)
                )
                for i in marginal:
                    assert sum(joint[i, j] for j in marginal) == marginal[i]
                    assert sum(joint[j, i] for j in marginal) == marginal[i]
                if n % p:
                    assert joint[1, 1] == g - 2 * g // p
                    for i in marginal:
                        if i > 1:
                            assert joint[i, 1] == joint[1, i] == marginal[i]
                    # The correlation of the two p-divisibility indicators.
                    both = sum(c for (i, j), c in joint.items() if i > 1 and j > 1)
                    count = g - marginal[1]
                    covariance = g * both - count**2
                    variance = count * (g - count)
                    assert covariance * (p - 1) == -variance
                integrated.update(joint)
                total += 1
            for i, j in product(marginal, repeat=2):
                assert integrated[i, j] == marginal[i] * marginal[j]
    print("Local valuation kernels", total)


if __name__ == "__main__":
    joint_checks()
    kernel_checks()
