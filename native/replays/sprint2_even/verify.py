from math import gcd
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int,exact_L
def check(test,*args):
    if not test: raise ValueError(args)
def hit(n,q,s,j=0):
    a=pow(-s if j else s,-1,q)
    t=F(a,q)+(F(1,j*n*q) if j else 0)
    return {v for v in range(1,9*n//4+1) if n*dist_to_int(t*v)<1}

def even(n):
    H=9*n//4
    count=[0]*4
    for h in range(n+1,2*n+1):
        if h%2:continue
        seen=set()
        for x in range(1,2*n):
            if gcd(x,h)!=1:continue
            if 4*h>5*n:
                if 2*x>h:continue
                q=h;s=x;j=0;l=0
                cand={x,h-x,h+x,2*h-x,2*h+x,3*h-x}
            elif x<=h-n:
                q=h;s=x;j=0;l=1
                cand={x,h-x,h+x,2*h-x,2*h+x}
            elif x+h<=2*n:
                if 2*h+x<=3*n:
                    q=h-x;s=x;j=1;l=2
                    cand={x,h+x,2*h+x}
                else:
                    q=h+x;s=x;j=0;l=3
                    cand={x,h+x}
            else: continue
            cand={v for v in cand if 1<=v<=H}
            if n<=38:check(hit(n,q,s,j)-{h,2*h}==cand,'order',n,h,x,q,s,j,cand,hit(n,q,s,j))
            check(cand.isdisjoint(seen) and all(v%2 for v in cand),'overlap',n,h,x,cand&seen)
            seen|=cand
            count[l]+=1
    return count
def low(n):
    H=9*n//4
    num=[0]*6
    for x in range(1,n//2+1,2):
        for parity in (0,1):
            seen=set()
            for h in range(n+1,2*n+1):
                if gcd(x,h)>1:continue
                if parity==0 and h%4:continue
                if parity==1 and (h%2==0 or 8*h<=9*n):continue
                if h>n+x:
                    cand={h,h-x,h+x,2*h,2*h-x,2*h+x};q=h;j=0;l=0
                elif 2*h+x<=3*n:
                    cand={h,h+x,2*h,2*h+x};q=h-x;j=1;l=1
                else:
                    cand={h,h+x,h+2*x};q=h+x;j=0;l=2
                cand={v for v in cand if v<=H}
                if n<=30:check(hit(n,q,x,j)-{x}==cand,'low test',n,x,h,q,cand)
                check(all(v>n for v in cand),'low',n,x,h)
                if not parity:
                    check(all(v>2*n or v%2 or v%4==0 for v in cand),'Z0')
                for v in cand:
                    if parity and not v%2 and v<=2*n:
                        w=(v,h<v)
                    else:w=v
                    check(w not in seen,'low reuse',n,x,h,v)
                    seen.add(w)
                num[3*parity+l]+=1
    return num

def high(n):
    H=9*n//4
    num=[0]*4
    for x in range(n//2+1,3*n//4+1):
        if x%2==0:continue
        seen=set()
        for h in range(max(n,3*n-3*x)+1,3*n-x+1):
            if h%2==0 or gcd(h,x)>1 or 3*n-2*x<h<=n+x:continue
            if 2*h<=5*n-4*x:
                q=h+x; j=0; s=x; cand={h,h+x,h+2*x}
            else:
                q=x; j=3; s=h
                cand={v for v in (h-x,h,h+x) if v>3*n-3*x}
            cand={v for v in cand if v<=H}
            if n<=41:check(hit(n,q,s,j)-{x,2*x}==cand,'high test',n,x,h,q,cand,hit(n,q,s,j))
            check(all(v>n for v in cand),'high',n,x,h)
            check(seen.isdisjoint(cand),'high reuse',n,x,h,cand&seen)
            seen|=cand
            check(len({v for v in cand if v%2==0})<=1,'one sign',n,h,x,cand)
            four=all(v%2 or v%4==0 for v in cand)
            num[2*(j==3)+four]+=1
    return num

def patterns(P):
    a=[(F(1),F(1))]
    k=F(13,10)
    for p in P:
        a=[(r,w*F(p-1,p)) for r,w in a]+[(r*F(p,p-1),w*F(1,p)) for r,w in a]
        k/=1+F(1,p*(p-1))
    check(sum(w for r,w in a)==1 and k*sum(w*r for r,w in a)==F(13,10),'product')
    return a,k

def V(x):
    return max(0,min(F(3,4),2*x-F(5,4)))+max(0,min(F(1,4),x-F(3,4)))

def G():
    a,k=patterns((3,5,7))
    check(k==F(312,301),'tail')
    B={F(7,8)}
    for r,w in a:
        for x in (F(5,8),F(3,4),F(1)/k):
            if F(x)/r<=F(7,8):B.add(F(x)/r)
    def bound(g):
        return sum(w*min(1,V(g*r)+3*g*r*(k-1)) for r,w in a)
    ans=max((bound(g)-g,g) for g in B)
    check(ans==(-F(31,12040),F(7,8)),'g',ans)
    print('g endpoints',len(B),*ans)

def Z():
    a,k=patterns((3,5,7,11,13,17,19))
    def D(c):
        return sum(w*(1 if c*r*k>=1 else F(k-1)*c*r/F(1-c*r)) for r,w in a)
    def bound(z):
        u=min(4*z,(z+F(1,8))*16/7)
        v=min(4*z,2*(z+F(1,16)))
        return D(u)*F(1,4)+D(v)*F(1,8)
    B={F(3,8),F(1,6),F(1,16)}
    for r,w in a:
        s=F(1)/(r*k)
        for u in (s*F(1,4),s*F(7,16)-F(1,8),s*F(1,2)-F(1,16)):
            if 0<u<=F(3,8):B.add(u)
    check(bound(0)==0,'at zero')
    ans=max((bound(z)-z,z) for z in B)
    check(ans[0]<-F(3,1000),'z',ans)
    print('z endpoints',len(B),ans[1],ans[0]*10**9//1)

def main():
    check(exact_L([3,6])[0]==F(1,3),'control')
    upper=F(401,400)
    for p in range(3,402,2):
        if all(p%j for j in range(2,p)):upper*=1+F(1,p*(p-1))
    check(upper<F(13,10),'odd product')
    for f in (even,low,high):
        cs=[f(n) for n in range(3,101)]
        print(f.__name__,*[sum(b) for b in zip(*cs)])
    G();Z()
if __name__=='__main__':main()
