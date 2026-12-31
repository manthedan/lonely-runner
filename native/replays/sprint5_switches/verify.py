"""Compare the endpoint sweep to exact intervals and Boolean inversion."""
from fractions import Fraction as F
from math import gcd
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N
from law import check, cells, evaluate, coefficient, cap


def test(n, tab, maximum):
    P = cells(n, tab)
    keys = sorted(tab)
    check(all(1<=len(A)<=2 and len(A)+len(B)<=maximum for A,B in P))
    masses = []
    for i in range(1<<len(keys)):
        R = {j for h,j in enumerate(keys) if (i>>h)&1}
        V = (set(range(1,n))-R) | {j*tab[j] for j in R}
        p = exact_p_N(V,n)
        check(p == evaluate(P,R),n,tab,R,p)
        masses.append(p)
    for h in range(len(keys)):
        for i in range(1<<len(keys)):
            if (i>>h)&1:
                masses[i] -= masses[i^(1<<h)]
    for i,w in enumerate(masses):
        R = {j for h,j in enumerate(keys) if (i>>h)&1}
        check(coefficient(P,R)==w,n,tab,R,w)
        check(not w or len(R)<=maximum)
    return len(masses),masses[-1]


def main():
    total = 0
    for n in range(3,13):
        for k in range(2,9):
            tab = {j:k for j in range(n//2+1,n)}
            total += test(n,tab,cap(k))[0]
        choices = [range(2, (9*n)//(4*j)+1) for j in range(n//2+1,n)]
        for m in product(*choices):
            total += test(n,dict(zip(range(n//2+1,n),m)),5)[0]
    print('native measures and inverted coefficients',total)
    examples = [(2,8,[5,7,6]),(3,12,[7,10,8,9]),(4,13,[7,9,8,12]),
                (5,10,[7,8,6,9]),(6,21,[11,13,12,16,20]),
                (7,16,[10,11,9,12,15]),(8,29,[15,17,16,20,24,28]),
                (9,22,[13,14,12,15,18,21]),(10,37,[19,21,20,24,28,32,36]),
                (11,28,[16,17,15,18,21,24,27])]
    for k,n,S in examples:
        check(len(S)==cap(k))
        w = test(n,{j:k for j in S},cap(k))[1]
        check((-1)**(cap(k)-2)*w > 0)
        print('k n degree top coefficient',k,n,len(S),w)
    tab = {23:2,29:2,25:3,27:3,26:2}
    w = test(40,tab,5)[1]
    check(w == -F(1,3375))
    print('mixed 40 degree 5 coefficient', w)
    trials = 0
    for k in range(2,90):
        for n in range(2*k*k+50, 2*k*k+90):
            if k==3:
                q = n-4 if (n-4)%3 else n-5
                r = q+3
                T = q+r
                R = [q+1,q+2]
            else:
                T = k*((n+5+k)//k)
                q = (T-1)//2 if T%2 else T//2-1-int(T%4==2)
                r = T-q
                R = [a*(T//k) for a in range(1,k) if n<2*a*(T//k)<2*n]
            check(n//2<q<r<n and gcd(q,r)==1 and T<2*n)
            b = pow(q,-1,T)
            check(len(R)==cap(k)-2 and not ({q,r}&set(R)))
            for j in R+[q,r]:
                d = j*k*b%T
                if j in R:
                    check(n*min(d,T-d)<T)
                else:
                    check(n*min(d,T-d)>T)
            trials += 1
    for n in range(200,2200):
        q = next(a for a in range(56*n//100+1,64*n//100) if gcd(a,6)==1)
        T = 2*q+6
        check(q+6<n and T<2*n)
        b = pow(q,-1,T)
        z = [2*q,2*(q+6),3*(q+2),3*(q+4),T]
        check(len(set(z))==5 and 4*max(z)<=9*n)
        for i,v in enumerate(z):
            d = v*b%T
            check((n*min(d,T-d)<T) if i>=2 else (n*min(d,T-d)>T))
        trials += 1
    print('sharpness constructions',trials)
    print('PASS')


if __name__ == '__main__':
    main()
