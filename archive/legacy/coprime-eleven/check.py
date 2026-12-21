"""Exact certificate for the bound 4/11. Run python3 -IB check.py from this directory."""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Do not disable assertions")

P = (7, 11, 13, 17, 19, 23)
ALL = (1 << len(P)) - 1
SCALE = 10**9 * prod(P)
UNIT = SCALE // 1000
BOUND = 4 * (SCALE // 11)
SHORT = tuple(d for d in range(2, 211) if d % 2 and d % 3 and d % 5)


def ceildiv(a, b):
    return (a + b - 1) // b


def indices(mask):
    return [i for i in range(len(P)) if mask & (1 << i)]


def subset(s, t):
    return s & t == s


def measure(zero, nonzero):
    """Mass with these enforced zero and nonzero digits, no other restrictions."""
    assert not zero & nonzero
    return (SCALE // prod(P[j] for j in indices(zero | nonzero))
            * prod(P[j] - 1 for j in indices(nonzero)))


def short_bounds(denom, short):
    # For floor(d*a/denom) = k, the last possible integer a is
    # ((k+1)*denom-1)//d. Each bound decreases in k. Thus the maximum
    # over terms whose last a is >= the query is exactly the desired
    # maximum. Nonpositive terms cannot raise the long bound.
    terms = [(((k+1)*denom-1)//d, ceildiv((d-1-2*k)*factor, d))
             for d, factor in short for k in range((d-1)//2)]
    ends, values = [], [0]
    for end, value in sorted(terms, reverse=True):
        if value > values[-1]:
            ends.append(end)
            values.append(value)
    return ends[::-1], values[::-1]


@cache
def profile(tested):
    """Fixed integer constants for each set of tested primes."""
    masks = tuple(s for s in range(ALL + 1) if subset(s, tested))
    data = {}
    for s in masks:
        denom = measure(0, s)
        subgroup = measure(s, 0)
        short = []
        for d in SHORT:
            nonzero = sum(1 << j for j in indices(tested ^ s) if d % P[j])
            short.append((d, measure(s, nonzero)))
        data[s] = (denom, subgroup, short_bounds(denom, short))
    return masks, data


def initial(tested):
    return [measure(s, tested ^ s) if subset(s, tested) else 0
            for s in range(ALL + 1)]


def improve(tested, target, lower, source):
    """Given density > lower/SCALE, use differences to cap each target mask."""
    masks, data = profile(tested)
    new = target.copy()
    # Subset sums give the disjoint mass for every s in one transform.
    sums = source.copy()
    for j in indices(tested):
        bit = 1 << j
        for m in masks:
            if m & bit:
                sums[m] += sums[m ^ bit]
    for s in masks:
        if not target[s]:
            continue
        denom, subgroup, short = data[s]
        a = lower - (sums[tested] - sums[tested ^ s])
        if a <= 0:
            continue
        if 2 * a >= denom:
            new[s] = 0
            continue
        upper = ceildiv(subgroup * (212 * denom - 422 * a), 211 * denom)
        ends, values = short
        upper = max(upper, values[bisect_left(ends, a)])
        new[s] = min(new[s], upper)
    return new


def interval(i):
    """X density in (i/1000,(i+1)/1000], assuming violation of (S)."""
    lo, hi = i * UNIT, (i + 1) * UNIT
    x = u = initial(ALL)
    for _ in range(24):
        e = (SCALE - sum(u)) // 7
        w = SCALE + e - 2 * hi
        if sum(x) <= lo or sum(u) <= w:
            return None
        nx = improve(ALL, x, w, u)
        nu = improve(ALL, u, lo, x)
        nx = [min(a, b) for a, b in zip(nx, nu)]
        if nx == x and nu == u:
            break
        x, u = nx, nu
    return x, u


def ordinary():
    """For each least remaining prime q, evaluate the induction thresholds."""
    cases = {}
    for j, q in enumerate(P):
        bit = 1 << j
        tested = ALL ^ (bit - 1)
        rest = tested ^ bit
        x = initial(tested)
        for _ in range(24):
            x = improve(tested, x, 359 * UNIT, x)
        center = q * sum(x[s] for s in range(ALL + 1) if s & bit)
        exterior = [0 if s & bit else ceildiv(q * x[s], q - 1)
                    for s in range(ALL + 1)]

        def excess(c, q=q):
            return (3 * (q * 359 * UNIT - c)) // (q - 1) - SCALE

        if q == 7:
            assert excess(center) >= 40 * UNIT
            deleted = q * sum(x[s] for s in range(ALL + 1)
                              if s & bit and s.bit_count() >= 3)
            assert excess(BOUND + deleted) >= 67 * UNIT
            cases["Y7a"] = (rest, 1, 3, 3, 40, exterior)
            cases["Y7b"] = (rest, 4, 5, 5, 67, exterior)
        else:
            assert excess(center) >= 70 * UNIT
            if rest:
                cases["Y" + str(q)] = (rest, 1, rest.bit_count(), 4, 70, exterior)
    return cases


def scenarios():
    """Each case gives allowed digits, active count range, group cap, threshold,
    and a vector of exact-mask mass bounds in units of 1/SCALE.
    """
    cases = ordinary()
    for name, allowed, e in (("W", ALL ^ 3, 58), ("Ua", ALL ^ 3, 29),
                             ("Ub", ALL ^ 1, 41), ("Uc", ALL, 53)):
        size = 4 if name == "W" else 1
        cases[name] = (allowed, 1, 4 if size == 4 else 3, size, e, [0] * (ALL + 1))

    def record(name, mass):
        out = cases[name][-1]
        for s, v in enumerate(mass):
            out[s] = max(out[s], v)

    bins = Counter()
    for i in range(359):
        result = interval(i)
        if result is None:
            continue
        x, u = result
        assert (SCALE - sum(u)) // 7 >= 58 * UNIT, i
        bins["W"] += 1
        record("W", [ceildiv(2 * a + b, 3) for a, b in zip(x, u)])
        hi = (i + 1) * UNIT
        limit = SCALE - 7 * (hi - 3 * (SCALE // 11))
        if sum(u) <= limit:
            continue
        name = "Uc" if i >= 351 else "Ub" if i >= 347 else "Ua"
        allowed, _, _, _, threshold, _ = cases[name]
        assert 3 * i - 1000 >= threshold, i
        deleted = sum(v for s, v in enumerate(u) if s.bit_count() > 1
                      or not subset(s, allowed))
        assert BOUND + deleted <= limit, i
        bins[name] += 1
        record(name, x)
    print("Intervals reaching each test", dict(bins))
    return cases


SHAPES = (
    ((0, 0),),
    ((0, 0), (0, 1)),
    ((0, 0), (1, 0)),
    ((0, 0), (1, 1)),
    ((0, 0), (0, 1), (1, 1)),
    ((0, 0), (1, 0), (1, 1)),
)
DEN = 10**8
# Each template gives the maximum sizes, clipping radius and all assigned types.
TEMPLATES = {
    "A": ((1, 1, 1), 2, ((1, 0, 0), (1, 1, 0), (1, 1, 1))),
    "B": ((2, 2, 1), 2, ((2, 1, 0), (2, 2, 0), (2, 1, 1), (2, 2, 1))),
    "C": ((4, 2, 0), 2, ((3, 1, 0), (3, 2, 0), (4, 1, 0))),
    "D": ((3, 1, 1), 2, ((3, 1, 1),)),
    "E": ((5, 0, 0), 4, ((2, 0, 0), (3, 0, 0), (4, 0, 0), (5, 0, 0))),
}


def subsets(w, n):
    return tuple(frozenset(t) for k in range(n + 1) for t in combinations(w, k))


def points(name):
    g, K, _ = TEMPLATES[name]
    return product(*(subsets(range(-K, K + 1), n) for n in g))


@cache
def shape(name, i):
    """Linear images at successive vertices and the explicit anchor windows."""
    _g, K, _ = TEMPLATES[name]
    V = tuple((y, x, x - y) for x, y in SHAPES[i])
    windows = []
    for col in zip(*V):
        assert max(col) - min(col) <= K
        windows.append(range(-K - min(col), K + 1 - max(col)))
    return V, windows


def valid(name, i, anchor):
    g = TEMPLATES[name][0]
    V, windows = shape(name, i)
    for a, w, n in zip(anchor, windows, g):
        if not a.issubset(w) or len(a) > n:
            return False
    if len(V) > 1:
        for u, v in zip(V, V[1:] + V[:1]):
            for k, a in enumerate(anchor):
                if u[k] == v[k]:
                    assert -u[k] in windows[k]
                    if -u[k] in a:
                        return False
    return True


def incidences(name, point):
    for i in range(len(SHAPES)):
        V, windows = shape(name, i)
        for v in V:
            anchor = tuple(frozenset(x - u for x in d if x - u in w)
                           for d, u, w in zip(point, v, windows))
            yield i, anchor
    flags = sum(1 << j for j, d in enumerate(point) if 0 in d)
    if flags:
        yield -1, flags


def key(name, index, anchor):
    if index == -1:
        return anchor
    _V, windows = shape(name, index)
    return tuple((len(w), len(a)) for a, w in zip(anchor, windows))


@cache
def count(ps, width, size):
    """Number of residue tuples hitting exactly one prescribed set of size 'size'."""
    assert all(width <= p for p in ps)
    return sum((-1)**j * comb(size, j) * prod(p - width + size - j for p in ps)
               for j in range(size + 1))



@cache
def assignments():
    result = {}
    for name, (allowed, lo, hi, size, threshold, mass) in scenarios().items():
        for tags in product(range(4), repeat=len(P)):
            ty = tuple(tags.count(i) for i in range(3))
            if ty != tuple(sorted(ty, reverse=True)):
                continue
            if not lo <= sum(ty) <= hi or ty[0] > size:
                continue
            if any(t < 3 and not (1 << j) & allowed for j, t in enumerate(tags)):
                continue
            groups = tuple(tuple(p for p, t in zip(P, tags) if t == k) for k in range(3))
            flags = [0] * 8
            for s, v in enumerate(mass):
                z = sum(1 << t for t in {tags[j] for j in indices(s)} if t < 3)
                flags[z] += v
            result.setdefault(ty, []).append((groups, tuple(flags), threshold, name))
    return result


def tests(name):
    g, K, types = TEMPLATES[name]
    for ty in types:
        assert all(a <= b for a, b in zip(ty, g))
        for groups, flags, threshold, label in assignments()[ty]:
            assert all(2 * K + 1 <= p for h in groups for p in h)
            yield groups, flags, threshold, label


def charge(k, groups, flags):
    if isinstance(k, int):
        return flags[k]
    return (SCALE // prod(prod(h) for h in groups) *
            prod(count(h, w, a) for h, (w, a) in zip(groups, k)))


def covers():
    steps = {(1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (-1, -1)}
    for S in SHAPES:
        assert 1 <= len(S) <= 3
        if len(S) > 1:
            for (i, j), (k, l) in zip(S, S[1:] + S[:1]):
                assert (k - i, l - j) in steps
    assert set(assignments()) == {ty for _, _, types in TEMPLATES.values() for ty in types}

    def decode(token):
        return frozenset() if token == "." else frozenset(map(int, token.split(",")))

    weights = {name: {} for name in TEMPLATES}
    for line in Path(__file__).with_name("covers.dat").read_text().splitlines():
        name, index, *data, amount = line.split()
        i, w = int(index), int(amount)
        if i == -1:
            assert len(data) == 1
            a = int(data[0])
            assert 1 <= a <= 7
        else:
            a = tuple(map(decode, data))
            assert len(a) == 3 and 0 <= i < len(SHAPES) and valid(name, i, a)
        assert w > 0 and (i, a) not in weights[name]
        weights[name][i, a] = w

    for name, W in weights.items():
        for point in points(name):
            assert sum(W.get(z, 0) for z in incidences(name, point)) >= DEN
        costs = Counter()
        for (i, a), w in W.items():
            costs[key(name, i, a)] += w
        worst = F(0)
        checks = 0
        for groups, flags, threshold, label in tests(name):
            cost = sum(charge(k, groups, flags) * w for k, w in costs.items())
            excess = F(3 * cost, SCALE * DEN) - 1
            ratio = excess * 1000 / threshold
            assert ratio <= 1, (name, label, groups, ratio)
            worst = max(worst, ratio)
            checks += 1
        assert checks > 0
        print("Cover", name, len(W), "weights", checks, "checks, worst ratio", worst)


def constants():
    """Exact comparisons for the rounding and stability estimates."""
    t = F(4, 11)
    assert t + 7 * (3 * t - 1) == 1
    assert t - 12 * F(2900, 28 * 300000) > F(359, 1000)
    c = prod(F(p - 1, p) for p in P if p != 11) / 11
    rho = c - 2 * (t - F(359, 1000))
    assert rho > F(52, 1000) and F(103, 75) * 2 * t < 20 * rho
    assert 1 - F(2, 3) * F(19, 25) == F(37, 75)
    assert (1 + F(20, 28)) / (1 - F(20, 28)) == 6


def classify():
    """All four-point sum-free sets in Z/11."""
    for a in combinations(range(11), 4):
        sums = {(x + y) % 11 for x in a for y in a}
        if set(a).isdisjoint(sums):
            assert len(sums) == 7
            assert any({u * x % 11 for x in range(4, 8)} == set(a)
                       for u in range(1, 11))


if __name__ == "__main__":
    constants()
    classify()
    covers()
