"""Check the compressed calculation without using its own tables as an oracle."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N
from sweep import components, ratio


def need(value,*detail):
    if not value:
        raise ArithmeticError(detail)


def one(n,D,oracle):
    a,b,c=components(n,iter(D))
    dset=set(range(1,n))-D
    s=F(0)
    for q in D:
        cut=max([F(q,j) for j in dset if j%q==0]+[F(0)])
        s+=F(2*n,q)*sum((max(0,F(n-q,j)-cut) for j in range(n-q,n) if gcd(j,q)==1),F(0))
    u=sum((F(n*(q+h-n),q*h) for q in D for h in D if q+h>n and gcd(q,h)==1),F(0))
    need(F(a*n*n,c)==s and F(b*n*n,c)==u,n,D)
    if oracle:
        need(F(a+b,c)==(exact_p_N(sorted(dset),n) if dset else 1),n,D)
    return 1


def check():
    tests=sum(one(n,{q for q in range(1,n) if i>>(q-1)&1},True)
              for n in range(3,12) for i in range(2**(n-1)))
    print('complete small subset checks',tests)
    rows=0
    for n in (12,17,21,24,31,60,73,96,103,180):
        for r in (2,3,5,7,11):
            for s in (1,2,3):
                rows+=one(n,{q for q in range(1,n) if (q*q+s*q+n)%r < r//2},False)
    print('direct formula checks',rows)
    for bad in ((2,[]),(3,[0]),(7,[1,1]),(8,[8]),(8,[False])):
        try:
            components(*bad)
        except ValueError:
            continue
        raise ArithmeticError(bad)
    need(ratio(10**5000+1,3)=='1'+'0'*4999+'1/3')
    for n in (239,1024,4096):
        a,b,c=components(n,range(1,n))
        need(a+b==c and a>0 and b>0)
        a,b,c=components(n,range(2,n))
        need(F(a+b,c)==F(n-2,n))
        a,b,c=components(n,[])
        need(a+b==0)
    print('dense and empty controls through 4096, five invalid inputs and 5001-digit ratio')
    print('PASS')


check()
