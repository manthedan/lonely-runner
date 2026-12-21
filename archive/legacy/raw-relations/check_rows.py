"""Finite checks of the row argument and auxiliary-prime construction."""

from collections import Counter, defaultdict
from itertools import permutations
from math import gcd


def sample(h):
    primes = [p for p in range(31, 141) if all(p % d for d in range(2, p))]
    speeds = [p * (1 + i % 3) for i, p in enumerate(primes)]
    assert all(max(x, y) > 2 * h * gcd(x, y) for x, y in permutations(speeds, 2))
    records = []
    coeffs = [i for i in range(-h, h + 1) if i]
    for x, y, z in permutations(speeds, 3):
        choices = []
        for b in coeffs:
            for c in coeffs:
                a, r = divmod(-b * y - c * z, x)
                if r == 0 and 0 < a <= h and gcd(a, b, c) == 1:
                    choices.append((a, b, c))
        if choices:
            a, b, c = min(choices, key=lambda v: (max(map(abs, v)), v))
            records.append((x, y, z, a, b, c))
    return records


def test(rows):
    hist = Counter()
    valid = Counter()
    pairs = Counter()
    degrees = Counter((x, z, b) for x, y, z, a, b, c in rows)
    Jset = defaultdict(set)
    table = defaultdict(list)
    aux = [2, 3, 5, 7, 11]
    for x, y, z, a, b, c in rows:
        table[x, y, c].append((z, a, b))
        for p in aux:
            if gcd(p, b * c * x) == 1:
                valid[p] += 1
                hist[p, x, y, c, a * pow(b, -1, p) % p] += 1

    common = 0
    count = 0
    forced = 0
    mult = Counter()
    recovered = set()

    # Project in the ordering of (6).
    for (x, y, c), options in table.items():
        J = gcd(x, y)
        for (z, a, b), (w, d, e) in permutations(options, 2):
            count += 1
            det = a * e - d * b
            assert w != z and det
            A, r = divmod(J * det, c)
            assert r == 0 and A * x + J * e * z == J * b * w
            common += int(det % c != 0)
            key = (x, z, w, A, J * e, -J * b)
            mult[key] += 1
            Jset[key].add(J)
            lookup = (key, J, y)
            assert lookup not in recovered
            recovered.add(lookup)
            for p in aux:
                if gcd(p, b * c * e * x) == 1 and det % p == 0:
                    forced += 1
                    pairs[p] += 1
                    content = gcd(A, J * e, J * b)
                    assert (A // content) % p == 0 and J * b * e % p != 0

    for key, t in mult.items():
        x, z, _, _, _, B = key
        assert t <= sum(degrees[x, z, -B // J] for J in Jset[key])
    for p in aux:
        total = sum(t * t for key, t in hist.items() if key[0] == p)
        assert total == pairs[p] + valid[p]
        assert total * len(table) * p >= valid[p] ** 2
    assert common and forced and max(mult.values()) > 1
    print("records", len(rows), "rows", len(table), "ordered pairs", count)
    print("nonintegral before gcd", common, "forced prime incidences", forced)
    print("images", len(mult), "largest multiplicity", max(mult.values()))


if __name__ == "__main__":
    test(sample(10))
