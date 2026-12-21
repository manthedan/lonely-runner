"""Exact finite checks for independent prime shifts."""

from itertools import product
from math import gcd, prod


def descent():
    steps = odd = total = 0
    for t in range(2, 101):
        j = t
        while j:
            assert j >= 2
            step = 3 if j % 2 else 2
            odd += int(step == 3)
            j -= step
            steps += 1
        total += 1
    print("block chains, steps, eighths", total, steps, odd)


def nested():
    # The nested coupling on two independent bits, two bands and
    # three nonempty sets of prime flags. Test Cauchy on each part separately.
    total = comparisons = matched = 0
    uniform = range(4)
    for entries in product((0, 1, 2), repeat=4):
        for flags in product((1, 2, 3), repeat=4):
            # 0 discarded, 1 early, 2 late.
            bands = entries
            # Project early over both bits and late over one bit.
            counts = [[0, 0] for _ in uniform]
            direct = 0
            for x in uniform:
                for y in uniform:
                    if not bands[x] or not bands[y] or bands[x] > bands[y]:
                        continue
                    if bands[x] == 2 and x // 2 != y // 2:
                        continue
                    mult = bands[x]
                    direct += mult * (flags[x] & flags[y]).bit_count()
            for z in uniform:
                for x in uniform:
                    b = bands[x]
                    if not b or (b == 2 and x // 2 != z // 2):
                        continue
                    counts[z][b - 1] += b

            squared = 0
            for z in uniform:
                for selected in ((1,), (2,), (1, 2)):
                    flagcount = [0, 0]
                    n = sum(counts[z][b - 1] for b in selected)
                    for x in uniform:
                        b = bands[x]
                        if b not in selected or (b == 2 and x // 2 != z // 2):
                            continue
                        for flag in (0, 1):
                            if flags[x] & (1 << flag):
                                flagcount[flag] += b
                    q = sum(c * c for c in flagcount)
                    assert 2 * q >= n * n
                    squared += q
                    comparisons += 1
            assert squared == 8 * direct
            total += 1
            matched += int(direct > 0)
    print("nested pairs, inequalities, nonempty", total, comparisons, matched)


def boundary():
    ps = (2, 3, 5)
    vertices = range(1 << len(ps))
    weights = [
        prod(p - 1 if not v & (1 << j) else 1 for j, p in enumerate(ps))
        for v in vertices
    ]
    mass = prod(ps)
    assert sum(weights) == mass
    events = successes = cuts = equalities = 0
    for a in range(1 << len(vertices)):
        active = [v for v in vertices if a & (1 << v)]
        if any(v & w not in active for v in active for w in vertices):
            continue
        events += 1
        for b in range(1 << len(active)):
            good = {v for i, v in enumerate(active) if b & (1 << i)}
            u = sum(weights[v] for v in good)
            w = sum(weights[v] for v in active) - u
            rhs = 0

            for v in active:
                for j, p in enumerate(ps):
                    v1 = v | 1 << j
                    if v1 in active and (v in good) != (v1 in good):
                        rhs += weights[v] * (mass // p)
                        cuts += 1
            assert u * w <= rhs
            equalities += int(u * w == rhs and u * w > 0)
            successes += 1
    print(
        "decreasing sets, event splits, cuts, sharp",
        events,
        successes,
        cuts,
        equalities,
    )


def anchors():
    def ordp(p, n):
        assert n
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        return a

    systems = marked = lost = activated = low = paired = 0
    for z, x, y in product((4, 6, 9, 12, 18, 30, 60), repeat=3):
        if len({x, y, z}) < 3:
            continue
        for nx, nz in product(range(2, 7), repeat=2):
            j = (x * nz - z * nx) // gcd(x, z)
            if not j:
                continue
            primes = [
                p
                for p in (2, 3, 5)
                if z % p == 0 and ordp(p, x) >= ordp(p, z) and j % p != 0
            ]
            if not primes:
                continue
            free = [p for p in primes if ordp(p, y) >= ordp(p, z)]
            g = prod(p ** ordp(p, z) for p in primes)
            seen = set()
            for a in range(g):
                x1 = nx + x // g * a
                z1 = nz + z // g * a
                assert (x * z1 - z * x1) // gcd(x, z) == j
                state = tuple(z1 % (p ** ordp(p, z)) for p in primes)
                assert state not in seen
                seen.add(state)
                paired += 1
                for p in primes:
                    if z1 % p == 0:
                        assert x1 % p != 0
                        activated += 1
                        if p not in free:
                            for ny in (1, 2, 3):
                                assert (y * z1 - z * ny) // gcd(y, z) % p == 0
                                lost += 1

            assert len(seen) == g
            systems += 1
            choices = []
            for p in primes:
                m = p ** ordp(p, z)
                choices.append(
                    [(a, b) for a in range(m) for b in range(0, m, p) if a % p]
                )
            for values in product(*choices):
                marked += 1
                den = {}
                for bits in range(1 << len(primes)):
                    content = gcd(nz, z // g)
                    residues = tuple(t[(bits >> i) & 1] for i, t in enumerate(values))
                    assert residues in seen
                    for p, res in zip(primes, residues):
                        content *= gcd(res, p ** ordp(p, z))
                    den[bits] = z // content
                for bits, d in den.items():
                    for i in range(len(primes)):
                        assert d % den[bits | 1 << i] == 0
                    zero = bits
                    for i, p in enumerate(primes):
                        if p not in free:
                            zero &= ~(1 << i)
                    assert den[zero] % d == 0
                    low += int(zero != bits)
    print(
        "pairs, residues, actives, splits, marks, extra zero",
        systems,
        paired,
        activated,
        lost,
        marked,
        low,
    )


if __name__ == "__main__":
    descent()
    nested()
    boundary()
    anchors()
