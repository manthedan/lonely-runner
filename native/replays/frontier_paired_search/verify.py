"""Exact controls for depth screening, paired minima and one common order."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, gcd, prod, lcm, isqrt
from pathlib import Path
import sys

for root in Path(__file__).resolve().parents:
    for lib in (root/'base'/'native',root/'native'):
        if (lib/'oracle.py').is_file():
            sys.path.insert(0,str(lib))
from oracle import exact_p_N, exact_L, CANONICAL_SETS
from paired_flow import network,minimum
from search import require, paired_price, best_paired, depth_limit, orders, screened, raw_menu


def actual(n,choices,step=1):
    omissions={step*(n-d) for d,t in choices}
    moved={step*t*(n-d) for d,t in choices}
    W=set(range(step,n*step,step)).difference(omissions)
    require(len(W|moved)==n-1 and len(omissions)==len(moved))
    return n*n*exact_p_N(W|moved,n)


def exhaustive():
    tested = optimum = nonpure = 0
    for n in range(5,23):
        for m in range(1,min(3,(n-1)//4)+1):
            best = pure = None
            for depths in combinations(range(1,(n-1)//4+1),m):
                for t in product(*(range(2,(n-1)//(2*d)+1) for d in depths)):
                    choices=tuple(zip(depths,t))
                    a=paired_price(n,choices)
                    b=actual(n,choices, 2 if n==10 else 1)
                    require(a==b,n,choices,a,b)
                    if best is None or best>a:
                        best=a
                    if max(t)==2 and (pure is None or pure>a):
                        pure=a
                    tested+=1
            a,C=best_paired(n,m)
            require(a==best and actual(n,C)==best,n,m,a,C,best)
            optimum += 1
            nonpure += pure>best
    require(best_paired(13,2)[0]==F(13,9))
    require(best_paired(14,1)[0]==0)
    print('Oracle pairs, minima, strict gains over pure in this window',tested,optimum,nonpure)


def full(n,modified):
    length=(n-1)//4
    raw=network(n,length)
    sums=[F(0) for _ in range(length+1)]
    for (d,e),w in raw.items():
        sums[d]+=w
    isolated={d for d,v in enumerate(sums) if modified and v*v<d}
    net={}
    for (d,e),w in raw.items():
        k=(d,length+1 if d in isolated or e in isolated else e)
        net[k]=net.get(k,F(0))+w
    out=[]
    for j in range(1,2*length+1):
        h=minimum(net,length,j)
        out.extend(sorted(h.difference(out)))
        if len(h)==length:
            return out
    raise ArithmeticError("Incomplete full order")


def cuts():
    count=changes=0
    for n in list(range(5,62))+[76,103,157,192]:
        a=full(n,True)
        b=full(n,False)
        for m in sorted(set((1,max(1,len(a)//2),len(a)))) if n>70 else range(1,len(a)+1):
            require(orders(n,m)==a[:m] and orders(n,m,False)==b[:m],n,m)
            changes+=a[:m]!=b[:m]
            count+=1
    print('Complete versus screened prefixes, differences between order rules',2*count,changes)
    require(changes>0)
    for n,m in ((10**111+1,4),(2**1024+5,6),(2**1024+5,7)):
        a=orders(n,m)
        require(a[:3]==orders(n,3))
        print('Bits, budget, prime screen, actual order',n.bit_length(),m,depth_limit(n,2*m),a)
    require(orders(2**1024+5,7)[:6]==orders(2**1024+5,6))


def bounds():
    # Check both arguments for the terminal interval and the primal odd sink.
    require(8192*400<1811**2 and 24*(1811*13+14*20)<7*4096*20)
    checks=raw=0
    for n in range(321,2101,101):
        for c in (1,2,4):
            b=depth_limit(n,c)
            keep=set(screened(n,b,c))
            for d in range(1,(n-1)//4+1):
                if d in keep:
                    continue
                q=n-d
                sink=sum((F(n*(2*d-f),q*f) for f in range(d|1,2*d,2) if gcd(q,f)==1),F(0))
                require(sink>c,n,d,c,sink,b)
                checks+=1
    for n in (17,58,119,700):
        for d in range(1,(n-1)//4+1):
            q=n-d
            expected={}
            for t in range(2,(n-1)//(2*d)+1):
                v=F(2*n,q)*sum((F(d,f)-F(1,t) for f in range(d,t*d) if gcd(q,f)==1),F(0))
                if v<=8:
                    expected[t]=v
                raw+=1
            require(dict(raw_menu(n,d,F(8)))==expected,n,d)
    N=24576
    isprime=bytearray([1])*(2*N+1)
    for p in range(2,isqrt(2*N)+1):
        if isprime[p]:
            isprime[p*p::p]=bytearray(1+(2*N-p*p)//p)
    for d in (4096,4097,8192,12809,17777,N):
        product_p=prod(i for i in range(d+1,2*d-d//32+1) if isprime[i])
        require(product_p**8>1<<d, d)
        require(comb(2*d,d)*(2*d+1)>=1<<(2*d))
    print('Odd sink exclusions, raw prices, binomial intervals',checks,raw,6)


def losses():
    # Central costs with all small lifts enumerated and disjoint strips kept.
    cases=0
    for n,m,Q in [(9,2,2),(13,2,3),(14,2,6),(15,2,4),(21,3,2)]:
        optimum,_=best_paired(n,m)
        for j in range(12):
            H=sorted({1+(3*j+v)%(n-1) for v in range(m)})
            if j%2:
                H[-1]=n-1
            inserted=[Q*n+1+j+v*Q for v in range(m)]
            if j%2:
                inserted[-1]=2*Q*(n-1)
            require(len(set(inserted))==m)
            rows=[(i//gcd(i,Q),Q//gcd(i,Q)) for i in inserted]
            unpaired=[q for q in H if not any(b==1 and a%q==0 and
                     2*(a//q)*(n-q)<n for a,b in rows)]
            W={Q*i for i in range(1,n) if i not in H}|set(inserted)
            require(len(W)==n-1)
            P=n*n*exact_p_N(W,n)
            total=F(0)
            for q in unpaired:
                d=n-q
                R=max([F(0)]+[F(1,j) for j in range(2,(n-1)//q+1) if q*j not in H])
                for z in range(Q):
                    C=max([R]+[F(b*q,a) for a,b in rows if a%q==z%b==0])
                    total+=F(2*n,q*Q)*sum((max(0,F(d,f)-C) for f in range(d,n)
                                                    if gcd(q,f)==1),F(0))
            require(P>=optimum+total-48*m*len(unpaired),n,W)
            cases+=1
    for k in range(2,8):
        for b in combinations(range(2,11),k):
            mod=lcm(*b)
            prob=F(sum(all(z%i for i in b) for z in range(mod)),mod)
            require(prob>=prod(F(i-1,i) for i in b))
            require(all(4*(i-1)**i>=i**i for i in b))
    print('Unrestricted races and dependent lift patterns',cases,sum(comb(9,k) for k in range(2,8)))


def very_large():
    power=1<<22
    n=(1<<power)+1
    bits=n.bit_length()
    require(bits>=512*bits.bit_length()**2 and bits>131072*bits.bit_length())
    require(16*bits>1024*30*(32*bits).bit_length())
    require(16*bits<18*power)
    for k in range(1,9):
        p=1+2*power*k
        require(pow(2,power,p)!=p-1)
    require(paired_price(n,((1,2),))==F(n,n-1))
    zero=6*(1<<power)+2
    require(paired_price(zero,((2,2),))==0)
    print('Large single-change control at 2^J+1, J =',power,
          'possible divisors excluded',8,'nonzero paired witness and zero neighbor verified')


if __name__=='__main__':
    require(CANONICAL_SETS and exact_L([1,2,3])==(F(1,4),F(1,4)))
    exhaustive()
    cuts()
    bounds()
    losses()
    very_large()
    print('PASS. The controls test finite ingredients, not the large-size threshold.')
