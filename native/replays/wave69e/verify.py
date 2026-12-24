"""Wave 69E exact replay. The asymptotic arguments are in blueprint.md."""

from collections import defaultdict
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys


def require(condition, *info):
    if not condition:
        raise ValueError(info)


def smooth(limit):
    values = [1]
    for p in (2, 3, 5, 7):
        for v in values:
            if v*p <= limit:
                values.append(v*p)
    return sorted(values)


def stats(t):
    tau, mass = 1, t
    for p in (2, 3, 5, 7):
        if p != 2 and t % p == 0:
            mass = mass // p * (p-1)
        factor = 1
        while t % p == 0:
            factor += 1
            t //= p
        tau *= factor
    require(t == 1)
    return tau, F(mass,2)


def envelope():
    T = 10000
    S = smooth(40*T)
    band = [v for v in S if 40 <= v <= 80]
    require(band[0] == 40 and band[-1] == 80)
    require(all(10*b <= 11*a for a,b in zip(band,band[1:])))
    U = [v for v in S if v <= 40]
    tail = F(35,8)
    changes = defaultdict(F)
    count = 0
    for s in S:
        if s > T:
            break
        tail -= F(1,s)
        lower = mass = 0
        for u,up in zip(U,U[1:]):
            t = s*u
            divisors, price = stats(t)
            lower = max(lower, F(11*t,10), F(11*S[divisors-1],4))
            mass = max(mass, price)
            if lower < s*up:
                lo, hi = F(1,s*up), F(1,lower)
                changes[lo*mass] += F(1,mass)
                changes[hi*mass] -= F(1,mass)
                count += 1
    value = slope = last = F(0)
    peak = F(0)
    for z,delta in sorted(changes.items()):
        value += slope*(z-last)
        peak = max(peak, F(value,z))
        slope += delta
        last = z
    require(slope == 0)
    return count, peak, tail


def seed_certificate():
    count, peak, tail = envelope()
    require(count == 5050 and peak == F(122634618491117267,32520160641024000))
    require(peak <= F(19,5) and 0 < tail < F(1,60))
    require(F(19,5)+F(35,8)*tail < F(39,10))
    require(F(1,10)-F(1,132) < F(1,10)-F(1,200))
    price = F(18,1000)+F(8,35)*F(11,10)*F(39,10)*F(2001,2000)
    require(price == F(874179,875000) < 1)
    for t in smooth(300):
        divisors, cost = stats(t)
        require(divisors == sum(t % i == 0 for i in range(1,t+1)))
        require(2*cost == sum(gcd(i,2*t) == 1 for i in range(2*t)))
    return count, str(peak), str(price)


def unit_tests():
    checked = 0
    for G in (2,4,6,12):
        require(2*(G-1) <= 6*sum(gcd(j,G) == 1 for j in range(G)))
        for n in (8,17,29):
            for q in range(1,n+1):
                Q = G*q
                units = [a for a in range(Q) if gcd(a,Q) == 1]
                for v in range(1,20*(n-1)+1):
                    if v % Q == 0:
                        continue
                    hits = sum(n*min(v*a % Q, -v*a % Q) < Q for a in units)
                    require(hits <= (0 if v % G == 0 else 2*(G-1)), G,n,q,v)
                    checked += 1
    for n in (9,16,23,40,51):
        for q in range(1,10*n//11+1):
            Q = 2*q
            units = [a for a in range(Q) if gcd(a,Q) == 1]
            period = 11*n*Q
            for v in range(1,20*(n-1)+1):
                if v % Q == 0 and v < 11*Q:
                    continue
                hits = 0
                for a in units:
                    num = v*(11*n*a+1)
                    hits += min(num % period, -num % period) < 11*Q
                bound = 3 if v % 2 else (2 if v >= 2*n else 0)
                require(hits <= bound, n,q,v,hits,bound)
                checked += 1
    return checked


def overlap(left, right, radius):
    return max(0,min(right,radius)-max(left,-radius))


def lift_tests():
    # x lies in [1/8,3/8]. Direct lifts and projected congruences
    # are both integrated over the whole box, including all wraps.
    checks = lost = aliases = 0
    for n,g,u in ((7,6,5),(9,4,35),(11,15,4),(8,9,17),(8,1,19)):
        D, A = g//gcd(u,g), u//gcd(u,g)
        for q in range(2*n+1,3*n):
            for h in range(1,q):
                if gcd(h,q) != 1:
                    continue
                ell = pow(h,-1,q)
                for m in range(1,2*n+1):
                    d = gcd(m,D)
                    a,b,r = A*(m//d), D//d, m//d
                    v = u*m
                    full = 0
                    period = 8*n*n*g*q
                    for i in range(g):
                        left = v*(8*n*n*(i*q+ell)+q)
                        right = left+2*v*q
                        for j in range(left//period-1,right//period+2):
                            full += overlap(left-j*period,right-j*period,period//n)
                    direct = F(full,2*v*q*g)
                    projected = cut = rows = 0
                    width = 8*n*q*b
                    # k = a*ell-j*q. Independently enumerate all possible k.
                    limit = (width+3*a*q)//(8*n*n)+1
                    for k in range(-limit,limit+1):
                        if (a-k*h) % q:
                            continue
                        j = (a*ell-k)//q
                        require(a*ell-j*q == k, a,ell,q,k)
                        length = overlap(8*n*n*k+a*q,8*n*n*k+3*a*q,width)
                        projected += length
                        if gcd(j,r) <= 2:
                            cut += length
                        if k != 0 and gcd(k,r) <= 2:
                            rows += length
                        if length and k == 0:
                            aliases += 1
                    require(F(projected,2*a*q*b) == direct, n,g,u,q,h,m)
                    require(0 <= rows <= cut <= projected)
                    lost += rows < projected
                    checks += 1
    require(lost and aliases)
    return checks,lost,aliases


def variance_tests():
    # Piecewise linear box averages. A break occurs exactly when a
    # moving endpoint crosses an unsmoothed boundary on the circle.
    checks = 0
    for n,A,D,B in ((6,2,3,2),(7,3,4,2),(8,1,11,3),(5,19,1,2),(5,1,13,2)):
        for M in (range(1,2*n+1),range(1,2*n+1,3)):
            knots = {F(0),F(1)}
            centers = defaultdict(list)
            w = F(1,4*n*n)
            total = F(2*len(M),n)
            mean = F(0)
            for m in M:
                d = gcd(m,D)
                if d > B or m*B < n:
                    continue
                r = m//d
                a,b = A*r,D//d
                rad = F(b,a*n)
                for j in range(a):
                    if gcd(j,r) > B:
                        continue
                    mean += F(2,a*n)
                    centers[F(j,a)].append((rad,b))
                    for i in (-1,1):
                        for l in (-1,1):
                            knots.add((F(j,a)+i*w+l*rad) % 1)
            diag = max((sum(min(F(1,b),F(rad,w*b)) for rad,b in items)
                        for items in centers.values()),default=0)
            values = defaultdict(F)
            # Each center contributes a trapezoid. Use slope changes
            # at knots, then recover the periodic additive constant.
            for c,items in centers.items():
                for rad,b in items:
                    for sign in (-1,1):
                        values[(c+sign*(rad+w)) % 1] += F(1,2*w*b)
                        values[(c+sign*(rad-w)) % 1] -= F(1,2*w*b)
            slope = height = F(0)
            ordered = sorted(knots)
            for l,h in zip(ordered,ordered[1:]):
                slope += values[l]
                height += slope*(h-l)
            slope, current, first, second = -height,F(0),F(0),F(0)
            for l,h in zip(ordered,ordered[1:]):
                slope += values[l]
                end = current+slope*(h-l)
                first += F((current+end)*(h-l),2)
                second += F((current*current+current*end+end*end)*(h-l),3)
                current = end
            require(current == 0)
            integral_square = second-first*first+mean*mean
            require(integral_square <= total*total+diag*mean, n,A,D)
            checks += 1
    return checks


def oracle_controls():
    try:
        import oracle
    except ModuleNotFoundError as exc:
        if exc.name != 'oracle':
            raise
        native = Path(__file__).resolve().parent.parent.parent
        if not (native / 'oracle.py').is_file():
            print('SKIP oracle controls (oracle.py unavailable)')
            return
        sys.path.insert(0, str(native))
        import oracle

    require(oracle.verify_239_240_exact() and oracle.verify_f_kill_mass()
            and oracle.verify_g2_barrier_exact())
    for V,k in list(oracle.CANONICAL_SETS.values())+[([1,3,4,7],4)]:
        for G in (2,4,6,12):
            holes = sum(G*j not in V for j in range(1,k+1))
            require(holes == sum(v % G != 0 or v > G*k for v in V))
    require(oracle.exact_L([1,3,4,7])[0] == F(1,5))
    print('PASS oracle controls')


if __name__ == '__main__':
    oracle_controls()
    print('PASS envelope (intervals, peak, final charge)',seed_certificate())
    print('PASS unit tests',unit_tests())
    print('PASS lift tests (cases, losses, zero terms)',lift_tests())
    print('PASS center second moments',variance_tests())
