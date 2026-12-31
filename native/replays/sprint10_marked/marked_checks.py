"""Exact finite checks for the polynomially selected grid calculation."""
from itertools import product
from math import gcd
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N, euler_phi


def need(ok,*args):
    if not ok:
        raise ArithmeticError(args)


def cubes():
    cases=0
    n=0
    for s in (2,3,4):
        for p in (2,3,5,7,11,13,17):
            if s==4 and p>11:
                continue
            table=[0]+[pow(i,-1,p) for i in range(1,p)]
            hh=Counter()
            for x in product(range(p),repeat=s+1):
                n+=1
                vertices=[x[0]]
                for t in x[1:]:
                    vertices += [(y+t)%p for y in vertices]
                if 0 in vertices:
                    continue
                diff=[table[y] for y in vertices]
                while len(diff)>1:
                    diff=[a-b for a,b in zip(diff[::2],diff[1::2])]
                hh[diff[0]%p]+=1
            need(all(hh[r]==hh[1] for r in range(1,p)),p,s,hh)
            need(0<=hh[0]-hh[1]<=hh[0]<=(2**s-1)*p**s)
            cases+=1
    print("Prime cube checks",cases,"tuples",n)


def cyclic():
    cuts=0
    for m in range(2,15):
        for v in product(range(m),repeat=4):
            x=[v[0]]
            for h in v[1:]:
                x += [(y+h)%m for y in x]
            if 2*(max(x)-min(x))<m:
                cuts+=1
                for e in (1,2):
                    a=[y**e for y in x]
                    while len(a)>1:
                        a=[u-w for u,w in zip(a[::2],a[1::2])]
                    need(a==[0],m,v,x)
    # Equality in the span condition can wrap a face around the group.
    need(0-4-4+0!=0 and (0-4-4+0)%8==0)
    print("Short integer cubes",cuts,"inclusive half-span obstruction at modulus 8")


def congruences():
    count=0
    for M in range(1,13):
        P=[(i,j) for i in range(M) for j in range(M) if gcd(i,j,M)==1]
        for x,y in P:
            c=Counter((x*q+y*v)%M for q,v in P)
            for D in range(M):
                t=gcd(D,M)
                need(c[D]==(M//t)*euler_phi(t),M,D,x,y)
                count+=1
    print("Balanced primitive residue rows",count)


def axis():
    # Test the signed line bijection and the double integral for a chart
    # restricted by a polynomial in both horizontal coordinates.
    count=0
    for n,D,beta in ((9,1,F(1,7)),(10,12,F(3,2)),(12,47,F(1,20)),(9,6,F(22))):
        for q in range(1,n+1):
            for v in range(-n,n+1):
                if gcd(q,v)!=1 or (q*q*q+5*q*v+v*v)%7>=5:
                    continue
                a0=(-pow(v,-1,q))%q
                b0=(1+v*a0)//q
                # Finite chart z in [-2,3], asymmetric offset in [-1/3,1].
                offsets=(F(-1,3),F(1))
                indexed={}
                for j in range(D):
                    if gcd(j,D)!=1:
                        continue
                    left=(-F(q*j,D)-F(q,D)*beta*offsets[1]/F(n)-F(2,n))
                    right=(-F(q*j,D)-F(q,D)*beta*offsets[0]/F(n)+F(3,n))
                    for a in range(left//1,right//1+1):
                        if (a-a0)%q:
                            continue
                        b=(1+v*a)//q
                        z0=F(n*q*j,D)+n*a
                        step=F(q,D)*beta
                        lo=max(offsets[0],(-F(2)-z0)/step)
                        hi=min(offsets[1],(F(3)-z0)/step)
                        if hi>lo:
                            xy=(b*D+v*j,-a*D-q*j)
                            need(xy not in indexed)
                            indexed[xy]=(j,hi-lo)
                # Invert y and then enforce primitive x,y instead of j.
                byline={}
                for y in range((-F(3*D,n)+F(q,n)*beta*offsets[0])//1,
                               (F(2*D,n)+F(q,n)*beta*offsets[1])//1+1):
                    if (D-v*y)%q:
                        continue
                    x=(D-v*y)//q
                    if gcd(x,y)!=1:
                        continue
                    j=(-a0*x-b0*y)%D
                    need(gcd(j,D)==1 and (x-v*j)%D==0 and (y+q*j)%D==0)
                    lo=max(offsets[0],F(n*y-2*D,q)/beta)
                    hi=min(offsets[1],F(n*y+3*D,q)/beta)
                    if hi>lo:
                        byline[x,y]=(j,hi-lo)
                        count+=1
                need(indexed==byline,n,q,v,D)
    print("Nonempty signed chart lines matched",count)


def sweep(n,grid,A):
    base=exact_p_N(grid,n) if grid else F(1)
    return base,F(n,2)*(base-exact_p_N(list(grid)+[A],n))


def survival(n,J,D,beta,shift=0):
    total=F(0)
    for j in range(D):
        if gcd(j,D)!=1:
            continue
        j+=shift
        bad=[]
        for q in J:
            lo=(n*q*j-q*beta-D)//(n*D)
            hi=(n*q*j+q*beta+D)//(n*D)
            for a in range(lo,hi+1):
                center=n*(D*a-q*j)
                l=max(F(-1),F(center-D,q)/beta)
                r=min(F(1),F(center+D,q)/beta)
                if l<r:
                    bad.append((l,r))
        end=F(-1)
        for x,y in sorted(bad):
            total+=max(F(0),x-end)
            end=max(end,y)
        total+=1-end
    return total*F(1,2*euler_phi(D))


def masks():
    labels=blocks=0
    for n in [7,10,17,28]:
        for J in [[q for q in range(1,n+3) if (q*q+5*q)%11<=4],
                  [q for q in range(1,n+3) if q%5],
                  [q for q in range(1,n+3) if (q**3+2*q)%17>=7 and q%2]]:
            for A,B in [(1,11),(30,1),(7,8),(35,11),(60,7),(105,2),(104,5)]:
                base,exact=sweep(n,[B*q for q in J],A)
                total=F(0)
                for d in range(1,A+1):
                    if A%d:
                        continue
                    D=A//d
                    prob=survival(n,J,D,F(B,d))
                    if d>3*(F(A,n)+B):
                        l=min((q//D for q in J if q%D==0),default=0)
                        predicted=max(F(0),1-F(d,B*l)) if l else F(1)
                        need(prob==predicted,n,d,A,B)
                    total+=F(euler_phi(D),A)*prob
                    blocks+=1
                need(total==exact,n,A,B,J)
                labels+=1
    print("Masked sweep comparisons",labels,"primitive blocks",blocks)
    n,A=128,5*7*11
    grid=[q for q in range(1,n//2+1) if gcd(q,A)>1]
    p=exact_p_N(grid,n)
    P=survival(n,grid,A,F(1))
    need(P==1 and p<1)
    print("Primitive obstruction",n,A,"selected",len(grid),"base",p,"on units",P)
    e0,e1=range(1,65),[q for q in range(1,65) if q%11]
    regular=sweep(n,e0,A)[1]
    removed=sweep(n,e1,A)[1]
    need(removed>regular)
    print("Single congruence regular and deleted",regular,removed)
    normal=survival(n,e0,A,F(1))
    shifted=survival(n,e0,A,F(1),1)
    need(shifted!=normal)
    print("All indices, primitive hit centered and shifted by one residue",normal,shifted)


if True:
    cubes()
    cyclic()
    congruences()
    axis()
    masks()
