"""Exact arithmetic for the joint-overlap scalar certificate."""

from fractions import Fraction as Q

cap = Q(17, 18)
edges = [Q(".6"), Q(".76"), Q(".82"), Q(".88"), cap]
rows = (
    "14.52 -14.52 5.082 -.726 13.615 -3.404",
    "8.5489 -8.5584 2.8368 -.37492 8.7389 -2.0589",
    "5.481 -5.6337 1.63846 -.17363 6.2612 -1.2809",
    "2.5337 -3.0187 .64925 -.04389 3.9258 -.55934",
)


def moments(s, c):
    d = max(1 - cap, c - 1)
    return s * s + (1 - s - 2 * d / 3) ** 2 / (2 * d)


def certify(row, left, right):
    a, b, C, D, H, J = map(Q, row.split())

    def R(n):
        return a + b * n + C * n * (n - 1) + D * n * (n - 1) * (n - 2)

    def L(n):
        return -a + H * n + J * n * (n - 1)

    assert a > 0 and D < 0 and J < 0
    for n in range(1, 10):
        assert 4 * n * R(n) + max(0, L(n)) ** 2 <= 0, n
    assert R(10) < R(9) < 0 and R(11) + R(9) < 2 * R(10)
    assert L(10) < L(9) < 0
    sample = []
    for s in (left, right):
        for u, v in ((Q(0), 2 - cap), (2 - cap, Q("1.1"))):
            slope = (moments(s, v) - moments(s, u)) / (v - u)
            for c, weight in ((u, v - u), (v, u - v)):
                m = moments(s, c)
                value = a + b * c + C * c**2 + D * c**3
                value += (-a + H * c + J * c**2) * s - c * m
                derivative = b + 2 * C * c + 3 * D * c**2
                derivative += (H + 2 * J * c) * s - m - c * slope
                sample.extend([value, value + weight * derivative / 3])
    assert min(sample) > 0
    return min(sample)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for i, row in enumerate(rows):
        print(edges[i], edges[i + 1], certify(row, edges[i], edges[i + 1]))
