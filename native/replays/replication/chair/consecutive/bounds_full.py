"""Rational bounds on all contacts from a single altered speed."""
from fractions import Fraction as F
from math import gcd,prod
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'beyond'))
from bounds import logs,check

P0=3*5*7
PRIMES=tuple(p for p in range(11,114) if all(p%k for k in range(2,p)))
P1=prod(PRIMES)*P0

def coeff(t):
    a=F(1,6)+F(F(1,3)-F(1,t),2)
    b=logs(F(3,2))[0]-F(1,6)+F(logs(F(t,3))[0]+F(1,t)-F(1,3),2)
    return a,b

def rows(t):
    for j in range(1,t):
        g=gcd(j,t)
        u,v=j//g,t//g
        w=prod((F(p,p-1) for p in (3,5,7) if v%p),start=F(1))
        alpha=F(0) if gcd(P1,v)==1 else F(1,3) if gcd(P0,v)==1 else F(1,2)
        yield u,v,w,alpha,F(j,t),F(j-1,t),F(j+1,t)

def coarse(t):
    k=F(0)
    for u,v,w,alpha,a,L,U in rows(t):
        k+=F(w*max(0,U-max(L,F(1,2)))+max(0,min(U,F(1,2))-max(alpha,L)),u)
    return k

def length(y,a,b,c):
    # Integral from b to c of min(1-y,a y/(z-a)) where 1-y if z<=a.
    if b>=c or y==1:return F(0)
    if y==0:return max(F(0),min(c,a)-b)
    k=F(a,1-y)
    d=max(b,k)
    z=(1-y)*max(0,min(c,k)-b)
    if d<c:z+=a*y*logs(F(c-a,d-a))[1]
    return z

def upper(t,l,r):
    a0,b0=coeff(t)
    ans=-a0-b0*l
    for u,v,w,alpha,a,L,U in rows(t):
        if U<=alpha:continue
        # In the upper half the full single price replaces the protected price below the cap.
        dmin=min(1-r,F(l*a,1-a))
        b=max(F(1,2),L)
        if b<U:
            if l<1-a:
                z=length(r,a,b,U)+(r-l)*(U-b)
                ans+=F(w*z-dmin*(w*(U-b)-max(0,min(1-alpha,U)-b)),u)
            else:ans+=F((1-l)*max(0,min(1-alpha,U)-b),u)
        b=max(alpha,L)
        c=min(U,F(1,2))
        if c>b:
            z=length(r,a,b,c)+(r-l)*(c-b)
            ans+=F(z,u)
    return ans


def screen():
    # Sieve every odd t from 51 through the absolute divisor cutoff.
    check(2*F(35,8)*(1+18*logs(F(2))[1])<F(512*3,10))
    check(coeff(51)[0]>F(301,1000))
    lim=2**18
    sieve=[0]*lim
    for v in range(3,lim,2):
        fee=10+7*v.bit_length()
        for t in range(v,lim,2*v): sieve[t]+=fee
    test=[t for t in range(3,lim,2) if t<51 or 35*sieve[t]>=24*t]
    final=[]
    for t in test:
        if coarse(t)>coeff(t)[0]-F(1,1000):final.append(t)
    print('Absolute bound leaves',len(test),'last',max(test),'coarse test leaves',final)
    return final

def certify(t):
    stack=[(F(0),F(1),0)]
    worst=F(-2)
    n=depth=0
    while stack:
        l,h,k=stack.pop()
        val=upper(t,l,h)
        if val<=-F(1,1000):
            worst=max(worst,val)
            n+=1
            depth=max(depth,k)
        else:
            check(k<15,t,l,h,val)
            mid=F(l+h,2)
            stack.extend(((l,mid,k+1),(mid,h,k+1)))
    print('Multiplier',t,'leaves',n,'depth',depth,'certified millionths',(-worst*10**6)//1)
    return n

def main():
    h=prod(F(p-1,p) for p in PRIMES)
    check(h>F(1,2))
    print('Additional reserve density at least',h*10**6//1,'millionths')
    print('Total leaves',sum(certify(t) for t in screen()))

if __name__=='__main__':main()
