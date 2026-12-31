"""Independent exact checks for the per-n minimum. Run from the pinned repo root."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle as O


def need(ok, *data):
    if not ok:
        raise ValueError(data)


def cover(w, offset, strides, extra):
    # Exact set cover on the Sprint 4 finite near-unit rows, with two disjoint alphabets.
    rows = []
    for k in range(w):
        for d in strides:
            if d <= k < w-d and gcd(k+offset, d) == 1:
                row = [('X', k+h) for h in (-d, 0, d)]
                if extra:
                    row.extend(('Y', 2*k+h) for h in (-d, 0, d))
                rows.append(row)
    rows.sort(key=lambda row: row[2])
    masks = {}
    for i, row in enumerate(rows):
        for key in row:
            masks[key] = masks.get(key, 0) | (1 << i)

    @lru_cache(None)
    def solve(bits):
        if bits == 0:
            return 0
        options = {bits & ~masks[x] for x in rows[bits.bit_length()-1]}
        return 1 + min(solve(rem) for rem in options
                       if all(other == rem or other & rem != other for other in options))

    return solve((1 << len(rows)) - 1)


def rows(n, V):
    def clears(a, b, strict):
        return all(n*min(v*a % b, -v*a % b) >= b+strict for v in V)
    out = [0]*5
    for q in range(1, 3*n):
        for a in range(q):
            if gcd(a, q) != 1:
                continue
            if q <= 2*n:
                out[int(q > n)] += clears(a, q, 0)
            if q <= n:
                for col, j in ((2, 1), (3, 3)):
                    out[col] += clears(a*n*j+1, q*n*j, 0)
            if q not in (n, 2*n):
                out[4] += clears(a, q, 1)
    need(out[4] == O.exact_K(V, n, 3*n-1) - sum(O.exact_K_at_M(V, n, t) for t in (n, 2*n)), n)
    return out


def controls():
    need(O.verify_f_kill_mass() and O.verify_g2_barrier_exact() and O.verify_239_240_exact())
    need(O.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for V, n in O.CANONICAL_SETS.values():
        p = O.exact_p_N(V, n)
        need(0 <= p <= 1 and len(set(V)) == n)
        if max(V) <= 9*n//4:
            double_check(n, set(V), p)
    costs = [tuple(cover(w, off, D, extra) for extra in (True, False))
             for w, off, D in [(30, 0, [1, 3, 4, 5]), (21, 5, [1, 3, 7])]]
    need(costs == [(13, 13), (8, 9)], costs)
    print('Oracle canonical sets', len(O.CANONICAL_SETS), '1347, F_KILL, G2, 239/240, near-unit costs', costs)
    samples = [('grid', 12, set(range(g, 13*g, g))) for g in (1, 2)]
    samples += [('22', 22, {1, 4, 5, 6, 7, 16, 25, 29, *range(34, 48)})]
    samples += [('3m', 3*m, {*range(1, m), *range(4*m+1, 6*m+1)}) for m in (1, 2, 3, 4)]
    samples += [('tight', 74, (set(range(1, 74)) - {70, 72}) | {140, 144})]
    print('case n |V| r P1 P2 S1 S3 ordinary p')
    for label, n, V in samples:
        p = O.exact_p_N(V, n)
        r = double_check(n, V, p)
        counts = rows(n, V)
        print(label, n, len(V), r, *counts, p)
        if label in ('grid', 'tight'):
            need(p == 0 and counts[4] == 0)
        if label == 'tight':
            need(counts[0] > 0 and O.exact_L(V)[0] == F(1, n))
        if label == '22':
            need(counts == [0, 0, 0, 0, 4] and p > 0)
        if label == '3m':
            need(counts[:3] == [0]*3 and counts[3] > 0)


@lru_cache(None)
def factors(k):
    ps = []
    for x in range(2, k+1):
        if k % x == 0:
            ps.append(x)
            while k % x == 0:
                k //= x
        if k == 1:
            break
    return tuple(ps)


@lru_cache(None)
def slots(n, q):
    return tuple(t for t in range(n-q, n) if gcd(t, q) == 1)


def raw_E(n, g, q, V):
    # Enumerate actual centers. No prime or parity rule and no unit class independence assumed.
    need(g*q not in V, g, q)
    Z = {}
    for U in range(g*q):
        if gcd(U, q) == 1:
            first = min((v for v in V if v*U % (g*q) == 0), default=0)
            Z[U] = F(g*q, first) if first else F(0)
    total = F(0)
    for t in slots(n, q):
        a = -pow(t, -1, q) % q
        for U in range(a, g*q, q):
            total += max(0, F(n-q, t)-Z[U])
    return F(2*n, g*q)*total


@lru_cache(None)
def R(n, q):
    return F(2*n*(n-q), q)*sum(F(1, t) for t in slots(n, q))


@lru_cache(None)
def e(n, q):
    cut = F(int(4*q <= 9*n//4), 2)
    return F(2*n, q*(1+q % 2))*sum(max(0, F(n-q, t)-cut) for t in slots(n, q))


@lru_cache(None)
def prices(n):
    return sorted(e(n, q) for q in range(1, n))


def top(n):
    return range(3*n//4+1, n)


def double_check(n, V, prob):
    need(max(V, default=0) <= 9*n//4, n)
    D = [q for q in range(1, n) if 2*q not in V]
    r = len(D)
    s = len(V)+r-(n-1)
    actual = [raw_E(n, 2, q, V) for q in D]
    need(all(x >= e(n, q) for x, q in zip(actual, D)), n, V)
    need(sum(prices(n)[:r]) <= sum(actual), n)
    need(sum(max(0, x-12*s) for x in actual) <= n*n*prob <= sum(actual)+2*r*(r-1), n, V)
    return r


def finite():
    eq = below = edges = 0
    for n in [*range(3, 33), 48, 63, 64, 74]:
        H = 9*n//4
        for q in range(1, n):
            V = set(range(1, H+1)) - {2*q}
            need(raw_E(n, 2, q, V) == e(n, q), n, q)
            if q in top(n):
                need(e(n, q) == R(n, q)*F(1, 1+q % 2))
            eq += (4*q == H)
            below += (4*q == H+1)
            edges += 1
    need(eq and below)
    print('Full-height prices', edges, 'with 4q=H and H+1', eq, below)
    checks = 0
    for n in range(3, 7):
        mins = {}
        full = {}
        for m in range(n):
            for vs in combinations(range(1, 9*n//4+1), m):
                V = set(vs)
                prob = O.exact_p_N(V, n) if V else F(1)
                r = double_check(n, V, prob)
                mins[r] = min(mins.get(r, 1), prob)
                if m == n-1:
                    full[r] = min(full.get(r, 1), prob)
                checks += 1
        need(mins == full, n)
        print('Exact minima over r=0..n-1 at n', n, *(mins[i] for i in range(n)))
    print('Exhaustive lists |V|<=n-1', checks)


def discount(ps):
    return prod((F(p-1, p) for p in ps), start=F(1))


def options(g, q, m):
    P = [p for p in factors(g) if q % p]
    return [ps for k in range(min(m, len(P))+1) for ps in combinations(P, k)]


def brute(n, g, u, m):
    return min((sum(R(n, q)*discount(a) for q, a in zip(Q, A)), tuple(zip(Q, A)))
               for Q in combinations(top(n), u)
               for A in product(*(options(g, q, m) for q in Q))
               if sum(map(len, A)) <= m)


def dp(n, g, u, m):
    # One layer per eligible index. Among subsets of size j use the first j eligible primes.
    table = {(0, 0): F(0)}
    for q in top(n):
        new = dict(table)
        P = [p for p in factors(g) if q % p]
        for (k, t), x in table.items():
            if k == u:
                continue
            for j in range(min(len(P), m-t)+1):
                value = x + R(n, q)*discount(P[:j])
                key = (k+1, t+j)
                new[key] = min(value, new.get(key, value))
        table = new
    return min(z for (k, _), z in table.items() if k == u)


def realize(n, g, r, m, A):
    u = len(A)
    s = r-u+m
    grid = {g*q for q in range(1, n)}
    chosen = {q for q, ps in A}
    paired = set(sorted(set(range(n-r, n))-chosen)[:r-u])
    D = chosen | paired
    special = {g*q//p for q, ps in A for p in ps}
    fill = {g*(n+i) for i in range(m-len(special))}
    W = special | fill | {2*g*q for q in paired}
    V = (grid - {g*q for q in D}) | W
    need(len(W) == s and W.isdisjoint(grid) and len(D) == r and len(V) == n-1-r+s, V)
    need(min(V) > 0 and max(V) < 2*g*n)
    actual_paired = {q for q in D if any(v % (g*q) == 0 and 2*(v//(g*q))*(n-q) < n for v in W)}
    need(actual_paired == paired and len(chosen) == u)
    for q, ps in A:
        need(raw_E(n, g, q, V) == discount(ps)*R(n, q), n, g, q, ps)
    P = sum(raw_E(n, g, q, V) for q in paired)
    need(P <= F(2*r*(r+1), 3))
    return V, P


def test_allocation():
    calls = replay = stacked = reuse = filled = 0
    # m=u is the proposal. m<u checks the variant with prescribed outsider count.
    for n, g in product((10, 14, 17), (1, 2, 3, 4, 6, 9, 10, 12, 30)):
        for u in range(1, min(len(top(n)), 3)+1):
            for m in range(u+1):
                optimum, A = brute(n, g, u, m)
                need(optimum == dp(n, g, u, m), n, g, u, m, A)
                if m == u and len(factors(g)) <= 1:
                    need(optimum == sum(sorted(R(n, q)*discount([p for p in factors(g) if q % p])
                                               for q in top(n))[:u]), n, g, u)
                assigned = [p for q, ps in A for p in ps]
                stacked += int(any(len(ps) >= 2 for q, ps in A))
                reuse += int(len(set(assigned)) < len(assigned))
                filled += int(len(assigned) < m)
                for r in sorted({u, len(top(n))}):
                    V, P = realize(n, g, r, m, A)
                    calls += 1
                    if (m == u and g in (1, 2, 6)) or (n == 14 and g == 6):
                        mass = n*n*O.exact_p_N(V, n)
                        need(optimum+P-12*(r-u+m)*r <= mass <= optimum+P+2*r*(r-1)
                             <= optimum+3*r*r, n, g, r, u, m)
                        replay += 1
    need(stacked and reuse and filled)
    print('Allocation and realization (incl. fixed outsider variant)', calls, 'actual measures', replay,
          'optima stacking primes, reusing a prime, leaving slack', stacked, reuse, filled)


def test_height():
    calls = exact_gap = switches = 0
    for n in range(5, 34):
        ordered = sorted(top(n), key=lambda q: e(n, q))
        switches += int(ordered[0] != min(top(n), key=lambda q: R(n, q)))
        for r in range(1, min(4, len(ordered))+1):
            Q = ordered[:r]
            M = sum(e(n, q) for q in Q)
            need(M == dp(n, 2, r, r))
            # Majorize the finite difference M-S by swapping the cheap low holes.
            S = sum(prices(n)[:r])
            cap = max(R(n, n-i) for i in range(1, r+1))
            need(0 <= M-S <= sum(max(0, cap-e(n, q)) for q in range(1, 3*n//4+1)))
            exact_gap += int(M != S)
            W = {q for q in Q if q % 2}
            W.update(sorted(set(range(1, 2*n, 2))-W)[:r-len(W)])
            V = {2*q for q in range(1, n) if q not in Q} | W
            need(len(V) == n-1 and max(V) <= 9*n//4)
            need(sum(raw_E(n, 2, q, V) for q in Q) == M)
            mass = n*n*O.exact_p_N(V, n)
            need(M - 12*r*r <= mass <= M+2*r*(r-1))
            if 8*r <= n:
                V0, _ = realize(n, 2, r, r, tuple((q, (2,) if q % 2 else ()) for q in Q))
                need(max(V0) <= 9*n//4)
            calls += 1
    print('Doubled optima, finite price gaps, first-rank switches', calls, exact_gap, switches)
    need(min(top(10), key=lambda q: R(10, q)) == 8 and min(top(10), key=lambda q: e(10, q)) == 9)
    print('n=10 raw R_8 R_9, net e_8 e_9', R(10, 8), R(10, 9), e(10, 8), e(10, 9))
    V = {1, 2, 4, 6, 8, 10, 14}
    value = 64*O.exact_p_N(V, 8)
    need(value == F(32, 35) < dp(8, 2, 1, 1) == F(14, 5))
    print('n=8 r=1 V', sorted(V), 'n^2 p', value, 'M', dp(8, 2, 1, 1))


@lru_cache(None)
def log_low(b, j):
    # log(b/j) = 2 integral_0^z 1/(1-t^2) dt. Truncation below has a positive remainder.
    z = F(b-j, b+j)
    return 2*sum(z**(2*i+1)*F(1, 2*i+1) for i in range(24))


def charges(n, g, D, W, choose):
    gamma = {q: set() for q in D}
    B = {q: F(0) for q in D}
    counts = [0]*5
    for w in W:
        t = F(w, g)
        a, b = t.numerator, t.denominator
        if b == 1:
            need(all(a % q or 2*(a//q)*(n-q) >= n for q in D), n, a)
            counts[4] += int(any(a % q == 0 and 2*(a//q)*(n-q) == n for q in D))
            continue
        seen = set()
        upper = H = F(0)
        for q in D:
            if a % q:
                continue
            d, k = n-q, a//q
            j = k*d//n
            need(j >= 0 and j == k-((a+n-1)//n) and j not in seen)
            need(g % b == 0 and gcd(b, q) == 1)
            seen.add(j)
            if k*d < 2*b*n:
                H += F(1, b)
            if j == 0:
                gamma[q].add(choose(factors(b)))
                counts[0] += 1
            elif j >= b:
                need(b*n <= k*d)
                counts[2] += 1
            else:
                # The lower logarithm tests a stronger finite inequality on this sample.
                # The harmonic upper estimate certifies the sum of the true B terms.
                C = 1+log_low(b, j)
                upper += F(1, b)*(1+sum(F(1, h) for h in range(j, b)))
                B[q] += F(1, b)*C
                counts[1] += 1
                if q in top(n):
                    hits = sum(min(F(d, t), F(b, k)) for t in slots(n, q))
                    cap = min(d, F(d*len(slots(n, q)), q) + 2**len(factors(q)))
                    need(hits <= C*cap, n, a, b, q, hits, C*cap)
        counts[3] += int(len(seen) > 1)
        need(H <= 2 and upper <= F(2*(b-1), b), n, g, w)
    need(sum(map(len, gamma.values())) <= sum(w % g != 0 for w in W))
    return gamma, B, counts


def test_charges():
    totals = [0]*5
    outsider_count = 0
    for n in (13, 24, 37, 40):
        for q, t in combinations(top(n), 2):
            for b in range(2, 16):
                a = q*t
                if gcd(a, b) == 1:
                    _, _, counts = charges(n, b, range(1, n), {a}, min)
                    totals = [x+y for x, y in zip(totals, counts)]
                    outsider_count += 1
    # Overlapping zero conditions, composite denominators and exact k*d=n/2.
    examples = [
        (24, 105, 5, [(506, 3), (506, 5), (506, 7), (506, 15), (552, 5)]),
        (40, 30, 8, [(1443, 2), (1443, 5), (1443, 10), (140, 1), (1295, 6)]),
        (28, 60, 6, [(575, 4), (575, 6), (575, 12), (182, 1)]),
        (13, 210, 3, [(110, 21), (110, 3), (110, 7)]),
    ]
    tested = 0
    for n, g, r, specs in examples:
        D = set(range(n-r, n))
        W = {g*a//b for a, b in specs}
        V = W | {g*q for q in range(1, n-r)}
        need(len(W) == len(specs) <= r and all(g % b == 0 and gcd(a, b) == 1 for a, b in specs))
        prices0 = {q: raw_E(n, g, q, V) for q in D}
        for choose in (min, max):
            P, B, counts = charges(n, g, D, W, choose)
            totals = [x+y for x, y in zip(totals, counts)]
            for q in D:
                d = n-q
                need(4*q > 3*n)
                ell = F(len(slots(n, q)), q)
                lifts = [1+i*q for i in range(g)]
                good = [U for U in lifts if all(U % p for p in P[q])]
                need(discount(P[q]) == F(len(good), g))
                cap = min(d, d*ell + 2**len(factors(q)))
                need(prices0[q] >= discount(P[q])*R(n, q)-4*d*ell-F(2*n, q)*B[q]*cap, n, q)
                tested += 1
    need(all(totals))
    print('Outsiders screened', outsider_count, 'full price comparisons', tested)
    print('j=0, 0<j<b, j>=b incidences, multiple incidences per outsider, pairing equalities (inc. both choices)', *totals)



def single_loss(n, w):
    # Direct intersection of each disjoint positive strip with the w hit. Reflection doubles it.
    q = n-1
    loss = F(0)
    for U in range(2*q):
        if gcd(U, q) != 1:
            continue
        t = -pow(U, -1, q) % q
        center = w*U//(2*q)
        for m in range(center-1, center+3):
            shift = n*(2*q*m-w*U)
            if shift+2*q <= 0 or t*(shift-2*q) >= w:
                continue
            left = max(0, F(shift-2*q, w))
            right = min(F(1, t), F(shift+2*q, w))
            loss += max(0, right-left)
    return F(n, q)*loss


def sharpness():
    for n in (7, 31, 211):
        q = n-1
        need(prod(factors(q)) == q and q % 6 == 0)
        need(min((e(n, t), t) for t in top(n)) == (R(n, q), q))
        template = set(range(2, 2*q, 2))
        outsiders = set(range(1, 9*n//4+1))-template-{2*q}
        values = {w: single_loss(n, w) for w in outsiders}
        need(values[2*n] == 2 and all(0 <= v < 2 for w, v in values.items() if w != 2*n))
        actual = outsiders if n <= 31 else [2*n]
        for w in actual:
            need(n*n*O.exact_p_N(template | {w}, n) == R(n, q)-values[w], n, w)
        print('Primorial n, outsiders at q=n-1, actual measures, unique best outsider, loss',
              n, len(values), len(actual), 2*n, values[2*n])


if __name__ == '__main__':
    controls()
    finite()
    test_height()
    test_allocation()
    test_charges()
    sharpness()
    import fixed_r
    for g in (1, 2):
        fixed_r.complete(g)
    print('Establishes: the exact price e_q on 740 full-height lists, all 3,094 lists for n=3..6, the doubled-grid')
    print('and allocation constructions of minimum.md on the listed n, and the constants B_1(r), B_2(r) for r<=6.')
    print('Does not establish: any asymptotic statement. The o(1) terms, the limit law (A) and the CRT')
    print('constructions of transition.md are analytic, and the strip estimates are inputs.')
