"""Finite checks for the two transfers and the exponent inequalities."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import floor, gcd, prod


@cache
def phi(q):
    return sum(gcd(n, q) == 1 for n in range(q))


def trials():
    """Singleton and nesting. Include the band m=0 and heterogeneous rates."""
    tests = certain = ratios = 0
    for length in range(1, 6):
        for w in product((F(1, 4), F(1, 2), F(3, 4), F(1)), repeat=length):
            if sum(w) < 1:
                continue
            m = floor(sum(w)).bit_length() - 1
            rates = tuple(v / 2**m for v in w)
            if m == 0 and any(r > F(1, 2) for r in rates) and w != (F(1),):
                continue
            prob = sum(
                r * prod(1 - t for j, t in enumerate(rates) if i != j)
                for i, r in enumerate(rates)
            )
            assert prob >= F(1, 60)
            tests += 1
            certain += prob == 1
            for k in range(1, 4):
                for u, v in zip(rates, w):
                    smaller = v / 2 ** (m + k)
                    assert min(smaller, u) / u == F(1, 2**k)
                    ratios += 1
    print("singleton, certain, nested", tests, certain, ratios)


def gates():
    records = nkeys = repeated = adjusted = rounds = after = 0
    for primes in ((2, 3), (5, 7), (11, 13)):
        counts = Counter()
        for x in range(1, 420):
            for c in range(1, x + 1):
                if x % c:
                    continue
                for p in primes:
                    if x % p or (x // c) % p == 0:
                        continue
                    l = (x // p).bit_length() - 1

                    for v in (1, 2, 3, 5, 7):
                        if (x // c) % v:
                            continue
                        b = v * (c // p)
                        assert b and (x // p) % b == 0
                        assert phi(b) * x <= 4 * phi(c) * v * 2**l
                        records += 1
                        counts[b, l] += 1
                        adjusted += v > 1
                        for r in (2, 3, 5, 7, 11, 13):
                            if r == p or c % r:
                                continue
                            assert b // v // r == (c // r) // p
                            assert phi(b // v // r) * (r - 1) <= phi(b // v)
                            after += 1
        nkeys += len(counts)
        repeated += sum(value >= 2 for value in counts.values())
        for b, l in counts:
            for q in (2, 3, 5, 7, 11, 13):
                if b % q:
                    continue
                assert phi(b // q) * (q - 1) <= phi(b)
                rounds += 1
    print(
        "records, keys, repeated, adjusted, divisions, two steps",
        records,
        nkeys,
        repeated,
        adjusted,
        rounds,
        after,
    )


def displacement(a, b):
    x, n = a
    y, m = b
    return (x * m - y * n) // gcd(x, y)


def changes():
    digits = branches = increases = broad = full = lost = alternatives = 0
    for p, e in product((2, 3, 5, 7), range(3)):
        m = p**e
        # The digit i and the uniform translator j in (6).
        for u, v, w in ((1, p + 1, 2 * p + 1), (p + 1, 1, p), (1, 2 * p + 1, p * p)):
            labels = (m * u, m * v, m * w)
            for i, n in product(range(p), (-1, 1, 2)):
                old = tuple(
                    (x, p * (n + k) - i * (x // m)) for k, x in enumerate(labels)
                )
                assert [
                    j
                    for j in range(p)
                    if all((a + j * (x // m)) % p == 0 for x, a in old)
                ] == [i]
                digits += 1

                for j in range(m):
                    new = tuple(
                        (x, (a + i * (x // m)) // p + j * (x // m)) for x, a in old
                    )
                    for a, b in combinations(range(3), 2):
                        assert displacement(old[a], old[b]) == p * displacement(
                            new[a], new[b]
                        )
                    for (x, a), (_, b) in zip(old, new):
                        if gcd(x, b) % p and gcd(x, a) % (p * p):
                            assert gcd(x, a) // gcd(x, b) in (1, p)
                            assert gcd(x, a) % gcd(x, b) == 0
                            increases += gcd(x, a) > gcd(x, b)
                    branches += 1
            # The minimum-level translator in (7).
            for a in (1, p + 1, -1):
                for x in labels:
                    bad = 0
                    for j in range(m):
                        b = p * a + j * (x // m)
                        if e > 0:
                            assert (
                                sum((b - r * (x // m)) % p == 0 for r in range(p)) == 1
                                if (x // m) % p
                                else b % p == 0
                            )
                        else:
                            if x % p:
                                assert sum((b - r * x) % p == 0 for r in range(p)) == 1
                        good = gcd(x, b) == gcd(x, a) * (1 if (x // m) % p else p)
                        bad += not good
                        if good:
                            full += int(bool((x // m) % p))
                            lost += int(not ((x // m) % p))
                            if (x // m) % p == 0:
                                assert (
                                    F(b // p, x // p).denominator
                                    == F(a, x).denominator // p
                                )
                        broad += 1
                    assert p * bad <= m

        # Complete branch count for (6). A midpoint in the 1/(pm) grid
        # belongs to exactly m images counted with multiplicity.
        occupied = Counter(
            (i + j * p + k) % (p * m)
            for i in range(p)
            for j in range(m)
            for k in range(m)
        )
        assert len(occupied) == p * m and set(occupied.values()) == {m}
        if e:
            for c, d in product((1, p + 1, 2 * p + 1), repeat=2):
                for i, j in combinations(range(p), 2):
                    assert F(p, m) * (F(p, c) - i) != F(p, m) * (F(2 * p, d) - j)
                    alternatives += 1
    print(
        "changes, branches, increased, broad, full, lower, alternatives",
        digits,
        branches,
        increases,
        broad,
        full,
        lost,
        alternatives,
    )


def margins():
    tests = saturated = early = late = 0
    for i, j in product(range(1, 51), range(1, 8)):
        a = F(i, 100)
        k = 1 - 2 * a + F(j, 20)
        delta = min(a, k - 1 + 2 * a) / 4
        eps = delta / 1001
        for m in [a - eps, 1 - a + eps] + [F(v, 100) for v in range(i, 101 - i)]:
            theta = min(1, 2 - 2 * m) - eps
            tau = 1 - theta + delta
            assert theta > 0 and theta < 1 and 2 * m - 3 + theta < -1
            assert m - tau > 2 * delta and k - tau > 2 * delta
            assert m + 2 * theta - 1 > 3 * delta
            first = m - theta - tau + 2 * (1 - tau) - 1 + eps
            second = -tau + 2 * eps
            threshold = m - 2 * tau - 3 * eps
            assert max(first, second) < threshold
            tests += 1
            saturated += m == 1 - a + eps
            early += theta == 1 - eps
            late += first > second
    print(
        "margins, upper, first branch, mean term larger", tests, saturated, early, late
    )


if __name__ == "__main__":
    trials()
    gates()
    changes()
    margins()
