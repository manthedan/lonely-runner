"""Exponent checks for combining bands. Exponents are scaled integers."""

from itertools import product


def mixed():
    count = 0
    # a, b are log heights of the noncentral and central factors.
    # x, y are log multiplier denominators Q,Q'. z is log U.
    for a, b in product(range(-8, 13), repeat=2):
        for x, y in product(range(13), repeat=2):
            lam = y + a - x - b
            for z in range(34):
                # Compare all coefficients in the minimum before summing masses.
                f = min(0, lam - z) - y
                assert f + z - a <= -b - x
                assert f <= 0
                assert 4 * f + 2 * z - 3 * a <= -3 * b
                count += 1
    print(f"{count} mixed square comparisons")


def double():
    count = 0
    for K in range(-2, 13):
        for J in range(-2, K + 1):
            for q, u, v in product(range(13), repeat=3):
                # Largest log height is 12. The two central heights K,J
                # may include the largest, in which case K=12 is automatic.
                if q < 12 - K:
                    continue
                t = min(u + 12 - K, v + 12 - J)
                loss = q + u + v - t
                assert loss >= max(v, K + q + v - 12)
                assert q <= 12 - K + loss
                assert t <= 12 - J + loss
                count += 1
    print(f"{count} two-central comparisons")


def mesh():
    count = 0
    for k in range(-4, 13):
        for j in range(-4, k + 1):
            for q, u, v in product(range(13), repeat=3):
                t = min(q, u + 12 - k, v + 12 - j)
                loss = q + u + v - t
                assert loss >= max(0, u, v, q + k - 12)
                count += 1
    print(f"{count} continuous tail comparisons")


if __name__ == "__main__":
    mixed()
    double()
    mesh()
