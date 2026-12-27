"""Bounded exact controls for the ordinary cutoff. No solver or external data."""
from collections import Counter
from fractions import Fraction as F
from math import ceil, gcd, lcm
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N, exact_K, exact_K_at_M


def need(ok, *details):
    if not ok:
        raise ValueError(details)


# A constraint is (a,b,c,e,strict) meaning ax+by+cC+e >= 0 or > 0.
def feasible(constraints):
    rows = set(constraints)
    for _ in range(3):
        pos = [v for v in rows if v[0] > 0]
        neg = [v for v in rows if v[0] < 0]
        rows = {v[1:] for v in rows if not v[0]}
        for a in pos:
            for b in neg:
                r = tuple(a[0]*v - b[0]*u for u, v in zip(a[1:-1], b[1:-1]))
                g = gcd(*r) or 1
                rows.add(tuple(t//g for t in r) + (a[-1] or b[-1],))
    return all(e > 0 or (not s and e == 0) for e, s in rows)


def gt(x=0, y=0, c=0, e=0):
    return (x, y, c, e, True)


def ge(x=0, y=0, c=0, e=0):
    return (x, y, c, e, False)


def upper():
    # Each box permits varying C, including endpoint heights. Require that
    # the complementary systems to the stated sufficient tests are empty.
    count = 0

    def empty(box):
        nonlocal count
        need(not feasible(box), 'uncovered', box)
        count += 1

    def no_d(box, a, b, k, budget):
        # z = ax + by. Given k<B and first k multiples in L, exclude
        # C+kz >= k+1 and C+kz >= B, with B=(uC+v)/w.
        u, v, w = budget
        empty(box + [ge(c=-u, e=w*k-v)])
        empty(box + [ge(k*a, k*b, 1, -k-1)])
        empty(box + [ge(w*k*a, w*k*b, w-u, -v)])

    triangle = [gt(x=1), gt(-2, 1), gt(y=-1, c=2)]
    need(feasible([ge(c=1, e=-1), ge(c=-1, e=1)]))
    empty([ge(c=1, e=-1), gt(c=-1, e=1)])
    for lo, hi, budget, k in [
        (F(1), F(4, 3), (3, 0, 2), 1),
        (F(4, 3), F(3, 2), (0, 2, 1), 1),
        (F(3, 2), F(8, 5), (5, 0, 3), 2),
    ]:
        u, v, w = budget
        box = triangle + [ge(c=lo.denominator, e=-lo.numerator),
                          ge(c=-hi.denominator, e=hi.numerator), gt(0, w, -u, -v)]
        if k == 1:
            no_d(box + [gt(y=-1, e=2), gt(-2, 0, 1)], 1, 0, 1, budget)
        else:
            empty(box + [gt(y=-1, e=2)])
        mid = box + [gt(y=1, e=-2), gt(y=-1, e=3)]
        no_d(mid + [gt(-1, 0, 0, 1), gt(-3, 0, 1)], 1, 0, k, budget)
        # x>1, z=y-2x; P failed. When B>=2, Y=y-x<2
        # can still pass (1) unless x+2z<=C.
        tail = mid + [gt(1, 0, 0, -1), gt(4, -2, 1)]
        if lo == 1:
            no_d(tail, -2, 1, 1, budget)
        else:
            empty(tail + [ge(-2, 1, 1, -2), ge(3, -2, 1)])
    # Heights between (d-1)/2 and R_d, including R_d itself.
    for d in range(4, 65):
        b = (d+1)//2
        budget = (5, 0, 3) if d == 4 else (0, d-1, 1)
        u, v, w = budget
        box = triangle + [gt(y=1, e=1-d), ge(c=-2*b-1, e=d*b)]
        need(feasible(box), d)
        no_d(box + [gt(-1, 0, 0, 1), gt(-d, 0, 1)], 1, 0, d-2, budget)
        large = box + [gt(1, 0, 0, -1)]
        empty(large + [ge(-w, w, -u, -v)])
        for total in (d-2, d-1):
            for a in range(1, total//2+1):
                h = total-a
                bad = large + [gt(1, 0, 0, -a), gt(-1, 0, 0, a+1),
                               gt(-1, 1, 0, -h), gt(1, -1, 0, h+1),
                               ge(-d, a, 1), ge(d, h-d, 1)]
                if 2*h == d-1:
                    empty(bad + [ge(-2*h, h, -1)])
                    no_d(bad, -2, 1, h, budget)
                else:
                    empty(bad)
    print('Upper: eliminated', count, 'complementary linear systems, low heights and d=4..64')


def rows(x, y, H, n):
    k = (y-1)//n
    for i in range(-k, k+1):
        for v in range((i*x) % y or y, H, y):
            yield i, (v-i*x)//y


def options(X, Y, C, B):
    # Exact coefficient comparison, deliberately allowing every determinant
    # except zero. Rational examples are probes, not open-cell certificates.
    n = lcm(X.denominator, Y.denominator, C.denominator, B.denominator)
    x, y, H, b = (int(z*n) for z in (X, Y, C, B))
    L = set(rows(x, y, H, n))
    kinds = set()
    tested = 0
    for i, j in L:
        t = i*x+j*y
        k = 1
        while ((k+1)*i, (k+1)*j) in L:
            k += 1
        if t < min(n, b) and (k+1)*t >= H:
            kinds.add('P')
        for l in range(1, k+1):
            if max(l*n, H+l*t) < min(b, (l+1)*n):
                kinds.add('D')
        for a, c in L:
            if i*c == a*j:
                continue
            for u in range(ceil(2*C)+1):
                r, s = a+u*i, c+u*j
                q = r*x+s*y
                if q >= b:
                    break
                if q <= max(2*t, n):
                    continue
                tested += 1
                if all((f*i+g*r, f*j+g*s) in L for f, g in rows(t, q, H, n)):
                    kinds.add('M' if abs(i*s-j*r) == 1 else 'nonunit')
    return L, kinds, tested


def shear(d, c, C, e):
    p = d-1 if d % 2 == 0 else d-2
    u = F(c-e, d)
    x, y = p*u+e*e, 2*d*u
    need(d-1 < y < d and 0 < 2*x < y < 2*C)
    L, result, count = options(x, y, C, 2*c-e*3)
    need(sorted(i*p+2*d*j for i, j in L) == list(range(1, d)), d, L)
    # Raising the test above y admits the identity.
    if d <= 8:
        need('M' in options(x, y, C, 2*c)[1])
    return result, count


def lower():
    for C, X, Y, B in [
        (F(1), F(49, 100), F(8, 5), F(37, 25)),
        (F(3, 2), F(49, 100), F(399, 200), F(99, 50)),
        (F(8, 5), F(53, 100), F(11, 4), F(53, 20)),
    ]:
        need(not options(X, Y, C, B)[1])
        need('D' in options(X, Y, C, B+F(1, 50))[1])
    e = F(1, 10**6)
    count = 0
    cases = 0
    for d in range(4, 33):
        b = (d+1)//2
        R = F(d*b, 2*b+1)
        # Check that the sparse source really compresses at the switch.
        passed, _ = shear(d, R, R, e)
        need('M' in passed, d, R, passed)
        for c, C in [(R+100*e, R+100*e), (F(d, 2), F(d, 2)),
                     (F(d, 2), F(d+1, 2)-100*e)]:
            passed, n = shear(d, c, C, e)
            need(not passed, d, c, C, passed)
            count += n
            cases += 1
    print('Lower: 3 small-height cells,', cases, 'sparse sources,', count,
          'admissible-shape matrix trials; all 29 switches admit a unimodular projection')


def consistency(d, m, r, J, A):
    # Solve (2) for the unrestricted integer second coefficient A.
    val = None
    for j in range(-J, J+1):
        base = j*r
        for l in range(-((base+d)//m), (d-base)//m+1):
            if not (j or l):
                continue
            s = base+l*m
            if s == 0 or abs(s) == d:
                return 'forbidden index'
            t = A[s]-j*A[r]
            if not l:
                if t:
                    return 'multiple'
            elif t % l or (val is not None and t != l*val):
                return 'incompatible'
            else:
                val = t//l
    return val

def abstract():
    counts = Counter()
    for d in range(4, 65):
        p = d-1 if d % 2 == 0 else d-2
        inv = pow(p, -1, 2*d)
        A = {s: (s*inv + d) % (2*d)-d for s in range(1-d, d)}
        # At the endpoint y−x tends to b from below. Dropping the
        # extreme j admits the projection with coefficient −1.
        b = (d+1)//2
        m = 2*b+1
        r = min(p, m-p)
        if consistency(d, m, r, b-1, A) != -1:
            raise ValueError(d, m, r, 'switch')
        for m in range(3, 2*d):
            short = m % 2 and m > 2*((d+1)//2)+1
            J = (m-1)//2-int(short)
            for r in range(1, m//2+1):
                kind = consistency(d, m, r, J, A)
                need(isinstance(kind, str), d, m, r, J, kind)
                counts['short' if short else 'full', kind] += 1
    print('Abstract: (2) impossible for', sum(counts.values()), 'triples (d,m,r) through d=64,',
          sum(v for (scope, _), v in counts.items() if scope == 'short'),
          'with short J; 61 switch controls recover A=-1')


def finite():
    for n, H, q, h in [(12, 25, 47, 18), (26, 57, 113, 34),
                       (15, 40, 79, 33), (24, 76, 151, 54)]:
        need(gcd(h, q) == 1)
        a = pow(h, -1, q)
        V = [v for v in range(1, H+1) if n*min(a*v % q, -a*v % q) > q]
        need(gcd(*V) == 1 and exact_K(V, n, q-1) == 0)
        for m in range(1, q):
            for r in range(1, m+1):
                if gcd(r, m) == 1:
                    need(any(n*min(r*v % m, -r*v % m) < m for v in V), n, m, r)
        misses = exact_K_at_M(V, n, q)
        measure = exact_p_N(V, n)
        need(misses >= 2 and measure > 0)
        print('Finite n,H,q,h', n, H, q, h, 'strict below q; misses at q', misses,
              'clear measure', measure)


if __name__ == '__main__':
    upper()
    lower()
    abstract()
    finite()
