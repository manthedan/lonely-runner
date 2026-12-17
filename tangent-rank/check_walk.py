"""Exact finite comparisons for the consecutive-minimum correction."""

from fractions import Fraction as F
from itertools import pairwise, product
from math import factorial, prod


def levels(counts):
    walk = [0]
    for x in counts:
        walk.append(walk[-1] + 1 - x)
    return walk


def check(a, y, max_steps):
    b = 1 / (2 * a)

    def weight(walk):
        return a ** (-min(walk)) * b ** (walk[-1] - min(walk))

    A, B, Q = [], [], []
    tests = 0
    for n in range(max_steps + 1):
        A.append(0)
        B.append(0)
        Q.append(0)
        total = 0
        for counts in product(range(5), repeat=n):
            # Drop the common exp(-n) throughout. We test the insertion
            # side of the identity for this finite box of starting walks.
            prob = F(1, prod(factorial(c) for c in counts))
            walk = levels(counts)
            if max(walk) == 0:
                A[n] += prob * a ** (-walk[-1])
            if min(walk) == 0:
                B[n] += prob * b ** walk[-1]
            if n and walk[-1] == 0 and all(t > 0 for t in walk[1:-1]):
                Q[n] += prob
            hits = [i for i, h in enumerate(walk) if h == min(walk)]
            direct = weight(walk) * (1 + y) / 2 ** hits[0]
            for i in range(1, n + 1):
                shifted = walk[:i] + [h - 1 for h in walk[i:]]
                j = shifted.index(min(shifted))
                if i <= j:
                    direct += weight(shifted) * b / 2 ** (j - i)
            pairs = pairwise(hits)
            by_visits = sum(1 + y / 2**j for j in hits)
            by_visits -= sum((1 + y / 2**i) / 2 ** (j - i) for i, j in pairs)
            assert direct == weight(walk) * by_visits
            total += direct * prob
            tests += 1

        def W(m, A=A, B=B):
            return sum(A[i] * B[m - i] * (1 + y / 2**i) for i in range(m + 1))

        correction = sum(Q[d] * W(n - d) / 2**d for d in range(1, n + 1))
        assert total == W(n) - correction
    assert Q[1:4] == [1, F(1, 2), F(2, 3)]
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    total = check(F(3, 4), F(7, 5), 5) + check(F(7, 10), F(1, 11), 5)
    print("Consecutive minimum identities", total)
