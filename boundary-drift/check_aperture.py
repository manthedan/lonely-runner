"""Rational checks for angular prices. Run python3 -IB check_aperture.py."""

from fractions import Fraction as F
from math import isqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

A = 60_000
S = 1_000
W = 1_000_000
D = 20
R = 36
T = 8


def knots(h):
    ans = set(range(A // 2, A + 1, A // 60))
    for d in range(1, 10):
        for k in range(1, d + 1):
            v = d * (S - h)
            j = (A * v + v + k * h - 1) // (v + k * h)
            if j > A // 2:
                ans.add(j)
    return sorted(ans)


def sweep(d, h, J, weights):
    # All terms of the continuous polygonal function
    # W X (K(X) - 2s) = P X / A + Q / S on the current interval.
    radius = (2 if d == 1 else 1) * R * d
    events = []
    for j, prev, cur in zip(J, [0] + weights, weights + [0]):
        change = prev - cur
        if not change:
            continue
        for m in range(d * S, radius * S + 1, d * S):
            for v, delta in ((m - h, change), (m + h, -change)):
                if A * v <= radius * S * j:
                    events.append((A * A * v // j, v, j, delta))
    # Distinct v/j are separated by at least 1/A^2.
    events.sort()
    P = -2 * h * W * (A // S)
    Q = 0
    for _, v, j, delta in events:
        assert P * v + Q * j <= 0, (d, h, v, j)
        P += j * delta
        Q -= v * delta
    assert P * radius * S + Q * A <= 0
    return len(events)


def certify(lo, hi, parity, weights):
    assert 300 <= lo < hi <= 848 and parity in (0, 1)
    J = knots(hi)
    assert len(weights) == len(J) - 1 and min(weights) >= 0
    assert sum(max(0, y - x) for x, y in zip([0] + weights, weights)) <= W * T
    t = F(hi, S)
    kink = 1 - t
    objective = F(0)
    for i, j, w in zip(J, J[1:], weights):
        a, b = F(i, A), F(j, A)
        assert not a < kink < b
        # The maximum on this cell lies at an endpoint.
        for x in (a, b):
            L = min(1, (1 / x - 1) * (1 / t - 1))
            assert x * w * (L + F(1, D)) <= W * (1 - (t / D) ** 2)
        mid = (a + b) / 2
        objective += w * (b - a) * min(1, (1 / mid - 1) * (1 / t - 1))
    tests = 0
    for d in range(1, D):
        z = []
        for i, w in zip(J, weights):
            h = min(d, (d * (S - hi) * (A - i) + hi * i - 1) // (hi * i))
            if parity and d % 2 == 0:
                h = (h + 1) // 2
            z.append(h * w)
        area = F(sum((j - i) * w for i, j, w in zip(J, J[1:], z)), A * W)
        if d == 1:
            if 2 * t <= 1:
                assert area <= 2 * t
                continue
            assert area + (2 * t - 1) * T / (4 * t * R) <= 1
        else:
            assert area / d + F(T, R) <= 1
        tests += sweep(d, hi, J, z)
    return objective * lo / (2 * hi * W), tests


def check():
    bound = {}
    current = 500
    data = Path(__file__).with_name("boundary_prices.txt").read_text().splitlines()
    tests = 0
    for line in data:
        lo, hi, r, *weights = map(int, line.split())
        c, n = certify(lo, hi, r, weights)
        tests += n
        if hi <= 500:
            assert lo % 5 == 0 and hi == lo + 5 and (lo, r) not in bound
            bound[lo, r] = c
        else:
            assert lo == current and r == 0
            assert F(11, 20) - (1 - F(500, lo)) <= F(14, 5) * c
            current = hi
    assert len(bound) == 80 and current == 848 and 1 - F(500, 848) >= F(41, 100)
    print(f"{len(data)} angular profiles and {tests} linear events passed")
    return bound


def primes(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


def ceiling(x):
    return -((-x.numerator) // x.denominator)


def log_bounds(x):
    u = (x - 1) / (x + 1)
    assert 0 <= u < 1
    a = 2 * sum(u ** (2 * j + 1) / (2 * j + 1) for j in range(12))
    b = a + 2 * u**25 / (25 * (1 - u * u))
    return a, b


def low_cost(s):
    # Lower bound on the dyadic constant for 0 < actual position <= s.
    d = 1 - s
    return (log_bounds(2 * d)[0] + d / s * (1 / d - 1 - log_bounds(1 / d)[1])) / (
        3 * log_bounds(F(2))[1]
    )


def probability_price(bounds):
    K = 8192
    P = 2000
    Z = 10**30
    a = [0] * (K + 1)
    a[K] = Z
    for p in primes(P)[1:]:
        b = [0] * (K + 1)
        for k, y in enumerate(a):
            if y:
                b[k] += (y * (p - 1) + p - 1) // p
                b[k * (p - 1) // p] += (y + p - 1) // p
        a = b
    assert a[0] == 0
    costs = {}
    for r in [2, 600]:
        total = [0]
        num = Z * K**r
        for k, mass in enumerate(a[1:], 1):
            denom = k**r
            total.append(total[-1] + mass * ((num + denom - 1) // denom))
        costs[r] = total

    def prob(c):
        y = F(1, 20) / F(int(c * 10**6), 10**6)
        t = min(K, int(K * y))
        ans = F(P - 2, P - 4) * y**2 * costs[2][t] + F(P - 600, P - 1200) * y**600 * (
            costs[600][-1] - costs[600][t]
        )
        return F(ceiling(ans / Z), Z)

    def bound(c0, c1):
        return (prob(c0 / 2) + prob(c1 / 2)) / 4 + prob(c1) / 2

    total = F(0)
    for h in range(5, 301, 5):
        c = low_cost(F(h, 1000))
        total += bound(c, c)
    for l in range(300, 500, 5):
        c = low_cost(F(l + 5, 1000))
        total += bound(max(c, bounds[l, 0]), max(c, bounds[l, 1]))
    print(f"Low-half coefficient at most {ceiling(total * 10**9 / 200)} per billion")
    assert total / 200 < F(61, 10**5)


if __name__ == "__main__":
    probability_price(check())
