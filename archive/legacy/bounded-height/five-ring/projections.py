"""Digit calculations using the half-class bound on omissions."""

import sys
from functools import lru_cache
from itertools import product
from pathlib import Path

BASE = Path(__file__).resolve().parent
PAIRED = BASE.parent / "five-paired"


def common():
    sys.path.insert(0, str(PAIRED))
    import digits

    return digits


D = common()


@lru_cache(None)
def endings(x, y, d, mode, p, g):
    # Mode 0 tests differences. Modes 1,2 test doubles on X,Y.
    # For a single row set p = -1. The low omission digits are all two.
    single = p < 0
    start = (frozenset([((1, 0, 0), 0, int(not single))]), 0)
    states = [start]
    indices = {start: 0}
    edges, final = {}, set()
    for i, (terms, carry) in enumerate(states):
        for m in range(5):
            a, b, z = (D.residual(k, m) for k in (x, y, d))
            w = 0 if single else 4 - D.residual(p, m)
            t = 0 if single else D.residual(g, m)
            c = (2 - m + carry) // 5
            todo = set()
            for poly, r, s in terms:
                q = D.multiply(poly, 2, w, 0 if mode else z) + (0,) * 15
                for u in range(5):
                    v = (q[u], q[u + 5], q[u + 10])
                    if any(v):
                        left = (a - u + r - (z if mode == 1 else 0)) // 5
                        right = (b + t - 2 - w + u + s - (0 if mode == 1 else z)) // 5
                        todo.add((v, left, right))
            key = (D.compress(todo), c)
            if key not in indices:
                indices[key] = len(states)
                states.append(key)
            edges[i, m] = indices[key]
    for i in range(len(states)):
        for high in range(3):
            j = edges[i, high]
            if states[j][1] == 0:
                final.add((j, int(high > 0)))
    assert final
    return [(states[j][0], phase) for j, phase in sorted(final)]


@lru_cache(None)
def minimum_y(xbit, ybit, d, mode, p, gbit, f):
    # Return the strongest required top digit sum on Y and G
    # over all reachable lower-digit configurations at this offset.
    w = 0 if p < 0 else 4 - D.top(p)
    z = D.top(d)
    bounds = [[-100] * 5 for _ in range(2)]
    for terms, phase in endings(xbit, ybit, d % 2, mode, -1 if p < 0 else p % 2, gbit):
        local = [100] * 5
        for poly, r, s in terms:
            q = D.multiply(poly, f, w, 0 if mode else z)
            for j, coefficient in enumerate(q):
                if coefficient:
                    a = j + (z if mode == 1 else 0) - r
                    b = f + w + (0 if mode == 1 else z) - j - s
                    for i in range(max(a, 0), 5):
                        local[i] = min(local[i], b)
        bounds[phase] = list(map(max, bounds[phase], local))
    return bounds


@lru_cache(None)
def bound(x, y, mode, phase, f, p=-1, g=-1):
    if not x or not y or not p or not g or f == 5:
        return 0
    limit = (10, x, y)[mode]
    for d in range(limit, 0, -1):
        req = minimum_y(x % 2, y % 2, d, mode, p, g % 2, f)[phase][D.top(x)]
        assert req > -100
        if D.top(y) + (D.top(g) if g > 0 else 0) >= req:
            return d
    return 0


def tables(work, words):
    D.scalar()
    for phase in (0, 1):
        for first, second in words:
            with (work / f"{first}-{phase}.txt").open("w") as out:
                for h, f in zip(map(int, first), map(int, second)):
                    for x, y in product(range(11), repeat=2):
                        u, d = D.direct(h, f, x, y)
                        print(
                            max(u, bound(x, y, 1, phase, f)),
                            max(d, bound(x, y, 0, phase, f)),
                            file=out,
                        )
        with (work / f"fold-{phase}.txt").open("w") as out:
            for p, g, right, a, b in product(
                range(11), range(11), (1, 0), range(11), range(11)
            ):
                x, y = (a, b) if right else (b, a)
                print(
                    bound(x, y, 2 - right, phase, 3, p, g),
                    bound(x, y, 0, phase, 3, p, g),
                    file=out,
                )
    print("Reconstructed projection tables", flush=True)
