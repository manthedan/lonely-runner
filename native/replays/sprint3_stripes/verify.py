from fractions import Fraction as F
from math import isqrt,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int

def check(p,*msg):
    if not p:
        raise ArithmeticError(msg)

def pack(n,x,g):
    # g=0 removes 0 mod 8. g=1 removes 4 mod 8.
    H=9*n//4
    if x%2==0:
        for h in range(2*n-x+1,2*n+1):
            if gcd(h,x)==1:
                yield h
        return
    if n<8*x<n*2:
        for h in range(n+1,2*n+1):
            if h%4==2 and gcd(h,x)==1:
                yield h
        return
    sel={}
    for u in range(n+1,n+x+1):
        if gcd(x,u)>1:
            continue
        m=(2*n-u)//x+1
        z=(u-4*g)*pow(x,-1,8)%8
        if n>=8*x:
            J=[]
            s=0
            while s<m:
                if (z+s)%8==0:
                    s+=1
                    continue
                b=s+1
                while b<m and (z+b)%8:
                    b+=1
                a=s+int(s!=0)
                c=b-int(b!=m)
                if s==0 and c%3!=1:
                    a+=1
                if b==m and (c-a)%3!=1:
                    c-=1
                J.extend(range(a,c,3))
                s=b
        elif m==4:
            J=((2,),(0,3),(0,3),(0,3),(0,3),(1,),(0,),(3,))[z]
        elif m==3:
            J=((2,),(1,),(1,),(1,),(1,),(1,),(0,),())[z]
        else:
            check(m==2,n,x,m)
            J=[] if z in (0,7) else [0 if 2*u>H and 2*u+x<=3*n else 1]
        sel[u]=(m,z,J)
    end=set()
    for u,(m,z,J) in sel.items():
        if m-1 in J:
            end.add(u+m*x)
    for u,(m,z,J) in sel.items():
        for i in J:
            if not i and 2*u<=H and 2*u in end:
                continue
            yield u+i*x

def row(n,x,h):
    if h>n+x:
        labels=[h,h-x,h+x,2*h,2*h-x,2*h+x]
        T=F(pow(x,-1,h),h)
    else:
        check(2*h+x<=3*n,n,x,h)
        labels=[h,h+x,2*h,2*h+x]
        q=h-x
        T=F(pow(-x,-1,q)*n+1,n*q)
    return {a for a in labels if 4*a<=9*n},T

def control():
    trials=0
    direct=0
    for n in range(3,156):
        for x in range(1,n//2+1):
            for g in (0,1):
                seen=set()
                for h in pack(n,x,g):
                    R,T=row(n,x,h)
                    check(R and seen.isdisjoint(R) and all(v>n and (v>2*n or v%8!=4*g) for v in R),n,x,g,h,R,seen&R)
                    seen.update(R)
                    trials+=1
                    if n<=27:
                        O={v for v in range(1,9*n//4+1) if dist_to_int(v*T)<F(1,n)}
                        check(R|{x}==O,n,x,g,h,T,R,O)
                        direct+=1
    print('Disjoint row tests, direct oracle',trials,direct)
def price(t,g):
    A=max(1-3*t,0); B=min(1-2*t,t)-A; D=t-A-B
    C4=max(min(F(1,8),1-3*t)-(2*t-F(1,2)),0)
    C3=max(F(1,8)-max(1-3*t,2*t-F(1,2)),0)
    D2=min(F(1,8),1-2*t,(3*t-1)*F(1,4)+max(0,t-F(7,16))) if t>F(1,3) else 0
    return (12*A+7*B+6*D-(2+g)*C4-g*C3-D2)*F(1,8)
def pieces(g):
    # switch when (3t-1)/4 = 1-2t at 5/11 changed to (3t-1)/4 + t - 7/16 -> 15t/4 = 27/16 -> 9/20
    knots=[F(1,4),F(7,24),F(3,10),F(5,16),F(1,3),F(7,16),F(9,20),F(1,2)]
    yield F(0),F(1,4),F(2,3)
    for a,b in zip(knots,knots[1:]):
        v,w=sorted((price(a,g),price(b,g)))
        if w<=v:raise ValueError(a,b)
        yield v,w,F(b-a,2*(w-v))
    k=F(3+g,16)
    for i in range(1,7):
        yield F(1,4)+k*F(1,4*4**i),F(1,4)+k*F(1,2*4**i),F(1,2*k)
    yield F(1,4), F(1,4)+k*F(1,2*4**7),F(1,2*k)
def dist(M=8192,P=4096):
    d=[0]*(M+1);d[-1]=10**35
    # Round the totient ratio down. Move excess mass to lower buckets.
    prod=F(1)
    for p in range(3,P+1,2):
        if any(not p%k for k in range(3,isqrt(p)+1,2)):continue
        prod*=1+F(1,p*(p-1))
        for k in range(1,M+1):
            if not d[k]:continue
            move=(d[k]+p-1)//p
            d[k]-=move
            d[k*(p-1)//p]+=move
    return d,prod
def data(d):
    M=len(d)-1
    scale=sum(d)
    def prefix(arr):
        out=[0]
        for a in arr:out.append(out[-1]+a)
        return out
    weights=prefix(d)
    recip=prefix([0]+[(M*d[k]+k-1)//k for k in range(1,M+1)])
    return weights,recip,scale
def upper(pcs,meta,z):
    w,r,scale=meta
    M=len(w)-2
    U=0
    for lo,hi,slope in pcs:
        a=min(M,z*M//hi)+1
        b=min(M,z*M//lo)+1 if lo else M+1
        U+=slope*((hi-lo)*w[a]+z*(r[b]-r[a])-lo*(w[b]-w[a]))
    return F(U,scale)
def matrix_checks():
    # Independent masks for one missing odd label, with 8-step interior periods.
    for m in range(3,81):
        total=0
        for z in range(8):
            avail=[i for i in range(m) if all((z+j)%8 for j in range(max(0,i-1),min(m,i+2)))]
            def optimum(trim):
                end=-3
                count=0
                for j in avail:
                    if j not in trim and j>=end+3:
                        end=j
                        count+=1
                return count
            b=optimum(set())
            total+=b
            if m>=8:
                lhs=z in (3,6)
                rhs=(z+m)%8 in (3,6)
                check(optimum({0})==b-int(lhs),m,z)
                check(optimum({m-1})==b-int(rhs),m,z)
                check(optimum(set() if lhs and rhs else {i for i,use in [(0,lhs),(m-1,rhs)] if not use})==b,m,z)
        if m>=8:
            check(total==2*m+2,m,total)
    for g in (0,1):
        for src in (3,4):
            for dst in (3,4):
                ct=0
                for z in ((6,) if src==3 else (1,2,3,4,6)):
                    s=(2*z+4*g-dst)%8
                    if s in ((0,) if dst==3 else (1,2,3,4,7)):
                        ct+=1
                check(ct==(0 if dst==3 else (g if src==3 else 2+g)),g,src,dst,ct)
    print('Mask, endpoint and collision checks passed')

def cert(g,d):
    pcs=list(pieces(g))
    w,r,scale=data(d)
    br=sorted({x for l,h,a in pcs for x in (l,h)})
    peak=max(sum(a for l,h,a in pcs if l<=u<h) for u in br)
    check(peak<=5,peak)
    check(all(not d[k] for k in range(513)))
    check(sum(d)==10**35)
    z=10**9//64
    best=upper(pcs,(w,r,scale),F(1,64))*64
    at=z
    k=0
    while z<10**9:
        y=z*1001//1000
        val=upper(pcs,(w,r,scale),F(y,10**9))*F(10**9,z)
        if val>best:
            best=val
            at=y
        k+=1
        z=y
    check(best<F(9961,10000),g,best)
    check(best+F(65,40960)<F(499,500),g,best)
    print('Residue, ramp slope, intervals, worst right endpoint, ratio floor in billionths',4*g,peak,k,at,best*10**9//1)
def primes_check():
    prod=F(1)
    for p in range(3,402,2):
        if all(p%k for k in range(3,isqrt(p)+1,2)):
            prod*=1+F(1,p*(p-1))
    check(prod*F(401,400)<F(13,10))
control()
matrix_checks()
primes_check()
buckets,_=dist()
print('Minimum bucket',next(i for i,c in enumerate(buckets) if c))
for residue in (0,1):
    cert(residue,buckets)
