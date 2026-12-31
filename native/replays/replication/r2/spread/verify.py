"""Exact finite controls. Run with python3 -OB -S in the sprint tree."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from pathlib import Path
import sys

# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import verify_lp_dual_exact


def check(ok, *details):
    if not ok:
        raise ArithmeticError(details)


def subsets(edge):
    for k in range(1, len(edge) + 1):
        yield from map(frozenset, combinations(sorted(edge), k))


def price(edge, w):
    return prod((w[i] for i in edge), start=Q(1))


def dual(rows, w, u):
    cols = sorted({s for e in rows for s in subsets(e)}, key=lambda s: tuple(sorted(s)))
    a = [[int(s <= e) for s in cols] for e in rows]
    return verify_lp_dual_exact(a, [1] * len(rows), [price(s, w) for s in cols], u)


def normalized(rows, r, d):
    check(len(set(rows)) == len(rows) and all(len(e) == r for e in rows), "simple uniform")
    counts = Counter(s for e in rows for s in subsets(e))
    check(all(n <= d ** (r - len(s)) for s, n in counts.items()), "codegrees")
    return {s: Q(n, d ** (r - len(s))) for s, n in counts.items()}


def cyclic_clones():
    rows = list(map(frozenset, combinations(range(4), 3)))
    w = (Q(1), Q(1), Q(1), Q(2))
    u = [Q(int(3 in e), 2) for e in rows]
    m = dual(rows, w, u)
    check(m == Q(3, 2) and all(len(e - {3}) >= 2 for e in rows), "singleton half-cover")
    d = 4
    clones = [[(i, j) for j in range(int(d * v))] for i, v in enumerate(w)]
    lifted = []
    for e, z in zip(rows, u):
        n = Q(d * z, price(e, w))
        check(n.denominator == 1, "denominator")
        for a in product(*(clones[i] for i in sorted(e))):
            if sum(j for i, j in a) % d < n:
                lifted.append(frozenset(a))
    q = normalized(lifted, 3, d)
    for s, degree in q.items():
        roles = frozenset(i for i, j in s)
        if len(s) < 3:
            check(degree * price(roles, w) == sum(z for e, z in zip(rows, u) if roles <= e),
                  "clone incidence", s)
    check(len(lifted) == m * d**3, "normalization")
    for row in lifted:
        direct = sum((1 + d) ** len(row & e) - 1 for e in lifted)
        check(Q(direct, d**3) == sum(q[s] for s in subsets(row)) <= 7, "variance")
    print("Review 5,11: cyclic label lift, unequal prices, zero dual row, D=4, m=", m,
          "edges=", len(lifted), "positive tests=", len(q))


def rounding():
    n, r, k, w = 28, 14, 7, Q(1, 3)
    cost = [Q(comb(n, j), comb(r, j)) * w**j for j in range(1, r + 1)]
    m = cost[k-1]
    u = Q(m, comb(n, r))
    check(m == min(cost), "minimum layer")
    for j in range(1, r+1):
        check(u * comb(n-j, r-j) <= w**j, "symmetric dual")
        if j <= k:
            check(Q(comb(n-j, k-j), comb(r, k)) * w**k <= w**j, "replacement")
    choices = comb(r, k)
    check(8*r*r < choices <= 2**(r+1), "active with positive repair")
    repair = comb(n, r) * w**r * (1-Q(8*r*r, choices))**choices
    check(0 < repair < m, "repair")
    print("Review 7-9: 14-of-28, interactions per row=", choices, "m=", m, "repair in (0,m)")


def exp_pos(x):
    check(0 <= x < 8, "Taylor range")
    partial = sum(Q(x**j, factorial(j)) for j in range(19))
    tail = Q(x**19, factorial(19)) / (1-Q(x, 20))
    return partial, partial + tail


def hit_lower(x):
    return 1 - Q(1, exp_pos(x)[0])


def hit_upper(x):
    return 1 - Q(1, exp_pos(x)[1])


def event(rows, probabilities):
    total = Q(0)
    for mask in range(1 << len(probabilities)):
        active = frozenset(i for i in range(len(probabilities)) if mask & (1 << i))
        if any(e <= active for e in rows):
            total += prod(p if i in active else 1-p for i, p in enumerate(probabilities))
    return total


def growth():
    # Punctured four-batch systems. Retain systems with nonuniform extension ratios.
    complete = [frozenset(2*i + a for i, a in enumerate(word))
                for word in product(range(2), repeat=4)]
    r, d, w = 4, 2, (Q(1, 2),)*8
    totals = []
    for kept in ((0, 1, 2, 4, 7, 8, 11, 13, 14), tuple(range(1, 16)), tuple(range(16))):
        rows = [complete[j] for j in kept]
        q = normalized(rows, r, d)
        m = Q(len(rows), d**r)
        check(dual(rows, w, [Q(1, d**r)]*len(rows)) == m, "normalized dual")
        costs = {}
        for s, z in q.items():
            n = r-len(s)
            if n == 0:
                continue
            rates = {j: Q(q.get(s | {j}, 0), z) for j in range(8) if j not in s}
            check(sum(w[j]*v for j, v in rates.items()) == n, "rate identity")
            check(sum(w[j]*min(1, v) for j, v in rates.items()) <= n, "capped rate")
            law = [e-s for e in rows if s <= e]
            factor = {j: max(1, v) for j, v in rates.items()}
            lhs = sum((prod(factor[j] for j in t) for t in law), Q(0))
            rhs = prod(1+w[j]*(v-1) for j, v in factor.items())
            check(lhs*z <= len(law)*rhs, "product moment")
            # Rational bounds on log(f) and log(1/z) via -log(1-y).
            info = Q(0)
            for j, f in rates.items():
                if f > 1:
                    y = 1-Q(1, f)
                    upper = sum(Q(y**k, k) for k in range(1, 33)) + Q(y**33, 33*(1-y))
                    info += w[j]*(f*upper-f+1)
                    costs[s, j] = Q(1, f)
            if z < 1:
                lower = sum(Q((1-z)**k, k) for k in range(1, 33))
                check(info <= lower, "entropy cap", s)
            else:
                check(info == 0, "saturated state")
        discount = Q(0)
        for e in rows:
            for order in permutations(sorted(e)):
                path = Q(1)
                for k in (1, 2):
                    path *= costs.get((frozenset(order[:k]), order[k]), 1)
                discount += path * q[frozenset(order[:3])]
        discount = Q(discount, factorial(r)*len(rows))
        # s=1, delta=1/4, v=1/2, B=4. A small finite lower check on G8.
        conservative = m*hit_upper(Q(1))*hit_upper(Q(1, 2))**3 * discount * Q(1, 5)
        f = event(rows, [hit_lower(x) for x in w])
        check(f >= conservative, "growth estimate")
        rational_hit = event(rows, [Q(1, 3)] * 8)
        check((1-rational_hit)**m.denominator <= (1-Q(5, 9)**r)**m.numerator,
              "hazard comparison at rational marginals")
        if len(rows) == 16:
            check(rational_hit == Q(5, 9)**r, "transversal equality")
        totals.append((len(rows), str(discount)))
    check(totals[-1][1] == "1", "transversal loss")
    print("G4-G8: (rows, mean capped path discount times terminal q)", totals)


def path_obstruction():
    # Local orders in an n-fold AND are independent uniform orientations.
    edges = [frozenset((j, j+1)) for j in range(4)]
    q = normalized(edges, 2, 2)
    q[frozenset()] = Q(1)
    ratios = []
    for e in edges:
        for i in e:
            a = q[frozenset((i,))]
            ratios.append(min(Q(1), a) * min(Q(1), Q(q[e], a)))
    check(sum(ratios) == 7, "local losses")
    n = 3
    blocks = [frozenset(i+5 for i in e) for e in edges]
    tensor = [a | b for a in edges for b in blocks]
    q2 = normalized(tensor, 4, 2)
    total = Q(0)
    for e in tensor:
        for order in permutations(sorted(e)):
            up = down = Q(1)
            a = q2[frozenset(order[:1])]
            for k in range(1, n+1):
                old = q2[frozenset(order[:k])]
                new = q2[frozenset(order[:k+1])]
                up *= min(Q(1), Q(old, new))
                down *= min(Q(1), Q(new, old))
            check(Q(up, a) == Q(down, q2[e]), "G12 telescope")
            total += down
    avg = Q(total, len(tensor)*factorial(4))
    check(Q(7, 8)**2 <= avg <= 2*Q(7, 8)**2, "order loss")
    # At exp(-t/2)=2/3, completion with rates 2 and 1/2 has closed form.
    check(exp_pos(Q(1, 2))[1] < Q(5, 3), "clock interval")
    for j in range(5):
        y = Q(3, 5) + Q(j, 10)
        local = Q(3, 4)*(1-y*y)**2 + Q(1, 4)*(1-Q(4, 3)*y+Q(1, 3)*y**4)
        gap = y*(1-y)*(5*y*y+5*y-4)*Q(1, 6)
        check(1-y-local == gap >= 0, "degree-four Bellman identity", y)
        deriv = Q(1, 6)*y + Q(3, 2)*y*y - Q(5, 3)*y**4
        check(deriv == 2*(Q(1-y, 4)+Q(3, 4)*(1-y*y)-local), "Bellman derivative")
    z = Q(2, 3)
    end = 1 - Q(4, 3)*z + Q(1, 3)*z**4
    target = (1-z*z)**2
    actual = event(edges, [1-z]*5)
    check(actual == target+z*z*(1-z)**3, "exact graph probability")
    check(Q(3*target+end, 4) < target < actual, "one-path loss")
    print("G12-G17: two blocks, mean discount=", avg,
          "one path, target, actual at exp(-t/2)=2/3:", Q(3*target+end, 4), target, actual)


def prune_test():
    edges = [frozenset(2*i+a for i, a in enumerate(word)) for word in product(range(2), repeat=3)]
    edges.extend((frozenset((6, 7, 8)), frozenset((6, 9, 10))))
    q = normalized(edges, 3, 2)
    check(q[frozenset((6,))] == Q(1, 2), "degree at shared leaf")
    cost = Q(1, 8)
    def kernel(a, b):
        val = sum(2**len(s) for s in subsets(a & b))
        check(val == 3**len(a & b)-1, "symmetric kernel")
        return val
    def risk(e, subset):
        return sum(cost*kernel(e, z) for z in subset)
    alive = list(edges)
    removed = []
    threshold = Q(5)
    for _ in range(len(edges)):
        deletable = [e for e in alive if risk(e, alive) <= threshold]
        if not deletable:
            break
        alive.remove(deletable[0])
        removed.append(deletable[0])
    check(len(removed) == 2 and all(risk(e, alive) == 7 for e in alive), "pruning")
    check(sum(risk(e, removed) for e in removed) <= 2*len(removed)*threshold,
          "first deletion charges")
    print("P10-P11: threshold=5, removed=2, core=8, overlap sum=7 per retained row")


def convolve(a, b, mode):
    c = Counter()
    for x, p in a.items():
        for y, z in b.items():
            c[x*y if mode == "product" else x+y] += p*z
    return c


def down_poisson(x, cutoff):
    # Lower bound each positive atom up to cutoff-1. Move all remaining mass to zero.
    p = {j: Q(x**j, factorial(j)*exp_pos(x)[1]) for j in range(1, cutoff)}
    p[0] = 1-sum(p.values())
    check(p[0] > 0, "downward counts")
    return p


def special():
    r, d = 3, 8
    center = frozenset(range(r))
    rows, w, lifted = [], [Q(1, d)]*r, []
    for s in subsets(center):
        slots = []
        e = set(s)
        for _ in range(r-len(s)):
            j = len(w)
            w.append(Q(d-1, d))
            e.add(j)
            slots.append([j*d+a for a in range(d-1)])
        rows.append(frozenset(e))
        for t in product(*slots):
            lifted.append(s.union(t))
    m = dual(rows, w, [price(e, w) for e in rows])
    q = normalized(lifted, r, d)
    check(m == Q(len(lifted), d**r) == Q(169, 512), "central example")
    check(all(q[s] == 1 for s in subsets(center)), "center saturated")
    b = Q(d-1, d)
    z = down_poisson(b, 7)
    pair = convolve(z, z, "product")
    y = down_poisson(3*b, 14)
    for _ in range(3):
        y = convolve(y, pair, "sum")
    bound = sum(Q(p, k+1) for k, p in y.items())
    check(sum(y.values()) == 1 and bound < Q(23, 100), "inverse mean")
    check(Q(23, 100)**2 / (1-Q(3, 8)**2) < Q(63, 100)**6 < hit_lower(Q(1))**6,
          "two copies")
    print("P4-P6: m=", m, "D=8 edges=", len(lifted),
          "E[1/Y] below 23/100, two-copy row coefficient below c^6")


def projection():
    w = (Q(1),)*4 + (Q(1, 2),)*4
    pairs = [frozenset((i, j)) for i in range(2) for j in (2, 3)]
    rows = [e | {4+i} for i, e in enumerate(pairs)]
    check(dual(rows, w, [Q(1, 2)]*4) == 2, "projection input")
    totals = [0]*5
    for mask in range(16):
        edges = [e for i, e in enumerate(pairs) if mask & (1 << i)]
        match = 0
        for n in range(len(edges)+1):
            for chosen in combinations(edges, n):
                if len(set().union(*chosen)) == 2*n:
                    match = max(match, n)
        cover = min(mask2.bit_count() for mask2 in range(16)
                    if all(any((1 << j) & mask2 for j in e) for e in edges))
        check(match == cover, "matching dual and cover agree")
        totals[len(edges)] += match
    # In Bernstein form of degree 4. 2(1-(1-p)^2)-E m' = 2 p^2(1-p)^2.
    check(totals == [0, 4, 8, 8, 2], "Bernstein coefficients", totals)
    upper = hit_upper(Q(1, 2))
    check(sum(a*upper**k*(1-upper)**(4-k) for k, a in enumerate(totals)) <
          2*hit_lower(Q(1)), "projection loss")
    # Unequal heavy prices, mixed ranks. Verify a fixed dual with nonintegral values.
    w2 = (Q(1), Q(7, 4), Q(2), Q(1, 2), Q(1, 2))
    rows2 = [frozenset(t) for t in ((0, 1, 2, 3, 4), (0, 2, 3), (1, 4), (0, 1), (1, 2))]
    u = [Q(1, 4), Q(1, 4), Q(1, 4), Q(1, 2), Q(3, 4)]
    check(dual(rows2, w2, u) == 2, "heavy example")
    f = event(rows2, [hit_lower(x) for x in w2])
    check((1-f)**4 <= prod((1-hit_upper(Q(1))**len(e))**int(4*v)
                            for e, v in zip(rows2, u)), "heavy bound")
    sigma = (Q(6, 7), Q(7, 8), Q(5, 6), Q(8, 9), Q(9, 10))
    x = [1-t**4 for t in sigma]
    genuine = event(rows2, [1-t**int(4*v) for t, v in zip(sigma, w2)])
    check((1-genuine)**4 <= prod((1-price(e, x))**int(4*v)
                                  for e, v in zip(rows2, u)), "unequal-rate extension")
    print("P7-P9: projected costs by number of active z", totals, "mixed heavy check passed")


def graphs():
    # Simultaneously test the double-cover comparison and the heterogeneous bound.
    z = (Q(1, 2), Q(2, 3), Q(3, 4), Q(4, 5), Q(5, 6))
    d = 3
    x = [1-t**d for t in z]
    edges = list(combinations(range(5), 2))
    sets = [frozenset(i for i in range(5) if mask & (1 << i)) for mask in range(32)]
    masses = [prod((1-t if i in a else t) for i, t in enumerate(z)) for a in sets]
    empty = [price(a, z) for a in sets]
    n = 0
    for mask in range(1, 1 << len(edges)):
        neighbors = [0]*5
        bound = Q(1)
        for k, (i, j) in enumerate(edges):
            if mask & (1 << k):
                neighbors[i] |= 1 << j
                neighbors[j] |= 1 << i
                bound *= 1-x[i]*x[j]
        if max(a.bit_count() for a in neighbors) > d:
            continue
        n += 1
        avoidance = Q(0)
        double = Q(0)
        for j, a in enumerate(sets):
            adjacent = 0
            for v in a:
                adjacent |= neighbors[v]
            if not j & adjacent:
                avoidance += masses[j]
            double += masses[j] * empty[adjacent]
        check(avoidance**2 <= double, "double cover", mask)
        check(double**(d*d) <= bound**2, "vertex-dependent rates", mask)
    check(n > 0, "graph controls")
    print("P13-P15: all nonempty simple labelled graphs on 5 vertices of max degree <=3:",
          n, "and unequal-rate mixed rows")


def triples():
    z = (Q(1, 2), Q(2, 3), Q(3, 4), Q(4, 5), Q(5, 6), Q(6, 7))
    x = [1-t**2 for t in z]
    edges = [frozenset(2*i+a for i, a in enumerate(e)) for e in product(range(2), repeat=3)]
    masses = Counter()
    for mask in range(64):
        active = frozenset(j for j in range(6) if mask & (1 << j))
        triggered = sum(1 << j for j, e in enumerate(edges) if e <= active)
        masses[triggered] += prod(1-t if j in active else t for j, t in enumerate(z))
    check(sum(masses.values()) == 1, "triple law")
    for mask in range(1, 256):
        avoidance = sum(p for a, p in masses.items() if not (a & mask))
        target = prod(1-price(e, x) for j, e in enumerate(edges) if mask & (1 << j))
        check(avoidance**8 <= target, "three-part heterogeneous rule", mask)
    print("P16: all 255 nonempty tripartite systems with two labels per part, unequal rates")


if __name__ == "__main__":
    cyclic_clones()
    rounding()
    growth()
    path_obstruction()
    special()
    projection()
    prune_test()
    graphs()
    triples()
