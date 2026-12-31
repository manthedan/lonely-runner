"""Independent checks of the Copies note, H3 and the sharp uniform error example.
The only project dependency is native/oracle.py.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, prod
from pathlib import Path
from functools import lru_cache
import sys

# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import exact_p_N, dist_to_int, euler_phi


def check(ok, *detail):
    if not ok:
        raise ArithmeticError(detail)


def factors(n):
    out = {}
    p = 2
    while n > 1:
        if p*p > n:
            out[n] = 1
            break
        while n % p == 0:
            out[p] = out.get(p, 0)+1
            n //= p
        p += 1
    return out


def divisors(n):
    return [a for a in range(2, n+1) if not n % a]


def submasks(z):
    s = z
    while s:
        yield s
        s = (s-1) & z


def cover_table(rows, Q):
    """For every subset, minimize the integer payment Q*K using ALL divisors."""
    opts = {a: sum(1 << j for j, b in enumerate(rows) if b % a == 0)
            for a in divisors(Q)}
    table = [0]
    for mask in range(1, 1 << len(rows)):
        i = mask & -mask
        table.append(min(Q//a+table[mask & ~bits] for a, bits in opts.items() if i & bits))
    return table


def hit_table(rows, Q):
    """Zeta transform of direct residue counts gives the avoidance counts."""
    counts = [0]*(1 << len(rows))
    for x in range(Q):
        counts[sum(1 << i for i, b in enumerate(rows) if not x % b)] += 1
    for i in range(len(rows)):
        for j in range(len(counts)):
            if j & (1 << i):
                counts[j] += counts[j ^ (1 << i)]
    return counts[::-1]


def mark_laws(labels, D):
    """Change one exclusive coordinate at a time to independent exact-level marks."""
    primes = sorted({p for p, a in labels})
    laws = []
    for k in range(len(primes)+1):
        law = []
        for bits in range(1 << len(labels)):
            mass = D
            for j, p in enumerate(primes):
                pos = [i for i, lab in enumerate(labels) if lab[0] == p]
                if j < k:
                    for i in pos:
                        scale = p**(labels[i][1]+1)
                        mass = mass//scale*((p-1) if bits >> i & 1 else scale-p+1)
                else:
                    chosen = [i for i in pos if bits >> i & 1]
                    scale = p**(1+max(labels[i][1] for i in pos))
                    nums = {i: (p-1)*scale//p**(1+labels[i][1]) for i in pos}
                    if len(chosen) > 1:
                        mass = 0
                    elif not chosen:
                        mass = mass//scale*(scale-sum(nums.values()))
                    else:
                        mass = mass//scale*nums[chosen[0]]
            law.append(mass)
        check(sum(law) == D, "law", k)
        laws.append(law)
    return laws


def squarefree_variance(rows, mask, Q, K, P):
    sf = [b for i, b in enumerate(rows) if mask >> i & 1]
    ds = {b: divisors(b) for b in sf}
    cap = {h: Q//h for b in sf for h in ds[b]}
    wt = {}
    for b in sf:
        wt[b] = min(cap[h] for h in ds[b])
        for h in ds[b]:
            cap[h] -= wt[b]
    R = max((len(l) for l in ds.values()), default=0)
    mean = sum(wt.values())
    var = sum(euler_phi(h)*(Q//h-rem)**2 for h, rem in cap.items())
    sqerr = sum((sum(wt[b]*b for b in sf if x % b == 0)-mean)**2 for x in range(Q))
    check(sqerr == Q*var and var <= R*Q*mean and K <= R*mean and K*P <= (R*Q)**2, sf)


def exhaustive(Q):
    rows = divisors(Q)[::-1]
    fs = [factors(b) for b in rows]
    K, P = cover_table(rows, Q), hit_table(rows, Q)
    sf = sum(1 << i for i, f in enumerate(fs) if max(f.values()) == 1)
    squares = sum(Q//(p*p) for p, a in factors(Q).items() if a >= 2)
    check(2*squares < Q)
    for mask in [0, *submasks(sf)]:
        squarefree_variance(rows, mask, Q, K[mask], P[mask])
    labels = sorted(set().union(*(f.items() for f in fs)))
    edges = [sum(1 << labels.index(lab) for lab in f.items()) for f in fs]
    D = prod(p**(a+1) for p, a in labels)
    laws = mark_laws(labels, D)
    price = [sum(v for x, v in enumerate(laws[-1]) if x & S == S)
             for S in range(1 << len(labels))]
    hit = {e: [x for x in range(len(price)) if x & e == e] for e in edges}
    proper = 0
    for mask in range(1, len(K)):
        active = [i for i in range(len(rows)) if mask >> i & 1]
        r = max(len(fs[i]) for i in active)
        R = (1 << r)-1
        loss = (F(3, 2) if Q % 2 else F(2))**r
        s = sf & mask
        check(K[s] <= K[mask] <= K[s]+squares and P[s] <= 2*P[mask] <= 2*P[s], Q, mask)
        # Direct rational enclosures of the exponentials. The upper test uses 1-x.
        k = F(K[mask], Q)
        t = F(1)
        partial = t
        for j in range(1, 13):
            t *= 2*k*F(1, j)
            partial += t
        check(P[mask]*partial >= Q and 2*loss*R*R*(Q-P[mask]) >= K[mask], Q, mask)
        avail = [x for x in range(len(price)) if all(x & edges[i] != edges[i] for i in active)]
        chain = [D*P[mask]//Q]+[sum(law[x] for x in avail) for law in laws]
        check(chain == sorted(chain) and D % Q == 0, Q, mask, chain)
        proper += int(chain[0] < chain[-1])
        # Reverse numeric order, integer masses and exact conditional survival.
        cap = price.copy()
        weights = {}
        surviving = laws[-1].copy()
        lower = F()
        for i in active:
            e = edges[i]
            w = min(cap[h] for h in submasks(e))
            for h in submasks(e):
                cap[h] -= w
            denominator = R*price[e]
            check(0 <= w <= denominator, Q, mask, i)
            ell = F(w, R*D)-sum(F(w*z, R*R*D*price[e & f])
                                for f, z in weights.items() if e & f)
            check(ell >= 0 and w*sum(surviving[x] for x in hit[e]) >=
                  ell*denominator*sum(surviving), Q, mask, e)
            surviving = [v*(denominator-w if x & e == e else denominator)
                         for x, v in enumerate(surviving)]
            lower += ell
            weights[e] = w
        mu = sum(weights.values())
        check(all(any(cap[h] == 0 for h in submasks(e)) for e in weights), Q, mask)
        check(lower >= F(mu, 2*R*D) and loss*R*mu*Q >= K[mask]*D, Q, mask)
    print("Q", Q, "families including empty", len(K), "strict mark comparisons", proper)


def powers(t):
    """Independent Q-valuation cells and a partition recurrence for the optimal cost."""
    ps = (3, 5, 7)
    E = [{p:a, q:t+1-a} for p, q in combinations(ps, 2) for a in (1, t//2, t)]
    B = [prod(p**a for p, a in e.items()) for e in E]
    Q = lcm(*B)
    cells = []
    for p in ps:
        cuts = sorted({0, *(e[p] for e in E if p in e)})
        cells.append([(a, p**(t-a)-(p**(t-b) if b <= t else 0))
                      for a, b in zip(cuts, cuts[1:]+[t+1])])
    safe = 0
    for state in product(*cells):
        x = prod(p**a for p, (a, n) in zip(ps, state))
        safe += prod(n for a, n in state)*int(all(x % b for b in B))
    L = [1]
    G = [0]
    opt = [0]
    for z in range(1, 1 << len(B)):
        b = B[(z & -z).bit_length()-1]
        L.append(lcm(L[z & (z-1)], b))
        G.append(gcd(G[z & (z-1)], b))
        opt.append(min(Q//G[h]+opt[z ^ h] for h in submasks(z) if h & (z & -z) and G[h] > 1))
    check(safe == sum((-1)**i.bit_count()*(Q//u) for i, u in enumerate(L)), t)
    check(safe*(Q+2*opt[-1]) >= Q*Q and 81*(Q-safe) >= 2*opt[-1], t)
    print("exponent", t, "nine rows, valuation cells", prod(len(l) for l in cells),
          "optimal cost equals separate bills", opt[-1] == sum(Q//b for b in B))


def disjoint():
    left, right = [15, 21, 35], [143, 187, 221]
    answers = []
    for B in (left, right, left+right):
        Q = lcm(*B)
        answers.append((F(cover_table(B, Q)[-1], Q), F(hit_table(B, Q)[-1], Q)))
    (u, p), (v, q), (k, y) = answers
    check(k == u+v == F(2718, 17017) and y == p*q == F(16928, 19635))
    check(F(5, 7)**4 > F(1, 4))
    check(1-F(3, 4)**5*F(1, 9) > F(27, 28), "five batches times 9")
    for r in range(3, 65):
        n = 4**r//(2*3**r)
        check(n >= 1 and n*F(3, 4)**r <= F(1, 2), r)
    bad = F(14, 15)*F(62, 63)
    good = F(hit_table([15, 63], 315)[-1], 315)
    check(bad == F(124, 135) < good == F(58, 63))
    print("copies", k, y, "replication r=3..64, full labels", bad, "<", good)


def weighted_cost(rows, prices):
    """All nonempty subedge payments, eliminating redundant rows first."""
    rows = sorted(e for e in rows if not any(f != e and f & e == f for f in rows))
    pay = {s: prod(w for i, w in enumerate(prices) if s >> i & 1)
           for e in rows for s in submasks(e)}

    @lru_cache(None)
    def reduce(todo):
        if not todo:
            return F(0)
        return min(pay[s]+reduce(tuple(e for e in todo if s & e != s))
                   for s in submasks(todo[0]))
    return reduce(tuple(rows))


def weighted_avoid(rows, p):
    return sum(prod(w if z >> i & 1 else 1-w for i, w in enumerate(p))
               for z in range(1 << len(p)) if all(e & z != e for e in rows))


def clones():
    tests = 0
    for w in ([F(1, p) for p in (3, 5, 7, 11, 13, 17)], [F(3, 5)]*6, [F(1, 8)]*6):
        sums = [a+b for a, b in zip(w[::2], w[1::2])]
        p = [a+b-a*b for a, b in zip(w[::2], w[1::2])]
        for z in range(128):
            rows = [e for e in range(1, 8) if z >> (e-1) & 1]
            lifted = {sum(1 << (2*j+bit) for j, bit in enumerate(sel) if e >> j & 1)
                      for e in rows for sel in product((0, 1), repeat=3)}
            check(weighted_cost(rows, sums) == weighted_cost(lifted, w), z, w)
            check(weighted_avoid(rows, p) == weighted_avoid(lifted, w), z, w)
            tests += 1
    print("all three-vertex hypergraphs, two clones per vertex, cost and avoidance tests", tests)


def exterior(N, m):
    return (set(range(1, N-m))-{2}) | {N-1}


def finite_race():
    N, Q = 608, 4725
    B = [75, 45, 27, 21, 35]
    V = sorted({Q*w for w in exterior(N, len(B))} | {2*Q//b for b in B})
    check(len(V) == N-1 and gcd(*V) == 1)
    # The separate row bills themselves form a feasible dual packing.
    check(all(sum(Q//b for b in B if not b % h) <= Q//h for h in divisors(Q)))
    check(sum(Q//b for b in B) == cover_table(B, Q)[-1] == 703)
    for sign in (-1, 1):
        count = 0
        for k in range(Q):
            n, d = 6*N*k+3*N+2*sign, 6*N*Q
            failures = {v for v in V if not d < (v*n % d)*N < (N-1)*d}
            check(failures == {2*Q//b for b in B if (2*k+1) % b == 0}, sign, k)
            count += int(not failures)
        check(count == 4164 and F(count, Q) == F(1388, 1575), sign)
        print("N=608 full 607-speed checks", sign, count, "of", Q, "dual cost", F(703, Q))


def central(N):
    return F(1, 2*N)-F(int(N % 2 == 0), N*(N-1))


def farey(N, m):
    """Separate the last label from the initial segment and clip it on each gap."""
    M = N-1-m
    W = exterior(N, m)
    C = central(N)
    T = exact_p_N(W | {2}, N)
    check(len(W) == M and C+T == exact_p_N(W, N), N, m)
    whole = tail = large = F()
    count = 0
    for d in range(m):
        s = N-1-d
        for u in range(m-d, M+1):
            v = s-u
            if gcd(u, v) > 1:
                continue
            a = (-pow(v, -1, u)) % u
            c = (a*v+1)//u
            l = F(a*N+1, u*N)
            h = F(c*N-1, v*N)
            length = F(d+1, N*u*v)
            check(h-l == length, N, m, u, v)
            whole += length
            leftover = length
            for j in range(((N-1)*l)//1, ((N-1)*h)//1+2):
                lo = F(j*N-1, N*(N-1))
                hi = F(j*N+1, N*(N-1))
                leftover -= max(0, min(h, hi)-max(l, lo))
            tail += leftover
            if d and min(u, v) >= m:
                check(leftover == length, N, m, u, v)
                large += length
            count += 1
    check(whole == exact_p_N(range(1, M+1), N) and tail == T, N, m)
    check(0 <= T-large <= F(4*m*m, N*N), N, m)
    return count


def geometry():
    tests = [(N, m) for N in range(16, 53) for m in range(1, N//8+1)]
    print("exterior parity", len(tests), "lists, clipped Farey cells", sum(farey(*z) for z in tests))
    check(len(exterior(30, 0)) == 28)
    N = 17
    z = F(31, 64)
    check(F(N-2, 2*(N-1)) < z < F(1, 2))
    check(all(N*dist_to_int(w*(F(1, 2)+z*F(1, N))) > 1 for w in exterior(N, 2)))
    for N in (32, 33):
        for z in [F(1, 4), F(N-2, 2*(N-1)), F(1, 2)]:
            ok = all(N*dist_to_int(w*(F(1, 2)+z*F(1, N))) > 1 for w in exterior(N, 1))
            check(ok == (N % 2 == 1 and F(1, 4) < z < F(1, 2)), N, z)


def retained(N, rows, z):
    return {b for a, b in rows if 8*b < N and 2*a < N and a % 2 == 0 and a*z <= b}


def lift(N, Q, rows, z, sgn):
    x = F(1, 2)+sgn*z*F(1, N)
    check(all(N*dist_to_int(w*x) > 1 for w in exterior(N, len(rows))), N, z)
    n, d = x.numerator, x.denominator
    good = 0
    for k in range(Q):
        good += int(all(b*d < N*(a*(n+k*d) % (b*d)) < (N-1)*b*d for a, b in rows))
    return F(good, Q)


def exact_ratio(N, Q, rows):
    W = exterior(N, len(rows))
    V = {Q*w for w in W} | {Q*a//b for a, b in rows}
    check(len(V) == N-1)
    return F(exact_p_N(V, N), exact_p_N(W, N))


def integrate(N, Q, rows):
    points = sorted({F(1, 4), F(1, 2)} | {F(b, a) for a, b in rows if 2*b < a < 4*b})
    total = F()
    for l, h in zip(points, points[1:]):
        bs = retained(N, rows, (l+h)*F(1, 2))
        total += 4*(h-l)*F(sum(all(x % b for b in bs) for x in range(Q)), Q)
    return total


def application():
    # Endpoints in the mesh cutoff and unreduced inputs.
    check(not retained(24, [(2, 3)], F(1, 3)))
    check(exact_ratio(24, 3, [(2, 3)]) == F(2, 3))
    check(exact_ratio(64, 9, [(6, 9)]) == F(2, 3))
    check(exact_ratio(33, 6, [(2, 3)]) == F(2, 3))
    print("strict cutoff b=N/8 and unreduced 6/9 each give 2/3, even Q=6 also gives 2/3")
    for N in (48, 49):
        rows = [(8, 3), (10, 3), (12, 5), (3, 5)]
        Q = 30
        for z in (F(3, 10), F(1, 3), F(3, 8), F(2, 5), F(5, 12), F(7, 16)):
            B = retained(N, rows, z)
            expect = F(sum(all(x % b for b in B) for x in range(Q)), Q)
            for sign in (-1, 1):
                check(lift(N, Q, rows, z, sign) == expect, N, z, sign)
        C = central(N)
        p = exact_p_N(exterior(N, len(rows)), N)
        I = integrate(N, Q, rows)
        R = exact_ratio(N, Q, rows)
        check(abs(R-I)*p <= p-C+F(1, N*(N-1)), N, I, R)
        print("central switches with repeated b, even Q", N, "I", I,
              "ratio per mille (floor)", (1000*R)//1)
    N = 128
    ps = (5, 7, 11)
    rows = [(6*N, p) for p in ps]
    for sgn in (-1, 1):
        z = F(1, 3)
        check(not retained(N, rows, z))
        y = lift(N, prod(ps), rows, z, sgn)
        check(y == prod(F(p-1, p) for p in ps))
    print("ignored numerators P_z=1, actual lift fraction at z=1/3", y)
    # Averages of discarded large numerators, using one-period neighborhoods.
    nchecks = 0
    for N in (48, 49, 64, 65):
        for a in (N//2+N%2, N+1, 6*N, 73*N+1):
            for b in range(3, N//8, 2):
                if gcd(a, b) > 1:
                    continue
                l, h = a*(F(1, 2)+F(1, 4*N)), a*(F(1, 2)+F(1, 2*N))
                u = sum(max(0, min(h, i+F(b, N))-max(l, i-F(b, N)))
                        for i in range(l//1, h//1+2))
                check(u*N <= 18*b*(h-l), N, a, b)
                nchecks += 1
    print("large numerator mean-loss bounds", nchecks)
    N = 128
    ps = (3, 5, 7, 11, 13)
    Q = prod(ps)
    for A in (2, 3):
        rows = [(A*p+(4-A), p) for p in ps]
        # A=2 gives thresholds rising to 1/2, A=3 gives thresholds rising to 1/3.
        edge = max(F(p, a) for a, p in rows)
        z = (edge+F(1, A))*F(1, 2)
        check(4*edge > 1 and edge < z < F(1, A))
        check(not retained(N, rows, z) and retained(N, rows, edge) == {13})
        check(retained(N, rows, F(9, 32)) == set(ps))
        for sgn in (-1, 1):
            check(lift(N, Q, rows, z, sgn) == 1)
            check(lift(N, Q, rows, edge, sgn) == F(12, 13))
        print("threshold limit", F(1, A), "last switch", edge, "zero cost at", z,
              "I", integrate(N, Q, rows))


def sharp(j):
    """A finite uniform-error witness using whole Farey cells, no huge modulus loop."""
    m = 1 << (2*j)
    N = 2*j*m*m
    B = min(m, (N//m).bit_length()-1)
    ps = [p for p in range(3, B+1, 2) if factors(p) == {p:1}]
    # Every remaining row has its own new prime denominator > N.
    filler = []
    h = N+1
    while len(filler)+len(ps) < m:
        if factors(h) == {h:1}:
            filler.append(h)
        h += 2
    I = prod(F(p-1, p) for p in ps)
    check(ps and B == (N//m).bit_length()-1 and 8*B < N and len(set(ps+filler)) == m)
    check(all(2*D+N <= 3*D for D in filler))
    partial = F()
    count = 0
    for u in range(m, N//(2*B)+1):
        mass = 0
        for d in range(1, m):
            v = N-1-d-u
            if gcd(u, v) > 1:
                continue
            a = (-pow(v, -1, u)) % u
            c = (1+a*v)//u
            check(u <= v <= N-1-m and c*u-a*v == 1)
            for speed, radius in ((N-1, 1), (2, B)):
                # The entire closed gap [l,h] lies strictly inside one safe unit cell.
                ln, hn = speed*(a*N+1), speed*(c*N-1)
                check(ln//(u*N) == hn//(v*N) and ln % (u*N) > radius*u and
                      hn % (v*N) < (N-radius)*v, j, u, d, speed)
            count += 1
            mass += d+1
        # Both orientations. Replace v by N in each exact positive gap length.
        partial += F(2*mass, u*N*N)
    Wupper = central(N)+F(2*m*m*(2+B+1), N*(N-m))
    bound = F(partial, Wupper)*(1-F(3*len(filler), N))
    check(F((1000*bound)//1, 1000) < bound < 1)
    if j == 2:
        # Use all gaps for the denominator and every wholly safe gap for a lower bound.
        # CRT keeps the filler loss bounded even after imposing the small-prime conditions.
        all_gaps = good_gaps = F()
        M = N-1-m
        for d in range(m):
            for u in range(m-d, M+1):
                v = N-1-d-u
                if gcd(u, v) != 1:
                    continue
                a = (-pow(v, -1, u)) % u
                c = (a*v+1)//u
                gap = F(d+1, N*u*v)
                all_gaps += gap
                for w, r in ((N-1, 1), (2, B)):
                    l, h = w*(a*N+1), w*(c*N-1)
                    if l//(u*N) != h//(v*N) or l % (u*N) <= r*u or h % (v*N) >= (N-r)*v:
                        break
                else:
                    good_gaps += gap
        C = central(N)
        guaranteed = F(C*I+good_gaps, C+all_gaps)*(1-F(3*len(filler), N))
        check(guaranteed > I+F(1, 5) and I == F(8, 15))
        print("finite sharpness witness N=1024 m=16, a=2, b in", ps+filler,
              "relative length > I + 1/5")
    print("boundary", N, m, "small primes", ps, "I", I, "certified tail cells",
          2*count, "tail contribution to final ratio exceeds", F((1000*bound)//1, 1000))


if __name__ == "__main__":
    for modulus in (72, 225, 315):
        exhaustive(modulus)
    for height in (8, 64, 256):
        powers(height)
    disjoint()
    clones()
    finite_race()
    geometry()
    application()
    sharp(2)
    sharp(3)
