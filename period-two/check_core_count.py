"""Exact arithmetic for the case with unrestrictedly many noncore directions."""

from fractions import Fraction as Q

cap = Q(13, 14)
edges = [Q(".58"), Q(".71"), Q(".755"), Q(".82"), Q(".88"), cap]
rows = (
    "16.85684 -16.85734 6.95682 -1.3713 13.70379 -4.0598",
    "7.5949 -7.5954 2.70202 -.40165 6.57161 -1.79401",
    "5.32124 -5.36739 1.88526 -.26987 4.74857 -1.30654",
    "2.95226 -3.17334 1.03595 -.13012 2.89158 -.76588",
    "1 -1.50485 .43002 -.04062 1.42035 -.34860",
)


def moments(s, c):
    d = max(1 - cap, c - 1)
    return s * s + (1 - s - 2 * d / 3) ** 2 / (2 * d)


def certify(row, left, right):
    a, b, C, D, H, J = map(Q, row.split())

    def R(n):
        return a + b * n + C * n * (n - 1) + D * n * (n - 1) * (n - 2)

    def L(n):
        return 1 - a + H * n + J * n * (n - 1)

    assert a >= 1 and D < 0 and J < 0
    for n in range(1, 10):
        assert 4 * R(n) + max(0, L(n)) ** 2 <= 0, n
    assert R(10) < R(9) < 0 and R(11) + R(9) < 2 * R(10)
    assert L(10) < L(9) < 0
    sample = []
    for s in (left, right):
        for u, v in ((Q(0), 2 - cap), (2 - cap, Q("1.125"))):
            slope = (moments(s, v) - moments(s, u)) / (v - u)
            for c, weight in ((u, v - u), (v, u - v)):
                m = moments(s, c)
                value = a + b * c + C * c**2 + D * c**3
                value += (1 - a + H * c + J * c**2) * s - m
                derivative = b + 2 * C * c + 3 * D * c**2
                derivative += (H + 2 * J * c) * s - slope
                sample.extend([value, value + weight * derivative / 3])
    assert min(sample) > 0
    return min(sample)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for i, row in enumerate(rows):
        print(edges[i], edges[i + 1], certify(row, edges[i], edges[i + 1]))
