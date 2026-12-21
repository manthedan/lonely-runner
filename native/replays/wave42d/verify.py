"""Finite exact checks, independent of the analytic limiting arguments."""
from fractions import Fraction as F
from itertools import combinations
from math import ceil, comb, gcd, lcm


def check(test, data):
    if not test:
        raise ValueError(data)


def dist(x):
    return min(x % 1, -x % 1)


def floor_tests():
    for m in range(1, 27):
        for d in range(2, 17):
            for n in range(1, d // 2 + 1):
                radius = F(n, d)
                b = ceil((m+1)*radius)-1
                check(b >= ceil(F(m+1, ceil(1/radius)))-1, (m, radius))
                for j in range(d):
                    hits = sum(min(v*j % d, -v*j % d) < n for v in range(1, m+1))
                    check(hits >= b and (n != 1 or j != 1 or hits == b), (m,d,n,j))
    print("PASS strict floor, partition and equality")


def net_tests():
    for m in range(4, 12):
        for k in range(2, m//2+1):
            samples = list(combinations(range(1, m+1), k))
            S = sum(F(1,m-i) for i in range(k))
            check(S >= F(k,m)+F(k*(k-1),2*m*m), S)
            for delta in (F(1,5), F(1,3), F(1,2)):
                gamma = delta - F(1,12)
                T = ceil(m/(2*(delta-gamma)))
                b = ceil((m+1)*gamma)-1
                check(F(m,2*T) <= delta-gamma, T)
                wins = [set(v for v in range(1,m+1) if dist(F(j*v,T)) >= gamma)
                        for j in range(T)]
                count = 0
                for V in samples:
                    # Any nonempty closed feasible set starts at a hit boundary.
                    feasible = any(all(dist(v*t) >= delta for v in V)
                                   for u in V for i in range(u) for t in [(i+delta)/u])
                    if feasible:
                        check(any(W.issuperset(V) for W in wins), (V,delta))
                        count += 1
                total = sum(comb(len(W),k) for W in wins)
                check(count <= total <= T*comb(m-b,k), (m,k,delta))
                check(F(comb(m-b,k),len(samples)) <= F(m-b,m)**k, b)
    print("PASS exact continuous feasibility, net and hypergeometric counts")


def pair_tests():
    speeds = (1,2,3,5,6,10,15)
    m = len(speeds)
    for q in (F(1,6),F(1,2),F(5,6)):
        # All breakpoints on the grid, so midpoint quadrature is exact.
        N = 12*lcm(*speeds)
        rows = []
        for i,v in enumerate(speeds):
            rows.append([int(dist(F(v*(2*j+1),2*N)+F(i,12)) <= q/2)
                         for j in range(N)])
            check(sum(rows[-1]) == N*q, v)
        energy = 0
        for u,A in zip(speeds,rows):
            for v,B in zip(speeds,rows):
                h = max(u,v)//gcd(u,v)
                R = F(sum(x*y for x,y in zip(A,B)),N)-q*q
                check(abs(R) <= q/h, (u,v,q))
                energy += R*R
        columns = list(zip(*rows))
        joint = 0
        for A in set(columns):
            g = F(sum(A),m)
            for B in set(columns):
                f = F(sum(B),m)
                overlap = F(sum(x*y for x,y in zip(A,B)),m)
                D = overlap-q*(g+f)+q*q
                joint += D*D*columns.count(A)*columns.count(B)
                check(1-g-f+overlap == (1-q)**2-(1-q)*(g+f-2*q)+D, D)
        check(joint*m*m == energy*N*N, q)
        for k in (2,3):
            P = {V:F(sum(all(not A[i] for i in V) for A in columns),N)
                 for V in combinations(range(m),k)}
            check(sum(P.values()) >= len(P)*max(0,1-m*q/(m-k+1))**k, k)
            check(all(abs(P[V]-P[W]) <= q for V in P for W in P
                      if len(set(V)-set(W)) == 1), k)
    print("PASS shifted grids, two-time overlap energy, Jensen and exchanges")


def lattice_tests():
    for p in (7,13,23,31):
        for n in range(1,p//2+1):
            for a in range(1,p):
                box = sum((y-a*x)%p == 0 for x in range(-n,n+1) if x
                          for y in range(-n,n+1))
                for r in range(1,p):
                    values = [int(min(r*v%p,-r*v%p)<=n and min(a*r*v%p,-a*r*v%p)<=n)
                              for v in range(1,p)]
                    check(sum(values)==box and sum(values[:p//2])*2==box, (p,n,a,r))
    check(F(2,4)*16**2 == 128 and 32*12 == 384, "constants")
    print("PASS modular lattice box counts, half-interval symmetry and constants")


floor_tests()
net_tests()
pair_tests()
lattice_tests()
