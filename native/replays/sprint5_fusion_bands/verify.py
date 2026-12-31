"""Dyadic band count. Directed sieve adapted from Sprint 5 upper and Sprint 4 profile."""

from fractions import Fraction as F
from math import isqrt

M = 8192
MASS = 10**30


def check(test, *why):
    if not test:
        raise ValueError(why)


def ceildiv(a, b):
    return -((-a) // b)


def sieve():
    """Upper bounds at j/M for the cumulative distribution function."""
    d = [0] * (M + 1)
    d[M] = MASS
    mean = square = F(1)
    for p in range(3, 4097, 2):
        if any(p % q == 0 for q in range(3, isqrt(p) + 1, 2)):
            continue
        mean *= 1 + F(1, p * (p - 1))
        square *= 1 + F(2 * p - 1, p * (p - 1) ** 2)
        for k in range(1, M + 1):
            if not d[k]:
                continue
            s = ceildiv(d[k], p)
            d[k] -= s
            d[k * (p - 1) // p] += s
    check(sum(d) == MASS and d[0] == 0)
    check(mean * F(4096, 4095) < F(13, 10) and square * F(4096, 4093) < 2)
    # Combine directed convolution, total mass and second moment.
    for j in range(1, M + 1):
        d[j] += d[j - 1]
    c = [0]
    for j in range(1, M + 1):
        b = min(M, j * 512 // 511)
        cap = min(F(1), F(2 * j * j, M * M), F(d[b], MASS) + F(3, 65536))
        c.append(ceildiv(cap.numerator * M, cap.denominator))
    return c

from math import gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle as O

N = 64
DEPTH = 11
DEN = 1024

def bands():
    for j in range(1, DEPTH+1):
        for i in range(N,2*N):
            a=F(i,N*2**(j+1))
            b=F(i+1,N*2**(j+1))
            odd = (F(2)/min(2*a,1-b), F(2)) if j==1 else (F(4), F(4))
            steps=[]
            for _ in range(j-1):
                a*=2
                b*=2
                steps.append(F(2)/max(F(1,3),min(2*a,1-2*b),a))
            for z in odd:
                yield 2**(DEPTH-j), [z]+steps

def paths():
    data=[]
    for mass,prices in bands():
        prev=0
        pieces=[]
        for t in sorted(set(prices),reverse=True):
            a=b=0
            for s in prices:
                a,b=b,max(b,a+int(s>=t))
            if b>prev:
                pieces.append((b-prev,t.numerator*M,t.denominator*DEN))
            prev=b
        data.append((mass,pieces))
    return data

def calc():
    c=sieve()
    data=paths()
    div=4*N*2**(DEPTH+1)*M
    # Odd roots below 2^(-DEPTH-1) with all their descendants through 1/2.
    tail=(DEPTH+2)*2*N*M
    worst = (-DEN*div,0,0)
    for i in range(DEN//64+1,DEN//2+1):
        total=tail
        for mass,pieces in data:
            total+=mass*sum(r*c[min(M,ceildiv(i*u,v))] for r,u,v in pieces)
        worst=max(worst,(DEN*total-(i-1)*div,i,total))
    d,i,total=worst
    print('bound',F(d,DEN*div),'at',F(i,DEN),'mass',F(total,div),'cases',len(data),DEN//2-DEN//64)
    check(d<0)
def controls():
    check(O.verify_f_kill_mass() and O.verify_g2_barrier_exact())
    O.verify_239_240_exact()
    check(O.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    check(O.unit_charges() == (97, 25, 7376, 83))
    check(O.unit_geometry() == (2680, 2493, 5173, 258, 2461))
    print("oracle barriers, 1347, near-unit pressures and saturation data passed")
    examples = dict(O.CANONICAL_SETS)
    examples["n22"] = ([1,4,5,6,7,16,25,29,*range(34,48)],22)
    for m in (1,2,3,4,6):
        examples["3m-" + str(m)] = ([*range(1,m),*range(4*m+1,6*m+1)],3*m)
    for i, d in enumerate([set(),{70},{72},{70,72}]):
        examples["tight-" + str(i)] = (sorted((set(range(1,74))-d) | {2*x for x in d}),74)
    print("control n size fits A_o A_e U_o U_e D O indexed ordinary p")
    for name,(v,n) in examples.items():
        actual = set(v)
        a = set(range(1,n//2+1))-actual
        u = {x for x in range(n//2+1,n+1) if x not in actual and 2*x not in actual}
        d = {x for x in range(3*n//4+1,n+1) if x % 2 == 0 and x not in actual}
        o = {x for x in actual if x > n and x % 2}
        p = O.exact_p_N(v,n)
        indexed = 0
        for j in (0,1,3):
            for q in range(1, (n if j else 2*n)+1):
                for b in range(q):
                    if gcd(b,q) > 1:
                        continue
                    s,t = (b*j*n+1, q*j*n) if j else (b,q)
                    indexed += int(all(n*min(s*x%t,-s*x%t) >= t for x in actual))
        ordinary = O.exact_K(v,n,3*n-1)-sum(O.exact_K_at_M(v,n,q) for q in (n,2*n))
        if name in ("EX_CONSEC_12","EX_DOUBLES_12"):
            check(indexed == ordinary == p == 0)
        if name.startswith("tight"):
            check(ordinary == p == 0)
        if name == "n22":
            check(indexed == 0 and len(u) > 0)
        pop = [sum(x % 2 == r for x in subset) for subset in (a,u) for r in (1,0)]
        print(name,n,len(v),int(max(v)<=9*n//4),*pop,len(d),len(o),indexed,ordinary,p)


def actual(n,q,r,j):
    a=pow(r,-1,q)
    if j:
        a,q=a*j*n+1,q*j*n
    return {v for v in range(1,2*n+1) if n*min(a*v%q,-a*v%q)<q}

def rows():
    counts=[0]*7
    for n in range(3,71):
        for x in range(1,n):
            for h in range(n+1,2*n):
                if gcd(x,h)>1 or h==n+x or 2*h+x==3*n:
                    continue
                if h>n+x:
                    z=actual(n,h,x,0)
                    req={x,h,h-x,h+x}
                    counts[0]+=1
                elif 2*x<=n and h+x<2*n:
                    req={x,h,h+x}
                    if 2*h+x<3*n:
                        z=actual(n,2*h+x,h,0)
                        a=actual(n,h-x,-x,1)
                        check(a<=req,n,x,h,a)
                        counts[1]+=1
                    else:
                        z=actual(n,h+x,x,0)
                        counts[2]+=1
                else:
                    continue
                check(z=={v for v in req if v<=2*n},n,x,h,z,req)
                if x%2 and 2*x<=n:
                    w={v for v in z if v!=x and v%4}
                    if h%4==0 and h<n+x:
                        check(w=={h+x})
                        counts[3]+=1
                    if h%4==0 and h>2*n-x:
                        check(w=={h-x})
                        counts[4]+=1
                    if (h+x)%4==0 and h<n+x:
                        check(w=={h})
                        counts[5]+=1
                    if (h-x)%4==0 and h>2*n-x:
                        check(w=={h})
                        counts[6]+=1
    print('P Lshort Llong forced windows n=3..70',*counts)
    for k in range(1,12):
        for mask in range(2**k):
            a=b=0
            for i in range(k):
                a,b=b,max(b,a+(mask>>i & 1))
            best=max(m.bit_count() for m in range(mask+1) if (m&mask)==m and not m&(2*m))
            check(b==best)
    print('all path masks through length 11 checked')

if __name__=="__main__":
    controls()
    rows()
    calc()
