"""Exact certificate for the bound 8/23. Run python3 -IB check.py from this directory."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, gcd, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Do not disable assertions")

P = (7, 13, 19, 23, 29, 31, 37, 41, 43)
ALL = (1 << len(P)) - 1
SCALE = 10**9 * prod(P)
UNIT = SCALE // 10000
BOUND = 8 * (SCALE // 23)
HIGH = 3450 * UNIT
R = 2 * 3 * 5 * 11 * 17
SHORT = tuple(d for d in range(2, 3001) if gcd(d, R) == 1)


def ceildiv(a, b):
    return (a + b - 1) // b


@cache
def indices(mask):
    return tuple(i for i in range(len(P)) if mask & (1 << i))


@cache
def measure(zero, nonzero):
    """Mass with these enforced zero and nonzero digits, no other restrictions."""
    assert not zero & nonzero
    return (SCALE // prod(P[j] for j in indices(zero | nonzero))
            * prod(P[j] - 1 for j in indices(nonzero)))


@cache
def profile(tested, cutoff):
    """Fixed integer constants for each set of tested primes."""
    masks = tuple(s for s in range(ALL + 1) if s & tested == s)
    data = {}
    for s in masks:
        denom = measure(0, s)
        subgroup = measure(s, 0)
        short, fast = [], []
        for d in SHORT:
            if d >= cutoff:
                break
            nonzero = sum(1 << j for j in indices(tested ^ s) if d % P[j])
            factor = measure(s, nonzero)
            short.append((d, factor))
            # Small indices needing a separate check for b <= 2/5.
            if 5 * (factor * cutoff - subgroup * d) > (subgroup - factor) * d * cutoff:
                fast.append((d, factor))
        data[s] = (denom, subgroup, short, fast)
    return masks, data


def initial(tested):
    return [measure(s, tested ^ s) if s & tested == s else 0 for s in range(ALL + 1)]


def improve(tested, target, lower, source, cutoff=601):
    """Given density > lower/SCALE, use differences to cap each target mask."""
    masks, data = profile(tested, cutoff)
    subsums = source.copy()
    for j in indices(tested):
        p = 1 << j
        for s in masks:
            if s & p:
                subsums[s] += subsums[s ^ p]
    new = target.copy()
    for s in masks:
        denom, subgroup, short, fast = data[s]
        a = lower - subsums[tested] + subsums[tested ^ s]
        if a <= 0:
            continue
        if 2 * a >= denom:
            new[s] = 0
            continue
        upper = ceildiv(subgroup * ((cutoff + 1) * denom - 2 * cutoff * a), cutoff * denom)
        for d, factor in (fast if 5 * a <= 2 * denom else short):
            v = (d - 1 - 2 * (d * a // denom)) * factor
            if v > d * upper:
                upper = ceildiv(v, d)
        new[s] = min(new[s], upper)
    return new


def start(rest, nonempty, loss, second, cutoff):
    """Kneser inside the central subgroup, allowing the recorded losses."""
    used = nonempty + 2 * loss if second else 2 * nonempty + loss
    result = max(nonempty, loss, ceildiv((cutoff + 1) * SCALE + cutoff * used, 3 * cutoff))
    for d in SHORT:
        if d >= cutoff:
            break
        free = sum(1 << j for j in indices(rest) if d % P[j])
        factor = measure(0, free)
        for s in range(1, d + 1):
            a = ceildiv(s * factor, d) + nonempty
            t = (d + 1 - s) // 2 if second else d + 1 - 2 * s
            b = ceildiv(t * SCALE, d) + loss
            result = max(result, min(a, b))
    return result


def bad(rest, excess):
    """Allowed central shifts if the exterior density is just below 1/3."""
    assert -4000 * excess < 17 * SCALE
    delta = F(max(0, -excess), SCALE)
    b = (1 - delta) / 3
    value = 4 * delta / b
    for j in indices(rest):
        p = P[j]
        value += (4 * b * delta) / (p * (b - F(1, p))**2)
    return ceildiv(value.numerator * SCALE, value.denominator)


def ordinary():
    cases = {}
    lo = HIGH
    tested = ALL
    for j in (1, 2, 3, 4, 5, 6, 7, 8, 0):
        bit = 1 << j
        q = P[j]
        rest = tested ^ bit
        cutoff = 3001 if q == 13 else 601
        x = initial(tested)
        for _ in range(24):
            x = improve(tested, x, lo, x, cutoff)
        center = q * sum(x[s] for s in range(ALL + 1) if s & bit)
        heavy = q * sum(x[s] for s in range(ALL + 1) if s & bit and s.bit_count() >= 3)
        nonempty = center - q * x[bit]
        exterior = [0 if s & bit else ceildiv(q * x[s], q - 1)
                    for s in range(ALL + 1)]

        def excess(c, q=q, lo=lo):
            return (3 * (q * lo - c)) // (q - 1) - SCALE

        if q == 13:
            loss = heavy + bad(rest, excess(center))
            assert excess(start(rest, nonempty, loss, False, cutoff)) >= 0
        else:
            assert excess(center) >= 0
        for active, threshold in ((2, 84), (3, 198)):
            if rest.bit_count() < active:
                continue
            c = start(rest, nonempty, heavy, active == 3, cutoff)
            assert excess(c) >= threshold * UNIT, (q, active, excess(c) // UNIT)
            cases["Y" + str(q) + "." + str(active)] = (rest, active, active, 1, threshold, exterior)
        assert heavy % q == 0
        lo -= heavy // q
        tested = rest
        print("After", q, "lower bound", lo // UNIT, "in units of 1/10000")
    assert lo >= 3410 * UNIT and not tested
    return cases


def unit_cap(lo, x):
    """Use X minus its unit subset to bound U as a whole."""
    units = lo - sum(x[1:])
    if units <= 0:
        return SCALE
    best = SCALE + ceildiv(SCALE, 601) - lo - units
    for d, factor in profile(ALL, 601)[1][0][2]:
        occupied = 1 + d * lo // SCALE + d * units // factor
        best = max(best, SCALE - occupied * SCALE // d)
    return best


def required(hi, upper):
    """Lower bound on e from violation of (S) and w=1+e-2x."""
    left = 39 * (SCALE // 46) - upper
    return max(2 * left // 23, (100 * left + 24 * (SCALE - BOUND - 2 * hi)) // 1126)


def interval(i):
    """X density in (i/2000,(i+1)/2000], assuming violation of (S)."""
    lo, hi = 5 * i * UNIT, 5 * (i + 1) * UNIT
    x = u = initial(ALL)
    for _ in range(24):
        upper = min(sum(u), unit_cap(lo, x))
        e = required(hi, upper)
        w = SCALE + e - 2 * hi
        if sum(x) <= lo or upper <= w:
            return None
        nx = improve(ALL, x, w, u)
        nu = improve(ALL, u, lo, x)
        nx = [min(a, b) for a, b in zip(nx, nu)]
        if nx == x and nu == u:
            break
        x, u = nx, nu
    return x, u, min(sum(u), unit_cap(lo, x))


# First interval, name, excluded-mask bits, maximum active count, group cap,
# and threshold in 1/10000. Select the row with largest applicable start.
W_ROWS = (
    (0, "Wa", 3, 3, 1, 300),
    (650, "Wb", 3, 5, 2, 292),
)
U_ROWS = (
    (673, "Ua", 15, 3, 1, 80),
    (674, "Ub", 7, 3, 1, 110),
    (677, "Uc", 3, 3, 1, 155),
    (680, "Ud", 1, 3, 1, 200),
    (685, "Ue", 2, 3, 1, 275),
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
    assert required(0, SCALE) >= 0
    for i in range(690):
        result = interval(i)
        if result is None:
            continue
        x, u, upper = result
        hi = 5 * (i + 1) * UNIT
        name = select(W_ROWS, i)
        assert required(hi, upper) >= cases[name][4] * UNIT, i
        bins[name] += 1
        record(name, [ceildiv(2 * a + b, 3) for a, b in zip(x, u)])

        def drop(s, name=name):
            if s & 3 or s.bit_count() < 2:
                return False
            return s.bit_count() > 2 or name == "Wa" or not s & 12

        eta = sum(v for s, v in enumerate(u) if drop(s))
        weak = hi + 2 * BOUND - SCALE + eta
        if required(hi, upper) >= weak:
            continue
        assert i >= 640
        if i < 668:
            assert required(hi, BOUND + 2 * (SCALE // 23)) >= weak, i
        top = hi + 2 * HIGH - SCALE + eta
        if required(hi, upper) >= top:
            continue
        name = select(U_ROWS, i)
        allowed, _, _, _, threshold, _ = cases[name]
        assert 15 * i - 10000 >= threshold, i
        deleted = sum(v for s, v in enumerate(u) if s.bit_count() > 1 or s & ~allowed)
        assert required(hi, BOUND + deleted) >= top, i
        bins[name] += 1
        record(name, x)
    print("Intervals reaching each test", dict(bins))
    return cases


SHAPES = (
    ((0, 0),),
    ((0, 0), (-1, 0)),
    ((0, 0), (-1, 0), (-2, 0), (-1, 1), (0, 1)),
    ((0, 0), (-1, 0), (0, 1)),
    ((0, 0), (-1, 0), (0, 1), (1, 2), (1, 1)),
    ((0, 0), (-1, 0), (-1, 1), (0, 1), (1, 1)),
    ((0, 0), (-1, 0), (-1, 1), (0, 2), (0, 1)),
    ((0, 0), (1, 1)),
    ((0, 0), (1, 1), (0, 1)),
    ((0, 0), (1, 1), (2, 2), (1, 2), (0, 1)),
    ((0, 0), (1, 1), (1, 2), (0, 2), (0, 1)),
    ((0, 0), (0, 1)),
)
DEN = 10**9
# Sizes and windows. Negative entries denote exact residues modulo their absolute value.
TEMPLATES = {
    "A": ((1, 1, 1), (4, 4, 4)),
    "B": ((2, 2, 1), (4, 4, 4)),
    "C": ((1, 1, 1), (-7, 9, 9)),
    "D": ((1, 1, 1), (-7, -19, -23)),
}


def subsets(w, n):
    return tuple(frozenset(t) for k in range(n + 1) for t in combinations(w, k))


def points(name):
    g, K = TEMPLATES[name]
    return product(*(subsets(range(-k, k + 1) if k > 0 else range(-k), m)
                     for m, k in zip(g, K)))


@cache
def shape(name, i):
    """Linear images at successive vertices and the explicit anchor windows."""
    _, K = TEMPLATES[name]
    V = tuple((y, -x, x - y) for x, y in SHAPES[i])
    windows = []
    for k, col in zip(K, zip(*V)):
        assert max(col) - min(col) <= abs(k)
        windows.append(range(-k - min(col), k + 1 - max(col)) if k > 0 else range(-k))
    return V, windows


def valid(name, i, anchor):
    g, K = TEMPLATES[name]
    V, windows = shape(name, i)
    for a, w, n in zip(anchor, windows, g):
        if not a.issubset(w) or len(a) > n:
            return False
    if len(V) > 1:
        for u, v in zip(V, V[1:] + V[:1]):
            for j, (a, k) in enumerate(zip(anchor, K)):
                if u[j] == v[j]:
                    t = -u[j] if k > 0 else (-u[j]) % (-k)
                    assert t in windows[j]
                    if t in a:
                        return False
    return True


def incidences(name, point):
    K = TEMPLATES[name][1]
    for i in range(len(SHAPES)):
        V, windows = shape(name, i)
        for v in V:
            anchor = tuple(frozenset((x - u) if k > 0 else (x - u) % (-k)
                                     for x in d if k < 0 or x - u in w)
                           for d, u, w, k in zip(point, v, windows, K))
            yield i, anchor
    flags = sum(1 << j for j, d in enumerate(point) if 0 in d)
    if flags:
        yield -1, flags


def key(name, index, anchor):
    if index == -1:
        return anchor
    _, windows = shape(name, index)
    return tuple((len(w), len(a)) for a, w in zip(anchor, windows))


@cache
def count(ps, width, size):
    """Number of residue tuples hitting exactly one prescribed set of size 'size'."""
    assert all(width <= p for p in ps)
    return sum((-1)**j * comb(size, j) * prod(p - width + size - j for p in ps)
               for j in range(size + 1))


def assignments(cases):
    result = defaultdict(list)
    for label, (allowed, lo, hi, size, threshold, mass) in cases.items():
        for tags in product(*[range(4) if allowed & (1 << j) else (3,) for j in range(len(P))]):
            groups = tuple(tuple(p for p, t in zip(P, tags) if t == k) for k in range(3))
            ty = tuple(map(len, groups))
            if not lo <= sum(ty) <= hi or max(ty) > size:
                continue
            if tuple(sorted(groups, key=lambda g: (-len(g), g))) != groups:
                continue
            if ty[0] == 2:
                name = "B"
            elif groups[:2] == ((7,), (19,)) and groups[2] in ((), (23,)):
                name = "D"
            elif groups[0] == (7,):
                name = "C"
            else:
                name = "A"
            g, K = TEMPLATES[name]
            for h, k, m in zip(groups, K, g):
                assert len(h) <= m
                if k < 0:
                    assert h in ((), (-k,))
                else:
                    assert all(p >= 2 * k + 1 for p in h)
            flags = [0] * 8
            for s, v in enumerate(mass):
                z = sum(1 << t for t in {tags[j] for j in indices(s)} if t < 3)
                flags[z] += v
            result[name].append((groups, tuple(flags), threshold, label))
    return result


def charge(k, groups, flags):
    if isinstance(k, int):
        return flags[k]
    return (SCALE // prod(prod(h) for h in groups) *
            prod(count(h, w, a) for h, (w, a) in zip(groups, k)))


def covers():
    steps = {(1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (-1, -1)}
    for S in SHAPES:
        assert len(S) in (1, 2, 3, 5)
        if len(S) > 1:
            for (i, j), (k, l) in zip(S, S[1:] + S[:1]):
                assert (k - i, l - j) in steps
    tests = assignments(scenarios())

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
            cost = 2 if i >= 0 and len(SHAPES[i]) == 5 else 1
            costs[key(name, i, a)] += cost * w
        worst = F(0)
        checks = 0
        for groups, flags, threshold, label in tests[name]:
            cost = sum(charge(k, groups, flags) * w for k, w in costs.items())
            excess = F(3 * cost, SCALE * DEN) - 1
            ratio = excess * 10000 / threshold
            assert ratio <= 1, (name, label, groups, ratio)
            worst = max(worst, ratio)
            checks += 1
        assert checks > 0
        print("Cover", name, len(W), "weights", checks, "checks, worst ratio", worst)


def constants():
    """Cross-check the rational comparisons in Sections 2 to 4 and 8."""
    t = F(8, 23)
    assert prod((2, 3, 5, 11, 17)) == 5610
    assert F(69, 2) / (1-F(6, 25)) == F(1725, 38)
    assert (3+F(1725, 38))/2 <= 25
    assert F(69, 2)*F(4, 3) == 46
    assert (1 - 4*F(6, 25))*46 == F(46, 25)
    assert F(47*25*200, 46) <= 5110
    assert t - F(25*5110, 10**8) > F(345, 1000)
    c = prod(F(p - 1, p) for p in P if p != 23)/23
    assert c > 2*(t-F(668, 2000)) and c > t-F(640, 2000)
    rho = c - 2*(t-F(345, 1000))
    assert rho > F(225, 10000)
    assert 1-F(2,3)*F(151,200) == F(149,300)
    assert 1-F(2*149,300) == F(1,150)
    assert 1+F(46,150) == F(196,150) and F(196,150)*2*t < 41*rho
    assert (1+F(41,46))/(1-F(41,46)) <= 18
    assert t+F(69,2)*(t-F(1,3)) == F(39,46)
    assert required(0, SCALE) > 0
    assert [d for d in range(1, 44) if gcd(d, R) == 1 and d % 3 == 2] == [23, 29, 41]


def classify():
    """Check full masks and all eight-point sum-free sets modulo twenty-three."""
    for d in (23, 29, 41):
        c = measure(0, ALL ^ (1 << P.index(d)))
        assert c > 2 * (((d + 1) // 3) * SCALE - d * 3410 * UNIT)
        if d > 23:
            assert ((d + 1) // 3) * SCALE < d * HIGH
    for a in combinations(range(23), 8):
        occupied = set(a)
        if all((x + y) % 23 not in occupied for x in a for y in a):
            assert any({u * x % 23 for x in range(8, 16)} == occupied
                       for u in range(1, 23))


if __name__ == "__main__":
    constants()
    classify()
    covers()
