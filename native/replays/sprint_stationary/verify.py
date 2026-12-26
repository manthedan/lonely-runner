"""Exact arithmetic checks for the stationary-profile proof."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok,*data):
    if not ok:
        raise ArithmeticError(data)


def rows():
    low=high=0
    for n in range(3,48):
        H=9*n//4
        for q in range(3*n//4+1,n+1):
            check(list(range(q,H+1,q))==[q,2*q])
            low+=1
        for q in range(19*n//10+1,2*n):
            for h in range(4*n//5+1,(6*n+4)//5):
                if gcd(h,q)>1:
                    continue
                t=F(pow(h,-1,q),q)
                check({v for v in range(1,H+1) if n*oracle.dist_to_int(v*t)<1}=={h,q,q-h})
                high+=1
    print('ordinary rows at the two scales',low,high)


def spectral():
    count=0
    for m in (3,5,15):
        for p in (3,5):
            if m%p==0:
                for a in range(p):
                    for b in range(p):
                        val=sum((p*int(i==a)-1) for i in range(p) if i!=b)
                        check(val==1-p*int(b==a))
        U=[x for x in range(m) if gcd(x,m)==1]
        for mask in range(1<<m):
            f=[(mask>>i)&1 for i in range(m)]
            u=F(sum(f),m)
            T=[sum(f[(z+x)%m] for x in U) for z in range(m)]
            check(sum(T)==sum(f)*len(U))
            v=F(sum(x*x for x in T),m*len(U)**2)-u*u
            bound=(u+5*u*u)/16
            check(v<=bound,m,mask,v,bound)
            if u<F(1,2):
                a=(F(1,2)-u)**2
                check(F(sum(2*x<len(U) for x in T),m)>=a/(a+bound))
            count+=1
    print('odd-residue averaging spectra and one-sided bounds',count)


def algebra():
    for j in range(301):
        u=F(j,900)
        a=(F(1,2)-u)**2
        b=(u+5*u*u)/16
        check(a-(F(4,3)-3*u)*(a+b)==(3*u-1)*(63*u*u-36*u+4)/48)
        if F(1,6)<=u<F(1,3):
            check(63*u*u-36*u+4<0 and a/F(a+b)>F(4,3)-3*u)
    for c in (0,1,2):
        a=[int(j==c) for j in range(3)]
        check(sum(a[(c+j)%3] for j in (1,2))==0)
        required_even = [int(sum(a[x] for x in range(3) if (2*x-z)%3)!=1) for z in range(3)]
        check(required_even[(2*c)%3]+a[c]==2)
    for j in range(1,41):
        x=F(1,2**(j+1))
        check(x==x/F(3)+(F(1,6) if j==1 else 2*x/F(3)))
    print('polynomial factor, equality classes, summation coefficients',301,3,40)


rows()
spectral()
algebra()
