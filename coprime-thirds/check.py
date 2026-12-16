"""Exact finite tests of the packings in the averaging lemma.

All odd sizes, including composite ones, from 7 through a supplied cutoff.
The proof for arbitrary sizes is in rank.md. Python 3.10+.
"""
import sys
from collections import Counter
from functools import cache
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations
from math import lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def denominator(t, w, c, s):
    return lcm(12*t*w.denominator, 10, 2, 2*max(c, 1)*max(s//2,1))


def check(p, a, b, c):
    d = a+b+c-p
    if d <= 0:
        return "trivial"
    # For long and seven all three coordinates are depths below the cuts.
    # Their sum test depends only on d, and every cut is at least ceil(d/2).
    if d >= 6 and 2*c >= d:
        m = (d+1)//2
        assert m <= c <= b <= a <= p
        # All loads and savings scale linearly, in units of scale/12.
        # Check the actual case admits both these units and low capacities.
        scale = denominator(p-1, 1, c, d-c)
        assert scale % 12 == scale % (p-1) == 0
        return translated(p, p+d-2*m, m, m)
    # In the perm constructions the first two coordinates only use the
    # last s positions below each cut. Translating those intervals in
    # opposite directions preserves i+j, loads, weights and savings.
    s = d-c
    if s > c and (c == 0 or c >= 3 or s > c+1):
        assert s <= b <= a <= p
        return translated(p, p, s, c)
    return packing(p, a, b, c)


@cache
def translated(p, a, b, c):
    return packing(p, a, b, c)


def packing(p, a, b, c):
    count = (a, b, c)
    t = p - 1
    d = a + b + c - p
    s = d - c
    w = 1
    if 2*c < d:
        if c == 0:
            w = t
        elif c >= 3:
            w = F(s, c)
        elif s == c + 1:
            w = F(t, p-2)
        elif c == 1:
            w = s - (1 if s <= p-2 else 2)
        else:
            w = F(s-1, 2)
    scale = denominator(t, w, c, s)
    # When spreading freely, use individual entries greedily up to capacity.
    assert 1 <= w <= t
    scaled, rem = divmod(scale*w.numerator, w.denominator)
    assert not rem
    cap = []
    for n, v in zip(count, (scale, scale, scaled)):
        assert v%t == 0
        cap.append([v]*n + [v//t]*(p-n))
    saving = 0

    def put(i, j, k, amount=scale):
        nonlocal saving
        assert 0 <= amount and isinstance(amount, int)
        assert i+j+k >= p
        assert 0 <= i < p and 0 <= j < p and 0 <= k < p
        cap[0][i] -= amount
        cap[1][j] -= amount
        cap[2][k] -= amount
        saving += amount*((i < a)+(j < b)+(k < c)-1)

    def depth(i, j, k, amount=scale):
        assert 0 <= i < a and 0 <= j < b and 0 <= k < c
        put(a-1-i, b-1-j, c-1-k, amount)

    def regular(m):
        if m == 0:
            return
        n = m//2
        for i in range(m):
            j = (i+n)%m
            k = 3*n-i-j if m%2 else 3*n-i-j-(2 if i < n else 1)
            depth(i, j, k)

    def pair_run(r, start, stop, x, y, amt):
        # One coordinate runs through consecutive low entries. Its first
        # index gives the smallest sum; the other two loads are constant.
        nonlocal saving
        if start == stop:
            return
        h, k = (r+1)%3, (r+2)%3
        assert 0 <= x < count[h] and 0 <= y < count[k]
        i, j = count[h]-1-x, count[k]-1-y
        lo, hi = count[r]+start, count[r]+stop
        assert count[r] <= lo < hi <= p and lo+i+j >= p
        assert isinstance(amt, int) and amt >= 0
        cap[r][lo:hi] = [v-amt for v in cap[r][lo:hi]]
        total = (hi-lo)*amt
        cap[h][i] -= total
        cap[k][j] -= total
        saving += total

    def run():
        if c*2 >= d:
            if d == 6 or d >= 8:
                regular((d+1)//2)
                return "long"
            if d == 7:
                for triple in [(0,1,3)]*3+[(0,2,2)]*2+[(1,1,2),(0,1,2)]:
                    for triple2 in permutations(triple):
                        depth(*triple2, scale//12)
                return "seven"
            if d in (1, 3, 5):
                n = (d-1)//2
                regular(n)
                left = t
                for r in range(3):
                    take = min(left, max(0, p-count[r]-1))
                    pair_run(r, 1, 1+take, n, n, scale//t)
                    left -= take
                assert not left
                return "odd-small"
            if d == 2 and c >= 2:
                for r in range(3):
                    stop = p-count[r]
                    if stop:
                        pair_run(r, 0, 1, 0, 0, 2*(scale//(2*t)))
                        for h in (0,1):
                            pair_run(r, 1, stop, h, 1-h, scale//(2*t))
                return "two"
            if d == 2 and c == 1:
                for ell in range(p-a):
                    pair_run(0, ell, ell+1, ell, 0, scale//t)
                for ell in range(p-b):
                    pair_run(1, ell, ell+1, 0, ell, scale//t)
                for ell in range(p-c):
                    x, y = (0,0) if not ell else ((0,1) if ell == 1 and b > 1 else (1,0))
                    pair_run(2, ell, ell+1, x, y, scale//t)
                return "two-short"
            assert d == 4
            depth(0, 0, 0, (t-4)*(scale//t))
            for ds in permutations((0,0,1)):
                depth(*ds, scale//t)
            sizes = [p-a, p-b-1, p-c-1]
            assert min(sizes) >= 0
            replace = [max(0, sum(sizes)-n-(p-3)) for n in sizes]
            for r in range(3):
                # Each neighboring depth increases for its first
                # replace[h] eligible entries, starting at offset two.
                stop = sizes[r]
                first = min(2, stop)
                h, k = (r+1)%3, (r+2)%3
                u, v = min(stop, first+replace[h]), min(stop, first+replace[k])
                pair_run(r, 0, first, 1, 1, scale//t)
                pair_run(r, first, min(u, v), 2, 2, scale//t)
                pair_run(r, min(u, v), max(u, v), 1+(u>v), 1+(v>u), scale//t)
                pair_run(r, max(u, v), stop, 1, 1, scale//t)
                replace[h] -= u-first
                replace[k] -= v-first
            assert sum(replace) == 0
            return "four"

        def perm(blocks):
            assert sum(blocks) == s
            start = 0
            for m in blocks:
                if m:
                    for i in range(m):
                        yield a-s+start+i, b-1-start-(i-1)%m, m if i == 0 else 0
                start += m

        # All fills in a case use the same interval; exhausted entries
        # stay exhausted. Avoid rescanning them for every pair.
        cursor = 0

        def fill(i, j, begin, end, left):
            nonlocal cursor
            for k in range(max(cursor, begin), end):
                cursor = k
                take = min(cap[2][k], left)
                put(i, j, k, take)
                left -= take
                if not left:
                    return
            assert not left

        if c == 0:
            if s < p:
                for r, (i,j,_) in enumerate(perm([1]*s), 1):
                    put(i, j, r)
            else:
                for (i, j, m), k in zip(perm([2]+[1]*(s-2)), [2,0,1]+list(range(3,p)), strict=True):
                    put(i, j, k)
            return "zero"
        if c >= 3:
            pairs = s//2
            amt, rem = divmod(scaled, pairs)
            assert not rem
            # Zero and two on swapped pairs. Fill the unit-sum pairs afterwards.
            for i, j, m in perm([2]*pairs+[1]*(s%2)):
                if m != 1:
                    put(i, j, m, amt)
            for r, (i,j,m) in enumerate(perm([1]*s)):
                left = scale-(amt if r < 2*pairs else 0)
                if left:
                    fill(i, j, 1, c, left)
            return "medium"
        if s > c+1:
            if c == 1:
                blocks = [s] if s <= p-2 else [s//2,(s+1)//2]
                for i, j, m in perm(blocks):
                    if m:
                        fill(i, j, max(blocks), p, scale)
                    else:
                        put(i, j, 0)
                return "one-many"
            assert c == 2
            for n in ((s-1)//2,s//2):
                for i, j, m in perm([n+1]+[1]*(s-n-1)):
                    if m > 1:
                        fill(i, j, 1+s//2, p, scale//2)
                    else:
                        put(i, j, m, scale//2)
            return "two-many"
        for i, j, m in perm([2]+[1]*(s-2)):
            if m == 2:
                fill(i, j, 2, p, scale)
            else:
                put(i, j, m)
        if a >= s+3:
            for k in range(c):
                left = scale//(p-2)
                for j in range(b+1-k, p):
                    take = min(left, cap[1][j])
                    put(a-s-1, j, k, take)
                    left -= take
                assert left == 0
            return "short"
        assert (p,a,b,c) == (7,5,5,2)
        for k in range(2):
            put(1,6-k,k,scale//10)
            put(6-k,1,k,scale//10)
        return "special"

    case = run()
    assert min(min(row) for row in cap) >= 0
    assert saving >= (a+b-p)*scale + scaled*c
    return case


def main(n):
    if n < 7:
        raise SystemExit("Cutoff must be at least 7")
    cases = Counter()
    for p in range(7, n+1, 2):
        for c, b, a in combinations_with_replacement(range(p+1), 3):
            try:
                cases[check(p,a,b,c)] += 1
            except Exception:
                print("Failure", p, a, b, c)
                raise
    print(f"All {sum(cases.values()):,} cases through size {n} passed.")
    print(dict(sorted(cases.items())))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 35)
