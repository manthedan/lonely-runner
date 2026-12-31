"""Exact all-double formula including the pair correction and shifts of the deletion set."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'beyond'))
from cells import check,with_oracle

def sums(N,H):
    doubled=set(H)
    check(7*max(H)<N)
    base=extra=pairs=F(0)
    for d in H:
        q=N-d
        for f in range(d,2*d):
            if gcd(q,f)>1: continue
            w=F(2,N*q)*(F(d,f)-F(1,2))
            if f%2:base+=w
            elif d-f//2 not in doubled:extra+=w
        for e in H:
            if e>=d or gcd(q,N-e)>1:continue
            if (d-e)%2==0 and (d+e)//2 in doubled:continue
            pairs+=F(d+e,N*q*(N-e))
    return base,extra,pairs

def whole(N,H):
    qs=[N-d for d in H]
    s,p,c=with_oracle(N,1,qs,[2*q for q in qs])
    base,extra,pairs=sums(N,H)
    check(s==base+extra and p==pairs,N,H,p,pairs)
    return s+p

def small():
    n=0
    for N,L in ((30,4),(37,5),(39,5)):
        for k in range(1,L+1):
            for H in combinations(range(1,L+1),k):
                whole(N,H)
                n+=1
    print('Complete-list oracle and corrected placements',n)
    for N,m in [(45,5),(81,9),(92,10),(100,11),(150,14)]:
        full=whole(N,range(1,m+1))
        price,d=min((whole(N,[i for i in range(1,m+2) if i!=d]),d) for d in range(m//2+1,m+1))
        check((price<full)==(N in (92,100,150)))
        print('Single moved location N, m, kept depth, exact gain, ppm',N,m,d,full-price,((full-price)*10**6)//full)

def selected():
    for m in (50,100,200,400):
        L=m+m//10
        N=100*L**2+1
        primes=[p for p in range(3,10*L,2) if all(p%k for k in range(2,p) if k*k<=p)]
        def score(i):
            return i*prod((F(p-1,p) for p in primes if (N-i)%p==0),start=F(1))
        H=sorted(range(1,L+1),key=score)[:m]
        check(set(range(1,L//2+1)).issubset(H))
        base,extra,pairs=sums(N,H)
        check(not extra)
        ref=sum(sums(N,range(1,m+1)))
        gain=ref-base-pairs
        print('Arithmetic placement N, m, restored sites, saved ppm',N,m,L-m,gain*10**6//ref)

if __name__=='__main__':
    small()
    selected()
