"""Finite checks of the two elections, full-survivor counts and displaced pairs."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
from itertools import combinations
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import CANONICAL_SETS, exact_p_N, exact_k_eff, euler_phi


def check(ok, tag):
    if not ok:
        raise ValueError(str(tag))


def elected(labels, n, profiles=None):
    """One wing per sign and center. Deterministic tie break by smaller speed."""
    keep = {}
    masks = defaultdict(set)
    for v in labels:
        widths = profiles[v] if profiles is not None else (1, 1)
        for j in range(v):
            center = Fraction(j, v)
            for side, width in zip((-1, 1), widths):
                if not width:
                    continue
                t = (center, side)
                best = max(keep.get(t, (0, 0)), (Fraction(width, v*n), -v))
                keep[t] = best
    for (z, side), (d, neg_v) in keep.items():
        v = -neg_v
        j = z*v
        check(j.denominator == 1, "winner center")
        masks[v, side].add(j.numerator)
    for (v, side), bits in masks.items():
        win_divs = {gcd(j, v) for j in bits}
        check(len(bits) == sum(euler_phi(v//a) for a in win_divs), "gcd mask")
        check(all(a in win_divs for b in win_divs for a in range(1,b+1) if b%a == 0),
              "downward mask")
    return keep


def arcs(keep):
    for (z, side), (d, _) in keep.items():
        yield min(z, z+side*d), max(z, z+side*d)


def hist(core, extra):
    """The joint conditional count law, retaining multiplicities of distinct centers."""
    events = defaultdict(lambda: [0, 0])
    for i, keep in enumerate((core, extra)):
        for a, b in arcs(keep):
            for k in (-1, 0, 1):
                left, right = max(0,a+k), min(1,b+k)
                if left < right:
                    events[left][i] += 1
                    events[right][i] -= 1
    law = Counter()
    y = x = last = 0
    events[1]
    for t in sorted(events):
        law[y,x] += t-last
        dy, dx = events[t]
        y, x, last = y+dy, x+dx, t
    check(y == x == 0 and sum(law.values()) == 1, "event sweep")
    return law


def actual(g, r, n):
    y, x = elected(g, n), elected(r, n)
    law = hist(y, x)
    p = sum(val for (a,b),val in law.items() if a == 0)
    u = sum(val*b for (a,b),val in law.items() if a == 0)
    exc = sum(val*max(0,b-1) for (a,b),val in law.items() if a == 0)
    mass = sum(val*b for (a,b),val in law.items())
    check(mass == Fraction(2,n)*exact_k_eff(r), "merged total")
    check(p == exact_p_N(g,n), "core")
    check(law[0,0] == exact_p_N(list(g)+list(r),n) == p-u+exc, "full survivor")
    return p, mass, u, exc, law[0,0]


def races():
    for v,n in CANONICAL_SETS.values():
        v = sorted(v)
        actual(v[::2],v[1::2],n)
    actual([1,4],[3,7],5)
    print("canonical splits", len(CANONICAL_SETS)+1)
    print("case N |U| M integral_U_X integral_U_excess strict_length")
    for n in range(6,21,2):
        m = n//2
        g = range(1,m+1)
        answer = actual(g,range(m+1,n),n)
        check(answer[-1] == 0, "consecutive")
        if n in (8,12,20):
            print("consecutive",n,*answer)
        if n <= 10:
            L = n*lcm(*g)
            values = actual(g,[L*i for i in range(1,m)],n)
            p,mass,u,e,z = values
            check(u == p*mass and e == 0 and z == p*(1-mass), "scaled grid")
            print("lcm grid",n,*values)
    n = 6
    p,mass,u,e,z = actual([1,2,3],[n**4,2*n**4],n)
    check(e == 0 and abs(u-p*mass) <= Fraction(2*3**2,n**4), "quartic")
    print("quartic grid",n,p,mass,u,e,z)
    print("large denominators",10,*actual([101*i for i in range(1,6)],[1,3,7,11],10))
    print("mixed scales",10,*actual([11*i for i in range(1,6)],[1,3,127,331],10))


def asymmetric():
    v = [2,3,4,6,8,9,12]
    n = 17
    profiles = {i:(1+(i%4),1+(i%3)) for i in v}
    profiles[2] = (1,3)
    profiles[4] = (3,1)
    profiles[6] = (0,2)
    k = elected(v,n,profiles)
    split = sum(1 for z,side in k if side==1 and (z,-1) in k and
                k[z,1][1] != k[z,-1][1])
    check(split > 0, "different winners")
    endpoints = {Fraction(0),Fraction(1)}
    for i in v:
        for j in range(i):
            for sign,c in zip((-1,1),profiles[i]):
                endpoints.add(Fraction(j*n+sign*c,i*n)%1)
            endpoints.add(Fraction(j,i))
    points = sorted(endpoints)
    for a,b in zip(points,points[1:]):
        t = Fraction(a+b,2)
        counted = {Fraction(j,i)%1 for i in v for j in range(i+1)
                   if -profiles[i][0] < (i*t-j)*n < profiles[i][1]}
        selected = {z for (z,s),(d,_) in k.items()
                    if any(0 < s*(t-z-h) < d for h in (-1,0,1))}
        check(counted == selected, "signed centers")
    print("two-sided election, different winners",split,"open cells",len(points)-1)


def pair_check():
    n = 17
    tests = active = 0
    for v in range(1,13):
        for w in range(1,13):
            g = gcd(v,w)
            a,b = v//g,w//g
            for t in (-2,-1,0,1,2):
                lo,hi = Fraction(t,n*v),Fraction(2*t+1,2*n*v)
                L,H = Fraction(-1,n*w),Fraction(1,n*w)
                def intersect(d):
                    return max(0,min(hi,H+d)-max(lo,L+d))
                raw = Fraction(0)
                for j in range(v):
                    if gcd(j,v)>2:
                        continue
                    for k in range(-w,2*w):
                        if gcd(k,w)>3:
                            continue
                        d = Fraction(k,w)-Fraction(j,v)
                        if d:
                            raw += intersect(d)
                mesh = Fraction(0)
                for h in range(-10,11):
                    if not h:
                        continue
                    # a k - b j = h, vary over a single simultaneous period.
                    j0 = next(j for j in range(a) if (h+b*j)%a == 0)
                    k0 = (h+b*j0)//a
                    z = sum(gcd(j0+a*i,v)<=2 and gcd(k0+b*i,w)<=3 for i in range(g))
                    mesh += z*intersect(Fraction(h,g*a*b))
                check(raw == mesh, (v,w,t,raw,mesh))
                tests += 1
                active += int(raw>0)
    print("marked signed pair checks",tests,"positive",active)


def reciprocal():
    print("reciprocal N G occupancy raw_adjacent retained_adjacent signed_contacts")
    for n in range(2,7):
        B = range(n+1,2*n+1)
        G = lcm(*B)
        counts = [sum(j%b==0 for b in B) for j in range(G)]
        pairs = list(zip(counts,counts[1:]+counts[:1]))
        raw = Fraction(sum(x*y for x,y in pairs),G)
        merged = Fraction(sum(x*y>0 for x,y in pairs),G)
        mass = Fraction(sum(x>0 for x in counts),G)
        check(raw == sum(Fraction(1,b*c) for b in B for c in B if gcd(b,c)==1),
              "displacement one")
        signed = sum(Fraction(1,b*c) for b in B if b%2==0 for c in B if c%2 and gcd(b,c)==1)
        check(signed == Fraction(sum(sum(j%b==0 for b in B if b%2==0)*
                                     sum((j+1)%c==0 for c in B if c%2) for j in range(G)),G),
              "opposite marks")
        check(merged <= raw and merged <= mass, "retention")
        print(n,G,mass,raw,merged,signed)



def determinant():
    """Check the relative determinant expansion on an entire period, including zero."""
    tested = pos = neg = 0
    for v in range(1,19):
        for w in range(1,19):
            g = gcd(v,w)
            a, b, period = v//g,w//g,lcm(v,w)
            divisors = [i for i in range(1,period+1) if period%i == 0]
            for u,z in [(1,1),(2,3),(5,4),(v,w)]:
                p = Counter()
                for j in range(v):
                    for k in range(w):
                        if gcd(j,v) <= u and gcd(k,w) <= z:
                            p[(a*k-b*j)%period] += Fraction(1,g)
                coeff = {}
                for d in divisors:
                    coeff[d] = p[d%period] - sum(c for t,c in coeff.items() if d%t==0)
                    pos += int(coeff[d]>0)
                    neg += int(coeff[d]<0)
                for i in range(period):
                    check(sum(c for t,c in coeff.items() if i%t==0) == p[i],
                          ("coefficient",v,w,i))
                product = Fraction(sum(gcd(j,v)<=u for j in range(v)),v)*Fraction(
                    sum(gcd(k,w)<=z for k in range(w)),w)
                check(sum(c*Fraction(1,t) for t,c in coeff.items()) == product,
                      ("independent mean",v,w))
                tested += 1
    print("determinant periods",tested,"positive coefficients",pos,"negative",neg)


def rectangle():
    # Use unnormalized integer coordinates with q in [1,K], p in [1,J].
    # J,K rescale the bound for the maximum residual by their product.
    J,K = 11,13
    checks = 0
    for n in (-2,-1,1,2):
        def residual(p,q):
            return (p*p%7-3)*q+(q*q*q%11-5)*p-n
        for p in range(1,J):
            for r in range(p+1,J+1):
                for q in range(1,K):
                    for t in range(q+1,K+1):
                        u,v,w,z = residual(p,q),residual(r,q),residual(p,t),residual(r,t)
                        alt = r*t*u - p*t*v - r*q*w + p*q*z
                        check(alt == -n*(r-p)*(t-q), "four coefficients")
                        check(0 < abs(alt) <= 4*J*K*max(map(abs,(u,v,w,z))),
                              "nonzero displacement")
                        checks += 1
    print("four-corner cancellations",checks)


def large_denominator_failure():
    primes = [17,19,23,29]
    G = lcm(*primes)
    count = sum(any(j%p==0 for p in primes) for j in range(G))
    expected = G
    for p in primes:
        expected = expected//p*(p-1)
    check(G-count == expected, "prime occupancy")
    print("many-label obstruction, prime cell occupancy",Fraction(count,G))


def primitive_grid_coincidence():
    checks = 0
    short = long = 0
    for n in (8,11,14):
        for m in (n//2-1,n//2,n//2+1):
            for g in (1,2,6,15,47):
                grid = elected(range(g,(m+1)*g,g),n)
                for v in range(1,55):
                    a,b = v//gcd(v,g),g//gcd(v,g)
                    for i in range(v):
                        z = Fraction(i,v)
                        d = gcd(i,a)
                        q = a//d
                        expected = Fraction(0)
                        if q <= m:
                            expected = min(1,Fraction(d,b))
                            short += int(d<b)
                            long += int(d>b)
                        entry = grid.get((z,1))
                        actual_fraction = 0 if entry is None else min(1,entry[0]*n*v)
                        check(actual_fraction == expected, ("common length",g,m,v,i))
                        checks += 1
    print("individual primitive coincidences tested",checks,"shorter grid",short,"longer grid",long)


def shifted_entries():
    """Check the exact length of a terminal strip leading into a distinct interval."""
    tested = active = many_lifts = 0
    n = 11
    for v in range(1,13):
        for w in range(1,13):
            G = gcd(v,w)
            a,b = v//G,w//G
            for eps in (Fraction(1,9), Fraction(1,2), Fraction(5,6)):
                delta = Fraction(eps,n*v)
                R,S = Fraction(1,n*v),Fraction(1,n*w)
                m = min(delta,2*S)
                allowed_lo = R-delta+max(S,delta-S)
                allowed_hi = R+delta+S
                check(allowed_hi-allowed_lo == delta+m, "entry window")
                exact = Fraction(0)
                for i in range(v):
                    for j in range(-w,2*w):
                        gap = Fraction(j,w)-Fraction(i,v)
                        if not gap:
                            continue
                        # Initially t in the old terminal strip and before the new left end.
                        left = max(R-delta,gap-S-delta)
                        right = min(R,gap-S,gap+S-delta)
                        if left < right:
                            check(allowed_lo < gap < allowed_hi and max(a,b)*3 >= n,
                                  "positive gap and reduced height")
                            exact += right-left
                            active += 1
                            many_lifts += int(G>1)
                check(exact <= G*m+v*w*(delta+m)*m, "entry cost")
                tested += 1
    print("exit-entry bounds",tested,"active center pairs",active,"with common factor",many_lifts)


def reduced_sum():
    checked = packed = 0
    for n in (6,8,10):
        for core in combinations(range(1,n+3),n//2):
            law = hist(elected(core,n),{})
            pairs = sum(a*(a-1)*p for (a,b),p in law.items())
            bad = sum(v+w>n*gcd(v,w) for v in core for w in core)
            check(pairs <= Fraction(4*bad,n*n), ("sum bound",core))
            checked += 1
            packed += int(bad==0)
    print("reduced-sum packing tests",checked,"zero exceptional pairs",packed)


if True:
    reciprocal()
    races()
    asymmetric()
    pair_check()
    determinant()
    rectangle()
    large_denominator_failure()
    primitive_grid_coincidence()
    shifted_entries()
    reduced_sum()
