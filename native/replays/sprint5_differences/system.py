"""Exact limiting constraints. A row (terms, b) means sum a_i X_i >= b."""
from fractions import Fraction as F


def check(ok,*args):
    if not ok:
        raise ValueError(args)

def row(terms,b):
    co={}
    for j,a in terms:
        co[j]=co.get(j,0)+a
    return tuple((j,co[j]) for j in sorted(co) if co[j]),b

def base(N,L,R):
    H=9*N//4
    K=H//2
    check(N%8==0 and K<=L<R<=3*N//2)
    B=[row(((j,-1) for j in range(2*H)),-2*N),
       row(((j,-1) for j in range(2*N)),-2*N+F(2*N,16384)),
       row(((2*i,-1) for i in range(2*N)),-2*N+F(2*N,16384))]
    for i in range(N):
        if i<3*N//8 or i>=3*N//4:
            B.append(row([(2*i,1),(2*i+1,1),(4*i,1),(4*i+2,1)],2))
    for i in range(3*N//8,3*N//4):
        # Fused x and 2x indicator upper bounds with per-parity costs
        B.append(row([(2*i,1),(2*i+1,1),(4*i,1),(4*i+2,1),
                      (2*H+2*i,-1),(2*H+2*i+1,-1)],0))
        for p in (0,1):
            B.append(row([(2*H+2*i+p,-1),(2*i+p,1),(4*i,1),(4*i+2,1)],0))
            if 2*i>=N:
                hits=[(2*H+2*i+p,1)]
                for mult in range(3,H//i+1):
                    hits.extend((2*j+mult*p%2,1) for j in range(mult*i,min(mult*(i+1),H)))
                B.append(row(hits,1))
    # x=a+s*u, q=b+t*u. Real scales are measured in bins.
    for a in range(H):
        for b in range(N,3*N+1):
            for s,t in [(1,1),(1,-1),(1,2),(1,0),(0,1)]:
                if max(a-b,a+s-b-t)>0:
                    continue
                if min(b,b+t)>=N and max(b,b+t)<=2*N:
                    forms=[(1,0),(0,1),(0,2),(-1,1),(1,1),(-1,2),(1,2),(-1,3)]
                    pivot_q=min(b,b+t)>=K
                    if not pivot_q and a+s>N:
                        continue
                elif min(b,b+t)>=H and max(b,b+t)<=3*N and max(2*a-b,2*a+2*s-b-t)<=0:
                    forms=[(1,0),(2,0),(-1,1),(-2,1)]
                    pivot_q=False
                else:
                    continue
                fused=min(b,b+t)>=H and 3*N//8<=a<3*N//4 and s==1
                if fused:
                    forms=[(-1,1),(-2,1)]
                for p,r in [(0,1),(1,0),(1,1)]:
                    terms=[(2*H+2*a+p,1)] if fused else []
                    for m,k in forms:
                        start=m*a+k*b
                        slope=m*s+k*t
                        parity=(m*p+k*r)%2
                        if not slope:
                            if start>H or (parity==1 and L<start<R and ((pivot_q and m==0 and k==1) or (not pivot_q and m==1 and k==0))):
                                continue
                            break
                        mult=1 if pivot_q else max(1,m,k)
                        lo,hi=sorted([start,start+slope])
                        check(lo>=0)
                        for i in range(lo,min(hi,H)):
                            terms.append((2*i+parity,F(mult,abs(slope))))
                    else:
                        check(terms)
                        B.append(row(terms,1))
    return list(dict.fromkeys(B))

def pairs(N,L,R):
    H=9*N//4
    P=[]
    for i in range(N):
        for j in range(N,H):
            plus=(L<=j-i-1 and j+1-i<=R and
                  (2*j+2-i<=3*N or (j+i>=H and j+1<=2*N)))
            minus=(L<=j+i and j+i+2<=R and 2*j>=H and 2*j+3+i<=3*N)
            if plus or minus:
                for p in [0,1]:
                    P.append((2*i+p,2*j+1-p))
    return P

def link(z):
    return F(4*(1-z),4-3*z)

def cuts(P,low,up):
    # First propagate upper endpoints. Then linearize each nonlinear constraint.
    lo=low.copy()
    for k,j in P:
        lo[k]=max(lo[k],link(up[j]))
        lo[j]=max(lo[j],link(up[k]))
    B=[]
    for j,h in enumerate(lo):
        if h>up[j]:
            return None
        if h>0:
            B.append(row([(j,1)],h))
        if up[j]<1:
            B.append(row([(j,-1)],-up[j]))
    for k,j in P:
        B.append(row([(k,4),(j,4-3*lo[k])],4))
        if lo[j]>0:
            B.append(row([(j,4),(k,4-3*lo[j])],4))
    return B

def split(low,up,j):
    check(type(j) is int and 0<=j<len(low))
    z=F(low[j]+up[j],2)
    a=low.copy()
    b=up.copy()
    a[j]=z
    b[j]=z
    return (low,b),(a,up)

def contradiction(B,w):
    """Sum nonnegative multiples of inequalities over the unit box."""
    c={}
    b=0
    check(isinstance(w,list) and w)
    prev=-1
    for i,m in w:
        check(type(i) is int and prev<i<len(B) and type(m) is int and m>0)
        prev=i
        terms,rhs=B[i]
        for j,a in terms:
            c[j]=c.get(j,0)+a*m
        b+=rhs*m
    return b-sum(max(0,x) for x in c.values())
