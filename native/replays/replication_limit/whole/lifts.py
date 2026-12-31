"""Lifted single and pair charts. Average one arbitrary-height row by floor integration."""
from fractions import Fraction as F
from math import gcd
from bounds import need

def primitive(x):
    n=x//1
    return n*x-F(n*(n+1),2)

def hit_integral(x,a,b,N):
    y=a*x
    return primitive(y+F(b,N))-primitive(y-F(b,N))

def clear_parts(N,Q,q,h,end,rows):
    parts=[(0,end)]
    for w in rows:
        # Physical time (h+z/N)/(qQ), where h includes the lift index.
        base=N*w*h
        lo=-((q*Q-base)//(N*q*Q))
        hi=(base+w+q*Q)//(N*q*Q)
        for k in range(lo,hi+1):
            mid=k*N*q*Q-base
            l,r=F(mid-q*Q,w),F(mid+q*Q,w)
            parts=[(a,b) for u,v in parts for a,b in ((u,min(l,v)),(max(u,r),v)) if a<b]
        if not parts:
            break
    return parts

def price(N,Q,holes,added,last=None,explicit=False):
    # H may have more holes than rows when pricing an intermediate sublist.
    need(len(set(added))==len(added) and all(v>0 and (v%Q or v>=Q*N) for v in added))
    need(all(N<2*q<2*N for q in holes))
    added=list(added)
    repeats=Q if explicit else 1
    if last is not None:
        need(not explicit)
        added.remove(last)
        g=gcd(Q,last)
        a,b=last//g,Q//g
    need(explicit or all(w%Q==0 for w in added))
    value=F(0)
    for q in holes:
        d=N-q
        t=min([N]+[w//(Q*q) for w in added if w%(Q*q)==0])
        bound=min(t*d,N)
        for f in list(range(d,bound))+[u for u in holes if u>=bound and u>q]:
            if gcd(q,f)!=1:
                continue
            h=(-pow(f,-1,q))%q
            end=F(1) if f in holes and f>q else F(d,f)
            for j in range(repeats):
                for l,r in clear_parts(N,Q,q,h+j*q,end,added):
                    gain=r-l
                    if last is not None:
                        x1,x2=F(N*h+l,N*q),F(N*h+r,N*q)
                        diff=hit_integral(x2,a,b,N)-hit_integral(x1,a,b,N)
                        gain-=F(N*q*diff,a*b)
                        need(0<=gain<=r-l,'lift integration',N,q,f)
                    value+=F(2*N*gain,q*repeats)
    return value

def compare(oracle,N,Q,holes,insert):
    race=[Q*q for q in range(1,N) if q not in holes]+list(insert)
    need(len(set(race))==len(race)==N-1)
    full=oracle.exact_p_N(race,N)*N*N
    direct=price(N,Q,holes,insert,explicit=True)
    need(direct==full,N,Q,holes,insert,full,direct)
    if all(w%Q==0 for w in insert[:-1]):
        integral=price(N,Q,holes,insert,insert[-1])
        need(full==integral,'lifted primitive',N,Q,holes,insert)
    return full

def real_tests(oracle):
    from itertools import combinations,product
    n=0
    for N in (11,16,21):
        for i,j in combinations(range(N-4,N),2):
            for t,u in product((2,3,7),(2,5,13)):
                if i*t!=j*u:
                    compare(oracle,N,1,{i,j},[i*t,j*u])
                    n+=1
            for Q in (2,3):
                for w in (i,j,2*j+1,i*j):
                    if w%Q:
                        compare(oracle,N,Q,{i,j},[Q*2*i,w])
                        n+=1
    print('Oracle vs lifted charts and floor integration',n,'paired and mixed races')
    orig=compare(oracle,13,1,{10,12},[20,36])
    opt=min(compare(oracle,13,1,{i,j},[2*i,2*j]) for i,j in combinations(range(7,13),2))
    need(orig==F(169,117) and opt==F(3*169,286) and orig<opt)
    print('N=13 mixed vs best doubles in P',orig,opt)
    shared=compare(oracle,18,6,{15,16,17},[204,51,17])
    united=sum((17*j+1)%2==0 or (17*j+1)%6==0 for j in range(6))
    need(united==3 and F(united,6)!=1-F(1,2)*F(5,6))
    two=compare(oracle,25,7,{20,23,24},[280,336,120])
    need(all(120%q==0 and 120<7*q for q in (20,24)))
    print('Shared q=17 lift union',F(united,6),'P',shared,'one row at q=20,24 P',two)
    for Q in (1,10**90+3):
        w=(10**240+1)*Q+1
        rows=[Q*2*40,Q*3*39]
        holes={40,39,37}
        v=price(41,Q,holes,rows)
        s=price(41,Q,holes,rows+[w],w)
        need(0<s<v and abs(s-F(39*v,41))<F(1,10**85),'tall',Q)
    print('Huge insertions and scales 1, 10^90+3: integrated P errors vs 39/41 retention <10^-85')
