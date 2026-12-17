"""Exact count inequalities on a pair of consecutive rows at five."""
from functools import lru_cache
from itertools import product
from pathlib import Path


@lru_cache(None)
def multiply(poly, h, w, d):
    # Multiply by (1+Z)^h (1+2Z)^w (1-Z)^d in F_5[Z].
    for slope, exponent in ((1, h), (2, w), (-1, d)):
        for _ in range(exponent):
            poly = tuple((x+slope*y) % 5 for x, y in zip(poly+(0,), (0,)+poly))
    return poly


@lru_cache(None)
def basis(vectors):
    pivots = [None]*3
    for v in sorted(vectors):
        for j, p in enumerate(pivots):
            if not v[j]:
                continue
            if p is None:
                pivots[j] = tuple(t*pow(v[j], -1, 5) % 5 for t in v)
                break
            v = tuple((a-b*v[j]) % 5 for a, b in zip(v, p))
    for j in reversed(range(3)):
        if pivots[j] is None:
            continue
        for i in range(j):
            v = pivots[i]
            if v is not None:
                pivots[i] = tuple((a-b*v[j]) % 5 for a, b in zip(v, pivots[j]))
    return tuple(v for v in pivots if v)


def compress(states):
    kept = set()
    for x, y in {(i, j) for _, i, j in states}:
        weak = frozenset(p for p, i, j in states if i >= x and j >= y)
        strict = frozenset(p for p, i, j in states if i >= x and j >= y and (i, j) != (x, y))
        old = basis(strict)
        for v in basis(weak):
            new = basis(frozenset(old+(v,)))
            if len(new) > len(old):
                kept.add((v, x, y))
                old = new
    return frozenset(kept)


def residual(k, m):
    return m if k & 1 else 4-m


def top(k):
    return (k-1)//2


@lru_cache(None)
def endings(x, y, d, mode, p, g, kind):
    # Mode 0 tests differences. Modes 1,2 test doubles with X,Y first.
    # p=-1 means a single row. Kind 0 uses H=4M-1. Kind 1 uses
    # H=4M-1-floor(M*kappa(s)). Read digits from the low end.
    single = p < 0
    start = (frozenset([((1, 0, 0), 0, int(not single))]), 0)
    states = [(*start, bit) for bit in range(kind+1)]
    indices = {z: i for i, z in enumerate(states)}
    edges, final = {}, set()
    for i, (terms, carry, bit) in enumerate(states):
        if bit:
            digits = [(m, 4-m, 1) for m in (0, 2, 4)]
        else:
            digits = [(m, 4, 0) for m in range(5)]
            if kind:
                digits += [(1, 3, 1), (3, 1, 1)]
        for m, h, new in digits:
            a, b, z = (residual(k, m) for k in (x, y, d))
            w = 0 if single else 4-residual(p, m)
            t = 0 if single else residual(g, m)
            c = (2-m+carry)//5
            todo = set()
            for poly, r, s in terms:
                q = multiply(poly, h, w, 0 if mode else z)+(0,)*15
                for u in range(5):
                    v = (q[u], q[u+5], q[u+10])
                    if any(v):
                        left = (a-u+r-(z if mode == 1 else 0))//5
                        right = (b+t-h-w+u+s-(0 if mode == 1 else z))//5
                        todo.add((v, left, right))
            key = (compress(todo), c, new)
            if key not in indices:
                indices[key] = len(states)
                states.append(key)
            j = indices[key]
            if not kind:
                edges[i, m] = j
            elif c == 0 and new == 1:
                final.add((j, 4))
    if not kind:
        # Index the four ranges by the two highest digits of floor(Ms).
        for i in range(len(states)):
            for h in range(13):
                j = edges[edges[i, h % 5], h//5]
                if states[j][1] == 0:
                    final.add((j, sum(h >= lim for lim in (5, 8, 10))))
    assert final
    return [(states[j][0], phase) for j, phase in sorted(final)]


@lru_cache(None)
def minimum_y(xbit, ybit, d, mode, p, gbit, kind):
    # For fixed top exponent of X compute the required top exponent of Y
    # plus that of G, taking the worst reachable state in each range.
    w = 0 if p < 0 else 4-top(p)
    z = top(d)
    bounds = [[-100]*5 for _ in range(5)]
    for terms, phase in endings(xbit, ybit, d % 2, mode, -1 if p < 0 else p % 2, gbit, kind):
        local = [100]*5
        for poly, r, s in terms:
            q = multiply(poly, 3, w, 0 if mode else z)
            for j, coefficient in enumerate(q):
                if coefficient:
                    a = j+(z if mode == 1 else 0)-r
                    b = 3+w+(0 if mode == 1 else z)-j-s
                    for i in range(max(a, 0), 5):
                        local[i] = min(local[i], b)
        bounds[phase] = list(map(max, bounds[phase], local))
    return bounds


def bound(x, y, mode, phase, p=-1, g=-1):
    if not x or not y or not p or not g:
        return 0
    limit = (10, x, y)[mode]
    for d in range(limit, 0, -1):
        req = minimum_y(x % 2, y % 2, d, mode, p, g % 2, int(phase == 4))[phase][top(x)]
        assert req > -100
        if top(y)+(top(g) if g > 0 else 0) >= req:
            return d
    return 0


def local_counts():
    subsets = [tuple(i for i in range(5) if w >> i & 1) for w in range(32)]
    table = {}
    for f, a, b in product(subsets, repeat=3):
        hits = [(i, j) for i in a for j in b if (i+j) % 5 not in f]
        key = (len(f), len(a), len(b))
        u, d = table.get(key, (5, 5))
        table[key] = min(u, len({i for i, j in hits})), min(d, len({(j-i) % 5 for i, j in hits}))
    assert len(table) == 216
    return table


BASE = local_counts()


def ordinary(y, f, a, b):
    u, d = BASE[y, a, b]
    if y > f:
        assert y == f+1
        d = max(d, min(BASE[f, a, b][1], a+b-y-1))
    return u, d


def direct(y, f, x, z):
    a, b = x//2, z//2
    c, d = (x+1)//2, (z+1)//2
    lo = ordinary(f, f, a, b)
    hi = ordinary(y, f, c, d)
    # Opposite rounding omits by second phase for doubles, first for differences.
    u = max(2*lo[0], 2*hi[0]-1, 2*ordinary(f, f, c, b)[0]-1, 2*ordinary(y, f, a, d)[0])
    v = max(2*lo[1], 2*hi[1]-1, 2*ordinary(y, f, c, b)[1], 2*ordinary(f, f, a, d)[1]-1)
    return u, v


def write_direct(path, first, second, phase=None):
    with Path(path).open('w') as out:
        for i, (y, f) in enumerate(zip(map(int, first), map(int, second))):
            for a, b in product(range(11), repeat=2):
                u, d = direct(y, f, a, b)
                if i == 4 and phase is not None:
                    u = max(u, bound(a, b, 1, phase))
                    d = max(d, bound(a, b, 0, phase))
                print(u, d, file=out)


def write_fold(path, phase):
    with Path(path).open('w') as out:
        for p, g, right, a, b in product(range(11), range(11), (1, 0), range(11), range(11)):
            x, y = (a, b) if right else (b, a)
            print(bound(x, y, 2-right, phase, p, g), bound(x, y, 0, phase, p, g), file=out)


def scalar():
    """Coarse and residual coefficients for the scalar two-row tests."""
    assert [multiply((1,), 4-i, i, i)[i] for i in range(5)] == [1, 4, 2, 1, 1]
    for f, p, x in product((3, 4), range(1, 6), range(1, 6)):
        coefficients = multiply((1,), f, 5-p, 0)
        assert any(coefficients[max(0, x-2):x])
        for y_and_g in range(1, 6):
            c = x+y_and_g+p-f-7
            if 1 <= c <= 5:
                coefficients = multiply((1,), f, 5-p, c-1)
                assert any(coefficients[max(0, x-2):x])
    excluded = [(a, b, c) for a, b, c in product(range(1, 6), repeat=3)
                if a+b+c == 10 and not multiply((1,), 3, 0, 5-c)[a-1]]
    assert excluded == [(3, 3, 4), (4, 4, 2)]
