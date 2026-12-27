"""Independent integer/Fraction reconstruction. Run from a pinned repository root.
The default replay checks the repaired tree. Optional --compare-original DIR
checks the superseded submission against its original manifest as well.
"""
import gzip
import json
import sys
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIGEST = "9be0860b5221dc1d291073d942853ba104fa0bbdbd604ab25f3c993d8d657faa"
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
import oracle

S = 10**9
D = 12
N = 126
B = range(18)
COLS = range(N)
COST = [1 if j % 7 in (0, 6) else 2 for j in COLS]
LO = [5 if j // 7 in (14, 15) and j % 7 in (1, 5) else 0 for j in COLS]
HI = [0 if j // 7 in range(8, 14) and j % 7 == 3 else D for j in COLS]
LIMIT = 96 * D * S


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def col(i, c):
    need(i in B and c in range(7), ('bad column', i, c))
    return 7 * i + c


def tag(t):
    return t % 6 if t % 6 else t % 12


def pack(terms, rhs=2, key=-1):
    need(all(a > 0 and type(a) is int for a in terms.values()), terms)
    return key, tuple(sorted(terms.items())), rhs


def region(points):
    # Pull back each half-plane to the segment/rectangle. Check all vertices.
    def bounds(a, b):
        z = [a * x + b * y for x, y in points]
        return min(z), max(z)
    x, y, h = bounds(1, 0), bounds(0, 1), bounds(1, 1)
    q = bounds(1, 2)
    if min(x[0], y[0]) < 0:
        return None
    if h[0] >= 8 and h[1] <= 16 and min(bounds(2, 1)[0], q[0]) >= 18:
        return 'T'
    if x[1] <= 8 and y[0] >= 8 and h[1] <= 18 and q[0] >= 18 and q[1] <= 24:
        return 'M' if y[0] >= 9 else 'M+'
    return None


def old_x(points):
    return all(0 <= x <= 8 and y >= 8 and x + y <= 18 and x + 2*y >= 18
               and 2*x + 3*y <= 32 for x, y in points)


def lifted_labels():
    # Use actual mod-24 fibers for x,y. This also sees both halves of Z.
    cells = Counter(tag(t) for t in range(24))
    patterns = []
    ratios = Counter()
    for r, s in product(range(6), repeat=2):
        if gcd(r, s, 6) != 1:
            continue
        zeros = [z for z, h in enumerate((r, s, r+s)) if h % 6 == 0]
        need(len(zeros) <= 1, (r, s))
        for ell in ([0, 6] if zeros else [None]):
            lifts = [(a, b, a+b, 2*b) for a in range(r, 24, 6) for b in range(s, 24, 6)
                     if not zeros or (a, b, a+b)[zeros[0]] % 12 == ell]
            classes = []
            for t in range(4):
                hist = Counter(z[t] % 24 for z in lifts)
                cs = {tag(v) for v in hist}
                need(len(cs) == 1, (r, s, ell, t, cs))
                c = cs.pop()
                factor = Fraction(max(hist.values()) * cells[c], len(lifts))
                need(factor == (1 if t < 3 or s == 3 else 2), (r, s, ell, t, factor))
                if t == 3:
                    ratios[int(factor)] += 1
                classes.append(c)
            patterns.append(classes)
    print("lift patterns", len(patterns), "2y domination factors", sorted(ratios.items()))
    return patterns


def lines():
    labels = lifted_labels()
    deltas = [(a, b) for a, b in product(range(-2, 3), repeat=2) if a+b > 0
              and sorted([abs(a), abs(b), abs(a+b)]) == [1, 1, 2]]
    rows, types, replaced = set(), Counter(), []
    for i, j in product(range(19), repeat=2):
        for a, b in deltas:
            points = [(i, j), (i+a, j+b)]
            name = region(points)
            if old_x(points) and name not in ('T', 'M'):
                need(name == 'M+' and all(18 <= x+2*y <= 21 for x, y in points), points)
                replaced.append(points)
            if not name:
                continue
            types[name] += 1
            projections = [(i, a, 1), (j, b, 1), (i+j, a+b, 1)]
            if name == 'M+':
                projections.append((2*j, 2*b, 2))
            for classes in labels:
                terms = Counter()
                for c, (t, d, factor) in zip(classes, projections):
                    weight = Fraction(2*factor, abs(d))
                    need(weight.denominator == 1, (points, weight))
                    lo, hi = sorted([t, t+d])
                    for m in range(lo, min(hi, 18)):
                        terms[col(m, c)] += weight.numerator
                rows.add(pack(terms))
    print("segments", sorted(types.items()), "distinct rows", len(rows), "X-only replaced", replaced)
    need(len(replaced) == 4 and types == {'T':56, 'M':18, 'M+':11}, types)
    return rows


def radial_piece(i, r, m):
    # Count all possible m*x on a period lcm(12,6m), with x == r (mod 6).
    # Pay the whole enclosing cell at the smallest available resolution.
    out = Counter()
    residues = {m*a % 12 for a in (r, r+6)}
    cells = {tag(t) for t in residues}
    for k in range(i*m, min((i+1)*m, 18)):
        for c in cells:
            out[col(k, c)] += sum(tag(z) == c for z in range(12))
    return out


def radial(corrected):
    rows = set()
    for i in range(8):
        for r in range(6):
            pair = radial_piece(i, r, 1) + radial_piece(i, r, 2)
            pure = pair.copy()
            if 3 <= i <= 5:
                last = 17 // i if corrected else 3
                for m in range(3, last+1):
                    pure.update(radial_piece(i, r, m))
            rows.add(pack(pure))
            if i in (4, 5):
                if r % 3:
                    need(gcd(r, 3, 6) == 1 and 8 <= 17-i < 14, ('D2', i, r))
                else:
                    for b in range(1, 6):
                        if gcd(r, b, 6) == 1:
                            rows.add(pack(pair + Counter({col(17-i, b): 2})))
        # Combine complementary mod-12 halves of the doubled class.
        if i != 3:
            for r in (1, 2):
                need({(2*a)%12 for a in (r, r+3)} == {2*r, 2*r+6}, r)
                rows.add(pack(Counter([col(i, r), col(i, r+3), col(2*i, 2*r), col(2*i+1, 2*r)])))
    return rows


def graph():
    edges, rect, old = set(), Counter(), []
    for i, j in product(B, repeat=2):
        for lost in ('sum', 'y', 'x'):
            # The independent survivors are u,v. Missing label is u+v or v-u.
            points, h = [], []
            for u, v in product((i, i+1), (j, j+1)):
                w = u+v if lost == 'sum' else v-u
                h.append(w)
                points.append((u, v) if lost == 'sum' else (u, w) if lost == 'y' else (w, u))
            if min(h) < 8 or max(h) > 14:
                continue
            name = region(points)
            if name not in ('T', 'M'):
                if old_x(points):
                    old.append((i, j, lost))
                continue
            rect[name] += 1
            for a in range(6):
                b = (3-a if lost == 'sum' else 3+a) % 6
                if gcd(a, b, 6) != 1:
                    continue
                need(a % 3 and b % 3 and (a+b) % 2, ('edge classes', a, b))
                u, v = col(i, a), col(j, b)
                edges.update([(u,v), (v,u)])
    print("rectangles", sorted(rect.items()), "dropped", old,
          "directed edges", len(edges), "vertices", len({a for a,b in edges}))
    need(old == [(1, 10, 'y')] and sum(rect.values()) == 23 and len(edges) == 132, rect)
    rows = set()
    for u,v in edges:
        rows.add(pack(Counter([u, v]), 1))
        rows.add(pack(Counter({u:5}), 4, u))
        rows.add(pack(Counter({u:4,v:1}), 4, u))
    return edges, rows


def local_primes():
    # Finite checks of the two different couplings. Edge matrices have centered
    # Gram (I-J/p)/(p-1)^2, for either sign of the lost label.
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        marginals = [Counter() for _ in range(3)]
        for a,b in product(range(p), repeat=2):
            if not a and not b:
                continue
            z = (a, b, (a+b)%p)
            w = Fraction(1, p*(p-1)) if 0 in z else Fraction(p-3,p*(p-2)*(p-1))
            need(w*p*p <= Fraction(p, p-1), (p,w))
            for counter,t in zip(marginals, z):
                counter[t] += w
        need(all(all(c[k] == Fraction(1,p) for k in range(p)) for c in marginals), p)
        for sign in (-1, 1):
            mat = [[p * int((x+sign*y)%p != 0) - (p-1) for y in range(p)] for x in range(p)]
            for i, j in product(range(p), repeat=2):
                dot = sum(a*b for a,b in zip(mat[i],mat[j]))
                need(dot == p*(p*int(i==j)-1), ('Gram', p, i, j))
    print("prime marginals and both centered Gram matrices checked for primes 5..31")


def hits(n, q, a):
    b = pow(a, -1, q)
    need(0 <= b < q and (b*a-1) % q == 0, (q,a))
    return {v for v in range(1, 9*n//4 + 1) if min((v*b)%q, (-v*b)%q)*n <= q}


def finite():
    examples = [(96,39,1,{39,78,117,156,195}), (96,51,1,{51,102,153,204}),
                (80,183,91,{1,91,92}), (80,181,80,{21,80,101,160}),
                (80,221,41,{41,82,139,180})]
    for n,q,a,answer in examples:
        need(hits(n,q,a) == answer, ('example', n,q,a))
        print("finite (n,q,inverse)", (n,q,a), "hits", sorted(answer))
    for n in (22, 24, 48, 96, 1347):
        H = 9*n//4
        count = Counter()
        # Through 96 scan every allowed order and inverse. At 1347 sample
        # both ends and interior rational positions. Check every speed in [1,H].
        def select(t):
            if n < 1347:
                return range(1,t)
            return sorted({z for k in range(9) for z in (t*k//8 - 1,t*k//8,t*k//8 + 1)
                           if 0 < z < t})
        for q in select(3*n):
            if q == n or 2*n <= q <= H:
                continue
            for a in ([1] if q == 1 else select(q)):
                if gcd(a,q) != 1:
                    continue
                expected = None
                if q < n:
                    expected = set(range(q,H+1,q))
                    name = 'multiples'
                elif q < 2*n:
                    x,y = a,q-a
                    if q+min(x,y) > H:
                        expected = {x,y,q}
                        name = 'T'
                elif q > H:
                    if q > H + 2*a:
                        expected = {a,2*a}
                        name = 'pair'
                    x,y = a, q-2*a
                    if n < 2*x and 4*x < 3*n and x+y > H:
                        expected = {x,2*x,y}
                        name = 'D2'
                    x,y = q-2*a,a
                    if 0 < x <= n <= y and x+y <= H:
                        expected = {x,y,x+y,2*y} & set(range(1,H+1))
                        name = 'M' if 2*y>H else 'M+'
                if expected is not None:
                    actual = hits(n,q,a)
                    need(actual == expected, (n,q,a,name,actual,expected))
                    count[name] += 1
        need(len(count) == 6, (n,count))
        print('geometry n',n,sorted(count.items()))
    # Both grids give no support in the specified class and violate the floor.
    for n in (9, 12, 22):
        for d in (1,2):
            need(oracle.exact_p_N(list(range(d,d*n+1,d)),n) == 0, ('grid', d,n))
    decoy = list(range(1,12)) + list(range(13,34,2))
    need(oracle.exact_L([1,3,4,7])[0] == Fraction(1,5), '1347 anchor')
    pressure = oracle.exact_p_N(decoy,22)
    need(pressure > 0 and oracle.verify_f_kill_mass() and oracle.verify_g2_barrier_exact(), 'controls')
    print('oracle grids, 1347 anchor, F-kill and G2 passed, n=22 decoy p =', pressure)


def grid_check(edges, pool):
    for d in (1,2):
        x = [int(j//7 < d*8 and (j%7)%d == 0) for j in COLS]
        need(sum(c*z for c,z in zip(COST,x)) == 96, ('grid mass',d))
        need(all(x[j] == 0 for j in COLS if LO[j] or HI[j] == 0), ('grid support',d))
        for k,terms,b in pool:
            if k == -1 or x[k]:
                need(sum(a*x[j] for j,a in terms) >= b, ('grid',d,k,terms,b))
        for i,j in edges:
            need(16*(1-x[i])*(1-x[j]) <= x[i]*x[j], ('grid edge',d,i,j))


def bound(leaf, pool, enabled, counts, by_oracle):
    # Translate z=12*x-LO >= 0, aggregate rows and price the caps z <= HI-LO.
    need(leaf and len(leaf)%2 == 0 and all(type(j) is int for j in leaf), 'leaf format')
    prev = -1
    coeff = [0]*N
    rhs = 0
    for i,w in zip(leaf[::2], leaf[1::2]):
        need(prev < i < len(pool) and w > 0, ('leaf index/weight',prev,i,w))
        prev = i
        key, terms, b = pool[i]
        need(key == -1 or key in enabled, ('key missing',i,key))
        counts[i] += 1
        rhs += w*b*D
        for j,a in terms:
            coeff[j] += w*a
    c = [v*S for v in COST]
    offset = sum(v*l for v,l in zip(c,LO))
    rhs -= sum(a*l for a,l in zip(coeff,LO))
    caps = [min(0,v-a) for v,a in zip(c,coeff)]
    penalty = sum(w*(u-l) for w,u,l in zip(caps,HI,LO))
    if by_oracle:
        checked = oracle.verify_lp_dual_exact([coeff,caps],[rhs,penalty],c,[1,1])
        need(checked == rhs+penalty, ('native LP',checked,rhs+penalty))
    return offset+rhs+penalty


def uniformity(pool, least_bound, max_weight):
    # Integral in the six deleted cells, prime cutoff, and joint-miss tolerance.
    delta = Fraction(1,10**18)
    cutoff = 10**12
    root = 10**6
    eta = Fraction(1,10**9)
    need(root*root == cutoff and 48*root*delta + Fraction(1,cutoff) <= eta, 'error budget')
    high = Fraction(4,5) - 4*eta
    need(0 < high < 1 and 16*(1-high)**2-high**2 >= 32*eta, 'threshold')
    need(5*high >= 4-20*eta and 16-15*high == 4+60*eta, 'high cuts')
    # After replacing small class-3 entries by zero, all row losses are bounded
    # by the cut error plus a conservative sum including two possible D2 terms.
    deleted = max(sum(a for j,a in t if HI[j] == 0) for k,t,b in pool)
    need(deleted == 6 and (deleted+2)*48*delta <= eta, 'linear loss')
    need(max_weight <= 10**11 and least_bound-LIMIT > D*24*eta*max_weight, 'uniform margin')
    print('uniformity: max deleted coefficient sum',deleted,'max leaf weight sum',max_weight,
          'integer gap',least_bound-LIMIT,'loss at most',D*24*eta*max_weight,'delta',delta)


def tree_check(path, edges, pool, original=None):
    def reject(*_):
        raise ValueError('inexact number')
    with gzip.open(path,'rt') as stream:
        tree = json.load(stream, parse_float=reject, parse_constant=reject)
    stack = [(tree, set(), '')]
    results, swap, counts = [], [], Counter()
    branches = 0
    max_weight = 0
    while stack:
        node, enabled, route = stack.pop()
        need(type(node) is list and node, 'tree node')
        if type(node[0]) is int:
            value = bound(node,pool,enabled,counts,True)
            need(value > LIMIT, ('failed leaf',route,value,LIMIT))
            results.append((value,route))
            max_weight = max(max_weight,sum(node[1::2]))
            if original is not None:
                swap.append((bound(node,original,enabled,Counter(),False),route))
            continue
        need(len(node) == 4, 'internal node')
        left, right, child1, child2 = node
        for side in (left,right):
            need(type(side) is list and side and all(type(a) is int for a in side), 'bad side')
        need(all((a,b) in edges for a in left for b in right), ('bad biclique',route))
        branches += 1
        stack.extend([(child1,enabled.union(left),route+'L'),(child2,enabled.union(right),route+'R')])
    need(branches+1 == len(results), 'not full binary')
    lowest = min(results)
    print(path.name, "leaves",len(results),"branches",branches,"depth",max(len(k) for _,k in results),
          "weights",sum(counts.values()),"active rows",len(counts))
    print("minimum",lowest,"denominator",D*S,"margin",Fraction(lowest[0]-LIMIT,D*S))
    if original is not None:
        diffs = [i for i,t in enumerate(pool) if original[i] != t]
        print("changed indices and old use counts", [(i,counts[i]) for i in diffs])
        print("old certificate on corrected pool: failed leaves",sum(v <= LIMIT for v,k in swap),
              "minimum",min(swap))
        need(len(diffs)==12 and counts[1139]==1901 and min(swap)[0] <= LIMIT, 'old repair control')
    else:
        uniformity(pool,lowest[0],max_weight)
    return len(results), lowest[0]


def submitted(edges, raw, fixed, source):
    path = source / "manifest.sha256"
    need(sha256(path.read_bytes()).hexdigest()==DIGEST, 'source manifest mismatch')
    for line in path.read_text().splitlines():
        sha, name = line.split()
        need(sha256(source.joinpath(name).read_bytes()).hexdigest()==sha, ('source mismatch',name))
    print("verified source manifest", DIGEST)
    sys.path.insert(0,str(source))
    import rows
    need(Path(rows.__file__).resolve() == (source/'rows.py').resolve(), 'wrong module')
    need((edges,raw) == rows.system(), 'independent source reconstruction')
    need([rows.domain(i) for i in COLS] == list(zip(LO,HI)), 'domain')
    need([rows.cost(i) for i in COLS] == COST, 'objective')
    print("exact match to submitted ordered rows, edges, domains, costs")
    need(tree_check(source/'certificate.json.gz',edges,raw,fixed)==(1906,1152021497261), 'old tree')


def main():
    finite()
    local_primes()
    base = lines()
    edges, cuts = graph()
    fixed = sorted(base | radial(True) | cuts)
    print("radial rows",len(radial(True)),"graph rows",len(cuts),"total",len(fixed))
    need(len(fixed) == 2036, 'pool')
    grid_check(edges,fixed)
    if '--compare-original' in sys.argv:
        raw = sorted(base | radial(False) | cuts)
        grid_check(edges,raw)
        submitted(edges,raw,fixed,Path(sys.argv[sys.argv.index('--compare-original')+1]).resolve())
    need(tree_check(HERE/'repaired.json.gz',edges,fixed)==(1559,1152041666465),'repaired tree')
    print("REVIEW EXACT CHECKS PASSED")


if __name__ == '__main__':
    main()
