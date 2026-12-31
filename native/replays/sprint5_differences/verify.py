"""Independent of numerical optimization. Run with python3 -OB from the base root."""
from fractions import Fraction as F
from math import gcd, prod
from pathlib import Path
import gzip
import json
import sys
from system import base,pairs,check,contradiction,cuts,split
D=Path(__file__).resolve().parent
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle


def certificate():
    N,L,R=16,18,24
    C=6*N
    B=base(N,L,R)
    P=pairs(N,L,R)
    check((len(B),len(P))==(2780,100))
    with gzip.open(D/'tree.json.gz','rt') as f:
        T=json.load(f)
    stats=[0,0,0,0]
    used=set()
    def branch(tree,low,up,depth):
        stats[0]+=1
        stats[1]=max(stats[1],depth)
        if isinstance(tree,list):
            check(len(tree)==3)
            for child,(a,b) in zip(tree[1:],split(low,up,tree[0])):
                branch(child,a,b,depth+1)
            return
        check(type(tree) is dict and set(tree)=={'w'})
        extra=cuts(P,low,up)
        check(extra is not None)
        w=tree['w']
        gap=contradiction(B+extra,w)
        check(gap>0,'invalid leaf',stats[0],gap)
        stats[2]+=1
        stats[3]+=len(w)
        used.update(i for i,_ in w if i<len(B))
    branch(T,[0]*C,[1]*C,0)
    check(stats[:3]==[667,16,334])
    print('base rows',len(B),'used',len(used),'nonlinear pairs',len(P))
    print('nodes depth leaves positive_weights',*stats)

def moments():
    primes=[p for p in range(3,512,2) if all(p%d for d in range(2,p))]
    for r,cap in [(1,F(4,3)),(2,2)]:
        # p>511: ( (p/(p-1))^r -1 )/p <= 3/(p-1)^2
        partial=prod(1+F(F(p,p-1)**r-1,p) for p in primes)
        check(partial*F(510,507)<cap)
    for t in [F(1,5),F(2,5)]:
        check(F(2,3)*(1-F(1,8*t))>t)
    check(15*F(3,4)*2*24**2==12960<16384 and 2*24**2<16384)
    # Coupling transition matrices have diagonal excluded up to a permutation.
    for p in primes[:10]:
        for sign in (-1,1):
            for x in range(p):
                check(sum((y+sign*x)%p!=0 for y in range(p))==p-1)
                check((p-1)>=2)
                for z in range(p):
                    check(sum(bool((y+sign*x)%p and (y+sign*z)%p) for y in range(p))==p-2+int(x==z))
    print('Euler moments, endpoints, gap constants and coupling Gram matrices passed')

def row_test():
    cnt=brute=triples=0
    seen=set()
    for n in range(4,42):
        H=9*n//4
        for q in range(n+1,3*n):
            if 2*n<=q<=H:
                continue
            for x in range(1,q):
                if gcd(x,q)!=1:
                    continue
                if q<2*n:
                    if 8*q<9*n and x>n:
                        continue
                    labels={x,q,2*q,q-x,q+x,2*q-x,2*q+x,3*q-x}
                else:
                    if 2*x>=q:
                        continue
                    labels={x,2*x,q-x,q-2*x}
                b=pow(x,-1,q)
                actual={u for u in range(1,H+1) if n*min(b*u%q,-b*u%q)<=q}
                check(actual=={u for u in labels if 1<=u<=H},n,q,x,b,actual)
                if n<=13:
                    check(actual=={u for u in range(1,H+1) if oracle.dist_to_int(F(b*u,q))<=F(1,n)})
                    brute+=1
                cnt+=1
                check((n,q,b) not in seen)
                seen.add((n,q,b))
        for d in range(1,n+1):
            for v in range(n+1,H+1):
                if gcd(d,v)!=1:
                    continue
                for h in (v-d,v+d):
                    if not (h%2 and 9*n<8*h<12*n):
                        continue
                    orders=[]
                    if min(v,h)*8>9*n and v+h<3*n:
                        orders.append((v+h,min(v,h)))
                    if h==v-d and 4*(v+d)>9*n and v<2*n:
                        orders.append((v,d))
                    for q,x in orders:
                        b=pow(x,-1,q)
                        actual={u for u in range(1,H+1) if n*min(b*u%q,-b*u%q)<=q}
                        check(actual=={h,v,d},n,v,h,d,actual)
                        triples+=1
    print('ordinary rows',cnt,'Fraction comparisons',brute,'cross-band triples',triples)

def controls():
    check(oracle.verify_g2_barrier_exact() and oracle.verify_239_240_exact())
    check(oracle.verify_f_kill_mass())
    oracle.verify_wave10_examples()
    check(oracle.exact_L([1,3,4,7])[0]==F(1,5))
    print('G2, 239/240, F_KILL including two-sided saturation, wave10 and 1347 passed')
    print('name n size fits ordinary_misses p(V) rough_selected/available_P5')
    def show(name,V,n):
        V=set(V)
        cnt=sum(oracle.exact_K_at_M(V,n,q) for q in range(1,3*n) if q not in (n,2*n))
        pv=oracle.exact_p_N(V,n)
        S={h for h in range(1,2*n) if 9*n<8*h<12*n and gcd(h,30)==1}
        print(name,n,len(V),max(V)<=9*n//4,cnt,pv,str(len(V&S))+'/'+str(len(S)))
        check(pv>0 or cnt==0)
        return cnt,pv
    for key,(V,n) in oracle.CANONICAL_SETS.items():
        show(key,V,n)
    for g in (1,2):
        check(show('grid'+str(g),[g*i for i in range(1,41)],40)==(0,0))
    check(show('n22',[1,4,5,6,7,16,25,29,*range(34,48)],22)[0]==4)
    for m in [1,2,3,5,11]:
        show('3m',[*range(1,m),*range(4*m+1,6*m+1)],3*m)
    V=(set(range(1,74))-{70,72})|{140,144}
    check(show('sprint4_tight',V,74)==(0,0))
    check(all(74*min(v%74,-v%74)>=74 for v in V))
    # A surrogate saturating all near-unit orders in a two-sided collar of 2.
    n=80
    collar={q for q in range(1,9*n//4+1) if 8*abs(q-2*n)<n and 10*oracle.euler_phi(q)>=9*q}
    V=set(range(1,n+1-len(collar)))|collar
    check(len(V)==n and collar and min(collar)<2*n<max(collar))
    check(show('near_unit_collar',V,n)[0]>0)
    print('collar labels',*sorted(collar))

if __name__=='__main__':
    moments()
    row_test()
    certificate()
    controls()
