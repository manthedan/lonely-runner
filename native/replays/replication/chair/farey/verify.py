"""Exact checks of Farey cells, projected masks, greedy assignment and attainment."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, prod
from pathlib import Path
import sys
# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import exact_p_N

def check(test,*args):
    if not test:
        raise ArithmeticError(args)

def geometry(N,m):
    W=sorted((set(range(1,N-m))-{2})|{N-1})
    c=F(1,2*N)-(F(1,N*(N-1)) if N%2==0 else 0)
    keep={2:c}
    omitted=F(0)
    cells=[]
    for D in range(1,m+1):
        s=N-D
        for u in range(m+1-D,s-m+D):
            v=s-u
            if gcd(u,s)!=1: continue
            h=pow(u,-1,s)
            left=F(h,s)-F(D,N*s*u)
            right=F(h,s)+F(D,N*s*v)
            check(right-left==F(D,N*u*v))
            cells.append((s,h,u,v,left,right))
            if D==1: continue
            if min(u,v)<m:
                omitted+=right-left
                continue
            check(left*(N-1)>(left*(N-1))//1+F(1,N))
            check(right*(N-1)<(left*(N-1))//1+1-F(1,N))
            keep[s]=keep.get(s,F(0))+right-left
    return W,keep,omitted,cells

def regions():
    count=orders=0
    for N in range(16,71):
        for m in range(1,N//8+1):
            W,keep,omitted,cells=geometry(N,m)
            check(len(W)==N-m-1)
            p=exact_p_N(W,N)
            check(0<=p-sum(keep.values())<=omitted<=F(6*m*m,N*N),N,m)
            count+=len(cells)
            orders+=1
    print('Cells and direct oracle lengths',count,orders)

def tests():
    count=found=oversize=0
    for N,m in ((37,4),(51,6),(133,15)):
        W,keep,omitted,cells=geometry(N,m)
        for b in (1,2,3,4,6,13):
            for a in list(range(1,51))+[N-2, N-1, (N-2)*(N-3), 23*N**2+1]:
                if gcd(a,b)!=1: continue
                d={}
                for s,h,u,v,left,right in cells:
                    if min(u,v)<m or s==N-1: continue
                    D=N-s
                    U=m
                    while min(u,v)>=2*U: U*=2
                    L=F(b)+F(a*D,N*U)
                    # Sample integer residuals via the exact contact strip.
                    g=gcd(a,s)
                    start=-((-a*left+F(b,N))//1)
                    end=(a*right+F(b,N))//1
                    for j in range(start,end+1):
                        f=a*h-j*s
                        check(abs(f)<=L and gcd(f,s)==g and (u*f-a)%s==0)
                        x=max(left,F(j*N-b,N*a))
                        y=min(right,F(j*N+b,N*a))
                        check(x<=y)
                        if not f: continue
                        key=(s,U,u>v)
                        w=d.get(key,(0,F(0)))
                        d[key]=(w[0]+1,w[1]+F(y-x,b))
                        found+=1
                for (s,U,_),(k,t) in d.items():
                    check(k<=2*(b+F(a*(N-s),N*U)))
                    check(t<=F(10*(N-s),N*N*U))
                check(sum(w[1] for w in d.values())<=F(40*m,N*N))
                count+=1
                if a>N*N: oversize+=1
    print('Single rows, large numerators, nonzero contacts',count,oversize,found)

def prices(s,m):
    j=2
    pp=[]
    while len(pp)<m:
        if s%j and all(j%d for d in range(2,j)):
            pp.append(j)
        j+=1
    return pp

def optimize(keep,m):
    options=[]
    for s,c in keep.items():
        w=c
        for p in prices(s,m):
            options.append((F(w,p),s,p))
            w*=F(p-1,p)
    top=sorted(options,reverse=True)[:m]
    value=sum(keep.values())-sum(w for w,s,p in top)
    return value,[(s,p) for w,s,p in top]

def lift(W,rows):
    Q=lcm(*(b for _,b in rows))
    return Q,[Q*w for w in W]+[Q//b*a for a,b in rows]

def full():
    for N,m in ((16,2),(25,3),(32,4),(43,5)):
        W,keep,omitted,cells=geometry(N,m)
        price,rows=optimize(keep,m)
        Q,V=lift(W,rows)
        check(len(set(V))==N-1 and gcd(*V)==1)
        p=exact_p_N(V,N)
        check(p<=price+omitted)
        costs=[]
        for chosen in product(keep,repeat=m):
            v=F(0)
            for s,w in keep.items():
                v+=w*prod(F(q-1,q) for q in prices(s,chosen.count(s)))
            costs.append(v)
        check(min(costs)==price)
        print('Greedy N,m,allocation,Q,oracle,ideal,trimming cap',N,m,rows,Q,p,price,omitted)

def restricted():
    # Arbitrary small witness pool, historical W, exact all lifts.
    N,m=17,2
    W,keep,omitted,cells=geometry(N,m)
    check(omitted==F(2,119))
    floor,_=optimize(keep,m)
    pairs=[(a,b) for b in (2,3) for a in (1,2,5,7,8,11,13,15,17,30,31,45) if gcd(a,b)==1]
    ds=[]
    for rows in combinations(pairs,2):
        Q,V=lift(W,rows)
        w=exact_p_N(V,N)
        ds.append(w)
        check(w>=floor-F(52*m*m,N*N))
    check(min(ds)<floor<max(ds))
    print('N=17 distinct two-row races, exact min, ideal, max',len(ds),min(ds),floor,max(ds))

def without_two_hole():
    # Test the exact untrimmed interpretation. Over each cell the length to
    # the first central hit is calculated by clipping at the row thresholds.
    cases=0
    failures=0
    overlaps=0
    for N,m in ((19,2),(34,4),(41,3)):
        W,keep,omitted,cells=geometry(N,m)
        prefix=list(range(1,N-m))
        base=sum((y-x for _,_,_,_,x,y in cells),F(0))
        check(exact_p_N(prefix,N)==base)
        for kind in range(7):
            rows=[]
            for j in range(1,m+1):
                s=N-j
                b=prices(s,1)[0]
                if kind==0: row=(s,1)
                elif kind==1: row=(s*2,1)
                elif kind==2: row=(s*(N//m),1)
                elif kind==3: row=(s,b)
                elif kind==4: row=(s,b) if j%2 else (3*s,1)
                elif kind==5: row=(2*s+1,1)
                else: row=(s*(s-1),1) if j==1 else (2*N*N+j,1)
                rows.append(row)
            Q,V=lift(prefix,rows)
            check(len(set(V))==len(V)==N-1 and all(gcd(a,b)==1 for a,b in rows))
            actual=exact_p_N(V,N)
            bounds=[]
            for mode in (0,1):
                predicted=F(0)
                for s,h,u,v,x,y in cells:
                    if min(u,v)<m: continue
                    for k in range(Q):
                        delta=F(0)
                        for a,b in rows:
                            if a%s or (s*k+h)%b: continue
                            if mode and any(a%l==0 for l in range(s+1,N)): continue
                            delta=max(delta,F(b,N*a))
                        center=F(h,s)
                        predicted+=F(max(0,center-x-delta)+max(0,y-center-delta),Q)
                bounds.append(predicted)
            check(actual<=bounds[0]+omitted and bounds[0]<=bounds[1])
            check(bounds[1]-bounds[0]<=F(3*m*m,N*N))
            check(bounds[0]-actual<=F(40*m*m,N*N))
            if kind==0: check(actual==0)
            failures+=int(actual<bounds[0])
            overlaps+=int(bounds[0]<bounds[1])
            cases+=1
    check(failures and overlaps,failures,overlaps)
    print('Pure prefix examples, actual below trimmed central estimate, multiple orders affecting cells',cases,failures,overlaps)

def blocks():
    cases=0
    for Y in (29,53,113):
        for m in range(1,8):
            for k in range(1,m+1):
                loads={d:F(1) for d in range(1,k+1)}
                assigned=[]
                x=0
                P=1
                for p in range(2,Y+1):
                    if any(p%j==0 for j in range(2,p)): continue
                    d=max(loads,key=loads.get) if p>m else 0
                    if d:
                        loads[d]*=F(p-1,p)
                        assigned.append((p,d))
                    x+=P*(((d-x)*pow(P,-1,p))%p)
                    P*=p
                N=P+x
                check(P<=N<2*P and N>=8*m and N%2==int(m==1))
                for p,d in assigned:
                    check((N-d)%p==0 and sum((N-j)%p==0 for j in range(1,m+1))==1)
                check(max(loads.values())<=2*min(loads.values()))
                check(prod(loads.values())==prod(F(p-1,p) for p,d in assigned))
                # All even labels have index at most N-2, so x=1/(N-1)
                # gives distance at least 1/(N-1). Check every odd label.
                for j in range(k):
                    r=((2*j+1)*N)%(2*(N-1))
                    check(min(r,2*(N-1)-r)*N>2*(N-1))
                cases+=1
    print('CRT constructions with prescribed missing orders and a strict time',cases)

if __name__=="__main__":
    regions()
    tests()
    full()
    restricted()

    without_two_hole()
    blocks()
