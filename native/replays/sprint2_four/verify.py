from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int, exact_L

def check(t,*k):
    if not t: raise ValueError(k)

def direct(n,H,x,h):
    if h>n+x:
        t=F(pow(x,-1,h),h)
    elif 2*h+x<=3*n:
        d=h-x
        t=F(n*pow(-x,-1,d)+1,n*d)
    else:
        d=h+x
        t=F(pow(x,-1,d),d)
    return {v for v in range(1,H+1) if n*dist_to_int(v*t)<1}
def cand(n,H,x,h):
    if h>n+x:
        L=(x,h,h+x,h-x,2*h,2*h+x,2*h-x)
    elif 2*h+x<=3*n:
        L=(x,h,h+x,2*h,2*h+x)
    else:
        L=(x,h,h+x,h+2*x)
    return {v for v in L if v<=H}
def test():
    counts=[0]*3; saturated=0
    for n in range(3,201):
        H=9*n//4
        for x in range(1,n//2+1,2):
            seen=set()
            for h in range(n+1,2*n+1):
                if h%4 or gcd(h,x)>1:continue
                r=cand(n,H,x,h)
                if n<=42:check(direct(n,H,x,h)==r,n,x,h,r,direct(n,H,x,h))
                r.remove(x)
                check(all(v>n and (v>2*n or v%2 or v%4==0) for v in r),n,x,h,r)
                check(r.isdisjoint(seen),n,x,h,r,seen&r)
                seen|=r
                counts[0 if h>n+x else (1 if 2*h+x<=3*n else 2)]+=1
            for v in seen:
                if v<=2*n and v%2:
                    check((x%4==v%4 and v>n+x) or (x%4==(-v)%4 and v<=2*n-x),'saturation',n,x,v)
                    saturated+=1
    check(direct(13,29,5,14)&direct(13,29,5,18)=={5,28},'second residue collision')
    print('odd image restrictions',saturated)
    print('quarter orders',counts)
def moments():
    pprod=F(1)
    for m in range(3,402,2):
        if all(m%k for k in range(2,m)):pprod*=1+F(1,m*(m-1))
    check(pprod*401<400*F(13,10),'tail')
    for t in (F(1,5),F(2,5)):
        check(12*t*t-8*t+1<0,'middle')
    check(4*F(1,5)*F(6,5)<1,'theta bound')
    for m in range(3,1001,2):
        check(F((m-1)**2,m**2)>=F(m-2,m),'theta')
        check(F(1,2*(m+1))==F(1,2*(m-1))-F(1,m*m-1),'telescope')
    print('prime and endpoint controls passed')
if __name__=='__main__':
    check(exact_L([3,6])[0]==F(1,3),'control')
    test();moments()
