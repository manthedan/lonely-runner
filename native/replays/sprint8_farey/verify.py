"""Exact finite controls for the Farey comparison."""
from fractions import Fraction as F
from math import gcd
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle

def need(test,*data):
    if not test:raise ValueError(data)

def compare(n,H,V):
    p=oracle.exact_p_N(V,n)
    K=oracle.exact_K(V,n,2*H)
    need(K*K<=24*H**4*p and p*n*H<=12*K,n,H,V,p,K)
    return p,K

def small():
    cases=0
    for H in range(2,9):
        for mask in range(1,2**H):
            V=[1+i for i in range(H) if mask>>i&1]
            for n in range(2,H+1):
                compare(n,H,V)
                cases+=1
    print('exhaustive comparisons',cases)

def gaps():
    totals=[0,0]
    for n,H in ((9,10),(13,14),(17,31),(22,47),(40,40),(57,121)):
        used=set()
        for u in range(1,(n-1)//4+1):
            for a in range(u):
                if gcd(a,u)!=1:continue
                for sign in (1,-1):
                    if not a and sign<0: base=u
                    else:base=a
                    Q=[q for q in range(3*H//2+1,2*H+1) if (base*q+sign)%u==0]
                    need(4*u*len(Q)>=H and Q[-1]+u>2*H)
                    for q in Q:
                        b=(base*q+sign)//u
                        need(0<b<q and gcd(b,q)==1 and (b,q) not in used)
                        used.add((b,q))
                        for w in range(1,H+1):
                            safe=n*min((w*b)%q,(-w*b)%q)>q
                            need(safe or (w%u==0 and n*(w//u)<=Q[-1]))
                        totals[1]+=1
                    totals[0]+=1
    print('small-denominator sides and distinct fractions',*totals)

def family(n,H,E):
    need(gcd(*E)>1)
    need(all(2*H*(n-q)<n*(H-q) for q in E))
    V=[w for w in range(1,H+1) if all(w%q for q in E)]
    p,K=compare(n,H,V)
    terms=[F(2*(n-q),n*q*(h+q*((H-h)//q))) for q in E for h in range(1,q) if gcd(h,q)==1]
    need(p==sum(terms,F(0)) and K==len(terms)==sum(oracle.euler_phi(q) for q in E))
    if len(E)==1 and 4*E[0]==3*n:
        need(3*n*H*p>=2*K)
    return K

def examples():
    cases=0
    for n in range(6,26):
        p,K=compare(n,n,range(2,n+1))
        need(K<=2*n and p>=F(n-2,2*n*n))
        p,K=compare(n,n,range(1,n-1))
        need(K>=oracle.euler_phi(n-1))
        need(p<=sum(F(1,n*u*(n-1-u)) for u in range(1,n-1)))
        for H in (n+3,2*n):
            for l in (2,3):
                E=[q for q in range(l,n,l) if 2*H*(n-q)<n*(H-q)]
                if E:family(n,H,E);cases+=1
    print('exact hole families',cases,'and capped pairs',20)
    for n,H,E in ((16,32,[12]),(20,80,[15]),(32,72,[24,26,28,30]),(47,64,[42,45])):
        print('family',n,H,E,'misses',family(n,H,E))

small()
gaps()
examples()
