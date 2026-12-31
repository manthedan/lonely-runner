"""Independent controls for the scattered-price review. Run with python3 -OB -S."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import sys

# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
import oracle


def check(test, *facts):
    if not test:
        raise ArithmeticError(facts)


def remove_hits(lo, hi, hits):
    """Length in one y-chart after paying the union of noncentral hits."""
    covered = F(0)
    end = lo
    for a, b in sorted(hits):
        covered += max(0, min(b, hi) - max(a, end))
        end = max(end, b)
    return max(0, hi - lo) - covered


def chart(N, Q, q, H, extra, stats):
    d = N - q
    R = max((F(q, r) for r in range(q, N, q) if r not in H), default=F(0))
    rows = [F(v, Q) for v in extra]
    cuts = []
    for Z in range(Q):
        cuts.append(max([R] + [F(q, v) for v in rows
                                 if v.numerator % q == Z % v.denominator == 0]))
    guess, actual = F(0), F(0)
    hit_charge = [F(0)] * len(extra)
    for h in range(q):
        if gcd(h, q) != 1:
            continue
        u, = (i for i in range(d, N) if (h * i + 1) % q == 0)
        hi = F(d, u)
        guess += sum(max(0, hi - a) for a in cuts)
        lifted_cuts = []
        for j in range(Q):
            c = j * q + h
            scale = Q * q
            lo = R
            hits = []
            for i, v in enumerate(extra):
                # In actual speeds, |N(v c - t Qq)+v y| <= Qq, 0 <= y <= 1.
                first = -((scale - N * v * c) // (N * scale))
                last = (N * v * c + v + scale) // (N * scale)
                for t in range(first, last + 1):
                    r = v * c - t * scale
                    if not r:
                        lo = max(lo, F(scale, v))
                        continue
                    a, b = max(0, F(-scale - N*r, v)), min(1, F(scale - N*r, v))
                    if a < b:
                        hits.append((a, b))
                        hit_charge[i] += b - a
            lifted_cuts.append(lo)
            actual += remove_hits(lo, hi, hits)
            stats["lifts"] += 1
        check(sorted(lifted_cuts) == sorted(cuts), N, Q, q, h, extra)
    for value in hit_charge:
        check(value <= F(6*q*Q, N), "one sign, one row", q, extra, value)
    s = F(2, N*q*Q)
    check(0 <= s*(guess-actual) <= F(12 * len(extra), N*N), "one site", q)
    stats["sites"] += 1
    stats["row-site"] += len(extra)
    return guess*s, actual*s


def row_budget(N,Q,H,extra,stats):
    h = F(0)
    rows = [F(v,Q) for v in extra]
    k = sum(row.denominator>1 for row in rows)
    paired = set()
    for row in rows:
        a,b = row.numerator,row.denominator
        total, smallest, contacts = F(0), F(1), 0
        for q in sorted(H,reverse=True):
            if a%q:
                continue
            d = N-q
            if b>1 and (a//q)*d < 2*b*N:
                h += F(1,b)
            if b==1 and 2*(a//q)*d < N:
                paired.add(q)
            if 2*d>N:
                continue
            # Upper mass of this one test on the full charts, before trimming.
            c = F(2*oracle.euler_phi(q),N*q*b)*min(1,F(b*q,a))
            total += c
            smallest = min(smallest,c)
            contacts += 1
            if contacts>1:
                check(total-smallest<=F(16*d,N*N),"U5 repeated row",N,q,a,b)
                stats["terminal repetitions"] += 1
    check(h<=2*k and len(paired)<=len(H)-k,"U1/U7 charges")


def race(N, Q, holes, extra, stats):
    H = set(holes)
    m = len(H)
    V = [Q*r for r in range(1, N) if r not in H] + list(extra)
    check(len(V) == len(set(V)) == N-1 and min(V) > 0 and len(extra) == m, N, Q, H, V)
    row_budget(N,Q,H,extra,stats)
    length = oracle.exact_p_N(V, N)
    model, inner = F(0), F(0)
    for q in sorted(H):
        estimate, measured = chart(N, Q, q, H, extra, stats)
        if estimate>F(12*m,N*N):
            stats["positive single-site lower"] += 1
        model += estimate
        inner += measured
    check(0 <= length-inner <= F(12*m*(m-1), N*N), "outer", N, Q, V, length, inner)
    check(model - F(12*m*m, N*N) <= length <= model + F(12*m*(m-1), N*N), "U", N, Q, V)
    if model>F(12*m*m,N*N):
        stats["positive full lower"] += 1
    stats["races"] += 1
    stats["strict gain" if length > model else "strict loss" if length < model else "same"] += 1
    if length > inner:
        stats["positive outer"] += 1
    return length, model, inner


def actual_lists():
    stats = Counter()
    check(oracle.verify_f_kill_mass() and oracle.verify_239_240_exact()
          and oracle.verify_g2_barrier_exact(), "project controls")
    for V, n in list(oracle.CANONICAL_SETS.values()) + [([1,3,4,7],4)]:
        H = set(range(1,n+1)).difference(V)
        race(n+1, 1, H, [v for v in V if v>n], stats)
    for N in range(3,8):
        for V in combinations(range(1, N+2), N-1):
            for Q in (1,2,3,4,6,10):
                H = [r for r in range(1,N) if r*Q not in V]
                race(N, Q, H, [v for v in V if v%Q or v>=N*Q], stats)
    # Designated holes are allowed to be refilled for R1.
    for N,Q,m in product((11,16), (1,3,8), range(1,4)):
        H = list(range(N-m,N))
        t = race(N, Q, H, [Q*q for q in H], stats)
        check(t == (0,0,0), "all refilled")
        for a in H:
            r = [Q*a] + [Q*(N+i)+1 for i in range(1,m)]
            t = race(N,Q,H,r,stats)
            check(t[0] == race(N,Q,set(H)-{a},r[1:],stats)[0], "partial refill")
    for N in (13,19,25):
        for Q in (2,5,12):
            for a in (1,2,N//2,N-3):
                for b in (N-2,N-1):
                    for extra in ([1,3],[Q*N,2*Q*b],[a*b,1],[Q*(N+2),Q*3*b+1]):
                        if any(v%Q==0 and v<N*Q for v in extra):
                            continue
                        race(N,Q,[a,b],extra,stats)
    z = race(5,2,[3,4],[1,3],stats)
    check(z[:2] == (0,F(7,30)) and oracle.exact_L([1,2,3,4])[0] == F(1,5), "endpoint")
    print("U exact closed-only list, N=5 Q=2, (strict, model, core)", *z)
    for N,Q,H,E in ((11,2,[4,9],[1,3]),(19,5,[2,3],[6,1]),
                    (21,5,[18,19,20],[342,1,3]), (19,2,[18],[2587])):
        print("U (N,Q,H,extras), (strict, model, core)", (N,Q,H,E), *race(N,Q,H,E,stats))
    for N,Q,H,E in ((37,1,[1],[1009]),(53,6,[2],[4]),(67,12,[1,2],[121,725])):
        z = race(N,Q,H,E,stats)
        lower = z[1]-F(12*len(H)**2,N*N)
        check(lower>0,"positive bound",N,Q,H,E,z)
        print("U positive full lower, actual",N,Q,H,E,lower,z[0])
    for q,step in ((30,2),(15,3)):
        a = race(q+1,step,[q],[1],stats)
        b = race(q+1,7,[q],[q],stats)
        check(a[1]>b[1] and a[0]<b[0],"finite reversal",q,step,a,b)
        print("Finite prime comparison (q, steps, strict, central)",q,step,7,a[0],b[0],a[1],b[1])
    for N,Q,ps in ((14,210,(2,3,5,7)), (14,105,(3,5,7)), (14,6,(2,3)), (14,15,(3,5))):
        # Distinct prime rows on one eligible site, followed by one row for speed 1.
        k = len(ps)+1
        H = list(range(N-k,N))
        extra = [(Q//p)*(N-1) for p in ps]+[1]
        check(all((N-1)%p for p in ps) and gcd(*extra) == 1, "actual support")
        z = race(N,Q,H,extra,stats)
        print("J/V primitive trial",N,Q,H,extra,"strict",z[0])
    for k,m in ((1,1),(1,3),(2,4),(4,4)):
        N = 23
        H = list(range(N-m,N))
        E = [4*(N-d) for d in range(k+1,m+1)]+list(range(1,2*k,2))
        V = [2*i for i in range(1,N-m)]+E
        time = F(N,2*(N-1))
        check(min(min((v*time)%1,(-v*time)%1) for v in V) > F(1,N), "U11 witness")
        check(race(N,2,H,E,stats)[0] > 0, "U11")
    N,Q = 101,15
    vals = [race(N,Q,[2,N-2],[c,6],stats) for c in (10,20)]
    diff = vals[0][0]-vals[1][0]
    check(vals[0][1] == vals[1][1] and diff == F(383,11753875), "R4", vals)
    print("R4 at 101, common model and strict difference", vals[0][1], diff)
    check(stats["strict gain"]*stats["strict loss"] > 0, "signed checks")
    check(stats["terminal repetitions"]>0,"U5 positive controls")
    print("U/R totals", sorted(stats.items()))


def states(P):
    """Original finite independent state space reweighted by the reciprocal product."""
    total = F(0)
    norm = prod(1+F(1,p*(p-1)) for p in P)
    for marks in product((0,1), repeat=len(P)):
        eligible = [p for p,z in zip(P,marks) if not z]
        weight = F(1)/norm
        for p,z in zip(P,marks):
            weight *= F(1,p-1) if z else F(p-1,p)
        total += weight
        yield eligible, weight
    check(total == 1, "tilt normalization", P)


def envelope(eligible, nu):
    # Intersect every pair of credit lines, including the discard line.
    lines = [(1-nu*i,prod((F(p-1,p) for p in eligible[:i]), start=F(1)),i)
             for i in range(len(eligible)+1)]
    lines.append((F(0), F(0), -1))
    nodes = {F(0)}
    for (a,b,_),(c,d,_) in combinations(lines,2):
        w = F(a-c,b-d)
        if w>0:
            nodes.add(w)
    points = sorted(nodes)
    mass,rows,cost,area = [F(0)]*4
    last = 0
    for u,w in zip(points,points[1:]):
        x = (u+w)*F(1,2)
        a,b,i = max(lines,key=lambda line: line[0]-line[1]*x)
        if i<0:
            continue
        check(a-b*u>=0 and a-b*w>=0 and u == mass and i in (last,last+1), "envelope", eligible, nu)
        mass = w
        rows += (w-u)*i
        cost += b*(w*w-u*u)
        area += (a-b*x)*(w-u)
        last = i
    check(cost==mass-nu*rows==2*area, "price identity")
    return mass, rows, cost, last


def aggregate(P,nu):
    s = [F(0)]*4
    used = set()
    for eligible,weight in states(P):
        values = envelope(eligible,nu)
        used.update(eligible[:values[-1]])
        for i,t in enumerate(values):
            s[i] += weight*t
    return (*s,sorted(used))


def prices(odd):
    P = [3,5,7,11,13] if odd else [2,3,5,7,11,13]
    limit = 10 if odd else 8
    low, high = F(1,limit), F(1,limit-1)
    a,b,*_ = aggregate(P,low)
    c,d,*_ = aggregate(P,high)
    check(a<b and c>d, "bracket", P)
    nu = low+(high-low)*F(b-a,(b-a)+(c-d))
    r,B,z,j,used = aggregate(P,nu)
    CK = F(z,r*r)
    target = ((F(4865,45992),F(15125,11498),F(41127,60500),F(280,129)) if odd else
              (F(6415,47571),F(10490170,6992937),F(3024966,5245085),F(10895,6321)))
    check((nu,r,CK,j)==target and r==B and j>1, "dual", P, nu,r,B,CK,j)
    check(used==P[:-2] and 10*nu>1 and 7*nu<1,"K cutoff",P)
    print("J/K (support, solved price, selected mass = row mass, C*K, terminal rows)", used,nu,r,CK,j)
    for p in used:
        z0 = aggregate([q for q in P if q!=p],nu)[2]
        gap = F(z-z0,r*r)
        check(gap>0,"strict omission",p)
        print("  missing prime, C-scaled lower gap",p,gap)


def rare(odd):
    P = [3,5,7,11] if odd else [2,3,5,7,11]
    # For all primes (a,b) denotes a+b*rho, 2*rho^2=1. For odd steps rho=4/5.
    Z,R,ties = [[F(0),F(0)] for _ in range(3)]
    for eligible,weight in states(P):
        W = [weight,F(0)]
        n = 0
        for p in eligible:
            c = F(p-1,p)
            strict = c<F(4,5) if odd else c*c<F(1,2)
            if strict:
                n += 1
                W = ([W[0]*F(4,5)/c,F(0)] if odd else
                     [F(W[1],2*c), F(W[0],c)])
        for i,w in enumerate(W):
            Z[i] += w
            R[i] += n*w
            if odd and 5 in eligible:
                ties[i] += w
    if odd:
        mix = F(Z[0]-R[0],ties[0])
        check(mix==F(105,208) and 56*Z[0]==39*F(8,5),"V odd", Z,R)
        print("V odd 1/M tilted mean, 5 fraction, C*e*K_inf",Z[0],mix,F(56,39))
    else:
        check(Z==R and [7*w for w in Z]==[4,6],"V all",Z,R)
        print("V all 1/M tilted mean in basis (1,rho), C*e*K_inf",*Z,"7/(3+2 sqrt(2))")


def denominator_controls():
    count = 0
    Q = 60
    for q in range(1,13):
        eligible = [p for p in (2,3,5,7,11,13,17) if q%p]
        divisors = [b for b in range(2,Q+1) if Q%b==0 and gcd(q,b)==1]
        for n in range(4):
            A = prod(F(p-1,p) for p in eligible[:n])
            for B in product(divisors,repeat=n):
                survive = F(sum(all(z%b for b in B) for z in range(Q)),Q)
                check(survive>=A,"prime domination",q,B)
                if all(Q%p==0 for p in eligible[:n]) and list(B)==eligible[:n]:
                    check(survive==A,"prime attainment",q,B)
                count+=1
    print("J3 denominator tuples with repetitions and composites",count)


def primes(y):
    return [i for i in range(2,y+1) if oracle.euler_phi(i)==i-1]


def beta_finite(q,P):
    return prod((F(p-1,p) for p in P if q%p==0), start=F(1))


def crt_fixture(k,X,targets):
    # This tests only the marked primes through Y, not the size of the full totient.
    P = primes(4*X)
    batches = {d:F(1) for d in targets}
    m,r = 1,0
    for p in P:
        d = 0
        if p>X:
            d = max(targets,key=batches.get)
            batches[d] *= F(p-1,p)
        r += m*((d-r)*pow(m,-1,p)%p)
        m *= p
    N = m+r
    check(m<=N<2*m and len(targets)==k and max(targets)<X,"CRT input")
    check(max(batches.values())<=min(batches.values())*F(X+1,X),"imbalance")
    for d in range(1,X):
        beta = F(oracle.euler_phi(d),d)
        check(beta_finite(N-d,P)==beta*batches.get(d,1),"CRT target leakage", d)
        if d not in batches:
            check(d*beta>=1,"V8 unit bound")
    return N


def fixture_checks():
    k = 5
    X = 151
    escape = [k*k+i for i in range(1,k+1)]
    N = crt_fixture(k,X,escape)
    check(all((N-d)%p for d in range(1,k*k+1) for p in primes(4*X) if p>X),"escape")
    for S,p0 in (([2,3],5),([3],7)):
        targets = [prod(S)*(1+i*p0) for i in range(k)]
        N = crt_fixture(k,X,targets)
        check(all((N-d)%prod(S)==0 and (N-d)%p0 for d in targets),"V8 eligibility")
        check(beta_finite(N-1,primes(4*X))==1,"V8 d=1")
    print("K/V CRT fixtures, depths, largest prime cutoff",3,3*(X-1),4*X)


def price_table(q,P,n):
    eligible = [p for p in P if q%p]
    check(len(eligible)>n,"extend finite prime table",q,P,n)
    A = [F(1)]
    for p in eligible[:n]:
        A.append(A[-1]*F(p-1,p))
    return eligible,A


def finite_assignment(N,k,odd):
    # All site choices and all row counts, with predecessor data.
    P = [p for p in primes(83) if not odd or p>2]
    dp = {(0,0):(F(0),())}
    data = {}
    for d in range(1,N):
        q = N-d
        w = F(d*oracle.euler_phi(q),k*q)
        E,A = price_table(q,P,k)
        data[d] = (w,E,A)
        new = dp.copy()
        for (j,r),(v,I) in dp.items():
            if j>=k:
                continue
            for n in range(k-r+1):
                item = (v+w*A[n],I+((d,n),))
                key = (j+1,r+n)
                if key not in new or new[key]>item:
                    new[key] = item
        dp = new
    value, chosen = dp[k,k]
    costs, next_rows, last_rows = {}, [], {}
    for d,n in chosen:
        w,E,A = data[d]
        c = w*A[n]
        check(c<=1,"P2 substitution",N,k,d,w,A[n])
        next_rows.append(F(c,E[n]))
        if n:
            last_rows[d] = (E[n-1],F(c,E[n-1]-1))
        costs[d] = c
    check(sum(costs.values())==value and min(v for p,v in last_rows.values())>=max(next_rows),
          "P5 first exchange",N,k)
    tests = 0
    for bound,J in ((2,1),(3,1),(5,2),(7,2)):
        rich = [d for d,(p,v) in last_rows.items() if p>bound]
        if len(rich)>J:
            alt = min(w*A[J] for d,(w,E,A) in data.items() if d<=2*k and d not in costs)
            for d in rich:
                changes = sorted(last_rows[e][1] for e in rich if e!=d)
                check(costs[d]<=alt+sum(changes[:J]),"P5 multiple exchange",N,k,d)
                tests += 1
    return tests


def forced_prime(p,odd):
    # Exact P7 price certificate on d<=10k with synthetic reductions and actual
    # small-prime data of N divisible by all primes through k. No large-N assertion.
    D = prod(primes(p-1))
    k = D-1
    small = primes(k)
    b = prod(F(l-1,l) for l in small if l<=p)
    t = b*F(1,256)
    u = F(t,2*p)
    w = {d:F(d,k)*beta_finite(d,small) for d in range(1,10*k+1)}
    check(k%2 and D%p and w[D]>=b*F(1,2),"P7 forced site")
    rows = {D:1}
    needed = (k-1)//2
    two = [d for d in w if d>=k and gcd(d,30)==1 and w[d]>=F(1,4)]
    zero = [d for d in w if w[d]<=F(1,16) and d!=D]
    check(len(zero)<=needed<=len(two),"P7 filling")
    rows.update((d,2) for d in two[:needed])
    rows.update((d,0) for d in zero)
    for d in range(k,10*k+1):
        if len(rows)==k:
            break
        rows.setdefault(d,0)
    check(len(rows)==sum(rows.values())==k,"P7 budgets")
    P = [l for l in primes(2*p) if not odd or l!=2]
    check(2*p<k,"P9 finite window")
    total, benefit, forbidden = F(0),F(0),F(0)
    for d,W in w.items():
        n = rows.get(d,-1)
        y = {0:min(u,W),1:(p+1)*u,2:9*u,-1:W}[n]
        check(W*F(u,10)<=y<=W,"P7 budget cap")
        objectives = []
        for omission in (None,p):
            cost = [y]
            for l in P:
                if d%l and l!=omission:
                    cost.append(cost[-1]*F(l-1,l))
            priced = [v+i*u for i,v in enumerate(cost)]
            opt = min([t]+priced)
            objectives.append(opt)
            if omission is None:
                check((n<0 and opt==t) or (n>=0 and opt==priced[n]<t),"P7 price",d,n)
                if n>=0:
                    total += cost[n]
        benefit += t-objectives[0]
        forbidden += t-objectives[1]
    check(total==k*(t-u)-benefit and benefit-forbidden==F(u,p),"P9 saturated dual")
    print("P forced-prime model (p, odd, sites, k, normalized dual gap)",p,odd,len(w),k,F(2*u,k*p))


def main():
    actual_lists()
    denominator_controls()
    for odd in (False,True):
        prices(odd)
        rare(odd)
    fixture_checks()
    count = sum(finite_assignment(N,k,odd)
                for N,k in ((13,3),(23,5),(31,7),(41,9)) for odd in (False,True))
    check(count>0,"P5 exchanges")
    print("P finite full assignments and multiple exchanges",8,count)
    for p,odd in product((7,11,13),(False,True)):
        forced_prime(p,odd)
    print("PASS exact finite controls only")


if __name__ == "__main__":
    main()
