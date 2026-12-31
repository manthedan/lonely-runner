"""Finite checks of the extra copies forced by the small even pairs."""

from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok, *why):
    if not ok:
        raise ArithmeticError(why)


def finite():
    check(
        oracle.verify_f_kill_mass()
        and oracle.verify_239_240_exact()
        and oracle.verify_g2_barrier_exact()
    )
    lines = extra = 0
    for n in range(16, 60):
        H = 9 * n // 4
        for q in range((15 * n) // 8 + 1, 2 * n):
            if q % 2 == 0:
                continue
            V0 = set(range(1, H + 1)) - {q}
            tests = [set(range(1, n + 1)), {2 * v for v in range(1, n + 1)}, V0]
            tests.extend(
                {v for v in V0 if (v * v + a * v + 1) % 13 < 7} for a in range(1, 6)
            )
            for V in tests:
                missed = sum(
                    not any(n * min(a * v % q, -a * v % q) < q for v in V)
                    for a in range(q)
                    if gcd(a, q) == 1
                )
                cop = sum(gcd(v, q) == 1 for v in V)
                good = [
                    h
                    for h in range(2, n, 2)
                    if n < 32 * h < 2 * n
                    and gcd(h, q) == 1
                    and q - h in V
                    and q - 2 * h in V
                    and (h in V or 2 * h in V)
                ]
                check(cop >= oracle.euler_phi(q) // 2 - missed + len(good), n, q)
                extra += len(good)
                lines += 1
    check(lines > 0 and extra > 0)
    print(
        "n=16..59 eight lists per eligible order", lines, "extra unit-list hits", extra
    )
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
        for q in range(p):
            count = (
                sum(
                    gcd(h, p) == 1 and (q - h) % p != 0 and (q - 2 * h) % p != 0
                    for h in range(p)
                )
                if q == 0
                else sum((q - h) % p != 0 and (q - 2 * h) % p != 0 for h in range(p))
            )
            check(count == p - (2 if q else 1), q, p, count)
    print("two forbidden residue counts verified through 31")


if __name__ == "__main__":
    finite()
