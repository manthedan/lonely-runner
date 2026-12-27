"""Exact normalization, residue masks and grid controls for the joint implication."""
from fractions import Fraction as F
from math import gcd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N

def require(b):
    if not b:
        raise ValueError('failed check')

floor=F(5,12)
force=2*2*floor/(8*6)
require(force==F(5,144))
def surviving():
    found=[]
    counts=[0]*7
    for i in range(64):
        S=tuple(r for r in range(6) if (i>>r)&1)
        if all(r in S for r in (1,5)) and all(r in S for r in (2,4)) and 3 in S:
            found.append(S)
        else:
            counts[len(S)] += 1
    require(counts==[1,6,15,20,15,5,0])
    require(found==[(1,2,3,4,5),(0,1,2,3,4,5)] or found==[(0,1,2,3,4,5),(1,2,3,4,5)])
    print('excluded counts by size',counts,'remaining masks',found)
def controls(n):
    H=9*n//4
    total=0
    for g in (1,2):
        V=set(range(g,g*(n+1),g))
        require(max(V)<=H and exact_p_N(sorted(V),n)==0)
        means=tuple(sum(1 for v in V if n<v and 4*v<7*n and v%6==r) for r in range(6))
        for r,m in enumerate(means):
            if g==1 or r%2:
                require(m==0)
            else:
                require(abs(8*m-n)<=8)
        for q in range(1,3*n):
            if q==n or 2*n<=q<=H:
                continue
            for b in range(q):
                if gcd(b,q)==1:
                    require(any(n*min((v*b)%q,(-v*b)%q)<=q for v in V))
                    total+=1
    return total
surviving()
print('grid controls, reduced rows',sum(controls(n) for n in (6,7,12,15,21,22,24,30)))
print('separation supplied by the upper unit classes',force)
require(F(1,324)/(84+3+1+94)==F(1,58968))
require(1152041666465-96*12000000000==41666465)
print('support implications OK')
