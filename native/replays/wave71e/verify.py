"""Exact Wave 71E controls. All limiting arguments are in the blueprint."""
from fractions import Fraction as F
from collections import defaultdict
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


MARKS = law((3, 5, 7))
P = (11, 13, 17, 19)
LOSS = F(9, 44)*sum(pr*(1-F(1, 1+sum(d%p == 0 for p in P)))
                     for d, pr in law(P))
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
                a = 1+F(2 if i*d%3 == 0 else 1,10)
            else:
                a = 2*(1-e)+F(i*d%3 == 0,10)
            yield l, h, F(a*Y,i), prob*(1 if u>1 else F(1,2))


def bound(e,step):
    # t=1/rho. Lines for each upper envelope piece switch at the
    # saturation, kink and tail intersections.
    changes = defaultdict(lambda: [F(0), F(0)])
    for group in 'ABC':
        j = int(group == 'C')
        for l,h,a,pr in terms(e,group):
            changes[0][j] += pr*(h-l)
            if 207*l < 200*h:
                changes[F(a*207,200*h)][j] -= pr*h
                changes[F(a,l)][j] += pr*l
            else:
                changes[F(7*a,200*(h-l))][j] -= pr*(h-l)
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


def controls():
    check(oracle.verify_239_240_exact() and oracle.verify_f_kill_mass()
          and oracle.verify_g2_barrier_exact())
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    W = [2*j for j in range(1, 14) if j not in (3, 12)] + [30, 172]
    check(oracle.exact_L(W) == (F(2, 17), F(3, 17)))
    check(6 not in W and 12 in W and 18 in W and all(v%24 for v in W))
    check(4*43 in W and 43 > 3*14)
    for V, k in list(oracle.CANONICAL_SETS.values()) + [(W, 13)]:
        for G in (2, 4, 6, 12):
            holes = sum(G*q not in V for q in range(1, k+1))
            check(holes == sum(v%G != 0 or v > G*k for v in V))
    return len(oracle.CANONICAL_SETS)


def moment(power):
    # Above 1000 the increment is at most 2*power/(p*(p-1)).
    check((1+F(1, 1000))**(power-1) <= 2)
    tail = F(1000, 999)**(1 if power == 1 else 2*power)
    for p in range(11, 1001):
        if prime(p):
            tail *= 1+F(F(p, p-1)**power-1, p)
    return tail


def marks():
    check(moment(1) < F(207, 200) and moment(15) < F(11, 5))
    check(sum(pr*F(d, oracle.euler_phi(d)) for d, pr in MARKS) == F(301, 240))
    check(F(207, 200)*F(301, 240)*6 < 10)
    check(F(10, 11)*F(80, 35) > 2)
    check(F(35, 80)*F(11, 5)*F(1, 2**14) < F(1, 1000))
    tail = sum(pr*F(d, oracle.euler_phi(d))**15 for d, pr in MARKS)
    check(F(1, 10)*F(2, 5)**14*tail*F(11, 5) < F(2, 1000))
    check(LOSS == F(135483, 5080790))
    for j in range(1, 20001):
        candidates = [j//p for p in P if j%p == 0]
        check(sum(F(1, 1+sum(q%p == 0 for p in P)) for q in candidates) <= 1)
    check([m for m in range(11,20) if core(m) > 1] == list(P))


def shift_units():
    count = 0
    for n in (11, 14, 23, 32, 43):
        for G in (2, 4, 6, 12):
            check(G == 2 or 2*(G-1) <= 6*oracle.euler_phi(G))
            for q in range(1, n):
                M = G*q
                units = [a for a in range(M) if gcd(a, M) == 1]
                for v in range(1, 20*(n-1)+1):
                    if v%M:
                        hits = sum(n*min(v*a%M, -v*a%M) < M for a in units)
                        check(hits <= (2*(G-1) if v%G else 0))
                    if G != 2 or q*2 <= n or 11*q > 10*n:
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


def envelope():
    check(core(40) == core(80) == 1 and len(GAPS) == 15 and max(GAPS)[1] <= 40)
    for n in (14, 35, 113, 804):
        for q in range(1, n):
            if n%q == 0:
                continue
            u = max(i for i in range(1, n//q+1) if core(i) == 1)
            if 11*q*u <= 10*n:
                check(any(u == s and v*q > n for s,v in GAPS))
                i = max(j for j in range(1, u+1) if core(j) == 1 and (u == 1 or j%2 == 0))
                check(n < 2*q*i and 11*q*i <= 10*n)
    peak, j = max((bound(F(j, 100), F(1, 100))[0], j) for j in range(100))
    check((peak, j) == (F(692231, 700000), 28) and peak+F(1, 1000) < 1)
    return len(GAPS), j, str(peak)


def overlap(mid, radius, limit):
    return max(0, min(limit, mid+radius)-max(-limit, mid-radius))


def rows():
    # Arbitrary small integer cutoffs. Compare literal lifts, all centers,
    # truncated centers and the inverse congruence at units, including composites.
    count = strict = coincidences = 0
    for n,g,steps,B in ((9,12,(3,4,5),2), (8,5,(6,7,9),3), (10,9,(2,4,7),2)):
        load = defaultdict(F)
        center = defaultdict(F)
        pairs = defaultdict(set)
        for u in steps:
            A, D = u//gcd(u,g), g//gcd(u,g)
            for m in range(1,2*n+1):
                d = gcd(m,D)
                r,b = m//d,D//d
                a,v = A*r,u*m
                check(F(v,g) == F(a,b) and gcd(a,b) == 1)
                height = min(F(1,b), F(n,a))
                load[a] += height
                for j in range(a):
                    if max(gcd(j,A),gcd(j,r)) <= B:
                        y = F(j,a)
                        check(a%y.denominator == 0 and a <= B*B*y.denominator)
                        pairs[y].add(a)
                        center[y] += height
                for q in range(2*n+1,3*n):
                    for ell in range(1,q):
                        if gcd(ell,q) != 1:
                            continue
                        w = pow(ell,-1,q)
                        period = g*q*n*n
                        length = 0
                        for i in range(g):
                            mid = v*(i*q+ell)*n*n
                            for j in range((mid-v*q)//period-1,(mid+v*q)//period+2):
                                length += overlap(mid-j*period,v*q,period//n)
                        full = cut = inv = 0
                        L = (a*q+b*q*n)//(n*n)
                        for k in range(-L,L+1):
                            if (a-k*w)%q:
                                continue
                            j = (a*ell-k)//q
                            check(k == a*ell-j*q)
                            width = overlap(k*n*n,a*q,b*q*n)
                            full += width
                            if max(gcd(j,A),gcd(j,r)) <= B:
                                cut += width
                            if k and max(gcd(k,A),gcd(k,r)) <= B:
                                inv += width
                        check(F(length,2*v*q*g) == F(full,2*a*q*b))
                        check(0 <= inv <= cut <= full)
                        if prime(q):
                            check(inv == cut)
                        strict += inv < cut
                        count += 1
        for y, weights in center.items():
            check(weights <= sum(load[a] for a in pairs[y]) <= B*B*max(load.values()))
            coincidences += len(pairs[y]) > 1
    check(strict and coincidences)
    return count, strict, coincidences


def dense():
    # Ratios define steps after clearing denominators. Label one throughout.
    for X in (16, 64):
        width = 2 if X == 16 else 3
        loads = defaultdict(F)
        ratios = set()
        for A in range(X,2*X):
            for D in [d for d in range(X,2*X) if gcd(d,A) == 1][:width]:
                ratios.add(F(A,D))
                loads[A] += F(1,D)
        check(len(ratios) == X*width and max(loads.values()) <= F(width,X))
    for B in (12, 16):
        n = B**3
        R = n//(100*B)
        loads = defaultdict(F)
        for b in range(B,2*B):
            for r in range(1,R+1):
                if gcd(b,r) == 1:
                    check(F(B*r,B*b) == F(r,b))
                    loads[r] += F(1,b)
        check(loads[1] >= F(1,2))
        p = next(q for q in range(2*n+1,3*n) if prime(q))
        support = {ell for r in range(1,R+1) for ell in range(1,p)
                   if n*n*min(r*ell%p,-r*ell%p) <= p*(2*B*n+R)}
        check(2*len(support) < p-1)
    return len(ratios)


if __name__ == "__main__":
    print("PASS oracle sets and explicit edit", controls())
    print("PASS lift comparisons, strict cuts, shared centers", rows())
    print("PASS dense masks and concentrated obstruction", dense())
    marks()
    print("PASS moments, collisions and shifted units", shift_units())
    print("PASS smooth gaps, maximizing cell and peak", envelope())
