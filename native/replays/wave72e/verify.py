"""Exact Wave 72E controls. All limiting arguments are in the blueprint."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError as exc:
    if exc.name != "oracle":
        raise
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(test, *info):
    if not test:
        raise ValueError(info)


def gcd(x, y):
    while y:
        x, y = y, x % y
    return abs(x)


def prime(p):
    d = 2
    while d*d <= p:
        if p % d == 0:
            return False
        d += 1
    return p >= 2


def core(v):
    for p in (2, 3, 5, 7):
        while v % p == 0:
            v //= p
    return v


def law(primes):
    out = [(1, F(1))]
    for p in primes:
        out = [(d*a, pr*b) for d, pr in out
               for a, b in ((1, F(p-1, p)), (p, F(1, p)))]
    return out


MARKS = law((3, 5, 7, 11, 13))
P = (11, 13, 17, 18, 19)
LOSS = F(3,100)
GAPS = [(u, v) for u, v in zip([a for a in range(1,81) if core(a) == 1],
                                [a for a in range(2,81) if core(a) == 1])
        if 11*u < 10*v]


def terms(e, group):
    for u,v in (GAPS[1:] if group == 'B' else GAPS[:1]):
        i = max(j for j in range(1, u+1) if core(j) == 1 and (j%2 == 0 or u == 1))
        check(2*i >= v)
        for d, prob in MARKS:
            h = F(10,11*u)
            l = F(1,v)
            Y = F(i*d,oracle.euler_phi(2*i*d))
            if group == 'A':
                a = 1+F(3,20)*(1+int(i*d%3 == 0))
            else:
                a = 2*(1-e)+F(3,20)*int(i*d%3 == 0)
            yield l, h, F(a*Y,i), prob*(1 if u>1 else F(1,2))


def bound(e,step):
    # t=1/rho. Lines for each upper envelope piece switch at the
    # saturation, kink and tail intersections.
    changes = defaultdict(lambda: [F(0), F(0)])
    for group in 'ABC':
        j = int(group == 'C')
        for l,h,a,pr in terms(e,group):
            changes[0][j] += pr*(h-l)
            if 1019*l < 1000*h:
                changes[F(a*1019,1000*h)][j] -= pr*h
                changes[F(a,l)][j] += pr*l
            else:
                changes[F(19*a,1000*(h-l))][j] -= pr*(h-l)
    # Include the min of C and its charge. Sweep from zero through
    # all corners and check every crossing of those two affine pieces.
    b = c = m = w = last = peak = F(0)
    where = 0
    for t,(dm,dw) in sorted(changes.items()):
        test = [t]
        if w != LOSS:
            cross = F(e+step+F(2,1000)+last*w-c,w-LOSS)
            if last < cross < t:
                test.append(cross)
        for x in test:
            val = b + m*(x-last) + min(c + w*(x-last), e+step+F(2,1000)+LOSS*x)
            if val > peak:
                peak, where = val, x
        b += (t-last)*m
        c += (t-last)*w
        last, m, w = t, m+dm, w+dw
    check(w == m == 0)
    peak = max(peak, b+c)
    return peak, where


def lcm(values):
    m = 1
    for v in values:
        m = m*v//gcd(m, v)
    return m


def union(values):
    return sum(((-1)**(k+1)*F(1, lcm(c)) for k in range(1, len(values)+1)
                for c in combinations(values, k)), F(0))


def lift_tests():
    # Literal uniform lifts versus divisibility at the nearest center.
    n, p, g = 20, 43, 60
    check(prime(p) and 2*n < p < 3*n)
    count = 0
    for a in (1, 7, 19, 41, p, 7*p, 11*p, 1009):
        den = [b for b in (2, 3, 4, 5, 6) if gcd(a, b) == 1]
        speed = [a*g//b for b in den]
        delta = sum(B*union([b for b in den if B <= b < 2*B]) for B in (2, 4))
        for x in (F(0), F(-1), F(5, 7)):
            hits = 0
            for ell in range(1, p):
                y = F(ell, p)+F(x, n*n)
                j = (a*y+F(1, 2))//1
                active = [b for b in den if n*abs(a*y-j) <= b]
                here = 0
                for i in range(g):
                    t = F(i+y, g)
                    real = [b for b, v in zip(den, speed)
                            if n*oracle.dist_to_int(t*v) <= 1]
                    check(real == [b for b in active if (a*i+j)%b == 0])
                    if j*p == a*ell:
                        check(real == [b for b in active if (p*i+ell)%b == 0])
                    here += bool(real)
                    count += 1
                check(F(here, g) == union(active))
                hits += here
            if a%p:
                check(F(hits, g) >= delta)
    # Exact integral over [-1,1], taking the union of overlapping
    # intervals before averaging. Include multiple simultaneous resonances.
    pairs = [(a, b) for a in (7, p, 7*p, 11*p, 1009) for b in (4, 5, 6)]
    R = union(sorted({b for a, b in pairs if a%p == 0 and a < n*n}))
    delta = 4*5*union((4, 5, 6))
    total = F(0)
    for ell in range(1, p):
        for i in range(g):
            intervals = []
            for a, b in pairs:
                mid = a*(p*i+ell)
                for j in range(mid//(b*p)-2, mid//(b*p)+4):
                    center = F((b*p*j-mid)*n*n, a*p)
                    lo, hi = max(-1, center-F(b*n, a)), min(1, center+F(b*n, a))
                    if lo < hi:
                        intervals.append((lo, hi))
            last = -1
            for lo, hi in sorted(intervals):
                total += max(0, hi-max(last, lo))
                last = max(last, hi)
    check((p-1)*R <= F(total, 2*g) <= 40*delta+p*R)
    return count, str(F(total, 2*g))


def piles():
    # Exact divisor probabilities by CRT inclusion-exclusion and direct counts.
    for B in (2, 4, 8, 16):
        S = tuple(range(B, 2*B))
        mass = union(S)
        check(0 < mass < sum(F(1, b) for b in S))
        if B <= 8:
            m = lcm(S)
            check(mass == F(sum(any(i%b == 0 for b in S) for i in range(m)), m))
        for d in (2, 3, 4):
            check(mass <= d*union([d*b for b in S]))
    B = 16
    n = B**3
    g = B*lcm(range(B, 2*B))
    speeds = set()
    weight = F(0)
    for a in range(1, n//(100*B)+1):
        den = [b for b in range(B, 2*B) if gcd(a, b) == 1]
        check(len(den) >= B//2 and sum(F(1, b) for b in den) >= F(1, 4))
        weight += B*union(den)
        for b in den:
            v = (g//(B*b))*(B*a)
            check(F(v, g) == F(a, b) and v not in speeds)
            speeds.add(v)
    check(0 < weight < len(speeds))
    return len(speeds), str(weight)


def moment(m, power):
    check((1+F(1, 1000))**(power-1) <= 2)
    val = F(1000, 999)**(1 if power == 1 else 2*power)
    for p in range(m, 1001):
        if prime(p):
            val *= 1+F(F(p, p-1)**power-1, p)
    return val


def marks():
    check(moment(11, 1) < F(207, 200) and moment(11, 15) < F(11, 5))
    check(moment(17, 1) < F(1019, 1000))
    Z = law((3, 5, 7))
    check(sum(pr*F(d, oracle.euler_phi(d)) for d, pr in Z) == F(301, 240))
    for G in (4, 6, 12):
        Y = F(301, 240)*F(207, 200)*(F(6, 7) if G%3 == 0 else 1)
        check(F(3, 20)*F(2*(G-1), oracle.euler_phi(G))*Y < 1)
    check(F(10, 11)*F(16, 35) == F(32, 77) == F(3, 10)*F(320, 231))
    check(len(GAPS) == 15 and max(GAPS)[1] <= 40 and core(40) == core(80) == 1)
    length = sum(F(10, 11*u)-F(1, v) for u, v in GAPS)
    check(length == F(1825, 2772))
    for r, cap in ((1, F(17, 25)), (F(17, 25), F(2, 3))):
        check(length+F(11, 5)*(F(231, 320)*r)**15 < cap)
    check(F(11, 5)*F(231, 320)**15*F(2, 3)**14 < F(1, 1000))
    tail = sum(pr*F(d, oracle.euler_phi(d))**15 for d, pr in Z)
    check(F(3, 20)*F(2, 5)**14*tail*F(11, 5) < F(2, 1000))
    loss = sum((-1)**k*F(20-max(c), 4*lcm(c))
               for k in range(2, len(P)+1) for c in combinations(P, k))
    check(loss == F(11854, 415701) < LOSS)
    for n in (193, 800, 1501):
        charges = [d*q for d in P for q in range(2, n, 2)
                   if 2*q > n and 11*q <= 10*n and d*q < 10*n]
        exact = sum((-1)**k*((10*n-1)//(2*lcm(c))-(n*max(c))//(4*lcm(c)))
                    for k in range(2, len(P)+1) for c in combinations(P, k))
        check(len(charges)-len(set(charges)) == exact)
    return str(loss)


def envelope():
    pending = [(0, 1000)]
    cells = []
    while pending:
        lo, hi = pending.pop()
        peak, where = bound(F(lo, 1000), F(hi-lo, 1000))
        if peak < F(999, 1000):
            cells.append((peak, lo, hi, where))
        else:
            check(hi-lo > 1, lo, hi, peak)
            mid = (lo+hi)//2
            pending.extend([(lo, mid), (mid, hi)])
    check(sum(hi-lo for _, lo, hi, _ in cells) == 1000)
    check(len(cells) == 12 and max(cells) == (
        F(59970521213, 60060000000), 277, 281, F(8104107, 5000000)))
    return len(cells), str(max(cells)[0])


def shift_units():
    count = 0
    for n in (11, 14, 23, 32, 43):
        for G in (2, 4, 6, 12):
            for q in range(1, n):
                M = G*q
                units = [a for a in range(M) if gcd(a, M) == 1]
                for v in range(1, 20*(n-1)+1):
                    if v%M:
                        hits = sum(n*min(v*a%M, -v*a%M) < M for a in units)
                        check(hits <= (2*(G-1) if v%G else 0))
                    if G != 2 or q*2 <= n or q >= n:
                        continue
                    x = min(F(n-q, n), F(2*n-q, 10*n))
                    if v%M == 0 and v*x < M:
                        continue
                    scale = x.denominator*n
                    period = scale*M
                    hits = 0
                    for a in units:
                        num = v*(a*scale + x.numerator)
                        hits += n*min(num%period, -num%period) < period
                    if v%2:
                        check(hits <= 2+int(q%3 == 0))
                    else:
                        possible = v >= 2*n and gcd(v//2, q) == 1
                        check(hits <= ((2 if q%2 == 0 else 1) if possible else 0))
                    count += 1
    return count


def control():
    check(oracle.verify_239_240_exact() and oracle.verify_f_kill_mass()
          and oracle.verify_g2_barrier_exact())
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for p in (23, 53, 97, 401):
        n, Q = 5*(p+1)//2, 2*p
        small = [q for q in range(2, n, 2) if 51*n < 100*q < 73*n]
        holes = set(small+[Q])
        r = len(holes)
        off = 3*r//20
        V = [2*j for j in range(1, n) if j not in holes]
        V += [4*q for q in small[:r-off]]+[2*j+1 for j in range(off)]
        check(len(set(V)) == len(V) == n-1 and max(V) <= 20*(n-1))
        check(sum(v%2 for v in V) == off and 10*off > r)
        check(all(v%(2*Q) for v in V) and Q%3 != 0)
        check(sum(v%4 == 0 and v >= 2*n for v in V) == r-off)
        check(100*off <= 3*n and all(4*q in V for q in small[:r-off]))
        check(oracle.euler_phi(2*Q) == 2*p-2 and 100*(2*p-2) > 73*n)
        for q in holes:
            check(n < 2*q and 11*q <= 10*n and q%2 == 0)
            check(oracle.euler_phi(2*q)-off*int(q%3 == 0) <= 2*p-2)
        if p == 23:
            check((r, off) == (7, 1))
            check(oracle.exact_L(V) == (F(1, 46), F(3, 92)))
    return len(oracle.CANONICAL_SETS)


if __name__ == "__main__":
    print("PASS oracle controls and extremal order witness", control())
    print("PASS literal lifts and integrated row union", lift_tests())
    print("PASS shared denominators and divisor probabilities", piles())
    print("PASS moments, gap bootstrap and collision loss", marks())
    print("PASS free and shifted unit tests", shift_units())
    print("PASS envelope intervals and peak", envelope())
