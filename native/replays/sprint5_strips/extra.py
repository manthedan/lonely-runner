"""Exact two-hit expansion, grouped upper bounds, and mixed-count controls."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N
from kernel import bounds, check, data, price, unpaired


def correction(n,D):
    return sum((F(n*(q+f-n),q*f) for q in D for f in D
                if f+q>n and gcd(f,q)==1),F(0))


def group(n,D,E):
    used = set()
    for q in D:
        if q%2 == 0:
            check(E[q] <= n)
        if q%2==1 and 2*q in D:
            G = {q,2*q}
            if 4*q in D:
                G.add(4*q)
            check(used.isdisjoint(G))
            used |= G
            if 4*q in D:
                check(sum(E[j] for j in G) <= 4*n)
            elif 4*q < n:
                check(2*sum(E[j] for j in G) <= 5*n)
            else:
                # 6 log(4/3)+1 < 2.73 by the five-term alternating sum.
                check(100*sum(E[j] for j in G) <= 273*n+800)
        if 2*q < n and 2*q not in D:
            check(E[q] <= n)


def main():
    cases = 0
    for n in range(3,12):
        for mask in range(1<<(n-1)):
            V = {q for q in range(1,n) if mask&(1<<(q-1))}
            D,_ = data(n,1,V)
            E = price(n,1,V)
            group(n,D,E)
            m = sum(E.values())+correction(n,D)
            check(m == n*n*(exact_p_N(V,n) if V else 1))
            check(bounds(n,1,iter(V)) == bounds(n,1,V))
            cases += 1
    print('pure deletions and group bounds', cases)
    mixes = 0
    for n in range(5,40):
        for r in range(1,min((n-1)//4,6)+1):
            for u in range(1,r+1):
                V = set(range(1,n-r))|set(range(n,n+u))|{2*q for q in range(n-r,n-u)}
                D,W = data(n,1,V)
                check(len(V)==n-1 and len(W)==len(D)==r and max(V)<2*n)
                check(unpaired(n,1,V)==list(range(n-u,n)))
                E = price(n,1,V)
                check(all(3*E[q]<=4*(n-q) for q in D if q<n-u))
                check(n*n*exact_p_N(V,n)<=sum(E.values())+correction(n,D))
                mixes += 1
    print('paired and unpaired mixtures',mixes)
    for n in range(100,400):
        D = list(range(n//2+1,n//2+5))
        W = range((5*n+3)//4,(5*n+3)//4+4)
        V = set(range(1,n))-set(D)
        check(price(n,1,V)==price(n,1,V|set(W)))
    print('neutral insertions',300)


def compressed():
    from measure import enclosure,cut_law
    tests = 0
    for n in range(3,11):
        for mask in range(1<<(n-1)):
            D = {j for j in range(1,n) if mask & (1<<(j-1))}
            V = set(range(1,n))-D
            m = exact_p_N(V,n) if V else F(1)
            check(enclosure(n,D,10**45+15)==(m,m))
            tests += 1
    print('dilation-independent pure prices',tests)
    trials = 0
    for n in range(3,10):
        for g in (2,3,4,6,10,15):
            for b in range(1,13):
                D = {j for j in range(1,n) if (b+j)%4<=2}
                W = {w for w in (1,b,2*b,3*b,g*n+b) if w%g or w>=g*n}
                V = {g*j for j in range(1,n) if j not in D}|W
                E = price(n,g,V)
                lo,hi = enclosure(n,D,g,W)
                check(lo<=exact_p_N(V,n)<=hi)
                check(lo*n*n==sum(max(e-12*len(W),0) for e in E.values()))
                check(hi*n*n==min(n*n,sum(E.values())+correction(n,D)))
                trials += 1
    g = 2**200 * 3**100 * 5**50
    q = 7
    check(cut_law(g,q,[g*q//j for j in (2,3,5)]) ==
          {F(5):F(1,5),F(3):F(4,15),F(2):F(4,15),F(0):F(4,15)})
    print('mixed enclosures',trials,'large lift law passed')


if __name__ == '__main__':
    main()
    compressed()
    print('PASS')
