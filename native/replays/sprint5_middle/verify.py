"""Exact checks for the middle interval argument. Run from the pinned project root."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from model import system
import oracle as O


def check(ok, *data):
    if not ok:
        raise ValueError(data)


def saturation_cost(w, r, steps, use_extra):
    # Sprint 4 near-unit finite models, X_i=i, Y_j=-j-1.
    rows = []
    for d in steps:
        for k in range(d, w-d):
            if gcd(k+r, d) == 1:
                row = [k-d, k, k+d]
                if use_extra:
                    row.extend([-2*k-j-1 for j in (-d, 0, d)])
                rows.append(row)
    rows.sort(key=max)
    masks = {v:sum(1 << i for i, e in enumerate(rows) if v in e) for e in rows for v in e}

    @lru_cache(None)
    def cost(left):
        if not left:
            return 0
        row = rows[(left & -left).bit_length()-1]
        return 1 + min(cost(left & ~masks[v]) for v in row)

    return cost((1 << len(rows))-1)


def controls():
    check(O.verify_g2_barrier_exact() and O.verify_f_kill_mass() and O.verify_239_240_exact())
    check(O.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for V, n in O.CANONICAL_SETS.values():
        check(len(set(V)) == n and 0 <= O.exact_p_N(V, n) <= 1)
    for w, r, D, expect in [(30, 0, (1, 3, 4, 5), (13, 13)), (21, 5, (1, 3, 7), (8, 9))]:
        check(tuple(saturation_cost(w, r, D, m) for m in (True,False)) == expect)
    print("PASS oracle canonical, 1347, G2, F_KILL, 239/240 and near-unit costs (13,13), (8,9)")
    samples = [(22, [1,4,5,6,7,16,25,29,*range(34,48)], 'n22')]
    samples += [(3*m, [*range(1,m),*range(4*m+1,6*m+1)], '3m') for m in range(1,5)]
    samples += [(n, [k*j for j in range(1,n+1)], 'grid') for n in (12,22) for k in (1,2)]
    samples += [(74, [*range(1,70),71,72,73,140], 'tight')]
    for n, V, name in samples:
        check(len(set(V)) == len(V) and max(V) <= 9*n//4)
        miss = [0]*5
        for q in range(1,3*n):
            for a in range(q):
                if gcd(a,q) != 1:
                    continue
                gap = min(min(a*v%q,-a*v%q) for v in V)
                if q <= 2*n:
                    miss[int(q>n)] += int(n*gap >= q)
                if q not in (n,2*n):
                    miss[4] += int(n*gap > q)
                if q <= n:
                    for j in (1,3):
                        b = j*n*a+1
                        z = j*n*q
                        shifted = min(min(b*v%z,-b*v%z) for v in V)
                        miss[2+j//2] += int(n*shifted >= z)
        p = O.exact_p_N(V,n)
        print(name,n,len(V),"P1 P2 S1 S3 ordinary",*miss,"p",p)
        if name in ('grid','tight'):
            check(p == 0 and miss[4] == 0)
        if name in ('grid','n22','3m'):
            check(miss[:3] == [0,0,0])
        if name == '3m':
            check(miss[3] == (1,1,3,3)[n//3-1])
        if name == 'tight':
            check(O.exact_L(V)[0] == F(1,n))


def dual(rows, goal, scale, weights):
    A,b,y = [],[],[]
    for index, weight in weights:
        check(type(index) is int and 0 <= index < len(rows))
        check(type(weight) is int and weight > 0)
        coeff,rhs = rows[index]
        A.append([-x for x in coeff])
        b.append(-rhs)
        y.append(weight)
    c=[-scale*x for x in goal]
    for j,(col,limit) in enumerate(zip(zip(*A),c)):
        slack=sum(x*w for x,w in zip(col,y))-limit
        if slack>0:
            v=[0]*len(goal)
            v[j]=-1
            A.append(v)
            b.append(-1)
            y.append(slack)
    return -F(O.verify_lp_dual_exact(A,b,c,y),scale)


def certificates():
    for N,A,B,loss in [(8,9,4,F(1,72)),(12,7,3,F(1,81)+F(1,216))]:
        C=F(A,B)
        a=1-C*F(1,3)
        threshold=12*N*(F(5,36)*a-loss)
        check(threshold==2)
        check(C-(2-a) <= (2-a)*F(1,3) and 3-C >= F(2,3))
        check(loss==a*F(1,18)+max(0,C*F(1,4)-(4-C)*F(1,3))*F(1,6))
        check(F(3,4)*C<=2-a)
        check((4-C)*F(1,3)>=C-(2-a))
        V,goal,S,gen=system(N,A,B)
        scale,leaves=json.loads((HERE.joinpath('certificate'+str(A)+'.json')).read_text())
        check(type(scale) is int and scale>0)
        sets=[]
        bounds=[]
        for choices,weights in leaves:
            D=dict(choices)
            check(len(D)==len(choices))
            for idx,bit in choices:
                check(type(idx) is int and 0<=idx<len(S))
                check(type(bit) is int and bit in (0,1))
            check(all(any(D[k]!=E[k] for k in D.keys() & E.keys()) for E in sets))
            sets.append(D)
            bound=dual(list(gen(D)),goal,scale,weights)
            check(bound < threshold,C,choices,bound)
            bounds.append(bound)
        check(sum(2**(len(S)-len(d)) for d in sets)==2**len(S))
        print('PASS height',C,'bins',N,'variables',len(V),'leaves',len(sets),
              'max bound',max(bounds),'threshold',threshold,'loss',loss)


def local():
    for r in (2,3,4):
        for b in ((1,5) if r==3 else (3-r,)):
            b%=6
            check(gcd(gcd(r,b),6)==1 and (r+b)%6 not in (1,5))
            check(gcd(gcd(r,(-b-r)%6),6)==1 and (-b-r)%6 not in (1,5))
    for r in (1,5):
        check(any(gcd(gcd(r,b),6)==1 and b%2==0 and (r+b)%3==0 for b in range(6)))
    for r in (1,2,3,4,5):
        check(any(gcd(gcd(r,b),6)==1 and b not in (1,5) for b in range(6)))
    for l,h,p,q,t in [(F(0),F(1,4),64,19,0),(F(1,4),F(1),4,19,15)]:
        for d in (l,h):
            check(p*d+t==F(q*16*d,1+15*d))
    print('PASS primitive residue orientations and both secants')


if __name__ == '__main__':
    controls()
    local()
    certificates()
