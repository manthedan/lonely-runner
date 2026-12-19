"""Finite arithmetic diagnostics for translated progression subcovers."""

from fractions import Fraction
from itertools import pairwise
from math import factorial, gcd


def normalized_step():
    n = 0
    for g in range(1, 41):
        for h in range(-40, 41):
            for d in range(1, 33):
                labels = [
                    (g * j + h) // d for j in range(1, 81) if (g * j + h) % d == 0
                ]
                assert all(y - x == g // gcd(g, d) for x, y in pairwise(labels))
                assert bool(labels) == (h % gcd(g, d) == 0)
                n += 1
    return n


def clear():
    n = 0
    for C in range(1, 10):
        for g in range(1, 81):
            step = g // gcd(g, factorial(C))
            for d in range(1, C + 1):
                for j in range(1, 10 * C + 1):
                    if g * j % d == 0:
                        v = g * j // d
                        assert v % step == 0 and v // step <= C * factorial(C) * 10
                        n += 1
    return n


def pairs():
    n = 0
    N = 13
    for code in range(1, 256):
        labels = [v for v in range(1, 9) if (code >> (v - 1)) & 1]
        winners = {}
        for v in labels:
            for a in range(v):
                winners.setdefault(Fraction(a, v), v)
        for k in range(61):
            t = Fraction(k, 61)
            left = set()
            right = set()
            for center, v in winners.items():
                x = (t - center + Fraction(1, 2)) % 1 - Fraction(1, 2)
                if -2 <= N * v * x <= v % 3:
                    left.add(center)
                if -v % 2 - 2 <= N * v * x <= 1:
                    right.add(center)
            count = sum(a != b for a in left for b in right)
            assert count == len(left) * len(right) - len(left & right)
            n += 1
    return n


if __name__ == "__main__":
    print("normalized_step", normalized_step())
    print("clear", clear())
    print("pairs", pairs())
