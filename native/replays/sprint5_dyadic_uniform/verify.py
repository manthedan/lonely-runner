"""Exact finite geometry for the two cell systems and their terminal replacements."""

from math import gcd
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok, *why):
    if not ok:
        raise ArithmeticError(why)


def cells(n, g, x):
    if 4 * x > 3 * n and (g == 1 or x % 2):
        return {x, 2 * x}
    return {g * x}


def inverse(n, H, q, h):
    check(n < q < 2 * n and gcd(q, h) == 1, n, q, h)
    a = pow(h, -1, q)
    direct = {v for v in range(1, H + 1) if n * min(a * v % q, -a * v % q) < q}
    check(direct == {v for v in range(1, H + 1) if v % q in (0, h, q - h)}, n, q, h)
    return direct


def verify():
    totals = [0] * 6
    for n in range(3, 66):
        H = 9 * n // 4
        for g in (1, 2):
            covered = set()
            for x in range(1, n + 1):
                cls = cells(n, g, x)
                check(not covered & cls and max(cls) <= H, n, g, x)
                covered |= cls
            for x in range(1, n):
                if 4 * x > 3 * n:
                    if g == 1:
                        check(set(range(x, H + 1, x)) == cells(n, 1, x))
                        for q in range(n + x + 1, 2 * n):
                            if q % 2 and gcd(x, q) == 1:
                                check(covered & inverse(n, H, q, x) == {x}, n, x, q, g)
                                totals[4] += 1
                    else:
                        for h in range(n // 4 + 1, (n + 1) // 2):
                            if h % 2 and gcd(x, h) == 1:
                                check(
                                    covered & inverse(n, H, 2 * x, h) == {2 * x},
                                    n,
                                    x,
                                    h,
                                    g,
                                )
                                totals[5] += 1
                    continue
                index = 2 * (g - 1) + int(8 * x > 3 * n)
                a, b = [
                    (11 * n, 12 * n),
                    (14 * n, 15 * n),
                    (14 * n, 15 * n),
                    (8 * (n + x), 9 * n + 8 * x),
                ][index]
                check(b - a == n, n, g, x)
                counts = {}
                for q in range(a // 8 + 1, (b + 7) // 8):
                    if (q + x * int(index == 0)) % 2 == 0 or gcd(x, q) != 1:
                        continue
                    check(n < q < 2 * n and q > g * x, n, g, x, q)
                    terms = inverse(n, H, q, g * x)
                    check(covered & terms == {g * x}, n, g, x, q)
                    for v in terms - {g * x}:
                        counts[v] = counts.get(v, 0) + 1
                    totals[index] += 1
                check(max(counts.values(), default=0) <= 4, n, g, x)
    check(min(totals) > 0, totals)
    print("n=3..65 four low and two terminal trial counts", *totals)
    for n in [22, 74]:
        ids = [
            k for k in range(1, 2 * n) if k % 2 and 16 * oracle.euler_phi(k) > 15 * k
        ]
        check(all(gcd(k, 3) == 1 for k in ids), n)
        print("near-unit control n", n, "odd labels below 2n with loss <1/16", len(ids))
    # A finite tail bound in the same normalization as the proof.
    for n in (120, 240):
        for p in (5, 11, 23):
            loss = sum((F(2 * n // d, d) for d in range(p + 1, 2 * n + 1)), F(0))
            check(loss <= F(2 * n, p), n, p)
    print("reciprocal-loss tail controls passed")


if __name__ == "__main__":
    verify()
