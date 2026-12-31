"""Strip prices for a perturbed arithmetic progression."""
from fractions import Fraction as F
from math import gcd

def check(ok,*why):
    if not ok:
        raise ValueError(why)

def data(n,g,V):
    check(type(n) is int and n>=3 and type(g) is int and g>=1)
    V=set(V)
    check(all(type(v) is int and v>0 for v in V))
    D=[q for q in range(1,n) if g*q not in V]
    W=sorted(V-set(range(g,g*n,g)))
    return D,W

def price(n,g,V):
    """Return the scale n² main term, split by omitted denominator."""
    V=set(V)
    D,W=data(n,g,V)
    total={}
    for q in D:
        d=n-q
        m=F(0)
        zero=[F(0) for _ in range(g)]
        # The U's here are a full set of lifts of one unit mod q.
        for j in range(g):
            U=1+j*q
            zero[j]=max([F(g*q,w) for w in V if (w*U)%(g*q)==0]+[F(0)])
        for a in range(d,n):
            if gcd(a,q)==1:
                m+=sum(max(0,F(d,a)-u) for u in zero)
        total[q]=F(2*n,g*q)*m
    return total

def unpaired(n,g,V):
    """A pairing must satisfy k(n-q)<n/2."""
    D,W=data(n,g,V)
    return [q for q in D if not any(w%(g*q)==0 and 2*w*(n-q)<n*g*q for w in W)]

def bounds(n,g,V):
    V=set(V)
    D,W=data(n,g,V)
    v=sum(price(n,g,V).values(),F(0))
    r=len(D)
    return v-12*r*len(W),v,v+2*r*(r-1)
