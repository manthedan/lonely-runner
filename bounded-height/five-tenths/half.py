"""Projection lower bounds with at most F M + (M-1)/2 missing sums."""

from functools import lru_cache
from itertools import product
from pathlib import Path

from digits import compress, direct, multiply, residual, top


@lru_cache(None)
def endings(x, y, d, mode, p, g):
    single = p < 0
    start = (frozenset([((1, 0, 0), 0, int(not single))]), 0)
    states = [start]
    index = {start: 0}
    edges = {}
    for i, (terms, carry) in enumerate(states):
        for m in range(5):
            a, b, z = (residual(k, m) for k in (x, y, d))
            w = 0 if single else 4 - residual(p, m)
            t = 0 if single else residual(g, m)
            todo = set()
            for poly, r, s in terms:
                data = multiply(poly, 2, w, 0 if mode else z) + (0,) * 15
                for j in range(5):
                    vector = (data[j], data[j + 5], data[j + 10])
                    if any(vector):
                        left = (a - j + r - (z if mode == 1 else 0)) // 5
                        right = (b + t - 2 - w + j + s - (0 if mode == 1 else z)) // 5
                        todo.add((vector, left, right))
            key = (compress(todo), (2 - m + carry) // 5)
            if key not in index:
                index[key] = len(states)
                states.append(key)
            edges[i, m] = index[key]
    final = set()
    # Take M divisible by 25. Append the highest two digits of floor(Ms).
    for i in range(len(states)):
        for h in range(13):
            j = edges[edges[i, h % 5], h // 5]
            if states[j][1] == 0:
                final.add(states[j][0])
    assert final
    return final


@lru_cache(None)
def threshold(f, x, y, d, mode, p, g):
    w = 0 if p < 0 else 4 - top(p)
    z = top(d)
    bounds = [-100] * 5
    for terms in endings(x, y, d % 2, mode, -1 if p < 0 else p % 2, g):
        local = [100] * 5
        for poly, r, s in terms:
            q = multiply(poly, f, w, 0 if mode else z)
            for j, coefficient in enumerate(q):
                if coefficient:
                    a = j + (z if mode == 1 else 0) - r
                    b = f + w + (0 if mode == 1 else z) - j - s
                    for i in range(max(a, 0), 5):
                        local[i] = min(local[i], b)
        bounds = list(map(max, bounds, local))
    return bounds


def bound(f, x, y, mode, p=-1, g=-1):
    # Mode 0 tests differences, 1 doubles with X first, 2 with Y first.
    if not x or not y or not p or not g:
        return 0
    limit = (10, x, y)[mode]
    for d in range(limit, 0, -1):
        b = threshold(f, x % 2, y % 2, d, mode, p, g % 2)[top(x)]
        assert b > -100
        if top(y) + (top(g) if g > 0 else 0) >= b:
            return d
    return 0


def write_direct(path, first, second):
    with Path(path).open("w") as out:
        for higher, f in zip(map(int, first), map(int, second)):
            for a, b in product(range(11), repeat=2):
                u, d = direct(higher, f, a, b)
                if f != 5:
                    u = max(u, bound(f, a, b, 1))
                    d = max(d, bound(f, a, b, 0))
                print(u, d, file=out)


def write_fold(path):
    with Path(path).open("w") as out:
        for p, g, right, a, b in product(
            range(11), range(11), (1, 0), range(11), range(11)
        ):
            x, y = (a, b) if right else (b, a)
            print(bound(2, x, y, 2 - right, p, g), bound(2, x, y, 0, p, g), file=out)
