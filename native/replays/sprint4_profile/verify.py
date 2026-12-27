"""Solver-independent check. Run with python3 -OB."""
from copy import copy
import json
from pathlib import Path
from fractions import Fraction as F
from ledger import N,M,A,SCALE,Ledger,check,sieve

def run(path):
    cert=json.loads(path.read_text())
    L=Ledger()
    cr=sieve()
    caps=[M]*(N//2)
    check(type(cert) is list and len(cert)>1)
    print('grid',N,'base rows',len(L.rows),'box variables',len(L.ub))
    entries=0
    for num,(i,t,w) in enumerate(cert):
        check(type(t) is type(i) is int and type(w) is list)
        entries+=len(w)
        if num==len(cert)-1:
            check(i==-1)
            cost=L.price(A,w)
            check(cost==t and 100*cost<SCALE)
            print('upper bound on low omission density',F(cost,SCALE))
        else:
            check(0<=i<N//2 and 0<=t<caps[i],i,t)
            J=copy(L)
            J.rows=L.rows.copy()
            J.ub=L.ub.copy()
            c=J.price(J.pivot(i),w)
            check(0<=c and c*M<=t*SCALE,i,c,t)
            L.restrict(i,t,cr)
            caps[i]=t
            if i==0:print('caps in units of',M,*caps)
    print('verified',len(cert),'duals',entries,'positive weights')
    check(F(1,4)*2*F(64,15)**2*F(1,100)<F(2,15))
    print('density contradiction passed')

if __name__=='__main__':
    run(Path(__file__).with_name('duals.json'))
