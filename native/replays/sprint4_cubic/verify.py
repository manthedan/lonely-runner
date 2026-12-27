from formula import measure,singleton,pair
from math import gcd
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from collections import defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N

def check(ok,*err):
    if not ok:raise ArithmeticError(err)

def oracle(n,D):
    return exact_p_N((set(range(1,n))-set(D))|{2*x for x in D},n)

def run():
    counts=[0]*4
    e=0
    for n in range(3,23):
        Q=list(range(n//2+1,n))
        coeff={}
        for k in range(len(Q)+1):
            for D in combinations(Q,k):
                v=measure(n,D)
                w=oracle(n,D)
                check(v==w,n,D,v,w)
                if k<=3:
                    c=w-sum(coeff[T] for j in range(k) for T in combinations(D,j))
                    coeff[D]=c
                    if k==3:
                        expect=0
                        for q,r in combinations(D,2):
                            if gcd(q,r)==1:
                                m,l,z=pair(n,q,r)
                                if z in D:expect-=l
                        check(c==expect and c<=0,n,D,c,expect)
                    if c:counts[k]+=1
                e+=1
        if n==8:check(coeff[(5,6,7)]==-F(1,70))
    print('all direct oracle masses through n=22',e,'nonzero coefficients by order',counts)
    nb=0
    for n in range(3,140):
        Q=list(range(n//2+1,n))
        for q,r in combinations(Q,2):
            if gcd(q,r)!=1:continue
            m,l,z=pair(n,q,r)
            check((m,l,z)==pair(n,r,q),n,q,r)
            check(0<=l<=m and m>0 and (l>0)==(z!=None),n,q,r)
            if z!=None:
                check(z in Q and z!=q and z!=r,n,q,r)
                check(2*z in (q+r,2*q+r,q+2*r),n,q,r)
                if q%2==r%2:check(l==m)
            nb+=1
    print('coprime pair intervals',nb)
    for n in (32,74,101,141):
        for D in (range(n//2+1,n),range(n//2+1,n,3),range(2*n//3+1,n,2),[n-2,n-1]):
            check(measure(n,D)==oracle(n,D),n,D)
    check(measure(74,[70,72])==0)
    print('larger lists checked',16)
if __name__=='__main__':run()
