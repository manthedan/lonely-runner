"""Exact pure-deletion measure and enclosure with arbitrary insertions and dilation.

Use 'python3 measure.py n q1 q2 ...' for deletion from 1 through n-1.
Use --dilation and --insert to price any set of extra speeds by the same mechanism.
"""
import argparse
from fractions import Fraction as F
from math import gcd, lcm
from kernel import check


def cut_law(g, q, eligible):
    """Return (threshold, probability) on uniform lifts without iterating over g."""
    surv = {1: 1}
    rest = F(1)
    values = {}
    for w in sorted(set(eligible)):
        if w % q:
            continue
        m = g // gcd(g, w//q)
        if gcd(m,q) > 1:
            continue
        loss = F(0)
        for a,c in tuple(surv.items()):
            h = lcm(m,a)
            loss += F(c,h)
            surv[h] = surv.get(h,0)-c
        surv = {a:c for a,c in surv.items() if c}
        check(0 <= loss <= rest)
        if loss:
            values[F(g*q,w)] = loss
            rest -= loss
        if not rest:
            break
    if rest:
        values[F(0)] = rest
    return values


def enclosure(n, holes, g=1, extras=()):
    """Enclose p, with exact equality for pure deletion."""
    D, W = set(holes), set(extras)
    check(type(n) is int and n>=3 and type(g) is int and g>=1)
    check(all(type(q) is int and 1<=q<n for q in D))
    check(all(type(w) is int and w>0 and (w%g or w>=g*n) for w in W))
    extra = sum((F(n*(q+r-n),q*r) for q in D for r in D
                 if q+r>n and gcd(q,r)==1),F(0))
    main = lower = F(0)
    for q in sorted(D):
        d = n-q
        first = next((j for j in range(2*q,n,q) if j not in D),None)
        L = cut_law(g,q,W | ({g*first} if first else set()))
        value = F(0)
        for a in range(d,n):
            if gcd(a,q)==1:
                value += sum(w*max(F(d,a)-z,0) for z,w in L.items())
        value *= F(2*n,q)
        main += value
        lower += max(value-12*len(W),0)
    if not W:
        lower = main+extra
    result = lower*F(1,n*n), min(F(1), (main+extra)*F(1,n*n))
    check(result[0]<=result[1])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n",type=int)
    parser.add_argument("holes",nargs="*",type=int)
    parser.add_argument("--dilation",type=int,default=1)
    parser.add_argument("--insert",nargs="+",type=int,default=[])
    x = parser.parse_args()
    try:
        a,b = enclosure(x.n,x.holes,x.dilation,x.insert)
    except ValueError:
        parser.error("Use n >= 3, positive dilation, hole indices in [1,n), and positive inserted speeds outside the original grid.")
    print(a if a==b else f'[{a}, {b}]')


if __name__=='__main__':
    main()
