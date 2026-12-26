"""Exact finite and algebraic checks. From the base checkout run python3 -OB native/replays/sprint_astra_parity/verify.py."""
import os
import json
from pathlib import Path
import sys
from fractions import Fraction as F
from math import gcd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle

C = F(9, 4)


def check(ok, *why):
    if not ok:
        raise ArithmeticError(why)


def controls():
    for V, n in oracle.CANONICAL_SETS.values():
        check((oracle.exact_L(V)[0] <= F(1, n)) == (oracle.exact_p_N(V, n) == 0), V)
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), "EX_COPRIME_1347")
    check(oracle.verify_239_240_exact(), "EX_239_240")
    check(oracle.verify_f_kill_mass(), "EX_F_KILL")
    check(oracle.verify_g2_barrier_exact(), "EX_G2_BARRIER")
    print("Oracle controls passed, canonical sets", len(oracle.CANONICAL_SETS))


def finite():
    ordinary=shifted=pairs=0
    for n in range(3,37):
        H=9*n//4
        for q in range(1,2*n+1):
            for a in range(q):
                if gcd(q,a)!=1:
                    continue
                h=pow(a,-1,q)
                if q>n:
                    hit={v for v in range(1,H+1) if n*min(a*v%q,-a*v%q)<q}
                    check(hit=={v for v in range(1,H+1) if v%q in (0,h,q-h)},n,a,q)
                    x=min(h,q-h)
                    if 2*x<=n:
                        check(hit=={v for v in (x,q-x,q,q+x,2*q-x,2*q,2*q+x) if v<=H},n,a,q)
                    if 2*q>=3*n:
                        for v in (h,q-h):
                            if 2*q-v>=C*n:
                                check(hit<={q,v,q-v,q+v} or 2*q-v==H,n,a,q)
                    ordinary+=1
                else:
                    c,d=3*n*a+1,3*n*q
                    hit={v for v in range(1,H+1) if n*min(c*v%d,-c*v%d)<d}
                    targets={q,2*q}|{v for v in range(3*n-3*q+1,H+1) if (a*v+1)%q==0}
                    check(hit==targets,n,a,q)
                    shifted+=1
                    if 4*q<3*n:
                        for v in range(3*n-3*q+1,3*n-2*q+1):
                            if (a*v+1)%q==0:
                                check(hit-{q,2*q}=={w for w in (v,v+q) if w<=H},n,q,v)
                                pairs+=1
    print("Finite n=3..36 plain rows",ordinary,"third shifts",shifted,"two-lift checks",pairs)

def macro(n,A,B,T,u):
    m=n*9//4
    for r in range(2):
        for x in range(n):
            L=[(r,x,x+1,12),(0,2*x,2*x+2,6)]
            if x<n*3//8 or x>=n*3//4 or (T and x>=m-T and 2*x+2<=3*n-T-1):
                yield 1,L
            else:
                for j in range(1-r,2):
                    yield 1,L+[(j,3*n-2*x-2,3*n-2*x,6)]
                    for z in range(3*n-x,3*n,2):
                        yield 1,L+[(j,z-2*x-2,z-2*x,6),(j^r,z-x-1,z-x,12)]
                    for v in range(m-x,3*n-2*x-1,2):
                        # x+theta paired with w=v+1-theta, not constant w.
                        check(v+1+x>m and v+2+2*x<=3*n, x,v)
                        yield 1,L+[(j,v,v+1,12)]
            if n//2<=x<3*n//4:
                yield 1,[(k*r%2,k*x,k*(x+1),12//k) for k in range(1,(m-1)//x+1)]
        if T:
            t=T+u
            for x in range(2*T-m):
                yield 1,[(r,x,x+1,12),(1-r,t-x-1,t-x,12),(1-r,t+x,t+x+1,12)]
        a,c=(A,B)[r]
        for i in range(1,c+1):
            yield 0,[(r,0,i,12*c),(2,r,r+1,-12*i)]
        for j in range(1-r,2):
            for l in range(n,2*n):
                for h in range(l+1,2*n+1):
                    w=h-l
                    if w>1 and (l%3 or h%3) and l not in (n,9*n//8,2*T-2*n) and h not in (T,2*n):continue
                    if w>2*a:
                        yield w,[(j,l,h,12),(j^r,l,h,24),(0,2*l,2*h,6),(r,2*l,2*h,12+12*r),(2,r,r+1,24)]
                    if c<n//2:
                        yield w,[(j,l,h,12),(j^r,l-c,h-a,12),(j^r,l+a,h+c,12),(r,2*l-c,2*h-a,6+6*r),(0,2*l,2*h,6),(r,2*l+a,2*h+c,6+6*r)]
def bounds(n,A,B,T,u):
    m=9*n//4
    return [(int(x<(A,B)[r][0] or r and (T+u if T else 3*n//2)<=x<2*n),1) for r in range(2) for x in range(m)]+[A,B]
def local(n,A):
    # Coordinates x/e and 1+(2-y)/e, both scaled by n. V against mass of center.
    a,c=A
    for r in range(2):
        for x in range(n):
            yield 1,[(r,x,x+1,2),(0,2*x,2*x+2,1)]
        for x in range(2*n):
            yield 1,[(r,x,x+1,2),(3-r,2*n-x-1,2*n-x,2),(3-r,2*n+x,2*n+x+1,2)]
    yield 2*n,[(2,n,3*n,2),(4,0,1,2)]
    # odd d: rightmost and leftmost nonsaturation
    yield n,[(2,n,2*n,2),(3,2*n,3*n,2),(3,0,n,2),(1,n//2,n,4)]
    yield n,[(2,2*n,3*n,2),(3,2*n,3*n,4),(1,0,n//2,4)]
    for l in range(n,4*n):
        for h in range(l+1,4*n+1):
            if h-l>2*a and c<n:
                yield h-l-2*c,[(3,l,h,6)]
            if c<n and h+c<=4*n:
                yield h-l,[(3,l,h,2),(3,l-c,h-a,2),(3,l+a,h+c,2)]

def local_bounds(n,A):
    return [(int((r==0 and x<A[0]) or (r==3 and n<=x<2*n)),1) for r in range(4) for x in range(2*n if r<2 else 4*n)]+[(n,2*n)]

def addr(r,x,n):
    return [0,2*n,4*n,8*n,12*n][r]+x
def evalbox(z,weights,u):
    n,T,a,c,b,d=z
    A=(a,c)
    B=(b,d)
    m=9*n//4
    D=12000000
    cost=[D]*(2*m)+[0,0]
    w=dict(weights)
    check(len(w)==len(weights) and all(type(i)==type(v)==int and v>0 for i,v in weights),z)
    rhs=0
    for i,(val,terms) in enumerate(macro(n,A,B,T,u)):
        if i not in w:
            continue
        v=w.pop(i)
        rhs+=12*v*val
        for r,l,h,k in terms:
            check(0<=l<=h and (r<2 or h<=2),z)
            for x in range(l,min(m,h)):
                cost[m*r+x]-=k*v
    check(not w,z)
    rhs+=sum(min(k*l,k*h) for k,(l,h) in zip(cost,bounds(n,A,B,T,u)))
    check(rhs>2*n*D,z,u,rhs)
    return F(rhs,n*D)

def large(records):
    seen=set()
    scores=[]
    for z,w in records:
        n,T,a,c,b,d=z
        check(n==48 and T in [0,*range(72,84)] and 0<=a<c<=24 and 0<=b<d<=24,z)
        for x in range(a,c):
            for y in range(b,d):
                check((T,x,y) not in seen,z)
                seen.add((T,x,y))
        scores.extend(evalbox(z,w,u) for u in range(1+bool(T)))
    check(len(seen)==13*24**2,len(seen))
    print("macro boxes",len(records),"covered",len(seen),"of",13*24**2,"minimum",min(scores))
def small(records):
    seen=set()
    out=[]
    for (n,a,c),weights in records:
        check(n==8 and 0<=a<c<=n and all(x not in seen for x in range(a,c)),a,c)
        seen.update(range(a,c))
        w=dict(weights)
        check(len(w)==len(weights) and all(type(i)==type(v)==int and v>0 for i,v in weights),a,c)
        cost=[2000000]*(12*n+1)
        rhs=0
        mat,values,dual=[],[],[]
        for i,(v,terms) in enumerate(local(n,(a,c))):
            if i not in w:
                continue
            f=w.pop(i)
            rhs+=2*f*v
            row=[0]*len(cost)
            for r,l,h,k in terms:
                check(0<=l<=h<=[2*n,2*n,4*n,4*n,1][r],r,l,h)
                for x in range(l,h):
                    cost[addr(r,x,n)]-=f*k
                    row[addr(r,x,n)]+=k
            mat.append(row)
            values.append(2*v)
            dual.append(f)
        check(not w,a,c)
        rhs+=sum(min(k*l,k*h) for k,(l,h) in zip(cost,local_bounds(n,(a,c))))
        # Check the small certificates again with explicit lower and upper bound rows.
        for i,(k,(l,h)) in enumerate(zip(cost,local_bounds(n,(a,c)))):
            if k:
                row=[0]*len(cost)
                row[i]=1 if k>0 else -1
                mat.append(row)
                values.append(l if k>0 else -h)
                dual.append(abs(k))
        check(oracle.verify_lp_dual_exact(mat,values,[2000000]*len(cost),dual)==rhs,a,c)
        out.append(F(rhs,2000000*n))
    check(len(seen)==8 and min(out)>6,out)
    print("micro boxes",len(records),"minimum",min(out))

if __name__=='__main__':
    controls()
    finite()
    micro_data,macro_data=json.loads(Path(__file__).with_name('weights.json').read_text())
    small(micro_data)
    large(macro_data)
