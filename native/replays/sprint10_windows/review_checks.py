"""Exact hostile controls for interval lifts, window masks and determinant counts."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import (CANONICAL_SETS, dist_to_int, exact_p_N,
                           exact_k_eff, euler_phi)


def need(ok, *data):
    if not ok:
        raise ValueError(data)


def election(V):
    earlier = []
    for v in sorted(V):
        for j in range(v):
            if all((j*w) % v for w in earlier):
                yield v, j
        earlier.append(v)


def pieces(n, rows):
    """Open cells for any list of elections and offsets, preserving real lifts."""
    events = defaultdict(list)
    events[Q(0)] = []
    events[Q(1)] = []
    for row, (elected, shift) in enumerate(rows):
        offset = shift // 1
        for v, j in elected:
            for r in range(offset-1, offset+3):
                i = j + v*r
                c = Q(i,v)-shift
                a = max(Q(0), c-Q(1,n*v))
                b = min(Q(1), c+Q(1,n*v))
                if b > a:
                    events[a].append((row, (v,i), True))
                    events[b].append((row, (v,i), False))
    active = [set() for _ in rows]
    times = sorted(events)
    for a,b in zip(times, times[1:]):
        for row, key, start in events[a]:
            if start:
                active[row].add(key)
            else:
                active[row].remove(key)
        yield a,b,active


def ledger(V,n,shifts):
    elected = list(election(V))
    need(len({Q(j,v) for v,j in elected}) == len(elected))
    m = sum(Q(2,n*v) for v,j in elected)
    need(m == Q(2,n)*exact_k_eff(V))
    p = exact_p_N(V,n)
    ties = wrap = 0
    for u in shifts:
        loss = miss = Q(0)
        for a,b,(L,R) in pieces(n,[(elected,Q(0)),(elected,u)]):
            k = len(L ^ R)
            x,y = len(L),len(R)
            # The odd counts are a nonconsecutive positive set.
            need(len(L-R) <= k*(k-1)+(x%2 == 0)+(y%2 == 0))
            if k == 1:
                need(abs(x-y) == 1)
            if u >= 1:
                need(not L.intersection(R))
                wrap += int(x and x == y)
            else:
                ties += int(x == y == 1 and k == 2)
            loss += (b-a)*len(L-R)
            miss += (b-a)*(x == 0)
        need(miss == p)
        need(loss == sum(min(u,Q(2,n*v)) for v,j in elected))
    return ties,wrap


def terminal():
    ties = wrap = 0
    for V,n in CANONICAL_SETS.values():
        t,w = ledger(V,n,[Q(1,3*n*n),Q(1),Q(7,5)])
        ties += t
        wrap += w
    need(ties and wrap)
    print("Oracle lists",len(CANONICAL_SETS),"single-for-single cells",ties,
          "equal positive count cells after a full turn or more",wrap)
    checked = 0
    for n in range(4,34):
        E = list(election(range(1,n)))
        mass = Counter()
        for a,b,(L,) in pieces(n,[(E,Q(0))]):
            need(1 <= len(L) <= 2)
            if len(L) == 1:
                continue
            for q,j in L:
                for sign in (-1,1):
                    for tail in (Q(1,2),Q(1,3)):
                        end = Q(j,q)+Q(sign,n*q)
                        inner = end-Q(2*sign,n*q)*tail
                        mass[q,(j*sign)%q,tail] += max(0,min(max(end,inner),b)-max(min(end,inner),a))
        bare = Q(0)
        for q,j in E:
            candidate = [r for r in range(n-q,n) if (j*r+1)%q == 0]
            need(len(candidate) == 1)
            r, = candidate
            d = Q(q+r-n,r)
            if d == 0:
                bare += Q(2,n*q)
            for tail in (Q(1,2),Q(1,3)):
                need(mass[q,j,tail]*n*q == 2*min(2*tail,d),n,q,j,tail)
            checked += 1
        need(bare == sum(Q(2,n*q) for q in range(1,n) if gcd(q,n) == 1))
    print("Ladder centers, both signs, terminal fractions 1/2 and 1/3",checked)


def controls():
    for n in range(6,22,2):
        m = n//2
        prefix = list(election(range(1,m+1)))
        upper = list(election(range(m+1,n)))
        paid = Q(0)
        for a,b,(U,S) in pieces(n,[(upper,Q(0)),(prefix,Q(0))]):
            if not U:
                need(len(S) == 1)
                paid += b-a
        need(paid >= Q(1,18))
        # On the two scaled grids use a periodic antiderivative in the fast coordinate.
        outer = list(election(range(1,m)))
        gaps = [(a,b) for a,b,(L,) in pieces(n,[(prefix,Q(0))]) if not L]
        holes = []
        for a,b,(L,) in pieces(n,[(outer,Q(0))]):
            need(len(L) <= 1)
            if not L:
                holes.append((a,b))
        s = exact_p_N(list(range(1,m)),n)
        f = sum(b-a for a,b in gaps)
        def antiderivative(z):
            r = z//1
            return r*s+sum(max(0,min(b,z-r)-a) for a,b in holes)
        for scale in (n*lcm(*range(1,m+1)),n**4):
            joint = Q(1,scale)*sum(antiderivative(scale*b)-antiderivative(scale*a) for a,b in gaps)
            need(joint > 0)
            need(abs(joint-f*s) <= Q(len(gaps),scale))
            if scale != n**4:
                need(joint == f*s)
    print("Upper-half boundary and both scales for even N from 6 through 20 passed")


@lru_cache(None)
def primes(n):
    return tuple(p for p in range(2,n+1) if n%p == 0 and euler_phi(p) == p-1)


@lru_cache(None)
def masks(v):
    ds = [d for d in range(1,v+1) if v%d == 0]
    return tuple(tuple(int(gcd(i,v) in M) for i in range(v))
                 for j in range(1,1<<len(ds))
                 for M in [{d for k,d in enumerate(ds) if j & (1<<k)}]
                 if all(d%x or x in M for d in M for x in ds))


@lru_cache(None)
def cap(F,a,k):
    # Average after clamping the gcd at primes of a to the values in (a,k).
    v = len(F)
    y = v
    for p in primes(a):
        while y%p == 0:
            y //= p
    return Q(sum(F[(gcd(j,y)*gcd(a,k))%v] for j in range(y)),y)


def lifts():
    total = zero = product_checks = 0
    for g in (1,2,3,4,6,10,12):
        for q in range(2,10):
            w = g*q
            for P in (2,5):
                pg = prod(p for p in primes(g) if p <= P)
                G = tuple(int(gcd(b,pg*q) == 1) for b in range(w))
                D = prod(p for p in primes(pg) if q%p)
                beta = Q(euler_phi(q),q)*Q(euler_phi(D),D)
                need(sum(G) == w*beta)
                for v in (1,2,4,6,8,9,10,12,15,18,24):
                    h0 = gcd(g,v)
                    A,B = v//h0,g//h0
                    h = gcd(A,q)
                    d = gcd(v,w)
                    a,c = v//d,w//d
                    need(a*h == A and c*h == B*q)
                    for k in (-3,-1,0,1,2,5):
                        # k is the signed displacement divided by h.
                        sol = [(b,(a*b+k)//c) for b in range(w) if (a*b+k)%c == 0]
                        need(len(sol) == d)
                        for F in masks(v):
                            alpha = Q(sum(F),v)
                            hits = sum(G[b]*F[j%v] for b,j in sol)
                            direct = sum(G[b]*F[((A*b+k*h)//(B*q))%v]
                                         for b in range(w) if (A*b+k*h)%(B*q) == 0)
                            need(hits == direct)
                            need(Q(hits,sum(G)) == Q(h,B*q)*Q(hits,d)*Q(1,beta))
                            total += 1
                            if k == 0:
                                if hits:
                                    need(A%q == 0 and gcd(B,pg*q) == 1)
                                    need(Q(hits,sum(G))*beta*B <= alpha)
                                    zero += 1
                                continue
                            H = prod(Q(p,p-1)**2 for p in primes(abs(k)) if (a*c)%p)
                            cf,cg = cap(F,a,k),cap(G,c,k)
                            need(Q(hits,d) <= H*cf*cg)
                            need(cf*cg*Q(euler_phi(a*c),a*c) <= alpha*beta)
                            product_checks += 1
    print("Masked lift cases",total,"nonzero product bounds",product_checks,
          "positive central cases",zero)


def stress():
    for n,g,q,b,v in ((64,521,8,521,8),(128,4099,8,4099,8),(64,6,9,23,68)):
        lo,hi = [Q(n*b+z,n*g*q) for z in (Q(5,4),Q(3,2))]
        need(gcd(b,q*prod(p for p in primes(g) if p <= (n//8)**3)) == 1)
        for i in range(1,n//2+1):
            a,c = lo*g*i,hi*g*i
            need(a//1 == c//1 and dist_to_int(a)*n > 1 and dist_to_int(c)*n > 1)
        j = (lo*v+Q(1,2))//1
        need(max(abs(lo*v-j),abs(hi*v-j))*n <= 1)
        if g > 500:
            need(g > (n//8)**3 and j*g*q == b*v)
        else:
            spans = [b1 for b1 in range(g*q) if gcd(b1,g*q) == 1 and
                     dist_to_int(Q((n*b1+Q(5,4))*v,n*g*q))*n <= 1]
            need(spans == [23] and j == 29 and gcd(j,v) == 1)
            need(euler_phi(v)*2 < v)
    print("Two surviving central spans at large prime denominators and a biased noncentral lift passed")



def match(mass):
    # Exact finite transportation between adjacent nonempty configurations.
    residual = defaultdict(Counter)
    s,t = "source","target"
    def arc(a,b,x):
        residual[a][b] = x
        residual[b][a] = Q(0)
    for state,weight in mass.items():
        if len(state)%2:
            arc(s,state,weight)
        else:
            arc(state,t,weight)
        for label in state:
            sub = state-{label}
            if sub and sub in mass:
                odd,even = (state,sub) if len(state)%2 else (sub,state)
                arc(odd,even,Q(2))
    flow = Q(0)
    while True:
        prev = {s:None}
        queue = [s]
        for a in queue:
            for b,w in residual[a].items():
                if b not in prev and w > 0:
                    prev[b] = a
                    queue.append(b)
        if t not in prev:
            break
        path = []
        b = t
        while b != s:
            path.append((prev[b],b))
            b = prev[b]
        push = min(residual[a][b] for a,b in path)
        flow += push
        for a,b in path:
            residual[a][b] -= push
            residual[b][a] += push
    cover = {state for state in mass if (state in prev) != bool(len(state)%2)}
    need(sum(mass[state] for state in cover) == flow)
    for state in mass:
        for label in state:
            sub = state-{label}
            if sub and sub in mass:
                need(state in cover or sub in cover)
    return flow


def configs():
    gap = 0
    for n in range(6,31):
        first = list(election(range(1,n//2+1)))
        last = list(election(range(n//2+1,n)))
        for core,extra in ((first,last),(last,first)):
            mass = Counter()
            for a,b,(L,R) in pieces(n,[(core,Q(0)),(extra,Q(0))]):
                if L:
                    continue
                ids = frozenset((v,j%v) for v,j in R)
                need(1 <= len(ids) <= 2)
                mass[ids] += b-a
            f = match(mass)
            coarse = min(sum(w for A,w in mass.items() if len(A) == x) for x in (1,2))
            need(f <= coarse)
            if core is first:
                if n in (8,12,24):
                    print("Half-grid ladder N",n,"matched",f,"count-only cap",coarse)
                need(f > 0,n)
                gap += int(f < coarse)
            else:
                need(f == 0)
    need(gap)
    print("Half-grid cases with strict loss on keeping identities",gap,"of 25")



def single_change(n,core,V,h):
    # Integral of 1_{F(t),F(t+u),K=1} on the exact strip h <= u <= 2h.
    need(0 < 2*h < 1)
    cells = [(a,b,frozenset(R)) for a,b,(L,R) in pieces(
        n,[(list(election(core)),Q(0)),(list(election(V)),Q(0))]) if not L]
    ans = Counter()
    pos = 0
    lifted = cells+[(a+1,b+1,frozenset((v,j+v) for v,j in S)) for a,b,S in cells]
    for a,b,U in cells:
        while pos < len(lifted) and lifted[pos][1] <= a+h:
            pos += 1
        i = pos
        while i < len(lifted):
            c,d,W = lifted[i]
            if c >= b+2*h:
                break
            if len(U ^ W) == 1:
                def twice(z):
                    return (max(z+b-c,0)**2-max(z+a-c,0)**2
                            -max(z+b-d,0)**2+max(z+a-d,0)**2)
                weight = (twice(2*h)-twice(h))*Q(1,2*h)
                need(weight >= 0)
                ans[len(W)-len(U)] += weight
            i += 1
    need(ans[1] == ans[-1])
    return 2*ans[1]


def common():
    for n in (5,6):
        V = list(range(1,n))
        g = n*lcm(*V)
        core = list(range(1,n//2+1))
        u = exact_p_N(core,n)
        h = Q(1,g)
        full = single_change(n,[],V,h)
        joint = single_change(n,[g*v for v in core],V,h)
        need(joint == u*u*full and joint > 0,n,full,joint,u)
        print("Aligned two-time strip",n,g,"unconditional",full,"both grid clear",joint)
    for n in (8,12,24):
        lo = list(range(1,n//2+1))
        hi = list(range(n//2+1,n))
        h = Q(1,4*n*n)
        z = single_change(n,lo,hi,h)
        need(z > 0 and single_change(n,hi,lo,h) == 0)
        print("Half-grid P(K=1, both clear)",n,z,"reversed 0")


def calibration():
    for n in range(4,41):
        G = list(range(1,n//2+1))
        R = list(range(n//2+1,n))
        pairs = sum(gcd(q,r) == 1 for q in R for r in R)
        h = Q(1,2*n**3)
        measured = single_change(n,G,R,h)
        need(measured == 3*h*pairs,n,measured,pairs)
        h = Q(1,8*n*n)
        good = sum(gcd(q,r) == 1 and 4*min(n-q,n-r,q+r-n) >= n for q in R for r in R)
        need(3*h*good <= single_change(n,G,R,h) <= 3*h*pairs)
    print("Ladder exact strip law and two-sided bounds, N=4 through 40")



def projection():
    checked = 0
    for v in range(1,25):
        for F in masks(v):
            for g in (1,2,3,4,5,6,10,12,16,18,21,30,36,60):
                d = gcd(g,v)
                A = v//d
                row = [0]*A
                for j in range(v):
                    row[(g*j%v)//d] += F[j]
                top = row[1%A]
                need(euler_phi(A)*top <= sum(F))
                for b,x in enumerate(row):
                    need(x == row[gcd(b,A)%A])
                    need(all(y <= x for y in row[::gcd(b,A)]))
                bound = sum(2**len(primes(k)) for k in range(1,A+1) if A%k == 0)
                partial = [0]
                for x in row:
                    partial.append(partial[-1]+x*A-sum(F))
                need(max(partial)-min(partial) <= bound*top*A)
                checked += 1
    print("Downward projection and discrepancy",checked)
    for n in range(4,41):
        m=n//2
        V=n*lcm(*range(1,n))
        t = Q(1,m)+Q(1,2*V)+(Q(1,2*m*n) if n%2 else Q(0))
        need(dist_to_int(V*t) == Q(1,2))
        need(all(dist_to_int(i*t)*n > 1 for i in range(1,n) if i != m))
        ends=Counter()
        R=list(range(m+1,n))
        for v,j in election(R):
            for sign in (-1,1):
                e=Q(j*n+sign,n*v)%1
                need((V*e)%1 == 0)
                if all(dist_to_int(i*e)*n > 1 for i in range(1,m+1)):
                    ends[e]+=1
        need(all(x == 1 for x in ends.values()))
        need(len(ends) == 2*sum(gcd(q,r)==1 for q in R for r in R))
    print("Pure-grid endpoints, concealment by one extra speed and strict witnesses, N=4 through 40")



def splits():
    cases = 0
    for n in range(4,19):
        for m in range(1,n-1):
            core = list(range(1,m+1))
            other = list(range(m+1,n))
            W = Counter()
            for a,b,(G,R) in pieces(n,[(list(election(core)),Q(0)),(list(election(other)),Q(0))]):
                if not G:
                    need(len(R) in (1,2))
                    W[len(R)] += b-a
            one = sum(Q(2*(n-q),n*q*r) for q in other for r in range(n-q,n) if gcd(q,r)==1)
            pairs = [(q,r) for q in other for r in other if q+r > n and gcd(q,r)==1]
            two = sum(Q(q+r-n,n*q*r) for q,r in pairs)
            need(one == W[1] and two == W[2],n,m,W,one,two)
            h = Q(1,2*n**3)
            need(single_change(n,core,other,h) == 3*h*len(pairs))
            cases += 1
    print("All ladder prefix cuts through N=18 with nonempty core and remainder",cases)


if True:
    stress()
    terminal()
    controls()
    lifts()
    configs()
    common()
    calibration()
    projection()
    splits()
