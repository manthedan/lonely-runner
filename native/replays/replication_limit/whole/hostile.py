"""Projection losses and primorial tight races."""
from fractions import Fraction as F
from math import gcd,prod,isqrt
from lifts import price, compare
from bounds import need

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def discarded():
    m=2
    d=1000*m
    p=next(p for p in range(10*d+m*m+1,2*(10*d+m*m)) if prime(p))
    N=p+d
    D=price(N,2,{p},[4*p])
    race=price(N,2,{p,N-1},[4*p,p],p)
    filled=price(N,2,{p,N-1},[4*p,4*(N-1)])
    floor=F(3*d,40)-3*(m+N.bit_length())
    need(D-race>=floor>18*m and filled-race>18*m)
    need(D-race<=12*m+3*2001*m and filled-race<=18*m+3*2001*m)
    # Occupied lifts at the exact q chart. Exactly half fail the extra row for every z.
    for f in range(d,5*d//4):
        h=-pow(f,-1,p)%p
        need(sum((p*j+h)%2==0 for j in (0,1))==1)
    print('Adverse Q=2, N, m, depth, prime',N,m,d,p)
    print('Floor P(original), P(keep), P(fill)',race//1,D//1,filled//1,
          'floor increases',(D-race)//1,(filled-race)//1,'vs',18*m)
    for size in (3,13,100,1000,10**20,10**70):
        high=2*(10000*size+size*size)+1000*size
        need(75*size-3*(size+high.bit_length())>18*size)

def tight(oracle):
    depths=[]
    d=2
    for m in (1,2,3):
        depths.append(d)
        modulus=prod(p for p in range(2,2*d) if prime(p))
        N=d+modulus
        holes={N-x for x in depths}
        for x in depths:
            need((N-x)%2==0 and all(gcd(N-x,f)>1 for f in range(x,2*x)))
        need(all(gcd(a,b)>1 for a in holes for b in holes))
        added=[2*q for q in holes]
        need(price(N,1,holes,added)==0,'tight',m)
        if m==1:
            need(compare(oracle,N,1,holes,added)==0)
            need(oracle.exact_L([v for v in range(1,N) if v not in holes]+added)[0]==F(1,N))
        # t=1/N has the weak clearance: unchanged speeds are 1..N-1, doubles are in (N,2N).
        need(all(N<w<2*N for w in added) and 1 not in holes)
        print('Primorial race depths',depths,'N bits',N.bit_length(),'strict P=0, weak equality')
        d=N

def invisible():
    from math import factorial
    # A smaller nested prime modulus suffices for the two-location test.
    x=4
    y=x+prod(p for p in range(2,3*x) if prime(p))
    high=y+prod(p for p in range(2,3*y) if prime(p))
    for N,options in ((high,((x,3),(y,2),(y,3))),(x+factorial(401*x),((x,401),(x,2)))):
        H={N-1,N-2}
        rows=[2*q for q in H]
        v=price(N,1,H,rows)
        need(v>0)
        for d,t in options:
            q=N-d
            need(3*t*d<q)
            need(all(gcd(q,f)>1 for f in range(d,t*d)))
            need(all(gcd(q,r)>1 for r in H))
            need(price(N,1,H|{q},rows+[t*q])==v,d,t)
        print('Equal exact positive price with added (depth,t)',options,'N bits',N.bit_length())
