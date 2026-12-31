"""Finite checks for the supplement. The parent replay checks the integer tree."""
from itertools import combinations
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'sprint5_differences'))
from system import check


def digits():
    cases=0
    for m in (3,5,7,9,11,13,2,4,8,16,32):
        units=[a for a in range(m) if gcd(a,m)==1]
        for p in ([0,1] if m%2==0 else [0]):
            left=list(range(p,m,2)) if m%2==0 else list(range(m))
            right=list(range(1-p,m,2)) if m%2==0 else list(range(m))
            n=len(left)
            for t in range((2*n+2)//3,len(units)+1):
                for W in combinations(units,t):
                    check(F(n-t,t)<=F(1,2))
                    for s in (-1,1):
                        A=[[int((v+s*d)%m in W) for v in right] for d in left]
                        check(all(sum(line)==t for line in A))
                        check(all(sum(col)==t for col in zip(*A)))
                        for a in W:
                            check(sorted((a-s*d)%m for d in left)==right)
                        cases+=1
    print('finite transition matrices checked',cases)

def crt():
    w2={1,3,7}
    w5={1,2,3,4}
    w7={1,2,3,5,6}
    m=8*3*5*7
    W={a for a in range(m) if a%8 in w2 and a%3 and a%5 in w5 and a%7 in w7}
    check(len(W)==2*len(w2)*len(w5)*len(w7))
    for p in (0,1):
        for s in (-1,1):
            for x in range(p,m,2):
                check(sum((y+s*x)%m in W for y in range(1-p,m,2))==len(W))
    for p in (11,13,17):
        check(sum((a+b*m)%p==0 for a in W for b in range(p))==len(W))
    print('CRT product',m,'admissible residues',len(W),'density among odd labels',F(2*len(W),m))

if __name__=='__main__':
    digits()
    crt()
