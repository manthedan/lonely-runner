"""Small exact checks for the three-direction estimates."""

from fractions import Fraction as F
from itertools import combinations, pairwise
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("assertions are required")


def endpoints():
    left, mid, right = F(1, 8), F(1, 4), F(1, 2)
    for lo, hi, a, b in (
        (left, mid, F(24, 1000), F(55, 10)),
        (mid, right, F(34, 1000), F(49, 10)),
    ):
        for t in (lo, hi):
            assert t**3 * (1 - t) ** 2 > a**2 * (1 + t) ** 8
        assert 9 - (1 + hi) ** 4 > (b - 3) ** 2
        assert a * b > F(1, 8)
    t = right
    # Convex versus concave comparison at t=1/2.
    assert (1 + t) ** 4 < 16 * t**3 * (1 + F(7, 10)) ** 2
    assert F(7, 10) ** 2 < 1 - t
    for q in (F(3, 8), F(9, 16)):
        assert 9 - 34 * q + 24 * q * q < 0
        assert 8 * q * (1 - q) ** 2 > 1 - q + q * q


def scalars():
    count = 0
    for i in range(1, 81):
        for j in range(1, i + 1):
            p, q = F(i, 80), F(j, 80)
            rho, sigma, t = 1 - p, 1 - q, p + q - 1
            diff = (
                t * (2 * rho * sigma + p * q * sigma + q * q * rho)
                - (rho + sigma) * p * q * q
            )
            assert diff == rho * sigma * (t * sigma - rho)
            count += 1
    return count


def distribution():
    # Arbitrary laws on 0,1,2,3,4 having total weight twelve.
    count = 0
    for knots in combinations(range(16), 4):
        points = (-1, *knots, 16)
        w = [F(b - a - 1, 12) for a, b in pairwise(points)]
        assert sum(w) == 1
        z = sum((i - 1) * w[i] for i in range(1, 5))
        m = sum(i * (i - 1) * w[i] for i in range(1, 5))
        d = sum(F((i - 1) ** 2, i) * w[i] for i in range(1, 5))
        assert z * z <= m * (z - d)
        assert 2 * z <= m
        count += 1
    return count


def grids():
    # Direct comparison for rectangular windows and all subgrids.
    count = 0
    for v in range(1, 19):
        for w in range(1, 19):
            for d in range(1, v + 1):
                if v % d:
                    continue
                for e in range(1, w + 1):
                    if w % e:
                        continue
                    for n in (6, 12, 24):
                        length = n * v * w
                        coincidence = 0
                        distinct = 0
                        for x in range(0, v, d):
                            for y in range(0, w, e):
                                delta = n * abs(x * w - y * v)
                                dist = min(delta, length - delta)
                                overlap = max(0, min(2 * v, 2 * w, v + w - dist))
                                if dist == 0:
                                    coincidence += overlap
                                else:
                                    distinct += overlap
                        assert coincidence == 2 * min(v, w) * gcd(v // d, w // e)
                        assert distinct * d * e * n * n <= 4 * length
                        count += 1
    return count


def centers():
    rate = 0
    n = 23
    den = lcm(*range(1, 11))
    full = n * den
    for mask in range(1, 1 << 10):
        speeds = [i + 1 for i in range(10) if mask >> i & 1]
        winner = {}
        for v in speeds:
            for j in range(v):
                winner.setdefault(j * den // v, v)
        # Sweep integer endpoints on a circle of circumference n*den.
        update = {0: 0, full: 0}
        initial = 0
        for x, v in winner.items():
            u = (n * x - den // v) % full
            w = (n * x + den // v) % full
            initial += int(w < u)
            update[u] = update.get(u, 0) + 1
            update[w] = update.get(w, 0) - 1
        active = initial
        factorial = 0
        mass = 0
        last = 0
        for s in sorted(update):
            factorial += (s - last) * active * (active - 1)
            mass += (s - last) * active
            active += update[s]
            last = s
        assert active == initial
        assert mass == sum(2 * den // v for v in winner.values())
        assert factorial * n * n <= 4 * len(speeds) ** 2 * full
        rate += 1
    return rate


if __name__ == "__main__":
    endpoints()
    print("Endpoint comparisons passed")
    print("Scalar identities", scalars())
    print("Surplus laws", distribution())
    print("Subgrid comparisons", grids())
    print("Retained factorial moments", centers())
