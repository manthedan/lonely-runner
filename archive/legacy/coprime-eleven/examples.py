"""Independent checks of the block-system constructions in alternating.md."""
from itertools import combinations
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Checks require assertions")


def blocked(parts, size):
    # Partition the cycles by the block orbits they use. An orbit of k
    # blocks contains cycles with lengths divisible by k and total k*size.
    if not parts:
        return True
    a, *rest = parts
    for mask in range(1 << len(rest)):
        take = [a] + [v for j, v in enumerate(rest) if mask >> j & 1]
        k, rem = divmod(sum(take), size)
        if rem or not all(v % k == 0 for v in take):
            continue
        left = tuple(v for j, v in enumerate(rest) if not mask >> j & 1)
        if blocked(left, size):
            return True
    return False


def verify(n, a, X, blocks):
    assert 0 not in X and {n - j for j in X} == X
    residues = {j * pow(a, -1, 11) % 11 for j in X}
    # Any four partial sums would yield a forbidden four-point set.
    for four in combinations(range(11), 4):
        assert any((y - x) % 11 not in residues for x, y in combinations(four, 2))
    assert all(1 < b < n and n % b == 0 for b in blocks)
    assert any(blocked((n,), b) for b in blocks)
    triples = 0
    L = sorted(X)
    for i, x in enumerate(L):
        if 3 * x > n:
            break
        for j in range(i, len(L)):
            y = L[j]
            z = n - x - y
            if z < y:
                break
            if z in X:
                assert any(blocked((x, y, z), b) for b in blocks), (n, x, y, z)
                triples += 1
    print(f"degree {n:6d}, {len(X):5d} omitted sizes, {triples:5d} block checks for triples")
    return triples


def two(primes):
    g = prod(primes)
    n, a = 11 * g, g * pow(3, -1, 11) % 11
    S = {i for i in range(n) if i * pow(a, -1, 11) % 11 in range(4, 8)}
    X = S | {g, n - g}
    for y in range(1, 5 * g + 1):
        if y % 11 == 4 * a % 11 and gcd(y, g) == 1 and y % 10:
            X.remove(y)
            X.remove(n - y)
    assert len(X - S) == 2
    return verify(n, a, X, {*primes, g})


def many(primes):
    g = prod(primes)
    n = 11 * g**2
    S = {i for i in range(n) if i % 11 in range(4, 8)}
    X = S | {i for i in range(g, n, g) if i % 11 in (3, 8)}
    for y in range(4, n, 11):
        if gcd(y, g) == 1 and y % g <= g // 2:
            X.remove(y)
            X.remove(n - y)
    assert len(X - S) == 2 * g
    assert len(S - X) == g * prod(p - 1 for p in primes)
    return verify(n, 1, X, set(primes))


if __name__ == "__main__":
    small = [(7,), (13,), (17,), (19,), (23,), (29,)]
    count = sum(two(p) for p in small + [(7, 13), (13, 17), (17, 19), (7, 13, 17)])
    count += sum(many(p) for p in small)
    print("All checks passed on 16 covers and", count, "triple partitions.")
