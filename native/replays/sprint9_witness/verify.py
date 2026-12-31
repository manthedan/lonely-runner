"""Exact checks for the Sprint 9 witness-count package. Integers and Fractions only.

Recomputes, from the definition, the witness count K of every stored minimizing list
(minima.txt, blocked.txt), checks admissibility, compares with the table of the blueprint,
and tests the finite window inequality of Step 5 on those lists and on the family of Step 8.
It does not repeat the exhaustive search (exact.cpp), which takes several minutes.
"""
from fractions import Fraction
from math import ceil, gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_K_at_M, exact_p_N

HERE = Path(__file__).resolve().parent

TABLE = {8: (0, 0, 0, 0), 9: (4, 4, 14, 28), 10: (10, 10, 10, 50), 11: (6, 6, 6, 70),
         12: (8, 8, 10, 20), 13: (2, 6, 18, 88), 14: (10, 10, 18, 118), 15: (14, 20, 20, 70),
         16: (12, 18, 24, 156), 17: (20, 20, 40, 214), 18: (20, 20, 36, 232),
         19: (22, 24, 34, 172), 20: (16, 22, 24, 284), 21: (20, 24, 48, 218)}


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def strict(n, V, a, q):
    return all(n*min(a*v % q, -a*v % q) > q for v in V)


def bands(n, V):
    """Strict reduced fractions a/q, 0 <= a < q <= 6n, by open band j (jn<q<(j+1)n) and endpoints."""
    open_band = [0]*6
    ends = 0
    first = None
    for q in range(1, 6*n+1):
        c = sum(1 for a in range(q) if gcd(a, q) == 1 and strict(n, V, a, q))
        if c and first is None:
            first = q
        if q % n == 0:
            ends += c
        else:
            open_band[q//n] += c
    return open_band, ends, first


def omissions(n, V):
    """Least number of omissions from G, 2G, ..., floor(n/2)G over all steps G >= 1."""
    S = set(V)
    half = n//2
    return min(sum(1 for j in range(1, half+1) if j*G not in S) for G in range(1, 3*n+2))


def window(n, V):
    """Both sides of K_j >= 2*sum_x max(0, C_j(x) - c_j*B_j), j = 1..4, and the m_j."""
    S = set(V)
    half = n//2
    B = [sum(1 for v in V if 4*v > 5*n and 2*v < 5*n), sum(1 for v in V if 2*v > 3*n),
         sum(1 for v in V if 2*v > 5*n), 0]
    cap = [3, 5, 1, 0]
    lows = [lambda x: Fraction(3*n+x, 2), lambda x: 2*n+x, lambda x: 3*n+2*x, lambda x: 4*n+2*x]
    m, bound = [], []
    for j in range(1, 5):
        X = [x for x in range(1, half+1) if all(i*x not in S for i in range(1, j+1))]
        total = 0
        for x in X:
            C = sum(1 for q in range(j*n+1, (j+1)*n) if q > lows[j-1](x) and gcd(q, x) == 1)
            total += 2*max(0, C - cap[j-1]*B[j-1])
        m.append(len(X))
        bound.append(total)
    return m, B[:3], bound


def stored():
    rows = []
    for name in ('minima.txt', 'blocked.txt'):
        for line in HERE.joinpath(name).read_text().splitlines():
            f = line.split()
            rows.append((f[0], int(f[1]), int(f[2]), int(f[3]), tuple(int(x) for x in f[5:])))
    return rows


def main():
    rows = stored()
    best = {}
    lists = {}
    for kind, n, d, K, V in rows:
        check(len(V) == len(set(V)) == n-1 and 1 <= min(V) and max(V) <= 3*n and gcd(*V) == 1, V)
        check(omissions(n, V) >= d, (n, d, V))
        ob, ends, first = bands(n, V)
        check(sum(ob)+ends == K, (n, d, K, V))
        check(sum(exact_K_at_M(V, n, q) for q in range(2, 6*n+1)) == K, 'oracle')
        check((exact_p_N(V, n) == 0) == (K == 0), 'length')
        if kind == 'blocked':
            check(first is None or first > 3*n, (n, V))
        m, B, bound = window(n, V)
        check(all(ob[j] >= bound[j-1] for j in range(1, 5)), (n, V, ob, bound))
        key = (kind, n, d)
        check(best.setdefault(key, K) == K, key)
        lists[key] = lists.get(key, 0) + 1
    print('stored lists', len(rows), 'all admissible, K recomputed two ways, window bounds hold')
    print('n  d,K at rate 1/8, 1/6, 1/4;  K with no witness through 3n (rate 1/8);  lists at 1/8')
    for n in range(8, 22):
        ds = [ceil(Fraction(n, e)) for e in (8, 6, 4)]
        got = tuple(best[('exact', n, d)] for d in ds) + (best[('blocked', n, ds[0])],)
        check(got == TABLE[n], (n, got))
        print(n, ' '.join(f'{d},{k}' for d, k in zip(ds, got)), got[3], lists[('exact', n, ds[0])])
    V13 = (1, 2, 3, 5, 7, 8, 9, 10, 11, 12, 17, 19)
    wit = [(a, q) for q in range(1, 79) for a in range(q) if gcd(a, q) == 1 and strict(13, V13, a, q)]
    check(wit == [(6, 25), (19, 25)], wit)
    print('n=13 unique minimizer: strict witnesses through 78 are', wit)
    V8 = (1, 4, 5, 6, 7, 11, 13)
    ties = [Fraction(a, 8) for a in range(8) if all(8*min(a*v % 8, -a*v % 8) >= 8 for v in V8)]
    print('n=8: no strict witness through 48; equality times', *ties)
    for n in (24, 48, 96):
        V = [x for x in range(1, n) if not (x % 2 == 0 and 4*x >= n and 2*x < n)]
        V += list(range(3*n - n//8 + 1, 3*n+1))
        check(len(V) == n-1 and omissions(n, V) >= n//8, n)
        ob, ends, first = bands(n, V)
        m, B, bound = window(n, V)
        check(m[0] == n//8 and B[0] == 0 and ob[1] >= bound[0], n)
        print('family n', n, 'omissions', omissions(n, V), 'm', m, 'B', B,
              'window bound', bound[0], 'K_1', ob[1], 'K', sum(ob)+ends)
    print('Establishes: every stored list is admissible and has the stated K; the table equals the')
    print('stored search output; the finite window inequality holds on all these lists.')
    print('Does not establish: minimality (that is the exhaustive search exact.cpp, cross-checked')
    print('by crosscheck.py for n=9..13 at rate 1/8 only), nor any bound for large n.')


if __name__ == '__main__':
    main()
