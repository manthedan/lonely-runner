"""Direct exact clipping at each lift. Does not use the graph or any multiplier formula."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import exact_p_N,exact_L

def check(ok,*why):
    if not ok:raise ArithmeticError(why)

def race(N,Q,H,added):
    V=[i*Q for i in range(1,N) if i not in H]+list(added)
    check(len(V)==len(set(V))==N-1 and min(V)>0 and not set(added)&set(range(Q,Q*N,Q)),V)
    return V

def free(lo,hi,intervals):
    z=F(0)
    for a,b in sorted(intervals):
        z+=max(0,min(a,hi)-lo)
        lo=max(lo,b)
        if lo>=hi:return z
    return z+max(0,hi-lo)

def trial(N,Q,H,added):
    # H is a list of actual missing unscaled labels, greater than N/2.
    check(min(H)*2>N)
    single=pair=central=F(0)
    pairs=0
    for q in H:
        d=N-q
        for f in range(d,N):
            if gcd(f,q)!=1:continue
            h=pow(-f,-1,q)
            cap=F(d,f)
            dual=f in H and f>q
            if dual:pairs+=1
            for j in range(Q):
                blocked=[]
                a0=F(0)
                for v in added:
                    p=v*(q*j+h)*N
                    den=N*Q*q
                    for w in range((p-Q*q+den-1)//den,(p+v+Q*q)//den+1):
                        r=w*den-p
                        lo,hi=F(r-Q*q,v),F(r+Q*q,v)
                        if r==0:a0=max(a0,hi)
                        blocked.append((lo,hi))
                unit=F(2,Q*N*q)
                single+=unit*free(F(0),cap,blocked)
                central+=unit*max(F(0),cap-a0)
                if dual:pair+=unit*free(cap,F(1),blocked)
    check(pairs==sum(gcd(f,q)==1 for q in H for f in H if f>q))
    check(0<=central-single<=F(12*len(H)**2,N*N))
    return single,pair,central

def with_oracle(N,Q,H,added):
    V=race(N,Q,H,added)
    s,p,c=trial(N,Q,H,added)
    value=exact_p_N(V,N)
    check(s+p==value,N,Q,H,added,s,p,value)
    return s,p,c
