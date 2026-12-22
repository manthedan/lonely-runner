"""Exact checks for Wave 54A. Only the AP collision sweep is needed for attainment."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd, lcm
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
NATIVE = HERE.parent.parent if HERE.parent.name == 'replays' else HERE.parent.joinpath('native')
sys.path.insert(0, str(NATIVE))
from oracle import CANONICAL_SETS


def check(ok, label):
    if not ok:
        raise ValueError(label)


def correlations():
    # Work in units of 1/D. Integrate the product by its alternating lengths.
    D = 16
    for x in combinations_with_replacement(range(D), 4):
        a, b, c, d = sorted(2*y % D for y in x)
        sign = (-1)**sum(2*y//D for y in x)
        corr = sign*(D-2*((b-a)+(d-c)))
        vals = []
        for z in x[1:]:
            u = (2*(x[0]+z)-sum(x)) % D
            vals.append(D-4*min(u, D-u))
        check(corr == sorted(vals)[1], ("median", x))

    def dist(n):
        return min(n % D, -n % D)

    def B(n):
        return (n % D)*(-n % D)

    for x, y in product(range(D), repeat=2):
        check(2*D*min(dist(x), dist(y)) == 2*B(x)+2*B(y)-B(x-y)-B(x+y), "minimum")
        check(abs(dist(x)-dist(y)) == min(dist(x+y), dist(x-y)), "difference")
    for m, n in combinations(range(1, 12), 2):
        for z in (Fraction(0), Fraction(2, 7)):
            # Include every turn of either triangle and all pair crossings.
            points = sorted({0, 1} | {
                Fraction(Fraction(i, 2)-a, v) % 1
                for v, a in ((m, z), (n, 0), (n+m, z), (n-m, -z))
                for i in range(2*v)
            })

            def low(t):
                return min(1-4*min(y % 1, -y % 1) for y in (m*t+z, n*t))

            area = sum(Fraction((b-a)*(low(a)+low(b)), 2)
                       for a, b in zip(points, points[1:]))
            check(area == Fraction(-1, 3), "pair minimum integral")
    print("Four-sign median, quadratic identity, pair integrals OK")


def gaps(V, A, D):
    """Yield maximum gap numerator and denominator at each collision."""
    for i, j in combinations(range(len(V)), 2):
        h = V[j]-V[i]
        for n in range(h):
            t = A[i]-A[j]+D*n
            y = sorted((v*t+h*a) % (D*h) for v, a in zip(V, A))
            yield max(b-a for a, b in zip(y, y[1:]+[y[0]+D*h])), D*h


def width(V, A, D):
    return max(Fraction(a, b) for a, b in gaps(V, A, D))


def five():
    ap = tuple(range(5))
    check(width(ap, (0, 0, 0, 1, 0), 2) == Fraction(1, 2), "sharp AP")
    checked = 0
    for a, b, c, n in combinations(range(1, 17), 4):
        if gcd(a, b, c, n) != 1:
            continue
        V = (0, a, b, c, n)
        checked += 1
        quads = [q for q in combinations(V, 4) if sum(q) % 2 == 0]
        symmetric = [q for q in quads if q[0]+q[3] == q[1]+q[2]]
        check(len(quads) in (1, 3) and (len(symmetric) == 3) == (V == ap), V)
        for tail in product(range(4), repeat=3):
            if V == ap and tail == (0, 2, 0):
                continue
            check(any(288*x >= 145*y for x, y in gaps(V, (0, 0)+tail, 4)), (V, tail))
    print("Five offsets through diameter 16, normalized sets", checked, "quarter grids", checked*64)


def cap(r):
    return Fraction(1, r)+Fraction(1, 2*(r-1))


def larger():
    count = 0
    for k in range(6, 9):
        for V in (tuple(range(k)), tuple(3*(i//2)+i % 2 for i in range(k)),
                  tuple(range(k//2))+tuple(range(2*k, 3*k-k//2))):
            for tail in product(range(7), repeat=k-2):
                check(any(k*a >= 2*b for a, b in gaps(V, (0, 0)+tail, 7)), (V, tail))
                count += 1
    for k in range(6, 21):
        r, p = 2*k//3, 2*k
        V = sorted([p*i for i in range(r)]+[p*i+1 for i in range(k-r)])
        orders = [p//gcd(v, p) for v in V if v % p]
        check(cap(r)*k >= 2 and sum(Fraction(-(-2*d//k), d) for d in orders) < 1, "sieve")
        check(width(V, [v*v % 37 for v in V], 37)*k >= 2, V)
    for V, _ in CANONICAL_SETS.values():
        check(width(sorted(V), [v*v % 17 for v in sorted(V)], 17) >= cap(len(V)), V)
    examples = [
        (range(5), (0, 46, 38, 47, 72), 94),
        (range(6), (0, 39, 37, 51, 62, 54), 67),
        ((2, 3, 4, 5, 6, 8), (0, 29, 17, 0, 16, 22), 30),
    ]
    for V, A, D in list(examples)+[((0, 1, 3, 4), (0, 0, 0, 1), 2)]:
        examples.append(([10*x+y for x in V for y in V],
                         [a+b for a in A for b in A], D))
    print("Seventh grids screened", count, "lift and tensor widths")
    for V, A, D in examples:
        w = width(V, A, D)
        check(w*len(V) >= 2, V)
        print(len(V), w)


def gap_law():
    # Exact time averages on each collision cell for convex loss (u-gap)_+.
    for V in ((0, 1), (0, 1, 2, 3, 4), (0, 2, 3, 6, 8, 9)):
        r = len(V)
        phases = [Fraction(v*v, 11) for v in V]
        times = sorted({0, 1} | {
            Fraction(n+phases[i]-phases[j], V[j]-V[i]) % 1
            for i, j in combinations(range(r), 2) for n in range(V[j]-V[i])
        })
        lo, hi = Fraction(2, r)-cap(r), cap(r)
        for u in (lo, Fraction(1, r), hi, Fraction(1)):
            total = 0
            for a, b in zip(times, times[1:]):
                mid = Fraction(a+b, 2)
                pts = sorted(((v*mid+z) % 1, v) for v, z in zip(V, phases))
                for (x, v), (y, w) in zip(pts, pts[1:]+[(pts[0][0]+1, pts[0][1])]):
                    h = u-(y-x)
                    slope = v-w
                    low, high = sorted((h+slope*(a-mid), h+slope*(b-mid)))
                    total += Fraction(max(0, high)**2-max(0, low)**2, 2*abs(slope))
            target = Fraction(r*(r-1), 2)*(max(u-lo, 0)**2-max(u-hi, 0)**2)
            check(total >= target, (V, u))
    print("Integrated convex gap losses OK")


def endpoint_capacity(v, N, broad):
    """Direct maximization. Integer h suffices since interval endpoints are integral."""
    counts = Counter()
    for q in range(2 if broad else 4, 2*N+1, 2 if broad else 4):
        if 4*v % q:
            continue
        m = 4*v//q
        for j in ((1, 3) if q % 4 == 0 else (0, 1)):
            for z in (-1, 1):
                for h in range(-m*z-4, -m*z+5):
                    counts[-m*j % 4, h] += 1
    return max(0, max(counts.values(), default=0)-4)


def formula(v, N, broad):
    if v % 2 == 0:
        if (v % 6 == 0 and v <= N) or v % (12 if broad else 24) == 0:
            return 2
        x = 3
        while x*(x+2)*(x+4) <= v:
            if v % (x*(x+2)*(x+4)) == 0:
                return 2
            x += 2
    else:
        if v % 15 == 0 and 2*v <= N:
            return 1
        x = 3
        while x**5 <= 3*v:
            if v % lcm(*range(x, x+10, 2)) == 0 and 2*v <= N*x:
                return 1
            x += 2
    return 0


def prices():
    for N in (6, 12, 60, 96, 120, 360, 720):
        for broad in (False, True):
            for v in range(1, 2*N+1):
                if not broad and v % 4 == 2:
                    continue
                check(endpoint_capacity(v, N, broad) == formula(v, N, broad), (v, N, broad))
    for x in range(3, 101, 2):
        L = lcm(*range(x, x+10, 2))
        check(x*(x+2)*(x+4) == lcm(x, x+2, x+4), x)
        check(3*L >= x*(x+2)*(x+4)*(x+6)*(x+8), x)
        check(Fraction(4, x*(x+2)*(x+4)) ==
              Fraction(1, x*(x+2))-Fraction(1, (x+2)*(x+4)), x)
        check(Fraction(6, (x+2)*(x+4)*(x+6)*(x+8)) ==
              Fraction(1, (x+2)*(x+4)*(x+6))-Fraction(1, (x+4)*(x+6)*(x+8)), x)
    check(endpoint_capacity(3465, 2310, False) == formula(3465, 2310, False) == 1, "odd tail")
    check(endpoint_capacity(45045, 12870, False) == formula(45045, 12870, False) == 1, "large odd")
    odd = Fraction(1, 240)+Fraction(3, 8*6*5*7*9)
    even = Fraction(1, 24)+Fraction(1, 48)+Fraction(1, 16*4*3*5)
    # The v>N part of the triple sum excludes multiples of 24, already counted above.
    # For odd P divisible by 3, 4|v and 24 does not divide v means v/P = 4 mod 8 on P|v.
    check(odd+even == Fraction(1369, 20160), "ordinary quarter rule")
    check(odd+2*even == Fraction(265, 2016), "broader rule")
    print("Endpoint LP column prices and both density bounds OK")


def packets():
    data = json.loads(NATIVE.joinpath("objects.yaml").read_text())
    packets = next(c["properties"] for c in data["counterexamples"]
                   if c["id"] == "EX_W52B_LOCAL_PACKETS")
    check(len(packets) == 18, "packet count")
    for record in packets:
        N, saved, deleted, groups = json.loads(record)
        labels = {v: (a, h) for a, h, speeds in groups for v in speeds}
        changed = set(deleted) | {v for v in labels if v % 2 == 0}
        check(len(changed)-len(labels) == saved, "packet balance")
        hits = Counter()
        for q in changed:
            check(q % 4 == 0 and q <= 2*N, q)
            for j, z in product((1, 3), (-1, 1)):
                covering = [v for v, (a, h) in labels.items()
                            if 4*v % q == 0 and (4*v//q*j+a) % 4 == 0
                            and abs(4*v//q*z+h) <= 4]
                check(covering, (N, q, j, z))
                hits.update(covering)
        check(all(n <= 4+formula(v, N, False) for v, n in hits.items()), N)
        check(all(abs(h) <= 8 for a, h in labels.values()), N)
        check((N-saved)*(Fraction(1, 4)-Fraction(4, N+1)) >= 2, "phase grid obstruction")
    print("All 18 audited packet endpoint counts and phase grid obstructions OK")


def prefix():
    for k in range(4, 70):
        for r in {1, 3, k-1}:
            w = Fraction(1, k-r)
            check(k*w-1 == r*w and w <= 1, "prefix mass")
            for n in range(1, r+1):
                check(all(n % v for v in range(r+1, k+1)), "absent harmonic")
    print("Nonnegative completion mass and prefix supports OK")


if __name__ == "__main__":
    correlations()
    five()
    gap_law()
    larger()
    prices()
    packets()
    prefix()
