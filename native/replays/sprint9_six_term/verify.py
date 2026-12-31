"""Exact checks for the Sprint 9 six-term package: the 36-runner four-interval certificate
(65,536 races and its 63-speed extension) and the 60-runner controls. Integers and Fractions only.
The 60-runner part is the sprint reader's own replay, with its checks of an unreviewed draft removed.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import ceil, comb, floor, gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N, dist_to_int

N = 60


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def cells(speeds):
    # Intersection with all closed good strips. No identification at the seam
    # remains after the first retained positive speed.
    out = [(F(0), F(1))]
    for v in sorted(speeds):
        new = []
        for a, b in out:
            for j in range((v*a)//1, (v*b)//1 + 1):
                c = max(a, F(j*N+1, v*N))
                d = min(b, F((j+1)*N-1, v*N))
                if c <= d:
                    new.append((c, d))
        out = new
    mass = sum(b-a for a, b in out)
    check(mass == exact_p_N(speeds, N) and mass > 0, mass)
    check(out == [(1-b, 1-a) for a, b in reversed(out)], 'reflection')
    check(all(c > b for (_, b), (c, _) in zip(out, out[1:])), out)
    return out


def integer_cells(c, factor=1):
    d = lcm(factor, *(x.denominator for pair in c for x in pair))
    return d, [(int(a*d), int(b*d)) for a, b in c]


def widths(c, name, zero, half=None):
    # At the midpoint of a lifted interval choose the nearest center of the
    # periodic mask. Add half the length, capping the radius at 1/2.
    d, pairs = integer_cells(c, 2)
    last = (d-1)//max(b-a for a, b in pairs)
    for bit, expected in enumerate((zero, half)):
        if expected is None:
            continue
        def cost(u):
            radius2 = max(u*(b-a) + abs((u*(a+b)-bit*d+d) % (2*d)-d)
                          for a, b in pairs)
            return min(radius2, d)
        val, owner = min((cost(u), u) for u in range(1, last+1))
        got = (F(val, 2*d), owner)
        check(got == expected, (name, got))
        print(name, 'cells', len(c), 'singletons', sum(a == b for a, b in pairs),
              'last u', last, 'center', F(bit, 2), 'width', got[0], 'at', owner)


def rank_add(pivots, left, right, n):
    # Actual rows use the reflected cells for the second sum.
    if len(pivots) == n:
        return
    p = 1009
    vals = [0]*n
    for j in left:
        vals[j] += 1
    for j in right:
        vals[n-1-j] += 1
    for j in range(n):
        x = vals[j] % p
        if x:
            if j not in pivots:
                inv = pow(x, -1, p)
                pivots[j] = [(y*inv) % p for y in vals]
                return
            for k in range(j, n):
                vals[k] = (vals[k]-x*pivots[j][k]) % p


def labels(c, factor, name, unique=False):
    d, pairs = integer_cells(c, 2*factor)
    n = len(c)
    # Label by rounding the midpoint. Check even this explicit candidate
    # on every possible row through length six, including zero-length cells.
    z = [((factor*(a+b)+d)//(2*d))*(d//factor) for a, b in pairs]
    check(all(x+y == d for x, y in zip(z, reversed(z))), 'reflected labels')
    triples = []
    for k in range(4):
        for word in combinations_with_replacement(range(n), k):
            lo = sum(pairs[j][0] for j in word)
            hi = sum(pairs[j][1] for j in word)
            value = sum(z[j] for j in word)
            for h in range(lo//d, hi//d+1):
                triples.append((max(0, lo-h*d), min(d, hi-h*d), word, value-h*d))
    end = -1
    pivots = {}
    for lo, hi, word, value in sorted(triples):
        if lo <= end:
            check(oldvalue == value, (name, oldword, word))
            if unique:
                rank_add(pivots, word, oldword, n)
        if hi > end:
            end, oldword, oldvalue = hi, word, value
    print(name, 'passes through six, triple fragments', len(triples), 'factor', factor)
    if unique:
        # Include the two-term rows t,1-t explicitly.
        for j in range(n):
            rank_add(pivots, (j,), (j,), n)
        check(len(pivots) == n, len(pivots))
        q = lcm(*(F(x, d).denominator for x in z))
        error = F(max(abs(x-t) for x, pair in zip(z, pairs) for t in pair), d)
        check((q, q*error) == (1200, F(1, 2)), (q, error))
        print(name, 'rank mod 1009', n, 'label lcm', q, 'scaled error', q*error)
        row = [F(71, 1440)]*3 + [F(359, 2400)]*3 + [F(121, 300)]
        owners = [j for t in row for j, (a, b) in enumerate(c) if a <= t <= b]
        total = F(sum(z[j] for j in owners), d)
        forced = [F(59, 1200)]*3 + [F(179, 1200)]*3 + [F(121, 300)]
        check([F(z[j], d) for j in owners] == forced, owners)
        check(sum(row) == 1 and total == F(599, 600), owners)
        print(name, 'seven times, total', sum(row), 'label sum', total)


def test():
    v = (set(range(1, 60)) - {57}) | {114}
    w = set(range(1, 62)) - {4, 11}
    check(len(v) == len(w) == N-1 and gcd(*v) == gcd(*w) == 1, 'input')
    full = cells(v)
    widths(full, 'V', (F(5, 57), 1200), (F(1, 8), 450))
    c = cells(v-{20})
    labels(c, 1200, 'V-20', True)
    widths(c, 'V-20', (F(47, 246), 850), (F(65, 342), 800))
    widths([(a, b) for a, b in c if a < b], 'V-20 trimmed', (F(29, 342), 20))
    e = cells(v-{1})
    units = [F(a, N) for a in range(1, N) if gcd(a, N) == 1]
    check(all(any(a <= t <= b for a, b in e) for t in units), 'units')
    diff = {(x-y) % 1 for x in units for y in units}
    check(diff == {F(k, 30) for k in range(30)}, 'differences')
    a, b, h = F(1, 120), F(1, 60), F(61, 6840)
    check(2*a == b and a < h < 2*h-a < b and (h, b) in e and e[0][0] == a, e)
    print('V-1 rejection inputs, unit differences', len(diff), 'a,c,b', a, h, b)
    widths(e, 'V-1', (F(143, 456), 15))
    rem = [(a, b) for a, b in e if a < b]
    labels(rem, 20, 'V-1 trimmed')
    widths(rem, 'V-1 trimmed', (F(1, 5), 12))
    widths(cells(w), 'W', (F(154, 885), 44), (F(5, 16), 330))
    check(min(dist_to_int(j*F(81, 320)) for j in w) == F(1, 40), 'W time')
    for j in (22, 44, 61):
        labels(cells(w-{j}), 44, 'W-'+str(j))


def plus(X, Y):
    # Exact Minkowski sum on the circle. Keep seam and singleton contacts.
    d = lcm(*(t.denominator for c in (X+Y) for t in c))
    x = [(int(a*d), int(b*d)) for a, b in X]
    y = [(int(a*d), int(b*d)) for a, b in Y]
    z = []
    for a, b in x:
        for c, h in y:
            for k in range((a+c)//d, (b+h)//d+1):
                z.append((max(0, a+c-d*k), min(d, b+h-d*k)))
    out = []
    for a, b in sorted(z):
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return [(F(a, d), F(b, d)) for a, b in out]


def triple_check():
    w = set(range(1, 62))-{4, 11}
    s = cells(w)
    ss = plus(s, s)
    for i, expected in [(0, 46), (22, 45), (23, 1), (44, 46), (61, 46)]:
        sums = plus(ss, s if i == 0 else cells(w-{i}))
        check(len(sums) == expected and (sums == [(0, 1)]) == (i == 23), i)
        print('W, S+S+K, deletion', i or 'none', 'pieces on [0,1]', len(sums),
              'first left endpoint', sums[0][0], 'full', i == 23)



def four_intervals():
    arcs = [(F(65, 432), F(179, 1188)), (F(109, 252), F(187, 432)),
            (F(469, 1044), F(971, 2160)), (F(613, 1260), F(71, 144))]
    q = F(1, 36)
    check(all(0 < a < b < F(1, 2) for a, b in arcs), 'arcs')
    limit = floor(F(1 - 2*q) / max(b-a for a, b in arcs))
    # v clears [a,b] throughout iff v[a,b] lies in one closed strip [j+q, j+1-q].
    safe = {v for v in range(1, limit+1)
            if all(ceil(v*b+q-1) <= floor(v*a-q) for a, b in arcs)}

    def hit(v):
        return any(v*a < k+q and k-q < v*b for a, b in arcs for k in range(v+1))

    check(safe == {v for v in range(1, limit+1) if not hit(v)}, 'two enumerations')
    check(limit == 144 and len(safe) == 63 and 2 not in safe, 'count')
    options = set(range(19, 37)) - {20, 30}
    fixed = set(range(1, 19)) | {60}
    union = fixed | options | {2*i for i in options}
    check(len(fixed) == 19 and len(options) == 16 and len(union) == 51 and 2 in union, 'menu')
    check(not (fixed & options) and not ({2*i for i in options} & (fixed | options)), 'disjoint')
    required = union - {2}
    check(len(required) == 50 and required <= safe, 'fifty')
    print('36 runners: races', 2**len(options), 'each with', len(fixed)+len(options),
          'speeds; union without 2 has', len(required), 'speeds, all clear the four intervals')
    coefficients = [0]*4
    total = 0
    # Lowercase = reflected interval, with label 1 - x.
    for word, integer, weight in [('Bddddd', 3, 53), ('Cddddd', 3, -39),
                                  ('CDDb', 2, 41), ('AAAcDd', 2, 2), ('ABBDD', 2, -6)]:
        check(1 <= len(word) <= 6, word)
        left = right = 0
        total += integer*weight
        for letter in word:
            index = 'ABCD'.index(letter.upper())
            a, b = arcs[index]
            if letter.islower():
                a, b = 1-b, 1-a
                total -= weight
                coefficients[index] -= weight
            else:
                coefficients[index] += weight
            left += a
            right += b
        check(left <= integer <= right, word)
        print(word, left, '<=', integer, '<=', right, 'weight', weight)
    check(coefficients == [0]*4 and total == 1, 'cancellation')
    print('weighted sum: label coefficients', coefficients, 'right side', total)
    print('speeds up to', limit, 'clearing all four intervals:', len(safe))
    print(*sorted(safe))
    print('34-subsets of these', comb(len(safe), 34))
    for D in range(217, 235):
        loss = 11*ceil(F(D, 18)) + ceil(F(D, 3))
        check(loss < D, D)
        check(11*ceil(F(D+18, 18)) + ceil(F(D+18, 3)) == loss + 17, D)
    print('lift budget 11*ceil(P/18)+ceil(P/3) < P for every P >= 217')


if __name__ == '__main__':
    four_intervals()
    test()
    triple_check()
    print('Establishes: the five sum inclusions and the cancellation of Steps 4-5; the list of 63')
    print('speeds; at n=60 the solution, its uniqueness (rank mod 1009), the seven-term row, the')
    print('exact best radii, the inputs of the rejection at deletion 1, and S+S+K = circle at 23.')
    print('Does not establish: any statement about all races; the open question is untouched.')
