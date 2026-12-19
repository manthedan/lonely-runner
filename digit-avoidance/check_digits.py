"""Check finite arithmetic in the prime-by-prime avoidance argument."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import ceil, floor, gcd, lcm, prod
from random import Random

rng = Random(19261219)
checks = Counter()


def factors(n):
    return [
        p for p in range(2, n + 1) if n % p == 0 and all(p % d for d in range(2, p))
    ]


def primary(n, p):
    h = 1
    while n % p == 0:
        h *= p
        n //= p
    return h


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def row_projection(row, moduli):
    values = [F(a, b) for a, b in zip(row, moduli, strict=True)]
    q = lcm(*(x.denominator for x in values))
    w = tuple(int(q * x) for x in values)
    assert gcd(q, *w) == 1
    return w, q


def center_key(w, m):
    # Normalize the augmented row up to sign and content.
    v = (*w, m)
    first = next(x for x in v if x)
    g = gcd(*v)
    return tuple(x // (g if first > 0 else -g) for x in v)


def entries(x, projected, windows, N):
    out = []
    for (w, q), (a, b) in zip(projected, windows, strict=True):
        value = dot(w, x)
        rows = list(range(ceil(value - F(q * b, N)), floor(value - F(q * a, N)) + 1))
        assert len(rows) <= ceil(F(q * (b - a), N))
        out.append(rows)
        checks["multiple-residue lists"] += len(rows) > 1
    return out


def noncoincident(entries_i, entries_j):
    return sum(int(x != y) for x in entries_i for y in entries_j)


def check_point(x, moduli, projected, windows, N, primes):
    modsize = prod(moduli)
    lifts = list(product(*(range(m) for m in moduli)))
    rows = entries(x, projected, windows, N)
    events = []
    keys = []
    for (w, q), ms in zip(projected, rows, strict=True):
        masks = {}
        for m in ms:
            mask = frozenset(i for i, z in enumerate(lifts) if (dot(w, z) + m) % q == 0)
            assert len(mask) * q == modsize
            masks[center_key(w, m)] = mask
        events.append(frozenset().union(*masks.values()))
        assert len(events[-1]) * q == len(ms) * modsize
        keys.append(masks)
    for p in primes:
        current = [
            i for i, (_, q) in enumerate(projected) if q > 1 and primary(q, p) == q
        ]
        future = [i for i, (_, q) in enumerate(projected) if q > 1 and i not in current]
        if not current:
            continue
        union = frozenset().union(*(events[i] for i in current))
        r = F(len(union), modsize)
        maxima = {}
        for i in current:
            for key, mask in keys[i].items():
                if key in maxima:
                    checks["nested coincidences"] += 1
                    assert mask <= maxima[key] or mask >= maxima[key]
                if key not in maxima or mask > maxima[key]:
                    maxima[key] = mask
        assert frozenset().union(*maxima.values()) == union
        internal = sum(
            F(noncoincident(keys[i], keys[j]), projected[i][1] * projected[j][1])
            for i, j in combinations(current, 2)
        )
        assert prod(1 - F(len(events[i]), modsize) for i in current) <= 1 - r + internal
        checks["internal steps"] += 1
        for i in future:
            actual = F(len(events[i]), modsize) * r - F(len(events[i] & union), modsize)
            if projected[i][1] % p:
                assert actual == 0
                checks["independent steps"] += 1
            else:
                bill = sum(
                    F(
                        noncoincident(keys[i], keys[j]),
                        projected[i][1] * projected[j][1],
                    )
                    for j in current
                )
                assert actual <= bill
                checks["future steps"] += 1
                checks["positive future costs"] += actual > 0
    for i, j in combinations(range(len(projected)), 2):
        if (
            dot(projected[i][0], x) == dot(projected[j][0], x)
            and projected[i] == projected[j]
            and windows[i] == windows[j]
        ):
            assert events[i] == events[j]
    no_all = modsize - len(frozenset().union(*events))
    core_miss = all(
        not ev for ev, (_, q) in zip(events, projected, strict=True) if q == 1
    )
    return F(no_all, modsize), int(core_miss), keys


def scalar_cells(Q, rows, N, windows):
    projected = [row_projection((v,), (Q,)) for v in rows]
    primes = factors(Q)
    cut = {F(0), F(1)}
    for ((w,), q), ends in zip(projected, windows, strict=True):
        for m, b in product(range(w), ends):
            cut.add(((m + F(q * b, N)) / w) % 1)
    bill = Counter()
    miss = core = F(0)
    for lo, hi in pairwise(sorted(cut)):
        pm, pc, keys = check_point(
            ((lo + hi) / 2,), (Q,), projected, windows, N, primes
        )
        checks["scalar cells"] += 1
        miss += (hi - lo) * pm
        core += (hi - lo) * pc
        for i, j in combinations(range(len(rows)), 2):
            bill[i, j] += (hi - lo) * noncoincident(keys[i], keys[j])
    for i, j in combinations(range(len(rows)), 2):
        cost = bill[i, j] / (projected[i][1] * projected[j][1])
        assert cost <= F(
            4 * max(map(abs, windows[i])) * max(map(abs, windows[j])), N**2
        )
        checks["integrated charges"] += 1
    # Test (4) with the upper bound 7/5 on future coefficients in (2).
    # Compare geometric means by clearing all rational powers.
    assert core > 0
    for order in [primes, list(reversed(primes))]:
        outside = [i for i, (_, q) in enumerate(projected) if q > 1]
        which = {
            i: next(j for j, p in enumerate(order) if projected[i][1] % p == 0)
            for i in outside
        }
        allowance = F(0)
        for i, j in combinations(outside, 2):
            if which[i] > which[j]:
                i, j = j, i
            weight = F(4 * max(map(abs, windows[i])) * max(map(abs, windows[j])), N**2)
            if which[i] == which[j]:
                allowance += weight
            elif projected[i][1] % order[which[j]] == 0:
                allowance += F(7, 5) * weight
        powers = []
        for i in outside:
            d = primary(projected[i][1], order[which[i]])
            length = F(windows[i][1] - windows[i][0], N)
            rho = F(ceil(d * length), d)
            assert rho <= F(1, 2)
            powers.append((1 - rho, length / (core * rho)))
        scale = lcm(*(h.denominator for _, h in powers))
        if miss + allowance < core:
            assert ((miss + allowance) / core) ** scale >= prod(
                base ** int(scale * h) for base, h in powers
            )
            checks["geometric comparisons"] += 1
        else:
            checks["trivial comparisons"] += 1


def run():
    for Q in [2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 20, 24, 30, 36, 42, 60]:
        for N in [7, 13, 24]:
            speeds = sorted({Q, 2 * Q, 1, 2, 3, 4, *(Q // p for p in factors(Q))})
            windows = [(-1, 1) for _ in speeds]
            scalar_cells(Q, speeds, N, windows)
            windows = [rng.choice([(-2, 1), (-1, 0), (-1, 2), (0, 1)]) for _ in speeds]
            scalar_cells(Q, speeds, max(N, 13), windows)
    for moduli in [(4, 6), (8, 9), (6, 12), (10, 15), (4, 3, 6), (2, 5, 8)]:
        dim = len(moduli)
        N = 13
        for _ in range(36):
            row = tuple(rng.randint(1, 7) for _ in range(dim))
            vectors = [row, tuple(2 * x for x in row), tuple(-x for x in row)]
            for p in factors(prod(moduli)):
                vectors.append(tuple(m // gcd(m, p) for m in moduli))
            vectors.extend(
                tuple(rng.randint(1, 7) for _ in range(dim)) for _ in range(4)
            )
            projected = [row_projection(v, moduli) for v in vectors]
            windows = [(-2, 2) for _ in vectors]
            x = tuple(F(rng.randrange(1, 100), 101) for _ in range(dim))
            for t in [x, tuple(F(1, 997) for _ in range(dim))]:
                check_point(t, moduli, projected, windows, N, factors(prod(moduli)))
                checks["higher-dimensional points"] += 1
    assert checks["nested coincidences"] > 0 and checks["positive future costs"] > 0
    for name, n in sorted(checks.items()):
        print(f"{name}: {n}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    run()
