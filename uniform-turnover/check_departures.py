"""Exact finite checks for departures.md and transfer.md."""

from fractions import Fraction as Q
from math import gcd, lcm


def pair(N, v, w, ratio, offset):
    """Compare center enumeration against the difference lattice."""
    h = Q(2, N * min(v, w)) * ratio
    u = h * offset
    period = lcm(N * v, N * w, u.denominator, h.denominator)
    av, aw = period // (N * v), period // (N * w)
    shift, base = int(period * u), int(period * h)
    sv, sw = period // v, period // w
    g = gcd(v, w)
    delta = period // lcm(v, w)

    # Departure on the first real interval, arrival on the second.
    left = max(-av, av - shift)
    right = av
    bottom = -aw - shift
    top = min(-aw, aw - shift)
    assert right - left == min(2 * av, shift)
    assert top - bottom == min(2 * aw, shift)

    def overlap(dx):
        return max(0, min(right, dx + top) - max(left, dx + bottom))

    direct = {}
    for j in range(v):
        start = (j * sv + left - top) // sw
        stop = (j * sv + right - bottom) // sw
        for k in range(start, stop + 1):
            dx = k * sw - j * sv
            if overlap(dx):
                direct[dx] = direct.get(dx, 0) + 1
    assert 0 not in direct

    lattice = {}
    for n in range((left - top) // delta, (right - bottom) // delta + 1):
        dx = n * delta
        if overlap(dx):
            lattice[dx] = g
            if ratio < Q(1, 16):
                a, b = min(v, w) // g, max(v, w) // g
                assert n > 0 and 3 * b >= N
                assert abs(n * N - a - b) <= 4 * ratio * b
                assert abs(dx - av - aw) <= 2 * base
                assert overlap(dx) <= min(2 * base, 2 * min(av, aw))
    assert direct == lattice
    return len(lattice), sum(direct.values())


def graph_exponents():
    objective_loss = 3 + 2 + Q(3, 2) * 3
    assert objective_loss <= 10
    fixed_loss = 10 * (2 + 10)
    assert fixed_loss < 121
    rectangle_loss = 3 * Q(5, 2) + Q(9, 10) * 121
    target, pruning = 120, 125
    assert rectangle_loss < target < pruning
    upper, box = 133, 135
    assert 2 + 5 + pruning < upper < box
    assert Q(121, 2) < 62
    assert 1 + 2 * box + max(3 - 1000, 62 - 500) < -target
    assert Q(4, 5) - 4 < -2
    for n in range(1001):
        assert n * (n - 1) >= 2 * (n - 1)


def main():
    tests = differences = pairs = 0
    for N in (4, 7, 12, 19, 37):
        for v in range(1, 19):
            for w in range(1, 19):
                for ratio in (Q(1, 64), Q(1, 32), Q(1, 10), Q(1, 2), Q(1), Q(5)):
                    for offset in (Q(1), Q(4, 3), Q(2)):
                        a, b = pair(N, v, w, ratio, offset)
                        tests += 1
                        differences += a
                        pairs += b
    graph_exponents()
    print("pairs of labels and displacements", tests)
    print("nonempty displacement classes", differences)
    print("contributing interval pairs", pairs)
    print("graph exponents and 1001 recurrence counts verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
