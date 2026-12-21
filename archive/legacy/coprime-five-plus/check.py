"""Exact checker for the extension to six tested primes. Run python3 -IB check.py."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Do not disable assertions")


# Entry format: ell, P, thresholds in 10^-5 units, exact-mask caps in 10^-4 units.
ROWS = (
    (11, (7, 11, 13, 17, 19, 23), (2118, 3877, 5333, 8150, 9029, 9088, 9090),
     (3637, 3985, 4359, 4762, 4902)),
    (11, (11, 13, 17, 19, 23, 29), (5865, 6704, 7346, 8770, 9074, 9090, 9090),
     (4000, 4000, 4000, 4000, 4163)),
    (17, (7, 13, 17, 19, 23, 29), (273, 1762, 2875, 5274, 5848, 5881, 5882),
     (3810, 3993, 4286, 4417, 4762)),
    (17, (13, 17, 19, 23, 29, 31), (3747, 4266, 4731, 5703, 5874, 5882, 5882),
     (3824, 3824, 3824, 3824, 3908)),
    (23, (7, 13, 19, 23, 29), (209, 1664, 2631, 4026, 4336, 4347),
     (3847, 3987, 4286, 4286)),
    (23, (13, 19, 23, 29, 31), (2844, 3301, 3679, 4260, 4345, 4347),
     (3769, 3769, 3769, 3769)),
    (29, (7, 13, 19, 29, 31), (0, 934, 1930, 3156, 3438, 3448),
     (3883, 4103, 4286, 4286)),
    (29, (13, 19, 29, 31, 37), (2116, 2570, 2867, 3378, 3446, 3448),
     (3736, 3736, 3736, 3736)),
)


def initial_29(P, w, tau, small):
    """The stronger initial estimate for ell=29 when the least tested prime is seven."""
    T = F(10, 29)
    c0 = F(12, 29)
    assert P == (7, 13, 19, 29, 31)
    assert tau + F(1, 3) + F(1, 2500) < c0
    u = prod(1 - F(1, p) for p in P[3:])
    assert P[1] * P[2] * P[3] > 2500
    assert F(1, 3) + F(1, 100) < T
    assert tau + (F(1, 3) + F(1, 100)) * u < c0
    assert P[1] * P[2] > 100
    # At most one residual prime divides d if d<100.
    for X in product(*[(F(1, p), F(0)) for p in P[1:]]):
        z = sum(v * prod(X[i - 1] for i in J if i)
                for J, v in w.items() if 0 in J and len(J) > 1)
        slopes = [prod(1 - x for i, x in enumerate(X) if i != j) for j in range(4)]
        for d in small:
            if d >= 100:
                continue
            for s in range(1, d // 2 + 1):
                t = F(d + 1 - 2 * s, d)
                for j, slope in enumerate(slopes):
                    a = z + t * slope
                    assert a <= c0 or a + 6 * F(s, d) <= 7 * T, (d, s, X, j)


def check_masks():
    for ell, P, levels, rates in ROWS:
        m = len(P)
        masks = [frozenset(s) for k in range(1, m + 1)
                 for s in combinations(range(m), k)]
        T = F(ell + 1, 3 * ell)
        order = {s: prod(P[j] for j in s) for s in masks}
        nonzero = {s: prod(1 - F(1, P[j]) for j in s) for s in masks}
        forbidden = [2, 3] + [p for p in (5, 11, 17, 23) if p < ell]
        short = [d for d in range(2, 211) if all(d % p for p in forbidden)]
        w = {s: F(1) for s in masks}
        Q = F(P[0], P[0] - 1)
        hits = {s: [t for t in masks if t & s] for s in masks}
        for _ in range(15):
            masses = {t: w[t] / order[t] for t in masks}
            updated, outside = {}, {}
            for s in masks:
                lower = (T - sum(masses[t] for t in hits[s])) / nonzero[s]
                if lower <= 0:
                    updated[s] = w[s]
                    outside[s] = Q * w[s]
                    continue
                long = 1 + F(1, 211) - 2 * lower
                small = {d: F(d - 1 - 2 * (d * lower // 1), d) for d in short}
                cap = max(long, max(small.values()))
                updated[s] = min(w[s], max(T, cap))
                if P[0] == 7:
                    # When 7 does not divide d, seven-nonzero residues occupy
                    # exactly 6/7 of every coset. Used only if 0 is not in s.
                    outside[s] = max(Q * long, max(v if d % 7 else Q * v
                                                   for d, v in small.items()))
                else:
                    outside[s] = Q * updated[s]
            w = updated
        assert len(rates) == m - 1
        assert 0 <= min(levels) and min(rates) > 0
        for s in masks:
            if 0 not in s:
                assert outside[s] <= F(rates[len(s) - 1], 10000), (ell, P, s, outside[s])

        def mass(delete, w=w, P=P, order=order, masks=masks):
            return sum(w[s] * P[0] / order[s] for s in masks
                       if 0 in s and delete(s - {0}))

        c = mass(lambda s: True)
        assert c >= T
        thresholds = [F(1, ell) - 3 * (c - T) / (P[0] - 1)]
        if ell == 29 and P[0] == 7:
            initial_29(P, w, mass(bool), short)
            thresholds[0] = F(0)
        for delete in (lambda s: not s <= {1},
                       lambda s: not s <= {1, 2} or len(s) >= 2):
            thresholds.append(F(1, ell) - 3 * mass(delete) / (P[0] - 1))
        for j in range(2, m):
            thresholds.append(F(1, ell) - 3 * mass(lambda s, j=j: len(s) >= j) / (P[0] - 1))
        assert len(thresholds) == len(levels) and levels == tuple(sorted(levels))
        assert all(z >= F(t, 100000) for z, t in zip(thresholds, levels)), (ell, P, thresholds)
        print("Mask bounds", ell, P)


SHAPES = (
    ((0, 0),),
    ((0, 0), (0, 1)),
    ((0, 0), (1, 0)),
    ((0, 0), (1, 1)),
    ((0, 0), (0, 1), (1, 1)),
    ((0, 0), (1, 0), (1, 1)),
    ((0, 0), (0, 1), (0, 2), (1, 2), (1, 1)),
    ((0, 0), (0, 1), (1, 1), (2, 1), (1, 0)),
    ((0, 0), (0, 1), (1, 2), (1, 1), (1, 0)),
    ((0, 0), (0, 1), (1, 2), (2, 2), (1, 1)),
    ((0, 0), (1, 0), (2, 0), (2, 1), (1, 1)),
    ((0, 0), (1, 0), (2, 1), (2, 2), (1, 1)),
)
SCALE = 10**8
# Each template gives the maximum sizes, clipping radius and all assigned types.
TEMPLATES = {
    "Z": ((1, 1, 0), 5, ((1, 1, 0),)),
    "A": ((1, 1, 1), 3, ((1, 1, 1),)),
    "B": ((2, 2, 1), 2, ((2, 0, 0), (2, 1, 0), (2, 2, 0),
                            (2, 1, 1), (2, 2, 1))),
    "C": ((3, 2, 0), 2, ((3, 0, 0), (3, 1, 0), (3, 2, 0))),
    "D": ((3, 1, 1), 2, ((3, 1, 1),)),
    "E": ((4, 1, 0), 2, ((4, 1, 0),)),
    "F": ((5, 0, 0), 4, ((4, 0, 0), (5, 0, 0))),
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


def tests(name):
    """Each box is specified by three disjoint groups of indices and a remainder."""
    g, _K, types = TEMPLATES[name]
    for ell, P, levels, rates in ROWS:
        for ty in types:
            if sum(ty) >= len(P):
                continue
            assert all(t <= n for t, n in zip(ty, g))
            threshold = levels[sum(ty) - 1 if ty[0] == 1 else ty[0] + 1]
            seen = set()
            for tags in product(range(4), repeat=len(P) - 1):
                if tuple(tags.count(s) for s in range(3)) != ty:
                    continue
                # Inactive primes enter only the mask caps, a nondecreasing cost
                # in their reciprocal. Test them at their lower bounds.
                for ps in product(*[(p, 0) if t < 3 else (p,)
                                    for p, t in zip(P[1:], tags)]):
                    groups = tuple(tuple(p for p, t in zip(ps, tags) if p and t == s)
                                   for s in range(4))
                    if groups not in seen:
                        seen.add(groups)
                        yield groups, rates, threshold


@cache
def flags_cost(groups, rates):
    """Upper bounds, scaled by D times 10000, for the seven nonempty flag sets."""
    primes = [(p, i) for i, ps in enumerate(groups) for p in ps]
    D = prod(p for p, i in primes)
    cost = [0] * 8
    for size in range(1, len(primes) + 1):
        for mask in combinations(primes, size):
            flags = 0
            for _, i in mask:
                if i < 3:
                    flags |= 1 << i
            if flags:
                cost[flags] += (D // prod(p for p, i in mask)) * rates[size - 1]
    return cost


def charge(K, groups, rates):
    if isinstance(K, int):
        return flags_cost(groups, rates)[K]
    (w, a), (x, b), (y, c) = K
    return (10000 * prod(groups[3]) * count(groups[0], w, a)
            * count(groups[1], x, b) * count(groups[2], y, c))


def covers():
    steps = {(1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (-1, -1)}
    for S in SHAPES:
        if len(S) > 1:
            for (i, j), (k, l) in zip(S, S[1:] + S[:1]):
                assert (k - i, l - j) in steps
    all_types = {(a, b, c) for a, b, c in product(range(6), repeat=3)
                 if a >= b >= c and 2 <= a + b + c <= 5}
    assert all_types == {ty for _, _, types in TEMPLATES.values() for ty in types}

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
            assert sum(W.get(z, 0) for z in incidences(name, point)) >= SCALE
        costs = Counter()
        for (i, a), w in W.items():
            h = 1 if i == -1 else max(1, len(SHAPES[i]) // 2)
            costs[key(name, i, a)] += h * w
        worst = F(0)
        count_tests = 0
        for groups, rates, threshold in tests(name):
            cost = sum(charge(k, groups, rates) * w for k, w in costs.items())
            excess = F(3 * cost, SCALE * 10000 * prod(prod(g) for g in groups)) - 1
            ratio = excess * 100000 / threshold
            assert ratio <= 1, (name, groups, ratio)
            worst = max(worst, ratio)
            count_tests += 1
        assert count_tests > 0
        print("Cover", name, len(W), "weights", count_tests, "checks, worst ratio", worst)


if __name__ == "__main__":
    check_masks()
    covers()
