"""Exact replay of a past and future window certificate."""
import gzip
from itertools import product
from pathlib import Path


def replay(name, k, past, future, terms, target=16, unit=11, radius=1):
    def mode(i):
        return int(i >= 7)+2*int(i < 4 or i >= 11)
    paths = [(j,) for j in range(14)]
    for _ in range(1+past+future):
        paths = [path+(j,) for path in paths
                 for child in [26-2*path[-1] if path[-1] >= 7 else 2*path[-1]]
                 for j in [child, child+1]]
    contexts = sorted({tuple(map(mode, p[:-1])) for p in paths})
    idx = {c: i for i, c in enumerate(contexts)}
    steps = [c[past] for c in contexts]
    end = len(steps)
    arcs = set()
    for p in paths:
        a = idx[tuple(map(mode, p[:-1]))]
        b = idx[tuple(map(mode, p[1:]))]
        arcs.add((a, b))
        if p[past+1] >= 12:
            arcs.add((a, end))
    arcs = sorted(arcs)
    print('Contexts', len(contexts), 'arcs', len(arcs))

    def stream():
        with gzip.open(Path(name), 'rt') as f:
            for s in f:
                yield int(s)
    data = stream()
    den = next(data)
    z = next(data)
    assert den > 0 and unit*z == target*den
    digits = range(5)
    sites = tuple(range(-((k-1)//2), k//2+1))
    shifts = range(-radius, radius+1)
    assert len(sites) == k and 0 in sites
    sums = {arc: [0]*16 for arc in arcs}
    checks = 0
    for e, u, S in terms:
        incoming = {(t, r): [] for t in range(end) for r in digits}
        outgoing = {(t, r): [] for t in range(end) for r in digits}
        pairs = {r: [(i, j) for i, j in product(sites, repeat=2)
                      if (i-j) in S and ((r+i) % 5 or (e-r-j) % 5)]
                 for r in digits}
        order = {r: list(dict.fromkeys(i+j for i, j in pairs[r])) for r in digits}
        for r, t, delta in product(digits, range(end), shifts):
            right = steps[t] % 2
            sign = 1-2*right
            phase = ((e-2*r if right else 2*r)-delta) % 5
            slots = [(0, i, right, 2*sign*i+delta) for i in sites
                     if 2*sign*i+delta in sites]
            slots += [(1, j, 1-right, sign*j+delta) for j in sorted(order[r])
                      if sign*j+delta in sites]
            if {a[0] for a in slots} != {0, 1}:
                continue
            g = [next(data) for _ in range(1 << len(slots))]
            for mask, val in enumerate(g):
                assert val >= 0
                for bit in range(len(slots)):
                    assert val <= g[mask | (1 << bit)]
            outgoing[t, r].append((g, [u[:2] for u in slots]))
            incoming[t, phase].append((g, [u[2:] for u in slots]))
        def lookup(tables, mark):
            return sum(g[sum(1 << i for i, w in enumerate(slots) if w in mark)]
                       for g, slots in tables)
        bank = []
        for r, bits in product(digits, product(range(2), repeat=2*k)):
            A, B = dict(zip(sites, bits[:k])), dict(zip(sites, bits[k:]))
            def cut(s, A=A, B=B):
                return sum(vals[s+j] << ((k-1)*t+j)
                           for t, vals in enumerate((A, B)) for j in range(k-1))
            suffix, prefix = cut(sites[1]), cut(sites[0])
            free = {(t, i) for t, vals in enumerate((A, B)) for i in sites
                    if not vals[i]}
            mark = set()
            for i, j in pairs[r]:
                if A[i] and B[j]:
                    mark.update(((0, i), (1, i+j)))
            pure = mark | {(0, i) for i in sites if A[i]}
            f = [lookup(outgoing[t, r], pure if steps[t] >= 2 else mark)
                 for t in range(end)]
            g = [lookup(incoming[t, r], free) for t in range(end)]
            projects = [j for u, j in mark if u == 1]
            bank.append((r, A[0]-1, B[0], prefix, suffix, g, f, projects))
        for arc in arcs:
            o, t = arc
            a, b = [[next(data) for _ in digits] for _ in range(2)]
            grad = [[next(data) for _ in range(4**(k-1))] for _ in digits]
            constant = next(data)
            d = {}
            if t == end:
                d = {(r, j): next(data) for r in digits for j in order[r]}
                assert min(d.values()) >= 0
            v = [0]*16
            for j in digits:
                v[j*u % 5] += a[j]
                v[5+(j*u % 5)] += b[j]
            v[10] = constant
            for (r,j), w in d.items():
                v[11+((e-2*r-j)*u % 5)] += w
            sums[arc] = [x+y for x, y in zip(sums[arc], v)]
            for r, aa, bb, pre, suf, g, f, projects in bank:
                lhs = a[r]*aa + b[(e-r) % 5]*bb + constant + g[o]
                lhs += grad[r][pre]-grad[(r+1) % 5][suf]
                rhs = f[t] if t < end else sum(d[r, j] for j in projects)
                assert lhs <= rhs
                checks += 1
    for (_, t), v in sums.items():
        law = [z]+[den]*4
        expect = 2*law+[0]
        assert v == expect + (law if t == end else [0]*5)
    assert next(data, None) is None
    print("Verified", checks, "inequalities. Denominator", den)



def small_scales():
    def failure(exponents):
        c = [1]
        for i, h in enumerate(exponents):
            for _ in range(h):
                c.append(0)
                for j in range(len(c)-1, 0, -1):
                    c[j] = (c[j]+i*c[j-1]) % 5
        return not any(c[j] for j in range(len(c))
                       if j < 5 and sum(exponents)-j < 5)

    count = 0
    bad = set()
    for h in product(range(10), repeat=4):
        if sum(h) >= 15:
            continue
        count += 1
        if all(failure([0]+[v if i == j else v//2 for i,v in enumerate(h)])
               for j in range(4) if h[j] == min(h)):
            bad.add(h)
    assert bad == {(3,4,4,3), (4,3,3,4)}
    fine = 0
    for a, b in product(range(15,20), repeat=2):
        for c in range(20,25):
            for d in range(c,25):
                if a+b+c+d < 75:
                    fine += 1
                    assert a//2+b//2+c+d//2 <= 47
    print("Verified", count, "digit tests and", fine, "fine tests")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    small_scales()
    example = {1,2,3,7,8,9,11,12,14,18,23,24}
    assert {a % 5 for a in example} == {1, 2, 3, 4} and len(example) == 12
    for start in range(0, 25, 5):
        for step in range(25):
            if step % 5:
                assert any((start + i * step) % 25 not in example for i in (-1, 1, 2, 3, 4))
    terms = [(2, 4, {-3,-1,0,1,2})]
    replay(Path(__file__).with_name("unit-single.gz"), 4, 1, 1, terms, 3, 2)
