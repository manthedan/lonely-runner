"""Check every exact dual and every decision pattern, without an LP solver."""
from pathlib import Path
from fractions import Fraction as F
from copy import copy
from itertools import product
import json
import gzip
from rich import System
from ledger import N,M,A,O,SCALE,sieve,check

ENDS=(0,180,200,225,1000)
THRESHOLD=5161

def duplicate(L):
    J=copy(L)
    J.rows=L.rows.copy()
    J.ub=L.ub.copy()
    return J

def branch(base,cr,record):
    lo,hi,bits,k,proof=record
    check(type(lo) is type(hi) is type(k) is int and k==THRESHOLD)
    check((lo,hi) in zip(ENDS,ENDS[1:]))
    check(type(bits) is str and len(bits)==6 and set(bits)<=set('01*'))
    check(type(proof) is list and proof)
    L=duplicate(base)
    L.branch(lo,hi,cr)
    L.condition(bits,k,cr)
    caps=[M]*(N//2)
    entries=0
    for t,(i,z,w) in enumerate(proof):
        check(type(i) is type(z) is int and type(w) is list)
        entries+=len(w)
        if t+1<len(proof):
            check(0<=i<N//2 and 0<=z<caps[i],bits,t)
            J=duplicate(L)
            cost=J.price(J.pivot(i),w)
            check(cost*M<=z*SCALE,bits,t,cost,z)
            L.restrict(i,z,cr)
            caps[i]=z
        elif i==-2:
            v=L.var()
            for j,(row,b) in enumerate(L.rows):
                if b<0:
                    L.rows[j]=(row+[(v,-b)],0)
            check(0<=z==L.price(v,w)<SCALE,bits,t,z)
        else:
            check(i==-1 and lo==0 and 0<=z==L.price(A,w) and z*1000<SCALE)
    return len(proof),entries,proof[-1][:2]

def run(path):
    base=System()
    cr=sieve()
    print('grid',N,'base rows',len(base.rows),'box variables',len(base.ub))
    with gzip.open(path,'rt') as src:
        proofs=json.load(src)
    check(type(proofs) is list)
    seen=set()
    duals=entries=0
    by={lo:[] for lo in ENDS[:-1]}
    for record in proofs:
        lo,hi,bits,k,proof=record
        nc,nw,result=branch(base,cr,record)
        duals+=nc
        entries+=nw
        by[lo].append(result)
        for pat in product('01',repeat=6):
            if all(b=='*' or b==p for b,p in zip(bits,pat)):
                check((lo,pat) not in seen)
                seen.add((lo,pat))
    check(len(seen)==4*64,len(seen))
    for lo,hi in zip(ENDS,ENDS[1:]):
        summary=by[lo]
        check(summary)
        print('range',lo,hi,'systems',len(summary),'largest final value',F(max(y for i,y in summary),SCALE))
    print('covered',len(seen),'decisions with',len(proofs),'systems',duals,'duals',entries,'positive weights')
    check(4*F(18,100)<1 and 1+F(16,1000)<F(10,9))
    check(1-F(13,15)*F(10,9)>F(1,2)*(F(64,15)*F(10,9))**2*F(1,1000))
    print('density contradiction passed')

if __name__=='__main__':
    run(Path(__file__).with_name('duals.json.gz'))
