"""Finite controls for the contact argument, using exact distance numerators."""
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int

def require(ok,*where):
    if not ok:
        raise ArithmeticError(where)

def actual(n,q,x):
    a=pow(x,-1,q)
    found=set()
    for v in range(1,5*n//2+1):
        r=v*a%q
        d=n*min(r,q-r)
        require(d!=q,n,q,x,v)
        if d<q:
            found.add(v)
    return found

def controls():
    cnt=Counter()
    for n in [*range(4,69,4),72,84,96,100,112,124,156]:
        H=5*n//2
        g1=set(range(1,n+1))
        g2=set(range(2,2*n+1,2))
        alt=set(range(1,n//2+1))|set(range(1,3*n//2,2))
        high=set(range(n+1,2*n+1))
        require(len(alt)==n and len(g1^alt)==n//2 and len(g2^alt)>=n)
        for q in range(n+1,2*n):
            for h in range(1,q//2+1):
                if gcd(h,q)>1:
                    continue
                hits=actual(n,q,h)
                if h==1:
                    require(hits=={v for v in range(1,H+1)
                            if dist_to_int(Fraction(v,q))<Fraction(1,n)})
                formula={j*q+s*h for j in range(4) for s in (-1,0,1) if 1<=j*q+s*h<=H}
                require(hits==formula,n,q,h,hits,formula)
                require(all(hits&V for V in (g1,g2,alt,high)),n,q,h,hits)
                cnt['signed rows']+=1
                if q+h>H and 2*q-h>H:
                    require(hits=={h,q-h,q})
                    cnt['triples']+=1
                if 2*q-h>H and q+h<=H:
                    require(hits=={h,q-h,q,q+h})
                    cnt['seed and fill rows']+=1
                if 2*q>3*n and q%2==0:
                    require(all(v%2 for v in hits-{q}))
                    cnt['terminal evens']+=1
        lost=0
        for y in range(2*n//3+1,n):
            if not ((6*y>5*n and y%2==0) or (4*y<3*n and y%4==2)):
                continue
            hits=actual(n,y,1)
            require(hits==set(range(y,H+1,y)))
            require(all(hits&V for V in (g1,g2,high)))
            if not hits&alt:
                lost+=1
            cnt['lower orders']+=1
        if n>=24:
            require(lost>0)
    print('modular rows and two decoys',sorted(cnt.items()))

def propagation():
    cnt=Counter()
    for n in (103,120,127,184,215,253,302,361,432,500):
        H=5*n//2
        k=2*n-1
        signed=set()
        for h in range(1,k//2+1):
            if gcd(k,h)>1:
                continue
            a=actual(n,k,h)-{k}
            require(a=={v for v in (h,k-h,k+h,2*k-h) if v<=H})
            require(not a&signed)
            signed.update(a)
            cnt['disjoint lists']+=1
        for y in range(2*n//3+1,3*n//4+1):
            if 4*y>=3*n or y%4!=2:
                continue
            h=3*y-k
            z=2*k-3*y
            require(0<2*h<k and z%4==0 and 3*z>5*n and z<2*n)
            require(3*y in actual(n,y,1) and z in actual(n,z//2,1))
            if gcd(k,h)==1:
                require({3*y,z}<=actual(n,k,h))
                cnt['collisions']+=1
        for h in range(3*n//4,5*n//4):
            for j in range(h+2,h+n//12+1,2):
                q=k+h-j
                require(q%2==1 and n<q<2*n)
                if gcd(h,k-j)>1:
                    continue
                require(actual(n,q,h)=={h,q,k-j})
                cnt['jumps']+=1
                for z in range(j+2,h+n//12+1,2):
                    require(gcd(j,k-z)==gcd(j,k+j-z))
                    if gcd(j,k-z)==1:
                        cnt['paths']+=1
    for p in range(3,2048,2):
        require((p-2)*p*p>=(p-1)**3)
    print('reflections',sorted(cnt.items()))
    require(min(cnt.values())>0)

controls()
propagation()
print('PASS contact and lower bands')
