"""Audit of frozen third. Only data are the pinned sparse weights and native oracle.
Generate all rows independently, and find new integral singleton matchings.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
import oracle as O

HERE = Path(__file__).resolve().parent
PIN = '443d2b6700a193dbd1c4bdfc4bf13b5ef20ec1cf9a4b32634c795476e39138ba'
R = range(6)
heights = (F(9, 4), F(7, 3), F(12, 5))
keys = ('012', '045', '013', '035', '123', '345', '134', '235')
# Pairs of reflected cases in the above order. Zero is omitted from sums by Counter.
naive = ((0, 0, F(1, 72), F(1, 72)),
         (0, F(1, 81), F(7, 324), F(1, 81)),
         (0, 0, F(1, 180), F(1, 45)))


def require(ok, *data):
    if not ok:
        raise ValueError(data)


def inputs():
    manifest = HERE.joinpath('reviewed.sha256').read_bytes()
    require(sha256(manifest).hexdigest() == PIN)
    hashes = {name: h for h, name in (line.split() for line in manifest.decode().splitlines())}
    data = HERE.joinpath('frozen-certificate.json').read_bytes()
    require(sha256(data).hexdigest() == hashes['certificate.json'])
    print('Reviewed manifest', PIN, 'certificate', hashes['certificate.json'])
    cert = json.loads(data)
    require(len(cert) == len(keys) * len(heights))
    return cert


def controls():
    require(O.verify_239_240_exact() and O.verify_g2_barrier_exact() and O.verify_f_kill_mass())
    for v, n in O.CANONICAL_SETS.values():
        require(0 <= O.exact_p_N(v, n) <= 1)
    require(O.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for n in (12, 22):
        for g in (1, 2):
            require(O.exact_p_N([g * k for k in range(1, n + 1)], n) == 0)
    require(O.exact_p_N([1, 4, 5, 6, 7, 16, 25, 29, *range(34, 48)], 22)
            == F(50254498428867869, 4363733940950584200))
    for m, p in enumerate((F(1, 9), F(2, 55), F(257, 6120), F(304879, 10383120)), 1):
        require(O.exact_p_N([*range(1, m), *range(4*m+1, 6*m+1)], 3*m) == p)
    v = [*range(1, 70), 71, 72, 73, 140]
    require(O.exact_p_N(v, 74) == 0 and O.exact_L(v)[0] == F(1, 74))
    print('PASS native controls, grids, 1347, n=22, 3m, n=74 equality')
    triples = {''.join(map(str, s)) for s in combinations(R, 3)}
    one = {s for s in triples if len(set(s) & set('15')) == 1}
    previous = set('014 023 025 034 124 245'.split())
    require(len(one) == 12 and one - previous == set(keys))
    require(triples - set(keys) - previous == set('024 234 015 125 145 135'.split()))
    print('PASS 12 one-unit triples, 4 native and 8 under review')


def coupling():
    for sign in (1, -1):
        for p in (5, 7, 11, 13, 17, 19):
            marginals = [Counter() for _ in range(3)]
            chi = F(0)
            for a, b in product(range(p), repeat=2):
                forms = (a, b, (b+sign*a) % p)
                prob = 0 if a == b == 0 else (
                    F(1, p*(p-1)) if 0 in forms else F(p-3, p*(p-1)*(p-2)))
                for marginal, t in zip(marginals, forms):
                    marginal[t] += prob
                chi += F(1, p*p) * (p*p*prob-1)**2
            require(all(tot[t] == F(1, p) for tot in marginals for t in range(p)))
            require(chi == F(1, (p-1)*(p-2)) < F(4, p*p))
        for r, b in product(R, repeat=2):
            if gcd(r, b, 6) == 1:
                sums = Counter((v+sign*u) % 72 for u in range(r, 72, 6)
                               for v in range(b, 72, 6))
                require(sums == Counter({j: 12 for j in range((b+sign*r) % 6, 72, 6)}))
    # Counterexample to retaining dx=dy/m while using a full conditional mod-6 average.
    full = [u for u in range(72) if u % 6 == 4]
    image = [(2*r) % 72 for r in range(2, 72, 6)]
    h4 = F(sum(u % 12 == 4 for u in full), len(full))
    ray = F(sum(u % 12 == 4 for u in image), len(image))
    require(ray == 1 and h4 == F(1, 2))
    print('PASS +/- primitive couplings, counterexample ray', ray, 'H4', h4)


def setup(key, C):
    S = set(map(int, key))
    A = 1+C*F(1, 3)
    c = C-A
    d = min(C*F(1, 3), 3-C)
    special = C == F(12, 5) and key in ('013', '035', '123', '345')
    N = 8 if C == heights[0] else 12 if C == heights[1] else 10 if not special else 15 if 0 in S else 30
    free = S.intersection({1, 3, 5})

    def live(x, r):
        if x >= C*F(1, 3):
            return True
        for b in R:
            if gcd(b, r, 6) > 1 or b in S:
                continue
            if (b+(r if x < c else -r)) % 6 not in S:
                return False
            if c < x < d and 2*r % 6 not in S:
                return False
        return True

    def reserve(x, r):
        if x < F(1, 2):
            return True
        if not special:
            return False
        if 0 in S:
            return x < F(2, 3)
        return F(3, 5) < x < F(2, 3) and r in (2, 4)

    return S, A, c, d, N, free, live, reserve


def legal(C, A, x, w, kind):
    base = (x, 1-x, w-1, A-w)
    if kind == 'M':
        return base + (A-x-w, 2*w-C, 3-x-2*w)
    if kind == 'X':
        return base + (A-x-w, x+2*w-C, 4-2*x-3*w)
    if kind == 'Q':
        return base + (w-x-1, w+x-C, 2*w-x-C, 2*w-C)
    if kind == 'D':
        return base + (w+x-C, 3-2*x-w)
    raise ValueError(kind)


def inner(C, A, k):
    if k == 'M':
        return F(1, 4), F(5, 4)
    if k == 'X':
        return F(1, 8), F(7, 6)
    if k == 'Q':
        x = F(2, 3)
        return x, (max(1+x, C-x)+A)*F(1, 2)
    x = (C-A+min(C*F(1, 3), 3-C))*F(1, 2)
    return x, (C-x+min(A, 3-2*x))*F(1, 2)


@lru_cache(None)
def lattice(C, x, y, k):
    # Sample strict cells by exact rational witnesses. The continuous proof is in report.md.
    if k in ('P', 'Q'):
        r, s = F(1)/y, F(0)
    else:
        lo, hi = (1-x)/F(y), (1-x)/F(y-x)
        if k == 'D':
            lo, hi = max(lo, F(1, 3)), min(hi, F(1, 2))
        else:
            lo = max(lo, (1+x)/F(y+2*x), F(1, 2))
            hi = min(hi, F(1)/y)
        if k == 'X':
            lo, hi = max(lo, F(3, 4)), min(hi, (1-x*F(1, 2))/F(y))
        require(lo < hi, C, x, y, k)
        r = (lo+hi)*F(1, 2)
        s = (1-y*r)/F(x)
    require(y*r+x*s == 1)
    # Invert the basis to bound all possible row coefficients.
    amax, bmax = int(abs(s)*C+y), int(abs(r)*C+x)
    seen = set()
    for a in range(-amax, amax+1):
        for b in range(-bmax, bmax+1):
            if a == b == 0:
                continue
            X, Y = a*x+b*y, a*r-b*s
            if 0 <= X <= C and abs(Y) <= 1:
                require(0 < X < C and abs(Y) < 1)
                seen.add((a, b))
    if k == 'P':
        expected = {(0, j) for j in range(1, 1+int(C/F(y)))}
    else:
        third = (-1, 1) if k == 'Q' else (2, 0) if k == 'D' else (1, 1)
        expected = {(1, 0), (0, 1), third}
    require(seen == expected, k, C, x, y, seen)


def geometry(C):
    _, A, c, d, _, _, _, _ = setup('012', C)
    require(F(1, 2) <= c <= d <= C*F(1, 3) < 1)
    require(c+C*F(1, 2) <= A and c+C <= 3)  # M projects onto (0,c)
    require(2+c > C and 1+C*F(1, 3) == A)  # Q projects onto (c,C/3)
    require(d+C <= 3 and C-d > 1 and 2*d < A)  # D2 projects onto (c,d)
    require(C < F(5, 2) and 3*C <= 4*A)
    for k in ('M', 'X', 'Q', 'D'):
        if k == 'D' and c == d:
            continue
        x, w = inner(C, A, k)
        require(min(legal(C, A, x, w, k)) > 0)
        lattice(C, x, w, k)
    pts = [F(1, 2), C*F(1, 4), C*F(1, 3), F(1)]
    for a, b in zip(pts, pts[1:]):
        lattice(C, F(1, 3), (a+b)*F(1, 2), 'P')
    beta = F(5, 12)
    require((beta*F(1000, 486))**40*F(1, 2)
            + F(2)/F(2-A)*(beta*F(1000, 546))**40 < beta*F(1, 180))


def leakage(C):
    # Cost per killed class, in units of omitted middle mass. Check slopes on every piece.
    _, A, c, d, _, _, _, _ = setup('012', C)
    split = (C-1)*F(1, 2)
    end = C*F(1, 3)
    require(0 < c < split < end)
    pieces = [('M', F(0), c, lambda x: (3-x)*F(1, 2)),
              ('Q', c, split, lambda x: (A+C-x)*F(1, 2)),
              ('Q', split, end, lambda x: (A+1+x)*F(1, 2))]
    if c < d:
        pieces.append(('D', c, d, lambda x: C-x))
    cost = 0
    for k, lo, hi, w in pieces:
        for x in (lo, hi):
            require(min(legal(C, A, x, w(x), k)) >= 0)
        slope = (w(hi)-w(lo))/F(hi-lo)
        if k == 'D':
            require(slope == -1 and 1 <= 2*lo < 2*hi <= A)
            cost += 2  # partner and doubled subcylinder
        else:
            companion = slope + (1 if k == 'M' else -1)
            require(min(abs(slope), abs(companion)) >= F(1, 2))
            cost += 4
    require(cost <= 14)
    return 6*cost


def account(key, C, repaired):
    S, A, c, d, _, free, live, reserve = setup(key, C)
    switch = repaired and key in ('123', '345') and C == F(12, 5)
    cuts = {F(1), A, F(2), C}
    for m in (2, 3, 4):
        for e in (F(1, 2), F(1), c, d, C*F(1, 3), F(2, 3)):
            if 1 < m*e < C:
                cuts.add(m*e)
    loss = Counter()
    if switch:
        b = 2 if key == '123' else 4
        require(b in S-free and (b+3) % 6 not in S and gcd(3, b, 6) == 1)
        for x in (F(1, 2), F(3, 5)):
            w = (3-x)*F(1, 2)
            require(min(legal(C, A, x, w, 'M')) >= 0)
            cuts.add(w)
        loss['box'] = (F(3, 5)-F(1, 2))*F(1, 12)
    for lo, hi in zip(sorted(cuts), sorted(cuts)[1:]):
        y = (lo+hi)*F(1, 2)
        for u in range(72):
            if y < A and u % 6 not in S:
                continue
            use = []
            if y < A and u % 6 in free:
                use.append('F')
            if A < y < 2 and u % 6 in (1, 5):
                use.append('U')
            if switch and F(6, 5) < y < F(5, 4) and u % 6 == b:
                use.append('M')
            for m in (2, 3, 4):
                if u % m:
                    continue
                x = y*F(1, m)
                r = (u//m) % 6
                if switch and F(1, 2) < x < F(3, 5) and r == 3:
                    continue
                if F(1, 2) < x < 1 and live(x, r) and not reserve(x, r):
                    use.append(f'{m}.{r}')
            if len(use) > 1:
                loss[tuple(use)] += (hi-lo)*F(len(use)-1, 72)
    if switch:
        require(loss == {'box': F(1, 120)}, loss)
    return sum(loss.values())


def get_rows(key, C):
    S, A, c, d, N, free, live, reserve = setup(key, C)
    T = int(2*N*A)
    D = set()
    H = {(j, r) for r in free for j in range(2*N, T)}
    rows = []
    # Decompose each bin at every potential selector change, including nonintegral cuts.
    for i in range(N):
        lo, hi = F(i, N), F(i+1, N)
        pts = sorted({lo, hi} | {e for e in (F(1, 2), F(2, 3), c, d, C*F(1, 3)) if lo < e < hi})
        pieces = set()
        for a, b in zip(pts, pts[1:]):
            x = (a+b)*F(1, 2)
            pieces.add(tuple(r for r in R if live(x, r) and reserve(x, r)))
        require(len(pieces) == 1, key, C, i, pieces)
        rs = pieces.pop()
        if not rs:
            continue
        D.update((i, r) for r in rs)
        require(hi <= c or lo >= c)
        sign = 1 if hi <= c else -1
        for w in range(2*N, T):
            w0, w1 = w+int(sign == 1), w+int(sign == -1)
            endpoints = ((lo, F(w0, 2*N)), (hi, F(w1, 2*N)))
            kinds = ['M', 'X'] if sign == 1 else ['Q']
            allowed = [k for k in kinds if all(min(legal(C, A, x, y, k)) >= 0 for x, y in endpoints)]
            if not allowed:
                continue
            k = allowed[0]
            ix, iy = inner(C, A, k)
            x = (2*ix+lo+hi)*F(1, 4)
            y = (2*iy+F(w0+w1, 2*N))*F(1, 4)
            require(min(legal(C, A, x, y, k)) > 0)
            lattice(C, x, y, k)
            z0, z1 = w0+sign*(2*i), w1+sign*(2*i+2)
            z = min(z0, z1)
            require(abs(z1-z0) == 1 and 2*N <= z < T)
            for r in rs:
                for b in R:
                    if gcd(r, b, 6) != 1:
                        continue
                    terms = [(w, b), (z, (b+sign*r) % 6)]
                    hs = tuple(h for h in terms if h[1] in S)
                    require(hs)
                    if all(h in H for h in hs):
                        rows.append(((i, r), hs, k, w, b))
    return N, D, H, rows


def matching(D, rows):
    graph = defaultdict(dict)
    for idx, (v, hs, _, _, _) in enumerate(rows):
        if len(hs) == 1:
            graph[v][hs[0]] = idx
    matched = {}

    def find(v, visited):
        for h in sorted(graph[v]):
            if h in visited:
                continue
            visited.add(h)
            if h not in matched or find(matched[h], visited):
                matched[h] = v
                return True
        return False

    for v in sorted(D):
        for _ in range(2):
            find(v, set())
    require(max(Counter(matched.values()).values()) <= 2)
    return [(graph[v][h], 1) for h, v in sorted(matched.items())]


def dual(D, H, rows, scale, weights):
    require(type(scale) is int and scale in (1, 2))
    j = {v: i for i, v in enumerate(sorted(D))}
    l = {h: i+len(j) for i, h in enumerate(sorted(H))}
    goal = [-2*scale]*len(j)+[scale]*len(l)
    A, b, y, seen = [], [], [], set()
    for idx, w in weights:
        require(type(idx) is int and 0 <= idx < len(rows) and idx not in seen)
        require(type(w) is int and w > 0)
        seen.add(idx)
        v, hs, _, _, _ = rows[idx]
        row = [0]*len(goal)
        row[j[v]] -= 1
        for h in hs:
            row[l[h]] += 1
        A.append(row)
        b.append(0)
        y.append(w)
    for k, target in enumerate(goal):
        short = sum(vec[k]*w for vec, w in zip(A, y))-target
        if short > 0:
            row = [0]*len(goal)
            row[k] = -1
            A.append(row)
            b.append(-1)
            y.append(short)
    return -F(O.verify_lp_dual_exact(A, b, goal, y), scale)


def audit():
    cert = inputs()
    controls()
    coupling()
    counts = Counter()
    min_gap = F(1)
    max_edges = 0
    print('C S N rows frozen_nz scale match_nz upper draft_loss raw_loss fixed_loss fixed_threshold')
    for i, C in enumerate(heights):
        geometry(C)
        require(leakage(C) <= 84)
        for k, key in enumerate(keys):
            N, D, H, rows = get_rows(key, C)
            scale, weights = cert[key+'_'+str(C).replace('/', '_')]
            old = dual(D, H, rows, scale, weights)
            new = matching(D, rows)
            ub = dual(D, H, rows, 1, new)
            require(ub == 2*len(D)-len(new) == old)
            require(all(len(rows[t][1]) == w == 1 for t, w in new))
            max_edges = max(max_edges, len(new))
            require(ub == (4 if C == heights[2] and key in ('013', '035', '123', '345') else 0))
            orig = naive[i][k//2]
            raw, fixed = [account(key, C, flag) for flag in (False, True)]
            exception = key in ('123', '345') and i > 0
            require(raw == (F(1, 36) if exception else orig))
            require(fixed == (F(1, 120) if exception and i == 2 else raw))
            U = F(5, 36)*(1-C*F(1, 3))
            threshold = 12*N*(U-fixed)
            require(threshold > ub)
            min_gap = min(min_gap, (threshold-ub)*F(1, 12*N))
            print(C, key, N, len(rows), len(weights), scale, len(new), ub, orig, raw, fixed, threshold)
            counts.update(rows=len(rows), frozen=len(weights), matched=len(new), costs_changed=int(orig != raw))
    print('PASS all 24 cases. Totals', dict(counts))
    print('Strict lattice witnesses', lattice.cache_info().currsize, 'minimum normalized contradiction gap', min_gap)
    # A bound for leakage via the fresh matchings, independent of hidden-holes compactness.
    cost = 84+3+1+max_edges
    require(min_gap == F(1, 324) and cost == 182)
    delta = min_gap*F(1, cost)
    require(delta == F(1, 58968))
    print('Leakage bound', cost, 'times outside mass, hence outside mass at least', delta)


if __name__ == '__main__':
    audit()
