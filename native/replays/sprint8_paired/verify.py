"""Exact certificate for the endpoint multiplier lemma, with finite controls."""
from pathlib import Path
import sys
from math import gcd, prod
from itertools import combinations, product
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle

def need(test,*data):
    if not test:raise ValueError(data)

def cycle(a,p,T):
    V=[]
    for v in a:
        while v<T:v*=p
        while v>=T*p:
            need(v%p==0)
            v//=p
        V.append(v)
    V.sort()
    return bool(V) and all(2*x>y for x,y in zip(V,V[1:]+[V[0]*p]))

def minimum():
    M=2*23*256*9
    phi=list(range(M+1))
    W=[1]*(M+1)
    primes=[]
    for q in range(2,M+1):
        if phi[q]!=q:continue
        primes.append(q)
        for i in range(q,M+1,q):
            phi[i]-=phi[i]//q
            W[i]*=2
    need(primes[:10]==[2,3,5,7,11,13,17,19,23,29])
    need(prod(primes[:9])>8*100*4**9 and 29*100>4*11**2)
    bad=[]
    count=0
    for b in range(2,M+1,2):
        p=next(q for q in primes if b%q)
        if phi[b]>2*p*W[b]:continue
        count+=1
        fav=[v for v in range(1,b+2) if gcd(v,b)==1]
        if not cycle(fav,p,b+1):bad.append(b)
    need(count==82 and bad==[2,6])
    print('ordinary even b through',M,'direct checks',count,'exceptions',bad)
    powers=set()
    for q in primes[1:]:
        if q>=48:break
        w=q
        while w<48:
            powers.add(w)
            w*=q
    for d in range(2,17):
        need(cycle([w for w in powers if d<=w<3*d],3,3*d),d)
    for d in range(2,50):
        need(cycle([q for q in primes if q>3 and d<=q<7*d],5,7*d),d)
    need(cycle([1,5],3,9) and cycle([1,7,49],3,51))
    need(cycle([1,7,49,343],5,350))
    need(125<49*3)
    print('exceptional small d checks',15,48,'large lists',3)

def gap(n,items):
    return all(all(gcd(f,q)>1 for f in range(n-q,k*(n-q))) for q,k in items)

def control(n,items):
    B=sorted([k*(n-q) for q,k in items],reverse=True)
    need(B[0]<n and sum(B[:2])<=n)
    V=(set(range(1,n))-{q for q,k in items})|{q*k for q,k in items}
    need(len(V)==n-1 and all(v%n for v in V))
    need((oracle.exact_p_N(V,n)==0)==gap(n,items),n,items)
    return B[0]*2>=n

def finite():
    T=exception=0
    for n in range(5,18):
        for r in range(1,4):
            for Q in combinations(range(n//2+1,n),r):
                for ks in product(range(2,5),repeat=r):
                    B=sorted([k*(n-q) for q,k in zip(Q,ks)],reverse=True)
                    if B[0]>=n or sum(B[:2])>n:continue
                    if r==1 and n>12:continue
                    exception+=int(control(n,list(zip(Q,ks))))
                    T+=1
    for n,items in ((74,[(72,2),(70,2)]),(92,[(90,3),(76,2)]),(51,[(49,9),(46,4),(45,3)])):
        control(n,items)
    print('finite oracle checks',T,'at or past half',exception,'additional controls',3)
    need(gap(2582,[(2580,3),(2574,2)]))
    need(gap(23174,[(23172,2),(23170,2),(23166,2)]))
    print('two large positive gap controls')

minimum()
finite()
