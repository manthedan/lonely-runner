"""Exact finite checks for the half-prefix package: the two possible steps and the row form of a hit."""

import sys
from pathlib import Path
from fractions import Fraction
from math import gcd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok, data):
    if not ok:
        raise ValueError(data)


def two_steps(n):
    """With G=2: both [1,n-1] (step G/2) and 2[1,n-1] (step G) contain the half prefix up to one index."""
    half = {2 * m for m in range(1, n // 2 + 1)}
    small, big = set(range(1, n)), {2 * m for m in range(1, n)}
    check(len(half - small) == (1 if n % 2 == 0 else 0), ("small", n))
    check(not half - big, ("big", n))
    check(len(big - small) >= (n - 1) // 2 and len(small - big) >= (n - 1) // 2, ("far apart", n))
    for V in (small, big):
        check(oracle.exact_p_N(sorted(V), n) == 0, ("length", n))
        check(oracle.exact_L(sorted(V))[0] == Fraction(1, n), ("L", n))


def row_identity(n, G, q, zs, top):
    """Rows par. 2: strict hit of v=Gu/b at t=(A+z/n)/(Gq), A a unit mod q, h = -1/A mod q, l=(hA+1)/q
    <=>  u = r h + m q with integers r, m, b | r l + m A and |z u/n - r| < b q/n."""
    count = 0
    for A in range(1, G * q):
        if gcd(A, q) != 1:
            continue
        h = (-pow(A, -1, q)) % q
        if q == 1:
            h = 0
        check((h * A + 1) % q == 0, ("inverse", q, A))
        l = (h * A + 1) // q
        for z in zs:
            t = (A + z * Fraction(1, n)) * Fraction(1, G * q)
            for v in range(1, top + 1):
                g = gcd(v, G)
                u, b = v // g, G // g
                direct = oracle.dist_to_int(v * t) < Fraction(1, n)
                real = z * u * Fraction(1, n)
                found = False
                lo = -((-(real - Fraction(b * q, n))) // 1)        # ceiling
                r = int(lo)
                while r - real < Fraction(b * q, n):
                    if abs(real - r) < Fraction(b * q, n) and (u - r * h) % q == 0:
                        m = (u - r * h) // q
                        if (r * l + m * A) % b == 0:
                            found = True
                    r += 1
                check(direct == found, ("row", n, G, q, A, z, v))
                count += 1
    return count


def main():
    for n in range(5, 31):
        two_steps(n)
    print("n=5..30, G=2: [1,n-1] and 2[1,n-1] both contain 2[1,floor(n/2)] up to one index, differ in")
    print("  at least (n-1)/2 speeds each way, have strict length 0 and L=1/n")
    total = 0
    zs = [Fraction(1, 2), Fraction(3, 4), Fraction(1), Fraction(11, 10), Fraction(3, 2)]
    for n, G in ((10, 1), (10, 2), (12, 2), (12, 4), (12, 6), (14, 3)):
        for q in range(3, n):
            total += row_identity(n, G, q, zs, 3 * G * n)
    print("row form of a hit (Step 4): label-trial pairs checked:", total)
    n, G, q, hh, u = 12, 2, 6, 1, 7
    A = [a for a in range(1, G * q) if gcd(a, q) == 1 and (hh * a + 1) % q == 0]
    hits = [(a, str(z)) for a in A for z in zs if oracle.dist_to_int(u * (a + z * Fraction(1, n)) * Fraction(1, G * q)) < Fraction(1, n)]
    print("n=12, G=2, q=6, h=1: lifts", A, "; label v=7 (u=7, b=2) is hit at (lift, z):", hits)
    print("  so whether a label is hit depends on the lift, through the condition b | r*l + m*A")
    for n in range(4, 21):
        check(oracle.exact_L(list(range(1, n + 1)))[0] == Fraction(1, n + 1), ("cover", n))
    print("n=4..20: the n speeds [1,n] contain the half prefix and have no time at distance 1/n,")
    print("  so the count n-1 in the final statement cannot be raised to n")
    print("Established: the finite identities and the examples above. Not established: any step of the")
    print("limiting argument, which rests on the proof files and on the cited variance theorem.")


if __name__ == "__main__":
    main()
