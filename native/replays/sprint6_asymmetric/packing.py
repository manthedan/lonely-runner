"""Disjoint answers at an inactive even pivot. Adapted from Sprint 6 evenmiddle.  One unit of length is n/24.
An event (a,b) denotes (a+b*d)/6.  Bin edges and all arithmetic are exact.
"""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache


def check(cond, *msg):
    if not cond:
        raise ValueError(msg)


def families(t):
    # Lower and upper events for the first point, list length, M-low guard.
    # P starts at h-d. M and T start at h.
    rules=[
        ([(162,0)],[(216,-3)],2,False),
        ([(144,0),(162,-3)],[(162,0)],2,True),
        ([(144,0),(162,-3)],[(288,-6),(324,-12)],3,False),
        ([(144,0),(162,-3),(324,-12)],[(288,-6)],2,False),
    ]
    if t:
        rules.append(([(324,-6)],[(432,-12)],1,False))
    return rules


def packed(rules,d,units):
    # Use r in (24,24+d). All coordinates scaled by 6*d.denominator.
    p,q=d.numerator,d.denominator
    width=6*p
    origin=144*q
    active=[]
    cuts={0,width}
    for lo,hi,n,guard in rules:
        a=max(x*q+y*p for x,y in lo)-origin
        b=min(x*q+y*p for x,y in hi)-origin
        if b<=a:
            continue
        check(a>=0 and b+(n-1)*width<=180*q,d,a,b,n)
        cuts.update((a%width,b%width))
        for k in range(a//width,(b-1)//width+1):
            active.append((k+n,k,a-k*width,b-k*width,guard))
    active.sort()
    boundaries=sorted(cuts)
    area=0
    for l,h in zip(boundaries,boundaries[1:]):
        for r in range(3):
            last=0
            for end,start,a,b,guard in active:
                if guard and units and (r+start)%3==0:
                    continue
                if start>=last and l>=a and h<=b:
                    area+=h-l
                    last=end
    return F(area,18*q)


def price(i,units):
    # For d<1 use M
    # on (27,35.5) at multiplicity two and P on (37.5,48) at three.
    if i==0:
        return F(31,4)
    rules=families(i>=12)
    endpoints={(144,0)}
    for lo,hi,n,guard in rules:
        endpoints.update(lo+hi)
    # Compare every pair mod d. Solve (a-c)=(e-b+6*k)*d.
    breaks={F(i),F(i+1)}
    for a,b in endpoints:
        for c,e in endpoints:
            if a<=c:
                continue
            for z in range((a-c)//(i+1)+1,(a-c-1)//i+1):
                if (z-e+b)%6==0:
                    breaks.add(F(a-c,z))
    return min(packed(rules,d,units) for d in breaks)


@lru_cache(None)
def prices(units):
    return [price(i,units) for i in range(16)]


M=4096
def ceildiv(a,b):
    return -((-a)//b)


@lru_cache(None)
def sieve():
    # Distribution upper bound on the p>=5 totient ratio.
    mass=10**25
    d=[0]*(M+1)
    d[-1]=mass
    square=F(1)
    for p in range(5,M,2):
        if any(p%q==0 for q in range(3,isqrt(p)+1,2)):
            continue
        square*=1+F(2*p-1,p*(p-1)**2)
        for j,m in enumerate(d):
            if m:
                z=ceildiv(m,p)
                d[j]-=z
                d[j*(p-1)//p]+=z
    check(sum(d)==mass and d[0]==0 and square*F(4096,4093)<F(13,10))
    check((64*4091)**64<3*(64*4091-4096)**64)
    for j in range(M):
        d[j+1]+=d[j]
    out=[0]
    for j in range(1,M+1):
        h=min(M,j*512//511)
        k=ceildiv((d[h]*65536+3*mass)*M,mass*65536)
        out.append(min(M,k,ceildiv(13*j*j,10*M)))
    check(all(a<=b for a,b in zip(out,out[1:])))
    return out


def cdf(z):
    check(z>=0)
    return F(sieve()[min(M,ceildiv(z.numerator*M,z.denominator))],M)
