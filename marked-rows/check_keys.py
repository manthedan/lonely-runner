"""Residue matching and the exponent test, using only integer arithmetic."""

from collections import defaultdict
from itertools import combinations, product
from math import gcd


def check():
    buckets = defaultdict(list)
    for x, T, y, U, W in product(
        range(9, 19), range(1, 6), range(5, 27), range(1, 7), range(1, 6)
    ):
        if x == y:
            continue
        Q = x * T
        d = gcd(W, Q)
        k = U * y * pow(W // d, -1, Q // d) % (Q // d)
        buckets[x, T, d, k].append((y, U, W))
    total = marks = positive = zero = 0
    for (x, T, d, k), v in buckets.items():
        for (y, U, W), (z, R, S) in combinations(v, 2):
            a, rem = divmod(U * S * y - R * W * z, x)
            assert not rem and not a % T
            if y == z or not a:
                continue
            total += 1
            for p in (2, 3, 5, 7, 11):
                if U * W * R * S * x * T % p == 0:
                    continue
                same = (U * y * pow(W, -1, p) - R * z * pow(S, -1, p)) % p == 0
                assert same == (a % (p * T) == 0)
                if same:
                    common = gcd(a, U * S, R * W)
                    positive += 1
                    marks += T > 1 and common > 1
                    assert (
                        common % p and (a // common) % (p * (T // gcd(T, common))) == 0
                    )
                else:
                    zero += 1
    assert marks and zero
    print(
        "keys, matches, repairs, prime yes, prime no",
        len(buckets),
        total,
        marks,
        positive,
        zero,
    )


def exponents():
    # Units of 1/40 for h, A, t, w and mark size
    n = 40
    a1 = b1 = 0
    for A in range(31, n + 1):
        for h in range(A, n + 1):
            for t in range(2 * (h - A) + 1, h + 1):
                for s in range(2 * h - t + 1):
                    beta = 2 * h - t - s
                    if beta > n:
                        assert 3 * n + max(2 * beta - (2 * A + n), 0) < 2 * n + beta
                        a1 += 1
                for w in range(h - t + 1, n + 1):
                    ell = w - h + t
                    for tau in range(h - A + 1):
                        if tau + min(A, ell) + A <= t:
                            assert w <= max(h - t, h - A - tau)
                            b1 += 1
    print("spacing, row tests", a1, b1)
    assert a1 * b1 > 0


if __name__ == "__main__":
    check()
    exponents()
