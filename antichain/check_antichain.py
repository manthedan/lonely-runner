"""Finite checks for the divisor-cube bound and its conditional version."""

from fractions import Fraction
from itertools import combinations
from math import comb, prod


def divisors(primes):
    return [
        prod(p for i, p in enumerate(primes) if a >> i & 1)
        for a in range(1 << len(primes))
    ]


def estimate(primes):
    distribution = [Fraction(1)]
    for p in primes:
        distribution = [
            Fraction(p - 1, p) * x + Fraction(1, p) * y
            for x, y in zip(distribution + [0], [0] + distribution, strict=True)
        ]
    assert sum(distribution) == 1
    bound = sum(q * Fraction(comb(k, k // 2), 2**k) for k, q in enumerate(distribution))
    for k in range(len(distribution)):
        assert (k + 1) * comb(k, k // 2) ** 2 <= 4**k
    s = sum(Fraction(1, p) for p in primes)
    assert bound**2 <= sum(q / (k + 1) for k, q in enumerate(distribution)) <= 1 / s
    return bound


def check(primes):
    vertices = divisors(primes)
    n = len(vertices)
    bound = estimate(primes)
    erased = [
        sum((1 << i) for i, p in enumerate(primes) if j % p == 0)
        for j in range(vertices[-1])
    ]
    blocking = [
        [
            sum(
                1 << j
                for j, b in enumerate(vertices)
                if b < a and a % b == 0 and vertices[e] % (a // b) == 0
            )
            for a in vertices
        ]
        for e in range(n)
    ]
    weights = [erased.count(e) for e in range(n)]
    assert sum(weights) == vertices[-1]
    for e, w in enumerate(weights):
        assert w == prod(1 if e >> i & 1 else p - 1 for i, p in enumerate(primes))
    best = 0
    for mask in range(1 << n):
        wins = 0
        for e, blocks in enumerate(blocking):
            winners = [a for a in range(n) if mask >> a & 1 and mask & blocks[a] == 0]
            k = e.bit_count()
            assert len(winners) <= 2 ** (len(primes) - k) * comb(k, k // 2)
            for a, b in combinations(winners, 2):
                assert (a ^ b) & ~e or a & ~b and b & ~a
            wins += len(winners) * weights[e]
        best = max(best, wins)
    best = Fraction(best, n * vertices[-1])
    assert best <= bound
    return 1 << n, n * (1 << n), best, bound


def conditioned():
    primes = (2, 3, 5)
    mod = 7
    ratios = divisors(primes)
    steps = 0
    for b in (7, 14, 42):
        for mask in range(1, 1 << len(ratios)):
            selected = [r for i, r in enumerate(ratios) if mask >> i & 1]
            for a in selected:
                divis = [a // c for c in selected if c < a and a % c == 0]
                hits = [
                    sum(all(n % d for d in divis) for n in range(r, b * a, mod))
                    for r in range(mod)
                ]
                assert len(set(hits)) == 1
                steps += mod
    return steps


def main():
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    cases = classes = 0
    for primes in ((2,), (2, 3), (2, 3, 5), (3, 5, 7), (2, 3, 5, 7)):
        c, d, best, bound = check(primes)
        cases += c
        classes += d
        print(primes, best, "<=", bound)
    print(
        f"{cases:,} families, {classes:,} erasure tests, "
        f"{conditioned():,} conditional residues"
    )


if __name__ == "__main__":
    main()
