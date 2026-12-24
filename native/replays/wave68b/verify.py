"""Wave 68B. Standalone integer and rational certificates. Never sample G(z)."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cmp_to_key, lru_cache
from itertools import combinations, product
from math import gcd, lcm, prod

HALF = F(1, 2)
ALPHA = F(1, 1024)
# Speeds, threshold, lower certificate order, cut persistent for 8 | q (0 = pass at 8).
CASES = (
    ((1, 2, 3, 4, 5), F(99, 600), 1024, 16),
    ((1, 2, 3, 4, 5, 6), F(99, 700), 1024, 32),
    ((1, 2, 3, 4, 6, 9), F(1, 7), 32, 0),
    ((1, 2, 3, 4, 7, 9), F(1, 7), 32, 0),
    ((1, 2, 3, 4, 8, 12), F(1, 7), 64, 0),
    ((1, 3, 4, 5, 6, 9), F(1, 7), 512, 24),
    ((2, 3, 4, 5, 6, 9), F(1, 7), 32, 0),
    ((1, 2, 5, 6, 7, 8), F(99, 700), 256, 18),
)


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def hit(x, Q, N):
    """Bad immediately to the right, including the negative endpoint only."""
    y = x % Q
    return N*y < Q or N*(Q-y) <= Q


def unit_hits(v, p, Q, N):
    return {a for a in range(1, Q) if a % p and hit(a*v, Q, N)}


def shells():
    for p, stop in ((2, 9), (3, 6)):
        for s in range(2, stop):
            N = p**s
            for e in range(1, s+4):
                Q = p**e
                size = Q - Q//p
                count = len(unit_hits(p+1, p, Q, N))
                check(count == (0 if e < s else 1 if e == s else 2*size//N), (p,s,e))
            if p == 3:
                Q = 3*N
                cover = set()
                for j in range(0, N, 2):
                    cover.update(unit_hits(pow(2, -j, Q), p, Q, N))
                check(len(cover) == 2*N, ("triadic", N))
    for S in range(3, 10):
        M = 1 << S
        N = 2*M
        U = list(range(0, M, 2)) + list(range(M+1, 2*M, 2))
        seen, V = set(), []
        for i in U:
            v = pow(3, -i, 8*M)
            if v % N in seen:
                v = 8*M-v
            V.append(v)
            seen.add(v % N)
        check(len(seen) == M, "orientation")
        for j in (1, 2, 3):
            Q = M << j
            counts = [sum(hit(a*v, Q, N) for v in V) for a in range(1,Q,2)]
            if j < 3:
                check(set(counts) == {1}, ("two-shell cover", S))
            else:
                extra = pow(3, -M, Q)
                check(counts.count(0) == 2 and all(c or hit(a*extra,Q,N)
                      for a,c in zip(range(1,Q,2),counts)), ("third shell", S))
        for d in range(S, S+4):
            for j in (2, 3):
                Q = 1 << (d+j)
                I = unit_hits(1, 2, Q, N)
                check(pow(3, Q//8, Q) == 1+Q//2 and
                      not any((a+Q//2) % Q in I for a in I), ("half turn", Q))
    # Small exhaustive directed covers for N=16, depth S only, distinct mod 8M
    # up to sign at shell 3. Shell 2 forces a transversal of its two lifts.
    M = 8
    for picks in product((0, 1), repeat=M):
        U = [i+b*M for i,b in enumerate(picks)]
        check(len(set(U) | {(i+1) % (2*M) for i in U}) < 2*M, "transversal")
    print("Directed laws, sharp covers and 256 transversals passed")



def defect(L,i):
    """y in [i/L,(i+1)/L), multiplicities retained on the product side."""
    interval = set(range(1,i+1,2))
    factors = range(1,i//L+1,2)
    products = [r*a for r in range(1,2*L-2,2) for a in factors]
    return len(interval)+len(products)-2*len(interval.intersection(products))


def fibers():
    for L,expected in ((2,(F(3,4),F(21,32),F(75,128))),
                       (4,(1,F(11,12),F(2,3))),
                       (8,(1,F(11,12),F(59,56)))):
        for t,bound in zip((2,4,8),expected):
            values = [F(defect(L,i),i//(2*L))*(1-F(i,2*L*t))
                      for i in range(2*t*(L-1), (2*L-1)*t)]
            check(max(values) == bound, ("defect",L,t))
    check(defect(8,112) == 59, "next comparison")
    for B in (8,16,32,64,128):
        N = 4*B-2
        for j in range(1,B.bit_length()):
            total = F(0)
            for d in range(2,B.bit_length()+1):
                q = 1 << d
                Q = q << j
                H = sum(hit(3*a,Q,N) for a in range(1,Q,2))
                total += F(H*q,Q)
            check(total == 1, ("flat first moments",B,j))
    # Pointwise conditional counts including shallow and deeper periods.
    tests = 0
    for B in (8,16):
        for N in range(2*B+1,4*B):
            for L in (1,2,4):
                for q in (4,B,2*B,4*B,8*B):
                    t = F(q,2*B)
                    Q = 2*q*L
                    lifts = lcm(Q,4*B)//(4*B)
                    cut = Q//N
                    for a in range(1,4*B,2):
                        actual = F(L*sum(hit(3*(a+4*B*j),Q,N) for j in range(lifts)),lifts)
                        expected = F(sum((3*a-e*r) % (4*B) == 0
                                         for r in range(1,cut+1,2) for e in (1,-1)),t)
                        check(actual == expected, ("fiber",B,N,L,q,a))
                        tests += 1
    print("Parity defects, flat moments and",tests,"fiber identities passed")


def integrator(V, delta, q):
    """Exact G using integer knot positions on a common time grid."""
    D = lcm(2, q, delta.denominator)
    L = lcm(*V)
    T = D*L
    R = D//2 - int(delta*D)
    C = lcm(*range(1, len(V)+2))
    factor = F(D, R*R*L)**len(V) * F(1, T*C)

    def integral(phases):
        # Refuse even the gauge-equivalent copy at the half-time shift.
        x = tuple((a % q)*(D//q) for a in phases)
        check(x != (D//2,)*len(V) and x != tuple((1-v%2)*(D//2) for v in V),
              "forbidden gap sample")
        knots = sorted({0, T} | {((i*D+b-a) % (D*v))*(L//v)
                       for a,v in zip(x,V) for i in range(v) for b in (-R,0,R)})
        heights = [[max(0, R*L-abs((v*t+a*L+T//2) % T-T//2))
                    for a,v in zip(x,V)] for t in knots]
        total = 0
        for start,end,lo,hi in zip(knots,knots[1:],heights,heights[1:]):
            if any(not (a or b) for a,b in zip(lo,hi)):
                continue
            coeff = [1]
            for a,b in zip(lo,hi):
                coeff = [a*c+(b-a)*d for c,d in zip(coeff+[0],[0]+coeff)]
            term = (end-start)*sum(c*(C//i) for i,c in enumerate(coeff,1))
            check(term >= 0, "integral sign")
            total += term
        return total*factor
    return integral


def alternating(V, delta, q):
    g = integrator(V, delta, q)
    base = g((0,)*len(V))
    off = base + 2*sum((-1)**a*g((a,)*len(V)) for a in range(1,q//2))
    return base, (-off if q % 4 == 0 else off)


def sign_pair(x):
    """Exact sign of a + b sqrt(2)."""
    a,b = x
    if not a or not b or a*b > 0:
        return (a+b > 0) - (a+b < 0)
    c = a*a - 2*b*b
    return (1 if a > 0 else -1) * ((c > 0) - (c < 0))


def ordered(pairs):
    def cmp(u,v):
        return sign_pair((u[0]-v[0], u[1]-v[1]))
    return sorted(pairs, key=cmp_to_key(cmp), reverse=True)


def centered(V, delta):
    """Fourier blocks at a formal gap of zero, preserving all other phases."""
    k = len(V)
    g = integrator(V, delta, 8)
    mask = sum((v%2)<<i for i,v in enumerate(V))
    pivot = mask & -mask
    z = ((1<<k)-1) ^ mask
    U = [u for u in range(1<<k) if not u & pivot]
    spectra = {(a,u): F(0) if (a,u) == (0,z) else
               g(tuple(a+4*((u>>i)&1) for i in range(k)))
               for a in range(3) for u in U}
    out = {q: ([],[]) for q in (2,4,8)}
    for c in range(1<<k):
        if (mask & c).bit_count() % 2:
            continue
        p = c.bit_count() % 2
        a,b,e = [F(sum((-1)**((u&c).bit_count())*spectra[j,u] for u in U),len(U))
                 for j in range(3)]
        out[2][p].append((a,0))
        if p:
            out[4][p].extend([(a*HALF,0)]*2)
            out[8][p].extend([(a*HALF**2,b*HALF**2),(a*HALF**2,-b*HALF**2)]*2)
        else:
            out[4][p].extend([((a+e)*HALF,0),((a-e)*HALF,0)])
            out[8][p].extend([(x*HALF**2,0) for x in (a+2*b+e,a-2*b+e,a-e,a-e)])
    for q,(A,B) in out.items():
        for side in (A,B):
            check(len(side) == q*(1<<(k-3)) and sum(y for x,y in side) == 0
                  and sum(x for x,y in side)*2 == spectra[0,0], ("transform",V,q))
    return out


def positive(A,B):
    """Check P >= ALPHA/n and uniform D/n slack by exact majorization."""
    n = len(A)
    mean = F(sum(x for x,y in A), n)
    a = b = F(0)
    for i,((x,t),(y,u)) in enumerate(zip(ordered(A),ordered(B)),1):
        check(t == 0, "rational supply")
        a += (1-ALPHA)*x + ALPHA*mean - y
        b -= u
        check(sign_pair((a,b)) == (1 if i < n else 0), ("strict mixer",n,i))


def reject(A, B, cut, upper):
    n = len(A)
    val = sum(x for x,y in ordered(A)[:cut])-sum(x for x,y in ordered(B)[:cut])
    check(val + F(cut*upper,n) < 0, ("coarse deficiency",cut))


def atan_bracket(d):
    terms = [F((-1)**i, (2*i+1)*d**(2*i+1)) for i in range(11)]
    return sum(terms[:-1]), sum(terms)


def lower_weights(delta, limit):
    """Scaled downwards, using Machin and an alternating sine lower bound."""
    a,b = atan_bracket(5)
    c,d = atan_bracket(239)
    low,high = 16*a-4*d,16*b-4*c
    check(3 < low < high < 4, "pi bracket")
    scale = 10**12
    weights = [scale]
    for j in range(1,limit+1):
        y = (HALF-delta)*j
        x = min(y % 1, -y % 1)*low
        term = sine = x
        for i in range(1,8):
            term *= F(-x*x, 2*i*(2*i+1))
            sine += term
        check(sine >= 0, "sine")
        weights.append(int(scale*F(sine,high*y)**2))
    return weights


def persistent_cut(V, delta, A, cut, upper):
    """Lower masses in individual (coordinate parity, exact sum) cells."""
    w = lower_weights(delta, 5)
    dp = {(0,0,0): 1}
    for i,v in enumerate(V):
        nxt = defaultdict(int)
        for (a,s,c),weight in dp.items():
            for j in range(-5,6):
                t = a+j*v
                if abs(t) <= 5*sum(V[i+1:]):
                    nxt[t,s+j,c+((j%2)<<i)] += weight*w[abs(j)]
        dp = nxt
    demand = sorted((z for (a,s,c),z in dp.items() if a == 0 and s%2), reverse=True)
    bound = sum(x for x,y in ordered(A)[:cut]) + F(cut*upper,2*len(A))
    check(F(sum(demand[:cut]),w[0]**len(V)) > bound, ("persistent cut", V, cut))


def witnesses():
    for i,(V,delta,q,cut) in enumerate(CASES,1):
        base, lower = alternating(V,delta,q)
        base2, upper = alternating(V,delta,510)
        check(base == base2 and 0 < lower <= upper, ("gap bounds", V))
        blocks = centered(V,delta)
        if i <= 7:
            positive(*blocks[4])
        else:
            reject(*blocks[2],5,upper)
            reject(*blocks[4],30,upper)
        if cut:
            persistent_cut(V,delta,blocks[8][0],cut,upper)
        else:
            positive(*blocks[8])
        print("Case",i,"D >=",lower,"orders 8|q cut" if cut else "order 8 passes",cut or "")
    for k in (5,6):
        positive(*centered(tuple(range(1,k+1)),F(1,k+1))[4])
    print("Critical zero-gap mod-4 mixers passed")


def reduce_vector(rows, x):
    for v in rows:
        i = next(i for i,y in enumerate(v) if y)
        t = x[i]//v[i]
        x = tuple(a-t*b for a,b in zip(x,v))
    return x


def adjoin(rows, x):
    """Euclidean row operations. Only integer combinations are formed."""
    pool = list(rows) + [x]
    basis = []
    for i in range(3):
        while any(y[i] for y in pool):
            v = min((y for y in pool if y[i]),key=lambda y: abs(y[i]))
            pool.remove(v)
            if v[i] < 0:
                v = tuple(-z for z in v)
            pool = [reduce_vector([v],y) for y in pool]
            if any(y[i] for y in pool):
                pool.append(v)
            else:
                basis.append(v)
                break
    result = tuple(reduce_vector(basis[i+1:],v) for i,v in enumerate(basis))
    check(all(reduce_vector(result,y) == (0,0,0) for y in rows+(x,)), "row reduction")
    return result


def partition(rows, atoms):
    cells = defaultdict(int)
    for w,v in atoms:
        cells[reduce_vector(rows,v)] += w
    return sorted(((w,v) for v,w in cells.items()), reverse=True)


def every_refinement():
    V = (3,4,7,11)
    delta = F(1999,10000)
    base, upper = alternating(V,delta,510)
    check(0 < alternating(V,delta,128)[1] <= upper and (base+upper)*HALF < F(1696525,10**6),
          "four-speed enclosure")
    w = lower_weights(delta,18)
    even,odd = [],[]
    for a,b,c in product(range(-18,19), repeat=3):
        d,rem = divmod(-3*a-4*b-7*c,11)
        if rem or abs(d) > 18:
            continue
        h = (2*a+c-b)//11
        i = a-5*h
        j = c+i
        check((i+5*h,i+j-h,-i+j,-j-h) == (a,b,c,d), "coordinates")
        side = odd if (a+b+c+d)%2 else even
        side.append((prod(w[abs(x)] for x in (a,b,c,d)),(i,j,h)))
    even.sort(reverse=True)
    odd.sort(reverse=True)
    scale = w[0]**4
    # The cut beats the upper bound for E by more than 1/10000.
    target = F(1696625,10**6)*scale

    @lru_cache(None)
    def visit(rows):
        demands = partition(rows,odd[:500])
        for size in (5,9,13,15,17,19,25,31,41,51,75,100,150,250,500):
            supply = partition(rows,even[:size])
            total = sum(z for z,v in supply)
            for (a,_),(b,_) in zip(supply,demands):
                total += b-a
                if total > target:
                    break
            if total > target:
                break
        check(total > target, ("missing cut", rows))
        for (_,v),(_,u) in combinations(supply,2):
            diff = tuple(a-b for a,b in zip(v,u))
            if not any(x%2 for x in diff):
                child = adjoin(rows,diff)
                check(child != rows, "no progress")
                visit(child)

    visit(())
    count = visit.cache_info().currsize
    print("All parity refinements excluded in",count,"nodes")
    check(count == 29, count)


if __name__ == "__main__":
    shells()
    fibers()
    witnesses()
    every_refinement()
