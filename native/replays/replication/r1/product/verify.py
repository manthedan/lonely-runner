"""Exact finite controls for blueprint.md, Python 3.10+, standard library.

All examples are independently optimized, except the large witness in cube()
whose logarithms are enclosed by sums of arithmetic progressions. Optionally
pass the directory containing the project's oracle.py to cross-check LP duals.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement as multisets, product
from math import ceil, comb, floor, factorial, prod
import sys


def check(ok, *detail):
    if not ok:
        raise ArithmeticError(detail)


oracle_check = None
if len(sys.argv) == 2:
    sys.path.insert(0, sys.argv[1])
    from oracle import verify_lp_dual_exact as oracle_check
elif len(sys.argv) != 1:
    raise ValueError("optional argument is the directory containing oracle.py")


def scalar():
    low = sum(Q(1, factorial(k)) for k in range(7))
    high = low + Q(8, 7 * factorial(7))
    check(Q(27, 10) < low < high < Q(30, 11) < Q(11, 4), "bounds on e")
    check(high < 4 and low**3 > 16, "log 2")
    x = Q(19, 30)
    check(5*x < 4 and Q(x,4) > Q(x**3,2) + Q(x**6,4*(1-x**3)), "r >= 3")
    q = [Q(2, (j+1)*(j+2)*(j+3)) for j in range(6)]
    check(sum((j-1)*z for j, z in enumerate(q)) < 0, "decreasing after scaling")
    left = sum(x**(j+1)*z for j, z in enumerate(q))
    y = x*x
    right = sum(y**j * Q(1, 2*j) for j in range(1, 7)) + Q(y**7,14*(1-y))
    check(left > Q(257, 1000) > right, "rank two scalar", left, right)
    print("Step 9  rank two at 19/30:", left, "> 257/1000 >", right)


# Subsets are bit masks throughout. No power-set table for the large witness.
def bits(mask):
    while mask:
        b = mask & -mask
        yield b
        mask ^= b


def subs(mask):
    j = mask
    while j:
        yield j
        j = (j-1) & mask


def layer(n, r):
    return tuple(sum(a) for a in combinations([1 << k for k in range(n)], r))


def mass(mask, w):
    return prod((w[b.bit_length()-1] for b in bits(mask)), start=Q(1))


def feasible(rows, w):
    columns = sorted({s for b in rows for s in subs(b)})
    cost = [mass(s, w) for s in columns]
    columns_hit = [sum(1 << i for i, b in enumerate(rows) if b & s == s)
                   for s in columns]
    return columns, cost, columns_hit


def optimize(rows, w, integral=True):
    """Primal and dual simplex certificates, plus a separate integral DP."""
    cols, prices, masks = feasible(rows, w)
    n, k = len(rows), len(cols)
    matrix = [[int(bool(z & (1 << i))) for z in masks] for i in range(n)]
    lines = [[Q(row[j]) for row in matrix]+[Q(i == j) for i in range(k)]+[prices[j]]
             for j in range(k)]
    obj = [Q(-1)]*n + [Q(0)]*(k+1)
    basis = list(range(n, n+k))
    for _ in range(500):
        entering = next((j for j, z in enumerate(obj[:-1]) if z < 0), None)
        if entering is None:
            break
        j = entering
        _, _, i = min((Q(row[-1], row[j]), basis[i], i)
                      for i, row in enumerate(lines) if row[j] > 0)
        basis[i] = j
        pivot = lines[i] = [Q(v, lines[i][j]) for v in lines[i]]
        for row in lines + [obj]:
            if row is not pivot and row[j]:
                u = row[j]
                for h, v in enumerate(pivot):
                    if v:
                        row[h] -= u*v
    else:
        raise RuntimeError("simplex iteration limit")
    x = dict(zip(cols, obj[n:n+k]))
    y = [Q(0)]*n
    for i, j in enumerate(basis):
        if j < n:
            y[j] = lines[i][-1]
    m = obj[-1]
    check(min(x.values()) >= 0 and sum(x[s]*mass(s, w) for s in cols) == m, "cost")
    check(all(sum(x[s] for s in subs(b)) >= 1 for b in rows), "fractional cover")
    check(min(y) >= 0 and sum(y) == m, "dual mass")
    # Check that the final tableau still represents the input equalities.
    for i in range(k):
        j = n+i
        slack = lines[basis.index(j)][-1] if j in basis else Q(0)
        check(slack >= 0 and slack + sum(y[t] for t in range(n) if matrix[t][i])
              == prices[i], "slack consistency")
    if oracle_check:
        check(oracle_check(matrix, [1]*n, prices, y) == m, "project cross-check")
    if not integral:
        return m, None, x

    @lru_cache(None)
    def cover(todo):
        if not todo:
            return Q(0)
        first = todo & -todo
        return min(c + cover(todo & ~a) for c, a in zip(prices, masks) if a & first)
    K = cover((1 << n)-1)
    check(m <= K, "relaxation")
    return m, K, x


def hazard(rows, w, den, m):
    # t = den * log((den+1)/den) is in (0,1). All survival probabilities
    # are rational and we clear the denominator of m before comparing.
    z = Q(den, den+1)
    check(all((den*v).denominator == 1 for v in w), "weight denominator")
    avoid = [z**(den*v).numerator for v in w]
    P = Q(0)
    for a in range(1 << len(w)):
        if not any(a & b == b for b in rows):
            P += prod(1-u if (a >> i) & 1 else u for i, u in enumerate(avoid))
    r = max(b.bit_count() for b in rows)
    batch = 1 - (1-z**den)**r
    check(P**m.denominator <= batch**m.numerator, "hazard", rows, w, m)
    return P**m.denominator == batch**m.numerator


def matroid(rows):
    return all(any((B ^ i) | j in rows for j in bits(A & ~B))
               for A, B in product(rows, repeat=2) for i in bits(B & ~A))


def small():
    count = tests = equal = 0
    ranks = [0]*5
    for r in range(1, 5):
        candidates = layer(4, r)
        for family in subs((1 << len(candidates))-1):
            rows = tuple(candidates[b.bit_length()-1] for b in bits(family))
            if not all(any(b & i for b in rows) for i in bits(15)) or not matroid(rows):
                continue
            count += 1
            ranks[r] += 1
            rank = [max((a & b).bit_count() for b in rows) for a in range(16)]
            for tup in multisets(range(1, 5), 4):
                w = tuple(Q(i, 3) for i in tup)
                m, K, _ = optimize(rows, w)
                tests += 1
                sharp = hazard(rows, w, 3, m)
                equal += int(sharp)
                d = min(Q(sum(w[i] for i in range(4) if not (a >> i & 1)), r-rank[a])
                        for a in range(16) if rank[a] < r)
                if d >= 1:
                    check(m == d and K <= r*d, "dense")
                elif all(sum(w[i] for i in range(4) if a >> i & 1) <= rank[a]
                         for a in range(16)):
                    check(sum(w) <= r-1+m, "sparse")
                classes = {sum(j for j in bits(15) if rank[i | j] == 1)
                           for i in bits(15)}
                unit = len(classes) == r and all(sum(w[i.bit_length()-1] for i in bits(a)) == 1
                                                 for a in classes)
                check(sharp == (r == 1 or unit), "rigidity", rows, w)
    check(ranks == [0, 1, 14, 11, 1] and tests == 945, "enumeration", ranks)
    print("Steps 5–9  loopless labelled matroids on four elements:", count,
          "weight cases:", tests, "hazard equalities:", equal)


def tensor():
    tri = layer(3, 2)
    wt = (Q(3, 5),)*3
    m, K, _ = optimize(tri, wt)
    check((m, K) == (Q(9, 10), Q(24, 25)), "triangle")
    for op in ("and", "or"):
        rows = (tuple(i | (j << 3) for i in tri for j in tri) if op == "and"
                else tri + tuple(j << 3 for j in tri))
        u, v, _ = optimize(rows, wt + wt)
        check(u == (m*m if op == "and" else m+m), "tensor")
        if op == "or":
            check(v == K+K, "OR cover")
        hazard(rows, wt+wt, 5, u)
        print("Step 3  two triangles", op, "fractional", u, "integral", v)
    # Substitution on three vertices, each replaced by a 2-of-3 system.
    w = tuple(Q(i, 5) for i in (2, 3, 4) for _ in range(3))
    sub = tuple(i << (3*a) | j << (3*b)
                for a, b in combinations(range(3), 2) for i, j in product(tri, repeat=2))
    v = [optimize(tri, w[3*i:3*i+3])[0] for i in range(3)]
    mm, _, _ = optimize(sub, w, False)
    check(optimize(tri, v)[0] == mm, "substitution")
    hazard(sub, w, 5, mm)
    print("Step 10  2-of-3 substitution, fractional", mm)
    # Actual prime weights, three disjoint bundles. Every cloned row picks
    # one vertex from each of two bundles.
    primes = (3, 5, 7, 11, 13, 17)
    w = tuple(Q(1, p) for p in primes)
    pairs = tuple(sum(1 << (2*j+i) for i, j in zip(picks, chosen))
                  for chosen in combinations(range(3), 2) for picks in product(range(2), repeat=2))
    check(optimize(pairs, w)[:2] == optimize(tri, [w[i]+w[i+1] for i in (0, 2, 4)])[:2],
          "weighted cloning")
    print("Step 15  six odd primes, cloned prices", *optimize(pairs, w)[:2])



def normalize():
    # Cyclic restriction of the lifted rows. Each original vertex has weight one.
    cycle = (3, 6, 12, 24, 17)
    check(not matroid(cycle), "nonmatroid control")
    for rows, n, r, D in ((cycle, 5, 2, 2), (layer(4, 3), 4, 3, 3)):
        m, _, _ = optimize(rows, (Q(1),)*n)
        check(m == Q(len(rows), D), "uniform dual")
        lifted = []
        for row in rows:
            for labels in product(range(D), repeat=r):
                if sum(labels) % D == 0:
                    lifted.append(sum(1 << (D*(bit.bit_length()-1)+label)
                                      for bit, label in zip(bits(row), labels)))
        check(len(set(lifted)) == len(lifted) == D**r*m, "lifted count")
        for k in range(1, r+1):
            check(max(sum(a & s == s for a in lifted) for s in layer(n*D, k))
                  <= D**(r-k), "codegree", k)
        w = (Q(1, D),)*(n*D)
        hazard(lifted, w, D, m)
        # Rational p is a finite analogue of the Poisson endpoint, chosen
        # so that (1/p - 1) / D = 1. Check the expansion for all row pairs.
        p = Q(1, D+1)
        variance = Q(0)
        for a in lifted:
            direct = sum(Q(1, p**((a & b).bit_count()))-1 for b in lifted)
            expanded = sum(D**s.bit_count() * sum(b & s == s for b in lifted)
                           for s in subs(a))
            check(direct == expanded <= (2**r - 1)*D**r, "variance expansion")
            variance += Q(direct, D**(2*r))
        check(variance <= m*(2**r-1), "second moment")
        print("Steps 10a/14  normalized rank", r, "D", D, "edges", len(lifted),
              "m", m, "variance at p=1/(D+1)", variance)


def component_checks(rows, w, x):
    r = max(row.bit_count() for row in rows)
    m = sum(mass(t, w)*v for t, v in x.items())
    active = {s for s, v in x.items() if v >= Q(1, 2**(r+1))}
    for u in {a for s in x for a in subs(s)}:
        check(sum(mass(t, w)*x[t] for t in x if t & u == u) <= mass(u, w),
              "optimal replacement", u)
    retained = set()
    for row in rows:
        local = {s for s in active if s & row == s}
        check(sum(x[s] for s in local) >= Q(1, 2), "active coverage")
        parts = []
        while local:
            d = min(local)
            local.remove(d)
            while True:
                nxt = [t for t in local if d & t]
                if not nxt:
                    break
                t = min(nxt)
                d |= t
                local.remove(t)
            parts.append(d)
        eligible = [d for d in parts
                    if 2*r*sum(x[t] for t in active if d & t == t) >= d.bit_count()]
        check(eligible, "retained component")
        retained.add(min(eligible))
    for k in range(1, r+1):
        check(sum(mass(d, w) for d in retained if d.bit_count() == k) <= 2**(3*r*k)*m,
              "price of connected unions")
    for d in {a for row in rows for a in subs(row)}:
        check(sum(mass(t & ~d, w) for t in active if t & d) <= 2**(2*r+1),
              "extension")
    repair = sum(mass(d, w)*prod(1-min(1, 8*r*r*x[t]) for t in subs(d))
                 for d in retained)
    check(repair <= m and all(any(a & row == a for a in retained) for row in rows),
          "repair")


def rounding():
    # Every nonempty 3-uniform family on a five-vertex ground.
    candidates = layer(5, 3)
    w = (Q(1, 4), Q(1, 3), Q(1, 2), Q(2, 3), Q(1))
    for family in subs((1 << len(candidates))-1):
        rows = tuple(candidates[b.bit_length()-1] for b in bits(family))
        m, K, x = optimize(rows, w)
        component_checks(rows, w, x)
        check(K <= 73*m, "integral")
    # Symmetric optimum with interacting pair payments on every triple.
    x = {t: Q(1, 3) if t.bit_count() == 2 else Q(0)
         for b in candidates for t in subs(b)}
    w = (Q(2, 5),)*5
    check(optimize(candidates, w)[0] == sum(mass(t, w)*v for t, v in x.items()),
          "symmetric optimum")
    component_checks(candidates, w, x)
    # A nonzero repair probability. There are C(16,8) equally weighted
    # payments per row forming a connected family. No enumeration is used.
    n, r, k = 32, 16, 8
    w = Q(1, 3)
    f = [w**j * Q(comb(n, j), comb(r, j)) for j in range(1, r+1)]
    choices = comb(r, k)
    check(f[k-1] == min(f) and 8*r*r < choices < 2**(r+1), "layer k")
    repair = comb(n, r) * w**r * (1-Q(8*r*r, choices))**choices
    check(0 < repair < min(f), "positive, affordable repair")
    print("Steps 11–13  all 1023 nonempty triple families on five vertices;",
          "positive repair test on 16-of-32")


def powers():
    # Q=45. Cumulative labels give exact divisor prices: filling in
    # all lower levels preserves incidence and does not increase cost.
    primes = (3, 3, 5)
    original = (1, 4, 3, 5, 7)
    exact = (1, 4, 2, 5, 6)
    w = tuple(Q(1, p) for p in primes)
    q = (Q(2, 9), Q(2, 27), Q(4, 25))
    for family in subs(31):
        ids = [b.bit_length()-1 for b in bits(family)]
        m, K, _ = optimize(tuple(original[i] for i in ids), w)
        f, J, _ = optimize(tuple(exact[i] for i in ids), q)
        r = max(exact[i].bit_count() for i in ids)
        check(f <= m and K <= (r+1)*J <= (r+1)*(8*r*r+1)*m, "power transfer")
    print("Step 14  all 31 nonempty divisor families for 45")


def cube():
    # Prove the finite switch using rational upper/lower bounds on -log f.
    a = 4
    s = 1 << (a**4)
    r, n, J = s**3, s**3+s**2, a*a
    b = Q(s*s+a*s, n)
    bounds = []
    for h in (0, s//a):
        D, L = a*s+h, r+h
        k = ceil(Q(D, b))
        check(1 <= k <= L and b*(k-1) < D <= b*k and D < L, "minimum")
        # The decrements u_j=(D-b*j)/(L-j) decrease, since b*L>=D.
        check(b*L >= D, "decreasing")
        num = k*D-Q(b*k*(k-1),2)
        bounds.append((Q(num, L), Q(num, L-k+1)/(1-Q(D, L))))
    lo, hi = bounds[0][0], bounds[1][1]
    check(Q(10, 27)**floor(J*lo) < Q(1, 10**54), "fractional upper")
    check((s//a+1)*Q(4, 11)**ceil(J*hi) > 10**12, "integral lower")
    check((1+3*J*s*s*(3*a**4+1))*Q(10, 27)**floor(3*J*lo) < Q(1, 10**6),
          "integral triple upper")
    print("Steps 16–18  a=4, m_J < 10^-54, K_J > 10^12, K_(3J) < 10^-6")


if __name__ == "__main__":
    scalar()
    small()
    tensor()
    normalize()
    rounding()
    powers()
    cube()
