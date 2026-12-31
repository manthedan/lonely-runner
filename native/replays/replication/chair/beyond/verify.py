"""Full integer races, incoming width, signed controls and exceptional-price tails."""
from fractions import Fraction as F
from math import gcd
from itertools import product
from pathlib import Path
import sys
from cells import check,with_oracle,race,exact_L,trial
from bounds import logs
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'switch'))
from menu import cost

def menu():
    n=0
    for N,ts in [(96,(7,2)),(96,(3,7)),(126,(9,5)),(180,(7,3,9)),(180,(7,7,7)),(146,(11,7)),
                 (142,(3,11)),(186,(15,3)),(140,(7,9))]:
        check((6*max(ts)+2)*len(ts)<N)
        H=[N-2*i for i in range(1,len(ts)+1)]
        s,p,c=with_oracle(N,1,H,[q*t for q,t in zip(H,ts)])
        check(s==cost(N,ts) and not p)
        n+=1
    print('Unrestricted menu checked against two independent methods',n)
    N=212
    H=[210,208]
    opt=min(cost(N,ts) for ts in product((2,3),repeat=2))
    check(opt-cost(N,(5,2))==F(107,23150400))
    print('Finite binary barrier at 212',opt-cost(N,(5,2)))

def varied():
    n=0
    for N in range(8,27,2):
        for m in range(1,min(4,(N-1)//4+1)):
            H=[N-2*i for i in range(1,m+1)]
            for Q in (1,2,3,6):
                for a in ([2*Q*q for q in H],[Q*N+j for j in range(m)],
                          [Q*(N+1)+j*(N-2) for j in range(m)],
                          [Q*N+1]+[2*Q*q for q in H[1:]]):
                    if len(set(a))!=m:continue
                    s,p,c=with_oracle(N,Q,H,a)
                    check(not p and s<=c)
                    n+=1
    H=[6]
    V=race(8,1,H,[12])
    check(with_oracle(8,1,H,[12])[0]==0 and exact_L(V)[0]==F(1,8))
    print('Base and lift clips',n,'isolated at N=8',exact_L(V))

def incoming():
    slices=((F(1,5),F(1,3)),(F(1,3),F(1,2)),(F(1,7),F(1,3)),(F(0),F(1,2)))
    lines=0
    for t in range(2,97):
        for g in range(1,t//2+1):
            for a,b in slices:
                h=sum(max(0,min(b,F(2*s+1,t))-max(a,F(2*s-1,t))) for s in range(g,(t+1)//2,g))
                check(h<=min(b-a,F(2*b,2*g-1)),t,g,a,b,h)
                lines+=1
    print('Simultaneous width inequalities',lines)

def tail():
    n=0
    for g in (1,2):
        for m in range(3,10):
            q=1<<m
            N=q+g*m
            if q<=g*m:continue
            H=[N-g*i for i in range(1,m+1)]
            a=[4*v for v in H[:-1]]+[1]
            cross=[v for v in H[:-1] if (2*v)%q==0]
            if cross:
                check((N,q,g,m,cross)==(14,8,2,3,[12]))
                check(with_oracle(N,2,H,a)==trial(N,2,H,a))
                print('Finite same-center overlap',N,q,cross)
                continue
            check(q>2*g*(m-1))
            val=F(2*g*m,N*q)*sum(F(1,f) for f in range(g*m,N) if f%2)
            full=trial(N,2,H,a)
            others=F(0)
            for i,v in enumerate(H[:-1],1):
                d=g*i
                others+=F(2,N*v)*sum(F(d,f)-F(1,2) for f in range(d,2*d) if gcd(f,v)==1)
            check(full[2]-others==val,N,full,others,val)
            if m<=4:check(with_oracle(N,2,H,a)==full)
            n+=1
    lo,hi=logs(F(2))
    print('One exception at steps 1 and 2',n,'limiting extra P in millionths',*((g*lo*500000//1,g*hi*500000//1+1) for g in (1,2)))

if __name__=='__main__':
    menu()
    varied()
    incoming()
    tail()
