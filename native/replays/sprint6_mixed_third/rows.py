"""Height 9/4. Real coordinates in eighths. Each constraint is (terms >= rhs)."""
from collections import Counter
from itertools import product
from math import gcd

BINS = range(18)
N = 7*len(BINS)
U = (1,5)
CROSS = (1,2,4,5)
PAIRS = [(r,s) for r,s in product(range(6),repeat=2) if gcd(r,s,6)==1]


def v(i,r):
    if i not in BINS or not 0<=r<=6:
        raise ValueError((i,r))
    return 7*i+r


# Two entries give twice the class mean. For 0 use both lifts, or a fixed one.
def mean(i,r,lift=None):
    r %= 6
    if r:
        return [v(i,r)]*2
    return [v(i,0),v(i,6)] if lift is None else [v(i,lift)]*2


def valid(points):
    return (
        all(0<=x and 0<=y and 8<=x+y<=16 and 2*x+y>=18 and x+2*y>=18 for x,y in points)
        or (all(0<=x<=8 and y>=8 and x+y<=18 for x,y in points)
            and (all(y>=9 and x+2*y<=24 for x,y in points)
                 or all(x+2*y>=18 and 2*x+3*y<=32 for x,y in points))))


def line_rows():
    for i,j in product(BINS,repeat=2):
        for h,k in ((1,1),(2,-1),(-1,2)):
            if not valid([(i,j),(i+h,j+k)]):
                continue
            for (r,s),lift in product(PAIRS,(0,6)):
                terms=[]
                for a,d,b in ((i,h,r),(j,k,s),(i+j,h+k,r+s)):
                    for t in range(min(a,a+d),max(a,a+d)):
                        terms.extend([mean(t,b,lift)[0]]*(2//abs(d)))
                yield terms,2


def radial_rows():
    for i in range(8):
        for r in range(6):
            terms=mean(i,r)
            if r%3==0:
                lift=0 if r==0 else 6
                terms.extend([v(2*i,lift),v(2*i+1,lift)])
            else:
                for m in (2*i,2*i+1):
                    terms.extend(mean(m,2*r))
            if i in (3,4,5):
                for m in range(3*i,3*i+3):
                    terms.extend(mean(m,3*r))
            yield terms,2
            if i in (4,5) and r%3==0:
                for b in (U if r==0 else CROSS):
                    yield terms[:4]+mean(17-i,b),2
        if i!=3:
            for r in (1,2):
                yield [v(i,r),v(i,r+3),v(2*i,2*r),v(2*i+1,2*r)],2


def edges():
    for i,j,k in product(BINS,BINS,range(3)):
        box=list(product((i,i+1),(j,j+1)))
        pts=[(a,b) if k==0 else (a,b-a) if k==1 else (b-a,a) for a,b in box]
        if not valid(pts):
            continue
        lost=[(x+y,y,x)[k] for x,y in pts]
        if min(lost)<8 or max(lost)>14:
            continue
        for r,s in PAIRS:
            if (r+s,s,r)[k]%6!=3:
                continue
            x=v(i,s if k==2 else r)
            y=v(j,(s if k==0 else r+s)%6)
            yield x,y
            yield y,x


def system():
    # Each row has an enabling key, -1 for an unconditional inequality.
    pairs=set(edges())
    pool=set()
    def add(key,terms,rhs):
        pool.add((key,tuple(sorted(Counter(terms).items())),rhs))
    for family in (line_rows,radial_rows):
        for terms,rhs in family():
            add(-1,terms,rhs)
    for x,y in pairs:
        add(-1,[x,y],1)
        add(x,[x]*5,4)
        add(x,[x]*4+[y],4)
    return pairs, sorted(pool)


def domain(j):
    i,r=divmod(j,7)
    if 8<=i<14 and r==3:
        return 0,0
    if 14<=i<16 and r in U:
        return 5,12
    return 0,12


def cost(j):
    return 1 if j%7 in (0,6) else 2
