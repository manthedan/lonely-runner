"""Exact ordinary-band decision. Use python3 -OB verify.py C a:b [a:b ...]."""
import sys
from fractions import Fraction as F
from math import gcd, ceil
from itertools import product
from collections import Counter

def need(ok,*args):
    if not ok:raise ValueError(args)

def lin(a,b,u=1,v=1):
    return (u*a[0]+v*b[0],u*a[1]+v*b[1])

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def val(a,p):
    return a[0]*p[0]+a[1]*p[1]

def split(poly,z,K):
    sides=([],[])
    for p,r in zip(poly,poly[1:]+poly[:1]):
        a=val(z,p)-K
        b=val(z,r)-K
        if a<=0:sides[0].append(p)
        if a>=0:sides[1].append(p)
        if a*b<0:
            t=F(a,a-b)
            q=lin(p,r,1-t,t)
            for s in sides:s.append(q)
    return sides

def area2(poly):
    return abs(sum(det(a,b) for a,b in zip(poly,poly[1:]+poly[:1])))

class Cut(Exception):pass

class Cell:
    def __init__(self,poly):
        self.poly=poly
        self.memo={}
    def lt(self,z,K):
        if (z,K) not in self.memo:
            a=[val(z,p) for p in self.poly]
            if min(a)<K<max(a):raise Cut(z,K)
            self.memo[z,K]=min(a)<K
        return self.memo[z,K]

def factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p+=1
    if n>1:yield n

def obstruction(mats):
    # For each p only the projective class matters.
    ps=sorted({p for u,w in mats for p in factors(abs(det(u,w)))})
    for digits in product(*(range(p+1) for p in ps)):
        marks={p:(1,a) if a<p else (0,1) for p,a in zip(ps,digits)}
        if all(any(val(u,r)%p==val(w,r)%p==0 for p,r in marks.items()) for u,w in mats):
            return marks
    return None

def case(cell,C,bands,eta):
    lt=cell.lt
    def gt(z,k):
        return lt((-z[0],-z[1]),-k)
    def inside(z):
        return any(gt(z,a) and lt(z,b) for a,b in bands)
    x,y=(1,0),(0,1)
    if inside(y):return 'direct',None
    top=ceil(2*C)
    def rows(t,q,lo):
        R=ceil(F(C,lo))+top
        for i in range(-top,top+1):
            if gt(q,abs(i)):
                for j in range(-R,R+1):
                    z=lin(t,q,i,j)
                    if gt(z,0) and lt(z,C):yield z
    L=set(rows(x,y,eta))
    need(L)
    for z in sorted(L):
        k=1
        while (z[0]*(k+1),z[1]*(k+1)) in L:k+=1
        if lt(z,1) and inside(z) and gt(z,F(C,k+1)):return 'P',None
        for a,b in bands:
            for j in range(1,min(top,k)+1):
                u=min(b,j+1)
                if max(a,j)<u and lt(z,F(u-C,j)):return 'D',None
    mats=[]
    for z in sorted(L):
        for w in sorted(L):
            if not det(z,w):continue
            for j in range(top+1):
                Y=lin(z,w,j,1)
                if not gt(Y,1) or not inside(Y) or not gt(lin(Y,z,1,-2),0):continue
                if all(row in L for row in rows(z,Y,1)):
                    if abs(det(z,Y))==1:return 'unimodular',None
                    mats.append((z,Y))
    marks=obstruction(mats)
    if marks is None:return 'mixed',None
    return 'fail',(sorted(L),marks)

def decide(C,bands):
    need(C>=1 and all(0<=a<b<=2*C for a,b in bands))
    choices=[]
    for a,b in bands:
        if a<1:choices.append(min(b,1)-a)
        if b>C:
            k=ceil(b)-1
            choices.append(F(b-C,k))
    if not choices:return False,{'pure-only':1}
    eta=min(F(1),max(choices))
    top=2*C
    poly=[(0,eta),(0,top),(C,top),(F(eta,2),eta)]
    stack=[poly]
    counts=Counter()
    total=0
    while stack:
        cell=Cell(stack.pop())
        try:
            kind,extra=case(cell,C,bands,eta)
        except Cut as e:
            parts=split(cell.poly,*e.args)
            need(all(area2(p)>0 for p in parts) and sum(map(area2,parts))==area2(cell.poly))
            stack.extend(parts)
            continue
        counts[kind]+=1
        total+=area2(cell.poly)
        if kind=='fail':
            point=tuple(F(sum(a),len(a)) for a in zip(*cell.poly))
            return False,(point,extra)
    need(total==area2(poly))
    return True,dict(sorted(counts.items()))

def controls():
    need(obstruction([((1,0),(0,2))])=={2:(0,1)})
    need(obstruction([((1,0),(0,2)),((0,1),(2,0))]) is None)
    need(obstruction([((1,0),(0,3)),((0,1),(2,0))]) is not None)
    # The determinant thinning rule for all small grids and times, both alternatives.
    counts=Counter()
    for n in range(3,31):
        for q in range(2,4*n+1):
            for a in range(1,q):
                if gcd(a,q)>1:continue
                hits=[v for v in range(1,2*n+1) if n*min(v*a%q,(-v*a)%q)<q]
                v=min(hits)
                need(v<=n)
                for p in (5,7,11):
                    if v%p:continue
                    for w in hits:
                        need(w%v==0 or w%p!=0)
                        counts['multiple' if w%v==0 else 'coprime']+=1
    print('thinning',dict(sorted(counts.items())))
    for C,B,expect in [(F(1),F(1),False),(F(2),F(39,10),False),(F(9,4),F(449,100),False),
                       (F(9,4),F(9,2),True),(F(3,2),F(299,100),True)]:
        ok,info=decide(C,[(F(0),B)])
        need(expect is None or ok==expect,C,B,info)
        print(C,B,ok,info)
if __name__=='__main__':
    if len(sys.argv)>1:print(decide(F(sys.argv[1]),[tuple(map(F,s.split(':'))) for s in sys.argv[2:]]))
    else:controls()
