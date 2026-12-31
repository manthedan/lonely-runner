"""Exact local controls for the Phase 3 window argument. No asymptotic extrapolation."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations
from math import gcd, lcm, prod
from pathlib import Path
import sys

# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import (CANONICAL_SETS, dist_to_int, exact_L, exact_p_N, euler_phi,
                    verify_f_kill_mass, verify_239_240_exact, verify_g2_barrier_exact)


def check(condition, *reason):
    if not condition:
        raise ArithmeticError(reason)


def oracle_controls():
    check(verify_f_kill_mass() and verify_239_240_exact() and verify_g2_barrier_exact(), "barrier fixtures")
    check(exact_L([1, 3, 4, 7])[0] == F(1, 5), "EX_COPRIME_1347")
    values = [exact_p_N(v, n + 1) for v, n in CANONICAL_SETS.values()]
    check(len(values) == 10 and values.count(0) == 2, "canonical p")
    print("oracle", "canonical", len(values), "zero length", values.count(0), "extra controls 4")


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def powerset(a):
    for r in range(len(a)+1):
        yield from combinations(a, r)


def mask(q, predicate):
    return sum(1 << k for k in range(q) if predicate(k))


def common_conditioning():
    # N*s=1, M/8=16. Small a=5 and large a=5t have actual contacts at x.
    Q, N = 72, 16384
    t = Q*N + 1
    x = F(t+1, 5*t)
    orders = [b for b in divisors(Q) if 1 < b < 16]
    full = (1 << Q) - 1
    tests = [(), (2,), (3, 4), (4, 6, 9), (8, 9, 12), (6, 12, 18, 24, 36), (72,)]
    for b in divisors(Q)[1:]:
        for a, j in ((5, 1), (5*t, t+1)):
            check(gcd(a, b) == 1 and abs(a*x-j)*N <= b, "contact")
            check(mask(Q, lambda k: dist_to_int(F(a, b)*(k+x))*N <= 1)
                  == mask(Q, lambda k: (a*k+j) % b == 0), "actual CRT", b)
    passed = [mask(Q, lambda k: all((5*k+1) % b for b in subset)) for subset in powerset(orders)]
    count = increases = 0
    for targets in tests:
        # Independent comparison by inclusion-exclusion. A simultaneous win costs 1/phi(lcm).
        upper = sum((F((-1)**(len(sub)+1), euler_phi(lcm(*sub)))
                     for sub in powerset(targets) if sub), F(0))
        check(0 <= upper <= 1, "upper")
        for delta in range(Q):
            hit = mask(Q, lambda k: any((k+delta) % b == 0 for b in targets))
            for ok in passed:
                check(ok and (ok & full) == ok, "positive conditioning")
                both = (hit & ok).bit_count()
                check(both*upper.denominator <= ok.bit_count()*upper.numerator, "G3 domination", delta)
                count += 1
                increases += both*Q > hit.bit_count()*ok.bit_count()
    check(increases > 0, "must see inflation")
    print("W4 common conditioning vs G3, comparisons and strict inflations", count, increases)


def contacts(N, R, Q, x):
    rows = {}
    for b in divisors(Q)[1:]:
        if 2*b >= N:
            continue
        reps = {}
        for a in range(1, 1+N//(8*R)):
            if gcd(a, b) != 1:
                continue
            j = (a*x + F(1, 2)) // 1
            if abs(a*x-j)*N <= b:
                z = (-j*pow(a, -1, b)) % b
                reps.setdefault(z, a)
        if reps:
            rows[b] = reps
    return rows


def projected_geometry():
    groups = moments = genuine = 0
    for N, R, x in ((720, 1, F(7, 31)), (720, 2, F(13, 32)), (1440, 3, F(53, 181)),
                    (720, 2, F(1, 17)), (1080, 1, F(121, 303)), (900, 2, F(0))):
        rows = contacts(N, R, 360, x)
        G = sum(F(sum(vals.values()), N*b) for b, vals in rows.items())
        check(sum(F(len(v)**2, b*b) for b, v in rows.items() if b >= R) <= 28*G+F(2, R), "energy")
        for b, vals in rows.items():
            for d in divisors(b):
                bins = defaultdict(list)
                for k, a in vals.items():
                    bins[k % d].append(a)
                for bucket in bins.values():
                    n = len(bucket)
                    check(n*(n-1)*d*N <= 14*b*sum(bucket), "energy in prefix", d, b)
                    for i, a in enumerate(sorted(bucket)):
                        check(i*d*N <= 7*a*b, "angular", b, d, i)
                    groups += 1
                    genuine += d > 1 and n >= 2
        for p, q, P, Q in ((2, 3, 8, 9), (3, 2, 9, 8), (2, 5, 8, 5), (5, 2, 5, 8),
                           (3, 5, 9, 5), (5, 3, 5, 9)):
            chosen = [(u, v) for u in divisors(P)[1:] for v in divisors(Q)[1:] if u*v in rows]
            D = len(chosen)
            g = sum(F(sum(rows[u*v].values()), N*u*v) for u, v in chosen)
            w = sum(F(len(rows[u*v]), u*v) for u, v in chosen)
            first = second = F(0)
            for z in range(Q):
                small = large = F(0)
                for u, v in chosen:
                    n = sum(k % v == z % v for k in rows[u*v])
                    small += F(int(n > 0), u)
                    large += F(max(n-1, 0), u)
                check(small*p <= D, "tiny jump")
                first += small + large
                second += large**2
            check(first == Q*w and second <= 14*D*Q*g, "projected second moment", p, q)
            moments += 1
    check(genuine, "no projected collision")
    print("Steps 4/6/10 prefix groups, nonsingleton projected groups, moment tests", groups, genuine, moments)


def reveal():
    # Synthetic small thresholds exercise both branches, using genuine contacts.
    P = {2: 4, 3: 9, 5: 5}
    Q, N, theta = prod(P.values()), 480, F(1, 3)
    trials = caps = trims = marginal = 0
    for x in (F(1, 2), F(1, 3), F(31, 74), F(7, 17), F(13, 37), F(11, 42)):
        rows = contacts(N, 3, Q, x)
        for order in permutations(P):
            old, mu = 1, {0: F(1)}
            ratio = {0: F(1, 2) if 2 in rows else F(1)}
            union_risk = F(0)
            for p in order:
                new = old*P[p]
                final = [b for b in rows if b >= 3 and new % b == 0 and old % b != 0]
                nxt = {}
                next_ratio = {}
                for k, probability in mu.items():
                    menu = [i for i in range(k, new, old) if p != 2 or 2 not in rows or i % 2 not in rows[2]]
                    check(menu, "initial restrictions")
                    kept = [i for i in menu if all(i % b not in rows[b] for b in final)]
                    if len(menu)-len(kept) > theta*len(menu):
                        caps += 1
                        union_risk += probability
                        kept = menu
                    elif len(menu) != len(kept):
                        trims += 1
                    for i in kept:
                        nxt[i] = F(probability, len(kept))
                        next_ratio[i] = ratio[k]*F(len(kept), len(menu))
                old, mu, ratio = new, nxt, next_ratio
            check(old == Q and sum(mu.values()) == 1, "sampling mass")
            check(all(w*ratio[k]*Q == 1 for k, w in mu.items()), "L5 likelihood")
            actual = sum(w for k, w in mu.items() if any(k % b in rows[b] for b in rows))
            check(actual <= union_risk, "unaccounted failure")
            for d in divisors(Q):
                hist = Counter()
                for k, w in mu.items():
                    hist[k % d] += w
                check(max(hist.values())*euler_phi(d) <= F(3, 2)**sum(d % p == 0 for p in P), "S4 laws")
                marginal += d
            trials += 1
    check(trims and caps, "empty distortion branch")
    print("S4/L5 actual sampling and density, prime order trials, trims, excessive prefixes, class tests", trials, trims, caps, marginal)


def blocked_components():
    count = checked = 0
    for N in (9, 11, 15, 17, 21, 25, 31, 43):
        for m in range(2, N//4+1):
            W = list(range(1, N-m))
            A = [1]+[N-2*j for j in range(1, m)]
            V = [2*w for w in W]+A
            check(len(set(V)) == N-1 and gcd(*V) == 1, "ordinary")
            left, right = F(1, N), F(N-1, N*(N-m-1))
            check(right-left == F(m, N*(N-m-1)), "length")
            # Endpoints of all odd blocking intervals plus each open cell's midpoint.
            cuts = sorted({left, right} | {F(N+z, N*a) for a in A[1:] for z in (-2, 2)
                                          if left < F(N+z, N*a) < right})
            for x in cuts[1:-1]+[F(u+v, 2) for u, v in zip(cuts, cuts[1:])]:
                check(min(dist_to_int(w*x) for w in W)*N > 1, "base")
                for k in range(2):
                    check(min(dist_to_int(F(k+x, 2)*a) for a in A)*N < 1, "lift", N, m, k)
                checked += 1
            check(min(dist_to_int(F(v, N)) for v in V)*N == 1 and exact_p_N(V, N) > 0, "elsewhere")
            count += 1
    print("Step 25 full ordinary races and interior boundary/cell tests", count, checked)


def order_six():
    checks = 0
    for m in (24, 48, 72):
        N, d = 8*m+1, m//8
        q = N-m
        W = [*range(1, N-m-1), N-d-1]
        A = {1} | {v for j in range(1, 6) for v in range(j*(N-m//6)-3, j*N+4) if v % 6 == 1}
        A |= {1+6*i*q for i in range(1, m-len(A)+1)}
        V = [6*w for w in W]+sorted(A)
        check(len(set(V)) == N-1 and all(v % 6 == 1 for v in A), "order-six count")
        check(min(dist_to_int(F(v, q)) for v in V)*N > 1, "independent strict witness")
        lo, hi = F(1, N), F(N-1, N*(N-d-1))
        check(hi-lo == F(d, N*(N-d-1)), "order-six length")
        for k in range(1, 6):
            j = 6-k
            intervals = sorted((F(j*N-6, N*v), F(j*N+6, N*v)) for v in A)
            reach = lo
            for start, end in intervals:
                if start < reach:
                    reach = max(reach, end)
            check(reach > hi and hi*N < 6, "all lifts strictly blocked", k)
            checks += 1
    print("Step 25b all outsiders order six, nonzero lifts checked on entire components", checks)


def isolated():
    count = 0
    for N in range(9, 32, 2):
        W = list(range(1, N-3))+[N-1]
        x = F(1, N)
        for sign in (-1, 0, 1):
            y = x+F(sign, 2*N*N)
            check((min(dist_to_int(w*y) for w in W)*N >= 1) == (sign == 0), "isolated")
        for outsider in (N, 3):
            V = [2*w for w in W]+[1, outsider]
            check(len(set(V)) == N-1 and gcd(*V) == 1, "ordinary atom")
            D = [min(dist_to_int(v*F(x+k, 2)) for v in V) for k in range(2)]
            check(D == [F(1, 2*N), F(int(outsider == 3), N)], "atom", N, D)
            check(min(dist_to_int(F(v, N-2)) for v in V)*N > 1 and exact_p_N(V, N) > 0, "strict elsewhere")
            count += 1
    print("Step 26 isolated base, both outcomes, full ordinary races", count)


def criterion_ceiling():
    # C6-8 unpadded core. Avoid enumerating the inessential exterior and padding.
    m, R, C = 2**20, 4, 32
    Z = m//C
    N = 32*R*C*Z
    P = (11, 13, 17, 19, 23)
    rows = {}
    G = F(0)
    for p, q in combinations(P, 2):
        b = C*p*q
        while b < m:
            b *= 2
        classes = set()
        for u in range(1, b//(256*R*C)+1):
            a = C*Z+u
            if gcd(a, b) > 1:
                continue
            check(8*a*R <= N and b*2 < N, "cutoff")
            for sign in (-1, 1):
                x = F(1, Z)+F(sign, 16*N)
                check(abs(a*x-C)*N < b, "constant direction")
                check(dist_to_int(F(a, b)*(1+x))*N > 1, "common lift")
            k = (-C*pow(a, -1, b)) % b
            check(k % C == 0 and k not in classes, "projection")
            classes.add(k)
            G += F(a, N*b)
        check(b <= len(classes)*1024*R*C and 256*R*C*len(classes) <= b, "contact count")
        rows[b] = len(classes)
    check(G <= F(1, R) and sum(rows.values()) <= m//128, "G")
    costs = []
    for order in permutations(P):
        last = order[-1]
        cost = sum(min(F(1, R), F(n*C, b)) for b, n in rows.items() if b % last == 0)
        check(cost >= F(1, 1024), "last coordinate", last)
        costs.append(cost)
    print("C6-8 core, orders, classes, permutations, minimum last load",
          len(rows), sum(rows.values()), len(costs), min(costs))


def thin_conditional():
    for J in (3, 5, 17, 81, 257, 625):
        N, a = J**4, J**3
        m = 1
        while (m+1)**4 <= J:
            m += 1
        l, h = F(1, 2*N*a), F(1, N*a)
        check(N*l > F(1, N) and (2*N-m-2)*h < 1-F(1, N), "base enclosure")
        check((h-l)*N*N == F(J, 2), "effective width")
        for j in range(m):
            v = a+2*j
            check(8*v >= J*J and v % 2 == 1, "nonsmall")
            for x in (l, h):
                check(N*dist_to_int(F(v*x, 2)) < 1 < N*dist_to_int(F(v*(x+1), 2)), "L9")
    print("L9 thin-piece obstruction, J=3,5,17,81,257,625")


def thin_many_directions():
    # Small analogue of L10-12. All pairs from three primes are used.
    J, U, primes = 12, 3, (13, 19, 23)
    Q, N = prod(primes), J**3
    mid, rad = F(1, J*J), F(1, 16*J**4)
    periods = N**3*rad*2
    check(periods.denominator == 1 and periods > 1, "fragmentation")
    bs = [p*q for p, q in combinations(primes, 2)]
    hits, old = [], set()
    for A in range(1, U+1):
        for B in range(1, U+1):
            if gcd(A, B) > 1:
                continue
            a = A*J*J+B
            check(gcd(a, Q) == 1 and 2*max(bs) < N, "orders")
            for p in primes:
                r = (p, (-A*pow(a, -1, p)) % p)
                check(r not in old, "target collision")
                old.add(r)
            check((abs(a*mid-A)+a*rad)*N < min(bs), "contact across piece")
            hits.append(mask(Q, lambda k: any((a*k+A) % b == 0 for b in bs)))
    count = len(hits)
    m = count*len(bs)
    W = [w for w in range(1, 3*N+1) if J*J <= 4*(w % (J*J)) <= 3*J*J][:N-2-m]
    check(len(W)+m+1 == N-1 and gcd(*W) == 1, "full list")
    check(all(dist_to_int(w*mid)-w*rad > F(1, N) for w in W), "exterior W")
    union = 0
    for hit in hits:
        check(hit.bit_count() == hits[0].bit_count(), "one-direction mean")
        union |= hit
    P = F(Q-union.bit_count(), Q)
    p = F(Q-hits[0].bit_count(), Q)
    check(union % 2 == 0 and 0 < P <= p**count < 1, "negative dependence")
    print("L10-12 fragmented base, periods, directions, uniform survival", periods, count, P)


def tuple_check():
    # Compare a direct uniform third moment with weighted tuples, grouping all
    # continuations by c=gcd(l,d). Test the bound before the outer divisor loss.
    checks = mixed = moments = 0
    Q, N, R = 180, 480, 2
    for x in (F(1, 2), F(31, 74), F(7, 17), F(13, 37)):
        rows = contacts(N, R, Q, x)
        for p, P in ((2, 4), (3, 9), (5, 5)):
            D = Q//P
            events = []
            for b, residues in rows.items():
                u = gcd(b, P)
                if u > 1:
                    events.append((u, b//u, tuple(residues)))
            direct = F(0)
            for z in range(D):
                risk = sum((F(sum((t-z) % d == 0 for t in target), u)
                            for u, d, target in events), F(0))
                direct += F(risk**3, D)
            states = {(1, 0): F(1)}
            for _ in range(3):
                nxt = defaultdict(F)
                for (old, a), weight in states.items():
                    actual, upper = defaultdict(F), defaultdict(F)
                    for u, d, target in events:
                        c = gcd(old, d)
                        f = d//c
                        matches = [t for t in target if (t-a) % c == 0]
                        check((len(matches)-1)*8*R <= 7*u*f, "projected count")
                        actual[c] += F(len(matches), u*f)
                        upper[c] += F(1, u*f)+min(F(1, R), F(len(target), u*f))
                        mixed += bool(matches) and gcd(c, f) > 1
                        for t in matches:
                            step = ((t-a)//c*pow(old//c, -1, f)) % f
                            z = a+step*old
                            check(z % old == a and (t-z) % d == 0, "tuple")
                            nxt[old*f, z] += F(weight, u*f)
                    check(all(actual[c] <= limit for c, limit in upper.items()), "Step 15")
                    checks += len(upper)
                states = nxt
            check(sum(states.values()) == direct, "third moment", x, p)
            moments += 1
    check(mixed > 0, "overlapping powers")
    print("Step 15 load bounds, noncoprime c/f matches, exact third moments", checks, mixed, moments)


if __name__ == "__main__":
    oracle_controls()
    common_conditioning()
    projected_geometry()
    reveal()
    tuple_check()
    blocked_components()
    order_six()
    isolated()
    criterion_ceiling()
    thin_conditional()
    thin_many_directions()
