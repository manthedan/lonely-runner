"""Sprint 6 units. A row (terms, b) means sum a_i X_i >= b.
Adapted from Sprint 5 differences/system.py, with mod-6 disintegration,
the middle interval (1,7/4) and 1/4 contraction. No optimizer is used here.
"""
from math import gcd
from fractions import Fraction as F

def check(ok,*args):
    if not ok:
        raise ValueError(args)

def row(terms,b):
    co={}
    for j,a in terms:
        co[j]=co.get(j,0)+a
    return tuple((j,co[j]) for j in sorted(co) if co[j]),b

def base(N,L,R,e):
    H=9*N//4
    K=H//2
    check((N,L,R)==(8,8,14) and e in (1,5))
    B=[row(((j,-1) for j in range(6*H)),-6*N),
       row(((j,-1) for j in range(6*N)),-6*N+F(6*N,16384)),
       row(((2*i,-1) for i in range(6*N)),-6*N+F(6*N,16384))]
    # Pair and multiple coverage. Pair the two residues p and p+3 mapping to 2p.
    for i in range(K):
        for p in range(3):
            S=[(6*i+p,1),(6*i+p+3,1),(12*i+2*p,1),(12*i+2*p+6,1)]
            if i<3*N//8 or 3*N//4<=i<N:
                B.append(row(S,2))
            else:
                B.append(row(S+[(6*(H+i)+p,-1),(6*(H+i)+p+3,-1)],0))
                for r in (p,p+3):
                    B.append(row([(6*(H+i)+r,-1),(6*i+r,1)]+S[2:],0))
                    if 2*i>=N and i<N:
                        hits=[(6*(H+i)+r,1)]
                        for m in range(3,H//i+1):
                            hits.extend((6*j+m*r%6,1) for j in range(m*i,min(m*(i+1),H)))
                        B.append(row(hits,1))
    # Integrate x=a+s*u, q=b+t*u. Real coordinates here are measured in bins.
    for a in range(H):
        for b in range(N,3*N+1):
            for s,t in [(1,1),(1,-1),(1,2),(1,0),(0,1)]:
                if max(a-b,a+s-b-t)>0: continue
                if min(b,b+t)>=N and max(b,b+t)<=2*N:
                    forms=[(1,0),(0,1),(0,2),(-1,1),(1,1),(-1,2),(1,2),(-1,3)]
                    pivot_q=min(b,b+t)>=K  # else trial q, pivot x
                    if not pivot_q and a+s>N:
                        continue
                elif min(b,b+t)>=H and max(b,b+t)<=3*N and max(2*a-b,2*a+2*s-b-t)<=0:
                    forms=[(1,0),(2,0),(-1,1),(-2,1)]
                    pivot_q=False
                else:
                    continue
                fused=min(b,b+t)>=H and (3*N//8<=a<3*N//4 or N<=a<K) and s==1
                if fused:
                    forms=[(-1,1),(-2,1)]
                for p in range(6):
                    for r in range(6):
                        if gcd(p,r,6)!=1:
                            continue
                        terms=[(6*(H+a)+p,1)] if fused else []
                        for m,k in forms:
                            start=m*a+k*b
                            slope=m*s+k*t
                            res=(m*p+k*r)%6
                            if not slope:
                                pivot=(0,1) if pivot_q else (1,0)
                                if start>H or (res==e and L<start<R and (m,k)==pivot):
                                    continue
                                break
                            # Pivot activation or injectivity bound for an output.
                            mult=1 if pivot_q else max(1,m,k)
                            lo,hi=sorted([start,start+slope])
                            check(lo>=0)
                            for i in range(lo,min(hi,H)):
                                terms.append((6*i+res,F(mult,abs(slope))))
                        else:
                            check(terms)
                            B.append(row(terms,1))
    return list(dict.fromkeys(B))

def pairs(N,L,R,e):
    H=9*N//4
    check((N,L,R)==(8,8,14) and e in (1,5))
    P=[]
    for i in range(N):
        for j in range(N,H):
            # h=v-d: use q=h+v or q=v.
            minus=(L<=j-i-1 and j+1-i<=R and
                ((2*j+2-i<=3*N and 2*(j-i-1)>=H) or (j+i>=H and j+1<=2*N)))
            # h=v+d: use q=h+v.
            plus=(L<=j+i and j+i+2<=R and
                (2*j>=H and 2*j+3+i<=3*N))
            if plus or minus:
                for p in range(6):
                    for r in range(6):
                        if (minus and (r-p)%6==e) or (plus and (r+p)%6==e):
                            check(gcd(p,r,6)==1)
                            P.append((6*i+p,6*j+r))
    return P

def link(z):
    return F(16*(1-z),16-15*z)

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
        B.append(row([(k,16),(j,16-15*lo[k])],16))
        if lo[j]>0:
            B.append(row([(j,16),(k,16-15*lo[j])],16))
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
