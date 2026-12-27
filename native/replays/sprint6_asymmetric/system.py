"""LP rows mean sum a_j x_j >= b, with all variables in the unit box."""
from fractions import Fraction as F
from math import gcd
from functools import lru_cache
from packing import prices, cdf, check

N,H,C=24,54,324


def X(i,r):
    check(0<=i<H)
    return 6*i+r%6


def flip(j):
    return X(j//6,-j%6)


def row(terms,b):
    co={}
    for j,a in terms:
        co[j]=co.get(j,0)+a
    return tuple((j,co[j]) for j in sorted(co) if co[j]),b


def weights(coord):
    return [(X(i,r),1 if coord==0 else F(1,2)) for i in range(N,H)
            for r in ((1,3,5) if coord==0 else (1,5))]


def base():
    rows=[]
    def add(L,b=1):
        rows.append(row(L,b))
    # Size after cancelling paid deficits.
    A=[(X(i,r),-1) for i in range(12) for r in range(6)]
    A+=[(X(i,r),-1) for i in (12,13,14,15) for r in (0,2,4)]

    add(A+[(k,-c) for k,c in weights(0)],sum(c for k,c in A))
    # Pure double coverage below 3/8.
    for i in range(9):
        for r in (0,2,4):
            add([(X(i,r),1),(X(i,r+3),1),(X(2*i,2*r),1),(X(2*i+1,2*r),1)],2)
    for i in range(16):
        for p in (0,2,4):
            for r in (1,3,5):
                if gcd(p,r,6)>1:
                    continue
                for j in range(24,36):
                    # M: x=i+2t, h=j+1-t
                    if 2*j+2+i<=72 and (j>=27 or (2*j+2+i>=54 and r%3)):
                        add([(X(i,p),F(1,2)),(X(i+1,p),F(1,2)),(X(j,r),1),(X(j+1+i,r+p),1)])
                for j in range(24+i,48):
                    # P: x=i+t, h=l+s*t
                    for s in (2,-2):
                        l=j if s>0 else j+1
                        if max(l,l+s)>48 or min(l-i,l+s-i-1)<24 or min(2*l-i,2*(l+s)-i-1)<54:
                            continue
                        L=[(X(i,p),1)]
                        for m in (-1,0,1):
                            a,b=sorted((l+m*i,l+s+m*(i+1)))
                            L.extend((X(k,r+m*p),F(1,b-a)) for k in range(a,min(H,b)))
                        add(L)
    return list(dict.fromkeys(rows))


@lru_cache(None)
def pairs(e):
    check(e in (2,4))
    out=set()
    for i in range(12):
        for j in range(24,48):
            # M lower target, M upper target, P center.
            a=j>=27 and 2*j+3+i<=72 and j+i+2<=42
            b=j-i-1>=27 and 2*j+2-i<=72 and j+1-i<=42
            c=j-i-1>=24 and j+1-i<=42 and 2*j-i-1>=54 and (j+i>=54 or j+i+2<=42)
            for r in (1,3,5):
                for t in (1,3,5):
                    if gcd(r,t,6)!=1:continue
                    if (a and (t+r)%6==e) or (b and (t-r)%6==e):
                        out.add((X(i,r),X(j,t)))
                    if c and (t-r)%6==e and (j+i>=54 or (t+r)%6==e):
                        out.add((X(i,r),X(j,t)))
                    if 24<=j<27 and 2*j+i>=54 and t%3 and (t+r)%6==e:
                        out.add((X(i,r),X(j,t)))
    for i in (12,13,14,15):
        for j in range(54-i,72-2*i-2):
            for r in (0,2,4):
                for t in (1,3,5):
                    if gcd(r,t,6)==1:out.add((X(i,r),X(j,t)))
    return sorted(out)


def linear(e):
    return base()+[row([(x,1),(y,1)],1) for x,y in pairs(e)]


def initial():
    return ([F(1,128),0]+[0]*C,[F(5,4)]*2)


def other(u):
    return F(16*(1-u),16-15*u)


def branch(lo,hi,node,e):
    # Either a scalar split on W or U, or a complete rectangle of edges.
    if len(node)==5:
        j,n,d=node[:3]
        check(type(j) is int and j in (0,1))
        check(type(n) is int and type(d) is int and d>0)
        z=F(n,d)
        check(lo[j]<z<hi[j])
        a,b=lo.copy(),hi.copy()
        a[j]=b[j]=z
        return (lo,b),(a,hi)
    check(len(node)==6)
    u,v,n,d=node[:4]
    check(type(n) is int and type(d) is int and 0<n<d)
    check(type(u) is list and type(v) is list and u and v)
    check(all(type(i) is int for i in u+v))
    if e==2:
        u,v=list(map(flip,u)),list(map(flip,v))
    E=set(pairs(e))
    check(all((x,y) in E for x in u for y in v))
    z=F(n,d)
    a,b=lo.copy(),lo.copy()
    for i in u:
        a[i+2]=max(a[i+2],other(z),1-cdf(z))
    for i in v:
        b[i+2]=max(b[i+2],z)
    return (a,hi),(b,hi)


@lru_cache(None)
def degree(e):
    return {x:sum(k==x for k,j in pairs(e)) for x in range(1,72,2)}


def cuts(lo,hi,e):
    low=lo[2:].copy()
    for r in (0,2,4):
        t=hi[int(r==0)]
        for i,L in enumerate(prices(r!=0)):
            x=X(i,r)
            low[x]=max(low[x],1-cdf(F(N*t,L)))
    for x,m in degree(e).items():
        low[x]=max(low[x],1-cdf(F(72*hi[0],m)))
    B=[row(weights(k),m*lo[k]) for k,m in enumerate((72,24))]
    B.extend(row([(i,1)],v) for i,v in enumerate(low) if v)
    for x,y in pairs(e):
        if low[x]:
            B.append(row([(x,16),(y,16-15*low[x])],16))
        if low[y]:
            B.append(row([(y,16),(x,16-15*low[y])],16))
    return B


def contradiction(B,w):
    check(type(w) is list and w)
    a={}
    b=0
    last=-1
    for i,z in w:
        check(type(i) is int and last<i<len(B) and type(z) is int and z>0)
        last=i
        terms,rhs=B[i]
        b+=z*rhs
        for k,c in terms:
            a[k]=a.get(k,0)+z*c
    return b-sum(max(0,v) for v in a.values())
