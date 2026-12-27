"""Exact controls for disjoint ordinary triples and repair costs."""
from fractions import Fraction as F
from math import gcd
from itertools import product
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle

def need(b,*data):
    if not b:raise ValueError(data)

def misses(n,H,V):
    failures=set()
    for q in range(1,2*H+1):
        if q<=n:
            need(any(v in V for v in range(q,H+1,q)),q)
            continue
        if q in V:continue
        for h in range(1,(q+1)//2):
            if h in V or gcd(h,q)!=1:continue
            k=(q-1)//n
            if not any(v in V for j in range(-k,k+1) for v in range((j*h-1)%q+1,H+1,q)):
                failures.add((h,q))
    return failures

def test(n,H,P,Q,A,B,D,inds):
    trip=[(A+x*D,B+x*D,A+B+2*x*D) for x in inds]
    holes={t for row in trip for t in row}
    need(len(holes)==3*len(inds))
    need({(a,b,a+b) for a in holes for b in holes if a<=b and a+b in holes}==set(trip))
    for a,b,c in trip:
        need(gcd(a,b)==1 and a%P==b%Q==0 and a<b<n<c<2*n and a+c>H and 3*c>2*H,(a,b,c))
        t=pow(a,-1,c)
        need({v for v in range(1,H+1) if min(v*t%c,-v*t%c)*n<=c}=={a,b,c})
    V={v for v in range(1,H+1) if v not in holes and (v<=n or any(gcd(v,p)==1 or v%p==0 for p in (P,Q)))}
    J=misses(n,H,V)
    need({(a,c) for a,b,c in trip}<=J and len(J)<=3*len(inds),J)
    W=V|{a for a,b,c in trip}
    need(not misses(n,H,W))
    if n<=150:
        p=oracle.exact_p_N(sorted(V),n)
        need(0<p<=F(72*len(inds),n*H) and oracle.exact_p_N(sorted(W),n)==0)
        full=sorted(set(range(1,H+1))-holes)
        need(oracle.exact_p_N(full,n)==p)
        print('oracle',n,p)
    print('triples',n,H,len(V),len(trip),'unsigned failures',len(J))

for d,b in [(2,5),(4,4),(5,3)]:
    rows=defaultdict(list)
    for x in product(range(b),repeat=d):
        rows[sum(t*t for t in x)].append(sum(t*(2*b)**i for i,t in enumerate(x)))
    inds=max(rows.values(),key=len)
    need(len(inds)*(1+d*b*b)>=b**d and all(a==c or a+c!=2*k for a,c,k in product(inds,repeat=3)))
    print('shell',d,b,len(inds))
test(70,157,5,7,55,63,1,[0])
test(150,337,55,133,110,133,1,[0])
for n,H,A,B in [(500,1000,383,451),(500,1125,383,451),(500,1410,469,489)]:
    I=[x for x in [0,1,3,4,9,10,12,13] if (H<1400 or x<5) and A+x+B+x<2*n and B+x<n and gcd(A+x,B+x)==1]
    need(len(I)>1)
    test(n,H,1,1,A,B,1,I)
print('SPARSE COST CONTROLS PASSED')
