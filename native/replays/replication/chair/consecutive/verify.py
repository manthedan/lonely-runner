"""Cells oriented by the larger depth, exact contacts and comparisons with the full race."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import gcd
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'beyond'))
from cells import check,with_oracle,trial,free

def oriented(N,ts):
    T=max(ts)
    m=len(ts)
    check((3*T+1)*m<N)
    one=two=F(0)
    for l,t in enumerate(ts,1):
        q=N-l
        cells=[(f,f,F(0),F(l,f),0) for f in range(l,t*l) if gcd(f,q)==1]
        cells.extend((N-e,l-e,F(l,N-e),F(1),e) for e in range(1,l) if gcd(l-e,q)==1)
        for f,delta,b,c,e in cells:
            blocked=[]
            for i,v in enumerate(ts[:l],1):
                j,r=divmod(v*(l-i),delta)
                if r or j>v:continue
                lo,hi=F(j*N-q,v*(N-i)),F(j*N+q,v*(N-i))
                blocked.append((lo,hi))
                if i!=e and i!=l and delta%2 and lo<hi:
                    check(0<j<v and (j%2==0 or v%2==1))
                    g=gcd(j,v)
                    u,w=j//g,v//g
                    h=delta//w
                    check(delta==w*h and h%2 and h*u==l-i and gcd(h,N-i)==gcd(w,q)==1)
            p=F(2,N*q)*free(b,c,blocked)
            if e:two+=p
            else:one+=p
    return one,two

def finite():
    n=pair=0
    for N in range(7,19):
        for m in range(1,min(4,(N-1)//2)+1):
            H=[N-i for i in range(1,m+1)]
            for Q in (1,2,3):
                for add in ([2*Q*q for q in H],[N*Q+j for j in range(m)],[1 if Q>1 else N+1]+[Q*3*q for q in H[:-1]]):
                    s,p,c=with_oracle(N,Q,H,add)
                    n+=1
                    pair+=int(p>0)
    print('Full oracle arbitrary-speed cases',n,'with nonzero pair part',pair)

def attack():
    n=0
    for N,ts in [(34,(2,3)),(43,(3,2,3)),(48,(5,4)),(77,(5,5,2)),(85,(9,2)),(91,(7,3,2)),(112,(11,3,7))]:
        H=[N-i for i in range(1,len(ts)+1)]
        s,p,c=with_oracle(N,1,H,[t*q for t,q in zip(ts,H)])
        check((s,p)==oriented(N,ts),N,ts,s,p,oriented(N,ts))
        n+=1
    print('Three independent methods',n)
    choices=0
    for N,m,menu in [(50,4,(2,3)),(68,6,(2,3)),(105,8,(2,3)),(113,4,(2,3,4,5,7,9)),(171,4,(2,3,5,7,9,11,13))]:
        best=sum(oriented(N,(2,)*m))
        winner=(2,)*m
        ties=0
        for ts in product(menu,repeat=m):
            p=sum(oriented(N,ts))
            if p<best:
                best=p
                winner=ts
                ties=1
            elif p==best:ties+=1
            choices+=1
        check(winner==(2,)*m and ties==1)
        print('Menu',N,m,len(menu)**m,'unique winner',winner)
    print('Assignments',choices)

def endpoints():
    # The pair part for adjacent holes is already positive at the baseline.
    for N in (33,60,101,1002):
        q,r=N-2,N-1
        a,b=oriented(N,(2,2))
        check(b==F(2,N*q)*(F(2*N-q,2*r)-F(1,2)))
        A,B=oriented(N,(3,2))
        check(B-b==F(1,3*N*r))
    print('Four adjacent pair controls')
    # Composition of a contact in D5 at the exact boundary.
    for d in (3,5,7,9,11,15,21,35,45):
        for j in range(1,d):
            u,v=j//gcd(j,d),d//gcd(j,d)
            for h in (1,3,5,11):
                for side in (-1,0,1):
                    i=(v-u)*h+side
                    if i<=0:continue
                    l=i+u*h
                    check((l-v*h)==side)
                    check(l-i==F(j*v*h,d))
    print('Row transition identities checked')

if __name__=='__main__':
    finite()
    attack()
    endpoints()
