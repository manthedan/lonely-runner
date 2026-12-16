"""Integer replay for five unit sums in progression, with the fourteen bin rules."""
from gzip import open as gzip_open
from itertools import product
from pathlib import Path

SITES = range(-2, 3)
DELTAS = range(-1, 2)
LABELS = range(-4, 5)
ROLES = range(2)
MODES = range(4)
ARCS = ((2, 2), (2, 0), (2, 1), (0, 1), (0, 3), (0, 4),
        (1, 3), (1, 4), (1, 1), (1, 0), (3, 0), (3, 2))


def check_arcs():
    def step(i):
        return int(i >= 7) + 2*int(i < 4 or i >= 11)

    arcs = set()
    reach = set()
    for i in range(14):
        for j in (2*i, 2*i+1) if i < 7 else (26-2*i, 27-2*i):
            reach.add(j)
            arcs.add((step(i), step(j)))
            if j >= 12:
                arcs.add((step(i), 4))
    assert reach == set(range(14))
    assert len(arcs) == len(ARCS) and set(ARCS) == arcs


def slots(o, delta):
    """Return (source kind, source offset, child kind, child offset).

    The two source kinds represent 2a and b-a. Child kinds are A' and B'.
    """
    out = []
    o %= 2
    sign = 1 - 2*o
    for i in SITES:
        h = sign*2*i + delta
        if h in SITES:
            out.append((0, i, o, h))
    for j in LABELS:
        h = sign*j + delta
        if h in SITES:
            out.append((1, j, 1-o, h))
    return out


def replay(p, e, sums, weights, filename):
    phases = range(p)
    with gzip_open(filename, "rt") as source:
        numbers = iter(map(int, source.read().split()))
    den = next(numbers)
    assert den > 0
    d = {(r, i): next(numbers) for r, i in product(phases, LABELS)}
    assert min(d.values()) >= 0
    for t in phases:
        mass = sum(v for (r, i), v in d.items() if (e-2*r-i) % p == t)
        assert mass == den*weights[t]

    gradients = {}
    for (o, s), r in product(ARCS, phases):
        gradients[o, s, r] = [next(numbers) for _ in range(256)]

    resources = {}
    monotone = 0
    for r, o, delta in product(phases, MODES, DELTAS):
        n = len(slots(o, delta))
        values = [next(numbers) for _ in range(1 << n)]
        assert min(values) >= 0
        for mask, cost in enumerate(values):
            for i in range(n):
                if mask & (1 << i):
                    assert cost >= values[mask ^ (1 << i)]
                    monotone += 1
        resources[r, o, delta] = values
    assert next(numbers, None) is None

    checks = 0
    for r, word in product(phases, range(1024)):
        present = {(role, i) for role, i in product(ROLES, SITES)
                   if (word >> (role*5+i+2)) & 1}
        forced = set()
        for i, j in product(SITES, repeat=2):
            if (0, i) not in present or (1, j) not in present:
                continue
            if (r+i) % p == (e-r-j) % p == 0:
                continue
            if i-j in sums:
                forced.update(((0, i), (1, i+j)))
        terminal = sum(d[r, j] for kind, j in forced if kind == 1)
        parent, child = [0, 0, 0, 0, terminal], [0]*4
        for o, delta in product(MODES, DELTAS):
            a, b = 0, 0
            for bit, (kind, i, role, j) in enumerate(slots(o, delta)):
                if (kind, i) in forced or (o >= 2 and kind == 0 and (0, i) in present):
                    a |= 1 << bit
                if (role, j) not in present:
                    b |= 1 << bit
            parent[o] += resources[r, o, delta][a]
            # Invert phase r = 2t-delta (left) or e-2t-delta (right).
            t = ((r+delta if o % 2 == 0 else e-r-delta) * pow(2, -1, p)) % p
            child[o] += resources[t, o, delta][b]

        def section(start, present=present):
            return sum(1 << (4*role+i) for role, i in product(ROLES, range(4))
                       if (role, start+i) in present)

        before, after = section(-2), section(-1)
        local = den*(weights[r]*(((0, 0) in present) - 1) +
                     weights[(e-r) % p]*((1, 0) in present))
        for o, j in ARCS:
            extra = (gradients[o, j, r][before] -
                     gradients[o, j, (r+1) % p][after])
            assert child[o] + local + extra <= parent[j]
            checks += 1
    print(f"Prime {p}, center {e}. Verified {monotone} monotonicity tests and {checks} inequalities.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    check_arcs()
    replay(7, 3, range(-2, 3), (39,) + (23,)*6, Path(__file__).with_name("certificate.gz"))
