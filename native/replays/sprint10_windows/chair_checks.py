"""Exact terminal overlap masses and oriented contact checks."""
from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction as F
from math import gcd,prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import CANONICAL_SETS,exact_k_eff,exact_p_N,euler_phi


def check(ok,*x):
    if not ok:
        raise ValueError(x)


def census(V,n):
    centers={}
    for v in sorted(V):
        for i in range(v):
            centers.setdefault(F(i,v),v)
    jump=defaultdict(int)
    jump[0]+=0
    jump[1]+=0
    for c,v in centers.items():
        for off in (-1,0,1):
            lo=max(0,c+off-F(1,n*v))
            hi=min(1,c+off+F(1,n*v))
            if lo<hi:
                jump[lo]+=1
                jump[hi]-=1
    x=sorted(jump)
    past=[F(0)]
    active=0
    empty=F(0)
    excess=F(0)
    h=[]
    for a,b in zip(x,x[1:]):
        active+=jump[a]
        h.append(int(active>=2))
        past.append(past[-1]+h[-1]*(b-a))
        if active==0:
            empty+=b-a
        if active>=2:
            excess+=active*(b-a)
    check(empty==exact_p_N(V,n))
    m=sum((F(2,n*v) for v in centers.values()),F(0))
    check(m==F(2,n)*exact_k_eff(V))
    def area(t):
        q=t//1
        t-=q
        j=bisect_right(x,t)-1
        return q*past[-1]+past[j]+(t-x[j])*h[j]
    wings={}
    for c,v in centers.items():
        a=F(1,n*v)
        wings[c]=((area(c)-area(c-a))*n*v,(area(c+a)-area(c))*n*v)
    check(sum((F(1,n*centers[c])*(l+r) for c,(l,r) in wings.items()),F(0))==excess)
    return wings,empty,m


def ladders():
    cases=0
    for n in list(range(4,50))+[64,75,105,120]:
        V=list(range(1,n))
        W,p,m=census(V,n)
        check(p==0)
        masses=[]
        zero=F(0)
        for c,(left,right) in W.items():
            q=c.denominator
            a=c.numerator
            r=n-q+((-pow(a,-1,q)-n)%q)
            check(n-q<=r<n and (a*r+1)%q==0 and gcd(q,r)==1)
            check(right==F(q+r-n,r),n,c,q,r,right)
            check(left==W[(-c)%1][1])
            if not right:
                zero+=F(2,n*q)
            cases+=1
        check(zero==sum(F(2,n*q) for q in V if gcd(n,q)==1))
        for a in (0,1,2,4):
            f=F(a,16)
            L=sum((F(2,n*c.denominator) for c,(_,w) in W.items() if w<=f),F(0))
            direct=sum((F(2,n*q) for q in V for r in range(n-q,n)
                        if gcd(q,r)==1 and q+r-n<=r*f),F(0))
            check(L==direct,n,f)
            masses.append(L)
        if n in (12,24,48):
            print("Ladder",n,"mass",m,"bare right",zero,"bad at 1/16",masses[1])
    print("Ladder centers with both orientations",cases)


def windows():
    # Test every candidate inside fixed finite long windows, including lifts.
    total=0
    passed=0
    rejected=0
    for n,g in ((96,1),(96,15),(128,42),(192,30)):
        for q in range(2,n//12+1):
            for b in range(g*q):
                if gcd(b,g*q)!=1:
                    continue
                lo=F(b*4*n+5,4*n*g*q)
                hi=F(b*2*n+3,2*n*g*q)
                for i in range(1,3*n//5+1):
                    L=lo*(g*i)
                    H=hi*(g*i)
                    check(L-L//1>F(1,n) and H<L//1+1-F(1,n),n,g,q,b,i)
                for v in (1,2,3,5,7,11,g*q,2*g*q,g*q+1,8*g*q,8*g*q+1):
                    a=v//gcd(g,v)
                    d=g//gcd(g,v)
                    raw=F(v)*lo
                    j=(raw+F(1,2))//1
                    k=j*d*q-a*b
                    ok=abs(raw-j)<=F(1,n)
                    check(ok==(abs(4*n*k-5*a)<=4*d*q))
                    span=ok and abs(v*hi-j)<=F(1,n)
                    if span:
                        check(v<=8*g*q)
                        passed+=1
                    if ok and k==0:
                        check(a%q==0 and b%d==0)
                        rejected+=1
                    total+=1
    check(rejected==0)
    print("Window contacts",total,"spanners",passed,"zero displacement hits",rejected)


def boundary():
    # Full upper half as conditioning grid, with lower half active.
    for n in (12,24,36,48,64,96,120):
        G=list(range(n//2+1,n))
        R=list(range(1,n//2+1))
        k=sum(1 for q in range(1,n) if 4*q>n and 3*q<n)
        p=exact_p_N(G,n)
        check(p>=1-F(2*len(G),n)+F(2*k,3*n))
        check(exact_p_N(G+R,n)==0)
        check(1-exact_p_N(R,n)==F(2,n)*exact_k_eff(R))
        if n in (12,24):
            print("Upper half",n,"strict survivor length",p,"one outsider center a.e.")


def sieve():
    # Check the weighted window identity, including nontrivial D_q and
    # multiple reduced lifts of the same projected denominator.
    cases=0
    prime=(2,3,5,7,11)
    for g in (6,10,14,30,42,77,105):
        for P in (2,3,5):
            pg=prod(r for r in prime if g%r==0 and r<=P)
            seen=defaultdict(set)
            for q in range(2,17):
                D=prod(r for r in prime if pg%r==0 and q%r)
                nums=[b for b in range(g*q) if gcd(b,pg*q)==1]
                check(len(nums)*D==g*euler_phi(q)*euler_phi(D))
                for b in nums:
                    c=F(b,g*q)
                    check(q==c.denominator//gcd(c.denominator,g))
                    seen[c.denominator].add(c.numerator)
                for v in (1,2,3,5,7,15,22,27,39,55,83,90,175):
                    B=g//gcd(v,g)
                    A=v//gcd(v,g)
                    h=gcd(A,q)
                    J=gcd(D,B)
                    for k in range(-4,5):
                        actual=sum(1 for b in nums if (A*b+k)%(B*q)==0)
                        if actual:
                            check(k%h==0 and gcd(k,J)==1)
                            check(actual*B*euler_phi(q)*euler_phi(J)<=len(nums)*h*J)
                            if k==0:
                                check(A%q==0 and B%J==0 and J==1 and actual*B==len(nums))
                        cases+=1
            check(all(len(nums)==euler_phi(d) for d,nums in seen.items()))
    print("Lift congruence checks",cases)


def main():
    for V,n in CANONICAL_SETS.values():
        census(V,n)
    print("Canonical oracle checks",len(CANONICAL_SETS))
    ladders()
    windows()
    boundary()
    sieve()


if True:
    main()
