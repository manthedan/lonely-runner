"""Independent referee replay for Wave 48B. Uses int, Fraction and Decimal only.

Nothing is imported from the Wave 48B verifier. Asymptotic statements are proved in
the blueprints. Here we check parameter arithmetic, finite instances of each proof
step, the displayed tables, and negative controls that show hypotheses are used.
"""
from collections import Counter
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, isqrt

getcontext().prec = 50
getcontext().Emax = 10**17
getcontext().Emin = -10**17
PI = D("3.14159265358979323846264338327950288419716939937510582")
LN2 = D(2).ln()


def need(ok, label):
    if not ok:
        raise RuntimeError("check failed: " + label)


def dist(num, den):
    """den times the circle distance of num/den to the integers."""
    r = num % den
    return min(r, den-r)


# ---------------------------------------------------------------- parameters
def parameter_regime():
    """Every 'eventually' in WALK, RELATIONS and AVOID at the least allowed Y."""
    for b in (100, 1000, 10**5):
        B = D(b)
        lb = B.ln()
        ly = 10000*b*lb               # log Y, minimal value
        Y = ly.exp()                  # log k
        ln = lambda x: D(x).ln()
        lU = 10*b*lb
        lz = Y/(8*b)
        need(lU <= ly/1000*(1+D(10)**-40), "U<=Y^(1/1000)")
        # counting lemma: input length, lattice cosets, integer parts
        need(ln(200)+3*lb+2*ly <= Y/(2*b), "t<=k^(1/2b)")
        need(11*b*Y+2+Y/b+1 <= 13*b*Y, "integer parts and length")
        need(F(100, 2) > F(100, 4)+13, "pigeonhole surplus")
        need(100*b**3 <= b**4, "b^4 multiplicity")
        # rough numbers. pi(x)<=4x/log x for x>=2 is tested separately.
        need((1+3*b*Y+lz)/lz <= 30*b*b, "rough reciprocal sum")
        blocks = 20*ly/LN2+2
        need(ln(2*blocks*4*30*b*b/lz+4*(-lz).exp()) <= -D(9)/10*ly, "short window")
        big = 4*b*lb+ln(1+3*b*Y)-3*ly
        need(big <= -D(3)/2*ly, "large smooth part")
        need((ln(30)+(4*b+2)*lb).exp()+big.exp() <= lU.exp(), "harmonic total U")
        # pair graph
        m = 100*ly+1
        third = -ly/3
        loss = 2*((lU-2*ly).exp()+(-D(3)/2*ly).exp())+(1+4*m*lU.exp())*(-Y).exp()
        need(loss <= third.exp()/100, "graph deletions")
        need(100*ly*LN2 > ln(2*m)+5*ly+1 and ln(2*m)+5*ly <= Y/b, "matching")
        ell = 32*b
        excl = 16*b*ell*(lU-lz).exp()+((64*b+4)*lb-D(9)/10*ly).exp()
        need(excl <= third.exp()/8, "walk exclusions")
        need(1+16*b*ell <= b**4, "divisor candidates")
        need(F(ell, 8*b) == 4, "z^l=k^4")
        upper = (Y+3*ell*ly+16*b*ell*ln(ell)+4*ell*lb+ln(1+2*ell*Y)+2*ell*ly-4*Y)
        need(upper < ell*(third-ln(8)), "walk contradiction")
        # sampling. Five cost sources, 4^b patterns, O(Y) bands.
        cost = ((lU+third).exp()+(lU-2*ly).exp()+(-D(3)/2*ly).exp()
                + (ln(30)+(4*b+2)*lb-D(9)/10*ly).exp()
                # at most 2Y bands, each 200b^3U(R^-1+DR/k), R>=Y^2/2, D<=k/Y^5
                + (ln(1200)+3*lb+lU-ly).exp())
        need(b*ln(4)+cost.ln() <= -D(3)/10*ly, "normalized cost")
        need(ln(2)+b*ln(2*(b+1))+20*b*lb <= ly/20, "packing loss")
        need(b*lb+b*(Y+20*lb) <= 3*b*Y, "minors at most X")
        need(ln(3)+9*b*Y <= 10*b*Y, "Bezout coefficients")
        # avoidance at the extreme lambda=b/10, everything relative to exp(-lambda)
        lam = B/10
        tau = 2*b*(PI/2).ln()+(1-2*b)*(ln(2)+18*lb)-ln(2*b-1)
        need(tau < -10*b*lb, "kernel tail")
        need(ln(lam)+tau+lam < -b, "bad shifts")
        kq = lam+2/B
        need(kq <= B/9, "enlarged arcs")
        need(-ly/4+kq+lam < -b, "moment error")
        need(b*(1+ln(kq/b))+lam < -b, "Bonferroni tail")


def chebyshev():
    n = 4000
    sieve = [False, False]+[True]*(n-1)
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            for q in range(p*p, n+1, p):
                sieve[q] = False
    primes = [p for p in range(n+1) if sieve[p]]
    count = 0
    for x in range(2, n+1):
        count += sieve[x]
        need(count*D(x).ln() <= 4*x, "Chebyshev")
    # product trick for rough reciprocals, exactly
    harmonic = [F(0)]
    for i in range(1, 1001):
        harmonic.append(harmonic[-1]+F(1, i))
    for z in (3, 5, 10):
        rough = [m for m in range(1, 1000//z+1) if all(m % p for p in primes if p <= z)]
        need(sum(F(1, m) for m in rough)*harmonic[z] <= harmonic[1000], "rough sum")
    return primes


# --------------------------------------------------------------- B_h lemmas
def is_bh(v, h):
    seen = set()
    for c in combinations_with_repetition(v, h):
        s = sum(c)
        if s in seen:
            return False
        seen.add(s)
    return True


def combinations_with_repetition(v, h):
    if h == 0:
        yield ()
        return
    for i, x in enumerate(v):
        for rest in combinations_with_repetition(v[i:], h-1):
            yield (x,)+rest


def greedy_bh(k, h):
    v = []
    x = 0
    while len(v) < k:
        x += 1
        if is_bh(v+[x], h):
            v.append(x)
    return v


def counting_lemma():
    """The pigeonhole count on real B_h sets, with denominators f varying by speed."""
    for k, h in ((6, 3), (5, 4), (4, 6)):
        v = greedy_bh(k, h)
        for a in (1, 2, 3):
            for m in (1, 2):
                for anchors in combinations(v, m):
                    C, top = 3, 4
                    reps = {}
                    for f in range(1, top+1):
                        for c in product(range(-C, C+1), repeat=m):
                            s = sum(x*y for x, y in zip(c, anchors))
                            if s > 0 and s % (a*f) == 0 and s//(a*f) in v:
                                reps.setdefault(s//(a*f), f)
                    t = len(reps)
                    for n in range(1, h+1):
                        if t*n > h:
                            continue
                        cosets = 1
                        for f in reps.values():
                            cosets *= f
                        states = (t*n+1)*(2*t*n*C+3)**m*cosets
                        need((n+1)**t <= states, "counting lemma")
    # Negative control. Without B_h the same relation is satisfied by every speed.
    v = list(range(1, 200))
    t = sum(any(w == c for c in range(201)) for w in v)      # anchor 1, f=1
    need(t == 199 and 2**t > (t+1)*(2*t*200+3), "needs B_h")


# --------------------------------------------------------------------- WALK
def walk_valuations():
    base = (7, 11, 13)                # the primes above z
    rough = [n for n in range(1, 200) if n == 1 or strip(n, base) == 1]
    steps = [(c, a) for c in rough for a in rough if gcd(c, a) == 1]
    good = bad1 = bad2 = 0
    for path in product(steps, repeat=3):
        num = den = 1
        first = second = True
        for c, a in path:
            first = first and gcd(a, num) == 1
            second = second and den % c != 0
            num *= c
            den *= a
        g = gcd(num, den)
        omega = sum(valuation(num//g, p) for p in base)
        if first and second:
            need(omega >= 3, "one protected prime per step")
            good += 1
        elif first:
            bad1 += omega < 3
        elif second:
            bad2 += omega < 3
    need(good > 1000 and bad1 > 0 and bad2 > 0, "both walk exclusions are needed")
    return good


def strip(n, primes):
    for p in primes:
        while n % p == 0:
            n //= p
    return n


def valuation(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


# ---------------------------------------------------------------- RELATIONS
def det(m):
    if not m:
        return 1
    return sum((-1)**j*m[0][j]*det([r[:j]+r[j+1:] for r in m[1:]])
               for j in range(len(m)) if m[0][j])


def plucker(v, h):
    """Rank, primitive Pluecker vector and count of box relations of the tuple v."""
    s = len(v)
    box = [c for c in product(range(-h, h+1), repeat=s) if sum(x*y for x, y in zip(c, v)) == 0]
    rows = []
    for c in box:
        trial = rows+[c]
        if any(det([[r[i] for i in p] for r in trial]) for p in combinations(range(s), len(trial))):
            rows = trial
        if len(rows) == s-1:
            break
    r = len(rows)
    minors = {p: det([[x[i] for i in p] for x in rows]) for p in combinations(range(s), r)}
    g = 0
    for x in minors.values():
        g = gcd(g, x)
    return r, {p: x//g for p, x in minors.items()} if r else {}, len(box), g


def oriented(minors, cols):
    """Minor with columns in the given order."""
    order = sorted(cols)
    sign = 1
    c = list(cols)
    for i in range(len(c)):
        for j in range(i):
            if c[j] > c[i]:
                sign = -sign
    return sign*minors.get(tuple(order), 0)


def relation_lattices():
    tested = saturated = 0
    for v, h, s in ((greedy_bh(6, 2), 3, 3), (greedy_bh(6, 3), 4, 3), (list(range(1, 8)), 2, 4)):
        for t in permutations(v, s) if s == 3 else combinations(v, s):
            r, minors, count, g = plucker(t, h)
            if not r:
                need(count == 1, "rank zero")
                continue
            need(1 <= r <= s-1, "rank range")
            top = max(abs(x) for x in minors.values())
            need(top <= factorial(r)*h**r, "minor size")
            need(count*top <= (2*(r+1)*h)**r, "packing")
            saturated += g > 1
            for p, n in minors.items():
                if not n:
                    continue
                for i in range(r):
                    rhs = 0
                    active = []
                    for q in range(s):
                        if q in p:
                            continue
                        e = oriented(minors, p[:i]+(q,)+p[i+1:])
                        rhs -= e*t[q]
                        if e:
                            active.append((q, e))
                    need(n*t[p[i]] == rhs, "Cramer")
                    need(active, "some exchange is active")
                    if len(active) == 1 and abs(n) == top:
                        ratio = F(t[p[i]], t[active[0][0]])
                        need(n % ratio.denominator == 0
                             and ratio.numerator <= abs(n), "single exchange ratio")
            tested += 1
    need(tested > 100 and saturated > 50, "lattice coverage")
    return tested, saturated


def bezout_and_smooth():
    for ns in ((12, 21, 28), (30, 42, 70, 105), (6, 10, 15)):
        x = max(ns)
        g, mult = ns[0], [1]
        for n in ns[1:]:
            a, b, c, d = 1, 0, 0, 1
            p, q = g, n
            while q:
                k = p//q
                p, q, a, b, c, d = q, p-k*q, c, d, a-k*c, b-k*d
            mult = [a*m for m in mult]+[b]
            g = p
        rest = [m % ns[0] for m in mult[1:]]
        lead, rem = divmod(g-sum(m*n for m, n in zip(rest, ns[1:])), ns[0])
        need(rem == 0 and abs(lead) <= 1+x*x, "Bezout first multiplier")
        need(x*(abs(lead)+sum(rest)) <= 3*x**3, "Bezout coefficients")


def second_moment():
    """The sampling inequality with true relation weights, exact expectation."""
    v = [1, 2, 3, 5, 7]
    k, h, R = len(v), 3, 2
    weight = {}
    exchange = Counter()
    for t in permutations(v, 3):
        r, minors, _, _ = plucker(t, h)
        if r != 1:
            continue
        n = [abs(minors.get((i,), 0)) for i in range(3)]
        for i in range(3):
            if n[i]:
                exchange[i, t[:i]+t[i+1:]] += F(1, n[i])
        if n[0] == max(n) and n[1] and n[2]:
            weight[t] = F(1, n[0])
    need(weight, "sampling nonvacuous")
    U = max(exchange.values())
    mass = square = whole = F(0)
    support = 0
    for a1, a2, b1, b2 in product(v, repeat=4):
        W = Counter()
        for x in v:
            for a in (a1, a2):
                for b in (b1, b2):
                    W[x] += weight.get((x, a, b), 0)
        total = sum(W.values())
        mass += total
        whole += total**2
        square += sum(w*w for w in W.values())
        support = max(support, sum(w > 0 for w in W.values()))
    size = k**4
    mass, square, whole = mass/size, square/size, whole/size
    need(mass == R*R*sum(weight.values())/k**2, "mean identity")
    need(square <= (max(weight.values())+R**2*U/k)*mass, "overlap estimate")
    need(mass**2 <= whole <= support*square, "Cauchy over pivots")


# -------------------------------------------------------------------- AVOID
def avoidance_steps():
    for b, J in ((1, 5), (2, 4), (3, 4)):
        g = [1]
        for _ in range(2*b):
            new = [0]*(len(g)+J-1)
            for i, x in enumerate(g):
                for j in range(J):
                    new[i+j] += x
            g = new
        mid = len(g)//2
        need(mid == b*(J-1) and max(g) == g[mid] and min(g) >= 0, "kernel coefficients")
        need(D(g[mid])*J >= D(J)**(2*b)*(2/PI)**(2*b), "kernel mass")
    for n in range(1, 12):
        for j in range(12):
            need(sum((-1)**i*comb(n, i) for i in range(j+1)) == (-1)**j*comb(n-1, j), "Pascal")
    # Shift sandwich on a finite circle with arbitrary phases, exactly.
    Q = 48
    for v, phase in (((1, 5), (0, 0)), ((2, 3), (7, 31)), ((1, 4), (11, 5))):
        q, a = 3, 1                       # hit iff distance <= 3, enlarge or shrink by 1
        law = {-7: F(1, 16), -1: F(1, 8), 0: F(5, 8), 1: F(1, 8), 9: F(1, 16)}
        tau = sum(p for s, p in law.items() if abs(s) > a)
        near = lambda x, w: dist(x, Q) <= w
        p0 = F(sum(not any(near(x*t-f, q) for x, f in zip(v, phase)) for t in range(Q)), Q)
        for sgn in (1, -1):
            w = q+sgn*a
            avg = F(0)
            for s1, s2 in product(law, repeat=2):
                shifts = (s1, s2)
                miss = sum(not any(near(x*t-f-s, w) for x, f, s in zip(v, phase, shifts))
                           for t in range(Q))
                avg += law[s1]*law[s2]*F(miss, Q)
            if sgn == 1:
                need(avg-2*tau*F(2*q+1, Q) <= p0, "lower sandwich")
            else:
                need(p0 <= avg+2*tau*F(2*w+1, Q), "upper sandwich")
    # Products of trigonometric polynomials: the time mean is the relation sum.
    poly = {0: 6, 1: 4, -1: 4, 2: 1, -2: 1}
    for v in ((1, 2, 3), (1, 3, 9), (2, 3, 7)):
        acc = {0: 1}
        for x in v:
            nxt = Counter()
            for e, c in acc.items():
                for f, d in poly.items():
                    nxt[e+f*x] += c*d
            acc = nxt
        rel = [c for c in product(poly, repeat=3) if sum(x*y for x, y in zip(c, v)) == 0]
        need(acc[0] == sum(poly[a]*poly[b]*poly[c] for a, b, c in rel), "orthogonality")
        need(acc[0]-6**3 <= 6**3*(len(rel)-1), "coefficients at most the mean")
    # Exact avoidance of a dissociated set against the independent value.
    v = (1, 40, 1601)
    for lam in (1, 2):
        r = F(lam, 2*len(v))
        need(abs(avoid_measure(v, r)-(1-2*r)**3) <= F(1, 10), "independent comparison")


def avoid_measure(v, r):
    cuts = {F(0), F(1)}
    for x in v:
        for j in range(x+1):
            for s in (-r, r):
                c = (j+s)/x
                if 0 <= c <= 1:
                    cuts.add(c)
    cuts = sorted(cuts)
    total = F(0)
    for lo, hi in zip(cuts, cuts[1:]):
        m = (lo+hi)/2
        if all(F(dist(x*m.numerator, m.denominator), m.denominator) > r for x in v):
            total += hi-lo
    return total


# --------------------------------------------------------- field constructions
def field(p, m):
    """Powers of a root of a primitive polynomial over F_p."""
    size = p**m-1
    for low in product(range(p), repeat=m):
        if low[0] == 0:
            continue
        x = (1,)+(0,)*(m-1)
        powers = [x]
        for _ in range(size):
            top = x[-1]
            x = tuple((u-top*w) % p for u, w in zip((0,)+x[:-1], low))
            if x == powers[0]:
                break
            powers.append(x)
        if len(powers) == size:
            return powers, {y: i for i, y in enumerate(powers)}
    raise RuntimeError("no primitive polynomial")


def algebraic(p, e, degree):
    """Bose-Chowla logs (degree 2) or a Singer set (degree 3) over F_q, q=p^e."""
    q = p**e
    powers, log = field(p, e*degree)
    step = len(powers)//(q-1)
    scalars = [(0,)*(e*degree)]+[powers[i*step] for i in range(q-1)]
    M = q*q-1 if degree == 2 else q*q+q+1
    root = powers[1]
    vals = [log[tuple((a+b) % p for a, b in zip(root, c))] % M for c in scalars]
    if degree == 3:
        vals.append(0)
    return M, sorted(x or M for x in vals)


def ruzsa(p, g):
    M = p*(p-1)
    return M, sorted((i*p-(p-1)*pow(g, i, p)) % M or M for i in range(p-1))


def primitive_roots(p):
    return [g for g in range(1, p) if len({pow(g, i, p) for i in range(p-1)}) == p-1]


def cyclic_sidon(M, v):
    return len({(x-y) % M for x in v for y in v if x != y}) == len(v)*(len(v)-1)


def lift(M, v, unit=1, shift=0):
    return sorted((unit*x+shift-1) % M+1 for x in v)


def exact_max(v, extra=False):
    dens = {x+y for x in v for y in v}
    if extra:
        dens |= {abs(x-y) for x in v for y in v if x != y}
    best, when = F(-1), F(0)
    for d in sorted(dens):
        for j in range(1, d//2+1):
            c = F(min(dist(x*j, d) for x in v), d)
            if c > best or c == best and F(j, d) < when:
                best, when = c, F(j, d)
    return best, when


# ------------------------------------------------------------------- SUMSET
def cos_sin(x):
    out = []
    for start in (0, 1):
        term, total, n = (D(1), D(0), 0) if start == 0 else (x, D(0), 1)
        while abs(term) > D(10)**-45:
            total += term
            term = -term*x*x/((n+1)*(n+2))
            n += 2
        out.append(total)
    return out


def bias(M, v):
    """Fifty digit value of eta, all r included."""
    table = [cos_sin(2*PI*i/M-(2*PI if 2*i > M else 0)) for i in range(M)]
    best = D(0)
    for r in range(1, M):
        c = sum(table[r*x % M][0] for x in v)
        s = sum(table[r*x % M][1] for x in v)
        best = max(best, c*c+s*s)
    return best.sqrt()/len(v)


def sumset_one(M, v, times):
    eta = bias(M, v)
    tiny = D(10)**-30
    k = len(v)
    for j, d in times:
        c = min(dist(x*j, d) for x in v)       # clearance c/d
        A = [x for x in range(1, M//2+1) if 2*dist(x*j, d) < c]
        n = len(A)
        need(8*d*n >= c*M-4*d, "tent count")
        need(not {x+y for x in A for y in A} & set(v), "A+A misses V")
        need(all(x+y <= M for x in A for y in A), "no wraparound")
        need(n*(1+eta) <= eta*M+tiny, "spectral bound")
        need(D(c)/d <= 8*eta/(1+eta)+D(4)/M+tiny, "SUMSET at a time")
    return k, eta


def sumset():
    checked = 0
    for M in range(2, 9):
        times = [(j, d) for d in range(2, 2*M+2) for j in range(1, d)]
        for size in range(1, M+1):
            for v in combinations(range(1, M+1), size):
                sumset_one(M, v, times)
                checked += 1
    # Structured sets, all r (composite M included), translates and dilations.
    sets = [algebraic(3, 1, 3), algebraic(2, 2, 3), algebraic(5, 1, 3), algebraic(3, 1, 2),
            algebraic(2, 2, 2), algebraic(5, 1, 2), ruzsa(5, 2), ruzsa(7, 3)]
    for M, v in sets:
        unit = next(u for u in range(2, M) if gcd(u, M) == 1)
        for w in (v, lift(M, v, unit, 1), lift(M, v, 1, M-v[0])):
            times = [(j, d) for d in (M, M+1, 2*M-1, w[0]+w[-1]) for j in range(1, d, 3)]
            k, eta = sumset_one(M, w, times)
            missing = M-1-k*(k-1)
            need((k*eta)**2 <= k-1+missing+D(10)**-25, "Sidon square bound")
    for q in (2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17):
        need((q*q+q+1)-1-(q+1)*q+q == q, "Singer square is q")
        need(q-1+(q*q-2)-q*(q-1) == 2*q-3, "Bose square bound")
    for p in (3, 5, 7, 1009):
        need(p-2+p*(p-1)-1-(p-1)*(p-2) == 3*p-5, "Ruzsa square bound")
    # First scale at which the bound beats the trivial 1/2: Ruzsa, p=1009.
    eta = D(3*1009-5).sqrt()/1008
    need(8*eta/(1+eta)+D(4)/(1009*1008) < D(1)/2, "nontrivial at p=1009")
    # Negative control: allowing A up to M breaks A+A disjoint from V cyclically.
    M, v = 7, (1, 2, 4)
    j, d = 1, 3
    c = min(dist(x*j, d) for x in v)
    A = [x for x in range(1, M+1) if 2*dist(x*j, d) < c]
    need({(x+y-1) % M+1 for x in A for y in A} & set(v), "half interval is needed")
    return checked


# --------------------------------------------------------------------- CUTS
def bad_cuts(M, v):
    """Cuts with no reciprocal witness 2<=q<k, straight from the lifted speeds."""
    k = len(v)
    alive = bytearray([1])*M
    for q in range(2, k):
        hit = bytearray(M)
        for s in v:
            for x in range(q, M+1, q):
                hit[(s-x) % M] = 1
        for c in range(M):
            if not hit[c]:
                alive[c] = 0
    return sum(alive)


def cuts():
    report = []
    for p, g in ((5, 2), (11, 2), (23, 5), (43, 3), (83, 2)):
        M, v = ruzsa(p, g)
        report.append(("Ruzsa", p, bad_cuts(M, v), M))
    for p, e in ((5, 1), (3, 2), (13, 1)):
        M, v = algebraic(p, e, 3)
        report.append(("Singer", p**e, bad_cuts(M, v), M))
    # Direct definition for a small modulus, including the representative M of 0.
    for M, v in (ruzsa(5, 2), algebraic(5, 1, 3), (7, [1, 2, 5, 7])):
        k = len(v)
        slow = 0
        for c in range(M):
            w = lift(M, v, 1, -c)
            need(min(w) >= 1 and max(w) <= M, "positive lift")
            good = [q for q in range(2, k) if all(x % q for x in w)]
            slow += not good
            for q in good:
                need(k*min(dist(x, q) for x in w) > q, "clearance 1/q>1/k")
            for q in range(2, k):
                X = sum((c+j*q) % M in {x % M for x in v} for j in range(1, M//q+1))
                need((X == 0) == (q in good), "window criterion")
        need(slow == bad_cuts(M, v), "two implementations")
    # Gap accounting for the final contradiction, every start and u.
    for M, v in (ruzsa(11, 2), algebraic(7, 1, 3), (7, [1, 2, 5, 7]), (18, [1, 2, 5, 10, 12, 18][:5])):
        S = {x % M for x in v}
        k = len(S)
        for q in range(2, k):
            ell = M//q
            X = [sum((c+j*q) % M in S for j in range(1, ell+1)) for c in range(M)]
            E = [x == 0 for x in X]
            need(sum(E[c] != E[(c+q) % M] for c in range(M)) <= 2*k, "variation")
            need(sum(X) == k*ell, "mean")
            period = M//gcd(M, q)
            if M % q == 0:
                need(period == ell < 2*ell, "period control: q dividing M must be excluded")
                continue
            need(period*q >= 2*M, "period")
            gap = {}
            for s in S:
                g = 1
                while (s+g*q) % M not in S:
                    g += 1
                gap[s] = g
            for u in range(1, ell):
                need(sum(abs(g-ell) <= u for g in gap.values()) <= 2*(2*u+1), "near gaps")
                cost = Counter()
                for s, g in gap.items():
                    for j in range(1, u+1):
                        if g > ell+u:
                            cost[(s+j*q) % M] += 1
                        elif g < ell-u:
                            cost[(s-j*q) % M] += 1
                need(all(m <= 2*abs(X[c]-1) for c, m in cost.items()), "cut multiplicity")
    # The factor two for modular differences is attained by an ordinary Sidon set.
    v = [1, 2, 5, 7]
    need(len({x-y for x in v for y in v if x != y}) == 12, "ordinary Sidon")
    need(max(Counter((x-y) % 7 for x in v for y in v if x != y).values()) == 2, "attained")
    need([(x+2) % 7 in {y % 7 for y in v} for x in (5, 7)] == [True, True], "equal gaps")
    # constants of the contradiction with beta=1 units
    need(1-F(1, 16)-F(4, 100)-2*F(1, 16) >= F(1, 2), "lower constant")
    need(2*F(1, 100)+2*F(1, 100) < F(1, 4), "upper constant")
    for num in range(1, 25):
        d = F(num, 100)
        need(1/(1-d)-1 <= 2*d, "window mean")
    # divisor bound used to discard q | M
    for n in range(1, 3000):
        need(sum(n % i == 0 for i in range(1, n+1))**3 <= 64*n, "divisor bound")
    return report


# ----------------------------------------------------------------- RESIDUES
def shifted_time(M, w, N):
    """None unless the hypotheses of the alternative statement hold."""
    cls = {x % N: x for x in w}
    if len(cls) != N-1 or len(w) != N-1:
        return None
    r = (set(range(N))-set(cls)).pop()
    if gcd(r, N) != 1 or 2*cls[0] <= M or cls[2*r % N] >= cls[0]:
        return None
    return F(-pow(r, -1, N) % N, N)+(1+F(1, 2*M))/(N*cls[0])


def strict_at(w, t, bound):
    return all(F(dist(x*t.numerator, t.denominator), t.denominator) > bound for x in w)


def residues(primes):
    canon = 0
    for p in primes:
        if not 3 <= p <= 61:
            continue
        for g in primitive_roots(p):
            M, v = ruzsa(p, g)
            need(all(x % p == pow(g, x, p) for x in v), "Ruzsa congruence")
            need(cyclic_sidon(M, v), "Ruzsa Sidon")
            need(sorted(x % p for x in v) == list(range(1, p)), "Ruzsa classes")
            need(M not in v and min(dist(x, p) for x in v) == 1, "Ruzsa 1/N")
            canon += 1
    powers = [(2, 1), (3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2), (11, 1), (13, 1), (2, 4),
              (17, 1), (19, 1), (23, 1), (5, 2), (3, 3), (29, 1), (31, 1), (2, 5)]
    for p, e in powers:
        q = p**e
        M, v = algebraic(p, e, 2)
        need(len(v) == q and cyclic_sidon(M, v), "Bose Sidon")
        need(sorted(x % (q+1) for x in v) == list(range(1, q+1)), "Bose classes")
        need(M not in v and min(dist(x, q+1) for x in v) == 1, "Bose 1/N")
        canon += 1
        if q <= 13:
            M, v = algebraic(p, e, 3)
            need(len(v) == q+1 and cyclic_sidon(M, v) and M-1 == q*(q+1), "Singer perfect")
    applied = total = 0
    small = [ruzsa(3, 2), ruzsa(5, 2), ruzsa(5, 3), ruzsa(7, 3), ruzsa(11, 2)]
    small += [algebraic(*x) for x in ((2, 1, 2), (3, 1, 2), (2, 2, 2), (5, 1, 2), (7, 1, 2), (2, 3, 2), (3, 2, 2))]
    for M, v in small:
        N = len(v)+1
        for unit in range(1, M+1):
            if gcd(unit, M) != 1:
                continue
            for shift in range(M):
                w = lift(M, v, unit, shift)
                total += 1
                if shift % N == 0:
                    need(min(dist(x, N) for x in w) == 1, "dilate and N-translate")
                t = shifted_time(M, w, N)
                if t is not None:
                    need(strict_at(w, t, F(1, N)), "shifted time")
                    applied += 1
    # All abstract systems at small height, Sidon or not, and both hypotheses needed.
    fail_half = fail_order = generic = 0
    for N in (3, 4, 5):
        for M in range(N-1, 13):
            for w in combinations(range(1, M+1), N-1):
                t = shifted_time(M, w, N)
                if t is not None:
                    need(strict_at(w, t, F(1, N)), "abstract system")
                    generic += 1
                    continue
                cls = {x % N: x for x in w}
                if len(cls) != N-1 or 0 not in cls:
                    continue
                r = (set(range(N))-set(cls)).pop()
                if gcd(r, N) != 1:
                    continue
                t = F(-pow(r, -1, N) % N, N)+(1+F(1, 2*M))/(N*cls[0])
                if not strict_at(w, t, F(1, N)):
                    fail_half += 2*cls[0] <= M and cls[2*r % N] < cls[0]
                    fail_order += 2*cls[0] > M and cls[2*r % N] > cls[0]
    need(generic > 50 and fail_order > 0 and fail_half > 0, "both hypotheses are needed")
    need(applied > 0, "alternative case nonvacuous")
    for M, w, t in ((9, (2, 4, 9), F(91, 288)), (6, (1, 4, 6), F(61, 192))):
        need(shifted_time(M, w, 4) is None and not strict_at(w, t, F(1, 4)), "named control")
        need(t == F(1, 4)+(1+F(1, 2*M))/16 and exact_max(w)[0] > F(1, 4), "control time")
    return canon, applied, total, generic, fail_half, fail_order


# ---------------------------------------------------------------- RELATION COUNTS
def triple_count(t, h):
    """Loop over the coefficient of the largest speed and walk the solution line."""
    x, y, z = sorted(t)
    g = gcd(x, y)
    X, Y = x//g, y//g
    inv = pow(X, -1, Y) if Y > 1 else 0
    total = 0
    for c in range(-h, h+1):
        if c*z % g:
            continue
        rhs = -c*z//g                         # aX+bY=rhs
        a0 = rhs*inv % Y if Y > 1 else 0
        b0 = (rhs-a0*X)//Y
        # a=a0+sY, b=b0-sX
        lo = max(-((h+a0)//Y), -((h-b0)//X))
        hi = min((h-a0)//Y, (b0+h)//X)
        total += max(0, hi-lo+1)
    return total-1


def relation_barrier():
    for h in (2, 4, 6):
        pts = sum(h <= 2*(a+b) <= 3*h for a in range(h+1) for b in range(h+1))
        need(pts == F(3*h*h, 4)+F(3*h, 2)+1, "hexagon")
        for t in combinations(range(1, 12), 3):
            slow = sum((a*t[0]+b*t[1]) % t[2] == 0 and abs(a*t[0]+b*t[1]) <= h*t[2]
                       for a in range(-h, h+1) for b in range(-h, h+1))-1
            need(slow == triple_count(t, h), "two relation counts")
            need(slow >= 2*(-(-pts//t[2])-1), "per triple bound")
    for k in range(3, 60):
        for c, first, sidon in ((400, 239998, 359998), (2000, 5999998, 8999998)):
            H = c*(k+1)
            lead = F(3*H*H, 4)/(k+1)**2
            need(2*lead-2 == first and 3*lead-2 == sidon, "asymptotic constants")
        # explicit nonasymptotic range of the obstruction
        w = 120000*(k+1)**2+600*(k+1)
        pts = 3*(400*(k+1))**2//4+600*(k+1)+1
        need(2*(-(-pts//w)-1) == 2 and 2*(-(-pts//(w+1))-1) == 0, "explicit height range")
    # Lower Riemann sums of the density 3s^2 against 1/s.
    for n in (10, 100, 1000):
        low = sum((F(i+1, n)**3-F(i, n)**3)*F(n, i+1) for i in range(n))
        need(F(3, 2)-F(3, n) < low < F(3, 2), "mean of M/w")
    rows = (("Singer", 31, (6, 8, 9, 14, 26, 30), F(2068706), F(3, 10), F(1, 20), (18, 11, 2)),
            ("Bose", 24, (2, 11, 15, 16, 18), F(7048797, 5), F(3, 11), F(5, 33), (18, 6, 0)),
            ("Ruzsa", 20, (3, 14, 16, 17), F(1811309, 2), F(3, 10), F(1, 10), (15, 5, 0)))
    for name, M, v, mean, best, when, hist in rows:
        k = len(v)
        need(cyclic_sidon(M, v), "table Sidon")
        got = F(sum(triple_count(t, 400*(k+1)) for t in combinations(v, 3)), comb(k, 3))
        need(got == mean, "table mean")
        need(exact_max(v) == exact_max(v, True) == (best, when), "table maximum")
        need(best > F(1, k) and not [q for q in range(2, k) if all(x % q for x in v)], "table row")
        wins = Counter(sum(all(x % q for x in lift(M, v, 1, -c)) for q in range(2, k)) for c in range(M))
        need(tuple(wins[i] for i in range(3)) == hist and sum(hist) == M, "table histogram")
        need(bad_cuts(M, v) == hist[0], "table failures")
        need(got > F(1, 30), "1/30 test fails")
    # Each row belongs to the named family up to translation and dilation.
    for (M, v), row in zip((algebraic(5, 1, 3), algebraic(5, 1, 2), ruzsa(5, 2)), rows):
        orbit = {tuple(lift(M, v, u, s)) for u in range(1, M) if gcd(u, M) == 1 for s in range(M)}
        need(row[1] == M and row[2] in orbit, "family membership")
    need(all(7*min(dist(x*j, 31) for x in rows[0][2]) < 31 for j in range(31)), "grid at 1/7")


def dissociation_examples():
    for v, sidon, dissociated in (((2, 5, 7), True, False), ((2, 3, 4), False, True)):
        need(is_bh(v, 2) == sidon, "Sidon status")
        free = all(any(c) == 0 or sum(x*y for x, y in zip(c, v)) for c in product((-1, 0, 1), repeat=3))
        need(free == dissociated, "dissociation status")


def small_singer():
    """Least exact maximum over all translates and unit dilations, not a proof."""
    out = []
    for p, e in ((2, 1), (3, 1), (2, 2), (5, 1)):
        M, v = algebraic(p, e, 3)
        sets = {tuple(lift(M, v, u, s)) for u in range(1, M) if gcd(u, M) == 1 for s in range(M)}
        low = min(exact_max(w)[0] for w in sets)
        out.append((p**e, len(sets), low, low > F(1, len(v)+1)))
    return out


def main():
    parameter_regime()
    primes = chebyshev()
    counting_lemma()
    print("walk sequences", walk_valuations())
    print("relation lattices, nonsaturated spans", *relation_lattices())
    bezout_and_smooth()
    second_moment()
    avoidance_steps()
    print("sumset subsets", sumset())
    for name, q, bad, M in cuts():
        print("cuts", name, q, "without reciprocal witness", bad, "of", M)
    print("residues canonical, applied, total, abstract, controls", *residues(primes))
    relation_barrier()
    dissociation_examples()
    for row in small_singer():
        print("Singer q, orbit, least maximum, strict", *row)
    print("All referee checks passed")


if __name__ == "__main__":
    main()
