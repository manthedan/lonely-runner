"""Exact Wave 73E controls. All limiting arguments are in the blueprint."""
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


def energy(labels, n):
    return F(2, n)*sum(F(gcd(a, c), max(a*d, c*b))
                       for a, b in labels for c, d in labels)


def lifts(labels, n, g, y):
    return F(sum(n*oracle.dist_to_int((i+y)*F(a, b)) <= 1
                 for a, b in labels for i in range(g)), g)


def rows():
    n, g, p = 13, 30, 29
    check(prime(p) and 2*n < p < 3*n)
    sets = [[(1, 2), (1, 3), (1, 5), (2, 3), (3, 5)],
            [(2, 3), (4, 5), (6, 5), (8, 3), (10, 1)],
            [(1, 1), (2, 1), (3, 1), (5, 1)]]
    for labels in sets:
        speeds = [g*a//b for a, b in labels]
        points = {F(0), F(1)}
        for a, b in labels:
            check(gcd(a, b) == 1 and g%b == 0)
            points.update(F(n*j+sign*b, a*n)%1 for j in range(a) for sign in (-1, 1))
        pts = sorted(points)
        mean = F(2*len(labels), n)
        var = first = F(0)
        for l, r in zip(pts, pts[1:]):
            y = F(l+r, 2)
            count = lifts(labels, n, g, y)
            direct = sum(F(sum(n*abs(a*y-j) <= b for j in range(-b, a+b+1)), b)
                         for a, b in labels)
            check(count == direct)
            var += (r-l)*(count-mean)**2
            first += (r-l)*count
        en = energy(labels, n)
        check(first == mean and var <= en)
        check(oracle.exact_p_N(speeds, n) >= 1-mean)
        for h in (2, 3, 5):
            scaled = [(h*a//gcd(h, b), b//gcd(h, b)) for a, b in labels]
            check(energy(scaled, n) <= h*h*en)
        d = 0
        for a, _ in labels:
            d = gcd(a, d)
        variation = 2*sum(F(a, b*d) for a, b in labels)
        for x in (F(-1), F(0), F(5, 7)):
            err = F(sum(abs(lifts(labels, n, g, F(i, p)+F(x, n*n))-mean)
                        for i in range(1, p)), p)
            check(max(0, err-F(variation, p))**2 <= en)
    return len(sets)


def dispersed():
    # M=2 and 4. Check the whole family symbolically via reduced fractions.
    for m in (1, 2):
        M = 2**m
        n = M**10
        A = [a for a in range(M**3, 2*M**3) if prime(a)][:M*M*m]
        B = [b for b in range(M**6+1, M**8) if prime(b)]
        steps = [b*((n+b-1)//b) for b in B]
        check(len(steps) == len(set(steps)) and all(n <= s < 2*n for s in steps))
        check(len(A)*len(B) < n//2)
        check(all(1 <= a*(s//b) <= 2*n
                  and F(a*(s//b), s) == F(a, b) and gcd(a, b) == 1
                  for a in A for b, s in zip(B, steps)))
        load = sum(F(1, b) for b in B)
        check(load > F(1, 4))
        for i in range(6*m, 8*m):
            group = [b for b in B if 2**i <= b < 2**(i+1)]
            mass = sum(F(1, b) for b in group)
            check(2**i*(mass-F(mass**2, 2)) >= F(len(group), 4))
        # At t=(1+1/n)/g the anchor indices have nonzero residues mod n.
        last = n-1-len(A)*len(B)
        check(1 <= last < n)
        check(all(oracle.dist_to_int(F(j*(n+1), n)) >= F(1, n)
                  for j in range(1, last+1)))
        check(all(oracle.dist_to_int(F(a*(n+1), b*n)) >= F(1, n)
                  for a in A for b in B))
        if m == 1:
            labels = [(a, b) for a in A for b in B]
            check(energy(labels, n) < F(1, 4))
            check(all(oracle.dist_to_int(F(a, b)) > F(1, n) for a, b in labels))
    return len(A), len(B)


P = (2, 3, 5, 7, 11, 13, 17, 19)
PACK = F(1065, 10000)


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
            if p*x <= 1000:
                smooth.append(p*x)
    smooth.sort()
    check(len(smooth) == len(set(smooth)) == 331)
    events = defaultdict(list)
    for s in smooth:
        events[11*s].append((s, 0))
        events[20*s].append((0, s))
        for d in range(12, 20):
            events[d*s]
        for d in range(2, 20):
            for t in range(2, d):
                w, rem = divmod(d*s, t)
                if rem == 0 and 11*w < 20*s and w <= 1000:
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
    check(len(events) == 1476 and (10**6*total)//1 == 106747)
    return len(events), (10**6*total)//1


def moment(m, power):
    check((1+F(1, 10000))**(power-1) <= 2)
    val = F(10000, 9999)**(1 if power == 1 else 2*power)
    for p in range(m, 10001):
        if prime(p):
            val *= 1+F(F(p, p-1)**power-1, p)
    return val


def price(g, q):
    if g == 4:
        return 6
    if g == 6:
        return 10 if q%5 == 0 else 8
    return max(16, 18*int(q%3 == 0), 20*int(q%5 == 0), 22*int(q%11 == 0))


def free_orders():
    for g in (4, 6, 12):
        for f in range(1, g):
            # f | GQ forces f/gcd(f,G) | Q
            candidates = [e for e in range(1, g) if e%f == 0 and gcd(e, g) == gcd(f, g)]
            check(2*f*len(candidates) <= price(g, f//gcd(f, g)))
        Y = F(301, 240)*F(207, 200)*(F(6, 7) if g%3 == 0 else 1)
        check(F(3, 20)*F(2*(g-1), oracle.euler_phi(g))*Y < 1)
        if g == 4:
            check(F(1, 4)*3*Y < 1)
        else:
            avg = sum(pr*price(g, d)*F(d//gcd(d, 3), oracle.euler_phi(d//gcd(d, 3)))
                      for d, pr in law((3, 5, 11)))
            check(avg == (F(9879, 1100) if g == 6 else F(5693, 300)))
            check(avg*F(43, 42)*F(207, 200)*F(110, 111) < 5*oracle.euler_phi(g))


BLOCK = [u for u in range(1, 81) if core(u) == 1]
GAPS = [(u, v) for u, v in zip(BLOCK, BLOCK[1:]) if 11*u < 10*v]
MARKS = law((3, 5, 7, 11, 13, 17, 19, 23))
TAIL = F(9, 1000)


def moments():
    check(moment(11, 1) < F(207, 200) and moment(29, 1) < 1+TAIL)
    check(moment(11, 15) < F(11, 5) and moment(11, 20) < F(17, 5))
    Z = law((3, 5, 7))
    check(sum(pr*F(d, oracle.euler_phi(d)) for d, pr in Z) == F(301, 240))
    check(len(GAPS) == 15 and max(GAPS)[1] <= 40 and 40 in BLOCK and 80 in BLOCK)
    length = sum(F(10, 11*u)-F(1, v) for u, v in GAPS)
    check(length == F(1825, 2772))
    check(F(32, 77)*F(5, 2) == F(80, 77))
    for r, cap in ((1, F(97, 100)), (F(97, 100), F(84, 100)), (F(84, 100), F(72, 100))):
        check(length+(1-length)*F(F(7, 200), F(80, 77*r)-1) < cap)
    check(length+(1-length)*F(17, 5)*F(77*72, 80*100)**20 < F(2, 3))
    check((1-length)*F(17, 5)*F(77*2, 80*3)**20 < F(1, 5000))
    Y15 = F(11, 5)*sum(pr*F(d, oracle.euler_phi(d))**15 for d, pr in Z)
    check(F(1, 60)*F(14, 15)**14*Y15*F(8, 15)**15 < F(1, 400))
    free_orders()
    return len(GAPS)


def piece(group, test):
    # Input is the score bound divided by n on this group and 3-mark.
    changes = defaultdict(F)
    for u, v in (GAPS[1:] if group == 'B' else GAPS[:1]):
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


def old_bound():
    r, e = F(5, 8), F(7, 40)
    counts = []
    for group in 'ABC':
        value = F(0)
        for u, v in (GAPS[1:] if group == 'B' else GAPS[:1]):
            i = max(j for j in range(1, u+1) if core(j) == 1 and (j%2 == 0 or u == 1))
            for d, pr in law((3, 5, 7, 11, 13)):
                score = r if group == 'A' else 2*(r-e)
                score += F(r, 5)*(int(group == 'A')+int(i*d%3 == 0))
                w = F(score*d, oracle.euler_phi(2*i*d))
                l, h = F(1, v), F(10, 11*u)
                value += pr*min(h-l, max(0, w-l)+F(19*w, 1000))*(1 if u > 1 else F(1, 2))
        counts.append(value)
    check(counts[0]+counts[1]+min(counts[2], e+F(3, 100))-r == F(749422, 309684375))


def sweep():
    old_bound()
    A, B, C = [[piece(g, i) for i in range(2)] for g in 'ABC']
    total = []
    for odd, loss in ((F(0), F(9, 44)-PACK), (F(1, 5), F(1, 50)), (F(1, 6), F(3, 100))):
        def upper(b, c, d):
            y = 2*(b-c)

            def val(G):
                return G[0](y)+G[1](y+F(b, 5))

            high = F(1, 5000)*F(3*b, 2)**20
            free = F(1, 400)*F(3*b, 2)**15
            return (A[0](b*(1+odd))+A[1](b*(1+2*odd))+val(B)
                    +min(val(C), d+loss+free)+high)

        start = F(1, 20)
        check(upper(start, 0, 1) < start)
        todo = [(start, F(2, 3), F(0), F(2, 3))]
        count = 0
        while todo:
            a, b, c, d = todo.pop()
            if c > b:
                continue
            if upper(b, c, d) < a:
                count += 1
                continue
            check(max(b-a, d-c) > F(1, 10**6), a, b, c, d)
            if b-a >= d-c:
                mid = F(a+b, 2)
                todo.extend([(a, mid, c, d), (mid, b, c, d)])
            else:
                mid = F(c+d, 2)
                todo.extend([(a, b, c, mid), (a, b, mid, d)])
        total.append(count)
    check(total == [278, 332, 338])
    return total


def unit_checks():
    count = 0
    for n in (11, 19, 28, 38):
        for g in (2, 4, 6, 12):
            for q in range(1, n):
                m = g*q
                units = [a for a in range(m) if gcd(a, m) == 1]
                for v in range(1, 20*(n-1)+1):
                    if v%m:
                        hits = sum(n*min(v*a%m, -v*a%m) < m for a in units)
                        check(hits <= ((2 if g == 2 else price(g, q)) if v%g else 0))
                    if g != 2 or 2*q <= n:
                        continue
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


def witness(n, p):
    S = [s for s in range(2, n, 2) if n < 4*s and 10*s < 3*n]
    T = [t for t in range(2, n, 2) if 5*t > n and 40*t < 9*n and t%3]
    Q = 2*p
    pairs = [(2*s, 3*s, 6*s) for s in S]+[(3*t, 4*t, 12*t) for t in T]
    holes = {Q} | {a for x, y, _ in pairs for a in (x, y)}
    r = len(holes)
    m, off = len(pairs), r//5
    V = [2*j for j in range(1, n) if j not in holes]+[2*j for x, y, j in pairs]
    V += [2*(n+1-n%2+2*i) for i in range(r-m-off)]+[2*i+1 for i in range(off)]
    check(len(set(V)) == len(V) == n-1 and max(V) <= 20*(n-1))
    check(r == 2*m+1 and sum(v%2 for v in V) == off)
    check(prime(p) and p%3 and all(v%(2*Q) for v in V))
    check(oracle.euler_phi(2*Q) == 2*p-2 >= max(holes-{Q}))
    check(all(n < 2*q and 11*q <= 10*n and q%2 == 0 and n%q for q in holes))
    check(all(j%x == j%y == 0 for x, y, j in pairs))
    E = sum(v >= 2*n and v%4 == 0 for v in V)
    check(E == m and 100*(2*m-E) > 3*n)
    if n == 38:
        check((r, off, E) == (5, 1, 2))
        check(oracle.exact_L(V) == (F(3, 83), F(27, 83)))
    # The same free order gives a direct oracle witness on larger instances.
    check(any(all(oracle.dist_to_int(F(a*v, 2*Q)) >= F(1, n) for v in V)
              for a in range(1, 2*Q) if gcd(a, 2*Q) == 1))
    return (r, off, E)


def controls():
    check(oracle.verify_239_240_exact() and oracle.verify_f_kill_mass()
          and oracle.verify_g2_barrier_exact())
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for speeds, n in oracle.CANONICAL_SETS.values():
        check(0 <= oracle.exact_p_N(speeds, n) <= 1)
    return len(oracle.CANONICAL_SETS)


if __name__ == "__main__":
    print("PASS oracle controls", controls())
    print("PASS lift energy and prime bins", rows(), dispersed())
    print("PASS free, shifted and even numerators", unit_checks())
    print("PASS moments and gaps", moments())
    print("PASS packing endpoints and floor in millionths", packing())
    print("PASS envelope cells", sweep())
    print("PASS edits", witness(38, 17), [witness(221*p//100, p) for p in (173, 401, 1009)])
