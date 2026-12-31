"""Exact examinations of participation, step selection and midpoint scores."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd,lcm
from pathlib import Path
import sys

for parent in Path(__file__).resolve().parents:
    if (parent / 'native' / 'oracle.py').is_file():
        sys.path.insert(0,str(parent))
        break
    if (parent / 'base' / 'native' / 'oracle.py').is_file():
        sys.path.insert(0,str(parent / 'base'))
        break
from native.oracle import exact_p_N,euler_phi

def require(ok,why):
    if not ok:
        raise ArithmeticError(why)

def degree(V):
    freq=Counter(x+y for x in V for y in V)
    d={x:sum(freq[x+y] for y in V) for x in V}
    require(sum(d.values())==sum(t*t for t in freq.values()),'energy')
    return d

def aperture(g,v,N):
    return max((v+N*g-1)//(N*g),g//gcd(g,v))

def step(V,N):
    gs=Counter(gcd(x,y) for x,y in combinations(V,2))
    ranks={g:sorted(aperture(g,v,N) for v in V)[N//2] for g in gs}
    best=min(ranks,key=lambda g:(ranks[g],g))
    return best,ranks[best],sum(count for g,count in gs.items() if ranks[g]<=16)

def gate(A):
    n=len(A)
    return 0 if n<3 else n*(n-1)*(n-2)

def marks(W,N):
    goal=F(2*len(W)-N,5)
    require(goal>0,'majority')
    active=sum(W)
    for v in sorted(W,reverse=True):
        x=F(goal,active)
        if v*x<=1:
            break
        active-=v
        goal-=1
    b={v:max(0,1-x*v) for v in W}
    require(sum(b.values())==F(N+3*len(W),5),'mark mass')
    return b

def centers(V):
    out={}
    for v in sorted(V):
        for j in range(v):
            out.setdefault(F(j,v),v)
    return out

def perform(V,N,W,K,owners):
    b=marks(W,N)
    # Use a common midpoint t, with a clipped distinct-center count.
    pts={F(0),F(1)}
    actions={}
    def add(t,a,j):
        pts.add(t)
        actions.setdefault(t,[]).append((a,j))
    for center,v in owners.items():
        for j,d in enumerate((1,b.get(v,0))):
            if d==0:
                continue
            z=F(d,N*v)
            for c in (center-1,center,center+1):
                left,right=max(0,c-z),min(1,c+z)
                if left<right:
                    add(left,1,j)
                    add(right,-1,j)
    count=[0,0]
    void=F(0)
    value=F(0)
    pts=sorted(pts)
    for left,right in zip(pts,pts[1:]):
        for a,j in actions.get(left,[]):
            count[j]+=a
        require(0<=count[1]<=count[0],'nested windows')
        if count[0]==0:
            void+=right-left
        if count[0]<=K:
            value+=(right-left)*gate(range(count[1]))
    return void,value

def compare(V,N):
    d=degree(V)
    owners=centers(V)
    p=exact_p_N(V,N)
    g,a,_=step(V,N)
    W=[v for v in V if aperture(g,v,N)<=a]
    require(len(W)>N//2,'majority found')
    ratio=g//gcd(g,lcm(*range(1,a+1)))
    require(all(v%ratio==0 and v<=a*N*ratio*lcm(*range(1,a+1)) for v in W),'cleared step')
    order=sorted(V,key=lambda v:(d[v],v))
    tests=0
    for j in range(N//2+1,len(V)+1):
        U=order[:j]
        require(sum(degree(U).values())<=sum(d[v] for v in U),'degree cut')
        for K in (4,6):
            pv,B=perform(V,N,U,K,owners)
            pu,T=perform(U,N,U,K,centers(U))
            require(pv==p<=pu and B<=T,'oracle or internal monotonicity')
            if j<len(V):
                up=order[:j+1]
                a0,a1=marks(U,N),marks(up,N)
                require(sum(abs(a0.get(v,0)-a1[v]) for v in up)<=2,'calibration budget')
                _,plus=perform(V,N,up,K,owners)
                require(abs(B-plus)*N<=12*K*K,'score modulus')
            tests+=1
    return tests

def main():
    tot=0
    for N in (7,8,9):
        for i,j in combinations(range(1,N+2),2):
            V=[v for v in range(1,N+2) if v not in (i,j)]
            tot+=compare(V,N)
    print('midpoint and owner comparisons',tot)
    for N in (6,8,9):
        L=lcm(*range(1,N))
        V=[L//i for i in range(1,N)]
        require(all(max(x,y)<=N*gcd(x,y) for x,y in combinations(V,2)),'reciprocal heights')
        raw=exact_p_N(V,N)
        require(raw>0,'reciprocal positive vacancy')
        print('reciprocal',N,'void',raw,'maximum degree',max(degree(V).values()),'of',N*N)
    for n in (31,37,41):
        Q=2**(n*n)+1
        V=[Q*i for i in range(1,(3*n)//4+1)]
        W=V+[2**(n*n+j) for j in range(n-1-len(V))]
        g,a,strong=step(W,n)
        require(a==1 and g==Q,'recovery behind huge ratios')
        require(strong*4>=n*(n-1)//2,'pair share')
        require(all(degree(W)[v]>=degree(V)[v] for v in V),'core degree')
        print('direction',n,'bits',Q.bit_length(),'best aperture',a,'good pairs',strong)
    N=31
    V=list(range(1,N))
    for v in V:
        require(euler_phi(v)==sum(gcd(v,n)==1 for n in range(v)),'primitive owners')
    require(len(centers(V))==sum(euler_phi(v) for v in V),'center identity')
    require(exact_p_N(V,N)==0,'matched grid')
    print('matched center count',len(centers(V)))

if __name__=='__main__':
    main()
