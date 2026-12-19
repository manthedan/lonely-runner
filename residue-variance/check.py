"""Finite checks for projecting marked intervals. Run python3 -IB check.py."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import floor, gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def units(q):
    return tuple(x for x in range(q) if gcd(x, q) == 1)


def phi(q):
    return len(units(q))


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def centers(v, M):
    result = {}
    for g in divisors(v):
        q = v // g
        for s in divisors(M):
            if gcd(s, q) > 1:
                continue
            d = M * q // s
            for u in units(d):
                n = g * s * u
                assert n not in result
                assert gcd(n, v) == g and gcd(n // g, M) == s
                assert Fraction(n, M * v) == Fraction(u, d)
                result[n] = g, s, d, u
    assert set(result) == set(range(M * v))
    return result


def lifts(v, M, G):
    actual = Counter()
    for n in range(M * v):
        z = Fraction(G * n, M * v) % 1
        g = gcd(n, v)
        actual[g, (n // g) % M, z] += 1
    predicted = Counter()
    for g in divisors(v):
        q = v // g
        for s in divisors(M):
            if gcd(s, q) > 1:
                continue
            d = M * q // s
            h = gcd(d, G)
            new = d // h
            modulus = M // s
            common = lcm(modulus, new)
            multiplicity = phi(d) // phi(common)
            assert multiplicity * phi(common) == phi(d)
            for residue in units(modulus):
                recorded = {}
                for u in units(new):
                    ok = int((u - residue * (G // h)) % gcd(modulus, new) == 0)
                    weight = ok * multiplicity
                    key = u % gcd(new, M)
                    assert recorded.setdefault(key, weight) == weight
                    if weight:
                        predicted[g, residue * s, Fraction(u, new)] = weight
    assert actual == predicted
    return predicted


def periodized(offset, radius, left, right):
    return floor(offset - left * radius) - floor(offset - right * radius)


def intervals():
    # Half-open intervals include displacements and projections longer than one.
    checks = 0
    for M, v, G, N in product(range(1, 5), range(1, 8), (1, 2, 6, 9, 17), (1, 7)):
        projected = lifts(v, M, G)
        r = Fraction(1, M * N * v)
        for x in (Fraction(0), Fraction(1, 3), Fraction(13, 17)):
            exact = 0
            for j in range(G):
                t = M * (x + j) / G
                for n in range(floor(v * t) - 4, floor(v * t) + 5):
                    g = gcd(n, v)
                    b = (n // g) % M
                    left = g % 3 - 2
                    if left <= N * (v * t - n) < left + 1 + b % 3:
                        exact += 2 * b - g
            total = 0
            for (g, b, z), k in projected.items():
                left = g % 3 - 2
                value = periodized(x - z, G * r, left, left + 1 + b % 3)
                total += k * (2 * b - g) * value
            assert total == exact
            checks += 1
    return checks


def center_checks():
    rows = 0
    comparisons = 0
    for M, v in product(range(1, 9), range(1, 19)):
        rows += len(centers(v, M))
        for G in range(1, 14):
            comparisons += len(lifts(v, M, G))
    return rows, comparisons


def fourier():
    checks = 0
    for p in (2, 3, 5):
        for f in range(1, 5):
            supports = Counter()
            for e in range(1, 5):
                u = min(f, e)
                supports.update(range(e - u, e))
                q = p**e
                if q > 90:
                    continue
                mod = p**u
                for a in units(mod):
                    # Clear the mean denominator phi(mod).
                    weights = {h: phi(mod) * int(h % mod == a) - 1 for h in units(q)}
                    for k in range(q + 1):
                        if k % (p ** (e - u)) == 0 and k % q:
                            continue
                        coeff = Counter()
                        for h, w in weights.items():
                            coeff[k * h % q] += w
                        # Each orbit sums to zero against the primitive q-th roots.
                        assert all(
                            coeff[i] == coeff[(i + q // p) % q] for i in range(q)
                        )
                        checks += 1
            assert max(supports.values()) <= f
    return checks


def split_centers():
    checks = 0
    for B in range(1, 49):
        for B0 in divisors(B):
            T = B // B0
            if any(gcd(h, B) != 1 for h in units(B0)):
                continue
            if any(gcd(h + B0 * l, B) > 1 for h in units(B0) for l in range(T)):
                continue
            assert T * phi(B0) == phi(B)
            for q in range(1, 17):
                if gcd(q, B) > 1:
                    continue
                for h0 in units(B0):
                    original = Counter(
                        (h * q + B * j) % (B * q)
                        for h in units(B)
                        if h % B0 == h0
                        for j in units(q)
                    )
                    transformed = Counter(
                        (h0 * q + B0 * (j + l * q)) % (B * q)
                        for j in units(q)
                        for l in range(T)
                    )
                    assert original == transformed
                    checks += 1
    return checks


def cap():
    checks = 0
    for M, G, q in product(range(1, 7), range(1, 25), range(1, 11)):
        for b in units(q):
            for first in (1, 2, 4, 8, 16):
                labels = range(first, 2 * first)
                D = {
                    G // gcd(G, M * v)
                    for v in labels
                    if (M * v // gcd(G, M * v)) % q == 0
                }
                actual = sum(
                    any(M * v * (b + j * q) % (G * q) == 0 for v in labels)
                    for j in range(G)
                )
                bound = sum(any(j % d == 0 for d in D) for j in range(G))
                assert actual == bound
                checks += 1
    return checks


def swaps():
    primes = (17, 19, 23, 29, 31, 37, 41, 43)
    cases = 0
    probabilities = Counter()
    D = prod(primes)
    for bits in product((0, 1), repeat=len(primes)):
        S = tuple(p for p, bit in zip(primes, bits) if bit)
        v = (1 + 2 * D) * prod(S)
        for t in product((0, 1), repeat=len(S)):
            T = tuple(p for p, bit in zip(S, t) if bit)
            probabilities[T] += Fraction(prod(p - 1 for p in S if p not in T), prod(S))
        for p in S:
            for q in primes:
                if q in S or p.bit_length() != q.bit_length():
                    continue
                other = (1 + 2 * D) * q * prod(k for k in S if k != p)
                for n in (-p, 0, 3 * p):
                    n2 = n // p * q
                    assert v * n2 == n * other and other < 2 * v
                    cases += 1
    for T, prob in probabilities.items():
        numerator = prod(2 * p - 1 for p in primes if p not in T)
        assert prob == Fraction(numerator, D)
    assert sum(probabilities.values()) == 2 ** len(primes)
    return cases


if __name__ == "__main__":
    print("Original centers and projected classes", center_checks())
    print("Projected interval comparisons", intervals())
    print("Local Fourier cancellations", fourier())
    print("Periodized center systems", split_centers())
    print("Lift event counts", cap())
    print("Prime substitutions", swaps())
