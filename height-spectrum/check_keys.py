"""Count the effect of deleting a common prime within a residue class."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd


def norm2(freqs):
    return sum(v * v for v in freqs.values())


def checks():
    settings = defaultdict(list)
    primes = (2, 3, 5, 7)
    products = list(combinations(primes, 2))
    assignments = defaultdict(set)
    for x, y, p in product(
        (29, 31, 37, 41, 43, 47), range(1, 61), (11, 13, 17, 19, 23)
    ):
        if gcd(x, y) > 1:
            continue
        # At most two possibilities for the small factors, given x,y,p.
        for j in (0, 1):
            q, r = products[(x * p + y + j) % len(products)]
            w = p * q * r
            assignments[x, y, p].add(w)
            k = y * pow(w, -1, x) % x
            settings[x, k].append((y, w, p, q, r))
    assert max(map(len, assignments.values())) == 2
    old_counts = Counter()
    new_counts = Counter()
    lifts = Counter()
    reduced_keys = set()
    pairs = nonzero = shared = retained = 0
    for (x, k), items in settings.items():
        for (y, w, p, q, r), (z, t, a, b, c) in combinations(items, 2):
            v, s = divmod(t * y - w * z, x)
            assert not s
            pairs += 1
            if not v:
                continue
            nonzero += 1
            d = gcd(w, t)
            assert v % d == 0
            shared += d > 1
            retained += d == 1
        # Choose one prime per original key and keep its settings.
        u = max(primes, key=lambda v: sum(w % v == 0 for y, w, p, q, r in items))
        for y, w, p, q, r in items:
            if w % u:
                continue
            e = w // u
            assert p > 7 and e % p == 0
            assert w in assignments[x, y, p]
            new_key = (x, y * pow(e, -1, x) % x)
            assert new_key == (x, u * k % x)
            old_counts[x, k] += 1
            lifts[x, y, e] += 1
            if (x, y, e) not in reduced_keys:
                reduced_keys.add((x, y, e))
                new_counts[new_key] += 1
    lift = max(lifts.values())
    assert lift <= 2
    assert norm2(old_counts) <= lift * lift * norm2(new_counts)
    assert shared and retained and lift == 2
    print(
        "keys, pairs, nonzero, shared, coprime",
        len(settings),
        pairs,
        nonzero,
        shared,
        retained,
    )
    print(
        "settings, reduced, max lift", sum(old_counts.values()), len(reduced_keys), lift
    )
    print("second moments", norm2(old_counts), norm2(new_counts))


if __name__ == "__main__":
    checks()
