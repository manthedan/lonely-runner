"""Exact checks for the exterior two-prime argument. Run from the pinned project root."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle as O


def check(ok, *data):
    if not ok:
        raise ValueError(data)


def v2(x):
    return (x & -x).bit_length() - 1


def saturation_cost(w, r, steps, use_extra):
    # Sprint 4 near-unit finite models, X_i=i, Y_j=-j-1.
    rows = []
    for d in steps:
        for k in range(d, w-d):
            if gcd(k+r, d) == 1:
                row = [k-d, k, k+d]
                if use_extra:
                    row.extend([-2*k-j-1 for j in (-d, 0, d)])
                rows.append(row)
    rows.sort(key=max)
    masks = {v:sum(1 << i for i, e in enumerate(rows) if v in e) for e in rows for v in e}

    @lru_cache(None)
    def cost(left):
        if not left:
            return 0
        row = rows[(left & -left).bit_length()-1]
        return 1 + min(cost(left & ~masks[v]) for v in row)

    return cost((1 << len(rows))-1)


def controls():
    check(O.verify_g2_barrier_exact() and O.verify_f_kill_mass() and O.verify_239_240_exact())
    check(O.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for V, n in O.CANONICAL_SETS.values():
        check(len(set(V)) == n and 0 <= O.exact_p_N(V, n) <= 1)
    for w, r, D, expect in [(30, 0, (1, 3, 4, 5), (13, 13)), (21, 5, (1, 3, 7), (8, 9))]:
        check(tuple(saturation_cost(w, r, D, m) for m in (True,False)) == expect)
    print("PASS oracle canonical, 1347, G2, F_KILL, 239/240 and near-unit costs (13,13), (8,9)")
    samples = [(22, [1,4,5,6,7,16,25,29,*range(34,48)], 'n22')]
    samples += [(3*m, [*range(1,m),*range(4*m+1,6*m+1)], '3m') for m in range(1,5)]
    samples += [(n, [k*j for j in range(1,n+1)], 'grid') for n in (12,22) for k in (1,2)]
    samples += [(74, [*range(1,70),71,72,73,140], 'tight')]
    for n, V, name in samples:
        check(len(set(V)) == len(V) and max(V) <= 9*n//4)
        miss = [0]*5
        for q in range(1,3*n):
            for a in range(q):
                if gcd(a,q) != 1:
                    continue
                gap = min(min(a*v%q,-a*v%q) for v in V)
                if q <= 2*n:
                    miss[int(q>n)] += int(n*gap >= q)
                if q not in (n,2*n):
                    miss[4] += int(n*gap > q)
                if q <= n:
                    for j in (1,3):
                        b = j*n*a+1
                        z = j*n*q
                        shifted = min(min(b*v%z,-b*v%z) for v in V)
                        miss[2+j//2] += int(n*shifted >= z)
        p = O.exact_p_N(V,n)
        print(name,n,len(V),"P1 P2 S1 S3 ordinary",*miss,"p",p)
        if name in ('grid','tight'):
            check(p == 0 and miss[4] == 0)
        if name in ('grid','n22','3m'):
            check(miss[:3] == [0,0,0])
        if name == '3m':
            check(miss[3] == (1,1,3,3)[n//3-1])
        if name == 'tight':
            check(O.exact_L(V)[0] == F(1,n))


H = 20000
UNIT = 20000
SCALE = 10**16
PRIMES = [p for p in range(3,H+1,2) if all(p % i for i in range(2,isqrt(p)+1))]
LAST = 251


def threshold(p, denom):
    # (sT+T^2/2)/(1-s-T) <= 1/denom. Largest safe T in units of 1/UNIT.
    def ok(t):
        return denom*(2*UNIT*t+p*t*t) <= 2*UNIT*((p-1)*UNIT-p*t)

    lo, hi = 0, UNIT//10
    check(ok(lo) and not ok(hi))
    while hi-lo > 1:
        mid = (lo+hi)//2
        if ok(mid):
            lo = mid
        else:
            hi = mid
    return lo


def lower(denom, start, excluded=0):
    # Mixture over first divisor, rounding every term down in mass and up in loss.
    primes = [p for p in PRIMES if p>=start and p!=excluded]
    check(LAST in primes)
    size = threshold(LAST,denom)
    pdf = [SCALE] + [0]*(size-1)
    bound = {}
    for p in reversed(primes):
        if p<=LAST:
            t = threshold(p,denom)
            check(t<=size)
            bound[p] = sum(pdf[j]*max(0,H*(t-j)-UNIT)//(H*(t-j)) for j in range(t))
        jump = (UNIT+p-1)//p
        pdf = [((p-1)*a+(pdf[i-jump] if i>=jump else 0))//p for i,a in enumerate(pdf)]
    ans = bound[LAST]
    for p in reversed(primes):
        if p<LAST:
            ans = (bound[p]+(p-1)*ans)//p
    print("lower",denom,start,excluded,ans,SCALE)
    return F(ans,SCALE)


def two_fail(denom, b, c):
    # Probability of 5 and 7 hitting distinct outputs and each output failing
    # at the next prime, in the worst experiment where q is a unit.
    for p,t in [(5,b),(7,c)]:
        s,u = F(1,p),F(1,t)
        check(denom*(2*s*u+u*u)>2*(1-s-u), p,t)
    ps = [p for p in PRIMES if 11<=p<=b]
    a1 = prod(F(p-1,p) for p in ps)
    a2 = prod(F(p-1,p) for p in ps if p<=c)
    a12 = prod(F(p-1-int(p<=c),p) for p in ps)
    return F(6,35)*(1-a1-a2+a12)


def sieve():
    tail = F(1,10**6)
    u = lower(500,5)
    v = lower(1250,5)
    v5 = lower(1250,5,5)
    v7 = lower(1250,5,7)
    avoid5 = lower(1250,3,5)
    check(all(x>=F(b,10**6) for x,b in zip((u,v,v5,v7,avoid5),(775145,721644,815642,783957,644192))))
    check(F(2,3)*u-tail>F(31,60))
    avoid7 = lower(1250,3,7)
    avoid11 = lower(1250,3,11)
    unrestricted = lower(1250,3)
    for p0,answer,b in ((5,avoid5,644192),(7,avoid7,616374),(11,avoid11,593555),(13,unrestricted,561440)):
        check(answer>=F(b,10**6))
        check(F(p0-1,p0)*answer-tail>F(515,1000))
    p1 = two_fail(500,127,83)
    p2 = two_fail(1250,313,199)
    check(p1>F(38270,10**6) and p2>F(52917,10**6))
    print("two-failure lower in millionths",*(int(vv*10**6) for vv in (p1,p2)))
    check((3*u-2+p1)*F(1,3)-3*tail > F(121,1000))
    check((2*u-1)*F(1,3)-2*tail > F(183,1000))
    for p,a,g in ((5,v5,0),(7,v7,0),(11,v,p2)):
        print("p0",p,"triple lower in millionths",int(((3*a-2+g)*F(p-3,3*p)-3*tail)*10**6))
        check((3*a-2+g)*F(p-3,3*p)-3*tail > F(51,1000))
    check((2*v-1)*F(1,5)-2*tail>F(88,1000))
    print("PASS single, double and triple lower bounds")


def constants():
    a = F(1,4)
    tail = F(1,10**6)
    eps = F(1,10**5)
    check(tail*tail == F(1,10**12))
    check(eps*F(2,5)+tail < eps*F(3,5))
    # L^2 <= s^2 + 1/250 and bounds for L, L-s when s=1/3.
    check(F(1,9)+F(1,250) < F(2,5)**2)
    check(F(1,25)+F(1,250) < F(21,100)**2)
    check(F(1,9)+F(1,250) < (F(1,3)+F(21,100))**2)
    mean = F(2,3)*(F(5,12)-F(21,100))*F(100,79)
    for alpha,pair,triple,cap in [(F(31,60),F(183,1000),F(121,1000),F(1,400)+eps),
                                  (F(515,1000),F(88,1000),F(51,1000),F(1,1000)+eps)]:
        left = [F(1,64)*mean]
        for d0,d1 in [(F(1,16),F(7,128)),(F(7,128),F(3,64))]:
            left.append((2*d1-d0)*alpha*F(1,8))
        d1=F(3,64)
        L = (a-d1)*F(1,4)
        left.append((L+min(L,2*L-2*d1))*pair*F(1,4))
        right = []
        for d in (0,F(1,28),F(1,12),a):
            val = (2*alpha-1)*d*F(1,3)
            val += min(d,(a-d)*F(1,2))*pair*F(1,3)
            val += max(0,a-7*d)*triple*F(1,12)
            right.append(val)
        check(min(left+right)>cap, left,right,cap)
        print("contact cap",cap,"min left",min(left),"min right",min(right))


def slot_geometry():
    count = 0
    for n in range(4,213):
        for D in range(0,n//4+1):
            seen = set()
            for x in range(2,D+1,2):
                if v2(x)%2:
                    check(not seen.intersection([x,2*x]))
                    seen.update((x,2*x))
            for x in range(D+1,2*D+1):
                if v2(x)%2 and 8*x < 4*D+n:
                    check(not seen.intersection([x,2*x]))
                    seen.update((x,2*x))
            for x in range(2*D+1,n//4+1):
                if v2(x)%2 and 16*x<4*D+n:
                    check(not seen.intersection([2*x,4*x]))
                    seen.update((2*x,4*x))
            check(all(2*i < 2*n+D for i in seen))
            if 64*D<=3*n:
                seen = set()
                for h in range(1,D,2):
                    seen.update((2*h,h))
                    if (2*n-D-h)%2==0:
                        seen.add((2*n-D-h)//2)
                for h in range(2,n//8+1,2):
                    if n-4*D < 16*h and 8*h < n-4*D and (h%4==0 or h>2*D):
                        check(not seen.intersection([h,2*h]))
                        seen.update((h,2*h))
            count += 1
    print("slot geometry",count,"finite n,D checks")


def folded(n,V,q):
    # Test exact shifted intervals directly, plus coprime cancellation and sign.
    D = q-2*n
    check(0 < 4*D < n and q%2 and q not in V and max(V)<=9*n//4)
    slots = [h for h in range(1,q//2+1) if gcd(h,q)==1]
    z = {h:sum(int(w in V) for w in (h,q-h,q+h)) for h in slots}
    R = {}
    failures = 0
    negatives = 0
    for h in slots:
        x = min(2*h,q-2*h)
        R[x]=max(0,z[x]-1)-int(z[h]==0)
        cover = []
        inv = pow(h,-1,q)
        for v in V:
            for w in (-v,v):
                j = inv*w%q
                if j*n <= q+abs(w):
                    ends = (F(-q-j*n,w),F(q-j*n,w))
                    cover.append((min(ends),max(ends)))
        end = F(-1)
        for lo,hi in sorted(cover):
            if lo<=end:
                end=max(end,hi)
        if end<1:
            failures+=1
        elif R[x]<0:
            negatives+=1
            check((x%2==0 and x<=2*D) or (x%2==1 and x<=D and x in V))
    check(len(R)==len(slots))
    mass = sum(gcd(w,q)==1 for w in V)
    check(sum(R.values())==mass-len(slots))
    A = [x for x in slots if x%2==0 and x<=D]
    J = [x for x in slots if x%2==0 and D<x<=2*D]
    B = sum(max(0,z[x]-1) for x in J)
    head = sum(z[x] for x in A)
    ODD = [x for x in slots if x%2 and x<=D]
    check(sum(R[x] for x in A+J)==head-len(A)+B-sum(z[x]==0 for x in ODD))
    check(head+B+sum(max(0,R[x]) for x in slots if x>2*D)
          <= mass-len(slots)+len(A)+len(ODD)+failures)
    return failures, negatives


def signs():
    # All pure/omitted words in the disjoint charges.
    for u,v,s,t,w in product(range(2),repeat=5):
        if u+v>=1:
            check(u+v*t>=t)
            check(u*s+v*t>=s*t)
            # u and v are the two low bits at 2h and 4h, s,t,w the reflections.
            check(max(0,u*t-(1-s))+max(0,v*w-(1-t))>=s*t*w)
    trials=fail=neg=0
    for n in range(9,44):
        for q in range(2*n+1,(9*n+3)//4,2):
            for speeds in (range(1,n+1),range(2,2*n+1,2),range(1,n,2),range(1,n//2+1),
                           range(n+1,2*n+1),[x for x in range(1,9*n//4+1) if (x*x+n*x+3)%11<5]):
                bits=set(speeds)-{q}
                if not bits:
                    continue
                j,k=folded(n,bits,q)
                fail+=j
                neg+=k
                trials+=1
    check(neg*fail>0)
    print("direct shifted sign trials, clear slots, covered negatives",trials,fail,neg)


if __name__ == '__main__':
    controls()
    signs()
    slot_geometry()
    sieve()
    constants()
