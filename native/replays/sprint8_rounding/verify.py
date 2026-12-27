"""Exact diagnostics at the repository root. No external package inputs."""
from fractions import Fraction
from pathlib import Path
from collections import Counter
from itertools import combinations, product
from math import gcd
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok, *data):
    if not ok:
        raise ValueError(data)


def controls():
    check(oracle.verify_f_kill_mass() and oracle.verify_g2_barrier_exact()
          and oracle.verify_239_240_exact())
    check(oracle.exact_L((1, 3, 4, 7))[0] == Fraction(1, 5))
    for n in range(3, 19):
        for d in (1, 2):
            v = [d * j for j in range(1, n)]
            check(oracle.exact_p_N(v, n) == 0)
            check(oracle.exact_L(v)[0] == Fraction(1, n))
    print("Oracle controls passed, including 32 closed-grid endpoint ties")
    count = 0
    for i, j, h, l in product(range(-3, 4), repeat=4):
        for a, b in product((-1, 1), repeat=2):
            for r, s in [(1, 0), (3, -7), (Fraction(1, 7), Fraction(5, 3))]:
                x, y = i*r+j*s, h*r+l*s
                check((a*r-j)*y-(b*r-l)*x == r*(a*y-b*x+i*l-j*h))
                count += 1
    print("Order comparison identity checks", count)


F = Fraction
C, B, H = F(9, 4), F(2, 3), F(9, 16)
u, v, s, r, t, du, dv, ds = (1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (2, 0), (0, 2), (2, 2)
T = (u, v, s)
SHAPES = dict(T=T, D=(u, du, v), Ua=T+(du,), Ub=T+(dv,), Ma=T+(r,),
              Mb=T+(t,), Fb=T+(dv, t), Fs=T+(t, ds))


def dot(a, p):
    return a[0]*p[0] + a[1]*p[1]


def add(a, b):
    return (a[0]+b[0], a[1]+b[1])


def area(poly):
    return sum(p[0]*q[1]-p[1]*q[0] for p, q in zip(poly, poly[1:]+poly[:1]))


def cut(poly, row, k):
    # Clip a counterclockwise convex polygon by row < k and row > k.
    lo, hi = [], []
    for p, q in zip(poly, poly[1:]+poly[:1]):
        a, b = dot(row, p)-k, dot(row, q)-k
        if a <= 0:
            lo.append(p)
        if a >= 0:
            hi.append(p)
        if a*b < 0:
            z = F(a, a-b)
            w = tuple(x+z*(y-x) for x, y in zip(p, q))
            lo.append(w)
            hi.append(w)
    check(area(lo)+area(hi) == area(poly))
    return [p for p in (lo, hi) if area(p) > 0]


class NeedCut(Exception):
    pass


def cells(poly, task):
    def lt(row, k):
        a = [dot(row, p) for p in poly]
        if min(a) < k < max(a):
            raise NeedCut(row, k)
        return min(a) < k
    try:
        yield task(lt), poly
    except NeedCut as change:
        parts = cut(poly, *change.args)
        check(len(parts) == 2)
        for part in parts:
            yield from cells(part, task)


def catalogue(lt):
    # Generic interiors. Each tested row is a nonconstant form.
    def gt(a, k):
        return not lt(a, k)

    def tri(x, y):
        z = add(x, y)
        return ((gt(add(x, z), C) and lt(z, 2))
                or (gt(y, F(9, 8)) and lt(add(y, z), 3))
                or (gt(add(y, z), C) and lt(add(add(z, z), y), 4)))

    A = []
    if tri(u, v):
        A.append("T")
    if gt(u, F(3, 8)) and gt(s, C) and lt(r, 3):
        A.append("D")
    if lt(u, F(3, 4)) and gt(s, 2) and lt(s, C) and gt((3, 1), 3) and lt(r, 3):
        A.append("Ua")
    if gt(v, 1) and lt(v, F(9, 8)) and gt((2, 3), 4) and lt(r, C):
        A.append("Ub")
    if gt(s, F(9, 8)) and gt(t, 2) and lt(t, C):
        A.append("Mb")
    if lt(r, C) and not tri(u, v) and not tri(u, s):
        if ((gt(s, 1) and lt(s, 2) and gt(t, C)) or
            (gt(s, F(9, 8)) and gt((3, 2), 3) and lt((3, 2), 4) and gt((3, 1), C)) or
            (gt(s, F(9, 8)) and gt((4, 3), 4) and lt((4, 3), 2*C))):
            A.append("Ma")
    if gt(v, 1) and lt(s, F(9, 8)):
        A.append("Fb")
    if gt(t, 2) and lt(s, F(9, 8)):
        A.append("Fs")
    return A


# One exact test mesh in position, lifted modulo two.
GRID = [F(0), F(1, 6), F(H, 2), F(B, 2), H, B, F(1), F(2), C]


def binid(lt, a):
    return next(i for i, z in enumerate(GRID[1:]) if lt(a, z))


def low(z):
    check(0 < z < B)
    parity = 0
    while z < F(B, 2):
        z *= 2
        parity ^= 1
    return parity ^ int(z >= H)


def edges():
    triangle = [(F(0), F(0)), (C, C), (F(0), C)]
    areas, small, large = Counter(), Counter(), Counter()
    E = set()
    for names, poly in cells(triangle, catalogue):
        for name in names:
            areas[name] += area(poly)
            rows = SHAPES[name]
            for ids, _ in cells(poly, lambda lt: tuple(binid(lt, a) for a in rows)):
                at_b = tuple(a for a, j in zip(rows, ids) if GRID[j] < B)
                at_one = tuple(a for a, j in zip(rows, ids) if GRID[j] < 1)
                check(at_one in ((u,), (u, v), (u, du)), name, at_one)
                check(at_b in [(), (u,)], name, ids)
                if len(at_b) == 2:
                    small[name] += 1
                if len(at_one) == 2:
                    large[name] += 1
                for pair in [(0, 1), (1, 0), (1, 1)]:
                    E.add(frozenset((j, dot(a, pair) % 2) for a, j in zip(rows, ids)))
    expected = dict(T=F(25, 32), D=F(9, 64), Ua=F(5, 32), Ub=F(3, 64),
                    Ma=F(1045, 2688), Mb=F(7, 48), Fb=F(1, 64), Fs=F(1, 32))
    # Compare the eight open areas to the independently supplied geometry totals.
    check(areas == expected, areas)
    check(not small)
    for left, right, k in [(0, F(3, 8), 2), (F(3, 8), F(3, 4), 3), (F(3, 4), 1, 2)]:
        mesh = sorted({left, right} | {F(x, j) for x in GRID for j in range(1, k+1)
                                       if left < F(x, j) < right})
        for x, y in zip(mesh, mesh[1:]):
            z = F(x+y, 2)
            for a in (0, 1):
                E.add(frozenset((binid(lambda w, q: w*z < q, i), i*a % 2)
                                for i in range(1, k+1)))
    print("All eight doubled open areas agree. Non-pure pairs remaining below 2/3:", sum(small.values()))
    print("Below one, two remaining inputs by shape", dict(sorted(large.items())))
    return E


def subsets(L):
    for m in range(len(L)+1):
        yield from map(frozenset, combinations(L, m))


def price_test(E):
    def cost(z):
        return sum((F(GRID[i+1]-GRID[i], 2) for i, _ in z), F(0))
    V = list(product(range(len(GRID)-1), (0, 1)))
    prefix = frozenset(w for w in V if w[0] == 0)
    lower = [w for w in V if 1 <= w[0] <= 4]
    upper = [w for w in V if w[0] >= 5]
    color = {w: low(F(GRID[w[0]]+GRID[w[0]+1], 2)) for w in lower}
    for d in [1, 2]:
        g = frozenset(w for w in V if GRID[w[0]] < d and w[1] % d == 0)
        check(cost(g) == 1 and all(edge & g for edge in E), d)
    hist = Counter()
    for A in subsets(upper):
        fixed = prefix | A
        residual = {e & set(lower) for e in E if not e & fixed}
        feasible = [cost(S) for S in subsets(lower) if all(e & (fixed | S) for e in E)]
        if not feasible:
            check(frozenset() in residual)
            hist["infinite"] += 1
            continue
        single = frozenset().union(*(e for e in residual if len(e) == 1))
        pairs = sorted([tuple(sorted(e)) for e in residual if not e & single])
        check(all(len(e) == 2 and {color[w] for w in e} == {0, 1} for e in pairs))
        # Integral augmentations in rational units, followed by the native dual check.
        start, end = "s", "t"
        cap = {(w, end) if color[w] else (start, w): cost([w]) for w in lower}
        for a, b in pairs:
            cap[(b, a) if color[a] else (a, b)] = F(10)
        flow = Counter()
        while True:
            prev = {start: None}
            queue = [start]
            for a in queue:
                for b in lower+[end]:
                    if b not in prev and cap.get((a, b), 0) > flow[a, b]:
                        prev[b] = a
                        queue.append(b)
            if end not in prev:
                break
            path, b = [], end
            while b != start:
                path.append((prev[b], b))
                b = prev[b]
            eps = min(cap.get(i, 0)-flow[i] for i in path)
            for a, b in path:
                flow[a, b] += eps
                flow[b, a] -= eps
        y = [abs(flow[a, b]) for a, b in pairs]
        dual = oracle.verify_lp_dual_exact([[int(w in e) for w in lower] for e in pairs],
                                            [1]*len(pairs), [cost([w]) for w in lower], y)
        check(dual + cost(single) == min(feasible))
        hist[str(cost(fixed)+min(feasible))] += 1
    print("Mesh edges", len(E), "checked all", sum(hist.values()), "upper assignments:", dict(sorted(hist.items())))


def sharp():
    a = [1, 4, 16]
    for h in (F(1, 300), F(1, 10000)):
        e = F(h, 100)
        X = [B+i*h for i in a]
        check(B+17*h < F(3, 4))
        for i, j in combinations(X, 2):
            check(i+e < j-e)
            for x in (i-e, i+e):
                for y in (j-e, j+e):
                    check(x+y > F(9, 8) and 2 < x+2*y < C)
            for z in X:
                check(abs(2*z-i-j) > 4*e and abs(2*z-i-2*j) > 5*e)
    check(min(sum(q) for q in product((0, 1), repeat=3)
              if all(a+b >= 1 for a, b in combinations(q, 2))) == 2)
    check(oracle.verify_lp_dual_exact([[1,1,0],[1,0,1],[0,1,1]], [1]*3, [1]*3, [F(1, 2)]*3) == F(3, 2))
    print("Mb triangle odd price gap verified: 3/2 < 2")


def shell_controls():
    # U=(2/3,2), no forced lower singletons. Every dyadic shell alternates
    # starting with an omitted terminal. Close at the finitely many endpoints.
    for n in range(2, 49):
        V = []
        for j in range(1, 2*n+1):
            x, level = F(j, n), 0
            while x < B:
                x *= 2
                level += 1
            if level % 2 == 0 or x == B:
                V.append(j)
        check(oracle.exact_p_N(V, n) == 0)
        check(abs(len(V)-F(14*n, 9)) <= 2*n.bit_length())
    print("Alternating shell endpoint covers checked on 2<=N<=48")


def paths():
    total = 0
    for n in range(1, 13):
        for word in product((0, 1), repeat=n):
            a, b = 0, 0
            for x in word:
                a, b = b, max(b, a+x)
            direct = sum((-1)**(k-1) * sum(all(word[i:i+k]) for i in range(n-k+1))
                         for k in range(1, n+1))
            check(direct == b, word)
            total += 1
    print("Dyadic run formula vs independent dynamic programming", total, "paths")

    # Finite available-set examples in (0,B). Count the scaled k-fold intersection
    # by integrating on the y axis using the starting residue as in the proof.
    def scaled(mod, strips, k):
        mesh = sorted({F(0), B} | {b*2**j for j in range(k) for b, _ in strips if b*2**j < B})
        mass = F(0)
        for a, b in zip(mesh, mesh[1:]):
            y = F(a+b, 2)
            for r0 in range(mod):
                def ok(i):
                    x = F(y, 2**(k-1-i))
                    S = next(S for bound, S in strips if x < bound)
                    return (r0*2**i) % mod in S
                if all(ok(i) for i in range(k)):
                    mass += F(b-a, mod)
        return mass

    for mod, strips, answer in [(1, [(B, {0})], F(2)*B*F(1, 3)),
                                (2, [(B, {1})], F(B, 2)),
                                (2, [(B, set())], F(0)),
                                (10, [(F(B, 2), set(range(9))), (B, {1,2,4})], None)]:
        vals = [scaled(mod, strips, k) for k in range(1, 21)]
        check(vals[4:16] == vals[8:20])
        first = sum(v*F((-1)**i, 2**i) for i, v in enumerate(vals[:4]))
        tail = sum(v*F((-1)**i, 2**i) for i, v in enumerate(vals[4:8], 4))
        exact = first+tail*F(16, 15)
        if answer is not None:
            check(exact == answer)
        print("Allowed omission mass, modulus", mod, "=", exact)


if __name__ == "__main__":
    controls()
    price_test(edges())
    sharp()
    paths()
    shell_controls()
