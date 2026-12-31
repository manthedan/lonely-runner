"""Strict integer checks for the local matching extension. No external solver."""
from math import gcd
from fractions import Fraction as F

def check(ok,*msg):
    if not ok:
        raise ArithmeticError(msg)

M=105
V=set(range(1,M))
D={p:{d for d in V if gcd(d,M)==p} for p in (3,5,7)}

def nbr(a,shifts):
    return {(a-d)%M for d in shifts if gcd(a,d,M)==1}

def perfect(shifts):
    edges={a:sorted(nbr(a,shifts)) for a in V}
    chosen={}
    def extend(a,seen):
        for b in edges[a]:
            if b in seen:
                continue
            seen.add(b)
            if b not in chosen or extend(chosen[b],seen):
                chosen[b]=a
                return True
        return False

    for a in range(1,M):
        seen=set()
        if not extend(a,seen):
            # Alternating reachability gives an explicit deficiency witness.
            Q={a}|{chosen[b] for b in seen}
            check(len(Q)>len(set().union(*(nbr(i,shifts) for i in Q))), Q,shifts)
            return False
    # Each successful prune has a checked matching.
    check(set(chosen)==V==set(chosen.values()),shifts)
    check(all(b in nbr(a,shifts) for b,a in chosen.items()),shifts)
    return True

def certificates():
    # Scaling every opposite-mod-3 pair onto 5,7.
    check(tuple(len(D[i]) for i in (3,5,7))==(24,12,8))
    units={u for u in V if gcd(u,M)==1}
    for b in D[5]:
        for c in D[7]:
            if (c-b)%3:
                check(any(b*u%M==5 and c*u%M==7 for u in units),b,c)

    counts=[0]*25
    first=None
    def visit(T,start):
        nonlocal first
        if perfect({5,7}|T):
            return
        counts[len(T)]+=1
        if len(T)==7:
            first=sorted(T)
        for a in sorted(D[3]):
            if a>=start:
                visit(T|{a},a+1)
    visit(set(),1)
    check(counts[:8]==[1,14,48,53,44,22,7,1] and not any(counts[8:]),counts)
    check(first==[12,27,54,57,72,87,102])
    print("deficient subsets by size 0..7",counts[:8])
    print("unique largest with 5,7",first)

    A=D[3]|D[5]
    B=D[3]|{d for d in D[5]|D[7] if d%3==1}
    Q={a for a in V if a%3==0}|{35}
    check(len(A)==36 and not nbr(15,A) and not perfect(A))
    check(len(B)==34 and len(Q)==35 and not perfect(B))
    check(set().union(*(nbr(a,B) for a in Q))=={a for a in V if a%3==2}-{35})
    print("explicit Hall obstructions at 36 and 34")

    check(F(1,3000)<F(7,50)*F(1,400))
    check(2*F(1,4)+F(16,25)-1==F(7,50))
    check(F(104,105)*F(9999,10000)>F(99,100))
    check(F(103,105)<F(99,100))
    check(F(100,101)*F(9999,10000)==F(99,100))
    print("interval length, matching, product bounds passed")

def torus():
    for p in (3,5,7,11,13):
        for q in (3,5,7,11,13):
            if p==q:
                continue
            T={}
            def pair(a,b):
                check(a not in T and b not in T)
                T[a],T[b]=b,a
            for b in range(1,q):
                pair((0,b),(1 if b==1 else p-1,b))
            pair((p-1,0),(p-1,1))
            for b in range(2,q,2):
                pair((1,b),(1,(b+1)%q))
            for a in range(2,p-1):
                for b in range(q):
                    T[a,b]=a,(b+1)%q
            check(set(T)==set(T.values())=={(i,j) for i in range(p) for j in range(q) if i or j})
            for (i,j),(r,s) in T.items():
                check((i==r and i and (j-s)%q in (1,q-1)) or
                      (j==s and j and (i-r)%p in (1,p-1)))
    print("20 ordered two-prime controls")

if __name__=='__main__':
    certificates()
    torus()
