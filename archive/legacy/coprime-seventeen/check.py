"""Exact certificate for the bound 6/17. Run python3 -IB check.py from this directory."""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Do not disable assertions")

P = (7, 13, 17, 19, 23, 29, 31)
ALL = (1 << len(P)) - 1
SCALE = 10**9 * prod(P)
UNIT = SCALE // 10000
BOUND = 6 * (SCALE // 17)
SHORT = tuple(d for d in range(2, 1001) if d % 2 and d % 3 and d % 5 and d % 11)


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
def profile(tested, cutoff):
    """Fixed integer constants for each set of tested primes."""
    masks = tuple(s for s in range(ALL + 1) if subset(s, tested))
    data = {}
    for s in masks:
        denom = measure(0, s)
        subgroup = measure(s, 0)
        short = []
        for d in SHORT:
            if d >= cutoff:
                break
            nonzero = sum(1 << j for j in indices(tested ^ s) if d % P[j])
            short.append((d, measure(s, nonzero)))
        data[s] = (denom, subgroup, short_bounds(denom, short) if cutoff == 211 else short)
    return masks, data


def initial(tested):
    return [measure(s, tested ^ s) if subset(s, tested) else 0
            for s in range(ALL + 1)]


def improve(tested, target, lower, source, cutoff=211):
    """Given density > lower/SCALE, use differences to cap each target mask."""
    masks, data = profile(tested, cutoff)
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
        upper = ceildiv(subgroup * ((cutoff + 1) * denom - 2 * cutoff * a), cutoff * denom)
        if cutoff == 211:
            ends, values = short
            upper = max(upper, values[bisect_left(ends, a)])
        else:
            # The larger one-off profile has too few queries to tabulate.
            for d, factor in short:
                v = (d - 1 - 2 * (d * a // denom)) * factor
                if v > d * upper:
                    upper = ceildiv(v, d)
        new[s] = min(new[s], upper)
    return new


def required(x_upper, u_upper):
    """Lower bound on e from violation of (S) and w=1+e-2x."""
    left = 15 * (SCALE // 17) - u_upper
    return max(left // 9, (100 * left + 19 * (SCALE - BOUND - 2 * x_upper)) // 881)


def interval(i):
    """X density in (i/2000,(i+1)/2000], assuming violation of (S)."""
    lo, hi = 5 * i * UNIT, 5 * (i + 1) * UNIT
    x = u = initial(ALL)
    for _ in range(24):
        e = required(hi, sum(u))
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


def start(nonempty, heavy, stage):
    """Bound density at the central subgroup when q=7."""
    assert stage in (1, 2)
    cutoff = 211
    used = (2 * nonempty + heavy if stage == 1 else nonempty + 2 * heavy)
    result = ceildiv((cutoff + 1) * SCALE + cutoff * used, 3 * cutoff)
    for d in SHORT:
        if d >= cutoff:
            break
        free = sum(1 << j for j in range(1, len(P)) if d % P[j])
        for s in range(1, (d + 1) // 3 + 1):
            a = ceildiv(s * measure(0, free), d) + nonempty
            t = d + 1 - 2 * s if stage == 1 else (d + 1 - s) // 2
            b = ceildiv(t * SCALE, d) + heavy
            result = max(result, min(a, b))
    return result


def ordinary():
    cases = {}
    remaining = 3505 * UNIT
    for j, q in enumerate(P):
        bit = 1 << j
        tested = ALL ^ (bit - 1)
        rest = tested ^ bit
        x = initial(tested)
        lo = 3505 * UNIT if q == 7 else 3470 * UNIT
        assert remaining >= lo
        for _ in range(24):
            x = improve(tested, x, lo, x, 1001 if q == 7 else 211)
        center = q * sum(x[s] for s in range(ALL + 1) if s & bit)
        heavy = q * sum(x[s] for s in range(ALL + 1) if s & bit and s.bit_count() >= 3)
        exterior = [0 if s & bit else ceildiv(q * x[s], q - 1)
                    for s in range(ALL + 1)]

        def excess(c, q=q, lo=lo):
            return (3 * (q * lo - c)) // (q - 1) - SCALE

        if q == 7:
            assert excess(center) >= 0
            c1 = start(center - q * x[bit], heavy, 1)
            c2 = start(center - q * x[bit], heavy, 2)
            assert excess(c1) >= 170 * UNIT
            assert excess(c2) >= 340 * UNIT
            cases["Y7a"] = (rest, 2, 2, 1, 170, exterior)
            cases["Y7b"] = (rest, 3, 3, 1, 340, exterior)
        else:
            assert excess(center) >= 280 * UNIT
            if rest.bit_count() >= 2:
                cases["Y" + str(q)] = (rest, 2, 3, 1, 280, exterior)
        assert heavy % q == 0
        remaining -= heavy // q
    assert remaining >= 3470 * UNIT
    return cases


# First interval, name, excluded-mask bits, maximum active count, group cap,
# and threshold in 1/10000. Rows are selected by the largest applicable start.
W_ROWS = (
    (0, "Wa", 3, 3, 1, 310),
    (648, "Wb", 3, 4, 2, 376),
    (657, "Wc1", 3, 5, 2, 388),
    (667, "Wc2", 3, 5, 2, 400),
    (677, "Wc3", 3, 5, 2, 413),
    (687, "Wc4", 3, 5, 2, 425),
    (696, "Wc5", 3, 5, 2, 438),
)
U_ROWS = (
    (0, "Ua", 7, 3, 1, 200),
    (686, "Ub", 3, 3, 1, 290),
    (691, "Uc", 1, 3, 1, 365),
    (696, "Ud", 2, 3, 1, 440),
)


def scenarios():
    cases = ordinary()
    for _, name, excluded, high, size, threshold in W_ROWS + U_ROWS:
        cases[name] = (ALL ^ excluded, 2, high, size, threshold, [0] * (ALL + 1))

    def select(rows, i):
        return max((start, name) for start, name, *_ in rows if start <= i)[1]

    def record(name, mass):
        out = cases[name][-1]
        for s, v in enumerate(mass):
            out[s] = max(out[s], v)

    bins = Counter()
    for i in range(701):
        result = interval(i)
        if result is None:
            continue
        x, u = result
        hi = 5 * (i + 1) * UNIT
        name = select(W_ROWS, i)
        assert required(hi, sum(u)) >= cases[name][4] * UNIT, i
        bins[name] += 1
        record(name, [ceildiv(2 * a + b, 3) for a, b in zip(x, u)])

        def drop(s, name=name):
            if s & 3 or s.bit_count() < 2:
                return False
            return s.bit_count() > 2 or name == "Wa" or (name == "Wb" and not s & 4)

        eta = sum(v for s, v in enumerate(u) if drop(s))
        cap = 3505 * UNIT if i >= 667 else BOUND
        top = hi + 2 * cap - SCALE + eta
        if required(hi, sum(u)) >= top:
            continue
        name = select(U_ROWS, i)
        allowed, _, _, _, threshold, _ = cases[name]
        assert 15 * i - 10000 >= threshold, i
        deleted = sum(v for s, v in enumerate(u) if s.bit_count() > 1
                      or not subset(s, allowed))
        assert required(hi, BOUND + deleted) >= top, i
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
    "A": ((1, 1, 1), 3, ((1, 1, 0), (1, 1, 1))),
    "B": ((2, 2, 1), 3, ((2, 0, 0), (2, 1, 0), (2, 2, 0), (2, 1, 1), (2, 2, 1))),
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
        for tags in product(*[range(4) if allowed & (1 << j) else (3,) for j in range(len(P))]):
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
            ratio = excess * 10000 / threshold
            assert ratio <= 1, (name, label, groups, ratio)
            worst = max(worst, ratio)
            checks += 1
        assert checks > 0
        print("Cover", name, len(W), "weights", checks, "checks, worst ratio", worst)


def constants():
    """Exact comparisons for Sections 2 to 4, 7 and 8."""
    t = F(6, 17)
    assert 28*t - 9 == F(15, 17)
    assert 27/(1-F(19, 100)) == F(100, 3)
    assert (3+F(100, 3))/2 == F(109, 6)
    assert F(19, 100)*4*F(100, 3) == F(76, 3)
    assert 36-F(4, 3)*F(76, 3) == 36*F(5, 81)
    assert F(37*81, 36*5)/(F(19, 25)-F(3, 4)) == 1665
    assert t - F(109, 6)*F(1665, 20000000) > F(3505, 10000)
    assert 1 - F(2, 3) * F(19, 25) == F(37, 75)
    assert 1 + 36*F(1, 75) == F(37, 25)
    for d in (17, 23):
        c = prod(F(p - 1, p) for p in P if p != d)/d
        assert c > 2*(F(d+1, 3*d)-F(3470, 10000))
        if d == 17:
            assert c > 2*(t - F(667, 2000))
            rho = c - 2*(t - F(3505, 10000))
            assert rho > F(34, 1000) and F(37, 25)*2*t < 31*rho
    assert (1 + F(31, 36))/(1 - F(31, 36)) <= 14
    assert required(0, SCALE) > 0


def classify():
    """All six-point sum-free sets modulo seventeen."""
    for a in combinations(range(17), 6):
        differences = {(x - y) % 17 for x in a for y in a}
        if set(a).isdisjoint(differences):
            assert any({u * x % 17 for x in range(6, 12)} == set(a)
                       for u in range(1, 17))


if __name__ == "__main__":
    constants()
    classify()
    covers()
