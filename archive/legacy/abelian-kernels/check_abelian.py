"""Finite tests of character covers, exchange growth and abelian kernels."""

from itertools import combinations, combinations_with_replacement, product
from math import gcd, lcm


def dual(sizes):
    exp = lcm(*sizes)
    marks = list(product(*(range(s) for s in sizes)))

    def zero(x, y):
        return sum(a * b * (exp // s) for a, b, s in zip(x, y, sizes)) % exp == 0

    annihilator = {
        x: sum(1 << k for k, y in enumerate(marks) if zero(x, y)) for x in marks[1:]
    }
    full = (1 << len(marks)) - 1

    def order(x):
        return lcm(*(s // gcd(a, s) for a, s in zip(x, sizes)))

    pairs = triples = covers = 0
    for a, b in combinations(annihilator, 2):
        pairs += 1
        assert annihilator[a] | annihilator[b] != full
    for a, b, c in combinations(annihilator, 3):
        triples += 1
        if annihilator[a] | annihilator[b] | annihilator[c] == full:
            covers += 1
            assert order(a) == order(b) == order(c) == 2
            assert all((x + y + z) % s == 0 for x, y, z, s in zip(a, b, c, sizes))
    return pairs, triples, covers


def growth(sizes):
    group = list(product(*(range(s) for s in sizes)))

    def add(x, y):
        return tuple((a + b) % s for a, b, s in zip(x, y, sizes))

    sets = steps = 0
    for k in range(1, min(len(group), 6)):
        for extra in combinations(group[1:], k - 1):
            S = {group[0], *extra}
            T = set()
            sets += 1
            for x in group:
                delta = {add(a, x) for a in S}
                if len(S | delta) == k:
                    T.add(x)
                steps += 1
            assert T <= S and k % len(T) == 0
            assert all(add(x, y) in T for x, y in product(T, repeat=2))
    return sets, steps


def search(n, r, sizes):
    # Here n is a prime power. Test lists spanning modulo the prime.
    # Choose an ordered basis among its terms and use the lifts as generators.
    marks = list(product(*(range(s) for s in sizes)))
    idx = {x: i for i, x in enumerate(marks)}
    q = len(marks)
    sums = [
        [idx[tuple((a + b) % s for a, b, s in zip(x, y, sizes))] for y in marks]
        for x in marks
    ]
    vectors = list(product(range(n), repeat=r))
    positions = {x: i for i, x in enumerate(vectors)}
    cells = list(product(range(len(vectors)), range(q)))
    start = sum(1 << (q * positions[x]) for x in product(range(2), repeat=r) if any(x))
    target = (1 << q) - 1
    types = states = edges = 0
    best = [-1] * q
    for carry in combinations_with_replacement(range(q), r):
        types += 1
        translations = []
        for i, a in cells[1:]:
            trans = []
            for j, b in cells:
                raw = [x + y for x, y in zip(vectors[i], vectors[j])]
                vector = tuple(t % n for t in raw)
                mark = sums[a][b]
                for u, t in zip(carry, raw):
                    if t >= n:
                        mark = sums[mark][u]
                trans.append(1 << (q * positions[vector] + mark))
            translations.append(trans)
        current = {start}
        depth = r
        while current:
            states += len(current)
            following = set()
            for S in current:
                assert S & 1 == 0
                k = (S & target).bit_count()
                for m in range(k, q):
                    best[m] = max(depth, best[m])
                terms = [i for i in range(1, len(cells)) if S >> i & 1]
                for trans in translations:
                    val = S | trans[0]
                    for i in terms:
                        val |= trans[i]
                    edges += 1
                    if val & 1 == 0:
                        assert val > S
                        following.add(val)
            current = following
            depth += 1
    print(
        "n, r, kernel, carry lists, states, extensions, maxima",
        n,
        r,
        sizes,
        types,
        states,
        edges,
        best,
        flush=True,
    )
    for m, length in enumerate(best, start=1):
        assert length <= (r - 1) * (n - 1) + m * n - 1
    if sizes == (2, 2):
        assert best[-1] == (r + 2) * n - r
    return types, states, edges


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions")
    groups = [
        (2, 2),
        (2, 4),
        (2, 6),
        (2, 8),
        (2, 10),
        (3, 3),
        (3, 6),
        (4, 4),
        (5, 5),
        (2, 2, 2),
        (2, 2, 4),
        (2, 2, 6),
        (2, 2, 2, 2),
        (3, 3, 3),
        (2, 2, 2, 2, 2),
    ]
    tests = [dual(x) for x in groups]
    print(
        "dual pairs, triples, covers",
        *(sum(column) for column in zip(*tests)),
        flush=True,
    )
    tests = [growth(x) for x in [(2, 2), (2, 4), (3, 3), (2, 2, 2), (2, 2, 4), (4, 4)]]
    print(
        "optional sets and shifts", *(sum(column) for column in zip(*tests)), flush=True
    )
    tests = [
        search(*args)
        for args in [(2, 3, (2, 2)), (2, 2, (2, 2, 2)), (2, 2, (2, 4)), (3, 2, (2, 2))]
    ]
    print("totals", *(sum(column) for column in zip(*tests)))
