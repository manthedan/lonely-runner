"""Exact finite checks of the trial identities used in blueprint Steps 2-4 and of the extremal lists."""

import sys
from pathlib import Path
from fractions import Fraction
from math import gcd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok, data):
    if not ok:
        raise ValueError(data)


def trials(n, G, q):
    for A in range(G * q):
        if gcd(A, q) == 1:
            yield A


def hit_identity(n, G, q, zs, top):
    """Strict hit of v at t=(A+z/n)/(Gq)  <=>  some integer r has uA = -r mod bq and |uz/n - r| < b q/n."""
    count = 0
    for A in trials(n, G, q):
        for z in zs:
            t = (A + z * Fraction(1, n)) * Fraction(1, G * q)
            for v in range(1, top + 1):
                g = gcd(v, G)
                u, b = v // g, G // g
                direct = oracle.dist_to_int(v * t) < Fraction(1, n)
                real = u * z * Fraction(1, n)
                found = False
                r = -(u * A) % (b * q)
                r -= ((r - real) // (b * q)) * (b * q)       # least representative >= real
                for cand in (r, r - b * q):
                    if abs(real - cand) < Fraction(b * q, n):
                        found = True
                        if cand != 0 and gcd(cand, q) == 1 and q > 1:
                            d = (n + pow(A, -1, q)) % q
                            check((cand * d - cand * n + u) % q == 0, ("position", n, G, q, A, v))
                check(direct == found, ("hit", n, G, q, A, z, v))
                count += 1
    return count


def prefix_window(n, lam, eta):
    """No index m <= lam*n of the progression hits when eta*n < d < min((1-lam)*n, q), z in (1,1+eta)."""
    count = 0
    zs = [1 + eta * Fraction(k, 5) for k in range(1, 5)]
    for q in range(2, (n + 1) // 2):
        for A in range(1, q):
            if gcd(A, q) != 1:
                continue
            d = (n + pow(A, -1, q)) % q
            inside = eta * n < d < min((1 - lam) * n, q)
            for z in zs:
                t = (A + z * Fraction(1, n)) * Fraction(1, q)
                hits = [m for m in range(1, int(lam * n) + 1) if oracle.dist_to_int(m * t) < Fraction(1, n)]
                for m in hits:
                    check((m * A + 1) % q == 0 and m * z > n - q and (d - (n - m)) % q == 0, ("shape", n, q, A, z, m))
                if inside:
                    check(not hits, ("window", n, q, A, z, hits))
                    count += 1
    return count


def main():
    total = 0
    for n, G in ((12, 1), (12, 2), (12, 6), (15, 2), (15, 4), (18, 3)):
        for q in range(2, (n + 1) // 2):
            zs = [Fraction(1), Fraction(21, 20), Fraction(6, 5), Fraction(1, 2), Fraction(7, 10)]
            total += hit_identity(n, G, q, zs, 3 * G * n)
    print("hit congruence and position rule (Step 2): label-trial pairs checked:", total)
    count = 0
    for n in range(20, 61, 4):
        for lam in (Fraction(3, 5), Fraction(3, 4), Fraction(9, 10)):
            count += prefix_window(n, lam, Fraction(1, 8))
    print("no prefix hit in the window eta<D<min(1-lambda,x) (Step 3): trials checked:", count)
    for n in range(4, 25):
        ladder = list(range(1, n))
        check(oracle.exact_p_N(ladder, n) == 0, ("ladder length", n))
        check(oracle.exact_L(ladder)[0] == Fraction(1, n), ("ladder L", n))
        check(oracle.exact_p_N(ladder + [n], n) == 0, ("cover length", n))
        check(oracle.exact_L(ladder + [n])[0] == Fraction(1, n + 1), ("cover L", n))
    print("n=4..24: [1,n-1] has strict length 0 and L=1/n; [1,n] has L=1/(n+1)<1/n (n speeds, no safe time)")
    # One doubled index near the top (the replacement discussed in position.md par. 13).
    n, d = 40, 2
    V = [m for m in range(1, n) if m != n - d] + [2 * (n - d)]
    print("n=40, 38 replaced by 76: strict length", oracle.exact_p_N(V, n), " L =", oracle.exact_L(V)[0])
    n, d = 40, 3
    V = [m for m in range(1, n) if m != n - d] + [2 * (n - d)]
    print("n=40, 37 replaced by 74: strict length", oracle.exact_p_N(V, n), " L =", oracle.exact_L(V)[0])
    print("Established: the exact congruence form of a hit, the position rule r*d = r*n-u mod q, and the")
    print("prefix-free window, on the finite ranges above; and the two extremal lists that limit the theorem.")
    print("Not established: any limit statement. The recovery theorem is asymptotic and rests on the proof files.")


if __name__ == "__main__":
    main()
