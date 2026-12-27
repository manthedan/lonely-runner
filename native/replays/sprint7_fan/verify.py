"""Exact controls for the two-sided reduction at 2."""
from fractions import Fraction as F
from collections import Counter
from math import gcd
def need(ok,*data):
    if not ok:raise ArithmeticError(data)

def layers():
    checks=0
    for K in [7,8,9,10,11,13,16,25,34,53,101]:
        A=3*K+2
        D=2000*A*(K+1)
        e=F(1,1000*(K+1))
        for c in range(1,A+1):
            v=c
            overlap=F(1)
            for p in range(2,c+1):
                d=0
                while v%p==0:
                    v//=p
                    d+=1
                if d:overlap*=F(D-d,D)
                if v==1:break
            need(2*(1-overlap)<=e,c,K)
            checks+=1
        need((1-(2+5*K)*e)/5-K*e>F(1,6))
        need(min(3*j+a for j in range(1,K+1) for a in range(-2,3))==1)
    print('box comparisons and exact deficit checks',checks,11)

def transfers():
    tables=0
    forms=[(0,1),(0,2)]+[(j,a) for j in range(1,10) for a in range(-2,3)]
    for M in (6,12,24,30):
        for j,a in forms:
            g=gcd(j,a)
            for m in (6,12,30,60):
                s,r=5,11
                values=Counter((j*(s+3*r+M*v)+a*(r+M*u))%(m*M)
                               for v in range(m) for u in range(m))
                t=gcd(m,g)
                base=j*s+(3*j+a)*r
                need(set(values)=={(base+M*t*u)%(m*M) for u in range(m//t)})
                need(set(values.values())=={m*t})
                tables+=1
    print('pushforwards, including nonprimitive coefficients',tables)
    for p in (2,3,5,7,11,13,17,31):
        for a in (1,2,3):
            l=p**a
            B=(1,2,3,4,5,6,10,12)
            allowed=[r for r in range(l) if all((1-m*r)%p for m in B)]
            need(len(allowed)>=max(1,p-len(B))*(l//p))
            for m in B:
                c=Counter((1-m*r)%l for r in allowed)
                need(max(c.values())<=gcd(m,l))
    print('prime-power direction counts',24)
def lists():
    count=0
    for n in (19,33,64,91,103):
        for q in range(2*n+1,5*n//2+1):
            for h in range(1,n//5+1):
                if gcd(h,q)>1:continue
                a=pow(h,-1,q)
                for C in (2,3,5,9):
                    V={h,2*h}|{j*q+k*h for j in range(1,C+6) for k in range(-2,3)}
                    X={v for v in range(1,n*C+1) if min(a*v%q,-a*v%q)*n<=q}
                    need({v for v in V if v<=n*C}==X,n,q,h,C)
                    count+=1
    print('ordinary inverse lists above two',count)
if __name__=='__main__':
    layers()
    transfers()
    lists()
