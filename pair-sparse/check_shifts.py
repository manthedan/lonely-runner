"""Exact finite tests of the prime-digit and numerator comparisons."""

from itertools import product
from math import gcd

if not __debug__:
    raise SystemExit("Assertions required")


def valuation(v, p):
    h = 0
    while v % p == 0:
        v //= p
        h += 1
    return h


def winner(v, n, speeds):
    return not any(w < v and (w * n) % v == 0 for w in speeds)


def shifts():
    low = high = low_loss = high_loss = 0
    for speeds in (
        tuple(range(1, 37)),
        tuple(range(3, 91, 3)),
        tuple(range(11, 57)),
        (1, 5, 9, 10, 18, 20, 36, 40, 54, 60, 64, 90, 100, 128, 243, 256),
    ):
        for p, m in ((2, 1), (3, 2), (5, 2), (7, 3), (13, 4)):
            for v in speeds:
                h = valuation(v, p)
                u = v // p**h
                for n1 in range(p * v):
                    s = -n1 * pow(m * u, -1, p) % p
                    n, rem = divmod(n1 + s * m * u, p)
                    assert rem == 0
                    if s != 0:
                        assert n1 % p != 0
                        a, b = winner(v, n, speeds), winner(v, n1, speeds)
                        assert a <= b
                        if a != b:
                            assert n % p == 0 and h > 0
                            low_loss += 1
                        low += 1
                for e in range(1, h + 1):
                    for n in range(v):
                        if not winner(v, n, speeds):
                            continue
                        for s in range(p):
                            n1 = n + s * m * (v // p**e)
                            if not winner(v, n1, speeds):
                                assert n1 % p == 0
                                high_loss += 1
                            high += 1
    assert low_loss and high_loss
    print(low, "nonzero digits,", low_loss, "changed masks")
    print(high, "high-valuation shifts,", high_loss, "changed masks")


def lifts():
    comparisons = unique = 0
    for p, m in ((2, 1), (3, 2), (5, 2), (7, 3), (13, 4)):
        for u, v in product(range(-7, 8), repeat=2):
            if u * v == 0 or gcd(u, v) % p == 0:
                continue
            for n1, n2 in product(range(p), repeat=2):
                d = (u * n2 - v * n1) // gcd(u, v)
                num = sum(
                    (n1 - s * m * u) % p == (n2 - s * m * v) % p == 0 for s in range(p)
                )
                assert num == int(d % p == 0)
                unique += num
                for e in (0, 1, 2):
                    a, b = p**e * u, p**e * v
                    lifted = sum(
                        (n1 - s * m * a) % p == (n2 - s * m * b) % p == 0
                        for s in range(p)
                    )
                    predicted = num if e == 0 else p * int(n1 == n2 == 0)
                    assert lifted == predicted
                    comparisons += 1
    print(comparisons, "two-center lifts,", unique, "compatible residue pairs")


if __name__ == "__main__":
    shifts()
    lifts()
