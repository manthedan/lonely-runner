"""Exact endpoint arithmetic and finite blocker trials at height 3n."""

from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import CANONICAL_SETS, dist_to_int, verify_f_kill_mass


def check(ok, *why):
    if not ok:
        raise ValueError(why)


def actual(n, q, a):
    check(n < q < 2 * n and gcd(q, a) == 1)
    out = {v for v in range(1, 3 * n + 1) if n * min(v * a % q, -v * a % q) < q}
    if n <= 10:
        check(
            out == {v for v in range(1, 3 * n + 1) if dist_to_int(F(v * a, q)) * n <= 1}
        )
    return out


def test_rows():
    stats = [0] * 5
    for n in range(3, 58):
        for q in range(n + 1, 2 * n):
            if q % 2 == 0:
                for a in range(1, q):
                    if gcd(q, a) != 1:
                        continue
                    row = actual(n, q, a)
                    check(
                        {v for v in row if v % 2 == 0}
                        == {v for v in (q, 2 * q) if v <= 3 * n}
                    )
                    stats[0] += 1
                continue
            if 2 * q <= 3 * n:
                continue
            for x in range(2, 3 * n // 2 + 1, 2):
                if gcd(x, q) != 1:
                    continue
                row = actual(n, q, pow(x, -1, q))
                if x <= n and 2 * q > 3 * n + x:
                    check(row <= {x, q, q - x, q + x})
                    stats[1] += 1
                if 4 * q > 7 * n and (x % 4 == 0 or q % 4 == (x // 2) % 4):
                    check(row <= {x, q, q - x, q + x, 2 * q - x} and 2 * q - x > 2 * n)
                    if x % 4:
                        check((2 * q - x) % 8 == 0)
                        stats[2] += 1
                    else:
                        check((2 * q - x) % 4 == 2)
                        stats[3] += 1
                if q > n + x // 2:
                    check({v for v in row if v % 2 == 0 and v <= 2 * n} == {x})
                    stats[4] += 1
    print("trials even-orders low class2 class0 exact", *stats)


def price():
    d = F(1, 2**20)
    a = F(1, 2**40)
    check(d + 18 * (12 * a / d) ** 2 + 18 * (4 * a) ** 2 < 2 * d)
    check(18 * 32**2 * (2 * d) < 1)
    check(18 * (32**2 + 80**2) * (2 * d) < 1)
    print("quadratic coefficients", 18 * 32**2, 18 * 80**2)


def controls():
    check(verify_f_kill_mass())

    def trial(tag, n, V):
        count = sum(
            not set(V).intersection(actual(n, q, a))
            for q in range(n + 1, 2 * n)
            if not q % 2 or 2 * q > 3 * n
            for a in range(q)
            if gcd(q, a) == 1
        )
        print(tag, n, len(V), max(V) <= 3 * n, sum(v % 2 for v in V), count)
        return count

    print("control n size height-ok odd-count misses")
    for name, (V, n) in CANONICAL_SETS.items():
        trial(name, n, V)
    trial("n22", 22, [1, 4, 5, 6, 7, 16, 25, 29, *range(34, 48)])
    trial("3m", 12, [1, 2, 3, *range(17, 25)])
    trial("sprint4", 74, list((set(range(1, 74)) - {70, 72}) | {140, 144}))
    check(trial("minus-last", 20, range(2, 40, 2)) == 0)
    # Direct no-other-even clipping is impossible at this order.
    n = 40
    x = 52
    q = 79
    row = actual(n, q, pow(x, -1, q))
    check(2 * q - x in row)
    print("extra even blocker at height 3n", n, x, q, 2 * q - x)


if __name__ == "__main__":
    controls()
    test_rows()
    price()
