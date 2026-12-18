"""Finite tests of the subspace dilation and enlargement argument."""

from itertools import product
from random import Random
from runpy import run_path

multiply = run_path("check_powers.py")["multiply"]


def representatives(p, d):
    return [v for v in product(range(p), repeat=d) if next((a for a in v if a), 0) == 1]


def chain(p, q, d, forms, f, h, first):
    a = list(h)
    w = {(0,) * d}
    killed = first
    rises = 0
    while True:
        assert killed not in w
        assert not multiply(f, killed, p, q)
        w = {
            tuple((i + m * j) % p for i, j in zip(v, killed, strict=True))
            for v in w
            for m in range(p)
        }
        r = rises + 1
        assert len(w) == p**r
        budget = sum(min(x, q // p) for x in a)
        f_new = f
        increments = [0] * len(a)
        killed = None
        # Pick a maximal surviving subproduct in this fixed order.
        for i, (v, n) in enumerate(zip(forms, a, strict=True)):
            if v in w:
                continue
            for _ in range(min(n, q // p)):
                nxt = multiply(f_new, v, p, q)
                if not nxt:
                    killed = v
                    break
                f_new = nxt
                increments[i] += 1
        assert sum(increments) <= budget
        if killed is None:
            wt = sum(n for v, n in zip(forms, a, strict=True) if v in w)
            assert (wt + r) % q == 0
            if r == d:
                assert wt == d * (q - 1)
            return rises
        a = [x + y for x, y in zip(a, increments, strict=True)]
        rises += 1
        f = f_new


def case(p, q, d, samples):
    forms = representatives(p, d)
    rng = Random(9717 + q)
    k = len(forms)
    if samples:
        powers = []
        for _ in range(samples):
            a = [0] * k
            for _ in range(q + int(rng.random() * (d * (q - 1) - q + 1))):
                a[int(rng.random() * k)] += 1
            powers.append(a)
    else:
        powers = product(range(q), repeat=k)

    n = 0
    counts = [0] * d
    for h in powers:
        n += 1
        f = {(0,) * d: 1}
        for v, m in zip(forms, h, strict=True):
            for _ in range(m):
                f = multiply(f, v, p, q)
        if f:
            for v in forms:
                if not multiply(f, v, p, q):
                    t = chain(p, q, d, forms, f, h, v)
                    counts[t] += 1
    return n, counts


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cases = [(2, 4, 3, 0), (2, 8, 3, 2200), (3, 9, 3, 700), (2, 4, 4, 1100)]
    total = hits = rises = depth = 0
    for args in cases:
        n, counts = case(*args)
        total += n
        hits += sum(counts)
        rises += sum(i * v for i, v in enumerate(counts))
        depth = max(depth, max((i for i, v in enumerate(counts) if v), default=0))
    assert depth >= 2
    print(
        f"{total:,} products, {hits:,} chains, {rises:,} enlargements, maximum {depth}"
    )
