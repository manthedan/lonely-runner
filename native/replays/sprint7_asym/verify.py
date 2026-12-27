"""Direct exact controls, run with python3 -OB from the pinned checkout."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import (CANONICAL_SETS, euler_phi, exact_K, exact_L, exact_p_N,
                    verify_f_kill_mass, verify_239_240_exact, verify_g2_barrier_exact)


def check(truth, *context):
    if not truth:
        raise ValueError(context)


def oracle_checks():
    check(verify_f_kill_mass() and verify_239_240_exact() and verify_g2_barrier_exact(), 'barriers')
    check(exact_L([1, 3, 4, 7])[0] == F(1, 5), '1347')
    for g in (1, 2):
        V = [g * j for j in range(1, 23)]
        check(exact_p_N(V, 22) == 0 and strict_misses(V, 22) == 0, g)
    for V, n in CANONICAL_SETS.values():
        # For q<=3n, n*z<q is equivalent to (n+1/4)*z<=q at integer z>=0.
        check(strict_misses(V, n) == exact_K(V, F(4*n+1, 4), 3*n), V)
    print('Oracle: canonical sets', len(CANONICAL_SETS), 'two grids, F_KILL, 239/240, G2, 1347')


def options(b, c, Y, X2, sign):
    """X2 = 2X. Return reflected triples (i,2z,side) for absolute limit <4."""
    check(gcd(b, c) == 1, b, c)
    out = []
    for k in range(Y):
        # |2jY|<8+k|X2|. Equality |z|=4 fails for every fixed C<4.
        M = (7+k*abs(X2)) // (2*Y)
        for j in range(-M, M+1):
            if k == 0 and j <= 0:
                continue
            z = k*X2 + 2*j*Y
            if abs(z) >= 8:
                continue
            i = k*c + j*b
            side = sign if k else -1
            if i < 0:
                i, z, side = -i, -z, -side
            out.append((i, z, side))
    return out


def six_tests():
    # Each endpoint is represented in quarters, each test point in halves.
    rows = [(3,-2,2,0,-1), (4,-3,3,-4,1), (-2,-3,3,4,-1),
            (-1,-2,3,4,-1), (1,-2,3,-2,1), (3,-2,3,-1,1)]
    tokens = [options(*r) for r in rows]
    check(tokens == [
        [(3,4,-1),(5,4,1),(2,0,1),(1,4,-1)],
        [(4,6,-1),(3,4,-1),(1,2,1),(2,2,-1),(2,4,1)],
        [(2,-6,1),(1,2,1),(3,-4,1),(2,4,1),(4,-2,1)],
        [(1,-6,1),(1,2,1),(2,-4,1),(2,4,1),(3,-2,1)],
        [(1,6,-1),(2,2,-1),(1,-4,-1),(4,4,-1),(3,-2,-1)],
        [(3,6,-1),(5,7,-1),(2,1,-1),(1,5,1),(4,2,-1),(1,-4,-1)]
    ], tokens)
    # Rounding into the middle of each open half-integer bin commutes with
    # translation by 2, is nondecreasing, and fixes every half-integer.
    # R5 only occurs in lower endpoints, so replacing it by its largest
    # representative relaxes all membership tests and preserves cut order.
    counts = [0]*7
    for a in range(8,16):
        for b in range(a-8,16):
            for c in range(max(-7,b-8),16):
                for d in range(max(-7,c-8),16):
                    R = (4,a,b,c,d,15)
                    alternatives = [b<=0 or d<0, c<=-4 or b<=0, b>=12 or c>=8 or d>=4,
                                    a>=12 or b>=8 or c>=4, a>8 or c<=0 or c>4,
                                    d<=-6 or c<=4 or a>8]
                    alive = True
                    counts[0] += 1
                    for nr, group in enumerate(tokens):
                        ok = any(-R[i] + int(side<0) <= 2*z <= 8-R[i-1]-int(side>0)
                                 for i,z,side in group)
                        check(not ok or alternatives[nr], nr, R)
                        alive = alive and alternatives[nr]
                        counts[nr+1] += int(alive)
    check(counts[-2] and not counts[-1], counts)
    print('Six rows: surviving cut comparisons after 0..6 rows', *counts)


def labels(n):
    return {j for j in range(1, 3*n+1) if j % 6 == 5 or (j <= n and (j % 2 or j % 6 == 0))}


def strict_misses(V, n):
    # Count inverse classes directly at the original order, without reducing
    # the dilation. Thresholds are strict even for q=n,2n,3n.
    total = 0
    for q in range(1, 3*n+1):
        occupied = {s*v % q for v in V for s in (-1,1)}
        if 0 in occupied:
            continue
        total += sum(1 for h in range(1, q) if gcd(h, q)==1 and
                     (q <= n or h not in occupied) and
                     (q <= 2*n or 2*h % q not in occupied))
    return total


def construction():
    J = {0:(-1,1), 1:(-3,1), 3:(-1,1), 5:(-1,3)}
    cells = [(2*i-J[i%6][1], 2*i-J[i%6][0]) for i in range(7) if i%6 in J]
    check(cells == [(-1,1),(1,5),(5,7),(7,11),(11,13)], cells)
    check(all(J[-i%6] == (-v,-u) for i,(u,v) in J.items()), J)
    check(2-J[5][1] < J[0][1], 'reverse overlap')
    for n in range(2, 73):
        U = labels(n)
        check(U == {j for j in range(1,3*n+1) if j%6 in J and J[j%6][0]*n<=j<=J[j%6][1]*n}, n)
        if n%6 == 5:
            check(len(U)==n-1, n)
        V = [16*x for x in U]
        check(strict_misses(V,n)==0, 'dilation', n)
        if n <= 20:
            check(exact_K(V,F(4*n+1,4),3*n)==0, 'direct', n)
    print('Ordered cells', cells, 'reverse overlap, strict full tests n=2..72 incl. endpoints')
    n = 47
    counts = [(g,strict_misses([g*x for x in labels(n)],n)) for g in (1,2,4,8,16,32,48)]
    check(all((m==0)==(g%16==0) for g,m in counts), counts)
    print('Negative and dilation controls at n=47 (scale, strict misses)', counts)


def unit_threshold():
    J = {0:(-1,1), 1:(-3,1), 3:(-1,1), 5:(-1,3)}
    units = [b for b in range(96) if gcd(b,96)==1]
    blocked = []
    for b in units:
        cells = []
        mult = []
        for i in range(97):
            j = (i*b)%96
            if j%16 or j//16 not in J:
                continue
            A,B = J[j//16]
            if i>0 and 16*A < 2*i <= 16*B:
                mult.append(i)
            cells.append((2*i-16*B,2*i-16*A))
        tiles = all(x[1]==y[0] for x,y in zip(cells,cells[1:]))
        check(tiles==(b%6==1) and mult==([16] if b%6==5 else []), b,cells,mult)
        if mult:
            blocked.append(b)
    check(len(units)==2*len(blocked), 'threshold')
    print('Blocked units', len(blocked), 'of', len(units), 'all remaining units tile')
    # Original-order strict misses were counted above. Check weak misses on
    # Step 13 subbands directly at the original dilation, including odd factors.
    n = 5003
    U = labels(n)
    tested = 0
    for s in (1,3,5,9):
        for D in (1,2,4,8):
            G = D*s
            m = 2 if D==2 else 3
            q = max(q for q in range(m*n-80*D,m*n)
                    if q%D==0 and (q//D)%(6*s)==(4 if D==1 else 2))
            check(10*q>(10*m-1)*n, q, n, m)
            if D==1:
                h = next(h for h in range(5*n//4+1,3*n//2)
                         if h%6==1 and gcd(h,q)==1)
                a = pow(G*h,-1,q)
            else:
                a = 1
            check(gcd(a,q)==1 and gcd(q,G)==D and
                  all(n*min(v*G*a%q,-v*G*a%q)>q for v in U), G,q,a)
            tested += 1
    check(tested==16, tested)
    print('Weak misses in short bands at insufficient dilations', tested)


def primitive():
    for p in (241, 337, 743, 1009, 2003):
        k = p*p
        check(euler_phi(k)==k-p and k%6==1, p)
        t = 30030*(1+k//60060)
        n = t+5
        check(3*n < 2*k < 4*n and n%6==5 and 9*n<16*t, n, k)
        # Free since k is coprime to the multiplier and k is not selected.
        check(gcd(k,16)==1 and k>n and k%6!=5 and k>1, k)
        check(all(gcd(s,t)>1 for s in range(6,16)), t)
    t = 30030
    n = t+5
    U = labels(n)
    V = {1} | {16*x for x in U if x != t}
    check(len(V)==n-1 and 1 in V and max(V)<48*n, n)
    k = 241**2
    check(all(v%k for v in V), k)
    # Check every possible odd Q with h=t, exhausting the sole deletion case.
    tested = 0
    for Q in range(2*t+1,3*n+1,2):
        if gcd(Q,t)>1:
            continue
        m = 1 if Q<2*n else 2
        check(m*n<Q and 16*(Q-m*t) in V, Q, m)
        tested += 1
    print('Primitive n', n, 'size', len(V), 'free k', k, 'all odd coprime Q>2t tested', tested)


def positive_measure():
    # Compare the coefficients of epsilon in the extremal endpoint bounds.
    check(F(3,4)==3*F(1,4) and 2*F(3,4)>3*F(1,4) and F(3,4)>2*F(1,4), 'bounds')
    check([3*j%6 for j in (1,2,3)] == [3,0,3], 'small classes')
    check([(1-3*j)%6 for j in (1,2,3)] == [4,1,4], 'reflected classes')
    check(F(8,7)>F(11,10) and F(2,100)<F(1,16) and F(3,100)<F(1,10), 'margins')
    tested = 0
    for n, D in [(199,2),(599,8),(1901,32)]:
        # epsilon=1/D, cross-multiplied bounds
        U = labels(n)
        before = tested
        for q in range(3*n,4*n):
            if q%6!=1 or not 3*n<4*D*(q-3*n)<4*n:
                continue
            for h in range(n,2*n):
                if h%6!=3 or not n<8*D*(h-n)<2*n or gcd(h,q)>1:
                    continue
                a = pow(16*h,-1,q)
                check(min(min(a*16*v%q,-a*16*v%q) for v in U)>=4, q,h)
                tested += 1
        check(tested>before, 'rectangle', n,D)
    print('Immediately above 3: direct rational samples for epsilon=1/2,1/8,1/32', tested)


if __name__ == '__main__':
    oracle_checks()
    six_tests()
    construction()
    unit_threshold()
    primitive()
    positive_measure()
    print('PASS sprint7_asym exact controls')
