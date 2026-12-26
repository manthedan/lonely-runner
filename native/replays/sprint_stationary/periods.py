"""Check disagreement bounds and excess-clearance union estimates with arbitrary heights."""
from fractions import Fraction as F
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok,*msg):
    if not ok:
        raise ArithmeticError(msg)


def defects():
    total=0
    for H in range(6,13):
        for mask in range(1<<H):
            for h in range(1,H+1):
                k=mask & ((1<<h)-1)
                P=(k*(((1<<(((H+h-1)//h)*h))-1)//((1<<h)-1))) & ((1<<H)-1)
                errors=((mask^(mask>>h))&((1<<(H-h))-1)).bit_count()
                check((mask^P).bit_count()<=errors*((H+h-1)//h),H,h,mask)
                total+=1
    print('interior disagreement bounds',total)


def margins():
    count=0
    for n in range(3,13):
        H=9*n//4
        for h in range(1,6):
            for a,g in [(1,1),(1,3),(6,3),(4,2)]:
                T=[a+g*k for k in range(H) if k%h in (0,1)]
                V=set(T)|{17*n+3}
                p=oracle.exact_p_N(V,n)
                check(oracle.exact_p_N(T,n)-p<=F(2,n))
                check(p-oracle.exact_p_N(V,F(64*n,65))<=F(len(V),32*n))
                count+=1
    print('height-free edits and strict margins',count)


defects()
margins()
