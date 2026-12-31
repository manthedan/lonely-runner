"""Exact finite controls. The asymptotic assertions are proved in blueprint.md."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import gcd, lcm, prod
from pathlib import Path
import sys

# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import exact_p_N, dist_to_int, euler_phi


def check(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def base(n, m):
    return [v for v in range(1, n - m) if v != 2] + [n - 1]


def race(n, rows, modulus=None):
    q = lcm(*(b for _, b in rows))
    if modulus is None:
        modulus = q
    check(modulus % q == 0 and all(b > 1 and a > 0 and gcd(a, b) == 1 for a, b in rows))
    V = [modulus * v for v in base(n, len(rows))] + [modulus // b * a for a, b in rows]
    check(len(set(V)) == len(V) == n - 1 and gcd(*V) == modulus // q)
    return V


def center(n):
    return F(1, 2*n) - F(int(n % 2 == 0), n * (n-1))


def clear(V, n, x):
    return all(n * dist_to_int(x*v) > 1 for v in V)


def cells(n, m):
    # Enumerate actual Farey neighbors by the forward recurrence, no inverses.
    L = n - m - 1
    a, u, c, v = 0, 1, 1, L
    while True:
        s = u + v
        check(c*u - a*v == 1 and s > L)
        if s < n:
            x, y = F(n*a+1, n*u), F(n*c-1, n*v)
            check(y-x == F(n-s, n*u*v))
            yield s, a+c, u, v, x, y
        if (c, v) == (1, 1):
            return
        j = (L + u) // v
        a, u, c, v = c, v, j*c-a, j*v-u


def split(x, y, n, rows):
    # Cut at every contact endpoint. Changes on the endpoints have zero length.
    cuts = {x, y}
    for a, b in rows:
        for j in range((a*x-F(b, n)) // 1, (a*y+F(b, n)) // 1 + 1):
            for t in (F(j*n-b, n*a), F(j*n+b, n*a)):
                if x < t < y:
                    cuts.add(t)
    cuts = sorted(cuts)
    for t, z in zip(cuts, cuts[1:]):
        yield z-t, (t+z)*F(1, 2)


def prefix_length(n, m):
    C = center(n)
    T = F(0)
    trim = F(0)
    w = {2:C, **{n-D:F(0) for D in range(2, m+1)}}
    for s, h, u, v, x, y in cells(n, m):
        surviving = sum(length for length, z in split(x,y,n,[(n-1,1)])
                        if dist_to_int((n-1)*z)*n > 1)
        T += surviving
        if s == n-1:
            check(surviving == 0)
        elif min(u, v) >= m:
            check(surviving == y-x, n, m, u, v)
            w[s] += y-x
        else:
            trim += y-x
    check(0 <= C+T-sum(w.values()) <= trim <= F(6*m*m,n*n))
    return C+T, w


def actual_parts(n, rows):
    # Direct lifts at each cut interval, even with repeated noncoprime moduli.
    m = len(rows)
    q = lcm(*(b for _, b in rows))
    C = U = F(0)
    def lifted(x):
        return F(sum(all(n*dist_to_int(F(a,b)*(k+x)) > 1 for a,b in rows)
                     for k in range(q)),q)
    for sign in (-1, 1):
        lo, hi = sorted((F(1,2)+F(sign,4*n), F(1,2)+sign*(F(1,4*n)+center(n)*F(1,2))))
        for length, z in split(lo,hi,n,rows):
            check(clear(base(n,m),n,z) and n*dist_to_int(2*z) <= 1)
            C += length*lifted(z)
    for s,h,u,v,x,y in cells(n,m):
        for length, z in split(x,y,n,rows+[(n-1,1)]):
            if dist_to_int((n-1)*z)*n > 1:
                U += length*lifted(z)
    return C,U


def prime_product(P):
    return prod((F(p-1,p) for p in P), start=F(1))


def primes(n):
    return [j for j in range(2,n+1) if all(j%k for k in range(2,j))]


def central_I(n, rows):
    bset = [(a,b) for a,b in rows if 8*b<n and 2*a<n and a%2==0]
    cuts = sorted({F(1,4),F(1,2)} | {F(b,a) for a,b in bset if 2*b<a<4*b})
    q = lcm(*(b for a,b in bset))
    I = F(0)
    for x,y in zip(cuts,cuts[1:]):
        B = [b for a,b in bset if a*(x+y)<=2*b]
        I += 4*(y-x)*F(sum(all(k%b for b in B) for k in range(q)),q)
    return I


def optimize(w, m, P):
    candidates = []
    A = {}
    for s, mass in w.items():
        A[s] = [F(1)]
        for p in P:
            if s%p:
                candidates.append((mass*A[s][-1]*F(1,p),s,p))
                A[s].append(A[s][-1]*F(p-1,p))
            if len(A[s])>m:
                break
        A[s].extend([A[s][-1]]*(m+1-len(A[s])))
    candidates.sort(reverse=True)
    value = sum(w.values()) - sum(v for v,_,_ in candidates[:m])
    exhaustive = min(sum(mass*A[s][assignment.count(s)] for s,mass in w.items())
                     for assignment in combinations_with_replacement(w,m))
    check(value == exhaustive)
    return value, [(s,p) for _,s,p in candidates[:m]]


def review():
    cases = allocations = 0
    for n in range(8,43):
        for m in range(1,min(5,n//8)+1):
            total,w = prefix_length(n,m)
            check(total == exact_p_N(base(n,m),n))
            if m==1:
                check(total==center(n))
            for P in ((2,), (3,5), primes(43), primes(43)[1:]):
                optimize(w,m,P)
                allocations += 1
            cases += 1
    print("Prefix lengths vs oracle and greedy vs all allocations", cases, allocations)
    for n,m,want in ((16,2,False),(17,1,False),(17,2,True)):
        for sign in (-1,1):
            W = base(n,m)
            check(not clear(W,n,F(1,2)+F(sign,4*n)))
            check(clear(W,n,F(1,2)+F(sign,2*n)) == want)
            if n==16:
                check(not clear(W,n,F(1,2)+sign*F(n-2,2*n*(n-1))))
    print("Endpoint z=1/2 on both signs at (16,2),(17,1),(17,2): excluded, excluded, included")
    for n,rows in [(24,[(2,3)]),(33,[(2,3),(8,3)]),(27,[(1,2),(4,3),(7,6)]),
                   (25,[(2,3),(23,3)]),(25,[(4,3),(23,3)]),(21,[(19*18,5),(1,5),(3,5)]),
                   (18,[(1,2),(5,2)]),(31,[(10,3),(12,5)]),(28,[(1,4),(13,4)])]:
        V = race(n, rows)
        C,U = actual_parts(n,rows)
        I = central_I(n,rows)
        check(exact_p_N(V,n)==C+U and abs(C-center(n)*I) <= F(9*len(rows)+2,n*n))
        if n == 24:
            check(I == 1 and C == center(n)*F(2,3) and U == 0)
        if n == 21:
            check(rows[0][0]%(n-2)==rows[0][0]%(n-3)==0)
        print("Actual N, rows, I, center, upper", n, rows, I, C, U)
    for n in (16,25):
        _,w = prefix_length(n,2)
        cost, rows = optimize(w,2,primes(17)[1:])
        greedy = exact_p_N(race(n,rows),n)
        alt = exact_p_N(race(n,[(4,3),(17 if n==16 else 23,3)]),n)
        check(alt<greedy and (alt<cost<greedy if n==16 else greedy<cost))
        print("Odd-Q ideal, greedy actual, competitor actual", n, cost, greedy, alt)


def sharpness():
    n,m = 128,8
    P = [3,5,7,11,13,17,19,23]
    rows = [(2,p) for p in P]
    race(n,rows)
    W,_ = prefix_length(n,m)
    check(max(P)*2<n and W == exact_p_N(base(n,m),n))
    I = prime_product(p for p in P if 8*p<n)
    actual = center(n)*prime_product(P)
    for _,_,_,_,x,y in cells(n,m):
        for length,z in split(x,y,n,rows+[(n-1,1)]):
            if n*dist_to_int((n-1)*z)>1:
                # Each grid has at most one forbidden residue, independent by CRT.
                actual += length*prime_product(p for p in P if n*dist_to_int(2*z)<=p)
    check(F(actual,W)-I > F(33,100))
    print("Positive error Q,N,m,I, floor(1000*(ratio-I))",prod(P),n,m,I,1000*(F(actual,W)-I)//1)
    n,m = 64,7
    rows = [(s,2) for s in range(n-m,n-1) if s%2] + [(j,2) for j in (1,3,5,7)]
    I = central_I(n,rows)
    ratio = F(exact_p_N(race(n,rows),n),exact_p_N(base(n,m),n))
    check(I==1 and I-ratio>F(47,100))
    print("Negative error Q,N,m,I, floor(1000*(I-ratio))",2,n,m,I,1000*(I-ratio)//1)
    n,m = 21,3
    # A single numerator is a multiple of both surviving orders. Neither
    # zero residual may be ignored in an exact finite cell calculation.
    losses = {18:F(0),19:F(0)}
    for s,h,u,v,x,y in cells(n,m):
        if s not in losses or min(u,v)<m:
            continue
        z = F(h,s)
        k = next(r for r in range(5) if (s*r+h)%5==0)
        check(clear(base(n,m),n,z) and not clear([342],n,F(k+z,5)))
        delta = F(5,n*342)
        losses[s] += (min(y,z+delta)-max(x,z-delta))*F(1,5)
    check(0<min(losses.values())<=max(losses.values())<=F(3*m,n*n))
    print("Per-order zero-residual lengths before overlaps, N=21, row 342/5",losses[18],losses[19])


def fixed_q():
    cases = 0
    for Q in list(range(2,51))+[63,75,105]:
        ds = [b for b in range(2,Q+1) if Q%b==0]
        P = [p for p in primes(Q) if Q%p==0]
        odd = [p for p in P if p>2]
        powers = sorted(max(b for b in ds if all(b%q for q in P if q!=p)) for p in P)
        for m in (1,2,3):
            ordinary = prime_product(odd[:m])
            primitive = prime_product(odd[:m-1])
            if Q%2 and m<=len(powers):
                primitive = min(primitive, prime_product(powers[:m-1]+[prod(powers[m-1:])]))
            outcomes = []
            for B in combinations_with_replacement(ds,m):
                prob = F(sum(all(x%b for b in B if b%2) for x in range(Q)), Q)
                outcomes.append((prob,lcm(*B)))
            check(min(outcomes)[0]==ordinary and min(p for p,q in outcomes if q==Q)==primitive,Q,m)
            if m==2 and Q in (45,75,105):
                print("Fixed Q, m=2, ordinary and primitive central optima",Q,ordinary,primitive)
            cases+=1
    print("Exhaustive denominator tests, including powers and repeats", cases)
    for n in (26,27):
        V = race(n,[(1,2)])
        check(exact_p_N(V,n)==center(n))
    print("Q=2, m=1: inert row a=1 on the entire center at N=26,27")


def gap_bound():
    P = primes(180)[1:]
    for m in range(1,36):
        q = P[m]
        for r in range(m+1):
            lhs = F(q-1,q)**r*(1+sum(F(1,p) for p in P[m-r:m]))
            check(lhs >= 1+F(r,6*q*q))
    print("Rational central gap bound through m=35")
    count = 0
    for B in combinations_with_replacement([3,5,7,9,11,15,21,25,35,45],3):
        r = len({3,5,7} - set(B))
        for mask in range(8):
            active = {b for j,b in enumerate(B) if mask & (1<<j)}
            miss = {3,5,7} - active
            P = sum(F((-1)**i,lcm(*t)) for i in range(len(active)+1)
                    for t in combinations(sorted(active),i))
            ratio = F(P,prime_product((3,5,7)))
            bound = F(10,11)**r * (1+sum(F(1,p) for p in sorted(miss)))
            check(ratio>=bound>=1+F(r,6*121)+F(len(miss)-r,14),B,active)
            count+=1
    print("Three-row gap controls including partial activation and composite tests",count)


def order_two(n, a, c):
    # For m=2 and the finite central candidates all contacts are whole-cell.
    s = n-2
    val = F(0)
    for u in range(1,(s+1)//2):
        if gcd(s,u)!=1:
            continue
        h = pow(u,-1,s)
        mass = F(8,n*(n-3)*(n-1)) if u==1 else F(4,n*u*(s-u))
        hit = [p for b,p in ((a,3),(c,5)) if min(b*h%s, -b*h%s)<p]
        val += mass*(1-prime_product(hit))
    return val


def parity():
    checked = 0
    for n in range(26,242):
        s = n-2
        k = s//2
        if s%2:
            want = (4,6 if s%3 else 8)
        else:
            want = (4 if k%2 else 2, 6 if k%3 else 2 if k%2 else 8 if k%4 else 4)
        obs = sorted(((order_two(n,a,c),(a,c)) for a,c in product((2,4),(2,4,6,8))), reverse=True)
        check(obs[0][1]==want and obs[0][0]>obs[1][0],n,want,obs[:2])
        if n%2:
            check(order_two(n,4,2)-order_two(n,2,2)==F(1,3*n*(n-6))-F(32,15*n*(n-3)*(n-1)))
        checked+=1
    print("Unique predicted winners within eight central candidates at N=26..241",checked)
    for n in (26,27):
        initial,_ = prefix_length(n,2)
        for a,c in product((2,4),(2,4,6,8)):
            rows = [(a,3),(c,5)]
            candidate = initial-center(n)*F(7,15)-order_two(n,a,c)
            check(candidate == exact_p_N(race(n,rows),n))
    n=101
    initial,w = prefix_length(n,2)
    ideal, chosen = optimize(w,2,primes(19))
    check(ideal==optimize(w,2,primes(19)[1:])[0] and set(chosen)=={(2,3),(2,5)})
    x,y = [exact_p_N(race(n,[(a,3),(2,5)]),n) for a in (2,4)]
    check(x-y==F(383,11753875) and y<x<ideal)
    check(ideal-x>=F(14,15*n*(n-4))-F(8,n*(n-3)*(n-1)))
    print("Full oracle, N=26,27 all eight candidates. N=101 ideal > greedy > alternate, difference",x-y)


def affine_contacts():
    # Independent check of step 17. Compare the bounded residual list with
    # clipping at all exact contact endpoints of all cells. No large lift loop.
    cases = small_wings = 0
    other_contacts = []
    for n in (149,152,157):
        for rows in ([(2,3),(6,5),(8,7)],[(4,3),(6,5),(2,7),(10,11)],
                     [(2,3),(4,5),(12,7),(20,11)]):
            m = len(rows)
            race(n,rows)
            check(n>m*max(a+p for a,p in rows))
            candidates = {}
            for D in range(2,m+1):
                s = n-D
                for a,p in rows:
                    for f in range(1-p,p):
                        if not f:
                            continue
                        for j in range(-p,p+1):
                            if (a+j*s)%f:
                                continue
                            u = (a+j*s)//f
                            if min(u,s-u) >= m+1-D and gcd(u,s)==1:
                                candidates.setdefault((s,u),set()).add(p)
            direct = predicted = F(0)
            for s,h,u,v,x,y in cells(n,m):
                if s==n-1:
                    continue
                hits = candidates.pop((s,u),set())
                D = n-s
                d = D-1
                a0 = (h*u-1)//s
                if u<=max(a for a,_ in rows):
                    bounded_hits = {p for a,p in rows if a%u==0 and a//u<p}
                    check(hits>=bounded_hits)
                    if hits!=bounded_hits:
                        check(s<=max((p-1)*u+a for a,p in rows))
                        other_contacts.append((n,s,u,tuple(sorted(hits-bounded_hits))))
                    if d%u==0:
                        check((n*(n-1)*x-n*(h+d*a0//u)) == -F(1,u))
                        check((n*(n-1)*y-n*(h+d*a0//u)) == F(d,u)+(1+F(d,u))*F(D,v))
                        small_wings+=1
                surviving = sum(length for length,z in split(x,y,n,[(n-1,1)])
                                if n*dist_to_int((n-1)*z)>1)
                predicted += surviving*(1-prime_product(hits))
                for length,z in split(x,y,n,rows+[(n-1,1)]):
                    if n*dist_to_int((n-1)*z)>1:
                        observed = {p for a,p in rows if n*dist_to_int(a*z)<=p}
                        check(observed==hits)
                        direct += length*(1-prime_product(observed))
            check(not candidates and direct==predicted and direct>0)
            cases+=1
    check((152,150,17,(11,)) in other_contacts)
    print("Extra contacts beyond fixed-u limit at finite N (N,s,u,primes)",other_contacts)
    print("Affine residual vs full cell clipping N=149,152,157, examples and clipped small wings",
          cases,small_wings)


def support():
    for P in ((2,3,5,7),(3,5,7,11)):
        beta = [prime_product(P[:i])*F(1,p) for i,p in enumerate(P)]
        high = low = F(0)
        for p,B in zip(P[:3],beta):
            high += F(p-1,p)*max(0,1-F(beta[2],B))
            h = (p+1)//2
            K = F(2) if p==2 else F(1,1-F(h+1,4*h*h))
            z = F(beta[3],B)*K
            contribution = max(F(0),1-z)
            if P[0]==3:
                contribution = (contribution+max(F(0),1-2*z))*F(1,2)
            low += F(p-1,p)*contribution
        check(high<1<low)
        print("Bounds on expected counts above third, fourth ceilings",P,high,low)
        n,m = 65536,512
        pool = []
        for D in range(2,m+1):
            s = n-D
            w = F(D*euler_phi(s),m*s)
            for p,B in zip(P,beta):
                if s%p:
                    check(w*F(1,p)<=B)
                    pool.append((w*F(1,p),s,p))
                    w *= F(p-1,p)
        pool.sort(reverse=True)
        z = pool[m-1][0]
        check(beta[3]<z<beta[2])
        check(sum(v for v,_,_ in pool[:m])==m*z+sum(max(0,v-z) for v,_,_ in pool))
        rows = [(s,p) for _,s,p in pool[:m]]
        check(set(p for _,p in rows)==set(P[:3]))
        race(n,rows)
        print("Scaled upper scores only, N,m, prime counts (including fourth)",n,m,
              [sum(p==q for _,q in rows) for p in P])


if __name__ == "__main__":
    review()
    sharpness()
    fixed_q()
    gap_bound()
    parity()
    affine_contacts()
    support()
