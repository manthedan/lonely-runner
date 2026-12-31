"""Exact window, order, tail and scalar checks. Start at pinned repository root."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod, isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int, exact_p_N

def need(ok,*context):
    if not ok:
        raise ArithmeticError(context)

def band(origin,L,a,b):
    return range(origin+a*L//100+1,origin+(b*L-1)//100+1)

def verify(n,L,scan):
    x=band(n,L,-20,-16)
    y=band(n,L,-15,-3)
    u=[i for i in band(n,L,0,1) if i%2]
    v=[i for i in band(n,L,-25,-15) if i%2]
    d=band(2*n,L,-35,-2)
    q=[i for i in band(2*n,L,-15,-2) if i%2]
    cap=3*n-(3*L+3)//4
    need(L<=n and 4*cap<=12*n-3*L)
    out=Counter()
    for j in y:
        need(j<n and 3*j>cap and 2*j<=cap)
        need(100*n*(n-j)>=L*j)
        out['pairs']+=1
    def triples(family,pairs):
        keys=set()
        for a,b in pairs:
            t=a+b
            need(a!=b and abs(a-b)<L and t in d and n<t<2*n)
            need(t+min(a,b)>cap and 100*n*(2*n-t)>=t*L)
            need(gcd(a,b)==gcd(a,t)==gcd(a,abs(a-b)))
            need(a in band(n,L,-31,0) or a in band(n,L,0,18))
            need(b in band(n,L,-31,0) or b in band(n,L,0,18))
            if family=='Sum':
                need(t%2==0 and t//2 in y)
            if family=='B':
                need(t in band(2*n,L,-15,-2))
            if gcd(a,b)!=1:
                out['nonunit']+=1
                continue
            k=pow(a,-1,t)
            need((k,t) not in keys)
            keys.add((k,t))
            need((k*a)%t==1 and (k*b)%t==t-1)
            out[family]+=1
            if scan:
                hits=[]
                for w in range(1,cap+1):
                    c=w*k%t
                    z=n*min(c,t-c)
                    need(z!=t)
                    if z<t:
                        hits.append(w)
                need(sorted((a,b,t))==hits)
                if len(keys)==1:
                    need(all(dist_to_int(F(w*k,t))<F(1,n) for w in hits))
                out['scans']+=1
    triples('A',((i,2*j-i) for i in u for j in y))
    triples('B',product(y,u))
    triples('YX',((j,i) for j in y for i in x if (i+j)%2))
    triples('QX',((i,t-i) for t in q for i in x if i%2==0))
    triples('Sum',product(u,v))
    return out

def scalar():
    count=0
    for e,o,b,c in product(range(31),repeat=4):
        s=b+c
        if s>e+o or 3*s>2*(30+o):
            continue
        j=min(o,s)
        i=s-j
        need(i<=e and i>=0 and 2*i+s<=60)
        if 2*c>=s:
            t=i-b
            d=j-b
            need(0<=2*c-s==t+d and t<=30-2*b and 3*t+d<=60-4*b)
        count+=1
    print('admissible scalar tuples',count)
    for word in product(range(2),repeat=5):
        need(any(word[i]==word[i+1]==0 for i in range(4)) or
             any(word[i]==word[i+2]==1 for i in range(3)))

def engineered():
    # One extra large prime at each offset. Their product far exceeds exp(L).
    L=240
    ps=[p for p in range(1009,5000) if all(p%j for j in range(2,isqrt(p)+1))][:L]
    need(len(ps)==L)
    mod=prod(ps)
    n=mod+sum(i*(mod//p)*pow(mod//p,-1,p) for i,p in enumerate(ps))%mod
    for j,p in enumerate(ps):
        need((n-j)%p==0 and all((n-i)%p!=0 for i in (j-1,j+1)))
    print('CRT labels',L,'bits',n.bit_length())
    return verify(n,L,False)

def trials():
    total=Counter()
    for n in (113,129,160,199,223,251,302,401,502,541,615,687):
        for L in {n,n-1,103,n//2}:
            total.update(verify(n,L,True))
    total.update(engineered())
    for n in (2**180+21,2**300+1,10**200+123):
        total.update(verify(n,509,False))
    print('window checks',sorted(total.items()))
    need(total['scans']>10000)
    for g in (1,2):
        need(exact_p_N(list(range(g,23*g+1,g)),23)==0)
    scalar()
    print('PASS')
trials()
