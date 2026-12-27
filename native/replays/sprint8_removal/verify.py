"""Finite arithmetic for the primitive removal application, not a test of convergence."""
from math import gcd
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle

def need(test,*data):
    if not test:raise ValueError(data)

def rows(n,C,q,h):
    H=int(n*C)
    m=(q-1)//n
    out=set()
    for i in range(-m,m+1):
        for j in range(-2*int(C)-4,2*int(C)+5):
            v=i*h+j*q
            if 1<=v<=H:out.add(v)
    return out

def controls():
    total=0
    for n in range(3,16):
        for C in (F(1),F(3,2),F(9,4),F(11,4)):
            H=int(n*C)
            for q in range(n+1,2*H+1):
                for h in range(1,(q+1)//2):
                    if gcd(q,h)>1:continue
                    a=pow(h,-1,q)
                    got=rows(n,C,q,h)
                    need(h in got)
                    need(got=={v for v in range(1,H+1) if n*min((a*v)%q,(-a*v)%q)<q})
                    y=F(q,n)-F(1,10000*n*n)
                    x=F(h,q)*y+F(1,1000000*n**4)
                    ints=set()
                    for i in range(-6,7):
                        for j in range(-8,9):
                            if abs(i)<y and 0<i*x+j*y<C:
                                ints.add(i*h+j*q)
                    need(ints==got,n,C,q,h,ints,got)
                    total+=1
    print('strict lists and inward perturbations',total)

def projected():
    cases=0
    for M in (5,7,11):
        for k in (2,3,4):
            V=[(1,i) for i in range(k)]
            counts={}
            marginals=[{} for _ in V]
            match={(i,4*i%M) for i in range(M)}
            for t in product(range(M),repeat=k):
                x=sum(t)%M
                y=sum(i*t[i] for i in range(k))%M
                counts[x,y]=counts.get((x,y),0)+1
                if (x,y) not in match:continue
                for j in range(k):
                    sub=t[:j]+t[j+1:]
                    need(sub not in marginals[j])
                    marginals[j][sub]=(x,y)
            need(len(counts)==M*M and set(counts.values())=={M**(k-2)})
            need(all(len(m)==M**(k-1) for m in marginals))
            cases+=1
    print('uniform proper faces with singular complete matching',cases)

def strict():
    nums=[0,0,0]
    for n in range(3,9):
        H=n+1
        for mask in range(1,2**H):
            V={v for v in range(1,H+1) if mask>>(v-1)&1}
            W=set(V)
            for q in range(1,n+1):
                if not any(v%q==0 for v in W):W.add(q)
            for q in range(n+1,2*H+1):
                for h in range(1,(q+1)//2):
                    if gcd(h,q)>1:continue
                    if W.isdisjoint(rows(n,F(H,n),q,h)):W.add(h)
            need(V<=W and max(W)<=H and oracle.exact_L(W)[0]<F(1,n))
            nums[0]+=1
            if oracle.exact_p_N(V,n)==0:
                nums[1]+=1
                if W!=V:nums[2]+=1
    print('finite repairs, zero original measure, equality requiring additions',*nums)

projected()
strict()
controls()
