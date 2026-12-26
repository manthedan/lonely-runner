"""Exact checks for the four-interval argument."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle


def require(ok,*args):
    if not ok:
        raise ArithmeticError(args)


def bounds():
    tail=sum(F(1,p*p) for p in (5,7,11,13))+F(1,42)
    require(tail<F(1,10))
    for k in range(3,1004):
        t=6*k
        require(F(1,(t-1)**2)+F(1,(t+1)**2)<=F(2,(t-4)*(t+2)))
    for u in (F(0),F(1,4),F(1,3)):
        b=1-2*u-F(1,160)
        if u<=F(1,4):
            require((u+F(2,9))*b>F(19,90))
        if u>=F(1,4):
            require((u-F(1,9))*b>F(1,15))
    print('prime tail',tail,'endpoint inequalities passed')


def rows():
    cases=0
    for n in (1001,1602,2003,2404,3004):
        H=9*n//4
        J={v for v in range(1,H+1,2) if 4*n<5*v<6*n}
        for q in range(4*(799*n//1600+1),2*n,4):
            require(400*q>799*n)
            require(2*len({q-v for v in J}-J)<=2*n-q+2)
            for h in J:
                if gcd(h,q)>1:
                    continue
                a=pow(h,-1,q)
                require(oracle.dist_to_int(F(a*h,q))*n<1)
                require(min(q+h,2*q-h)>H)
                cases+=1
    require(cases>0)
    print('even upper order reflections',cases)


bounds()
rows()
