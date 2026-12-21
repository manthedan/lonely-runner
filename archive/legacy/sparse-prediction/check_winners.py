"""Winning mass and inheritance of forecast windows in transfer.md."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations


def verify():
    N = 10
    B = F(41, 7)
    delta = F(1, 17)
    thresholds = (F(1, 2), F(1, 4), F(3, 10))
    lists = shared = tests = 0
    for length in range(1, N + 1):
        for V in combinations(range(1, N + 1), length):
            lists += 1
            centers = {}
            for v in V:
                for j in range(v):
                    u = F(j, v)
                    centers.setdefault(u, []).append(v)
            counts = Counter(min(labels) for labels in centers.values())
            omega = {v: F(counts[v], v) for v in V}
            total = sum(F(2, N) * omega[v] for v in V)
            assert total == sum(F(2, N * min(labels)) for labels in centers.values())
            for alpha in thresholds:
                cost = sum(F(2, N) * omega[v] for v in V if omega[v] < alpha)
                assert cost <= 2 * alpha
                tests += 1
            for labels in centers.values():
                w = min(labels)
                for v in labels:
                    if v == w:
                        continue
                    shared += 1
                    for s in (-B / v, F(), B / v):
                        q = s - delta * B / (2 * v)
                        assert abs(s) <= B / v <= B / w
                        assert 0 < s - q < delta * B / v <= delta * B / w
    print(
        f"{lists} lists, {shared} shared entries, {tests} small winning-fraction bounds"
    )


if __name__ == "__main__":
    verify()
