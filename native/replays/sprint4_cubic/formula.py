"""Exact measure when any subset of the upper speeds is doubled."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd

def singleton(n,q):
    """Yield a mass and the only other replacement which can erase it."""
    d=n-q
    for w in range(d,2*d):
        if gcd(w,q)>1:
            continue
        z=None
        if q%2==1:
            j=1 if w%2 else 2
            y=(j*q+w)//2
            if n<2*y<2*n:
                z=y
        yield F(2*d-w,n*q*w),z

def pair(n,q,r):
    """For a coprime pair return the joint mass, its erasable part, and eraser."""
    lo=max(F(1,2),F(n-q,r))
    hi=min(F(1),F(2*n-q,2*r))
    scale=F(2,n*q)
    mass=scale*(hi-lo)
    a,b=1+q%2*(1-r%2),1+r%2*(1-q%2)
    # q even, r odd -> q+2r. q odd, r even -> 2q+r.
    w=(a*q+b*r)//2
    if w>=n:
        return mass,F(0),None
    overlap=scale*(min(hi,F(b*n+q,2*w))-max(lo,F(b*n-q,2*w)))
    return mass,overlap,w

def measure(n,D):
    """At most O(n |D|) arithmetic operations and no endpoint sort."""
    D=frozenset(D)
    if type(n)!=int or n<3 or any(type(z)!=int or not n<2*z<2*n for z in D):
        raise ValueError('D must be a subset of integers strictly between n/2 and n')
    s=F(0)
    for q in D:
        for mass,y in singleton(n,q):
            if y not in D:
                s+=mass
    for q,r in combinations(sorted(D),2):
        if gcd(q,r)==1:
            mass,lost,y=pair(n,q,r)
            s+=mass-(lost if y in D else 0)
    return s
