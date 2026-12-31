"""Deterministic exact checks of incidence, measure, lift distributions and arithmetic."""
from fractions import Fraction as F
from math import gcd, prod
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N, CANONICAL_SETS
from kernel import check, data, price, bounds, unpaired


def lifting():
    levels, rows, zeroes = 0, 0, 0
    for n in range(3, 21):
        for g in (1, 2, 3, 4, 6, 12):
            for q in range(1, n):
                d = n - q
                V = {v for v in range(1, g * n) if v % 7 == 2 and v != g * q}
                V.update(q * b for b in range(1, 2 * g + 1) if b != g and b % 3)
                cuts = None
                for a in range(d, n):
                    if gcd(a, q) != 1:
                        continue
                    allcuts = []
                    for U in range((-pow(a, -1, q)) % q, g * q, q):
                        check((U * a + 1) % q == 0)
                        cut = max([F(g*q, v) for v in V if v * U % (g*q) == 0] + [F(0)])
                        zeroes += cut > 0
                        allcuts.append(cut)
                        nonzero = [j for j in range(1, n) if (j * U + 1) % q == 0]
                        check(max(nonzero) == a)
                        for j in range(1, n):
                            # At x=d/a every nonzero residue has scaled distance at least q.
                            c = n * j * U * a + j * d
                            w = n * q * a
                            k = c // w
                            for t in (k, k+1):
                                if j*U != t*q:
                                    check(abs(c-w*t) >= a*q)
                        rows += 1
                    if cuts is None:
                        cuts = sorted(allcuts)
                    check(cuts == sorted(allcuts), n, q, g, a)
                levels += 1
    print('lift distributions', levels, 'actual lifts', rows, 'nonzero cuts', zeroes)


def geometry():
    count = below = above = exact = nonempty = 0
    for n in range(3, 10):
        for mask in range(1 << (n-1)):
            for g in (1, 2, 3, 6):
                B = {g * q for q in range(1, n) if mask & (1 << (q-1))}
                for idx, V in enumerate((B, B | {g*n}, B | {1 + mask % (g*n), g*(n+2), g*n*2+1})):
                    m = (n*n*exact_p_N(V, n)) if V else F(n*n)
                    low, main, high = bounds(n, g, V)
                    check(low <= m <= high, n, g, V, m, (low, main, high))
                    D, W = data(n, g, V)
                    S = sum(max(0, z - 12*len(W)) for z in price(n,g,V).values())
                    check(S <= m)
                    if len(D) == 1 and not W:
                        check(m == main)
                    count += 1
                    below += m < main
                    above += m > main
                    exact += m == main
                    nonempty += bool(V)
    check(above and below and exact and count == above + below + exact)
    print('exhaustive grids and edits', count, 'native oracle', nonempty, 'below/equal/above', below, exact, above)
    other = 0
    for name, (V, n) in CANONICAL_SETS.items():
        m = n*n*exact_p_N(V, n)
        for g in (1, 2, 4):
            low, _, high = bounds(n, g, V)
            check(low <= m <= high, name)
            other += 1
    print('canonical checks', other)


def primes(u):
    ps = []
    for i in range(2, u+1):
        if all(i % p for p in ps if p*p <= i):
            ps.append(i)
    return ps


def arithmetic():
    cases = 0
    for n in list(range(3, 180)) + [2311, 30031]:
        used = set()
        ps = primes(n) if n < 2500 else primes(400)
        vals = []
        for d in range(1, n):
            v = n-d
            h = F(1)
            for p in ps:
                if p*p > v:
                    break
                if v % p == 0:
                    if p > d:
                        check(p not in used)
                        used.add(p)
                    else:
                        h *= F(p, p-1)
                    while v % p == 0:
                        v //= p
            if v > 1:
                if v > d:
                    check(v not in used)
                    used.add(v)
                else:
                    h *= F(v, v-1)
            vals.append(h**4)
        B = 1
        while B < n and B <= 512:
            cs = [(p, F(p,p-1)**4-1) for p in primes(2*B)]
            U = B * prod(1+c*F(1,p) for p,c in cs) + prod(1+c for p,c in cs)
            check(sum(vals[B-1:2*B-1]) <= U)
            cases += 1
            B *= 2
    print('fourth moment shells', cases)
    crt = 0
    for X in (5, 10, 17, 24, 51, 100, 211):
        for r in range(1, X+1):
            z = [F(1)]*r
            L = 2**X
            n, M = L, 1
            groups = []
            for p in primes(X):
                i = z.index(min(z))
                z[i] *= F(p,p-1)
                a = ((i+1-n)*pow(M,-1,p)) % p
                n += a*M
                M *= p
                groups.append((i+1,p))
            check(L <= n < L+M and all((n-d)%p == 0 for d,p in groups))
            check(max(z) <= 2*min(z))
            check(prod(z) >= sum(F(1,j) for j in range(1,X+1)))
            crt += 1
    print('balanced CRT constructions', crt)


def budgets():
    k = 0
    for n in range(3, 30):
        for g in (1, 2, 3, 4, 6, 10, 12):
            W = {w for w in range(1, 5*g*n+1) if w % g and w % 4 != 3}
            total = F(0)
            for w in W:
                a, b = F(w,g).as_integer_ratio()
                xs = [q for q in range(1,n) if a % q == 0 and (a//q)*(n-q) < 2*b*n]
                check(len(xs) <= 2*b)
                total += F(len(xs), b)
                k += 1
            check(total <= 2*len(W))
        V = set(range(1,9*n//4+1,2))
        V.update(range(2*n, 9*n//4+1))
        check(unpaired(n,2,V) == list(range(1,n)))
        for q in range(3*n//4+1, n):
            if 3*q <= 9*n//4:
                continue
            for v in (V, V|{q}):
                zero = sum(all((1+j*q)*w%(2*q) for w in v) for j in range(2))
                check(zero == 2-int(q in v and q % 2 == 1), n, q, zero)
    print('nonintegral outsiders', k, 'doubled-grid lift counts passed')


if __name__ == '__main__':
    geometry()
    lifting()
    arithmetic()
    budgets()
    print('PASS')
