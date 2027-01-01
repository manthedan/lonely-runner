"""Exact controls for the wave 5 interval proof. Endpoints never affect length."""
from pathlib import Path
import sys

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents
                            if (p / "native" / "oracle.py").is_file())))
from fractions import Fraction as Q
from math import gcd, lcm, prod
from collections import Counter
from native.oracle import exact_p_N


def require(test, *details):
    if not test:
        raise ValueError(details)


def union(intervals):
    out = []
    for a,b in sorted(intervals):
        if b <= a:
            continue
        if out and out[-1][1] >= a:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a,b))
    return out


def length(parts):
    return sum(b-a for a,b in parts)


def add(X,Y,M):
    out = []
    for a,b in X:
        for c,d in Y:
            lo = (a+c)%M
            hi = lo+b-a+d-c
            out.append((lo, min(M,hi)))
            if hi > M:
                out.append((0,min(M,hi-M)))
    return union(out)


def physical(V,n):
    M=n*lcm(*V)
    bad=union([((n*j-1)*(M//(n*v)),(n*j+1)*(M//(n*v)))
               for v in V for j in range(v+1)])
    good=[(a[1],b[0]) for a,b in zip(bad,bad[1:]) if a[1]<b[0]]
    require(Q(length(good),M)==exact_p_N(V,n),V)
    return M, good


def sparse(n,r):
    V=list(range(1,n-r))+[2*q for q in range(n-r,n)]
    M,A=physical(V,n)
    cover=[]
    for q in range(n-r,n):
        for f in range(1,q):
            if gcd(f,q)>1 or (f>=2*r and f<n-r):
                continue
            u=(-pow(f,-1,q))%q
            left=u*(M//q)
            right=left+M//(n*q)
            cover.extend([(left,right),(M-right,M-left)])
    require(len(cover)<=6*r*r and length(union(A+cover))==length(union(cover)),n,r)
    C=add(add(A,A,M),A,M)
    value=Q(length(C),M)
    require(value <= Q(648*r**6,n*(n-r)),n,r)
    print('matched',n,r,'strict length',Q(length(A),M),'triple length',value,
          'closure of strict triple fills circle',value==1)
    return value


def strips(n,g,holes,extra,tests):
    core=[g*i for i in range(1,n) if i not in holes]
    require(len(extra)==len(holes) and len(set(core+extra))==n-1)
    V=core+extra
    M,A=physical(V,n)
    total=0
    for q,fs,lo,hi in tests:
        d=n-q
        xs=[gcd(v,g) for v in extra]
        pairs=[(v//c,g//c) for v,c in zip(extra,xs)]
        forbid={b for a,b in pairs if b>1 and a%q==0 and a//q*d<2*b*n}
        require(all(gcd(b,q)==1 for b in forbid))
        rows=loss=0
        paid=Counter()
        for f in fs:
            if gcd(f,q)>1:
                continue
            require(d<=f<n and d>=f*hi and lo>=Q(d,2*n))
            base=(-pow(f,-1,q))%q
            kept=0
            for U in range(base,g*q,q):
                if any(U%b==0 for b in forbid):
                    continue
                kept+=1
                rows+=1
                L=Q(n*U+lo,g*q*n)
                R=Q(n*U+hi,g*q*n)
                true=sum(max(0,min(R,Q(y,M))-max(L,Q(x,M))) for x,y in A)
                removed=[]
                for v,(a,b) in zip(extra,pairs):
                    for j in range(int(L*v)-1,int(R*v)+2):
                        e=b*q*j-a*U
                        x=max(lo,Q(n*e-b*q,a))
                        y=min(hi,Q(n*e+b*q,a))
                        if y>x:
                            require(e!=0 and (a*U+e)%(b*q)==0)
                            paid[v]+=y-x
                            removed.append((x,y))
                m=length(union(removed))
                require((R-L-true)*g*q*n==m,q,U,true,m)
                loss+=m
            require(kept >= g*prod(Q(b-1,b) for b in forbid))
        require(rows>0 and all(z<=Q(6*g*q*hi,n) for z in paid.values()))
        print('strip',n,g,q,'central moduli',sorted(forbid),'lifts',rows,'loss share',Q(loss,rows*(hi-lo)))
        total+=rows
    return total


def units_and_masks():
    moment=orbits=0
    for q in range(2,65):
        units=[(a,pow(a,-1,q)) for a in range(1,q) if gcd(a,q)==1]
        energy=Counter(((x+y)%q,(u+v)%q) for x,u in units for y,v in units)
        tau=sum(q%i==0 for i in range(1,q+1))
        require(sum(c*c for c in energy.values())<=2*q*q*tau*tau)
        moment+=1
    for D in [6,8,12,24,30,36,60,120,210]:
        div=[d for d in range(2,D+1) if D%d==0]
        for mask in [div,div[:2],div[-3:],div[::2],div[1::2],[]]:
            selected=[j for j in range(D) if all(j%b for b in mask)]
            for h in [1]+div:
                # Möbius-free counting of the exact-order Fourier energy.
                # Projection onto all frequencies of order dividing h.
                S=Counter(j%h for j in selected)
                energy=h*sum(c*c for c in S.values())
                if h==1:
                    exact={}
                exact[h]=energy-sum(v for d,v in exact.items() if h%d==0)
                require(0<=exact[h]<=D*D)
                residues=Counter(j%h for j in selected)
                for a in range(h):
                    if gcd(a,h)==1:
                        require(Counter(a*j%h for j in selected)==residues)
                orbits+=1
            require(sum(exact.values())==D*len(selected))
    print('fourth moment counts',moment,'unit-invariant mask order checks',orbits)


def main():
    units_and_masks()
    r=strips(31,6,{5,8,17,23,26},[15,10,5,69,47],
             [(5,range(26,31),Q(1,2),Q(2,3)),(23,range(8,12),Q(1,2),Q(2,3))])
    r+=strips(89,1,set(range(81,89)),[2*i for i in range(81,89)],
              [(83,[7],Q(2,3),Q(3,4)),(81,[9,10,11],Q(1,2),Q(2,3))])
    print('physical lift integrations',r)
    values=[sparse(n,r) for n,r in [(30,1),(40,2),(64,3),(89,8),(160,2),(48,10),(60,13)]]
    require(any(v<1 for v in values) and all(v>0 for v in values))
    print('all tests passed')


if __name__=='__main__':
    main()
