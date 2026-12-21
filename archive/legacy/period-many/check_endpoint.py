"""Small exact tests of individual denominator losses and the half endpoint."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, gcd, lcm, prod


def thresholds():
    # N=10, b=3/5, epsilon=1/5.
    trials = 0
    for n in (7, 8, 9, 10):
        for V in combinations(range(1, 11), n):
            Q0 = lcm(*(g for g in range(1, 11) if sum(v % g != 0 for v in V) <= 6))
            for s in range(1, 73):
                target = gcd(Q0, s)
                U = sorted(V, key=lambda v: gcd(s, v), reverse=True)[: n - 4]
                assert (s // target) ** 2 <= prod(s // gcd(v, s) for v in U)
                trials += 1
    return trials


def radii():
    trials = 0
    for N, J, v, k in product(range(5, 24), range(2, 11), range(1, 21), range(85)):
        a = max(Q(0), 1 - Q(k * v, 84))
        if not a:
            continue
        b = Q(ceil(J * a), J)
        Nb = N // b
        assert N <= Nb <= J * N
        assert 0 <= Q(N, Nb) - a <= Q(1, J) + Q(1, N)
        trials += 1
    return trials


def endpoint():
    grid = [Q(i, 5) for i in range(6)]
    epochs = 0
    for beta, h, k, x, y in product(grid, repeat=5):
        d = 2 - beta - h - k - x - y
        if d < 0 or beta + h + k > 1 or x + h > 1 or y + k > 1:
            continue
        if x + h == 1 and y + k + beta < 1:
            continue
        Di = (1 - beta) * (1 - x) - h
        Dj = (1 - beta) * (1 - y) - k
        assert Di + Dj == beta * (1 - beta - h - k) + (1 - beta) * d >= 0
        for e in (Q(0), Q(1, 8), Q(1, 5)):
            if not e and not d or e > x:
                continue
            b = 1 - x + e
            assert b - h > 0
            if beta == 1:
                assert h == k == Di == Dj == 0
            elif Dj > 0 and beta * b > b - h:
                rhs = (1 - x - h) * (beta * b / (b - h) - 1)
                assert rhs <= h - (1 - beta) * b == -Di - (1 - beta) * e < Dj
            elif Di == Dj == 0:
                assert d == 0 and e > 0
                assert b - h == beta * b + (1 - beta) * e > beta * b
            epochs += 1
    return epochs


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("individual denominator bounds", thresholds())
    print("narrowed radius comparisons", radii())
    print("half endpoint inequalities", endpoint())
