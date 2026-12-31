"""First stopping events, domination screen, and pair gains from actual residue counts."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd,prod
from bounds import I, P, masks, A, Y, B, D, after, logbox, up, prob, beta, lam, ordinary, need
half=F(1,2)
bands=((F(1,3),half,3),(F(1,7),F(1,3),1155))

@lru_cache(None)
def primes_of(n):
    return [p for p in P if n%p==0]

@lru_cache(None)
def even_cost(off,on,big):
    # Sample independent bits at all 4 primes, then overwrite the forced coordinates.
    law=Counter()
    for bits in masks:
        law[on*(bits//gcd(bits,off*on))]+=prob(bits)
    agg=0
    for s,weight in law.items():
        factor=F(big,beta(1,s))
        agg+=weight*min(2*after[k]*(F(A*factor,2))**k for k in D)
    return up(agg)

def even(m,u,v):
    if v==2:
        return F(0)
    on=gcd(1155,gcd(m,u))
    off=gcd(1155,m*u*v)//on
    big=prod((lam(p) for p in primes_of(u) if p>11),start=F(1))
    return even_cost(off,on,big)

@lru_cache(None)
def odd(m,u,v):
    p0=primes_of(v)[0]
    # Sum disjoint first stops directly. Later ordinary moments survive every stop.
    def upper(k):
        def moment(p):
            if gcd(m,u)%p==0:
                return lam(p)**k
            return 1 if (m*u*v)%p==0 else ordinary(p,k)
        rest=F(1)
        total=F(0)
        for p in [q for q in I if q<p0]+[p0]:
            stop=rest if p==p0 else (F(0) if m%p==0 else F(rest,p))
            rest-=stop
            length=p*logbox(lam(p))[1] if k==1 else lam(p)
            prefix=prod(lam(q)**k for q in P if q<p)
            suffix=prod(moment(q) for q in I if q>p)
            total+=stop*length*prefix*suffix
        need(rest==0,'stopping law')
        large=prod(lam(q)**k for q in primes_of(u) if q>11)
        return up(A**k*total*large*after[k])
    return upper(1),upper(2)

@lru_cache(None)
def data(t):
    ans=[]
    for j in range(1,t):
        a=F(j,t)
        if a.denominator==2:
            continue
        lo,hi=F(j-1,t),F(j+1,t)
        ans.append((a,a.numerator,a.denominator,lo,hi))
    return ans

def overlap(b,c,d,e):
    return max(0,min(c,e)-max(b,d))

def coarse(t):
    val=F(0)
    for a,u,v,lo,hi in data(t):
        width=overlap(lo,hi,half,1)
        z=width*even(u,u,v)
        if v%2:
            p=primes_of(v)[0]
            # Bound by support instead of the log moment, even in this second screen.
            inv=prod(lam(q) for q in P if q<=p or u%q==0)
            z+=width*A*D[1]*inv
            for l,h,r in bands:
                if gcd(v,r)==1:
                    z+=Y*overlap(lo,hi,l,h)+2*overlap(lo,hi,1-h,1-l)
        val+=F(z,u)
    return val

@lru_cache(None)
def packet(m):
    # All signed differences mod 2310 including the parity filter.
    hist=Counter()
    den=0
    for d in range(1,2311,2):
        if gcd(d,m)>1:
            continue
        den+=1
        s=gcd(m-d,1155)
        for l,h,r in bands:
            if gcd(d,r)==1:
                hist[l,h,s]+=1
    need(den==1155*beta(1,m))
    entries=[]
    for (l,h,s),count in hist.items():
        tax=sum((b-a)*beta(s,r) for a,b,r in bands)
        H=min(2,F(1,beta(1,s)))
        rate=max(1,F(tax,B))
        need(tax<=B*rate)
        entries.append((l,h,F(count*H,den),rate))
    return entries

@lru_cache(None)
def gain(m,t):
    def J(a,b):
        return logbox(F(b,a))[0]+F(1,b)-F(1,a)
    single=beta(m,15)*J(2,3)+beta(m,1155)*J(3,min(7,t))
    far=F(F(186,1000),beta(1,m))*Y*(J(2,t)-F(1,25))
    coupon=Counter()
    for l,h,amount,g in packet(m):
        coupon[g]+=amount*max(0,h-max(l,F(1,t)))
    return single,far,coupon

def corners():
    floor=F(259,1000)
    for m in masks:
        s,_,c=gain(m,7)
        ys=[0,Y]+[F(1,g) for g in c]
        need(min(s*y+sum(v*max(0,1-g*y) for g,v in c.items()) for y in ys)>floor,m)
        need(gain(m,18)[1]>floor,m)
    print('Large-t gains: all 16 masks, corners and far >259/1000')
