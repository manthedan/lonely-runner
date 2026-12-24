"""Exact Wave 74E checks. Packing and piecewise sweeps adapted from Wave 73E."""
from fractions import Fraction as F
from collections import defaultdict
from bisect import bisect_right
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError as exc:
    if exc.name != "oracle":
        raise
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(test, *info):
    if not test:
        raise ValueError(info)


def gcd(x, y):
    while y:
        x, y = y, x % y
    return abs(x)


def prime(p):
    d = 2
    while d*d <= p:
        if p % d == 0:
            return False
        d += 1
    return p >= 2


def core(v):
    for p in (2, 3, 5, 7):
        while v % p == 0:
            v //= p
    return v


def law(primes):
    out = [(1, F(1))]
    for p in primes:
        out = [(d*a, pr*b) for d, pr in out
               for a, b in ((1, F(p-1, p)), (p, F(1, p)))]
    return out


P = (2, 3, 5, 7, 11, 13, 17, 19)
PACK = F(1076, 10000)


def half_pack(graph, right):
    # Initialize using an independent set, then exchange a half unit
    # for several feasible half units. Prices are doubled integers.
    choices = {s: [s*d for d in range(2, 20) if s*d < right] for s in graph}
    cap = {j: 2 for row in choices.values() for j in row}
    order = []
    work = {s: row.copy() for s, row in graph.items()}
    while work:
        x = min(work, key=lambda v: (len(work[v]), -v))
        order.append(x)
        for w in list(work[x]):
            for z in work.pop(w):
                if z in work:
                    work[z].remove(w)
    weights = dict.fromkeys(graph, 0)

    def add(x, amount):
        weights[x] += amount
        for j in choices[x]:
            cap[j] -= amount

    for x in order:
        add(x, 2)
    for _ in range(2):
        for x in order:
            if not weights[x]:
                continue
            add(x, -1)
            passed = []
            for w in sorted(graph[x]-{x}, key=lambda v: (len(graph[v]), v)):
                if min(cap[j] for j in choices[w]) > 0:
                    passed.append(w)
                    add(w, 1)
            if len(passed) <= 1:
                for w in passed:
                    add(w, -1)
                add(x, 1)
    # Reconstruct every constraint directly, independently of the graph.
    used = defaultdict(int)
    for s, weight in weights.items():
        check(0 <= weight <= 2 and 11*s < right <= 20*s)
        for j in range(2*s, right, s):
            used[j] += weight
    check(max(used.values()) <= 2)
    return F(sum(weights.values()), 2)


def packing():
    smooth = [1]
    for p in P:
        for x in smooth:
            if p*x <= 1800:
                smooth.append(p*x)
    smooth.sort()
    check(len(smooth) == len(set(smooth)))
    events = defaultdict(list)
    for s in smooth:
        events[11*s].append((s, 0))
        events[20*s].append((0, s))
        for d in range(12, 20):
            events[d*s]
        for d in range(2, 20):
            for t in range(2, d):
                w, rem = divmod(d*s, t)
                if rem == 0 and 11*w < 20*s and w <= 1800:
                    events[max(11*w, d*s)].append((s, w))
    graph = {}
    total = F(0)
    last = 0
    for z, evt in sorted(events.items()):
        if graph:
            check(set(graph) == {s for s in smooth if 11*s <= last and z <= 20*s})
            total += half_pack(graph, z)*F(5*(z-last), z*last)
        last = z
        for x, y in evt:
            if not y:
                graph[x] = {x}
            if not x:
                for w in graph.pop(y):
                    if w != y:
                        graph[w].remove(y)
        for x, y in evt:
            if x and y:
                graph[x].add(y)
                graph[y].add(x)
    for p in P:
        total *= F(p-1, p)
    check(not graph and total > PACK, total)
    check(len(events) == 1990 and (10**6*total)//1 == 107614)
    return len(events), (10**6*total)//1


def moment(m, power):
    check((1+F(1, 10000))**(power-1) <= 2)
    val = F(10000, 9999)**(1 if power == 1 else 2*power)
    for p in range(m, 10001):
        if prime(p):
            val *= 1+F(F(p, p-1)**power-1, p)
    return val


BLOCK = [u for u in range(1, 81) if core(u) == 1]
GAPS = [(u, v) for u, v in zip(BLOCK, BLOCK[1:]) if 11*u < 10*v]
MARKS = law((3, 5, 7, 11, 13, 17, 19, 23))
TAIL = F(9, 1000)


def piece(group, test, limit=36):
    # Input is the score bound divided by n on this group and 3-mark.
    changes = defaultdict(F)
    for u, v in (GAPS[1:] if group == 'B' else GAPS[:1]):
        if u > limit:
            continue
        i = max(j for j in range(1, u+1) if core(j) == 1 and (j%2 == 0 or u == 1))
        check(2*i >= v)
        l, h = F(1, v), F(10, 11*u)
        for d, pr in MARKS:
            if test != int((i*d)%3 == 0):
                continue
            a = F(d, oracle.euler_phi(2*i*d))
            check(a*F(11, 100) <= l)
            if u == 1:
                pr = F(pr, 2)
            changes[0] += pr*a*TAIL
            if (1+TAIL)*l < h:
                changes[F(l, a)] += pr*a
                changes[F(h, a*(1+TAIL))] -= pr*a*(1+TAIL)
            else:
                changes[F(h-l, a*TAIL)] -= pr*a*TAIL
    slope = value = x = F(0)
    knots, slopes, values = [], [], []
    for t, jump in sorted(changes.items()):
        value += slope*(t-x)
        x, slope = t, slope+jump
        check(slope >= 0)
        knots.append(x)
        slopes.append(slope)
        values.append(value)
    check(slope == 0)

    def calc(t):
        index = bisect_right(knots, t)-1
        check(index >= 0)
        return values[index]+slopes[index]*(t-knots[index])

    return calc


def controls():
    check(oracle.verify_239_240_exact() and oracle.verify_f_kill_mass()
          and oracle.verify_g2_barrier_exact())
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for speeds, n in oracle.CANONICAL_SETS.values():
        check(0 <= oracle.exact_p_N(speeds, n) <= 1)
    return len(oracle.CANONICAL_SETS)


ALPHA = F(13, 50)
FREE = F(302, 100000)
CUT = F(557, 1000)
SWITCH = F(17, 25)


def moments():
    # The estimates for the Euler tail use all integers beyond 10000.
    for m, j, bound in ((11, 1, F(207, 200)), (29, 1, 1+TAIL),
                        (11, 20, F(17, 5)), (11, 35, 26), (29, 40, 2)):
        check(moment(m, j) < bound)
    check(len(GAPS) == 15 and max(GAPS)[1] <= 40 and 40 in BLOCK and 80 in BLOCK)
    length = sum(F(10, 11*u)-F(1, v) for u, v in GAPS)
    check(length == F(1825, 2772))
    check(all(1009*11*u < 10000*v for u, v in GAPS))
    for rho, cap in ((F(1), F(3, 4)), (F(3, 4), SWITCH)):
        high = F(1, 80)
        for u, v in zip(BLOCK, BLOCK[1:]):
            l, h = max(F(1, v), F(10, 11*u)), F(1, u)
            for d, pr in law((3, 5, 7)):
                w = F(2*ALPHA*rho*d, oracle.euler_phi(2*u*d))
                high += pr*min(h-l, max(0, w-l)+F(7*w, 200),
                               F(17*w, 100)*F(19*w, 20*l)**19)
        check(length+high < cap)
    free = F(0)
    for d, pr in MARKS:
        w = F(2*ALPHA*CUT*d, oracle.euler_phi(d))
        free += F(pr, 2)*min(F(9, 22), max(0, w-F(1, 2))+TAIL*w,
                             F(w, 20)*F(39*w, 20)**39)
    check(free < FREE)
    return len(GAPS), (10**6*free)//1


def sweep():
    A, B, C = [[piece(g, i) for i in range(2)] for g in 'ABC']
    partial = [piece('B', i, 6) for i in range(2)]
    untested = [sum(F(10, 11*u)-F(1, v) for u, v in GAPS if u > m) for m in (36, 6, 1)]

    def upper(b, c, d, route):
        y = 2*(b-c)

        def val(group):
            return group[0](y)+group[1](y+ALPHA*b)

        high = 26*(1-F(1825, 2772))*F(77*ALPHA*b, 16)**35
        cap = F(9, 44)
        if route == 0:
            cap = val(C)
        elif route == 1:
            cap = min(cap, d+F(9, 44)-PACK+FREE)
        low = (val(B), val(partial), 0)[route]+untested[route]
        return A[0](b)+A[1](b)+low+cap+high

    start = F(1, 25)
    check((2+ALPHA)*start < F(11, 100))
    check(upper(start, 0, 0, 0) < start)
    endpoints = [start, F(1, 4), CUT, SWITCH]
    total = []
    for route, (lo, hi) in enumerate(zip(endpoints, endpoints[1:])):
        todo = [(lo, hi, F(0), hi if route == 1 else F(0))]
        count = 0
        while todo:
            a, b, c, d = todo.pop()
            if c > b:
                continue
            if upper(b, c, d, route) < a:
                count += 1
                continue
            check(max(b-a, d-c) > F(1, 10**7), a, b, c, d, upper(b, c, d, route)-a)
            if b-a >= d-c:
                mid = F(a+b, 2)
                todo.extend([(a, mid, c, d), (mid, b, c, d)])
            else:
                mid = F(c+d, 2)
                todo.extend([(a, b, c, mid), (a, b, mid, d)])
        total.append(count)
    check(total == [3, 1537, 8], total)
    return total


def price(g, d, v):
    m = g*d
    f = gcd(v, m)
    count = sum(gcd(j, m) == f for j in range(1, g))
    return 2*count*oracle.euler_phi(m)//oracle.euler_phi(m//f)


def dual():
    sizes = []
    for g, modulus, target in ((2, 1, F(2)), (4, 9, F(5, 2)), (6, 300, F(53, 20)),
                               (12, 5336100, F(84323, 30800))):
        M = 1
        ds = [1]
        for p in range(2, g):
            if not prime(p):
                continue
            a = p
            while a < g:
                a *= p
            a //= gcd(a, g)
            M *= a
            for t in ds:
                if t%a:
                    ds.append(t*p)
        check(M == modulus and len(set(ds)) == len(ds))
        check(all(M%d == 0 for d in ds))
        law_d = [(d, F(oracle.euler_phi(M//d), M)) for d in ds]
        check(sum(pr for d, pr in law_d) == 1)
        types = {d*j for d in ds for j in range(1, g+1) if g%j == 0 and (d*j)%g}
        mx = max(sum(pr*F(d*price(g, d, v), oracle.euler_phi(g*d))
                     for d, pr in law_d) for v in types)
        check(mx == target, g, mx)
        tail = F(207, 200)
        for p in (3, 5, 7):
            if p >= g:
                tail *= 1+F(1, p*(p-1))
        if g == 12:
            tail *= F(110, 111)
        check(mx*tail < F(17, 6))
        for q in range(1, 21):
            m = g*q
            units = [a for a in range(m) if gcd(a, m) == 1]
            for v in range(1, 2*m+1):
                if v%g == 0:
                    continue
                # Count each signed residue individually, even at q=1.
                actual = sum(sum((v*a-j)%m == 0 for j in range(1, g))*2 for a in units)
                cost = price(g, gcd(M, q), gcd(g*M, v))
                check(actual == price(g, q, v) <= cost)
                for b in (2, 3, 5):
                    bigger = price(g, gcd(M, b*q), gcd(g*M, v))
                    check(bigger*len(units) <= cost*oracle.euler_phi(b*m))
        sizes.append((len(ds), len(types)))
    return sizes


def rows():
    # The interval check at the two endpoints certifies all x by affinity.
    counts = []
    for n in (16, 64, 257):
        primes = [p for p in range(2*n+1, 3*n) if prime(p)]
        check(2*len(primes) < n)
        for p in primes:
            for sign in (-1, 1):
                x = F(sign, 3)
                check(abs(F(p*x, n*n)) < F(1, n))
                for a in (1, p//2, p-1):
                    check(oracle.dist_to_int(p*(F(a, p)+F(x, n*n))) < F(1, n))
        for width in (1, 2):
            labels = [j*p for p in primes for j in range(1, width+1)]
            check(len(set(labels)) == len(labels) < n)
            speeds = list(range(1, n-len(labels)))+labels
            check(all(oracle.dist_to_int(F(v, n)) >= F(1, n) for v in speeds))
            if n == 16 and width == 1:
                check(oracle.exact_L(speeds) == (F(1, 12), F(1, 12)))
        counts.append(len(primes))
    return counts


def edit_examples():
    for g, num in zip((2, 4, 6, 12), (5, 5, 7, 13)):
        speeds = [g*j for j in list(range(1, 12))+[18, 19, 20, 21]]+[1, 3]
        check(all(v%(g*q) for q in range(12, 18) for v in speeds))
        check(sum(v%g != 0 for v in speeds) == 2)
        check(oracle.exact_L(speeds) == (F(1, 12), F(num, 12*g)))
    result = []
    for n, Q, bad in ((100, 82, 86), (1000, 842, 886)):
        C = [q for q in range(2, n, 2) if n < 2*q and 11*q <= 10*n]
        B = list(range(n//3+1, n//3+1+13*len(C)//37))
        r = len(B)+len(C)
        check(4*r >= n and r*1000 < 557*n and F(1, 4) < F(len(B), r) <= ALPHA)
        check(Q in C and bad in C and Q < bad and prime(Q//2) and prime(bad//2))
        check(2*max(B) <= Q-2 and all(3*q > n and 11*2*q <= 10*n for q in B))
        speeds = [2*j for j in range(1, n) if j not in B+C]
        speeds += [2*q*(11 if q == Q else 2) for q in C]+list(range(1, 2*len(B), 2))
        check(len(set(speeds)) == len(speeds) == n-1 and max(speeds) <= 20*(n-1))
        check(all(any(v%(2*q) == 0 for v in speeds) for q in B+C))
        check(all(oracle.euler_phi(4*q) <= Q-2 for q in B))
        check(oracle.euler_phi(2*bad) > max(Q-2, 2*len(B)))
        admissible = []
        for q in range(n//2+1, n):
            x = min(F(n-q, n), F(2*n-q, 10*n))
            if all(v%(2*q) or v*x >= 2*q for v in speeds):
                admissible.append(q)
        check(admissible == [Q], admissible)
        x = min(F(n-Q, n), F(2*n-Q, 10*n))
        t = next(F(a+F(x, n), 2*Q) for a in range(1, 2*Q) if gcd(a, 2*Q) == 1
                 and all(oracle.dist_to_int(v*F(a+F(x, n), 2*Q)) >= F(1, n) for v in speeds))
        result.append((r, len(B), t))
    return result


def unit_checks():
    count = 0
    for n in (11, 19, 28, 38):
        for q in range(n//2+1, n):
            m = 2*q
            units = [a for a in range(m) if gcd(a, m) == 1]
            for v in range(1, 20*(n-1)+1):
                x = min(F(n-q, n), F(2*n-q, 10*n))
                if v%m == 0 and v*x < m:
                    continue
                scale = x.denominator*n
                period = scale*m

                def hits_at(a):
                    num = v*(a*scale+x.numerator)
                    return n*min(num%period, -num%period) < period

                hits = sum(hits_at(a) for a in units)
                eligible = v >= 2*n and gcd(v//2, q) == 1
                if v%2:
                    check(hits <= 2+int(q%3 == 0))
                else:
                    check(hits <= ((2 if q%2 == 0 else 1) if eligible else 0))
                if q%2 and (v%q or v*x >= m):
                    even = sum(hits_at(2*a) for a in range(q) if gcd(a, q) == 1)
                    check(even <= int(v%2 == 1 or eligible))
                count += 1
    return count


if __name__ == "__main__":
    print("PASS oracle controls", controls())
    print("PASS prime windows", rows())
    print("PASS divisibility laws and types", dual())
    print("PASS shifted rows and examples", unit_checks(), edit_examples())
    print("PASS gaps and free bound in millionths", moments())
    print("PASS packing events and density in millionths", packing())
    print("PASS envelope cells", sweep())
