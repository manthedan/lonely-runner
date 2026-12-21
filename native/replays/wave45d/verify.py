"""Finite certificates and exact constants for Wave 45D."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
native = root.parent.parent
if not (native / "oracle.py").is_file():
    native = root.parent / "repo_ref" / "native"
sys.path.insert(0, str(native))
from oracle import exact_L


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def clearance(w):
    return exact_L(w)[0]


def search():
    # All local maxima occur at peaks or opposite-slope intersections.
    times = sorted({F(i, j) for j in range(2, 45)
                    for i in range(1, j // 2 + 1)})
    count = 0
    for k in range(2, 10):
        good = {v: sum(1 << i for i, t in enumerate(times)
                       if min(v*t % 1, -v*t % 1) > F(1, k+1))
                for v in range(2, 23)}
        for w in combinations(good, k):
            if gcd(*w) != 1:
                continue
            count += 1
            mask = good[w[0]]
            for v in w[1:]:
                mask &= good[v]
            check(mask, w)
    print("primitive strict certificates", count)


def main():
    bound = (F(4, 3) - 31*F(362, 72000)
             - 24*(F(801, 800)**3*F(31, 30)-1) - F(4, 64)-F(48, 64**2))/60
    check(bound > F(7, 2000), bound)
    check(F(7, 2000)-F(1, 300)-F(2, 30000) >= F(1, 12000), "margin")
    print("triples lower bound", bound)
    for k in range(2, 10):
        check(clearance(range(2, 2*k+1, 2)) == F(1, k+1), k)
    for k in range(3, 7):
        m = k*k+1
        v = [*range(1, 2*k-2, 2), 2*m]
        w = [i+1 for i in v]
        check(gcd(*v) == gcd(*w) == 1, v)
        check(clearance(v) >= F(1, 2)-F(2*k-3, 4*m) > clearance(w)
              == F(1, k), w)
    check(clearance([2, 3, 4, 100]) > F(1, 5), "window")
    for d in range(1, 6):
        for j in range(1, d+1):
            for x in range(d*d+1, d*d+6):
                g = gcd(j, d)
                q = g//gcd(g, x)
                w = sorted({x, x+j, x+d})
                check(clearance(w) == F(1, 2)-(q % 2)*F(d, 2*q*(2*x+d)), w)
    search()
    print("wave45d OK")


if __name__ == "__main__":
    main()
