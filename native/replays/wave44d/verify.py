from itertools import combinations, product
from fractions import Fraction as F
from math import lcm, comb, gcd

def check(ok, info):
    if not ok:
        raise ValueError(info)

def strips(points, v, D, w):
    x = sorted(set(v*t % D for t in points))
    for a in x:
        yield [t for t in points if (v*t-a)%D >= w]

def survives(points, u, v, D, w):
    chosen = []
    for t in points:
        if all(w <= u*(t-s)%D <= D-w and w <= v*(t-s)%D <= D-w for s in chosen):
            chosen.append(t)
            if len(chosen)==3:
                return True
    for left in strips(points, u, D, w):
        if not left:
            return False
        x = sorted(v*t % D for t in left)
        if x[-1]-x[0] < w or any(b-a > D-w for a,b in zip(x,x[1:])):
            return False
    return True

def box(k,N):
    q = k+1
    D = q*lcm(*range(1,N+1))
    h = D//q
    speeds = range(1,N+1)
    grid = list(dict.fromkeys(D//(q*n)*i for n in speeds for i in range(q*n)))
    good = {v:sum(1<<i for i,t in enumerate(grid) if h<=v*t%D<=D-h) for v in speeds}
    count = 0
    for A in combinations(speeds,k-2):
        bits = -1
        for v in A:
            bits &= good[v]
        pts = []
        while bits and len(pts)<10:
            b = bits & -bits
            pts.append(grid[b.bit_length()-1])
            bits -= b
        for u,v in combinations(sorted(set(speeds)-set(A)),2):
            if not survives(pts[:10],u,v,D,2*h):
                while bits:
                    b = bits & -bits
                    pts.append(grid[b.bit_length()-1])
                    bits -= b
                if not survives(pts[:30],u,v,D,2*h) and not survives(pts,u,v,D,2*h):
                    contact(A,u,v,q)
                    contact(A,v,u,q)
            count += 1
    check(count == comb(N,k)*comb(k,2),count)
    print(k,N,count,flush=True)

def contact(A,u,v,q):
    # closed combs at radius 1/q - 1/(q*M)
    R = lcm(*A,u,v)
    M = 16*R*R
    D = R*q*M
    h = R*(M-1)
    for a in A:
        for i in range(a):
            s = (i*D+h)//a + h//u
            arcs = []
            for x in (*A,u):
                for j in range(-1,x+1):
                    c = j*D//x + (s%(D//u) if x==u else 0)
                    arcs.append((c-h//x,c+h//x))
            end = 0
            gaps = []
            for l,r in sorted(arcs):
                if l>end and end<D:
                    gaps.append((v*end,v*min(l,D)))
                end = max(end,r)
            for b,_ in gaps:
                if all((l-b)%D+r-l<=2*h for l,r in gaps):
                    raise ValueError((A,u,v,s,b,D))
            check(gaps,(A,u))

def ledger():
    X = (1,2,3,4,6,9)
    Y = (2,3,4,5,6,8)
    rows = [
        ((1,2,3,4,5),(0,46,38,47,72),94,F(15,94)),
        ((1,2,3,4,5),(0,8,9,7,2),17,F(11,68)),
        ((1,2,3,4,5,6),(0,39,37,51,62,54),67,F(9,67)),
        ((1,2,3,4,5,6),(0,6,5,6,7,4),15,F(23,165)),
        (Y,(0,29,17,0,16,22),30,F(2,15)),
        (Y,(0,9,7,8,8,4),17,F(26,187))]
    for V,B in [(X,(2,3,4,6)),((1,2,3,4,7,9),(2,3,4)),
                ((1,2,3,4,8,12),(2,3,4,8)),((1,3,4,5,6,9),(3,4,5,6)),
                ((2,3,4,5,6,9),(4,6,9))]:
        rows.append((V,tuple(int(v in B) for v in V),2,F(3,22)))
    collisions = []
    for V,P,m,L in rows:
        Z = list(zip(V,P))
        c = max(sum((u*(m*i-a)+b*v)%(m*v)==0 for u,b in Z)
                for v,a in Z for i in range(v))
        best = F(0)
        for v,a in Z:
            for u,b in Z:
                D = m*(u+v)
                for i in range(u+v):
                    t = m*i-a-b
                    best = max(best,F(min(min(r,D-r) for r in
                        ((x*t+y*(u+v))%D for x,y in Z)),D))
        check(best==L,(V,best))
        print(V,P,c,len(V)-c,best)
        collisions.append(c)
    check(collisions == [1,1,1,1,2,1,2,3,2,2,3],collisions)
    tables = []
    for B in [(),(2,3,4,6),*((x,) for x in X)]:
        hist = [0]*7
        for e in product((-1,0,1),repeat=6):
            if sum(a*v for a,v in zip(e,X))==0:
                hist[sum(map(abs,e))] += (-1)**sum(abs(a) for a,v in zip(e,X) if v not in B)
        tables.append(hist[3:6])
        check(hist[:3]==[1,0,0] and hist[6]==0,hist)
        print(B,hist)
    check(tables==[[-8,12,-6],[-4,-4,-2],[0,-8,2],[0,-4,6],[4,-4,2],[0,-4,6],[0,-4,6],[-4,0,2]],tables)

def halves(k,N):
    q = k+1
    speeds = range(1,N+1)
    D = 2*q*lcm(*speeds)
    grid = sorted({(q*i+2)*D//(2*q*v) for v in speeds for i in range(2*v)})
    masks = [{v:sum(1<<i for i,t in enumerate(grid)
                    if D//q <= (v*t+b*D//2)%D <= D-D//q)
              for v in speeds} for b in range(2)]
    count = 0
    for A in combinations(speeds,k-2):
        bits = -1
        for v in A:
            bits &= masks[0][v]
        rest = sorted(set(speeds)-set(A))
        for i,u in enumerate(rest):
            x = bits & masks[1][u]
            for v in rest[i+1:]:
                if not x & masks[1][v]:
                    raise ValueError((A,u,v))
                count += 1
    for A in combinations(speeds,k-1):
        bits = -1
        for v in A:
            bits &= masks[0][v]
        for u in set(speeds)-set(A):
            check(bits & masks[1][u],(A,u))
    print("half",k,N,count,flush=True)

def structured():
    count = 0
    for k in range(5,11):
        q = k+1
        for m in (2,3,4,6):
            for i in range(1,k-1):
                V = tuple(range(1,i+1))+tuple(m*j for j in range(i//m+1,i//m+k-i+1))
                D = q*lcm(60,*V)
                for u,v in combinations(V,2):
                    A = tuple(x for x in V if x not in (u,v))
                    pts = [t for t in range(0,D,D//(q*60)) if all(
                        D//q<=x*t%D<=D-D//q for x in A)]
                    if not survives(pts[:40],u,v,D,2*(D//q)):
                        contact(A,u,v,q)
                        contact(A,v,u,q)
                    count += 1
    print("structured",count)

def ranges():
    for q in range(6,101):
        for u in range(1,q):
            times = [r for r in (1,q-1,2) if all(
                r*x%q for x in range(1,q) if x!=u)]
            check(len({u*r%q for r in times})>=2 or q%2==1,(q,u))
            if q%2:
                for v in range(u+1,q):
                    T = [r for r in range(1,q) if gcd(r,q)==1]
                    if 3*u==q and 3*v==2*q:
                        T.append(3)
                    check(survives(T,u,v,q,2),(q,u,v))
    print("range checks passed")

if __name__ == "__main__":
    ranges()
    ledger()
    structured()
    for k in range(5,11):
        box(k,16 if k<=8 else 14)
        halves(k,20)
