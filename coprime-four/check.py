"""Exact verification of the four-prime argument. Run python3 -IB check.py."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Do not disable assertions")


# The first four admissible primes and the thresholds in thousandths.
ROWS = {
    11: ((7, 11, 13, 17), (46, 62, 76, 87)),
    17: ((7, 13, 17, 19), (23, 36, 47, 56)),
    23: ((7, 13, 19, 23), (11, 24, 34, 41)),
    29: ((7, 13, 19, 29), (3, 17, 26, 32)),
}


def check_masks():
    masks = [frozenset(s) for k in range(1, 5) for s in combinations(range(4), k)]
    for ell, (P, levels) in ROWS.items():
        T = F(ell + 1, 3 * ell)
        order = {s: prod(P[j] for j in s) for s in masks}
        nonzero = {s: prod(1 - F(1, P[j]) for j in s) for s in masks}
        forbidden = [2, 3] + [p for p in (5, 11, 17, 23) if p < ell]
        short = [d for d in range(2, 102) if all(d % p for p in forbidden)]
        w = {s: F(1) for s in masks}
        for _ in range(12):
            updated = {}
            for s in masks:
                lower = (T - sum(w[t] / order[t] for t in masks if t & s)) / nonzero[s]
                if lower <= 0:
                    updated[s] = w[s]
                    continue
                # In a short period of index d at least floor(d*lower)+1
                # cosets are occupied. For longer periods use 1/d <= 1/102.
                cap = max(F(d - 1 - 2 * (d * lower // 1), d) for d in short)
                cap = max(cap, 1 + F(1, 102) - 2 * lower)
                updated[s] = min(w[s], max(T, cap))
            w = updated

        def mass(delete, w=w, P=P, order=order):
            return sum(w[s] * P[0] / order[s] for s in masks
                       if 0 in s and delete(s - {0}))

        c = mass(lambda s: True)
        assert c >= T
        thresholds = [F(1, ell) - 3 * (c - T) / (P[0] - 1)]
        for delete in (lambda s: 2 in s or 3 in s,
                       lambda s: 3 in s or {1, 2} <= s,
                       lambda s: len(s) >= 2):
            thresholds.append(F(1, ell) - 3 * mass(delete) / (P[0] - 1))
        assert all(z >= F(t, 1000) for z, t in zip(thresholds, levels))
        print("Mask thresholds", ell, [z * 100000 // 1 for z in thresholds],
              "in units of 1/100000, rounded down")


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
STAR = 9
SCALE = 10**7
TEMPLATES = {"A": (0, 1, 2), "B": (0, 0, 1), "C": (0, 0, 0)}


def corners(name):
    # A zero in a triple of primes denotes infinity.
    for P, (t0, t1, t2, t3) in ROWS.values():
        if name == "A":
            yield (0, 0, 0), F(t0, 1000)
            yield (P[1], 0, 0), F(t0, 1000)
            yield (P[1], P[2], 0), F(t1, 1000)
            yield P[1:], F(t2, 1000)
        elif name == "B":
            for ps in permutations(P[1:]):
                yield ps, F(t3, 1000)
        else:
            yield (P[1], P[2], 0), F(t3, 1000)
            yield P[1:], F(t3, 1000)


def tests(name):
    for base, threshold in corners(name):
        for ps in product(*[(p, 0) if p else (0,) for p in base]):
            yield ps, threshold


@cache
def shape(name, index):
    """Linear images at successive vertices, then the explicit anchor windows."""
    tags = TEMPLATES[name]
    V = tuple(tuple((j, i, i - j)[t] for t in tags) for i, j in SHAPES[index])
    windows = []
    for col in zip(*V):
        assert max(col) - min(col) <= 2
        windows.append(range(-3 - min(col), 4 - max(col)))
    return V, windows


def valid(name, index, anchor):
    V, windows = shape(name, index)
    for a, w in zip(anchor, windows):
        if a not in w and a != STAR:
            return False
    if len(V) > 1:
        for u, v in zip(V, V[1:] + V[:1]):
            for k, a in enumerate(anchor):
                if u[k] == v[k]:
                    assert -u[k] in windows[k]
                    if a == -u[k]:
                        return False
    return True


def points(name):
    return product((*range(-3, 4), STAR), repeat=3)


def incidences(name, point):
    for index in range(len(SHAPES)):
        V, windows = shape(name, index)
        for v in V:
            anchor = tuple(d - u if d != STAR and d - u in w else STAR
                           for d, u, w in zip(point, v, windows))
            yield index, anchor


def charge(name, index, a, ps):
    # The bound for one shape times the number of its anchors,
    # out of prod(p or 1 for p in ps).
    V, windows = shape(name, index)
    cost = max(1, len(V) // 2)
    for y, p, w in zip(a, ps, windows):
        if p:
            assert len(w) <= p
            if y == STAR:
                cost *= p - len(w)
        elif y != STAR:
            return 0
    return cost


def covers():
    steps = {(1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (-1, -1)}
    for S in SHAPES:
        if len(S) > 1:
            for (i, j), (k, l) in zip(S, S[1:] + S[:1]):
                assert (k - i, l - j) in steps
    weights = {name: {} for name in TEMPLATES}
    for line in Path(__file__).with_name("covers.dat").read_text().splitlines():
        name, *data = line.split()
        index, a, b, c, w = map(int, data)
        anchor = (a, b, c)
        assert 0 <= index < len(SHAPES) and valid(name, index, anchor)
        assert w > 0 and (index, anchor) not in weights[name]
        weights[name][index, anchor] = w
    for name, W in weights.items():
        for point in points(name):
            assert sum(W.get(key, 0) for key in incidences(name, point)) >= SCALE
        worst = F(0)
        for ps, threshold in tests(name):
            cost = sum(charge(name, i, a, ps) * w for (i, a), w in W.items())
            excess = F(3 * cost, SCALE * prod(p or 1 for p in ps)) - 1
            assert excess <= threshold, (name, ps, excess, threshold)
            worst = max(worst, excess / threshold)
        print("Cover", name, len(W), "largest ratio", worst)


if __name__ == "__main__":
    check_masks()
    covers()
