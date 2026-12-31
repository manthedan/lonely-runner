"""Exact tests for the Ordinary extension of native sprint2_even.
All denominators and all surviving lifts checked by integer division.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int


def check(ok,*context):
    if not ok:
        raise ArithmeticError(context)


def row(n,q,r):
    check(n<q<3*n and q!=2*n and 0<r<q and gcd(q,r)==1,n,q,r)
    a=pow(r,-1,q)
    H=9*n//4
    result={v for v in range(1,H+1) if n*min(a*v%q,-a*v%q)<=q}
    if n<=12:
        check(result=={v for v in range(1,H+1) if dist_to_int(F(a*v,q))<=F(1,n)},n,q,r)
    return result


def convert(n,x,h):
    if h>n+x:
        return h,x,1
    if 2*h+x<3*n:
        return 2*h+x,h,2
    if 2*h+x>3*n:
        return h+x,x,3
    return None


def trials(n,counts):
    H=9*n//4
    # Missing even order h, counting across x. Removal of h,2h is by hypothesis.
    for h in range(n+1,2*n):
        if h%2:
            continue
        seen=set()
        for x in range(1,(h//2 if 4*h>5*n else 2*n-h+1)):
            if gcd(x,h)>1:
                continue
            if 4*h>5*n:
                q,r,branch=h,x,0
            elif x<=h-n:
                q,r,branch=h,x,1
            else:
                data=convert(n,x,h)
                if data is None:
                    continue
                q,r,branch=data
            require_odd=row(n,q,r)-{h,2*h}
            check(x in require_odd and not (seen&require_odd),n,h,x,q,seen&require_odd)
            seen.update(require_odd)
            ev={v for v in require_odd if v%2==0}
            check(ev==({2*h+2*x} if branch==2 and 2*h+2*x<=H else set()),n,x,h,ev)
            check(all(v>2*n and v%4==2 for v in ev))
            counts["G-extra"]+=len(ev)
            counts["G"+str(branch)]+=1
    # A missing odd x through n/2. Count all alternatives to x across h.
    for x in range(1,n//2+1,2):
        for odd in [False,True]:
            seen=Counter()
            for h in range(n+1,2*n):
                if (odd and (8*h<=9*n or not h%2)) or (not odd and h%4):
                    continue
                if gcd(h,x)>1:
                    continue
                data=convert(n,x,h)
                if data is None:
                    continue
                q,r,branch=data
                if q==2*n:
                    continue
                got=row(n,q,r)
                check(x in got,n,x,h,got)
                rest=got-{x}
                if branch==2:
                    check(rest=={v for v in (h,h+x,2*h,2*h+x,2*h+2*x) if v<=H})
                    counts["A-extra"]+=int(2*h+2*x<=H)
                check(all(v>n for v in rest),n,x,h,rest)
                if not odd:
                    check(all(v%4!=2 or v>2*n for v in rest),n,x,h,rest)
                seen.update(rest)
                counts[("Aodd" if odd else "Afour")+str(branch)]+=1
            for v,num in seen.items():
                check(num==1 or (odd and v<=2*n and v%2==0 and num==2),n,x,v,num)
    # Missing upper odd with its double absent. The same h is the free variable
    # in all three branches. Check every actual blocker and the mod-4 restriction.
    for x in range(n//2+1,3*n//4+1):
        if x%2==0:
            continue
        seen=set()
        for h in range(max(n,3*n-3*x)+1,3*n-x):
            if h%2==0 or gcd(x,h)>1 or 3*n-2*x<=h<=n+x or h==3*n-2*x:
                continue
            if 2*h<=5*n-4*x:
                q=h+x
                allowed={h,h+x,h+2*x}
                branch=1
            elif h<3*n-2*x:
                q=h+2*x
                allowed={h,h+x}
                branch=2
            else:
                q=h+x
                allowed={h,h-x}
                branch=3
            got=row(n,q,x)-{x,2*x}
            check(got=={v for v in allowed if v<=H},n,x,h,got,allowed)
            check(all(v>n for v in got) and not got&seen,n,x,h,got&seen)
            seen.update(got)
            sign=1 if branch in (1,2) else -1
            if (h+sign*x)%4==0:
                check(all(v%2 or v%4==0 for v in got),n,x,h,got)
                counts["Ufour"]+=1
            counts["U"+str(branch)]+=1


def distribution(primes):
    out=[]
    for bits in product((0,1),repeat=len(primes)):
        r=prod(F(p,p-1) if b else F(1) for p,b in zip(primes,bits))
        prob=prod(F(1 if b else p-1,p) for p,b in zip(primes,bits))
        out.append((r,prob))
    check(sum(prob for r,prob in out)==1)
    return out,F(13,10)/sum(r*prob for r,prob in out)


def certificates():
    # Independent finite interpolation using all cut points of the univariate envelopes.
    patterns,k=distribution([3,5,7])
    check(k==F(312,301))
    def volume(u):
        return max(0,min(F(3,4),2*u-F(5,4)))+max(0,min(F(1,4),u-F(3,4)))
    def deficit(g):
        return sum(w*min(1,volume(g*r)+3*g*r*(k-1)) for r,w in patterns)-g
    endpoints={F(7,8)}
    for r,w in patterns:
        for t in (F(5,8),F(3,4),F(1)/k,F(1)):
            v=F(t)/r
            if v<=F(7,8):
                endpoints.add(v)
    gap=max(deficit(g) for g in endpoints)
    check(deficit(0)==0 and gap==-F(31,12040),gap)
    print("G scalar (also checking nonbinding u=1 splits)",len(endpoints),gap)
    patterns,k=distribution([3,5,7,11,13,17,19])
    def upper(c):
        return sum(w*(1 if k*r*c>=1 else F(k-1)*r*c/F(1-r*c)) for r,w in patterns)
    def residual(z):
        A=min(4*z,F(16,7)*(z+F(1,8)))
        U=min(4*z,2*(z+F(1,16)))
        return F(1,4)*upper(A)+F(1,8)*upper(U)-z
    endpoints={F(1,6),F(1,16),F(3,8)}
    for r,w in patterns:
        s=F(1)/(k*r)
        for v in (s*F(1,4),s*F(7,16)-F(1,8),s*F(1,2)-F(1,16)):
            if 0<v<=F(3,8):
                endpoints.add(v)
    gap,z=max((residual(z),z) for z in endpoints)
    check(residual(0)==0 and gap<-F(3,1000) and len(endpoints)==381,gap,z)
    print("Z scalar",len(endpoints),"floor(1e9*max gap)",gap*10**9//1,"at",z)


def main():
    counts=Counter()
    for n in range(3,91):
        trials(n,counts)
    check(counts["A-extra"] and counts["G-extra"])
    print("ordinary substitutions n=3..90",sorted(counts.items()))
    certificates()
    print("ordinary extension checks passed")


if __name__=="__main__":
    main()
