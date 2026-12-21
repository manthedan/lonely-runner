"""Exact finite illustrations of the arithmetic and incidence estimates."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def valuation(n, p):
    assert n > 0
    count = 0
    while n % p == 0:
        count += 1
        n //= p
    return count


def check_projection():
    count = 0
    primes = (2, 3, 5)
    m = prod(primes)
    for exponents in product(range(2), repeat=3):
        powers = [p**e for p, e in zip(primes, exponents)]
        q = prod(powers)
        for digits in product(*map(range, primes)):
            b = next(
                j
                for j in range(m)
                if all(
                    (j - d * (q // h)) % p == 0
                    for p, d, h in zip(primes, digits, powers)
                )
            )
            for v in range(q, 12 * q + 1, q):
                for n in range(m):
                    demands = all(
                        (n + j * (v // h)) % p == 0
                        for p, j, h in zip(primes, digits, powers)
                    )
                    assert demands == ((n + b * (v // q)) % m == 0)
                    count += 1
    return count


def displacement(first, second):
    v, n = first
    w, r = second
    return (v * r - w * n) // gcd(v, w)


def transport(k, q, j, points):
    return [(v, k * n + j * (v // q)) for v, n in points]


def clean(target, primes, levels):
    for p, e in zip(primes, levels):
        for v, n in target:
            if valuation(gcd(n, v), p) != int(valuation(v, p) > e):
                return False
        for pair in (target[:2], target[2:]):
            assert min(valuation(v // gcd(n, v), p) for v, n in pair) == e
    return True


def check_inverse(target, source, primes, levels, k, q, j):
    branches = 0
    recovered = 0
    for mask in product(range(2), repeat=2):
        d = prod(p**u for p, u in zip(primes, mask))
        sub = prod(p ** (u * e) for p, u, e in zip(primes, mask, levels))
        digit = (-j * pow(q // sub, -1, d)) % d
        good = 0
        for b in range(digit, d * sub, d):
            branches += 1
            child = []
            for (v, n), (_, r) in zip(target, source):
                num = n + b * (v // sub)
                assert num % d == 0
                num //= d
                for p, e in zip(primes, levels):
                    if d % p == 0 and valuation(v, p) > e:
                        assert num % p != 0
                child.append((v, num))
            if all(gcd(gcd(v, n), d) == 1 for v, n in child):
                good += 1
                for (v, num), (_, r) in zip(child, source):
                    assert ((k // d) * r) % gcd(num, v) == 0
        assert 2 * good >= sub
        # A smaller eligible speed has to compete after the residual dilation.
        for (v, n), (_, r) in zip(target, source):
            for w in (v // a for a in (1, 11, 13, 121, 143, 169) if v % a == 0):
                if w % sub or (w * n) % v:
                    continue
                if (w * n // v + digit * (w // sub)) % d:
                    continue
                assert ((k // d) * r * w) % v == 0
                recovered += 1
    return branches, recovered


def check_transport():
    primes = (11, 13)
    k = prod(primes)
    tested = branches = recovered = 0
    for levels in product(range(2), repeat=2):
        q = prod(p**e for p, e in zip(primes, levels))
        for high in product((1, 2), repeat=2):
            x, y = (p**u for p, u in zip(primes, high))
            source = [
                (q * v, n) for v, n in ((2, 1), (3 * x * y, 2), (5 * x, 3), (7 * y, 4))
            ]
            accepted = 0
            for j in range(q):
                tested += 1
                target = transport(k, q, j, source)
                for a, b in combinations(range(4), 2):
                    assert displacement(target[a], target[b]) == (
                        k * displacement(source[a], source[b])
                    )
                if not clean(target, primes, levels):
                    continue
                accepted += 1
                count, labels = check_inverse(target, source, primes, levels, k, q, j)
                branches += count
                recovered += labels
            assert q - accepted <= 5 * sum(Fraction(q, p) for p in primes)
    return tested, branches, recovered


def check_gram(q):
    # A triangle-free cube of affine points over a prime field.
    points = [(1, *bits) for bits in product(range(2), repeat=3)]
    pairs = list(combinations(range(len(points)), 2))
    events = []
    for form in product(range(q), repeat=4):
        selected = [sum(a * b for a, b in zip(form, v)) % q == 0 for v in points]
        events.append(selected)
    columns = [
        [1 - q * (s[x] + s[y]) + q**2 * (s[x] and s[y]) for s in events]
        for x, y in pairs
    ]
    adjacency = []
    for i, left in enumerate(pairs):
        neighbors = []
        for j, right in enumerate(pairs):
            flat = len(set(left + right)) == 4 and (
                sum(all(s[x] for x in left + right) for s in events) == q
            )
            value = q - 1 if i == j else int(flat)
            assert sum(a * b for a, b in zip(columns[i], columns[j])) == (
                (q - 1) * value * len(events)
            )
            if flat:
                neighbors.append(j)
        adjacency.append(neighbors)
    comparisons = 0
    for i, neighbors in enumerate(adjacency):
        for seed in range(1, 26):
            w = {j: (i + seed * j) % 13 for j in neighbors}
            square = sum(t**2 for t in w.values())
            cross = sum(w[j] * w.get(h, 0) for j in neighbors for h in adjacency[j])
            assert sum(w.values()) ** 2 <= (q - 1) * ((q - 1) * square + cross)
            comparisons += 1
    return len(pairs) ** 2, comparisons


def check_weight():
    eta = Fraction(1, 1000)
    # log(3) = 2 atanh(1/2), and three positive terms suffice.
    lower = sum(Fraction(1, j * 2 ** (j - 1)) for j in (1, 3, 5))
    assert 2 - 4 * eta + (1 - eta) * lower > 3
    primes = (5, 7, 11)
    count = 0
    for exponents in product(range(5), repeat=len(primes)):
        value = prod(
            1 + sum(3**j - 3 ** (j - 1) for j in range(1, e + 1)) for e in exponents
        )
        assert value == 3 ** sum(exponents)
        count += 1
    return count


def main():
    print("CRT equivalences", check_projection())
    print("shears, inverse branches, eligible labels", *check_transport())
    for q in (2, 3, 5):
        print(f"q={q} Gram entries, weighted wedges", *check_gram(q))
    print("weight identities", check_weight())


if __name__ == "__main__":
    main()
