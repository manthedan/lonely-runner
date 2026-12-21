"""Exact checks for the random descending chain and the unrestricted election."""

from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, gcd, prod


def arrival_weights(primes):
    """Enumerate whole paths by the initial and final states, then jump order."""
    k = len(primes)
    size = 1 << k
    denom = 4**k * prod(primes) * factorial(k)
    arrivals = [[0] * size for _ in range(size)]
    paths = total = 0
    for states in product(range(3), repeat=k):
        # 0 absent throughout, 1 jumping, 2 present throughout
        jumps = [i for i in range(k) if states[i] == 1]
        terminal = sum(1 << i for i in range(k) if states[i] == 2)
        weight = prod(2 if states[i] == 1 else 2 * p - 1 for i, p in enumerate(primes))
        weight *= factorial(k) // factorial(len(jumps))
        for order in permutations(jumps):
            current = terminal
            for i in reversed(order):
                arrivals[current][terminal] += weight
                current += 1 << i
            total += weight
            paths += 1
    assert total == denom
    return paths, denom, arrivals


def check(primes):
    paths, denom, arrivals = arrival_weights(primes)
    k = len(primes)
    size = 1 << k
    modulus = prod(primes)
    s = sum(F(1, p) for p in primes)
    v = sum(F(1, p * p) for p in primes)
    assert 0 < v < 1
    # Vertices are ordered by label to add only a larger competitor at each step.
    labels = sorted(
        (prod(p for i, p in enumerate(primes) if b >> i & 1), b) for b in range(size)
    )
    blocked = {a: sum(1 << n for n in range(0, modulus, a)) for a, _ in labels}
    possible = []
    for a, b in labels:
        mass = sum(arrivals[b])
        Y = sum(F(1, p) for i, p in enumerate(primes) if not b >> i & 1)
        assert F(size * mass, denom) ** 2 >= (1 - v / 4) * Y**2
        terminals = []
        for t, w in enumerate(arrivals[b]):
            if not w:
                continue
            mask = sum(
                1 << i
                for i, (d, c) in enumerate(labels)
                if a != d and not a % d and t & c == t
            )
            terminals.append((mask, w))
        possible.append((mass, terminals))
    families = 1 << size
    accepted = [0] * families
    votes = [0] * families
    full = [0] * families
    for family in range(1, families):
        i = family.bit_length() - 1
        older = family ^ (1 << i)
        a, _ = labels[i]
        erased = all_erased = 0
        for j, (d, _) in enumerate(labels[:i]):
            if older >> j & 1:
                all_erased |= blocked[a // gcd(a, d)]
                if not a % d:
                    erased |= blocked[a // d]
        count = modulus - erased.bit_count()
        votes[family] = votes[older] + count
        full[family] = full[older] + modulus - all_erased.bit_count()
        mass, terminals = possible[i]
        counted = sum(w for blockers, w in terminals if not older & blockers)
        assert counted * modulus >= count * mass
        accepted[family] = accepted[older] + counted
        assert accepted[family] <= denom
    assert max(full) == full[-1] and full.count(full[-1]) == 1
    maximum = F(full[-1], size * modulus)
    assert maximum == prod(F(2 * p - 1, 2 * p) for p in primes)
    for length in range(1, k + 2):
        masks = [0] * length
        for i, (_, b) in enumerate(labels):
            masks[b.bit_count() % length] |= 1 << i
        expected = sum(
            sum(gcd(a, n) % p == 0 for p in primes) < length
            for a, _ in labels
            for n in range(modulus)
        )
        assert sum(votes[f] for f in masks) == expected
    assert F(max(votes), size * modulus) < 3 / s
    print(primes, paths, "paths,", families, "families, unrestricted maximum", maximum)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for case in [(2,), (2, 3), (2, 3, 5), (3, 5, 7), (2, 3, 5, 7)]:
        check(case)
