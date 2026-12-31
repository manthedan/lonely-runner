"""Sprint 3. Exact sieve certificate and finite checks for the paired center calculation."""
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int

def check(ok, *msg):
    if not ok:
        raise ArithmeticError(msg)

M, P, MASS = 4096, 16384, 10**32
D = 4000  # scaled interval and budget endpoints
def sieve():
    d = [0] * (M+1)
    d[M] = MASS
    for p in range(3, P+1, 2):
        if any(p % r == 0 for r in range(3, isqrt(p)+1, 2)):
            continue
        # Ascending so destination has already been processed.
        for k in range(1,M+1):
            move = (d[k]+p-1)//p
            d[k] -= move
            d[k*(p-1)//p] += move
    check(min(d)>=0 and sum(d)==MASS, "mass")
    cdf = [d[0]]
    recip = [0]
    for k in range(1,M+1):
        cdf.append(cdf[-1]+d[k])
        recip.append(recip[-1]+(1000*M*d[k]+999*k-1)//(999*k))
    return cdf, recip

def coefficients(s, S, residue):
    # s/D <= y/n <= S/D, t/D <= x/n <= T/D
    out=[]
    for t in range(D//4, D//2):
        T=t+1
        g=4*D-max(0,min(3*T-D,3*D//2-3*t))
        if residue==2:
            A=max(0, min(D-S,t)-max(0,D-t-s))
            A2=2*A
            upper=min(D-s,T)-max(0,D-T-S)
            c=g-4*(upper+min(upper,max(abs(s-2*T),abs(S-2*t))))
            term=min(M,400*M*D//(999*t))
        else:
            K=min(t,D-S)
            d0=max(2*t-S,D+t-2*S)
            d1=max(2*T-s,D+T-2*s)
            upper=min(T,D-s)
            U=upper+min(upper,max(abs(d0),abs(d1)))
            A2=2*K
            A=0
            c=g-4*U
            term=min(M,400*M*D//(999*t))
        check(c>0,s,S,t,c)
        out.append((g,c,99*A,99*A2,term))
    return out

def majorant(E, coefs, cdf, recip):
    k=min(M,4000*M*E//(999*D))
    # multiplied by D, including exceptional labels from the prime tail
    small=(F(D*5*cdf[k],24)+F(2*E*(recip[M]-recip[k]),3))
    large=0
    scale=40*M
    for g,c,ded,penalty,term in coefs:
        j=min(term,scale*(400*E-penalty)//(999*c),scale*(400*E-ded)//(999*g))
        if j>=0:
            large+=cdf[j]
    return F(small+F(large,2),MASS)+F(3*D*1000**3,2*P**3)

def certify(data, r, lo, hi, stride):
    steps=0
    worst=0
    for s in range(lo,hi,stride):
        S=min(hi,s+stride)
        coeff=coefficients(s,S,r)
        E=(D+2)//3
        nsteps=0
        while 200*E>=99*(D-S):
            U=majorant(E,coeff,*data)
            E2=U.numerator//U.denominator+1
            check(E2<E, "budget did not contract",r,s,S,E,U)
            E=E2
            steps+=1
            nsteps+=1
        worst=max(worst,nsteps)
    print("residue, range, denominator, stride, steps, max depth",r,lo,hi,D,stride,steps,worst)

def ordinary(q,b):
    return F(pow(b,-1,q),q)

def actual(n,z,strict):
    # strict-clearance experiments count equality as an obstruction
    return {v for v in range(1,9*n//4+1)
            if n*dist_to_int(v*z)<1 or (strict and n*dist_to_int(v*z)==1)}

def center(n,x,h,strict):
    if h>n+x:
        hits=[h,h-x,h+x,2*h-x,2*h,2*h+x]
        z=ordinary(h,x)
    elif 2*h+x<3*n:
        hits=[h,h+x,2*h,2*h+x]
        q=h-x
        if strict:
            z=ordinary(2*h+x,h)
            hits.append(2*h+2*x)
        else:
            z=F(pow(-x,-1,q)*n+1,q*n)
    else:
        hits=[h,h+x,h+2*x]
        z=ordinary(h+x,x)
    return {v for v in hits if 4*v<=9*n},z

def terminal(n,b,strict):
    rows={}
    used=set()
    for q in range(max(n+b,2*n-b)+1,2*n):
        if gcd(q,b)!=1:
            continue
        hits={v for v in [q-b,q,q+b] if 4*v<=9*n}
        if n<=26:
            check(actual(n,ordinary(q,b),strict)==hits|{b},n,q,b)
        check(used.isdisjoint(hits) and min(hits)>n,n,q,b)
        used.update(hits)
        rows[q]=hits
    return rows

def test_pair(n,x,y,base,term):
    A,B=(2-x)%4,(2+x)%4
    I={q for q in term if 2*n-x<q<n+y+x}
    if y%4==2:
        small={q for q in I if q%4==A}
        check_disjoint(n,x,y,base,term,small,set())
        R=I
        allowed=set(range(max(n+y,2*n-x)+1,min(2*n,n+y+x)))
        removed={h for q in allowed if q%4==B for h in [q-x,q-y+x]}
    else:
        R={q for q in term if (q%4==A and q>2*n-x) or
                              (q%4==B and q<n+y+x)}
        removed={q-y+x for q in range(max(n+y,2*n-x)+1,2*n) if q%4==A}
        removed.update(q-x for q in range(n+y+1,min(2*n,n+y+x)) if q%4==B)
    check_disjoint(n,x,y,base,term,R,removed)
    return len(R)

def check_disjoint(n,x,y,base,term,R,removed):
    used={v for h in base if h not in removed for v in base[h]}
    for q in R:
        check(used.isdisjoint(term[q]),n,x,y,q,used&term[q])

def controls():
    rows=pairs=trials=0
    for n in range(3,105):
        for strict in (False,True):
            Y={y:terminal(n,y,strict) for y in range(2,n,2) if 64*n<=100*y<=67*n}
            for y in Y:
                check(all(hits=={q-y,q} for q,hits in Y[y].items()),n,y)
            for x in range(1,n//2+1):
                terminal(n,x,strict)
                if x%2==0:
                    continue
                base={}
                used=set()
                for h in range(n+1,2*n):
                    if h%4!=2 or gcd(h,x)!=1 or 2*h+x==3*n:
                        continue
                    hits,z=center(n,x,h,strict)
                    if n<=26:
                        check(actual(n,z,strict)==hits|{x},n,x,h,z)
                    if h<=n+x and 2*h+x>3*n and 4*(h+2*x)<=9*n and (h+2*x)%8==4:
                        continue
                    check(min(hits)>n and all(v>2*n or v%4 for v in hits),n,x,h)
                    check(used.isdisjoint(hits),n,x,h,used&hits)
                    used.update(hits)
                    base[h]=hits
                    rows+=1
                if 4*x>=n:
                    for y in Y:
                        trials+=test_pair(n,x,y,base,Y[y])
                        pairs+=1
    print("center rows, pair cases, paired upper trials",rows,pairs,trials)

    # Cross-class reuse despite absent centers and doubles. Only two tests claimed.
    V=(set(range(1,22))-{1,9})|{31}
    check(len(V)==20 and all(j in V or 2*j in V for j in range(1,22)))
    for h in (22,40):
        check(h not in V and 2*h not in V)
        check(actual(21,center(21,9,h,False)[1],False)&V=={31})
    # One center conflicts with two different untrimmed upper trials.
    T=terminal(12,8,False)
    hits=actual(12,ordinary(18,5),False)-{5}
    check(T[21]&hits=={13} and T[23]&hits=={23})
    print("negative controls n=21, n=12 passed")

if __name__=='__main__':
    controls()
    data=sieve()
    for residue in (0,2):
        certify(data,residue,2560,2680,2)
