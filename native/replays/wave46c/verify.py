from fractions import Fraction as Q
from itertools import combinations
from math import comb, gcd


def check(ok):
    if not ok:
        raise ArithmeticError("certificate failure")


def hit(v, t, d):
    return min(v*t % 1, -v*t % 1) < d


def endpoints(M, k, d):
    speeds = range(1, M+1)
    labels = [(v, (m+d)/v) for v in speeds for m in range(v)]
    masks = [(v, {w for w in speeds if hit(w, t, d)}) for v, t in labels]
    predicted = sum(comb(M-1-len(b), k-1) for v, b in masks)
    total = 0
    for V in combinations(speeds, k):
        count = sum(v in V and b.isdisjoint(V) for v, b in masks)
        peaks = (Q(i, v+w) for v in V for w in V for i in range(v+w))
        check(bool(count) == any(all(not hit(v, t, d) for v in V) for t in peaks))
        total += count
    check(total == predicted)


for M in range(3, 9):
    for k in range(2, M):
        for d in (Q(1, 5), Q(2, 7), Q(1, 3)):
            endpoints(M, k, d)
print("63 endpoint and peak comparisons passed")

sets = []
for n in range(12, 22):
    for a in range(1, (n+1)//2):
        if gcd(a, n) != 1:
            continue
        t = Q(pow(a, -1, n), n)
        b = {v for v in range(1, 502) if hit(v, t, Q(1, 11))}
        check(b == {v for v in range(1, 502) if v % n in (0, a, n-a)})
        for m, other in sets:
            if m == n:
                check(len(b & other) == 501//n)
            else:
                check(len(b & other) <= 9*(1+501*gcd(n, m)//(n*m)))
        sets.append((n, b))
print(len(sets), "three-class witnesses and pair intersections passed")

for i in range(32, 129):
    h = Q(i, 32)
    for j in range(1, i+1):
        r = Q(j, 32)
        mean = sum((i+x)//32 for x in range(-j, j))*Q(1, 2*j)
        check((1+2*mean)/h >= Q(3, 2))
print("lattice slice bounds passed")
