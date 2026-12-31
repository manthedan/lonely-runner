"""Exact endpoint sweep at the ordinary scale. No exclusion of isolated witnesses."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N

def check(condition, *data):
    if not condition:
        raise ValueError(data)

def boundary(vs, n):
    # Every arc about 0 is active on both sides of the seam.
    start = Counter()
    end = Counter()
    for v in vs:
        for i in range(v):
            start[F((i+1)*n-1, n*v)] += 1
            end[F(i*n+1, n*v)] += 1
    active = len(vs)
    last = F(0)
    measure = F(0)
    points = set()
    for x in sorted(set(start) | set(end)):
        if not active:
            measure += x-last
        at = active-end[x]
        check(at >= 0)
        right = at+start[x]
        if active and right and not at:
            points.add(x)
        active, last = right, x
    check(active == len(vs))
    check(exact_p_N(vs,n) == measure, vs,n,measure)
    for t in points:
        phases = {(t*v)%1 for v in vs}
        check(min(phases)==F(1,n) and max(phases)==1-F(1,n),t)
    return measure, points

def model(n, edits, step, show=False):
    holes = {n-d for d,k in edits}
    insertions = {k*(n-d) for d,k in edits}
    v = sorted(step*i for i in (set(range(1,n))-holes) | insertions)
    check(len(v)==n-1 and gcd(*v)==step and len(holes)==len(edits))
    check(all(2*k*d<n and k>=2 and d>0 for d,k in edits))
    p, isolated = boundary(v,n)
    grid = {F(a,n*step) for a in range(n*step) if gcd(a,n)==1}
    check(all(min((v0*t)%1 for v0 in v)>=F(1,n) and
              max((v0*t)%1 for v0 in v)<=1-F(1,n) for t in grid))
    nonunit = all(gcd(q,n)>1 for q in holes)
    if not p:
        check(nonunit and isolated == grid,n,edits)
    if nonunit:
        check(isolated == grid,n,edits)
    if show:
        print('N',n,'g',step,'edits',sorted((n-d,k*(n-d)) for d,k in edits),
              'p',p,'isolated',len(isolated),'grid',len(grid),
              'extra isolated',sorted(map(str,isolated-grid)))
    return p, isolated, grid, nonunit

def doubles(vs,n):
    # Count different centers at radius 1/(4N), merging before the sweep.
    least = {}
    for v in vs:
        for a in range(v):
            least.setdefault(F(a,v),v)
    moves = Counter()
    for x,v in least.items():
        r = F(1,4*n*v)
        moves[(x-r)%1] += 1
        moves[(x+r)%1] -= 1
    before = 1
    last = F(0)
    D = F(0)
    for x,change in sorted(moves.items()):
        if before >= 2:
            D += x-last
        before += change
        check(0<=before<=2)
        last = x
    check(before==1)
    return D

def near_miss(q):
    n = q+2
    v = [j for j in range(1,n) if j!=q] + [5*q]
    p,points=boundary(v,n)
    check(not p and points=={F(a,n) for a in range(1,n) if gcd(a,n)==1})
    d=doubles(v,n)
    prediction=sum((2*min(F(1,10*n*q),F(i+5*q-4*n,20*n*q*i))
                    for i in v[:-1] if gcd(i,5*q)==1),F(0))
    check(d==prediction and d>0 and abs(n*d-F(8,175))<=F(9,5*q),q,d,prediction)
    print('one switch at N',n,'p',p,'isolated',len(points),'D',d,'N*D',n*d)

def main():
    runs = Counter()
    for n in range(4,25):
        available = [(d,k) for d in range(1,n) for k in range(2,n) if 2*k*d<n]
        for m in range(3):
            for e in combinations(available,m):
                if len({d for d,k in e})!=m:
                    continue
                p,isolated,grid,nonunit = model(n,e,1)
                runs[m,'count']+=1
                runs[m,'p0']+=int(not p)
                runs[m,'extra']+=int(bool(isolated-grid))
                runs[m,'nonunit_strict']+=int(bool(p and nonunit))
    for m in range(3):
        print('edits',m,'count,p0,extra,positive with only nonunit holes',
              *(runs[m,s] for s in ('count','p0','extra','nonunit_strict')))
    for g in [1,3]:
        p, isolated, grid, unused = model(74,[(4,2),(2,2)],g,True)
        check(not p and len(isolated)==36*g)
    p, isolated, grid, unused = model(10,[(2,2)],1,True)
    check(p>0 and isolated==grid)
    p, isolated, grid, unused = model(10,[(1,2)],1,True)
    check(p>0 and F(9,20) in isolated-grid)
    for n in range(4,40):
        plus = list(range(1,n+1))
        p,points = boundary(plus,n)
        check(not p and not points,n)
    for q in (210,420):
        near_miss(q)
    print('36 overfull lists have zero strict length and no isolated time at scale N.')
if __name__ == '__main__':
    main()
