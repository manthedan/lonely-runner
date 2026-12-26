"""Arithmetic controls for upper-half gaps. Run at project root under python3 -OB."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int

def check(ok,*why):
    if not ok: raise ArithmeticError(why)

def rows():
    tested=direct=last=0
    for n in range(3,121):
        for x in range(1,n//2+1):
            count={}; end=set()
            for q in range(n+x+1,2*n+1):
                if gcd(q,x)!=1: continue
                a=pow(x,-1,q)
                labels={j*q+r for j in (1,2) for r in (-x,0,x) if j*q+r<=3*n}
                if n<=24:
                    hits={v for v in range(1,3*n+1) if n*dist_to_int(F(v*a,q))<1}
                    check(hits==labels|{x},'oracle',n,x,q)
                    direct+=1
                tested+=1
                for v in labels:
                    check(v>n and v<=3*n,'range',n,x,q,v)
                    count[v]=count.get(v,0)+1
                    if q>2*n-x:
                        check(v not in end,'end collision',n,x,q,v)
                        end.add(v)
                if q>2*n-x:last+=1
            check(max(count.values(),default=0)<=3,'reuse',n,x)
    print('ordinary rows, direct oracle, terminal rows',tested,direct,last)

def mu(a):
    if a<F(1,4): return F(2,3)*a
    return F(1,6)+F(1,2)*(min(a,F(1,2))-F(1,4)+min(F(1,12),max(F(0),3*a-F(7,8))))

def constants():
    for a in [F(0),F(1,4),F(7,24),F(23,72),F(1,2),F(1)]:
        check(mu(a)<=F(35,46)*a,'packing envelope',a)
    check(mu(F(23,72))==F(35,46)*F(23,72),'join')
    P=401
    product=F(1)
    for p in range(3,P+1,2):
        if all(p%d for d in range(2,p)):
            product*=1+F(1,p*(p-1))
    check(product*F(P,P-1)<F(13,10),'product')
    check(F(13,10)*F(35,46)==F(91,92),'final')
    print('envelope 35/46, product < 13/10, factor 91/92')

def chains():
    total=0
    for n in range(3,501):
        for m in range(1,n//2+1,2):
            levels=0;k=m
            while 4*k<=n:
                k*=2;levels+=1
            a,b=0,0
            for _ in range(levels):
                a,b=b,max(b,1+a)
            check(b==(levels+1)//2,'even only')
            check(max(b,1+a)-b==int(levels%2==0),'bonus')
            check((levels%2==0)==any(2*4**j*m<=n<4*4**j*m for j in range(n.bit_length())),'tail')
            total+=1
    print('chain controls',total)
if __name__=='__main__':
    rows();chains();constants()
