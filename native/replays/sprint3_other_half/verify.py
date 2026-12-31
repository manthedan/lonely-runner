"""Exact controls for the two end intervals. Run from fd415a45 repository root."""
import sys
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import (CANONICAL_SETS, dist_to_int, exact_L,
                    verify_239_240_exact, verify_f_kill_mass, verify_g2_barrier_exact)


def check(ok, *why):
    if not ok:
        raise ArithmeticError(why)


def oracle_controls():
    check(verify_f_kill_mass() and verify_g2_barrier_exact() and verify_239_240_exact())
    check(exact_L([1, 3, 4, 7])[0] == F(1, 5))
    # Use n including a stationary runner. Records outside the height range
    # still calibrate the low-label count and direct distance evaluator.
    small = candidates = 0
    for name, (speeds, _) in CANONICAL_SETS.items():
        n = len(speeds) + 1
        small += int(4 * max(speeds) <= 9 * n)
        omissions = set(range(1, n + 1)) - set(speeds)
        # All these sizes are below 10**6, so the lambda condition requires a power of two.
        check(n < 10**6)
        candidates += sum(1 for y in omissions if not y % 2 and
                          10**6 * abs(2*y-n) <= 2*n and y & (y-1) == 0)
        for d in omissions:
            for h in range(n + d + 1, 2*n):
                if 4*d > n and gcd(h, d) == 1:
                    labels, time, _ = row(n, 'P', d, h)
                    expected = {v for v in speeds if 4*v <= 9*n and dist_to_int(v*time) < F(1, n)}
                    check(expected == labels.intersection(speeds), name, d, h)
    check(candidates == 0)
    print('Canonical sets, within height, in-window candidates', len(CANONICAL_SETS), small, candidates)
    print('F_KILL, G2_BARRIER, 239_240 and COPRIME_1347 controls passed')


@lru_cache(maxsize=None)
def row(n, kind, d, h):
    H = 9*n//4
    check(4*d > n and d <= n and gcd(d, h) == 1, n, kind, d, h)
    if kind == 'P':
        check(n+d < h < 2*n and 2*h-d > H, n, kind, d, h)
        labels = {h-d, h, h+d}
        b = pow(d, -1, h)
        indexed = ordinary = F(b, h)
        check(pow(b, -1, h) == d)
    else:
        check(kind == 'L' and n < h < n+d and h > 2*d and
              h+d < 2*n and H < 2*h+d < 3*n, n, kind, d, h)
        labels = {h, h+d, 2*h}
        q, Q = h-d, 2*h+d
        b, c = pow(-d, -1, q), pow(h, -1, Q)
        indexed, ordinary = F(n*b+1, n*q), F(c, Q)
        check(n-q < d <= n and (b*d+1) % q == 0 and Q-2*pow(c, -1, Q) == d)
    labels = frozenset(v for v in labels if v <= H)
    check(labels and all(v > n for v in labels), n, kind, d, h)
    if n <= 55:
        direct(n, labels | {d}, indexed, ordinary)
    return labels, indexed, ordinary


def direct(n, full, indexed, ordinary):
    H = 9*n//4
    threshold = F(1, n)
    strict = {v for v in range(1, H+1) if dist_to_int(v*indexed) < threshold}
    weak = {v for v in range(1, H+1) if dist_to_int(v*ordinary) <= threshold}
    check(strict == weak == full, n, full, strict, weak)


def swaps(n, x, y, v, w, skip=True):
    if not x or gcd(x, v*(v+y)) != 1:
        return None
    if y % 4 == 0:
        if not (v-x) % 4 and 2*(v+x+w) < 3*n:
            return 'left', ('L', x, v), ('P', x, v+y+x)
        if not (v+x) % 4 and v > n+x+w:
            if skip and 4*(v+y+x) <= 9*n and (v+y+x) % 8 == 4:
                return None
            return 'right', ('L', x, v-x), ('P', x, v+y)
    elif not (v-x) % 4 and 2*(v+x-w) > 3*n and v < n+x-w and 2*v+x != 3*n:
        first = ('L', x, v) if 2*v+x < 3*n else ('P', x, v+x)
        return 'middle' + first[0], first, ('P', x, v+y)
    return None


def packing(n, y, x, w, counts):
    # w is the guard in labels. The exact guard 4*epsilon*n has
    # unchanged strict comparisons after flooring when n<125000,
    # y=n/2. Wider guards test y on both sides for smaller sizes.
    R = x % 4 if x else 1
    seen, orders, out = set(), set(), []
    refs = gains = 0
    for v in range(n+1, 3*n//2+1):
        if not v % 2 or v <= n+w or 2*(v+w) >= 3*n or abs(4*v-5*n) <= 4*w:
            continue
        ref = gcd(v, y) == 1
        refs += int(ref)
        swap = swaps(n, x, y, v, w)
        if swap:
            name, first, second = swap
            rows = (first, second)
            gains += 1
        elif ref:
            name = 'refL' if not (v+R) % 4 and 4*v < 5*n else 'refP'
            rows = (('L', y, v),) if name == 'refL' else (('P', y, v+y),)
        else:
            continue
        counts[name] += 1
        odds = set()
        for kind, d, h in rows:
            labels, indexed, ordinary = row(n, kind, d, h)
            check(not seen & labels and ordinary not in orders, n, x, y, v, kind, d, h, seen & labels)
            check(all(u > 2*n or u % 4 for u in labels), n, x, y, v, labels)
            odds.update(u for u in labels if u <= 2*n and u % 2)
            seen.update(labels)
            orders.add(ordinary)
            out.append((labels | {d}, indexed, ordinary))
        check(odds == {v, v+y}, n, x, y, v, odds)
    check(len(out) >= refs + gains)
    return out


def geometry():
    name, first, second = swaps(16, 5, 8, 23, 0, False)
    collision = row(16, *first)[0] & row(16, *second)[0]
    check(name == 'right' and collision == {36} and swaps(16, 5, 8, 23, 0) is None)
    print('Without the mod 8 exception: n=16 x=5 y=8 v=23 common label', min(collision))
    packs = trials = tested = 0
    counts = Counter()
    for n in range(6, 201):
        row.cache_clear()
        for y in range(2, n, 2):
            if 20 * abs(2*y-n) > n:
                continue
            w = 2 * abs(2*y-n)
            for x in [0] + [j for j in range(1, n//2+1, 2) if 4*j > n]:
                out = packing(n, y, x, w, counts)
                packs += 1
                trials += len(out)
        if n <= 55:
            tested += row.cache_info().misses
    check(set(counts) == {'refL', 'refP', 'left', 'right', 'middleL', 'middleP'})
    print('Packings, rows, distinct rows directly checked in both conventions', packs, trials, tested)
    print('Positions by type', sorted(counts.items()))


def example():
    n, x, y = 512, 131, 256
    S = {d for d in range(1, n+1) if (d & -d).bit_length() % 2 and (2*d <= n or not d % 2)}
    A = {d for d in S if 2*d <= n}
    V = (set(range(1, n+1)) - S) | {2*d for d in S-A}
    V.update([d for d in range(n+1, 9*n//4+1) if d not in V][:len(A)-1])
    check(x in A and y in A and len(V) == n-1 and all(d in V or 2*d in V for d in range(1,n+1)))
    out = packing(n, y, x, 0, Counter())
    check(len(out) > len(A), n, x, y, len(out), len(A))
    good = [(a, b) for labels, a, b in out if labels.isdisjoint(V)]
    check(len(good) >= len(out)-len(A)+1)
    a, b = good[0]
    margin = min(dist_to_int(b*d) for d in V)
    check(margin > F(1,n) and min(dist_to_int(a*d) for d in V) >= F(1,n))
    print('Complete doubling example n, x, y, |A|, packing, strict time, minimum distance',
          n, x, y, len(A), len(out), b, margin)


def arithmetic():
    trials = 0
    for x in range(1, 106, 2):
        ps = [p for p in range(3, x+1, 2) if not x % p and
              all(p % i for i in range(3, isqrt(p)+1, 2))]
        rho = prod(F(p-2, p) for p in ps)
        for y in [8, 10, 12, 14, 30]:
            exact = prod(F(p-1-int(y % p != 0), p) for p in ps)
            for a in [1, 3, 5, 7]:
                count = sum(gcd(x, v*(v+y)) == 1 for v in range(a, 8*x, 8))
                check(F(count, x) == exact >= rho, x, y, a)
                trials += 1
    print('Joint CRT checks', trials)
    roots = 0
    for n in range(3, 501):
        evens = bonus = 0
        for w in range(1, n//2+1, 2):
            m = (n//(2*w)).bit_length()-1
            evens += (m+1)//2
            bonus += int(m > 0 and not m % 2)
            check((m+2)//2 == (m+1)//2 + int(not m % 2))
            check((m == 0) == (4*w > n))
            roots += 1
        check(abs(6*evens-n) <= 6*n.bit_length() and abs(24*bonus-n) <= 24*n.bit_length())
    print('Dyadic roots', roots)


def majorant():
    primes = [p for p in range(11, 102, 2) if all(p % i for i in range(3, isqrt(p)+1, 2))]
    tail = F(101, 100)*prod(1+F(2, p*(p-2)) for p in primes)
    check(tail < 1+F(2, 25))
    masks = [(F(1), F(1))]
    for p in (3, 5, 7):
        masks = ([(w*F(p-1, p), l) for w, l in masks] +
                 [(w*F(1, p), l*F(p-2, p)) for w, l in masks])
    check(len(masks) == 8 and sum(w for w, l in masks) == 1)
    kinks = [F(0), F(1, 4), F(25, 72)]
    check(2*kinks[1] == 4*kinks[1]-F(1, 2) and (4+F(8,25))*kinks[2]-F(1,2) == 1)

    def G(z):
        return min(1, max(2*z, 4*z-F(1,2))+F(8,25)*z)

    def excess(u):
        return sum(w*G(F(u, l)) for w, l in masks) - F(1,3) - 2*u

    points = {l*z for w, l in masks for z in kinks}
    top = max((excess(u), u) for u in points)
    check(top == (-F(47,10500), F(5,24)), top)
    check(F(5,24)+F(1,24) == F(1,4) and F(47,84000) > F(1,5000))
    check(F(18,10**6)+F(1,10000) < F(1,5000))
    print('Tail mean < 27/25, vertices, maximum excess, maximizing u', len(points), *top)


if __name__ == '__main__':
    oracle_controls()
    geometry()
    example()
    arithmetic()
    majorant()
