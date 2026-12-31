"""Enumerate actual strict P2 indices and independently descend to terminal pairs."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int, exact_K_at_M


def require(test,*details):
    if not test:
        raise ValueError(details)


def bits(S):
    return sum(1<<x for x in S)


def rows(n):
    # Direct rational tests through 2n, retained with multiplicity.
    for q in range(n+1,2*n+1):
        for b in range(1,q):
            if gcd(b,q)>1:
                continue
            hit=bits(v for v in range(1,9*n//4+1)
                     if (b*v%q)*n<q or (b*v%q)*n>(n-1)*q)
            yield q,b,hit


def top(n):
    return [x for x in range(1,n+1,2) if 4*x>3*n]


def subsets(ground):
    for mask in range(1<<len(ground)):
        yield {v for j,v in enumerate(ground) if mask>>j&1}


def terminal(n,D,stats):
    # Follow repeated midpoint maps to the FIRST failed midpoint. The
    # terminal pair and iteration count must reconstruct the original.
    encoded=set()
    bad=set()
    pairs={(y,s) for y in D for s in D if gcd(y,s)==1}
    for y,s in pairs:
        t=s
        j=0
        while (y+t)//2 in D:
            t=(y+t)//2
            j+=1
            require((y,t) in pairs and (t-y)*(1<<j)==s-y)
        require((y,t,j) not in encoded and y+(t-y)*(1<<j)==s)
        encoded.add((y,t,j))
        bad.add((y,t))
        stats["maximum depth"]=max(stats["maximum depth"],j)
    require(bad=={(y,s) for y,s in pairs if (y+s)//2 not in D})
    for L in range(1,n.bit_length()+1):
        tail=sum(j>=L for y,t,j in encoded)
        require(tail<=len(D)*(n>>(L+3)) and len(pairs)<=L*len(bad)+tail,n,D,L)
    stats["pairs"]+=len(pairs)
    stats["terminal pairs"]+=len(bad)
    stats["subsets"]+=1
    return pairs,bad


def realizations():
    stats=Counter()
    for n in (*range(2,65),73,89,103,113):
        ground=top(n)
        odds=set(range(1,2*n,2))
        always=bits(odds-set(ground))
        active=[(q,b,H) for q,b,H in rows(n) if not H&always]
        for D in subsets(ground):
            pairs,bad=terminal(n,D,stats)
            remaining=bits(set(ground)-D)
            doubles=bits(2*y for y in D)
            misses={(q,b) for q,b,H in active if not H&remaining}
            with_doubles={(q,b) for q,b,H in active if not H&(remaining|doubles)}
            require(misses=={(y+s,pow(y,-1,y+s)) for y,s in pairs})
            require(with_doubles=={(y+s,pow(y,-1,y+s)) for y,s in bad})
            require(all(n<q<2*n for q,b in misses))
    print("iterated descent and two exact P2 realizations per D",sorted(stats.items()))


def budget(n):
    # Exhaust all memberships on the odd partner window and upper even
    # interval. Other speeds are present, minimizing K for these variables.
    odds={s for s in range(1,2*n,2) if 5*n<8*s<10*n}
    evens={q for q in range(2,2*n+1,2) if 2*q>3*n}
    fixed=bits(set(range(1,9*n//4+1))-odds-evens)
    active=Counter(H for q,b,H in rows(n) if q<2*n and not H&fixed)
    ordered={(y,s) for y in top(n) for s in odds if gcd(y,s)==1
             and y+2*s>9*n//4 and y+s<2*n}
    total=Counter()
    even_lists=[(E,bits(E)) for E in subsets(sorted(evens))]
    for holes in subsets(sorted(odds)):
        D=set(top(n))&holes
        doubles={2*y for y in D}
        absent={(y,s) for y,s in ordered if y in D and s in holes}
        T={(y,s) for y in D for s in D if gcd(y,s)==1}
        intern={(y,s) for y,s in absent if y+s in doubles}
        require(T<=absent and {(y,(y+s)//2) for y,s in intern}<=T and len(intern)<=len(T))
        bad=absent-intern
        O=bits(odds-holes)
        remaining=[(H,w) for H,w in active.items() if not O&H]
        for E,mask in even_lists:
            R=E-doubles
            K=sum(w for H,w in remaining if not mask&H)
            charged=sum(y+s in R for y,s in bad)
            require(len(bad)-charged<=K and charged<=len(D)*len(R))
            require(len(absent)<=K+len(D)*len(R)+len(T))
            total["V"]+=1
            total["paired charges"]+=charged
            total["outside D^2"]+=len(absent)-len(T)
            total["inside midpoint"]+=len(intern)
    print("all varying odd partners / upper evens",n,len(odds),len(evens),sorted(total.items()))


def examples():
    for n in (22,48,74,101,192):
        D={y for y in top(n) if y%3==0}
        A=set(range(1,2*n,2))-D
        B=(set(range(1,n+1))-D)|{s for s in range(n+1,2*n) if 4*s<5*n and s%3}
        for V in (A,B):
            require(not any(exact_K_at_M(V,n,q) for q in range(n+1,2*n)))
            require(not any(2*v>3*n and not v%2 for v in V))
            require(set(top(n))-V==D)
        require(len(A)==n-len(D) and abs(24*len(D)-n)<=24)
        high=sum(s%2 for s in B if s>n)
        require(abs(12*high-n)<=24 and exact_K_at_M(A,n,2)>0)
        print("P2 covers n, |D|, |A|, |B|, B high odd",n,len(D),len(A),len(B),high)
    for n,r,q in ((400,303,704),(1200,903,2104)):
        D={y for y in top(n) if y%3==0}
        V=(set(range(1,n+1))-D)|{2*y for y in D}
        b=pow(r,-1,q)
        m=min(dist_to_int(F(b*v,q)) for v in V)
        require(m>F(1,n) and n<q<2*n and gcd(b,q)==1)
        print("first-grid replacement misses",n,b,q,m)


if __name__=="__main__":
    realizations()
    for n in (17,22,25,32):
        budget(n)
    examples()
