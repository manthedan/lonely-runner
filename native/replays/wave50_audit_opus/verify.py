"""Independent exact replay for the Wave 50A audit (int and Fraction only, no division operator)."""
from fractions import Fraction as F
from itertools import combinations, permutations, product


def check(condition, label):
    if not condition:
        raise ArithmeticError("failed: " + label)


# ---------- exact arrival by residues (no interval sorting) ----------

def step(speeds, D, n, v):
    """At time n/(D*v): a blocking right endpoint, or None if feasible."""
    period = D*v
    for w in speeds:
        q, r = divmod(w*n, period)
        if r < v:
            return D*q+1, w
        if r > period-v:
            return D*q+D+1, w
    return None


def arrival(speeds, D, cap=10**6):
    n, v = 1, min(speeds)
    for _ in range(cap):
        move = step(speeds, D, n, v)
        if move is None:
            return F(n, D*v)
        check(move[0]*v > n*move[1], "strict jump")
        n, v = move
    raise ArithmeticError("no arrival found")


def norm(x):
    r = x % 1
    return min(r, 1-r)


def contacts(speeds, D, t):
    """Rising and falling contact indices at a feasible time, or None."""
    if any(norm(v*t) < F(1, D) for v in speeds):
        return None
    return ([i for i, v in enumerate(speeds) if v*t % 1 == F(1, D)],
            [i for i, v in enumerate(speeds) if v*t % 1 == F(D-1, D)])


def peaks(speeds, D):
    times = sorted({F(D*m+1, D*v) for v in speeds for m in range(v)})
    return [(t, c) for t in times for c in [contacts(speeds, D, t)] if c is not None]


# ---------- FOUR and FIVE ----------

def closure(edges, k):
    """Floyd-Warshall from scratch on strict upper bounds of v_i over v_j."""
    A = [[edges.get((i, j)) for j in range(k)] for i in range(k)]
    for m in range(k):
        for i in range(k):
            x = A[i][m]
            if x is None:
                continue
            for j in range(k):
                y = A[m][j]
                if y is not None and (A[i][j] is None or x*y < A[i][j]):
                    A[i][j] = x*y
    if any(A[i][i] is not None and A[i][i] <= 1 for i in range(k)):
        return None
    return A


def search(bounds):
    """Supremal chain endpoint in slowest laps, all speeds jumping, no index cap."""
    k = len(bounds)
    D = k+1
    edges = {(i, j): F(1) for i in range(k) for j in range(i+1, k)}
    for i in range(1, k):
        edges[(i, 0)] = F(bounds[i])
    stack = [(edges, closure(edges, k), 0, 1)]
    nodes, best = 0, F(1)
    while stack:
        edges, A, i, u = stack.pop()
        nodes += 1
        best = max(best, F(u) if i == 0 else u*A[0][i])
        for j in range(k):
            w = D+1
            while j != i and w-2 < u*A[j][i]:
                if w*A[i][j] > u:  # otherwise the endpoint cannot increase
                    new = dict(edges)
                    for key, q in (((i, j), F(u, w-2)), ((j, i), F(w, u))):
                        new[key] = min(q, new.get(key, q))
                    B = closure(new, k)
                    if B is not None:
                        stack.append((new, B, j, w))
                w += D
    return nodes, best*F(1, D)


def positive(pair, n0):
    """Affine a*n+b positive for every n>=n0."""
    a, b = pair
    return a >= 0 and a*n0+b > 0


def lin(p, x, q, y):
    return p*x[0]+q*y[0], p*x[1]+q*y[1]


def family(speeds, chain, D, n0, limit, samples):
    """Affine certificate for all n>=n0, plus direct residue replay."""
    k = len(speeds)
    check(chain[0] == (1, 0), "start at the slowest right endpoint")
    check(all(u % D == 1 for u, _ in chain), "right endpoints")
    check(all(positive(lin(1, y, -1, x), n0) for x, y in zip(speeds, speeds[1:])), "order")
    for (u, i), (w, j) in zip(chain, chain[1:]):
        check(positive(lin(u, speeds[j], 2-w, speeds[i]), n0), "overlap")
        check(positive(lin(w, speeds[i], -u, speeds[j]), n0), "increase")
    u, j = chain[-1]
    for i in range(k):
        if i != j:
            low = u*speeds[i][0]//speeds[j][0]
            base = low-(low-1) % D
            check(positive(lin(u, speeds[i], -base, speeds[j]), n0), "clear below")
            check(positive(lin(base+D-2, speeds[j], -u, speeds[i]), n0), "clear above")
    check(F(u*speeds[0][0], D*speeds[j][0]) == limit, "limit")
    for n in samples:
        v = [a*n+b for a, b in speeds]
        lap = v[0]*arrival(v, D)
        check(lap == F(u*v[0], D*v[j]) and lap < limit, "sample arrival")


def tail():
    """Exact pieces of the reduction to ratios 8, 13, 32."""
    # Index M=2 uses a>=8. For M>=3 use a>5M-4, linear in M with positive slope.
    check(F(2, 3)*8-F(4, 5) >= 4, "gap indices at M=2")
    check(all(F(2, 3)*(5*M-4)-F(4, 5) >= 2*M for M in (3, 4)) and F(10, 3) > 2, "gap indices")
    check(F(2, 3)*F(27, 10) == F(9, 5) and F(2, 3)*6 > F(14, 5), "a full gap from 27/10")
    # linear forms c0+c1*h on the closed range of h, all strict bounds on z
    def holds(c0, c1, top):
        return c0 >= 0 and c0+c1*top >= 0
    top = F(5, 9)
    # Upper bound of z_P never exceeds twice the lower bound of z_M.
    check(holds(2*F(1, 3)-F(2, 3), F(-2, 5)+F(4, 5), top), "two flanks")
    check(holds(2*F(1, 5)-F(2, 5), F(-2, 5)+F(4, 5), top), "right endpoint class")
    check(holds(2*F(3, 5)-F(4, 5), F(-2, 5)+F(4, 5), top), "left endpoint class")
    check(1-F(4, 5)-F(1, 5)*top > 0, "no wrap")
    check(F(1, 5)+F(3, 5)*F(1, 3) > F(1, 3), "classes do not switch at h<=1/3")
    check(F(14, 45)+F(2, 5)+F(1, 5) < 1, "phase below one")
    check(F(14, 9)*8 < 13 and 4*8 == 32, "full-gap ratios")
    s = F(30, 13)
    check(F(4, 5*s)-F(1, 5) == F(2, 3)-F(6, 5*s) == F(11, 75), "short window")
    check(F(14, 15)*F(75, 11) < 7, "second ratio")
    # coarser independent grid, step 1/20, in five times lap time
    gap = None
    for i in range(20, 54):
        for j in range(i, 140):
            arcs = sorted((F(20*(5*m-1), c+1), F(20*(5*m+1), c)) for c in (i, j) for m in range(1, 8))
            right, widest = F(1), F(0)
            for lo, hi in arcs+[(F(10, 3), F(10, 3))]:
                widest = max(widest, min(lo, F(10, 3))-right)
                right = max(right, hi)
            gap = widest if gap is None else min(gap, widest)
    check(gap >= F(1, 16), "third ratio below 32")
    # contrapositive on integers, including large ratios and equality of ratios
    count = 0
    for p in (1, 2):
        for a, b, c in combinations(range(p+1, 46), 3):
            if a >= 8*p or b >= 13*p or c >= 32*p:
                count += 1
                check(3*p*arrival((p, a, b, c), 5) <= 2, "tail tuple")
    for a in (8, 20, 21, 25, 40, 100, 1000):
        for num in range(3, 21):
            b = F(num, 3)*a
            for c in (b+F(1, 7), F(3, 2)*b, 2*b, 3*b, 7*b):
                if b > a:
                    v = [int(42*x) for x in (1, a, b, c)]
                    if v[2] < v[3]:
                        count += 1
                        check(3*v[0]*arrival(v, 5) <= 2, "large ratio tuple")
    print("FOUR tail certificate, coarse grid gap", gap, "tail tuples", count)


def four():
    tail()
    nodes, best = search((1, 8, 13, 32))
    check((nodes, best) == (759, F(31, 45)), "four-speed search")
    family([(11, 0), (24, 1), (36, 1), (99, 1)],
           [(1, 0), (11, 3), (6, 2), (6, 1), (26, 3), (11, 2), (31, 3)],
           5, 2, F(31, 45), list(range(2, 40))+[10**6])
    top = max(v[0]*arrival(v, 5) for v in combinations(range(1, 25), 4))
    check(top < F(31, 45), "exhaustive four-speed box")
    print("FOUR", nodes, "nodes, supremum", best, "box [1,24] maximum", top)


def five():
    for ratio, expected in ((16, 3333), (20, None)):
        nodes, best = search((1,)+(ratio,)*4)
        check(best == F(95, 66) and expected in (None, nodes), "five-speed search")
        print("FIVE ratio below", ratio, nodes, "nodes, supremum", best)
    check(all(6*m+1 != F(6*95, 66) for m in range(3)), "slow endpoints miss the bound")
    family([(9139, 0), (20995, 1), (26455, 1), (34595, 2), (45695, 1)],
           [(1, 0), (7, 4), (7, 3), (7, 2), (7, 1), (13, 3), (19, 4), (13, 2), (19, 3),
            (7, 0), (37, 4), (19, 1), (25, 2)],
           6, 1, F(95, 66), list(range(1, 30))+[10**6])


# ---------- SIX ----------

def blocked(theta, classes):
    """Shifts j with theta+class*j/7 strictly inside radius 1/7."""
    return frozenset(j for j in range(7) if norm(theta+F(classes*j, 7)) < F(1, 7))


def partitions():
    phases = [F(j, 28) for j in range(28)]
    shifts = {e: {blocked(t, e) for t in phases} for e in (1, 2, 3)}
    need = frozenset((2, 3, 4, 5))
    found = {(e, f) for e in (1, 2, 3) for f in range(e, 4)
             if any(need <= x | y for x in shifts[e] for y in shifts[f])}
    check(found == {(1, 1), (1, 2), (3, 3)}, "outsider classes")
    for t in phases:
        both = {x for x in (blocked(t, 3), blocked(t, -3)) if x in ({2, 4}, {3, 5})}
        check(not both or F(1, 7) < norm(t) < F(2, 7), "phase band")
    for N in range(2, 400):
        far = sum(7*min(i, N-i) > N for i in range(N))
        band = sum(N < 7*min(i, N-i) < 2*N for i in range(N))
        check(2*far > N or (N == 2 and far == 1), "far proportion")
        check(2*band < N or (N == 4 and band == 2), "band proportion")
    check(F(5, 7)-F(2, 15) > F(1, 2) > F(2, 7)+F(2, 15), "large orders")


def join(left, right, need, size):
    """Pairs of masks whose union is need, by recursive bit splitting."""
    def rec(L, R, i):
        if not L or not R:
            return []
        if len(L)*len(R) <= 64 or i == size:
            return [(a, b) for a in L for b in R if a | b == need]
        if not need >> i & 1:
            return rec(L, R, i+1)
        L1, L0 = [a for a in L if a >> i & 1], [a for a in L if not a >> i & 1]
        R1, R0 = [b for b in R if b >> i & 1], [b for b in R if not b >> i & 1]
        return rec(L1, R1, i+1)+rec(L1, R0, i+1)+rec(L0, R1, i+1)
    return rec(sorted(left), sorted(right), 0)


def residues(s, types):
    """Blocking lifts modulo 7^(s+1) with first speed one, all unit times."""
    N = 7**(s+1)
    units = [m for m in range(1, N) if m % 7]

    def mask(v):
        return sum(1 << i for i, m in enumerate(units) if norm(F(v*m, N)) < F(1, 7))
    table = {e: {v: mask(v) for v in range(e, N, 7)} for e in set((1,)+types)}
    need = ((1 << len(units))-1) & ~table[1][1]

    def pairs(e, f):
        out = {}
        for x, a in table[e].items():
            for y, b in table[f].items():
                out.setdefault((a | b) & need, []).append((x, y))
        return out
    L, R = pairs(1, 1), pairs(*types)
    return [(1,)+p+q for a, b in join(L, R, need, len(units)) for p in L[a] for q in R[b]]


def digits(types, numerators):
    """Independent form of the box search: atoms of a common refinement, met in the middle."""
    cuts = sorted({F(j, l) for l in numerators for j in range(7*l+1)})

    def masks(e):
        out = set()
        for lo, hi in zip(cuts, cuts[1:]):
            x = (lo+hi)*F(1, 2)
            out.add(sum(1 << (7*a+b) for a, l in enumerate(numerators) for b in range(7)
                        if norm((l*x+e*b)*F(1, 7)) < F(1, 7)))
        return out
    size = 7*len(numerators)
    first = sum(1 << (7*a+b) for a in range(len(numerators)) for b in (0, 6))
    need = ((1 << size)-1) & ~first
    table = {e: masks(e) for e in set((1,)+types)}
    L = {(a | b) & need for a in table[1] for b in table[1]}
    R = {(a | b) & need for a in table[types[0]] for b in table[types[1]]}
    return len(cuts)-1, len(join(L, R, need, size))


def six():
    partitions()
    for types, stop, first_level in (((1, 1), 11, 0), ((1, 2), 6, 0), ((3, 3), 10, 12)):
        low = residues(1, types)
        check(len(low) == first_level, "lifts modulo 49")
        for v in low:
            free = [m for m in range(1, 49) if m % 7
                    and all(norm(F(x*m, 49)+(F(1, 2) if i > 2 else 0)) > F(1, 7)
                            for i, x in enumerate(v))]
            check(bool(free), "half shift escapes")
        check(not residues(2, types), "lifts modulo 343")
        atoms, left = digits(types, [l for l in range(1, stop+1) if l % 7])
        check(left == 0, "digit cover")
        print("SIX types", types, "mod 49:", len(low), "mod 343: 0, digit atoms", atoms, "covers", left)
    simple = 0
    for v in combinations(range(1, 13), 6):
        P = peaks(v, 7)
        check(bool(P), "six-speed feasibility")
        if all(R and D for _, (R, D) in P):
            check(any(len(R)+len(D) == 2 for _, (R, D) in P), "simple peak")
            simple += 1
    print("SIX tight tuples in [1,12]", simple)


# ---------- WINDOW, BOUND, DECIDE ----------

def ceil(x):
    return -(-x.numerator//x.denominator)


def window(j, D, gamma):
    b = gamma*F(1, 2)
    inverse = F(1)*b.denominator*F(1, b.numerator)
    B = ceil(16*j*inverse**(j+1))
    A = B**j
    for m in range(2, j+1):
        A *= m
    eps = F(1, 100*D*A**4)
    U = 400*D*A**4*inverse**j
    # Fourier budget and the perturbation inequalities
    check(U*eps == 4*inverse**j, "window length")
    check(2*j*inverse*F(1, B) <= F(1, 8)*b**j, "outside the box")
    check(F(1, 16)*b**(2*j) < F(1, 8)*b**j, "inside, off the span")
    check(A*eps < F(1, 2) and 2*A*A*eps <= F(1, 4*D*A), "strict direction")
    check(8*A*A*eps < F(1, D*A) <= 1-F(2, D), "moving contacts")
    check(4*A <= U, "peak time")
    return b, A, U


def multiply(p, q):
    out = [F(0)]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i+j] += x*y
    return out


def average(v, x, b, U):
    """Exact mean of the product of tents f(v_i t-x_i) against the triangle density."""
    marks = {-F(U), F(0), F(U)}
    for a, y in zip(v, x):
        for n in range(-int(a*U)-3, int(a*U)+4):
            marks |= {(y+n+e)*F(a.denominator, a.numerator) for e in (-b, F(0), b)}
    marks = sorted(t for t in marks if -U <= t <= U)
    total = F(0)
    for lo, hi in zip(marks, marks[1:]):
        mid = (lo+hi)*F(1, 2)
        sign = 1 if mid > 0 else -1
        poly = [F(1, U), F(-sign, U*U)]
        for a, y in zip(v, x):
            z = a*mid-y
            n = (z+F(1, 2)).numerator//(z+F(1, 2)).denominator
            if abs(z-n) >= b:
                poly = None
                break
            side = 1 if z > n else -1
            scale = F(b.denominator, b.numerator)
            poly = multiply(poly, [1+side*scale*(y+n), -side*scale*a])
        if poly:
            total += sum(c*F(1, e+1)*(hi**(e+1)-lo**(e+1)) for e, c in enumerate(poly))
    return total


def smoothing():
    # v is nearly orthogonal to (2,-1). On the plane complement the row helps.
    b, U, B = F(1, 7), 12, 1000
    v = (F(1), 2+F(1, 10**5))
    floor = b*b-F(4*7, 9*B)-F(1, 9)*F(10, 9)**2*F(1, U*U)
    check(floor > 0, "scaled budget, using pi>3")
    for tau in (F(0), F(1, 3), F(2, 5), F(3, 7)):
        check(average(v, (tau, 2*tau), b, U) >= floor, "point of the complement")
    check(average(v, (F(0), F(1, 2)), b, U) == 0, "a point off the complement can fail")
    for tau in (F(1, 4), F(1, 6)):
        value = average((F(1), F(2), F(3)), (tau, 2*tau, 3*tau), F(1, 4), 9)
        check(value >= F(1, 64)-F(1, 9*81), "three coordinates")


def protected():
    """Every order of a tight tuple with a simple peak keeps a feasible peak nearby."""
    q, seen = 10**7, 0
    for a in ((1, 2, 3), (1, 2, 3, 4), (1, 3, 4, 7), (1, 2, 3, 4, 5), (1, 3, 4, 5, 9), (1, 2, 3, 4, 5, 6)):
        D = len(a)+1
        P = peaks(a, D)
        check(all(R and S for _, (R, S) in P), "tight tuple")
        check(any(len(R)+len(S) == 2 for _, (R, S) in P), "simple peak present")
        for x in permutations(range(1, D)):
            good = [(u, min(x[i] for i in R)) for u, (R, S) in P
                    if max(x[j] for j in S) <= min(x[i] for i in R)]
            check(bool(good), "no destructive order")
            u, low = good[0]
            v = [c*(q+y) for c, y in zip(a, x)]
            check(contacts(v, D, u*F(1, q+low)) is not None, "translated peak")
            seen += 1
    return seen


def infinite_branch():
    """At radius 1/3 the order 1<2<4 on (1,2,4) is destructive."""
    P = peaks((1, 2, 4), 3)
    check(P == [(F(1, 3), ([0, 2], [1])), (F(2, 3), ([1], [0, 2]))], "contact pattern")
    check(all(max(S) > min(R) for _, (R, S) in P), "destructive order")
    laps = [(q+1)*arrival((q+1, 2*(q+2), 4*(q+3)), 3) for q in (50, 200, 800, 3200)]
    check(all(2*x < y for x, y in zip(laps, laps[1:])), "arrival diverges")
    # adjoining a common multiple of contact denominators turns equality into a deficit
    check(max(min(norm(F(v*m, 60)) for v in (1, 2)) for m in range(60)) == F(1, 3), "tight pair")
    check(not peaks((1, 2, 3), 3), "adjoined multiple destroys feasibility")
    return laps


def log2_floor(x):
    e = x.numerator.bit_length()-x.denominator.bit_length()
    return e if x.numerator >= x.denominator*2**e else e-1


def constants():
    b, A, _ = window(5, 7, F(1, 5)-F(1, 7))
    U6 = window(6, 7, min(b, F(1, 28*A)))[2]
    V6 = window(6, 7, F(1, 6)-F(1, 7))[2]
    check(log2_floor(U6) == 34694 and U6 < 2**34695, "four-speed route")
    check(log2_floor(V6) == 1319 and V6 < 2**1320, "five-speed route")
    print("BOUND floor log2 of U_6:", log2_floor(U6), "and with five-speed input", log2_floor(V6))
    for k in range(2, 6):
        D = k+1
        gamma = F(1, 2)-F(1, D)
        exponent = 1
        for j in range(2, k+1):
            check(2*D*gamma.denominator <= (4*D*D)**exponent*gamma.numerator, "margin recursion")
            b, A, U = window(j, D, gamma)
            check(log2_floor(U)+1 <= 14*j*j*exponent*log2_floor(F(4*D*D)), "explicit double exponential")
            gamma = min(b, F(1, 4*D*A))
            exponent *= 4*j*j
        print("DECIDE k =", k, "floor log2 U_k =", log2_floor(U))
    # elementary comparisons used for all sizes
    check(all(2*j <= (j+1)**2 and 4*j <= 2*j*j and j+3 <= 2*j*j for j in range(2, 1000)), "size terms")
    check(all(400*D <= (4*D)**3 for D in range(3, 1000)), "prefactor")


def main():
    four()
    five()
    six()
    smoothing()
    print("WINDOW exact smoothing test passed, translated peaks", protected())
    print("WINDOW divergent laps at radius 1/3:", *infinite_branch())
    constants()
    print("All audit checks passed")


if __name__ == "__main__":
    main()
