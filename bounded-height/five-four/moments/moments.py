"""Generate the integer constraints and verify the four-unit certificates."""
from functools import lru_cache
import gzip
from itertools import combinations, product
import json
from pathlib import Path

if not __debug__:
    raise SystemExit("Enable assertions for the proof checker.")

HERE = Path(__file__).resolve().parent
ROWS = range(4)
DIGITS = range(5)


def five_digit_check():
    for a, c in product(range(32), repeat=2):
        r = [sum((a >> j & 1) * (c >> ((j+h) % 5) & 1) for j in DIGITS)
             for h in DIGITS]
        x, y = a.bit_count(), c.bit_count()
        for k in range(1 + min(x, y)):
            assert sum(min(k, u) for u in r) >= k * min(5, x+y-k)


def canonical(m):
    return min(tuple(m[((i+1)*u) % 5 - 1] for i in ROWS)
               for u in range(1, 5)) == m


def profiles():
    return [m for m in product(DIGITS, repeat=4) if 0 < sum(m) < 10 and canonical(m)]


def name(m):
    return "".join(map(str, m))


@lru_cache(None)
def survives(v):
    # Some term of product (X+iY)^v_i lies outside (X^5,Y^5).
    p = [1]
    for i, count in enumerate(v, 1):
        for _ in range(count):
            p = [(x + i*y) % 5 for x, y in zip(p+[0], [0]+p)]
    return any(p[max(0, sum(v)-4):5])


LEVELS = [w for w in product(DIGITS, repeat=4) if survives(w)]
assert all((i, i, 4-i, 4-i) in LEVELS for i in DIGITS)


def triple(j):
    return tuple(((j+1)*u) % 5 - 1 for u in (2, 3, 4))


@lru_cache(None)
def forced(v):
    # Three omission counts in the order of the progression.
    sets = [list(combinations(DIGITS, 5-d)) for d in v]
    return min(len({(2*x-y) % 5 for x in X for y in Y if (2*y-x) % 5 in Z})
               for X, Y, Z in product(*sets))


# Each row stores integer coefficients, RHS, denominator, equality flag.
# Only a floating-point search would use the denominator.
def row(terms, rhs=0, den=1, eq=False):
    c = {}
    for i, z in terms:
        c[i] = c.get(i, 0) + z
    return ([(i, z) for i, z in c.items() if z], rhs, den, eq)


# Bounds on 1000 y g(y) by a y - b.
SMALL_LINES = [(550, 22), (750, 61), (1200, 276), (1500, 531)]
ALL_LINES = SMALL_LINES + [(800, 76), (2000, 1000)]


class Model:
    def __init__(self, m):
        self.m = m
        self.d = [range(u, 6) for u in m]
        self.keys = [(i, t) for i in ROWS for t in self.d[i]]
        self.ident = {}
        self.first = {q: self.var(q) for q in self.keys}
        self.ineq = []
        self.equ = []
        self.basic()
        self.anchor()
        self.support = [v for v in product(*self.d) if not survives(v)]
        self.conditional()
        self.terminal()
        self.base = self.ineq + self.equ

    def var(self, q):
        if q not in self.ident:
            self.ident[q] = len(self.ident)
        return self.ident[q]

    def pair(self, q, t):
        return self.var((min(q, t), max(q, t)))

    def equal(self, terms, rhs=0):
        self.equ.append(row(terms, rhs, 1, True))

    def upper(self, terms, rhs=0, den=1):
        self.ineq.append(row(terms, rhs, den))

    def multiply(self, terms, rhs, den):
        # Also multiply by any single nonnegative marginal.
        self.upper([(self.first[q], v) for q, v in terms], rhs, den)
        for r in self.keys:
            self.upper([(self.pair(q, r), v) for q, v in terms]
                       + [(self.first[r], -rhs)], 0, den)

    def basic(self):
        p, d = self.first, self.d
        for q in self.keys:
            for j in ROWS:
                self.equal([(self.pair(q, (j, t)), 1) for t in d[j]]
                           + [(p[q], -1)])
        for i in ROWS:
            self.equal([(p[i, t], 1) for t in d[i]], 1)
        self.multiply([(q, 25*q[1]) for q in self.keys], 249, 25)

        # Use the maximal surviving projection thresholds.
        levels = [w for w in LEVELS if all(w[i] >= self.m[i] for i in ROWS)]
        for w in levels:
            if any(tuple(a + (i == j) for i, a in enumerate(w)) in levels
                   for j in ROWS):
                continue
            self.multiply([((i, t), 125) for i, t in self.keys if t <= w[i]],
                          251, 125)

    def anchor(self):
        # For each nonempty anchor slot, all three other rows must cover.
        p, d = self.first, self.d
        for h in ROWS:
            present = [(h, t) for t in d[h] if t < 5]
            others = [(i, t) for i, t in self.keys if i != h]
            self.upper([(p[i, t], -t) for i, t in others], -5)
            for j in ROWS:
                if j == h:
                    continue
                for a, b in ALL_LINES:
                    c = [(p[q], 25000) for q in present]
                    c.extend((self.pair(q, k), -5000*k[1])
                             for q in present for k in others)
                    c.extend((self.pair(q, (j, t)), a*t*(5-t))
                             for q in present for t in d[j])
                    c.extend((p[j, t], -b*t*(5-t)) for t in d[j])
                    self.upper(c, 0, 5000)

    def conditional(self):
        # The anchor has exactly its least possible omission count.
        p, d = self.first, self.d
        for h in ROWS:
            choices = [v for v in self.support if v[h] == self.m[h]]
            others = [j for j in ROWS if j != h]
            q = (h, self.m[h])
            for edge in combinations(others, 2):
                values = [self.var(("condition", h, edge, v)) for v in choices]
                for j in others:
                    for t in d[j]:
                        self.equal([(u, 1) for u, v in zip(values, choices)
                                    if v[j] == t] + [(p[j, t], -1)])
                for j in edge:
                    r = triple(j)
                    c = [(u, 500*(forced(tuple(v[k] for k in r)) - v[j]))
                         for u, v in zip(values, choices)]
                    c.extend((self.pair(q, (j, t)), 100*t*(5-t)) for t in d[j])
                    c.extend((p[j, t], -3*t*(5-t)) for t in d[j])
                    self.upper(c, 0, 500)

    def terminal(self):
        # Marginals of the three common rows in an orientation.
        p, d = self.first, self.d
        for j in ROWS:
            r = triple(j)
            labels = list(product(*(d[i] for i in r)))
            T = [(self.var(("triple", j, v)), v, forced(v)) for v in labels]

            def moment(fn, den):
                c = [(self.pair((j, a), (j, b)), -fn(a)*fn(b))
                     for a, b in product(d[j], repeat=2)]
                self.upper(c + [(t, den*fn(f)) for t, v, f in T])

            moment(lambda x: x, 5)
            for pos, h in enumerate(r):
                for step in d[h][:-1]:
                    selected = [(h, a) for a in d[h] if a <= step]
                    base = [(t, 5000*f) for t, v, f in T if v[pos] <= step]
                    base.extend((self.pair(q, (j, a)), -5000*a)
                                for q in selected for a in d[j])
                    for slope, intercept in SMALL_LINES:
                        c = base + [(self.pair(q, (j, a)), slope*a*(5-a))
                                    for q in selected for a in d[j]]
                        c.extend((p[j, a], -intercept*a*(5-a)) for a in d[j])
                        self.upper(c, 0, 5000)
            for cap in range(1, 5):
                moment(lambda x: max(x-cap, 0), 5-cap)
            for bound in d[j]:
                if bound > 0:
                    moment(lambda x: int(x >= bound), 1)

        for edge in [(0, 1), (2, 3)]:
            O = [(self.var(("full", edge, v)), v) for v in self.support]
            for a, b in combinations(ROWS, 2):
                for u, w in product(d[a], d[b]):
                    self.equal([(o, 1) for o, v in O if v[a] == u and v[b] == w]
                               + [(self.pair((a, u), (b, w)), -1)])
            for h in edge:
                r = triple(h)
                for v in product(*(d[k] for k in r)):
                    self.equal([(o, 1) for o, w in O
                                if all(w[k] == l for k, l in zip(r, v))]
                               + [(self.var(("triple", h, v)), -1)])

    def square(self, data):
        # -(16 t.p - e)^2 <= 0, expanded in the moment coordinates.
        assert len(data) == len(self.keys)+1 and all(type(a) is int for a in data)
        e = data[-1]
        t = [(q, z) for q, z in zip(self.keys, data) if z]
        c = [(self.pair(q, r), -256*a*b) for q, a in t for r, b in t]
        c.extend((self.first[q], 32*e*a) for q, a in t)
        return row(c, -e*e, 256)

    def interval(self, key, lo, hi, den):
        # lo <= den * x <= hi, x the marginal CDF at key.
        i, j = key
        assert i in ROWS and j in self.d[i][:-1]
        U = [(i, t) for t in self.d[i] if t <= j]
        result = []
        for q in self.keys:
            result.append(row([(self.pair(z, q), den) for z in U]
                              + [(self.first[q], -hi)], 0, den))
            result.append(row([(self.pair(z, q), -den) for z in U]
                              + [(self.first[q], lo)], 0, den))
        c = [(self.pair(z, q), den*den) for z, q in product(U, repeat=2)]
        c.extend((self.first[z], -(hi+lo)*den) for z in U)
        result.append(row(c, -lo*hi, den*den))
        return result


def gap(model, rows, dual):
    # All true variables are probabilities in [0,1]. A signed combination
    # gives sum_j c_j x_j >= rhs, impossible if rhs > sum_j max(0,c_j).
    c = [0]*len(model.ident)
    rhs = 0
    for i, mult in dual:
        assert type(i) is int and type(mult) is int and 0 <= i < len(rows)
        lhs, value, _, eq = rows[i]
        assert mult <= 0 or eq
        for j, v in lhs:
            c[j] += mult*v
        rhs += mult*value
    return rhs - sum(max(0, v) for v in c)


def replay(model, tree, rows=None, bounds=None):
    if rows is None:
        rows, bounds = model.base, {}
    rows = rows + [model.square(data) for data in tree[0]]
    if len(tree) == 2:
        assert gap(model, rows, tree[1]) > 0
        return 1
    assert len(tree) == 4
    key = tuple(tree[1])
    lo, hi, den = bounds.get(key, (0, 1, 1))
    total = 0
    for child, window in zip(tree[2:], [(2*lo, lo+hi, 2*den),
                                       (lo+hi, 2*hi, 2*den)]):
        total += replay(model, child, rows + model.interval(key, *window),
                        {**bounds, key: window})
    return total


if __name__ == "__main__":
    five_digit_check()
    with gzip.open(HERE / "proof.json.gz", "rt") as f:
        proof = json.load(f)
    assert set(proof) == {name(m) for m in profiles()}
    total = 0
    for m in profiles():
        total += replay(Model(m), proof[name(m)])
    print(f"Verified {len(proof)} profiles and {total} integer inequalities")
