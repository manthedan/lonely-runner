"""Independent rational bounds. No code is imported from candidate06."""
from fractions import Fraction as F
from functools import lru_cache
from math import prod, gcd

def need(ok, *context):
    if not ok:
        raise ArithmeticError(context)

A, Y, B, eps = F(51,50), F(11,8), F(193,1000), F(1,10000)
D = {1:F(1297,1000), 2:F(1775,1000), 4:4, 8:35, 12:500, 20:264000}
P = [p for p in range(3,3001,2) if all(p%q for q in range(3,p,2))]
I = tuple(P[:4])
masks = [n for n in range(1,1156) if 1155%n == 0]
scale = 10**10

def up(x):
    return F(-((-x*scale)//1),scale)

@lru_cache(None)
def logbox(x):
    need(x>=1,x)
    n = (x//1).bit_length()-1
    # Evaluate on [1,2] by the positive series in 1-1/x, with a geometric majorant.
    z = 1-F(2**n,x)
    lo = sum(F(z**j,j) for j in range(1,29))
    hi = lo+F(z**29,29*(1-z))
    if n:
        lo += n*ln2lo
        hi += n*ln2hi
    return -up(-lo), up(hi)

ln2lo = sum(F(1,j*2**j) for j in range(1,35))
ln2hi = ln2lo + F(1,35*2**34)

@lru_cache(None)
def lam(p):
    return F(p,p-1)

def ordinary(p,k):
    return 1+F(lam(p)**k-1,p)

def prob(mask):
    return F(prod(1 if mask%p==0 else p-1 for p in I),1155)

@lru_cache(None)
def beta(mask,divisor):
    return prod((F(p-1,p) for p in I if mask%p and divisor%p==0),start=F(1))

after = {k:F(D[k],prod(ordinary(p,k) for p in I)) for k in D}
def check_constants():
    need(ln2lo>F(1,2)+B+eps and A*D[1] < F(1324,1000))
    for k,c in D.items():
        e = F(1)
        for p in P:
            e = up(e*ordinary(p,k))
        need(e*F(3000-k,3000-2*k)<c, k)
    loss = F(0)
    for mask in masks:
        w = F(1,beta(1,mask))
        loss += prob(mask)*min(max(w-2,0)+w*(after[1]-1),
                                F(19**19,2**19*20**20)*w**20*after[20])
    need(loss<F(1,200) and A*loss < 2*B*(A-1))
    need(prod(F(p-1,p) for p in P if p<401)>F(186,1000))
    need(2*(2+logbox(401)[1])<F(401,25))
    need(A*D[1]**2*(1+logbox(3)[1])<4 and 2*(1+logbox(14)[1])<8)
    need(sum(gcd(n,210)==1 for n in range(210))==48)
    s = F(1)
    for n in range(1,211):
        if n in P:
            s *= lam(n)
        need(s**4<=16*n,n)
    need((s*F(210,162))**4<16*210)
    need(F(7,6)**4<2)
    need(prod(max(F((j+1)**4,p**j) for j in range(6)) for p in [2]+P[:5])<9**4)
    need(26**4 < 2**19 and F(9,26**2)*(16+F(24,26))<F(258,1000))
    print('Constants: orders',tuple(D),'stop loss upper per billion',-((-loss*10**9)//1))

def screen():
    # Independently build upward prefix sums using smallest prime factor recurrence.
    end=2**19
    s=10**7
    spf=list(range(end))
    for p in range(2,725):
        if spf[p]==p:
            for n in range(p*p,end,p):
                if spf[n]==n:
                    spf[n]=p
    odd=[s]*end
    partial=[0]*end
    harmonic=[0]*end
    primeprod={1:s}
    b=s
    for n in range(1,end):
        p=spf[n]
        odd[n]=odd[n//p]
        if p>2 and (n//p)%p:
            odd[n]=(odd[n]*p+p-2)//(p-1)
        if p==n and p>2:
            b=(b*p+p-2)//(p-1)
            primeprod[p]=b
        partial[n]=partial[n-1]+(odd[n]+n-1)//n
        harmonic[n]=harmonic[n-1]+(s+n-1)//n
    costs=[0]*end
    for v in range(3,end):
        unit=(partial[v-1]-partial[v//2-1])*1324
        if v%2:
            unit+=-((-unit*primeprod[spf[v]])//s)
            if v%3:
                lo=max(1,v//(7 if gcd(v,1155)==1 else 3))
                unit+=2000*(harmonic[v-1]-harmonic[lo-1])
        for multiple in range(v,end,v):
            costs[multiple]+=unit
    tests=[t for t in range(3,end) if t<18 or 2*costs[t]>=258*s*t]
    need(max(tests)<P[-1],max(tests))
    print('First integer screen at scale',s,'survivors',len(tests),'maximum',max(tests))
    return tests
