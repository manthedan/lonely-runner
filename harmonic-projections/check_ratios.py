"""Exact finite checks for multipliers and integer dilations."""

from collections import Counter
from itertools import combinations, product
from math import gcd, prod


def difference(a, b, m=1, n=1):
    return Counter(m * x - n * y for x in a for y in b)


def divisor_count(x):
    return sum(x % d == 0 for d in range(1, x + 1))


def norms_and_products():
    counts = [0, 0]
    family = list(combinations(range(1, 7), 3))
    ratios = [(m, n) for m, n in product(range(1, 7), repeat=2) if gcd(m, n) == 1]
    for a, b in product(family, repeat=2):
        aa = difference(a, a)
        bb = difference(b, b)
        costs = {}
        for m, n in ratios:
            diff = difference(a, b, m, n)
            energy = sum(v * v for v in diff.values())
            lifts = sum(aa[n * z] * bb[m * z] for z in range(1, 6))
            assert energy == len(a) * len(b) + 2 * lifts
            assert len(diff) * max(diff.values()) <= len(aa) * len(bb)
            assert energy <= max(diff.values()) * len(a) * len(b)
            assert difference(a, b, 2 * m, 2 * n) == Counter(
                {2 * z: v for z, v in diff.items()}
            )
            if max(m, n) <= 4:
                costs[m, n] = len(diff)
            counts[0] += 1
        for (m, n), (u, v) in product(costs, repeat=2):
            # (n/m)/(v/u) = r/s with products still unreduced
            r, s = n * u, m * v
            end = difference(a, a, s, r)
            assert len(end) * len(b) <= costs[m, n] * costs[u, v]
            assert sum(v0 * v0 for v0 in end.values()) * len(end) >= len(a) ** 4
            counts[1] += 1
    k = 4
    families = Counter()
    for seq in product(list(costs), repeat=k):
        r = prod(pair[1 - j % 2] for j, pair in enumerate(seq))
        s = prod(pair[j % 2] for j, pair in enumerate(seq))
        families[r, s] += 1
    for (r, s), count in families.items():
        assert count <= (divisor_count(r) * divisor_count(s)) ** k
    return [*counts, families.total(), len(families)]


def signed():
    tests = [0, 0, 0]
    family = [(1, 2, 4), (1, 3, 5), (1, 2, 5, 8), (3, 6, 9, 12)]
    coefficients = [*range(-4, 0), *range(1, 5)]
    for a, b in product(family, repeat=2):
        popular = []
        for m, n in product(coefficients, repeat=2):
            for c in list(range(-6, 0)) + list(range(1, 7)):
                u, v = abs(c) // gcd(m, c), abs(c) // gcd(n, c)
                left = Counter(m * x % abs(c) for x in a)
                right = Counter(-n * y % abs(c) for y in b)
                nu = sum((x - y) % u == 0 for x, y in product(a, repeat=2))
                nv = sum((x - y) % v == 0 for x, y in product(b, repeat=2))
                assert nu == sum(w * w for w in left.values())
                assert nv == sum(w * w for w in right.values())
                pairs = [(x, y) for x, y in product(a, b) if (m * x + n * y) % c == 0]
                assert len(pairs) ** 2 <= nu * nv
                assert all(gcd(m, c) <= gcd(n, c) * gcd(c, y) for _, y in pairs)
                tests[0] += 1
                triples = [
                    (x, y, -(m * x + n * y) // c)
                    for x, y in pairs
                    if 1 <= -(m * x + n * y) // c <= 6
                ]
                if len(triples) < 2:
                    continue
                popular.append((m, n, c))
                positions = [a, b, tuple(range(1, 7))]
                row = m, n, c
                for i, j in combinations(range(3), 2):
                    o = 3 - i - j
                    x, y = positions[i], positions[j]
                    sums = difference(x, y, row[i], -row[j])
                    bound = (
                        len(difference(x, x))
                        * len(difference(y, y))
                        * len(positions[o])
                    )
                    assert len(triples) * len(sums) <= bound
                    tests[1] += 1
        assert len(popular) ** 2 <= prod(
            len({(w[i], w[j]) for w in popular}) for i, j in combinations(range(3), 2)
        )
        tests[2] += 1
    return tests


def first_missing():
    tests = steps = deepest = 0
    for size in range(2, 5):
        for initial in combinations([-4, -3, -2, -1, 1, 2, 3, 4], size):
            for scale in (5, 8, 12):
                # All numerators are kept over the original denominator |initial[0]|.
                b = set(initial)
                j = 0
                while True:
                    delta = set(difference(b, b)) - {0}
                    available = {
                        q
                        for q in range(1, scale + 1)
                        if any(q * r in delta for r in delta)
                    }
                    assert 1 in available
                    tests += 1
                    if len(available) == scale:
                        break
                    q = min(set(range(1, scale + 1)) - available)
                    assert q >= 2 and q - 1 in available
                    new = {x + q * y for x, y in product(b, repeat=2)}
                    assert len(new) == len(b) ** 2
                    b = new
                    j += 1
                    deepest = max(deepest, j)
                    assert len(b) == size ** (2**j)
                    assert max(map(abs, b)) <= max(map(abs, initial)) * (scale + 1) ** j
                    assert j < 8
                    steps += 1
    return tests, steps, deepest


if __name__ == "__main__":
    print(
        "Energy lifts, products, paths, distinct product pairs:", *norms_and_products()
    )
    print("Signed residues, popular sums, projections:", *signed())
    print("Ratio sets, first missing steps, greatest depth:", *first_missing())
