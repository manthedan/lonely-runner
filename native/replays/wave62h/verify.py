"""Wave 62H. Exact dual, joint obstruction and finite contact recursion."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product, zip_longest
from math import ceil, floor, gcd, lcm


def check(test, info):
    if not test:
        raise ValueError(info)


def dist(x, q=1):
    return min(x % q, -x % q)


def boxes(m):
    signs = (-1, 1)
    if m == 4:
        return [(2, g % m, 2, 2) for g in signs] + [(1, 3, s, s) for s in signs]
    return [(1, 5, s, s) for s in signs] + [
        (2*h % m, g % m, 2*r*h, -r*g) for h, g, r in product(signs, repeat=3)
    ]


def margins():
    tests = 0
    for q in range(6, 601, 2):
        e = F(1, 8*q*q)
        size = (16*q)**6
        c = F(2, q) + 4*e
        check((4*q*q)**2 * q < size, q)
        check(c*(q-1) < 2 and c*(q//2-1) < 1, q)
        check((F(2, q) + F(1, q*q))*(q//2-1) < 1, q)
        for m in (4, 6):
            if q < 18 or q % m:
                continue
            d = q//m
            for u, w, a, b in boxes(m):
                movers = {u*d: a*d, w*d: b*d}
                if m == 4:
                    cases = [(4, {q-w*d}), (2, {w*d})] if u == 2 else [(2, {q//2})]
                elif u == 1:
                    cases = [(2, {q//2}), (3, {2*d, 4*d})]
                else:
                    r = a//2 if u == 2 else -a//2
                    cases = [(-2*r, {q//2}), (3, {q-u*d})]
                for j, expected in cases:
                    hit = {i for i in range(1, q) if dist(i*j+movers.get(i, 0), q)
                           <= 1 + (i in movers)}
                    check(hit == expected, (q, j, hit, expected))
                    tests += 1
    return tests


def ranks(m, d):
    D = m-1
    edges = {(j, a): set() for j in (1, D) for a in range(d) if j == 1 or a}
    for h in range(1, (m*d-2)//D+1):
        if gcd(h, m) > 1:
            continue
        s = 1 if h % m == 1 else -1
        k = (h-s)//m
        for r in range(1, d) if h == d else [-h % d]:
            a, b = (-n*pow(r, -1, d) % d for n in (k, h-k))
            left, right = (1, a), (D, b)
            if s < 0:
                left, right = right, left
            edges[left].add(right)
    result = {}
    while edges:
        sink = next((v for v in edges if not edges[v]), None)
        check(sink is not None, edges)
        result[sink] = len(edges)
        del edges[sink]
        for targets in edges.values():
            targets.discard(sink)
    return {v: rank-result[1, 0] for v, rank in result.items()}


def joint(m, u, w, a, b, d=31):
    q = m*d
    M = lcm(*range(1, d))
    R = q*M
    movers = {u*d: a*d, w*d: b*d}
    V = {i: i for i in range(d, q, d)}
    for v in (([3*d] if u == 2 else [6*d]) if m == 4 else [4*d, 15*d]):
        V[v % q] = v
    V = {i: v+10*q**18*R for i, v in V.items()}
    z = min(v for i, v in V.items() if i not in movers)
    J = {i: 1 for i in V}
    P = ranks(m, d)
    for i in range(1, q):
        if i % d == 0:
            continue
        j = i//d or m
        J[i] = j if i != 1 else 0
        c = (i-1) % m+1
        v = c+m*M*((i-c)*pow(m*M, -1, d) % d)
        if i == m*M % q:
            v = m*M
        y = j*z+2*R*j*P.get((j, i % d), 0)
        V[i] = y+(v-y) % R if i != 1 else 1
    check(len(V) == q-1 and all(v > 0 and v % q == i for i, v in V.items()), V)
    errors = [abs(v-z*J[i]) for i, v in V.items()]
    check(max(errors)*q**17 <= z and q*(16*q)**6*sum(errors) < z, q)
    check(max(Counter(F(J[i], v) for i, v in V.items()).values()) <= m < q//2, q)

    # Strict losses over the open phase boxes on the base grid.
    for r in range(q):
        check(any((r*v+movers.get(i, 0)) % q == 0 for i, v in V.items()), r)
    fixed = [v for i, v in V.items() if i not in movers]
    for h in range(2, d):
        n = h*q
        residues = [v % n for v in fixed]
        for r in range(1, n//2+1):
            if gcd(r, h) == 1:
                check(any(dist(v*r, n) < h for v in residues), (m, h, r))

    # Use unrounded rational endpoints. At zero translate speed 1 suffices.
    X = F(q-2, m-1)
    check(X < z, X)
    for r in range(1, d):
        arcs = [(F(-1), F(1))]
        for i, v in V.items():
            if i % d:
                for k in range(-r*i % d, 2*d, d):
                    arcs.append((F((m*k-1)*z, v), F((m*k+1)*z, v)))
        check(not subtract((F(0), X), arcs), (q, r))
    # An independent rational witness for the closed exceptional box.
    t = F(1, d)+F(1, (m-1)*z)
    check(all(dist(q*v*t+movers.get(i, 0), q) >= 1+(i in movers)
              for i, v in V.items()), t)
    return q, z, V, movers, t


def subtract(target, opens):
    pieces = [target]
    for a, b in opens:
        pieces = [(p, r) for l, h in pieces for p, r in
                  ((l, min(h, a)), (max(l, b), h)) if p <= r]
    return pieces


# Small exact reference implementation of Steps 13-19. Affine forms have
# constant coefficient first. A constraint (f,s) means f >= 0, strict if s.
class Aff(tuple):
    def __new__(cls, *terms):
        return super().__new__(cls, map(F, terms))

    def __call__(self, point):
        return self[0]+sum(c*x for c, x in zip(self[1:], point))

    def __add__(self, other):
        rhs = other if isinstance(other, Aff) else Aff(other)
        return Aff(*(a+b for a, b in zip_longest(self, rhs, fillvalue=0)))

    __radd__ = __add__

    def __mul__(self, scalar):
        return Aff(*(x*scalar for x in self))

    __rmul__ = __mul__

    def __neg__(self):
        return self*(-1)

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return -self+other


def axis(i):
    return Aff(*([0]*(i+1)), 1)


def crossing(rows, n):
    mat = [list(r)+[F(0)]*(n+1-len(r)) for r in rows]
    for i in range(n):
        j = next((j for j in range(i, n) if mat[j][i+1]), None)
        if j is None:
            return None
        mat[i], mat[j] = mat[j], mat[i]
        mat[i] = [F(x, mat[i][i+1]) for x in mat[i]]
        for j in range(n):
            if j != i and mat[j][i+1]:
                mat[j] = [x-mat[j][i+1]*a for x, a in zip(mat[j], mat[i])]
    return tuple(-r[0] for r in mat)


@lru_cache(maxsize=4096)
def vertices(n, rules):
    faces = set(f for f, _ in rules if any(f[1:]))
    V = {x for sub in combinations(faces, n) if (x := crossing(sub, n)) is not None
         and all(f(x) >= 0 for f, _ in rules)}
    if any(strict and not any(f(x) > 0 for x in V) for f, strict in rules):
        return ()
    return tuple(sorted(V))


def split(n, rules, f):
    # Negative, zero and positive parts. Only restrict if the sign varies.
    values = [f(x) for x in vertices(n, rules)]
    if not values:
        return
    if max(values) < 0 or min(values) > 0 or min(values) == max(values) == 0:
        yield (values[0] > 0)-(values[0] < 0), rules
        return
    for sign in (0, -1, 1):
        part = rules + (((f, False), (-f, False)) if not sign else ((f*sign, True),))
        if vertices(n, part):
            yield sign, part


def remove(n, rules, gap, left, right):
    lo, hi, j = gap
    for low, r1 in split(n, rules, hi-left):
        if low <= 0:
            yield r1, [gap]
            continue
        for high, r2 in split(n, r1, lo-right):
            if high >= 0:
                yield r2, [gap]
                continue
            for a, r3 in split(n, r2, lo-left):
                for b, r4 in split(n, r3, hi-right):
                    yield r4, ([(lo, left, j)] if a <= 0 else []) + (
                        [(right, hi, j)] if b >= 0 else [])


def impose(n, rules, gaps, arcs):
    cells = [(rules, [])]
    for gap in gaps:
        updated = []
        for old, used in cells:
            parts = [(old, [gap])]
            for left, right in arcs[gap[2]]:
                refined = []
                for cond, pieces in parts:
                    stage = [(cond, [])]
                    for interval in pieces:
                        stage = [(r, prefix+new) for s, prefix in stage
                                 for r, new in remove(n, s, interval, left, right)]
                    refined.extend(stage)
                parts = refined
            updated.extend((cond, used+pieces) for cond, pieces in parts)
        cells = updated
    return cells


# Row = (progression or None, (alpha_min,alpha_max,open_min,open_max),
#        tuple of (constant, offset coefficients) indexed by target).
def slow(q, n, rules, gaps, row, period, variable=False):
    _, (lo, hi, op, oq), data = row
    if variable:
        p = axis(n)
        n += 1
        rules += ((p-period, False), (1-p, False))
    else:
        p = Aff(period)
    start = p*lo
    if lo < hi:
        start = axis(n)
        n += 1
        rules += ((start-p*lo, op), (p*hi-start, oq))
    offsets = []
    for _ in data[0][1]:
        x = axis(n)
        n += 1
        rules += ((x, False), (p-x, False))
        offsets.append(x)
    points = vertices(n, rules)
    if not points:
        return
    arcs = {}
    for j in {j for _, _, j in gaps}:
        c, A = data[j]
        shift = start+p*c+sum((x*a for x, a in zip(offsets, A)), Aff(0))
        values = [F(t(x)+shift(x), p(x)) for l, h, u in gaps if u == j
                  for t in (l, h) for x in points]
        delta = F(1, q)
        arcs[j] = [(p*(k-delta)-shift, p*(k+delta)-shift)
                   for k in range(ceil(min(values)-delta), floor(max(values)+delta)+1)]
    for cell, remaining in impose(n, rules, gaps, arcs):
        yield n, cell, remaining


def project(q, n, rules, gaps, rows, face, frozen):
    # Remove a normalized coordinate when no slow row was introduced.
    def linear(f):
        return Aff(0, *(x for i, x in enumerate(f[1:]) if i != frozen))

    constraints = tuple((linear(f), strict) for f, strict in rules
                        if all(f(x) == 0 for x in face))
    targets = [(linear(a), linear(b), j) for j, (a, b, _) in enumerate(gaps)]
    origin = [a(face[0]) for a, _, _ in gaps]
    D = lcm(*(a.denominator for a in origin))
    # Parametrize the image of the affine hull on gap locations. Use an
    # independent set of directions by retaining pivot columns via elimination.
    basis = {}
    for x in face[1:]:
        v = [a(x)-base for (a, _, _), base in zip(gaps, origin)]
        for k, u in sorted(basis.items()):
            v = [y-v[k]*t for y, t in zip(v, u)]
        k = next((k for k, a in enumerate(v) if a), None)
        if k is not None:
            basis[k] = [F(y, v[k]) for y in v]
    cols = [[int(y*lcm(*(a.denominator for a in v))) for y in v]
            for v in basis.values()]
    choices = []
    for prog, starts, data in rows:
        options = []
        residues = [None] if prog is None else [
            s for s in range(D) if (s-prog[0]) % gcd(prog[1], D) == 0]
        for s in residues:
            child = []
            for j, (_, _, parent) in enumerate(gaps):
                c, A = data[parent]
                A += tuple(col[j] for col in cols)
                if s is None:
                    A += (int(D*origin[j]),)
                else:
                    c += s*origin[j]
                child.append((c % 1, A))
            options.append((None, starts, tuple(child)))
        choices.append(options)
    return any(homogeneous(q, n-int(frozen is not None), constraints, targets, children)
               for children in product(*choices))


def visit(q, n, rules, gaps, rows, frozen=None):
    points = vertices(n, rules)
    if not points or not gaps or not rows:
        return bool(points) and not gaps
    lengths = {x: sum(b(x)-a(x) for a, b, _ in gaps) for x in points}
    face = sorted(x for x, t in lengths.items() if not t)
    if face:
        return project(q, n, rules, gaps, rows, face, frozen)
    # Largest gap dominates mean length, whose minimum occurs at a vertex.
    bound = F(min(lengths.values())*(q-2*len(rows)), 2*len(rows)*len(gaps))
    for i, row in enumerate(rows):
        prog = row[0]
        if prog is None:
            options = [(bound, True)] if bound <= 1 else []
        else:
            r, m = prog
            options = [(F(1, f), False) for f in
                       range(r % m or m, floor(F(1, bound))+1, m)]
        for p, variable in options:
            for child in slow(q, n, rules, gaps, row, p, variable):
                if visit(q, *child, rows[:i]+rows[i+1:]):
                    return True
    return False


def homogeneous(q, n, rules, gaps, rows):
    bounds = rules+tuple((1+s*axis(i), False) for i in range(n) for s in (-1, 1))
    for i, row in enumerate(rows):
        for cell in slow(q, n, bounds, gaps, row, F(1)):
            if visit(q, *cell, rows[:i]+rows[i+1:]):
                return True
    for i in range(n):
        for s in (-1, 1):
            if visit(q, n, bounds+((s*axis(i)-1, False),), gaps, rows, i):
                return True
    return False


ZERO = (F(0), F(0), False, False)


def tail(q, fixed, pending):
    """Step 12 inner test. Fixed (speed, box), pending (slot, box)."""
    check(2*len(pending) < q, pending)
    data = ((F(0), ()),)
    cells = [(0, (), [(Aff(0), Aff(1), 0)])]
    for speed, box in fixed:
        cells = [child for c in cells for child in slow(
            q, *c, (None, box, data), F(1, speed))]
    rows = tuple(((slot, q), box, data) for slot, box in pending)
    return any(visit(q, *c, rows) for c in cells)


def point(x):
    return (x, x, False, False)


def contact_tests():
    # Three open arcs leave exactly the three common endpoints.
    base = [(1, point(F(i, 3))) for i in range(3)]
    check(not tail(6, base, []), "touching")
    for r in range(1, 6):
        for a in range(6):
            expected = all(dist(F(r*j+a, 6)) < F(1, 6) for j in (1, 3, 5))
            check(tail(6, base, [(r, point(F(a, 6)))]) == expected, (r, a))
    check(tail(6, [(1, point(F(i, 4))) for i in range(4)], []), "overlap")

    # A positive gap forces a bounded frequency. Equality is a miss.
    for q in (6, 8, 12):
        data = ((F(0), ()),)
        for j in (-1, 0, 1):
            gap = [(Aff(0), Aff(F(1, q)+F(j, 100)), 0)]
            check(visit(q, 0, (), gap, (((1, q), ZERO, data),)) == (j < 0), j)

    x = axis(0)
    rules = ((x, True), (1-x, True))
    # Shared free parameter. ||y||, ||2y+c|| < 1/12 iff ||c|| < 1/4.
    for c in (F(1, 6), F(1, 4), F(1, 2)):
        gaps = [(x, x, 0), (2*x+c, 2*x+c, 0)]
        check(visit(12, 1, rules, gaps, (((1, 12), ZERO, data),))
              == (dist(c) < F(1, 4)), ("offset", c))
    # In a real child the fixed locations 1 and 2 must share one offset.
    for c in (F(0), F(1, 2)):
        gaps = [(Aff(1), 1+x, 0), (Aff(2), 2+x, 1)]
        row = (None, ZERO, ((F(0), ()), (c, ())))
        check(visit(12, 1, rules, gaps, (row,)) == (c == 0), ("real", c))
    # A period bounded below in a real stage. No free offsets here.
    for w in (F(1, 10), F(1, 6)):
        row = (None, ZERO, data)
        check(visit(6, 0, (), [(Aff(0), Aff(w), 0)], (row,)) == (w < F(1, 6)), w)
    # Two fast rows. A tangency at 1/6 is lost, strict overlap works.
    for a in (F(1, 2), F(3, 5)):
        rows = (((1, 6), ZERO, data), ((2, 6), point(a), data))
        check(visit(6, 0, (), [(Aff(0), Aff(F(1, 5)), 0)], rows)
              == (a > F(1, 2)), ("two", a))
    for m, d in ((4, 2), (6, 1)):
        for u, w, a, b in boxes(m):
            centers = {u*d: F(a, m), w*d: F(b, m)}
            fixed = [(i, point(centers.get(i, F(0)))) for i in range(1, m*d)]
            check(not tail(m*d, fixed, []), (m, d, centers))
    # Exact gcd descent through two small orders and one discarded large order.
    V = (3*5*101, 2*5*101, 2*3*101, 7)
    G = V[0]
    orders = []
    for v in V[1:]:
        g = gcd(G, v)
        orders.append(G//g)
        if G//g <= 36:
            G = g
    check(orders == [3, 5, 101] and G == 101, (G, orders))
    for j in range(6):
        bad = sum(dist(F(j, 6)+F(r*7, G)) < F(1, 6) for r in range(G))
        check(F(bad, G) <= F(2, 6)+F(1, G), bad)


def hard_contacts(q, z, V, movers, t):
    # The branch of a shrinking gap at 1/q is determined by the slot
    # residue and initial phase. Compare projection with these actual lifts.
    x = axis(0)
    rules = ((x, True), (1-x, True))
    base = F(1, q)
    for i in (1, *movers):
        alpha = F(movers.get(i, 0), q)
        gap = [(Aff(base), base+x, 0)]
        row = ((i, q), point(alpha), ((F(0), ()),))
        decision = visit(q, 1, rules, gap, (row,))
        end = base+F(1, 2*q*V[i])
        direct = any(abs(V[i]*base+alpha-j) < base and abs(V[i]*end+alpha-j) < base
                     for j in range(floor(V[i]*base+alpha), floor(V[i]*base+alpha)+2))
        check(direct == decision, ("lift", q, i))
    # Fix all but one row around the independent rational witness. Increase
    # the last speed in its slot, preserving its phase. The remaining interval
    # is too long for a single open bad arc at that period.
    margin = min(dist(v*t+F(movers.get(i, 0), q))-F(1, q)
                 for i, v in V.items() if i != 1)
    width = F(margin, 2*max(V.values()))
    v = 1+q*z*q**5
    check(width > F(2, q*v) and dist(v*t) >= base, (width, q))
    check(all(dist(w*t+F(movers.get(i, 0), q))-w*width >= base
              for i, w in V.items() if i != 1), q)


if __name__ == "__main__":
    print("Exceptional pivot tests", margins())
    for case in [(4, 2, 1, 2, 2), (4, 1, 3, 1, 1), (6, 1, 5, 1, 1), (6, 2, 1, 2, -1)]:
        hard_contacts(*joint(*case))
        print("Dual, delayed grids, closed window and contacts passed", case)
    contact_tests()
    print("Contact recursion and gcd tests passed")
