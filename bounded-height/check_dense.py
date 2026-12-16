"""Exact finite sanity checks for replacement.md. No floating point or dependencies.
These checks stress the local estimates and do not constitute a proof of the
asymptotic matching theorem. Run with python3 check_dense.py.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
from random import Random

rng = Random(137)

def floor(x):
    return x.numerator // x.denominator

def ceil(x):
    return -floor(-x)

def cost(n, q, g, a, b, C):
    """Sum the lengths blocked by positive and negative nonzero residues.
    Directly intersect arcs in time, independently of the congruence bound.
    """
    # Measure endpoints in units of 1/(a*C.denominator). The integer
    # residue z*b*q-a*U replaces z-y after clearing its denominator.
    assert g % b == 0 and gcd(a, b) == 1
    c, d = C.numerator, C.denominator
    width = b*q
    period = n*width
    total = 0
    for U in range(g*q):
        start = a*U*n
        lo = -((width-start)//period)
        hi = ((start+width)*d+a*c)//(period*d)
        for z in range(lo, hi+1):
            delta = z*period-start
            if delta:
                left = max(0, (delta-width)*d)
                right = min(a*c, (delta+width)*d)
                total += max(0, right-left)
    return Q(total, g*a*d)

def test_cost():
    for _ in range(2500):
        n = rng.randrange(2,65); q = rng.randrange(1,n)
        g = rng.randrange(1,26)
        w = Q(rng.randrange(1, 5*n*g+2), g)
        C = Q(rng.randrange(1,12), rng.randrange(1,9))
        assert cost(n,q,g,w.numerator,w.denominator,C) <= 6*q*C/n

def test_lifts():
    for _ in range(4000):
        g = rng.choice([2,4,6,8,10,12,24,30,42,60,72,90,210,420])
        q = rng.randrange(1,80)
        p = rng.choice([p for p in range(q) if gcd(p,q)==1])
        bs = [b for b in range(2,g+1) if g%b == 0 and rng.randrange(4)==0]
        lifts = sum(all((p+j*q)%b != 0 for b in bs) for j in range(g))
        assert Q(lifts,g) >= prod(1-Q(1,b) for b in bs)

def test_active():
    for _ in range(3500):
        n = rng.randrange(2,250)
        w = Q(rng.randrange(1,10*n*n),rng.randrange(2,25))
        a,b=w.numerator,w.denominator
        if b==1: continue
        # Use the largest possible Y, including all smaller choices.
        count=sum(a%q==0 and (a//q)*(n-q)<b*max(Q(n,2),2*(n-q))
                  for q in range(1,n))
        assert count <= 2*b

def test_retained():
    count = 0
    for n in range(2,48):
        for q in range(1,n):
            d = n-q
            for Y in [max(Q(n,2),2*d)]+[k*d for k in range(2, n) if 2*k*d<n]:
                C = Q(2*d)/Y
                # Common denominator for both endpoints is 6*C.denominator*q*n.
                step = 6*C.denominator*n
                den = step*q
                margin = den//n
                for F in range(d,n):
                    if gcd(F,q)>1 or 4*F>3*Y: continue
                    p = (-pow(F,-1,q)) % q
                    for m in range(1,n):
                        if m==q: continue
                        # Check monotone motion stays inside a good interval.
                        lo = m*(p*step+3*C.numerator)
                        hi = m*(p*step+4*C.numerator)
                        base = lo//den*den
                        assert lo-base >= margin and hi-base <= den-margin
                        count+=1
    return count

def test_sieve():
    count=0
    for _ in range(60000):
        K = rng.randrange(2,25)
        d,dp = rng.randrange(1,1000),rng.randrange(1,1000)
        k = rng.randrange(2,K+1)
        n = 10*(K+1)*max(d,dp)+1
        q = n-d
        F = rng.randrange(d+1,d+d//4+2)
        if 4*F>=5*d or gcd(F,q)>1 or any(F%j==0 for j in range(2,K+1)): continue
        p = (-pow(F,-1,q))%q
        w = k*(n-dp)
        lo=Q(w*p,q)+Q(2*w,3*q*n)
        hi=Q(w*p,q)+Q(3*w,4*q*n)
        assert lo-floor(lo)>Q(1,n) and hi-floor(lo)<1-Q(1,n)
        count+=1
    return count

if __name__=='__main__':
    test_cost(); test_lifts(); test_active()
    print('Nonzero-residue costs, avoidance proportions and active-hole counts passed.')
    print('Retained intervals tested:',test_retained())
    print('Small-multiplier exclusion intervals tested:',test_sieve())
