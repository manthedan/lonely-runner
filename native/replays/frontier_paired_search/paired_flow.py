"""Graph generation and exact minimum cut by shortest augmenting paths."""
from collections import deque
from fractions import Fraction as F
from math import gcd

def check(test,*details):
    if not test:
        raise ArithmeticError(details)


def network(n,L):
    check(1<=L and 4*L<n,n,L)
    net={}
    for d in range(1,L+1):
        q=n-d
        for f in range(d,2*d):
            if gcd(f,q)!=1:
                continue
            target=L+1 if f%2 else d-f//2
            key=(d,target)
            net[key]=net.get(key,F(0))+F(n*(2*d-f),f*q)
    return net


def cost(net,H):
    return sum((c for (i,j),c in net.items() if i in H and j not in H),F(0))


def minimum(net,L,j):
    # Shortest augmenting paths. Source 0, sink L+1.
    rem=dict(net)
    for d in range(1,L+1):
        rem[0,d]=F(j)
    sink=L+1
    nb=[[] for _ in range(L+2)]
    for x,y in list(rem):
        nb[x].append(y)
        nb[y].append(x)
        rem.setdefault((y,x),F(0))
    val=F(0)
    while True:
        prev={0:0}
        work=deque([0])
        while work and sink not in prev:
            u=work.popleft()
            for v in nb[u]:
                if v not in prev and rem[u,v]>0:
                    prev[v]=u
                    work.append(v)
        if sink not in prev:
            H=frozenset(x for x in prev if x)
            check(val==cost(net,H)+j*(L-len(H)),"flow and cut",L,j,H)
            return H
        v=sink
        path=[]
        while v:
            u=prev[v]
            path.append((u,v))
            v=u
        step=min(rem[edge] for edge in path)
        val+=step
        for u,v in path:
            rem[u,v]-=step
            rem[v,u]+=step
