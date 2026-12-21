"""Prime digit and coordinate replacements on finite cyclic groups."""

from collections import Counter
from math import gcd
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def primes(n):
    for p in range(2, n + 1):
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            yield p, e


def hit(v, j, x, g, n):
    # Time is (j+x/101)/g.
    a = v * (101 * j + x)
    b = 101 * g
    z = (2 * a + b) // (2 * b)
    return z if abs(a - b * z) * n <= b else None


def trial(g, rng, counts):
    cut = 2
    pool = range(1, 2 * g + 1)
    small = [v for v in pool if g // gcd(v, g) <= cut]
    rest = sorted(set(pool) - set(small))
    small = rng.sample(small, min(5, len(small)))
    rest = rng.sample(rest, 4)
    n = len(small) + len(rest)
    x = rng.randrange(101)

    # Keep only primitive numerators, which makes centers disjoint.
    tests = [[hit(v, j, x, g, n) for j in range(g)] for v in small]
    f = [
        not any(z is not None and gcd(v, z) == 1 for v, z in zip(small, row))
        for row in zip(*tests)
    ]
    y = [any(hit(w, j, x, g, n) is not None for w in rest) for j in range(g)]

    for p, e in primes(g):
        for i in range(1, e + 1):
            stride = g // p ** (e - i + 1)
            for a in range(stride):
                group = range(a, g, stride)
                ones = sum(f[j] for j in group)
                changes = 0
                for j in group:
                    for k in group:
                        if f[j] == f[k]:
                            continue
                        changes += 1
                        for v, row in zip(small, tests):
                            b = dict(primes(g // gcd(v, g))).get(p, 0)
                            if i <= b:
                                continue
                            u, w = row[j], row[k]
                            assert (u is None) == (w is None)
                            if u is None:
                                continue
                            assert (u - w) % p ** (i - 1 - b) == 0
                            if (gcd(u, v) == 1) != (gcd(w, v) == 1):
                                k0 = p ** max(1, i - 1 - b)
                                assert u % k0 == 0 or w % k0 == 0
                                counts["digit witnesses"] += 1
                assert changes == 2 * ones * (len(group) - ones)
                counts["conditional variances"] += 1

    prev = [int(a) for a in f]
    for p, e in primes(g):
        if p <= cut:
            continue
        stride = g // p**e
        later = [sum(prev[j % stride :: stride]) for j in range(g)]
        left = sum((p**e * a - b) * c for a, b, c in zip(prev, later, y))
        right = 0
        for j in range(g):
            for k in range(j % stride, g, stride):
                if y[j] and not y[k]:
                    right += prev[j] - prev[k]
                    if prev[j] > prev[k]:
                        assert any(
                            row[j] is not None and row[j] % p == 0 for row in tests
                        )
                        assert any(
                            (g // gcd(g, w)) % p == 0 and hit(w, j, x, g, n) is not None
                            for w in rest
                        )
                        counts["joint witnesses"] += 1
        assert left == right
        prev = later
        counts["coordinate replacements"] += 1


def main():
    rng = Random(83921)
    counts = Counter()
    for g in [12, 18, 24, 30, 36, 60, 72, 84, 90, 96]:
        for _ in range(70):
            trial(g, rng, counts)
    assert counts["digit witnesses"] and counts["joint witnesses"]
    for k in sorted(counts):
        print(k, counts[k])


if __name__ == "__main__":
    main()
