"""Exact checks for the two-prime matching theorem and density consequence."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import prod

def check(ok,*msg):
    if not ok:
        raise ArithmeticError(msg)

def sets(n):
    return [z for k in range(1,n) for z in combinations(range(1,n),k)]

def girth(n,A):
    S={0}
    for i in range(1,n+1):
        S={(a+b)%n for a in S for b in A}
        if 0 in S:
            return i
    raise ArithmeticError("no cycle")

def matching(p,l,A,B):
    X=[(i,j) for i in range(p) for j in range(l) if i or j]
    E={(i,j):[(i,(j+a)%l) for a in A if i]+[((i+b)%p,j) for b in B if j]
       for i,j in X}
    mh={}
    def extend(u,seen):
        for v in E[u]:
            if v in seen:
                continue
            seen.add(v)
            if v not in mh or extend(mh[v],seen):
                mh[v]=u
                return True
        return False
    for u in X:
        extend(u,set())
    check(len(mh)==len(set(mh.values())) and all(b in E[a] for b,a in mh.items()))
    U=set(X)-set(mh.values())
    while True:
        V={v for u in U for v in E[u]}
        Y=U|{mh[v] for v in V if v in mh}
        if Y==U:
            break
        U=Y
    check(len(X)-len(U)+len(V)==len(mh))
    return len(mh)

def test_small():
    for p,l in [(3,5),(5,7),(3,11)]:
        pairs=0
        for A in sets(l):
            for B in sets(p):
                if len(A)==1:
                    d=min(l,girth(p,B))
                elif len(B)==1:
                    d=min(p,girth(l,A))
                else:
                    d=1
                check(p*l-matching(p,l,A,B)==d,p,l,A,B,d)
                pairs+=1
        print("exhaustive primes, shift-set pairs",p,l,pairs)

def split(k,a,b):
    c=(b-a)%k
    d=a*pow(c,-1,k)%k
    check(1<=d<=k-2)
    # Follow the translation from each zero copy until it returns to either copy.
    U=set(range(k+1))
    maps=[{},{}]
    for r in [0,1]:
        i=k*r
        while True:
            U.remove(i)
            j=(i+d+1)%(k+1)
            maps[r][i*c%k]=j*c%k
            if j in (0,k):
                break
            i=j
    for i in U:
        maps[0][i*c%k]=((i+d+1)%(k+1))*c%k
    for m in maps:
        check(set(m)==set(m.values()) and all((j-i)%k in (a,b) for i,j in m.items()))
    check(set(maps[0])&set(maps[1])=={0} and set(maps[0])|set(maps[1])==set(range(k)))

def prices():
    P=[n for n in range(3,98,2) if all(n%d for d in range(3,n,2))]
    examples=0
    for k in P:
        for a,b in permutations(range(1,k),2):
            split(k,a,b)
            examples+=1
    print("ordered pairs of increments checked",examples)
    P=[p for p in P if p>=11]
    w=[F(1,p-1) for p in P]
    W=sum(w)
    # Bound from prefix tournaments, and sharp local bound using the opposite pair.
    simple=sum(prod(w[:i]) for i in range(1,len(w)+1))
    sharp=w[0]*(1+w[1])
    check(len(P)==21 and W<1 and W>6*sharp and W>6*simple)
    check(w[0]*W<sharp and w[1]*F(10,9)<sharp)
    check(w[0]*(F(1,2)+F(1,9))<sharp and (w[1]+w[2])*F(1,2)<w[1])
    check(11*13>=101 and 11*19>=202 and 13*17>=202)
    check(F(141,143)<F(99,100) and F(100,101)*F(9999,10000)==F(99,100))
    print("weight, sharp local ceiling, ppm floor",W,sharp,10**6*sharp//W)

if __name__=='__main__':
    test_small()
    prices()
