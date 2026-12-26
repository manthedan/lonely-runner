"""Strict clearance. Run from the base checkout. Compiler output is temporary."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd,prod
from pathlib import Path
import os, subprocess, sys, tempfile
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int,exact_p_N,exact_L
BASE=Path(__file__).resolve().parent

def check(ok,*args):
    if not ok: raise ValueError(args)

def high(n,x,q):
    return {v for v in (q-x,q,q+x,2*q-x,2*q,2*q+x) if v<=9*n//4}

def direct(n,x,q):
    t=F(pow(x,-1,q),q)
    return {v for v in range(1,9*n//4+1) if dist_to_int(v*t)<=F(1,n)}

def options(n,y,price,a):
    eligible=[]
    while y<len(price):
        if price[y]<a: eligible.append(y)
        y*=2
    for size in range(len(eligible),-1,-1):
        result=[s for s in combinations(eligible,size) if all(2*x not in s for x in s)]
        if result: return result
    raise ValueError(n,y,a)

def finite():
    ties=[]
    checked=set()
    for n in range(3,160):
        price=[0]
        for x in range(1,n//2+1):
            seen=[set() for _ in range(4)]
            counts=[0]*4
            for q in range(n+x+1,2*n):
                if gcd(q,x)!=1: continue
                r=high(n,x,q)
                check(r and min(r)>n,n,x,q)
                if n<=15: check(direct(n,x,q)==r|{x},n,x,q)
                ix=[]
                if x%4 or 2*q-x>9*n//4:ix.append(q//x%3)
                if q>=2*n-x:ix.append(3)
                for i in ix:
                    check(not r&seen[i],n,x,q,i)
                    seen[i].update(r)
                    counts[i]+=1
            check(counts[3]==sum(gcd(x,k)==1 for k in range(1,x+1)),n,x)
            price.append(max(counts))
        for a in range(1,len(price)):
            opts=[options(n,y,price,a) for y in range(1,len(price),2)]
            cap=sum(len(o[0]) for o in opts)
            if cap<a:continue
            check(cap==a,n,a,cap)
            ties.append((n,a,prod(map(len,opts))))
            for z in product(*opts):
                holes=sorted(x for part in z for x in part)
                rows=[(q,x,high(n,x,q)) for x in holes for q in range(n+x+1,2*n) if gcd(x,q)==1]
                rows.sort(key=lambda row:(len(row[2]),min(row[2]),*row[:2]))
                def find(start,used,k):
                    if k==0:return []
                    for i in range(start,len(rows)):
                        q,x,r=rows[i]
                        if used&r:continue
                        extension=find(i+1,used|r,k-1)
                        if extension is not None:return [(q,x,r)]+extension
                    return None
                witness=find(0,set(),a)
                check(witness is not None,n,a,holes)
                for q,x,r in witness:
                    if (n,x,q) not in checked:
                        check(direct(n,x,q)=={x}|r,n,x,q)
                        checked.add((n,x,q))
    check(len(ties)==16 and sum(t[2] for t in ties)==173,ties)
    print('Strict ties (n, a, sets)',ties)
    print('Distinct oracle checks for tied packings',len(checked))

def pairs():
    total=0
    for n in range(5,161):
        H=9*n//4
        for x in range(1,n//4+1):
            good=[q for q in range(H+2*x+1,3*n) if gcd(x,q)==1]
            phi=sum(gcd(x,k)==1 for k in range(1,x+1))
            check(good and 16*x*len(good)>=n*phi,n,x)
            for q in good:
                check(2*n<q<3*n and q-2*x>H,n,x,q)
                if n<=24:check(direct(n,x,q)=={x,2*x},n,x,q)
                total+=1
    for v in range(5,10):
        t=F(1 if v<9 else 2,11)
        check(min(dist_to_int(t*x) for x in (3,4,v))>F(1,4),v)
    print('Strict pair orders',total,'and five n=4 cases')

def metric():
    cnt=0
    for n in range(3,9):
        H=9*n//4
        for w in combinations([*range(1,n//2+1),*range(n+1,H+1)],n//2-1):
            V=set(w)|set(range(n//2+1,n+1))
            a=n-len({x for x in V if x<=n})
            check(exact_L(list(V))[0]>F(1,n),n,V)
            check(exact_p_N(list(V),n)>=F(1,40*a*n**3),n,V)
            cnt+=1
    print('Small complete upper intervals checked via exact_L and exact_p_N',cnt)

def blocks():
    with tempfile.TemporaryDirectory() as d:
        exe=str(Path(d)/'verify')
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(BASE/'strict.cpp'),'-o',exe],check=True)
        out=subprocess.check_output([exe],text=True)
    check(out==(BASE/'intervals.txt').read_text(),'block mismatch')
    rows=out.splitlines()
    check(rows[-1]=='PASS 160 199999999 95' and len(rows)==96,'length')
    L=160
    for line in rows[:-1]:
        low,up,count,score,t=map(int,line.split())
        check(low==L and up==min(199999999,L+L//(10 if L<5001 else 5)) and score<0 and 0<count<=up//2 and 0<=t<=up//2,line)
        L=up+1
    check(L==200000000,'last')
    print('Strict blocks passed from 160 through 199999999')
finite()
pairs()
metric()
blocks()
