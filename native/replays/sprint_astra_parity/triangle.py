"""Exact row comparisons, run at the base checkout with python3 -OB."""
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle

def check(ok,*why):
    if not ok:
        raise ArithmeticError(why)

def row(n,a,d,H):
    return frozenset(v for v in range(1,H+1) if n*min(a*v%d,-a*v%d)<d)

def direct(n,H):
    plain=set()
    chosen=set()
    extra=set()
    S1=set()
    S3=set()
    omitted=set()
    for q in range(1,3*n+1):
        for a in range(q):
            if gcd(q,a)!=1:
                continue
            E=row(n,a,q,H)
            if q<=2*n:
                plain.add(E)
                if q<=n:
                    S1.add(row(n,n*a+1,n*q,H))
                    S3.add(row(n,3*n*a+1,3*n*q,H))
                continue
            r=pow(a,-1,q)
            h=min(r,q-r)
            s=q-2*h
            if h>n:
                check(E==frozenset(v for v in (s,h,h+s,2*h,q,2*(h+s)) if v<=H),n,a,q,h,s,E)
            if h<=n:
                chosen.add(E)
            elif h-s>n:
                omitted.add(E)
            else:
                if 2*(h+s)<=H:
                    extra.add(E-{2*(h+s)})
    # distinct minimal rows characterize all unrestricted list implications
    def minimal(rows):
        by_label={}
        keep=set()
        for E in sorted(rows,key=len):
            if any(R<=E for v in E for R in by_label.get(v,())):
                continue
            by_label.setdefault(min(E),[]).append(E)
            keep.add(E)
        return keep
    B=plain|chosen
    T=plain|S1|S3
    short=plain|S3
    long=set()
    for h in range(n+1,(3*n+1)//2):
        for s in range(1,3*n-2*h+1):
            if gcd(s,h)!=1:
                continue
            q=2*h+s
            if h-s<=n:
                long.add(row(n,pow(h,-1,q),q,H))
    check(minimal(short)==minimal(B),n,'third')
    target=B|long|extra
    check(minimal(T)==minimal(target),n,'first',minimal(T)-minimal(target),minimal(target)-minimal(T))
    check(not any(R<=E for E in omitted for R in T),n,'omitted')
    check(not any(R<=E for E in extra for R in B|long|omitted),n,'extra')
    return len(omitted),len(extra)

def blocks(V,n,a,q):
    return any(n*min(v*a%q,-v*a%q)<q for v in V)

def examples(n):
    A={v for v in range(1,9*n//4+1) if (100*v<=123*n and not 18*n<100*v<23*n) or 159*n<=100*v<=182*n}
    holes=((4,5),(102,103),(106,108),(204,206),(208,211))
    B={v for v in range(1,9*n//4+1) if all(not l*n<100*v<h*n for l,h in holes)}
    lostA=lostB=0
    for q in range(1,3*n+1):
        for a in range(q):
            if gcd(q,a)!=1:
                continue
            check(blocks(B,n,a,q),n,q,a,'B')
            if q<=2*n:
                check(blocks(A,n,a,q),n,q,a,'A')
            if q<=n:
                for j in (1,3):
                    check(blocks(A,n,j*n*a+1,j*n*q),n,q,a,j,'A')
            if q>2*n:
                r=pow(a,-1,q)
                h=min(r,q-r)
                s=q-2*h
                if 124*n<100*h<125*n and 18*n<100*s<23*n:
                    check(not blocks(A,n,a,q),n,q,a,'ordinary loss')
                    lostA+=1
                if 102*n<100*h<103*n and 4*n<100*s<5*n:
                    d=h-s
                    b=(-pow(s,-1,d))%d
                    check(not blocks(B,n,n*b+1,n*d),n,d,b,'shortened loss')
                    lostB+=1
    check(lostA>0 and lostB>0,n,lostA,lostB)
    print('Simultaneous examples n',n,'prescribed losses up to sign',lostA//2,lostB//2)

if __name__=='__main__':
    check(oracle.verify_239_240_exact() and oracle.verify_f_kill_mass() and oracle.verify_g2_barrier_exact(),'controls')
    for V,n in list(oracle.CANONICAL_SETS.values())+[([1,3,4,7],5)]:
        check(oracle.exact_L(V)[0]>0,V)
    sums=[0,0]
    for n in range(3,41):
        for i,k in enumerate(direct(n,9*n//4)):
            sums[i]+=k
    print('Exact minimal families n=3..40. Omitted and additional row counts',sums)
    examples(116)

    for n in range(3,26):
        direct(n,18*n//7)
    for m in (5,10,15):
        n,h,Q,H=7*m,6*m+1,15*m,18*m+3
        b=(-pow(Q,-1,h))%h
        lost=row(n,3*n*b+1,3*n*h,H)
        check(lost=={3*m-2,6*m+1,9*m-1,12*m+2,15*m},m)
        V=set(range(1,H+1))-lost
        for q in range(1,3*n+1):
            for a in range(q):
                if gcd(a,q)==1:
                    check(blocks(V,n,a,q),m,q,a)
    print('Upper endpoint n=3..25 and sharpness m=5,10,15')
