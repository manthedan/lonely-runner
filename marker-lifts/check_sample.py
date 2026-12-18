"""Exact tests for the large-prime lattice split and sampled block ranks."""

from collections import defaultdict
from itertools import product
from math import gcd, isqrt


def factors(n):
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
    if n > 1:
        yield n


def markers(m, length, cutoff):
    assert 2 * length < m and cutoff**2 > 2 * length
    return {
        n: p
        for n in range(length, 2 * length + 1)
        if gcd(n, m) == 1
        for p in factors(n)
        if p > cutoff
    }


def lattice_tests(m, length):
    cutoff = max(isqrt(2 * length), 19)
    primes = markers(m, length, cutoff)
    pairs = defaultdict(list)
    for x, y in product(primes, repeat=2):
        pairs[(x * pow(y, -1, m)) % m].append((x, y))
    cases = [0, 0, 0]
    shared_ratios = set()
    for ratio, solutions in pairs.items():
        a, b = solutions[0]
        dets = [a * y - b * x for x, y in solutions]
        assert all(d % m == 0 for d in dets)
        for x, y in solutions:
            if primes[x] == primes[y]:
                p = primes[x]
                assert (x // p - ratio * (y // p)) % m == 0
                shared_ratios.add(ratio)
        if any(dets):
            assert len(solutions) * m <= 36 * length**2
            cases[0] += 1
        elif any(primes[x] != primes[y] for x, y in solutions):
            height = max(a, b) // gcd(a, b)
            assert height > cutoff and len(solutions) * height <= 2 * length
            cases[1] += 1
        else:
            assert len(solutions) <= length + 1
            cases[2] += 1
    assert len(shared_ratios) <= (2 * length // cutoff) ** 2
    return cases


def add_basis(basis, row):
    for i, vec in basis.items():
        scale = row[i]
        row = [x * vec[i] - y * scale for x, y in zip(row, vec, strict=True)]
        common = gcd(*row)
        if common:
            row = [x // common for x in row]
    if not any(row):
        return False
    pivot = next(i for i, x in enumerate(row) if x)
    basis[pivot] = row
    return True


def sample_test(m):
    n = isqrt(m) - 1
    assert m > n * n
    labels = [x for x in range(1, m) if gcd(x, m) == 1][:n]
    primes = markers(m, m // 3, n)
    for t in range(1, m):
        if gcd(t, m) > 1:
            continue
        used = set()
        basis = {}
        for x in labels:
            a = t * x % m
            if a not in primes or primes[a] in used:
                continue
            if add_basis(basis, [1, x, x * x, a, a * x, a * a]):
                used.add(primes[a])
            if len(used) == 6:
                return t
    raise AssertionError(m)


def main():
    totals = [0, 0, 0]
    for m in (247, 311, 315, 437, 512, 671, 1375, 1921):
        for length in (40, 61, 103):
            counts = lattice_tests(m, length)
            totals = [x + y for x, y in zip(totals, counts, strict=True)]
    assert min(totals) > 0
    print(f"{totals[0]} rank-two lattice cases")
    print(
        f"{totals[1]} lines with different primes and {totals[2]} using only shared primes"
    )
    moduli = [4096, 4429, 5005, 5476, 6027, 6163, 7776]
    print("Full rank for six monomials, modulus and multiplier")
    print([(m, sample_test(m)) for m in moduli])


if __name__ == "__main__":
    main()
