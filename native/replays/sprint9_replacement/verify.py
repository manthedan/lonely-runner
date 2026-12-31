"""Exact finite checks for the Sprint 9 replacement comparison (n=74, the gcd control at n=70,
the start of the factorial tower and a rejected trial at n=120). Integers and Fractions only."""
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from math import factorial, gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def require(value, label):
    if not value:
        raise ValueError(label)


def inside(vs, n, a, b, den, strict=True):
    # The whole interval [a,b]/den lies in one safe cell of every speed.
    require(0 <= a < b < den, "bad interval")
    for v in vs:
        lo = (v*a) % den
        hi = lo + v*(b-a)
        margin = min(lo, den-hi)*n - den
        if margin < 0 or (strict and margin == 0):
            raise ValueError(("unsafe", n, v, a, b, den))


def check_74():
    n, q, den = 74, 70, 466200
    base = [v for v in range(1, n) if v != q]
    old, new = base+[140], base+[141]
    anchors = [j*(den//n) for j in range(1, n) if gcd(j, n) == 1]
    require(all(gcd(f, q) > 1 for f in range(4, 9)), "gcd block")
    require(oracle.exact_p_N(old, n) == 0 < oracle.exact_p_N(new, n), "length")
    # At strict length zero every point of S is a boundary point of some speed's bad arc.
    ends = {F(j*n+s, n*v) % 1 for v in old for j in range(v+1) for s in (-1, 1)}
    good = {t for t in ends if all(oracle.dist_to_int(v*t) >= F(1, n) for v in old)}
    require(good == {F(x, den) for x in anchors} and len(good) == 36, "old set")
    require(all(oracle.dist_to_int(F(v*x, den)) >= F(1, n) for x in anchors for v in new),
            "new anchors")
    print("n=74 insert 140: strict length 0, closed safe set = reduced 74-grid, points", len(good))
    print("n=74 insert 141: strict length", oracle.exact_p_N(new, n))
    moving = [a*(den//q) + 10 for a in (19, 31, 43)]
    for a, f in zip((19, 31, 43), (11, 9, 13)):
        require((a*f+1) % q == 0, "inverse")
    for a in moving:
        inside(new, n, a, a+17, den)
        require((a*q) % den+17*q < den//n, "omitted label hits")
    print("n=74 insert 141: strictly safe closed intervals (A+z/74)/70, z in [1/9,3/10], A =",
          19, 31, 43, "length", F(17, den))
    width = 2*den//n
    limit = width//17
    require(limit == 741 and lcm(37, 35) == 1295, "frequency cutoffs")
    for u in range(1, limit+1):
        gaps = (F(2*u, n), F(4*u, n), F(12*u, q))
        require(max(map(oracle.dist_to_int, gaps)) > F(2, n), ("one arc", u))
    print("n=74 insert 141: no single mask for u <=", limit, "(longer images cannot fit); least u",
          "compatible with three anchors and two left endpoints", 1295)
    # Maximize the law of Step 17 over all real centres. Closed atoms jump up only at contacts.
    best, witness = F(0), F(0)
    for u in range(1, 2590):
        points = sorted((x*u) % den for x in anchors)
        both = points+[x+den for x in points]
        span = 17*u
        ys = [(x*u) % den for x in moving]
        endsu = points + ys + [y+span for y in ys]
        cuts = {(x-s) % den for x in endsu for s in (0, width)}
        maximum = 0
        for start in cuts:
            count = bisect_right(both, start+width)-bisect_left(both, start)
            overlap = 0
            for y in ys:
                z = (y-start) % den
                overlap += min(span, max(0, width-z)) + min(width, max(0, z+span-den))
            mass = count*span + 12*overlap
            if u == 333 and start == den//2-width:
                witness = F(mass, 72*span)
            maximum = max(maximum, mass)
        best = max(best, F(maximum, 72*span))
    tail = F(1, 2)*(1+max(F(width, 17*2590), F(2*width, den)))
    require(best == witness == F(2, 3) and tail < best, "uniform bound")
    print("n=74 insert 141: largest mask load of the mixed law, 1<=u<=2589, all centres:", best,
          "attained at u=333, centre 18/37; bound for u>=2590:", tail)
    print("n=74 insert 141: fractional cost between", F(3, 2), "and", 2-F(1, n-1))


def gcd_failure():
    n, q = 70, 66
    vs = [v for v in range(1, n) if v != q]+[2*q]
    require(oracle.exact_p_N(vs, n) > 0, "gcd failure")
    for f in (5, 7):
        require(gcd(f, q) == 1, "unit")
        a = (-pow(f, -1, q)) % q
        lo, hi, den = 2*f*n*a+f, 2*f*n*a+8, 2*f*n*q
        inside(vs, n, lo, hi, den, False)
        require(oracle.dist_to_int(F(2*q*lo, den)) == F(1, n) and
                oracle.dist_to_int(F(f*hi, den)) == F(1, n), "equality")
        print("n=70, 66 replaced by 132: closed safe strip for inverse", f, F(lo, den), F(hi, den))
    # Step 12 at n=70: no single mask. u=35k from the anchors, k<14 from the F=5 strip.
    for k in range(1, 14):
        u = 35*k
        hit = []
        for f in (5, 7):
            a = (-pow(f, -1, q)) % q
            t = F(a, q)+F(4, f*n*q)
            hit.append(oracle.dist_to_int(u*(t-F(1, n))) <= F(2, n))
        require(not all(hit), ("single mask", k))
    print("n=70: no u=35k, k<14, brings both right endpoints within 2/70 of the anchor phase")


def tower():
    for h in (1, 2):
        d = 4
        ds = [d]
        for _ in range(h):
            d += factorial(2*d)
            ds.append(d)
        n = ds[-1]
        for d in ds[:-1]:
            q = n-d
            require(q % factorial(2*d) == 0 and q > n//2 and q % 2 == 0, "factorial")
        print("tower with", h, "omitted labels: n has bit length", n.bit_length(),
              "and every n-d_j is divisible by (2d_j)!")


def rejected_trial():
    bad = F(9131, 10800)
    require((-pow(13, -1, 110)) % 110 == 93 and 110*bad == 93+F(1, 1080), "inverse 13")
    require(oracle.dist_to_int(233*bad) == F(77, 10800) < F(1, 120), "secondary contact")
    print("n=120, q=110, F=13: inserted 233 hits t =", bad, "at distance", F(77, 10800),
          "(why Step 5 takes F >= sqrt n)")


if __name__ == "__main__":
    check_74()
    gcd_failure()
    tower()
    rejected_trial()
    print("Establishes: Steps 13-17 at n=74 in full (the lower bound for u>=2590 and the")
    print("1295 argument are also proved in the blueprint), the n=70 control of Step 12, and")
    print("the divisibility in Step 11 for h=1,2. Does not establish: the asymptotic theorem of")
    print("Steps 1-10, whose threshold n0 is not explicit; no race in its range is enumerated.")
