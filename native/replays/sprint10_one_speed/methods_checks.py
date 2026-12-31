"""Run python3 -OB /path/to/methods_check.py from the Lonely Runner checkout."""
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import euler_phi, exact_K_at_M, exact_p_N


def require(condition):
    if not condition:
        raise ArithmeticError("failed exact test")


def check_windows(k):
    n = 24 * k
    missing = {x for x in range(6 * k, 12 * k) if x % 3}
    speeds = (set(range(1, 12 * k + 1)) - missing) | {2 * x for x in missing}
    speeds.update(range(30 * k + 3, 60 * k, 3))
    speeds.update(range(60 * k + 1, 72 * k, 6))
    require(len(speeds) == n - 1 and gcd(*speeds) == 1 and max(speeds) < 3 * n)
    require(max(sum(i * g in speeds for i in range(1, n // 2 + 1))
               for g in range(1, 10)) == 8 * k)
    require(all(q-x in speeds or q in speeds or q+x in speeds
               for x in missing for q in range((3 * n + x) // 2 + 1, 2 * n)))
    for q in range(20 * k + 1, 24 * k):
        if gcd(q, 6) == 1:
            require(all(u * q not in speeds for u in (1, 2, 3)))
            if k <= 6:
                require(exact_K_at_M(speeds, n, q) == euler_phi(q))


def check_lines(n, m, A, B):
    grid = [i * B for i in range(1, m + 1)]
    target = Fraction(n, 2) * (exact_p_N(grid, n) - exact_p_N(grid + [A], n))
    hits = Fraction(0)
    for q in range(1, m + 1):
        for v in range(m + 1 - q, min(m + 1, n - q)):
            if gcd(q, v) != 1:
                continue
            # If an interval contributes, nx > A-Bv and ny > A-Bq.
            for x in range((A - B*v) // n, (A + v * (B*q // n + 1)) // q + 1):
                if (A - x*q) % v:
                    continue
                y = (A - x*q) // v
                length = max(0, min(B, Fraction(x*n - A, v)) -
                             max(-B, Fraction(A - y*n, q)))
                hits += Fraction(length, 2 * B * A)
    require(target == hits)


if True:
    for k in range(1, 81):
        check_windows(k)
    print("The four-window obstruction passed for k=1..80, direct counts for k=1..6.")
    count = 0
    for n in (7, 9, 12, 16, 23):
        for m in sorted({1, n // 3, n // 2, 3 * n // 4, n - 2}):
            for A, B in [(1, 1), (15, 1), (1, 15), (13, 9), (2, 7), (7, 2),
                         (8, 3), (11, 10), (60, 7), (35, 4), (n*n, 1), (n*n+1, n)]:
                if gcd(A, B) == 1:
                    check_lines(n, m, A, B)
                    count += 1
    print(f"The Farey line identity passed in {count} cases.")
