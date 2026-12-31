"""Finite exact controls for the residue characterization and the boundary argument."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import (CANONICAL_SETS, dist_to_int, exact_L, verify_lp_dual_exact,
                    verify_f_kill_mass, verify_g2_barrier_exact, verify_239_240_exact)


def require(ok, *detail):
    if not ok:
        raise ArithmeticError(detail)


def in_g(n, v):
    t = (v & -v).bit_length()-1
    return n < v <= 2*n and t >= 3 and t % 2 == 1


def grow(m, pi, p):
    anchors = [a for a, b in pi.items() if gcd(a*b, m) == 1][:2]
    require(len(anchors) == 2)
    arrows = {}
    for a, u in pi.items():
        inserted = {b for b in range(1, p) if a == anchors[b % 2]}
        other = sorted(set(range(p))-inserted)
        require(len(other) >= 2)
        cycle = dict(zip(other, other[1:]+other[:1]))
        for b in range(p):
            if b in inserted:
                arrows[a, b] = (0, b)
                arrows[0, b] = (u, b)
            else:
                arrows[a, b] = (u, cycle[b])

    def crt(a, b):
        return a+m*((b-a)*pow(m, -1, p) % p)
    return {crt(*a): crt(*b) for a, b in arrows.items()}


def permute(P):
    m = P[0]
    pi = {a: a for a in range(1, m)}
    for p in P[1:]:
        pi = grow(m, pi, p)
        m *= p
    require(set(pi) == set(pi.values()) == set(range(1, m)))
    require(all(gcd(gcd(a, b), m) == 1 and gcd(a-b, m) in P for a, b in pi.items()))
    require(sum(gcd(a*b, m) == 1 for a, b in pi.items()) >= 2)
    return pi


def edges(m, D):
    require({(-d) % m for d in D} == set(D))
    return [(a, (a+d) % m) for a in range(m) for d in sorted(D) if gcd(gcd(a, d), m) == 1]


def solve(m, D, weight):
    E = edges(m, D)
    r, s = weight.numerator, weight.denominator
    left = [(a, j) for a in range(m) for j in range(r)]
    adj = {u: [(b, k) for a, b in E if u[0] == a for k in range(s)] for u in left}
    mate = {}

    def augment(u, visited):
        for v in adj[u]:
            if v in visited:
                continue
            visited.add(v)
            if v not in mate or augment(mate[v], visited):
                mate[v] = u
                return True
        return False

    for u in left:
        augment(u, set())
    reachable = set(left)-set(mate.values())
    pending, right = list(reachable), set()
    while pending:
        u = pending.pop()
        for v in adj[u]:
            right.add(v)
            require(v in mate, u, v)
            if mate[v] not in reachable:
                reachable.add(mate[v])
                pending.append(mate[v])
    cover = ({u[0] for u in set(left)-reachable}, {v[0] for v in right})
    require(all(a in cover[0] or b in cover[1] for a, b in E))
    price = len(cover[0])*weight+len(cover[1])
    require(price == F(len(mate), s))
    if m <= 15:
        use = Counter((a, b) for (b, _), (a, _) in mate.items())
        matrix = [[int(i == a or i == b+m) for i in range(2*m)] for a, b in E]
        dual = [F(use[pair], s) for pair in E]
        value = verify_lp_dual_exact(matrix, [1]*len(E), [weight]*m+[1]*m, dual)
        require(price == value)
    return price, cover


def graph_controls():
    cases = 0
    primes = (3, 5, 7, 11, 13)
    for j in range(1, 6):
        for P in combinations(primes, j):
            permute(P)
            cases += 1
    print("CRT permutations", cases, "largest modulus", prod(primes))
    count = 0
    for m in (3, 5, 7, 9):
        for mask in range(1, 1 << ((m+1)//2)):
            D = {a for a in range(m) if mask >> min(a, m-a) & 1}
            for weight in (F(1), F(5, 6)):
                solve(m, D, weight)
                count += 1
    print("symmetric residue graphs with primal and native LP dual certificates", count)
    for m, P in [(3, [3]), (5, [5]), (15, [3, 5]), (35, [5, 7])]:
        D = {d for d in range(m) if gcd(d, m) in P}
        prices = []
        for weight in (F(1), F(5, 6)):
            cost, _ = solve(m, D, weight)
            require(cost == weight*(m-1))
            prices.append(cost*F(1, 2*m))
        print("prime family", P, "ordinary and G-free costs per n", *(str(p) for p in prices))
    P = primes[:4]
    m = prod(P)
    D = {a for a in range(m) if m//gcd(a, m) in P}
    E = edges(m, D)
    units = {a for a in range(m) if gcd(a, m) == 1}
    active = {a for a, b in E}
    require(len(units) == 480 and len(active) == 968)
    require(all(a in units or b in units for a, b in E))
    # The active nonunits can reach units only, with an excess of eight.
    cost, _ = solve(m, D, F(1))
    require(cost == 960)
    print("Hall obstruction modulus", m, "active", len(active), "unweighted price", cost)


def two_pivots():
    for a, b, target in [(265, 91, 20100), (3, 77, 186)]:
        m = a*b
        require(gcd(a, b) == 1)
        ratios = [F(sum(gcd(i, v) == 1 for i in range(v)), v) for v in (a, b)]
        require(max(ratios) < F(4, 5))
        left, right, arrows = set(), set(), []
        i = 0
        for _ in range(m):
            j = (i+a) % m
            nxt = (j-b) % m
            for r in (i, nxt):
                if r not in left and j not in right and gcd(gcd(r, j), m) == 1:
                    arrows.append((r, j))
                    left.add(r)
                    right.add(j)
            i = nxt
        require(len(arrows) == len(left) == len(right) == target)
        require(all((j-i) % m in (a, b) for i, j in arrows))
        require(i == 0)
        if a == 265:
            require(6*target-5*m == 25)
        else:
            require(5*target > 4*m)
        print("two pivots", a, b, "individual ratios", *(str(r) for r in ratios),
              "matching", target, "mod", m, "cost before G", F(target, 2*m))


def reserve_controls():
    w, t = F(5, 6), F(29, 30)
    P = 2**20
    delta = F(1, 100000*P)
    require((F(2, 3)+2*delta) < (w+t)*F(3, 8))
    require(F(1, 6)-2*delta > F(1, 60)+(w-F(1, 60))*F(1, 6))
    # sqrt(3)/2 < 7/8, the nonconstant correlation factor.
    require(F(3, 4) < F(49, 64) and F(1, 6)*F(5, 8)*F(1, 8) > F(1, 80))
    require(F(1, 160)-F(640, P) > F(1, 200))
    require(F(1, 40000*P) > 2*delta)
    require(F(1, 20)*F(1, 256)*(F(1, 160)-F(1, 640)) > 2*delta)
    require(F(1, 20)*F(1, 16)*F(1, 5) == F(1, 1600))
    k = 10
    L = 2**k
    active = {i for i in range(2, L, 2) if not in_g(L, L+i)}
    wk = F(len(active), L//2)
    require(wk == F(426, 512) and wk*F(6, 5)*F(1, 60) > F(1, 128))
    require(1-F(2, 128) >= t)
    for j in range(11, 25):
        refined = wk+(F(1, 2**(j-1)) if j % 2 else 0)
        require(wk <= refined <= w)
        wk = refined
    count = 0
    for m in (3, 5, 7, 9):
        subsets = [frozenset(i for i in range(m) if (mask >> i) & 1) for mask in range(1 << m)]
        for mask in range(1, 1 << ((m+1)//2)):
            D = {a for a in range(m) if mask >> min(a, m-a) & 1}
            graph = edges(m, D)
            N = {A: frozenset(j for i, j in graph if i in A) for A in subsets}
            best = max(w*len(A)-len(N[A]) for A in subsets)
            I = max(subsets, key=lambda A: w*len(A)-t*len(N[A]))
            require(not I.intersection(N[I]))
            reduced = max(w*len(A)-len(N[A] & N[I])-t*len(N[A]-N[I]) for A in subsets)
            require(reduced == best)
            if w*m-best <= (F(2, 3)+2*delta)*m:
                require(8*len(N[I]) <= 3*m)
            count += 1
    print("reserve cut systems", count, "eligible even copies at modulus", L, len(active))


def residual_control(n, m, D, weight):
    price, (evens, odds) = solve(m, D, weight)
    holes = {x for x in range(1, n//2+1, 2) if x % m in D}
    fixed = set(range(1, n+1))-holes
    free = {v for v in range(n+1, 2*n+1) if weight < 1 and in_g(n, v)}
    chosen = {v for v in range(n+1, 2*n+1) if v % m in (odds if v % 2 else evens)}-free
    number = 0
    for shift in (0, 1):
        for q in (range(1, n+1) if shift else range(n+1, 2*n+1)):
            for a in range(q):
                if gcd(a, q) != 1:
                    continue
                t = F(n*a+shift, n*q)
                u, d = t.numerator, t.denominator
                if any(n*min(v*u % d, -v*u % d) < d for v in fixed):
                    continue
                if shift:
                    x = n-(n+pow(a, -1, q)) % q
                    pair = (x+q, 2*x+q)
                else:
                    j = pow(a, -1, q)
                    x = min(j, q-j)
                    pair = (q-x, q)
                require(x in holes and n < pair[0] < pair[1] <= 2*n)
                require(all(n*dist_to_int(t*v) < 1 for v in pair))
                require(set(pair).intersection(chosen | free))
                number += 1
    print("residual", n, m, sorted(D), weight, "rows", number, "chosen", len(chosen),
          "limiting cost per n", price*F(1, 2*m))
    return len(chosen)


def direct(n, s, h):
    H = 9*n//4
    q = h-s
    require(0 < q <= n and gcd(h, s) == 1)
    t = F(n*pow(-s, -1, q)+1, n*q)
    got = {v for v in range(1, H+1) if n*dist_to_int(v*t) < 1}
    if 2*h+s < 3*n:
        Q, pivot = 2*h+s, h
        require(H < Q < 3*n)
    else:
        Q, pivot = h+s, s
        require(h+2*s > H and n < Q < 2*n)
    z = F(pow(pivot, -1, Q), Q)
    ordinary = {v for v in range(1, H+1) if n*dist_to_int(v*z) <= 1}
    require(got == ordinary, n, s, h, got, ordinary)
    return got


def simple_row(n, s, h):
    H = 9*n//4
    require(n < h <= n+s and 2*s <= n and h+s < 2*n)
    require(2*h+s > H and (2*h+s < 3*n or h+2*s > H))
    require(gcd(h, s) == 1)
    return {v for v in (h, h+s, 2*h) if v <= H}


def crt_control(n):
    m = 15
    pi = permute((3, 5))
    choices = {a: max(s for s in range(1, n//2+1, 2) if s % m == (b-a) % m)
               for a, b in pi.items()}
    used = set()
    high = []
    for h in range(n+1, 3*n//2+1):
        if h % m == 0:
            continue
        s = choices[h % m]
        if h > n+s or 2*(h+s) <= 3*n or h+s >= 2*n or gcd(h, s) > 1:
            continue
        if 2*h+s >= 3*n and 4*(h+2*s) <= 9*n:
            continue
        row = simple_row(n, s, h)
        require(not used.intersection(row) and all(v % m for v in row))
        used.update(row)
        high.append(row)
        if n <= 240:
            require(direct(n, s, h) == row | {s})
    print("CRT sample", n, "disjoint", len(high), "avoiding G",
          sum(not any(in_g(n, v) for v in r) for r in high))


def boundary_control(n, x, u):
    require(x % 2 and (u-x) % 8 == 0 and 39*n < 200*u < 41*n)
    occupied = set()
    base = 0
    for h in range(n+1, n+x+1):
        if gcd(h, x) > 1 or in_g(n, h) or in_g(n, h+x):
            continue
        if 2*h+x >= 3*n and 4*(h+2*x) <= 9*n:
            continue
        row = simple_row(n, x, h)
        require(not occupied.intersection(row))
        occupied.update(row)
        base += 1
    extra = []
    for s in (u, 2*u):
        new = set()
        count = 0
        for h in range(113*n//100+1, (118*n+99)//100):
            partner = h+s+(x if s == u else -x)
            if gcd(h, x) == 1 or partner % 16 != 8 or gcd(h, s) > 1:
                continue
            row = simple_row(n, s, h)
            require(row == {h, h+s} and in_g(n, partner))
            require(not any(in_g(n, v) for v in row))
            require(not (new | occupied).intersection(row))
            new.update(row)
            count += 1
            if n < 11000 and count == 1:
                require(direct(n, s, h) == row | {s})
        extra.append(count)
    cap = sum((v & -v).bit_length() % 2 == 1 for v in range(1, n//2+1))
    require(all(extra) and base+min(extra) > cap, n, cap, base, extra)
    print("boundary control n,x,u", n, x, u, "cap", cap, "base", base, "additional", extra)


def main():
    require(verify_f_kill_mass() and verify_239_240_exact() and verify_g2_barrier_exact())
    require(exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for V, n in CANONICAL_SETS.values():
        require(len(set(V)) == n)
    print("oracle controls", len(CANONICAL_SETS), "canonical and four named")
    graph_controls()
    reserve_controls()
    two_pivots()
    D = {3, 5, 6, 9, 10, 12}
    for w in (F(1), F(5, 6)):
        residual_control(120, 15, D, w)
        cost = residual_control(120, 15, {0}, w)
        require(cost < 56)
        residual_control(45, 9, {0, 3, 6}, w)
    for n in (240, 2000, 20000):
        crt_control(n)
    boundary_control(10092, 5045, 2029)
    boundary_control(100072, 50035, 20051)
    print("PASS exact controls only")


if __name__ == "__main__":
    main()
