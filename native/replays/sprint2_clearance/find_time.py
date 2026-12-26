"""Strict Lonely Runner witnesses for the upper-half theorem. Standard library only.
Usage: python3 -OB find_time.py 1 3 5 7 8 9 10 11 12 16 24
"""
import argparse
from fractions import Fraction
from math import gcd

def find_time(speeds):
    """Return (reduced time, minimum distance) in the certified regime."""
    v=set(speeds)
    n=len(speeds)+1
    if len(v)!=n-1 or n<3 or any(type(x)!=int or x<=0 or 4*x>9*n for x in v):
        raise ValueError('Supply n−1 distinct positive integer speeds ≤ floor(9n/4), n≥3.')
    missing=[x for x in range(1,n//2+1) if x not in v]
    b=sum(x not in v for x in range(n//2+1,n+1))
    if len(missing)<499*b:
        raise ValueError('Outside this theorem. The number missing through n/2 must be at least 499 times the number missing in (n/2,n].')
    def result(a,q):
        m=min(min(a*x%q,-a*x%q) for x in v)
        if n*m<=q or gcd(a,q)!=1 or not n<q<3*n:raise ArithmeticError((n,a,q,m))
        return Fraction(min(a,q-a),q),Fraction(m,q)
    for x in missing:
        if 4*x<=n and 2*x not in v:
            if n==4:return result(2 if 9 in v else 1,11)
            lo=9*n//4+2*x
            q=lo+1+(-lo)%x
            return result(pow(x,-1,q),q)
    # Each row can be tested with six membership queries. Only invert the successful one.
    for x in missing:
        for q in range(n+x+1,2*n):
            if gcd(x,q)==1 and v.isdisjoint((q-x,q,q+x,2*q-x,2*q,2*q+x)):
                return result(pow(x,-1,q),q)
    raise ArithmeticError('No witness in the proved family')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('speeds',nargs='+',type=int)
    args=p.parse_args()
    try:
        t,m=find_time(args.speeds)
    except ValueError as exc:
        p.error(str(exc))
    print('n =',len(args.speeds)+1,'  t =',t,'  minimum distance =',m,' >',Fraction(1,len(args.speeds)+1))

if __name__=='__main__':main()
