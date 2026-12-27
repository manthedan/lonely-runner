"""Exact open-cell proof for the height 9/4 catalogue. Run from the checkout root."""
from collections import Counter
from fractions import Fraction as F
from functools import cmp_to_key
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle

A, B, S = (1, 0), (0, 1), (1, 1)
C = F(9, 4)
T = (A, B, S)
shapes = {
    'T': T, 'D': (A, B, (2, 0)),
    'Ua': T + ((2, 0),), 'Ub': T + ((0, 2),),
    'Ma': T + ((2, 1),), 'Mb': T + ((1, 2),),
    'Fb': T + ((0, 2), (1, 2)), 'Fs': T + ((1, 2), (2, 2)),
}

def need(ok, *data):
    if not ok:
        raise ValueError(data)

def comb(a, b, i=1, j=1):
    return i*a[0]+j*b[0], i*a[1]+j*b[1]

def det(a, b):
    return a[0]*b[1]-a[1]*b[0]

def dot(z, p):
    return z[0]*p[0]+z[1]*p[1]

def area2(poly):
    return abs(sum(det(p, q) for p, q in zip(poly, poly[1:]+poly[:1])))

class Cut(Exception):
    pass

def split(poly, z, k):
    parts = [], []
    for p, q in zip(poly, poly[1:]+poly[:1]):
        a, b = dot(z, p)-k, dot(z, q)-k
        if a <= 0:
            parts[0].append(p)
        if a >= 0:
            parts[1].append(p)
        if a*b < 0:
            t = F(a, a-b)
            point = comb(p, q, 1-t, t)
            for part in parts:
                part.append(point)
    areas = list(map(area2, parts))
    need(min(areas) > 0 and sum(areas) == area2(poly), poly, z, k)
    return parts

class Cell:
    def __init__(self, poly):
        self.poly = poly
        self.memo = {}

    def lt(self, z, k):
        if (z, k) not in self.memo:
            values = [dot(z, p) for p in self.poly]
            if min(values) < k < max(values):
                raise Cut(z, k)
            self.memo[z, k] = min(values) < k
        return self.memo[z, k]

    def gt(self, z, k):
        return self.lt((-z[0], -z[1]), -k)

    def trial(self, x, y, target):
        if not (self.gt(y, 1) and self.lt(y, 2*C) and self.gt(x, 0)
                and self.gt(comb(y, x, 1, -2), 0)):
            return False
        k = next(i for i in range(1, 5) if self.lt(y, i+1))
        rows = set()
        for i in range(-k, k+1):
            for j in range(-2, 5):
                z = comb(x, y, i, j)
                if self.gt(z, 0) and self.lt(z, C):
                    rows.add(z)
        return rows == target

    def triangle(self, a, b):
        if self.gt(comb(a, b, 2, 1), C) and self.lt(comb(a, b), 2):
            return a, comb(a, b)
        if self.gt(b, F(9, 8)) and self.lt(comb(a, b, 1, 2), 3):
            return b, comb(a, b, 1, 2)
        if self.gt(comb(a, b, 1, 2), C) and self.lt(comb(a, b, 2, 3), 4):
            return comb(a, b), comb(a, b, 2, 3)
        return None

    def rule(self, name, a, b):
        if not (self.gt(a, 0) and self.gt(comb(b, a, 1, -1), 0) and self.lt(b, C)):
            return None
        s, r, t = comb(a, b), comb(a, b, 2, 1), comb(a, b, 1, 2)
        lt, gt = self.lt, self.gt
        if name == 'T':
            return self.triangle(a, b)
        if name == 'D' and gt(a, F(3, 8)) and gt(s, C) and lt(r, 3):
            return a, r
        if name == 'Ua' and lt(s, C) and lt(a, F(3, 4)) and gt(s, 2) and gt(comb(a, b, 3, 1), 3) and lt(r, 3):
            return a, r
        if name == 'Ub' and gt(b, 1) and lt(b, F(9, 8)) and gt(comb(a, b, 2, 3), 4) and lt(r, C):
            return b, t
        if name == 'Mb' and gt(s, F(9, 8)) and gt(t, 2) and lt(t, C):
            return s, comb(a, b, 2, 3)
        if name == 'Ma' and lt(r, C) and not self.triangle(a, b) and not self.triangle(a, s):
            if gt(s, 1) and lt(s, 2) and gt(t, C):
                return a, s
            q, p = comb(a, b, 3, 2), comb(a, b, 4, 3)
            if gt(s, F(9, 8)) and gt(q, 3) and lt(q, 4) and gt(comb(a, b, 3, 1), C):
                return s, q
            if gt(s, F(9, 8)) and gt(p, 4) and lt(p, 2*C):
                return s, p
        if name == 'Fb' and gt(b, 1) and lt(s, F(9, 8)):
            return b, comb(a, b, 1, 3)
        if name == 'Fs' and gt(t, 2) and lt(s, F(9, 8)):
            return s, comb(a, b, 2, 3)
        return None

    def pure(self, rows):
        for z in sorted(rows):
            if comb(z, z) in rows and (self.lt(z, F(3, 8)) or
                    (self.gt(z, F(3, 4)) and self.lt(z, 1)) or
                    (self.lt(z, F(3, 4)) and comb(z, z, 1, 2) in rows)):
                return True
        return False

    def find(self, rows, proper):
        if self.pure(rows):
            return 'ray'
        for a in sorted(rows):
            for b in sorted(rows):
                d = abs(det(a, b))
                if not d or (not proper and d != 1):
                    continue
                for name, shape in shapes.items():
                    target = {comb(a, b, i, j) for i, j in shape}
                    if target <= rows and (not proper or target != rows) and self.rule(name, a, b):
                        return name
        return None

    def catalogue(self):
        result = []
        for name, shape in shapes.items():
            target = set(shape)
            witness = self.rule(name, A, B)
            if witness:
                need(abs(det(*witness)) == 1 and self.trial(*witness, target), name, self.poly, witness)
                sub = self.find(target, True)
                need(not sub, name, sub, self.poly)
                result.append(name)
        return result

    def compare(self, e, f):
        # (j + s*u)/(i*u+j*v) compared to (l + t*u)/(k*u+l*v)
        i, j, s = e
        k, l, t = f
        z, level = (s*k-t*i, s*l-t*j), l*i-j*k
        return int(self.gt(z, level))-int(self.lt(z, level))

    def continuous(self):
        if not (self.lt(A, 1) and self.gt(S, 1)):
            return []
        lower = (0, 1, -1)
        upper = min([(1, 0, 1), (0, 1, 0), (-1, 1, -1)], key=cmp_to_key(self.compare))
        if self.compare(lower, upper) >= 0:
            return []
        candidates = [(i, j) for i in range(5) for j in range(4)
                      if (i or j) and self.lt((i, j), C)]
        points = {lower, upper}
        for i, j in candidates:
            for s in [-1, 1]:
                e = i, j, s
                if self.compare(lower, e) < 0 and self.compare(e, upper) < 0:
                    points.add(e)
        order = sorted(sorted(points), key=cmp_to_key(self.compare))
        result = []
        for left, right in zip(order, order[1:]):
            if self.compare(left, right) == 0:
                continue
            rows = {(i, j) for i, j in candidates if self.compare((i, j, -1), left) <= 0
                    and self.compare(right, (i, j, 1)) <= 0}
            name = self.find(rows, False)
            need(name, self.poly, left, right, rows)
            result.append(name)
        return result

def exhaust(task):
    start = [(0, 0), (0, C), (C, C)]
    stack = [start]
    cells, total = 0, 0
    count, areas = Counter(), Counter()
    while stack:
        poly = stack.pop()
        try:
            names = task(Cell(poly))
        except Cut as cut:
            stack.extend(split(poly, *cut.args))
            continue
        cells += 1
        size = area2(poly)
        total += size
        count.update(names)
        for name in set(names):
            areas[name] += size
    need(total == C*C, total)
    print(task.__name__, 'cells', cells, 'incidences', dict(sorted(count.items())))
    if task == Cell.catalogue:
        need(set(areas) == set(shapes))
        print('twice areas', ' '.join(f'{k}={areas[k]}' for k in sorted(areas)))

def probes(n, height):
    """Membership changes only at these endpoints. Reflect the other half circle."""
    edges = sorted({F(0), F(1, 2)} | {
        F(n*k+e, n*v) for v in range(1, height+1) for k in range(v//2+1)
        for e in (-1, 1) if 0 < 2*(n*k+e) < n*v})
    return edges + [F(a+b, 2) for a, b in zip(edges, edges[1:])]

def hit_list(n, height, time, closed=False):
    p, q = time.numerator, time.denominator
    return tuple(v for v in range(1, height+1) if
                 n*min(p*v % q, -p*v % q) < q+int(closed))

def small_control(n, t, hits):
    need(len(hits) >= 2)
    if len(hits) > 4:
        return 'large'
    lifts = [(v, (2*v*t.numerator+t.denominator)//(2*t.denominator)) for v in hits]
    a = lifts[0]
    b = next((w for w in lifts if det(a, w)), None)
    if not b:
        need(gcd(*a) == 1 and lifts == [(k*a[0], k*a[1]) for k in range(1, len(lifts)+1)])
        return 'pure'+str(len(hits))
    d = det(a, b)
    need(abs(d) == 1, n, t, lifts)
    rows = {(d*det(w, b), d*det(a, w)) for w in lifts}
    if rows == {A, B, (2, 0), (3, 0)}:
        return 'D3'
    for name, shape in shapes.items():
        if rows == set(shape):
            return name
    raise ValueError((n, t, hits, rows))

def controls():
    counts = Counter()
    for n in range(3, 11):
        for H in sorted({2*n, 9*n//4, 3*n}):
            for t in probes(n, H):
                for closed in (False, True):
                    counts[small_control(n, t, hit_list(n, H, t, closed))] += 1
    print('all endpoints and midpoints, reflected', dict(sorted(counts.items())))
    for n, H, t, expected in [
        (16, 36, F(1171, 9856), (8, 17, 25, 34)),
        (16, 36, F(1293, 9856), (8, 15, 23)),
        (100, 190, F(1, 99)-F(199, 400*100*99), (99, 100)),
    ]:
        for closed in (False, True):
            need(hit_list(n, H, t, closed) == expected)
        need(tuple(v for v in range(1, H+1) if n*oracle.dist_to_int(t*v) <= 1) == expected)
        print('actual time', n, H, t, expected)
    n, H = 17, 38
    lists = set(hit_list(n, H, t) for t in probes(n, H))
    for z, exact in [(36, F(13, 5491)), (38, F(1, 510))]:
        holes = (1, 18, 19, z, 37) if z == 36 else (1, 18, 19, 37, z)
        selected = set(range(1, H+1))-set(holes)
        need({L for L in lists if not selected.intersection(L)} == {holes})
        need(oracle.exact_p_N(selected, n) == exact)
        print('only missed strict list', n, holes, 'clear measure', exact)

if __name__ == '__main__':
    controls()
    exhaust(Cell.catalogue)
    exhaust(Cell.continuous)
    print('PASS: geometry catalogue and continuous dominance')
