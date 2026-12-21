"""Small independent checks. Run with Python 3.9+ and no dependencies."""

from cmath import exp, pi
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import gcd


def cross(x, y):
    return [x[i - 2] * y[i - 1] - x[i - 1] * y[i - 2] for i in range(3)]


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def overlap(lo, hi):
    return max(0, min(hi) - max(lo))


def raw(v, n):
    """Integrate directly starting with numerators of the smallest speed."""
    total = Q(0)
    for m0 in range(v[0] + 1):
        t = Q(m0, v[0])
        # Each other center is within 2/(N*v[0]) of this center.
        choices = []
        for w in v[1:]:
            center = int(t * w)
            pad = 2 * w // (n * v[0]) + 2
            choices.append(range(max(0, center - pad), min(w, center + pad) + 1))
        for m1, m2 in product(*choices):
            centers = [t, Q(m1, v[1]), Q(m2, v[2])]
            if len(set(centers)) < 3:
                continue
            lo = [z - Q(1, w * n) for z, w in zip(centers, v)]
            hi = [z + Q(1, w * n) for z, w in zip(centers, v)]
            total += overlap([0] + lo, [1] + hi)
    return total


def determinant(v, n):
    g = gcd(*v)
    w = [z // g for z in v]
    h0 = Q(max(w), n)
    x = [Q(z, max(w)) for z in w]
    total = Q(0)
    bound = int(2 * h0)
    for a, b in product(range(-bound, bound + 1), repeat=2):
        c, r = divmod(-a * w[0] - b * w[1], w[2])
        if r or not a * b * c or abs(c) > bound:
            continue
        y = [z / (h0 * dot(x, x)) for z in cross(x, [a, b, c])]
        lo = [(-1 - z) / t for z, t in zip(y, x)]
        hi = [(1 - z) / t for z, t in zip(y, x)]
        total += overlap(lo, hi) / (n * n * h0)
    return total


def units(q):
    return [i for i in range(q) if gcd(i, q) == 1]


def mobius(n):
    value = 1
    for p in range(2, n + 1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            value = -value
    return value


def phase(n, q):
    return exp(2j * pi * (n % q) / q)


def check_lifts():
    count = 0
    for q in range(1, 51):
        uq = units(q)
        for r in range(1, q + 1):
            if q % r:
                continue
            d, ur = q // r, units(r)
            for a in ur:
                lifts = [b for b in uq if b % r == a]
                for h in range(q):
                    left = sum(phase(h * b, q) for b in lifts) / len(lifts)
                    right = (
                        d
                        * len(ur)
                        / len(uq)
                        * sum(
                            mobius(l) / l * phase((h * l // d) * a * pow(l, -1, r), r)
                            for l in range(1, d + 1)
                            if d % l == 0 and gcd(l, r) == 1 and h * l % d == 0
                        )
                    )
                    assert abs(left - right) < 1e-10, (q, r, a, h)
                    count += 1
    return count


if __name__ == "__main__":
    tested = positive = 0
    for n in (4, 5, 7):
        for speeds in combinations_with_replacement(range(4, 16), 3):
            left, right = raw(speeds, n), determinant(speeds, n)
            assert left == right, (n, speeds, left, right)
            tested += 1
            positive += left > 0
    print(f"determinant matches {tested} triples, {positive} with positive measure")
    print(f"unit lift matches {check_lifts()} tests")
