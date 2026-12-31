"""Strict times from odd omissions near n/4. Invoke with n−1 speeds as integer arguments."""
from fractions import Fraction
from math import gcd, isqrt

TABLE=((2,), (0,3), (0,3), (0,3), (0,3), (1,), (0,), (3,))

def limits(n,x):
    h=9*n//4
    return max(n,(h-x)//2,2*n-4*x),min(n+x,2*n-3*x-1)

def trials(n,x):
    """Yield u, row number, rational denominator, inverse label and high blockers."""
    h=9*n//4
    l,t=limits(n,x)
    inv=pow(x,-1,8)
    for u in range(l+1,t+1):
        if gcd(u,x)>1:
            continue
        z=u*inv%8
        for i in TABLE[z]:
            if i==0 and 2*u<=h and z in (3,4):
                continue
            if i:
                q=u+i*x
                labels=(q-x,q,q+x)
            else:
                q=2*u+x
                labels=(u,u+x,2*u)
            yield u,i,q,x if i else u,tuple(v for v in labels if v<=h)

def phi(x):
    m=x
    r=x
    for p in range(3,isqrt(x)+1,2):
        if p*p>m:
            break
        if m%p==0:
            r-=r//p
            while m%p==0:
                m//=p
    if m>1:
        r-=r//m
    return r

def parameters(n,v):
    if n<3 or len(v)>n-1 or any(type(a)!=int or a<1 or 4*a>9*n for a in v):
        raise ValueError('Require n≥3 and at most n−1 distinct positive speeds through floor(9n/4).')
    d=sum(1 for y in range(1,n+1) if y not in v and (
        (y%2 and 2*y>n) or (2*y not in v and ((y%2 and 2*y<=n) or y%4==0))))
    left=(499*n+1999)//2000
    roots=[x for x in range(left|1,501*n//2000+1,2)
           if x not in v and 100*phi(x)>=99*x]
    return d,roots

def find(n,speeds):
    seq=tuple(speeds)
    v=set(seq)
    if len(v)!=len(seq):
        raise ValueError("Use distinct speeds.")
    d,roots=parameters(n,v)
    if not roots or 1000*d>n:
        raise ValueError('Outside the sufficient condition. See Step 1 of the proof.')
    x=roots[0]
    q,a=6,1
    if n!=4:
        for _,_,q,b,r in trials(n,x):
            if v.isdisjoint(r):
                a=pow(b,-1,q)
                break
        else:
            raise ArithmeticError('No trial cleared')
    m=min(min(a*w%q,-a*w%q) for w in v)
    if not (n<q<3*n and m*n>q and gcd(a,q)==1):
        raise ArithmeticError('Strict margin check failed')
    return x,Fraction(a,q),Fraction(m,q)

if __name__=='__main__':
    import sys
    speeds=list(map(int,sys.argv[1:]))
    if len(speeds)!=len(set(speeds)):
        raise ValueError('Use distinct speeds.')
    print('omission, reduced time, minimum distance',*find(len(speeds)+1,speeds))
